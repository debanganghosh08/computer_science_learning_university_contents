# Lakehouse: Parquet, Iceberg and Delta

> Plain files in cheap cloud storage, plus a layer of metadata that makes them behave like database tables.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [Data modelling and warehousing](data_modeling_warehousing.md), [Transactions and storage engines](../03_cs_core/transactions_and_storage_engines.md) | [DEN305](../../03_majors/data_engineering/year_3/DEN305_lakehouse_architecture_parquet_iceberg_and_delta/README.md), [DEN402](../../03_majors/data_engineering/year_4/DEN402_cloud_data_platforms_snowflake_bigquery/README.md) |

## What it is and why it exists

Cloud object storage holds huge amounts of data cheaply. A folder of files in it is often called a **data lake**. Any tool can read it, which is the attraction.

The trouble starts when you treat the folder as a table. A job writing 200 files fails after 120, and readers see half the data. Two jobs write at once and overwrite each other. Someone renames a column and old files stop lining up. To find one day's rows, the engine must list and open thousands of files.

A warehouse solves these problems, but traditionally kept data in its own private format. A **lakehouse** keeps data in open files and adds the warehouse's guarantees on top. A 2021 paper by people at Databricks, UC Berkeley and Stanford set out the idea.

It has three layers:

| Layer | Job | Examples |
|---|---|---|
| **File format** | How rows are stored inside one file | Apache Parquet |
| **Table format** | Which files make up the table, and in which version | Apache Iceberg, Delta Lake |
| **Catalog** | Where each table is, and which version is current | An Iceberg REST catalog, Unity Catalog, AWS Glue |

The query engine (Spark, Flink, DuckDB, a warehouse) is separate from all three. Several engines can share one copy of the data.

## How it works

### Parquet: a file that describes itself

**Parquet** is a columnar file format. The rows of a file are cut into **row groups**. Inside a row group, each column's values are stored together as a **column chunk**, which is divided into **pages**, the unit of compression.

At the end of the file sits the **footer**: the schema, where every column chunk starts, and statistics such as minimum and maximum values. A reader reads the footer first. Then it fetches only the columns it needs, and skips row groups whose range cannot match the filter. For `WHERE day = '2026-03-03'`, a row group covering January is never read.

Skipping works well only if similar values are stored near each other. If every row group spans the whole year, every one of them must be read.

### Table formats: a list of files with versions

A table format records exactly which data files belong to the table. Data files are never edited. A change writes new files and publishes a new **snapshot**: one complete version of the table.

Iceberg builds it as a tree:

```mermaid
flowchart TD
    C["Catalog: points to the current metadata file"] --> M["Table metadata: schema, partitioning, snapshots"]
    M --> L["Manifest list: the manifests of one snapshot"]
    L --> F1["Manifest: data files and their statistics"]
    L --> F2["Manifest: data files and their statistics"]
    F1 --> D1["Parquet files"]
    F2 --> D2["Parquet files"]
```

A query planner walks down this tree and can skip whole manifests and files using the statistics, without listing folders.

Delta Lake keeps a **transaction log** instead: a `_delta_log` folder of numbered JSON files, one per commit, listing files added and removed. Now and then a **checkpoint** summarises the log, so readers need not replay it from the start.

### Commits without locks

Both use **optimistic concurrency**: work without a lock, then commit only if nobody else committed first.

```mermaid
sequenceDiagram
    participant A as Writer A
    participant B as Writer B
    participant C as Catalog
    A->>C: read current version (2)
    B->>C: read current version (2)
    A->>C: replace 2 with 3
    C-->>A: accepted
    B->>C: replace 2 with 3
    C-->>B: rejected, current is now 3
    B->>C: check for conflicts, then replace 3 with 4
    C-->>B: accepted
```

The one step that must be atomic is moving the pointer (Iceberg) or creating the next numbered log entry exactly once (Delta). Readers keep using a complete old snapshot until then, so they never see half a write.

This gives you:

- **Atomic writes:** all new files appear together or not at all.
- **Time travel:** query an older snapshot.
- **Schema changes without rewriting data.** Iceberg finds columns by a numeric ID and not by name, so a rename is safe.
- **Updates and deletes,** by rewriting files or by recording which rows are deleted.

In Iceberg with Spark SQL, time travel and housekeeping look like this. These statements need a Spark setup with an Iceberg catalog, so there is no output:

```sql
SELECT * FROM shop.db.orders TIMESTAMP AS OF '2026-12-01 00:00:00';

CALL shop.system.rewrite_data_files(table => 'db.orders');

CALL shop.system.expire_snapshots(
  table => 'db.orders',
  older_than => TIMESTAMP '2026-12-01 00:00:00.000',
  retain_last => 10
);
```

### Housekeeping

- **Compaction** rewrites many small files into fewer large ones. Frequent streaming writes produce small files, and each one costs a request to open and an entry in the metadata.
- **Expiring snapshots** lets files that only old versions use be deleted. Until then, storage keeps growing, and deleted rows are still on disk.
- **Orphan file cleanup** removes files left by failed jobs. It needs a safe waiting period, or it can delete files that a running job has not committed yet.

### Where versions stand

In December 2026, Iceberg's newest library release is 1.12.0. Versions 1 to 3 of its table specification are adopted, and version 4 is still being developed. The newest Delta Lake release is 4.5.0.

## Worked example

A toy table format in about 50 lines: immutable files, snapshots, min and max statistics, a commit that can fail, compaction and expiry.

```python
class Table:
    def __init__(self):
        self.files = {}                 # immutable data files: name -> rows
        self.snapshots = {0: []}        # snapshot id -> [(file name, min day, max day)]
        self.current = 0                # the ONE pointer that a commit moves

    def write_file(self, name, rows):
        self.files[name] = tuple(rows)  # written once, never changed
        days = [day for day, _ in rows]
        return (name, min(days), max(days))

    def commit(self, base, entries):
        if self.current != base:        # compare-and-swap: someone got there first
            return False
        self.current = base + 1
        self.snapshots[self.current] = entries
        return True

    def append(self, writer, name, rows, base=None):
        entry = self.write_file(name, rows)
        base = self.current if base is None else base
        while not self.commit(base, self.snapshots[base] + [entry]):
            print(f"{writer}: conflict, snapshot {base} is old; retrying on {self.current}")
            base = self.current
        print(f"{writer}: committed snapshot {self.current}")

    def total(self, day=None, snapshot=None):
        entries = self.snapshots[self.current if snapshot is None else snapshot]
        wanted = [e for e in entries if day is None or e[1] <= day <= e[2]]   # skip by statistics
        rupees = sum(r for name, *_ in wanted for d, r in self.files[name] if day in (None, d))
        return f"total={rupees} files read={len(wanted)} of {len(entries)}"

table = Table()
table.append("loader", "f1", [(1, 500), (1, 250)])
table.append("loader", "f2", [(2, 900)])

base = table.current                    # two writers start from the same snapshot
table.append("writer A", "f3", [(3, 1200)], base)
table.append("writer B", "f4", [(3, 300)], base)

print("now         :", table.total())
print("day 3 only  :", table.total(day=3))
print("as of snap 2:", table.total(snapshot=2))

# compaction: rewrite small files into one, in a new snapshot
rows = [row for name, *_ in table.snapshots[table.current] for row in table.files[name]]
table.commit(table.current, [table.write_file("big", sorted(rows))])
print("compacted   :", table.total())
print("day 3 only  :", table.total(day=3))
print("snapshot 4  :", table.total(snapshot=4))
print("files in storage:", sorted(table.files))

# expire old snapshots, then delete files that no snapshot points to
table.snapshots = {table.current: table.snapshots[table.current]}
live = {name for entries in table.snapshots.values() for name, *_ in entries}
table.files = {name: rows for name, rows in table.files.items() if name in live}
print("after expiry    :", sorted(table.files), "| old snapshots:", 4 in table.snapshots)
```

Output:

```text
loader: committed snapshot 1
loader: committed snapshot 2
writer A: committed snapshot 3
writer B: conflict, snapshot 2 is old; retrying on 3
writer B: committed snapshot 4
now         : total=3150 files read=4 of 4
day 3 only  : total=1500 files read=2 of 4
as of snap 2: total=1650 files read=2 of 2
compacted   : total=3150 files read=1 of 1
day 3 only  : total=1500 files read=1 of 1
snapshot 4  : total=3150 files read=4 of 4
files in storage: ['big', 'f1', 'f2', 'f3', 'f4']
after expiry    : ['big'] | old snapshots: False
```

Writer B's retry kept A's file, because B rebuilt its list on top of snapshot 3. This is safe for two appends. If both writers had rewritten the same file, a real format must detect the clash and fail one of them.

Look at "day 3 only" after compaction. There is one file, so it is read in full, where before two small files were enough. Merging days together destroyed file skipping. Real tables compact within a partition and keep data sorted, so the statistics stay useful.

## Where it is used

- **Shared company data:** one copy read by SQL users, Spark jobs and machine learning code.
- **Streaming ingestion:** [Kafka](kafka_and_streaming.md) events written into tables that analysts can query soon after.
- **Correcting and deleting records:** for example removing one user's rows when the law requires it, which also needs old snapshots to expire.
- **Reproducible training data:** noting the snapshot used to train a model.
- **Bronze, silver and gold layers** of a warehouse model, stored as tables.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Warehouse's own storage | Least work, fast | Data is reached through that product |
| Iceberg tables | Open specification, support from many engines | You choose and run a catalog, and maintain tables unless a service does |
| Delta Lake tables | Simple log design, close fit with Spark and Databricks | Check what each other engine supports |
| Plain Parquet folders | Very simple | No atomic commits or safe concurrent writes |
| Merge on read (record deletes, apply when reading) | Cheap writes | Slower reads until compaction |
| Copy on write (rewrite files) | Fast reads | Expensive small updates |

How the large platforms relate to open tables, from their own documentation:

| Platform | Open table support |
|---|---|
| Snowflake | Iceberg tables, with Snowflake or an external catalog, on storage managed by Snowflake or by you |
| BigQuery | Apache Iceberg managed tables, with streaming writes and time travel |
| Databricks | Delta Lake, and Iceberg through Unity Catalog, including the Iceberg REST catalog API |

Support differs in details such as which engine may write. Check the current page for your exact setup, and compare cost with your own queries.

## Common mistakes

1. **Partitioning on a high cardinality column** such as user ID. You get millions of tiny files. Partition by something coarse, often the date.
2. **Never compacting.** Queries get slower every week with no code change.
3. **Never expiring snapshots,** then being surprised by the storage bill, or finding that "deleted" personal data still exists.
4. **Writing files into a table folder by hand.** They are not in the metadata, so readers ignore them and cleanup may delete them.
5. **Two catalogs pointing at one table.** Commits stop being coordinated and can be lost.
6. **Assuming open format means every engine can do everything.** Readers and writers lag behind new table features.

## What strong engineers know

- **The catalog is the real control point.** It decides which version is current and often who may read. Choosing it is a bigger decision than choosing between table formats.
- **File layout is the performance model.** Sort order, file size and partitioning decide how much is skipped. Tune them for the filters people actually use, and measure bytes read, not only time.
- **A delete is not an erasure yet.** The old rows remain until old snapshots are expired and the files removed. Privacy work must include that step and its timing.
- **Time travel is not a backup.** It lives in the same storage and disappears when snapshots expire or someone drops the files. Keep separate backups for what you cannot lose.
- **Upgrading table features can lock out readers.** Turning on a newer capability may mean an older engine can no longer read the table. List every reader before you upgrade.

## Practice

1. **Detect a real conflict (1 hour).** Add an `overwrite` that removes named files. *Done when* two writers removing the same file cannot both succeed, while two appends still can.
2. **Partitioned compaction (1.5 hours).** Compact only files of the same day. *Done when* "day 3 only" reads one file and totals are unchanged.
3. **Look inside Parquet (1 hour).** With DuckDB installed, write a table sorted by date and again shuffled, then inspect both with `parquet_metadata`. *Done when* you can show why the sorted file skips more row groups.

## Check yourself

<details><summary>1. What does a table format add to a folder of Parquet files?</summary>

An exact list of the files in each version of the table, and an atomic way to move from one version to the next.
</details>

<details><summary>2. Why can a reader continue safely while a writer is committing?</summary>

Data files are never changed, and the reader holds one snapshot. The writer adds new files and switches the pointer in one step.
</details>

<details><summary>3. A table has 500,000 files of 100 KB. Why is it slow, and what do you do?</summary>

Each file needs metadata and a request to open. Compact them into larger files, and fix the writer so it does not produce them.
</details>

<details><summary>4. Filtering on customer ID reads every row group although statistics exist. Why?</summary>

The rows are not arranged by customer ID, so each row group's minimum and maximum cover almost all IDs. Sorting or clustering by that column narrows the ranges.
</details>

<details><summary>5. You delete a user's rows and then run a time travel query. Are the rows gone?</summary>

Not in the older snapshot. They remain until that snapshot expires and its files are deleted.
</details>

## Watch and read

- [Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics](https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf), Armbrust, Ghodsi, Xin and Zaharia, CIDR 2021. The argument, with the authors' company interest in mind.
- [Apache Parquet: file format](https://parquet.apache.org/docs/file-format/). The footer and layout, briefly.
- [Iceberg table specification](https://iceberg.apache.org/spec/). Read the overview and the section on optimistic concurrency.
- [Delta transaction log protocol](https://raw.githubusercontent.com/delta-io/delta/master/PROTOCOL.md). The same problem solved with a log.

## Sources

Checked December 2026.

- [Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics, CIDR 2021](https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf)
- [Apache Parquet: concepts](https://parquet.apache.org/docs/concepts/)
- [Apache Parquet: file format](https://parquet.apache.org/docs/file-format/)
- [Apache Parquet: page index](https://parquet.apache.org/docs/file-format/pageindex/) (row group and page statistics)
- [Apache Iceberg: table specification](https://iceberg.apache.org/spec/)
- [Apache Iceberg: releases](https://iceberg.apache.org/releases/) (1.12.0, September 2026)
- [Apache Iceberg: maintenance](https://raw.githubusercontent.com/apache/iceberg/main/docs/docs/maintenance.md)
- [Apache Iceberg: Spark queries](https://raw.githubusercontent.com/apache/iceberg/main/docs/docs/spark-queries.md) and [Spark procedures](https://raw.githubusercontent.com/apache/iceberg/main/docs/docs/spark-procedures.md)
- [Delta Lake: protocol](https://raw.githubusercontent.com/delta-io/delta/master/PROTOCOL.md)
- [DuckDB: Querying Parquet Metadata](https://duckdb.org/docs/2.0/data/parquet/metadata.html)
- [Delta Lake: release feed](https://github.com/delta-io/delta/releases.atom) (4.5.0, 12 December 2026)
- [Snowflake: Apache Iceberg tables](https://docs.snowflake.com/en/user-guide/tables-iceberg)
- [Google Cloud: Apache Iceberg managed tables](https://docs.cloud.google.com/bigquery/docs/iceberg-tables)
- [Databricks: Apache Iceberg](https://docs.databricks.com/aws/en/iceberg/)

_Last reviewed: 2026-12_
