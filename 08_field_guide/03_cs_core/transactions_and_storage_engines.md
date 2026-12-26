# Transactions, isolation and storage engines

> How a database keeps data correct when the power fails and a thousand people write at once.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 30 minutes | [Relational databases](relational_databases.md), [Virtual memory and file systems](virtual_memory_and_filesystems.md) | [CS211](../../02_year_2_core_computer_science/semester_4/CS211_database_systems_internals/README.md), [BE303](../../03_majors/backend_engineering/year_3/BE303_data_modeling_and_storage_for_backends_postgres/README.md) |

## What it is and why it exists

Asha sends ₹100 to Ravi. That is two writes: take from one, add to the other. If the machine stops between them, money vanishes. If two transfers run at once, one can overwrite the other.

A **transaction** is a group of operations treated as one. The four promises are called **ACID**:

- **Atomicity:** all of it happens, or none of it.
- **Consistency:** your rules (constraints) hold before and after. This one depends on your code too.
- **Isolation:** concurrent transactions do not see each other's half-done work, to a degree you choose.
- **Durability:** once committed, it survives a crash.

The part of a database that lays data out on disk and keeps these promises is the **storage engine**.

```sql
CREATE TABLE accounts (name TEXT PRIMARY KEY, balance INTEGER CHECK (balance >= 0));
BEGIN;
INSERT INTO accounts VALUES ('asha', 500), ('ravi', 500);
COMMIT;

BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE name = 'asha';
UPDATE accounts SET balance = balance + 100 WHERE name = 'ravi';
COMMIT;

BEGIN;
UPDATE accounts SET balance = balance + 9000 WHERE name = 'ravi';
ROLLBACK;                                  -- as if it never happened

SELECT name, balance FROM accounts ORDER BY name;
```

Output:

```text
asha|400
ravi|600
```

## How it works

### The write-ahead log

Changing data pages in place is risky: a crash can leave some written and others not. So databases use a **write-ahead log** (WAL). The rule: the log record describing a change reaches disk **before** the changed data page does.

```mermaid
sequenceDiagram
    participant C as Client
    participant D as Database
    participant L as Log on disk
    participant P as Data files
    C->>D: COMMIT
    D->>L: Append the change records
    D->>L: fsync
    L-->>D: On disk
    D-->>C: Committed
    D->>P: Write changed pages later (checkpoint)
```

Commit only has to flush the log, which is written in order, so it is much cheaper than flushing pages scattered across the disk. Many transactions can share one flush (**group commit**). After a crash, **recovery** replays the log. The same log can be shipped to other machines, which is how replicas often work.

### Isolation levels and anomalies

Running transactions one at a time is correct but slow. Databases offer weaker levels that permit certain errors, called **anomalies**.

| Anomaly | What you see |
|---|---|
| Dirty read | Data another transaction has not committed |
| Non-repeatable read | A row changes between two reads in your transaction |
| Phantom | New rows appear when you repeat a search |
| Lost update | Two read-then-write updates, one silently disappears |
| Write skew | Each transaction is fine alone, together they break a rule |

PostgreSQL's behaviour, according to its documentation:

| Level | Dirty read | Non-repeatable read | Phantom | Serialization anomaly |
|---|---|---|---|---|
| Read committed (default) | No | Possible | Possible | Possible |
| Repeatable read | No | No | No | Possible |
| Serializable | No | No | No | No |

Names mislead across products. MySQL's InnoDB defaults to repeatable read, and its behaviour is not identical to PostgreSQL's level of that name. Read your database's manual.

### Locks and MVCC

One way to isolate is **locking**: a shared lock to read, an exclusive lock to write, held until commit (two-phase locking). It works, but readers and writers wait for each other, and two transactions can wait on each other forever. That is a **deadlock**, and the database breaks it by aborting one.

The other way is **MVCC**, multi-version concurrency control. An update creates a new version and keeps the old one. Each transaction reads the versions that were current in its **snapshot**. Readers do not block writers. Writers to the same row still conflict.

The price is cleanup. Old versions must be removed. In PostgreSQL this is **VACUUM**, and neglecting it causes bloated tables and, in the extreme, a forced stop on writes when transaction IDs run low.

### Two ways to store data

A **B-tree** engine keeps sorted pages and updates them in place. A **log-structured merge (LSM) tree** never edits in place: it collects writes in memory, writes them out as sorted files, and merges those files in the background.

```mermaid
flowchart LR
    W["write"] --> L["append to log"]
    W --> M["memtable (sorted, in memory)"]
    M -->|"full: flush"| S1["new sorted file"]
    S1 --> C["compaction: merge files, drop old values"]
    C --> S2["fewer, larger sorted files"]
    R["read"] --> M
    R --> S1
    R --> S2
```

## Worked example

**Recovery from a log.** Crash the transfer at different points and replay.

```python
def apply(table, record):
    for key, value in record.items():
        table[key] = value

def transfer(log, disk, amount, crash_at=None):
    new = {"asha": disk["asha"] - amount, "ravi": disk["ravi"] + amount}
    if crash_at == "before log":
        return
    log.append(new)                     # 1. write the change to the log, then fsync it
    if crash_at == "after log":
        return
    disk["asha"] = new["asha"]          # 2. update the data pages, later and in any order
    if crash_at == "half applied":
        return
    disk["ravi"] = new["ravi"]

for crash in ("before log", "after log", "half applied", None):
    log, disk = [], {"asha": 500, "ravi": 500}
    transfer(log, disk, 100, crash)
    seen = dict(disk)
    for record in log:                  # recovery: replay the log
        apply(disk, record)
    print(f"crash {str(crash):13} disk {seen['asha']},{seen['ravi']}  "
          f"after recovery {disk['asha']},{disk['ravi']}  total {sum(disk.values())}")
```

Output:

```text
crash before log    disk 500,500  after recovery 500,500  total 1000
crash after log     disk 500,500  after recovery 400,600  total 1000
crash half applied  disk 400,500  after recovery 400,600  total 1000
crash None          disk 400,600  after recovery 400,600  total 1000
```

The log stores new values, not "subtract 100", so replaying twice is harmless. Real logs also handle undo and partly written records.

**Write skew.** A hospital needs at least one doctor on call. Two doctors both ask to leave at the same moment. This small MVCC model compares snapshot isolation with a stricter check.

```python
class Conflict(Exception):
    pass

class Store:                                   # multi-version: old values are kept
    def __init__(self, data):
        self.clock = 0
        self.versions = {k: [(0, v)] for k, v in data.items()}

    def read(self, key, at):
        return [v for t, v in self.versions[key] if t <= at][-1]

class Tx:
    def __init__(self, store, serializable=False):
        self.store, self.start = store, store.clock
        self.serializable, self.reads, self.writes = serializable, set(), {}

    def get(self, key):
        self.reads.add(key)
        return self.writes.get(key, self.store.read(key, self.start))

    def put(self, key, value):
        self.writes[key] = value

    def commit(self):
        watched = set(self.writes) | (self.reads if self.serializable else set())
        for key in watched:                    # did someone commit since we started?
            if self.store.versions[key][-1][0] > self.start:
                raise Conflict(key)
        self.store.clock += 1
        for key, value in self.writes.items():
            self.store.versions[key].append((self.store.clock, value))

def go_off_call(tx, me):
    on_call = sum(tx.get(d) for d in ("asha", "ravi"))
    if on_call >= 2:                           # rule: at least one doctor stays on call
        tx.put(me, 0)

for serializable in (False, True):
    db = Store({"asha": 1, "ravi": 1})
    a, b = Tx(db, serializable), Tx(db, serializable)
    go_off_call(a, "asha")
    go_off_call(b, "ravi")
    a.commit()
    try:
        b.commit()
        result = "both committed"
    except Conflict:
        result = "second one aborted"
    left = db.read("asha", db.clock) + db.read("ravi", db.clock)
    level = "serializable" if serializable else "snapshot"
    print(f"{level:12}: {result}, doctors on call = {left}")
```

Output:

```text
snapshot    : both committed, doctors on call = 0
serializable: second one aborted, doctors on call = 1
```

They wrote different rows, so snapshot isolation saw no conflict. The stricter check also watches what each one **read**. An aborted transaction must be retried by your code.

**A tiny LSM tree.**

```python
DELETED = "<deleted>"
memtable, segments = {}, []               # segments: sorted, never modified, newest last
LIMIT = 3

def put(key, value):
    memtable[key] = value
    if len(memtable) >= LIMIT:            # flush: one sequential write of sorted data
        segments.append(dict(sorted(memtable.items())))
        memtable.clear()

def get(key):
    for looked, table in enumerate([memtable] + segments[::-1], start=1):
        if key in table:                  # newest wins
            value = table[key]
            return (None if value == DELETED else value), looked
    return None, len(segments) + 1

def compact():
    merged = {}
    for table in segments:                # oldest first, so newer values overwrite
        merged.update(table)
    segments[:] = [{k: v for k, v in sorted(merged.items()) if v != DELETED}]

for key, value in [("a", 1), ("b", 2), ("c", 3), ("a", 10), ("d", 4), ("e", 5),
                   ("b", DELETED), ("f", 6), ("g", 7)]:
    put(key, value)

def report(title):
    print(f"{title}: {len(segments)} segments, {sum(map(len, segments))} stored entries")
    for key in ("a", "b", "c", "z"):
        value, places = get(key)
        print(f"  get {key}: {str(value):4} (checked {places} places)")

report("before compaction")
compact()
report("after compaction")
```

Output:

```text
before compaction: 3 segments, 9 stored entries
  get a: 10   (checked 3 places)
  get b: None (checked 2 places)
  get c: 3    (checked 4 places)
  get z: None (checked 4 places)
after compaction: 1 segments, 6 stored entries
  get a: 10   (checked 2 places)
  get b: None (checked 2 places)
  get c: 3    (checked 2 places)
  get z: None (checked 2 places)
```

Deleting wrote a marker, a **tombstone**. A missing key is the most expensive read, so real engines keep a **Bloom filter** per file that can say "definitely not here".

## Where it is used

- **PostgreSQL and MySQL InnoDB** use B-trees with a log and MVCC.
- **RocksDB** and **Cassandra** use LSM trees, suited to heavy writing.
- **SQLite** has a WAL mode where readers and one writer work at the same time.
- **Message systems** such as Kafka are essentially a shared log. See [Queues and events](../04_software_engineering/queues_and_events.md).

## Choices and trade-offs

| | B-tree | LSM tree |
|---|---|---|
| Writes | Random page updates | Sequential, high throughput |
| Point reads | Predictable, one path | May check several files |
| Range scans | Very good | Merge across files |
| Background work | Vacuum or page cleanup | Compaction, which competes for disk |

Engineers describe this as three **amplifications**: bytes written, reads made and space used per byte of real data. Tuning usually lowers one by raising another.

## Common mistakes

1. **Read, change in code, write back.** Two requests both read 500. Use `UPDATE ... SET balance = balance - 100`, or lock the row with `SELECT ... FOR UPDATE`.
2. **Assuming the default level is serializable.** It is often not.
3. **No retry for serialization failures and deadlocks.** These are normal results. Retry the whole transaction.
4. **Long transactions.** They hold locks and stop old versions from being cleaned up.
5. **Calling an external service inside a transaction.** A rollback cannot take back an email or a payment.

## What strong engineers know

- **Find the invariant first.** Ask which rule spans several rows, such as "no double booking". Then choose a constraint, a lock or serializable isolation that protects it.
- **Durability settings are a business decision.** Relaxing `fsync` or replication waits raises throughput by accepting that recent commits can be lost. Someone should agree to that in writing.
- **The log is the database.** Tables and indexes are a convenient view of it. Replication, point-in-time recovery and change data capture all read the log.
- **Compaction and vacuum are part of your capacity.** They use disk and CPU when you are busiest if you let them fall behind. Watch their backlog, not only query latency.
- **A backup is real only after a restore.** Practise restoring to a point in time, and time it.

## Practice

1. **Make a lost update (30 min).** Extend the MVCC model so that two transactions add money to the same account, first without the conflict check. *Done when* you can show the lost amount and then prevent it.
2. **Deadlock and fix (1 hour).** In PostgreSQL or with two Python locks, make two transfers in opposite directions deadlock. *Done when* taking locks in a fixed order removes it.
3. **Persist the LSM tree (3 hours).** Write the log and each segment to files, and rebuild on start. *Done when* killing the process loses no acknowledged write.

## Check yourself

<details><summary>1. Why is appending to a log and flushing it faster than flushing the changed data pages?</summary>

The log is one sequential write of small records. Data pages are whole pages at scattered places, often many per transaction.
</details>

<details><summary>2. What is the difference between a lost update and write skew?</summary>

In a lost update both write the same item and one write disappears. In write skew they write different items, each based on data the other changed.
</details>

<details><summary>3. Under MVCC, why can a single forgotten open transaction fill a disk?</summary>

Versions that it might still need cannot be removed. Every later update keeps adding versions until that transaction ends.
</details>

<details><summary>4. Why does an LSM tree need tombstones?</summary>

Older files are never edited and may still hold the key. The newer marker hides it until compaction removes both.
</details>

<details><summary>5. A commit succeeded but the server's disk then died. Is the data safe?</summary>

Only if a copy of the log had reached another disk or machine before the commit was acknowledged. Durability on one disk covers crashes, not loss of the disk.
</details>

## Watch and read

- [Transactions: myths, surprises and opportunities](https://www.youtube.com/watch?v=5ZjhNTM8XU8), Martin Kleppmann. The best talk on what ACID and isolation really mean.
- [BetrFS: a right-optimized write-optimized file system](https://www.youtube.com/watch?v=fBt5NuNsoII), Microsoft Research. Advanced: why write-optimised trees behave as they do.
- [Architecture of a Database System](https://cs.dartmouth.edu/~cs61/Resources/Papers/fntdb07-architecture.pdf), Hellerstein, Stonebraker and Hamilton. How the parts fit.
- [A Critique of ANSI SQL Isolation Levels](https://arxiv.org/abs/cs/0701157). The paper that showed the standard's definitions fall short.

## Sources

Checked December 2026.

- [PostgreSQL: transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) (levels, anomalies, retries)
- [PostgreSQL: write-ahead logging](https://www.postgresql.org/docs/current/wal-intro.html) (the log rule, group commit, recovery)
- [PostgreSQL: routine vacuuming](https://www.postgresql.org/docs/current/routine-vacuuming.html) (old versions and transaction ID wraparound)
- [MySQL 8.4: InnoDB isolation levels](https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html) (default level)
- [SQLite: write-ahead logging](https://www.sqlite.org/wal.html) (concurrency and checkpoints)
- [Apache Cassandra: storage engine](https://cassandra.apache.org/doc/latest/cassandra/architecture/storage-engine.html) (commit log, memtable, SSTables, compaction)
- [RocksDB tuning guide](https://github.com/facebook/rocksdb/wiki/RocksDB-Tuning-Guide) (read, write and space amplification)
- [A Critique of ANSI SQL Isolation Levels](https://arxiv.org/abs/cs/0701157) (snapshot isolation and its anomalies)

_Last reviewed: 2026-12_
