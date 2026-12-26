# Spark and large-scale batch processing

> Processing data too big or too slow for one machine by splitting it into pieces, and paying as little as possible to move those pieces around.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [Working with data in Python](dataframes.md), [Distributed systems](../03_cs_core/distributed_systems.md) | [DEN302](../../03_majors/data_engineering/year_3/DEN302_batch_processing_with_spark/README.md) |

## What it is and why it exists

You must total two years of click logs by city. The files are bigger than your disk, and reading them on one machine would take all night.

**Batch processing** means running one job over a large, finished set of data, then stopping. To make it faster than one machine allows, you split the data into **partitions** (pieces) and let many machines, called **workers**, handle one piece each.

Splitting is easy when pieces are independent, such as filtering lines. It gets hard when rows that belong together sit on different machines. All of Mumbai's clicks are scattered across the cluster, and someone has to bring them together.

In 2004, Jeffrey Dean and Sanjay Ghemawat of Google described **MapReduce**: the programmer writes two functions, and the system does the splitting, the movement and the recovery from failed machines. **Apache Spark** keeps that idea and lets you chain many steps as ordinary code or SQL, planning them together and able to hold data in memory between steps.

## How it works

### Map, shuffle, reduce

```mermaid
flowchart LR
    subgraph M["Map: one task per input partition"]
        A["Block 1"]
        B["Block 2"]
        C["Block 3"]
    end
    subgraph R["Reduce: one task per output partition"]
        X["All rows for keys in bucket 1"]
        Y["All rows for keys in bucket 2"]
    end
    A -->|"shuffle"| X
    A -->|"shuffle"| Y
    B -->|"shuffle"| X
    B -->|"shuffle"| Y
    C -->|"shuffle"| X
    C -->|"shuffle"| Y
```

- **Map** reads one partition and emits `(key, value)` pairs. It needs no other machine.
- **Shuffle** sends every pair to the worker responsible for its key, usually chosen by `hash(key) % number_of_partitions`.
- **Reduce** combines all values for each key.

The shuffle is the expensive part. It writes to disk, turns objects into bytes and sends them over the network. Much of Spark tuning is about shuffling less, or shuffling more evenly.

### Lazy plans and stages

Spark code describes a result without computing it. **Transformations** such as `filter`, `join` and `groupBy` only add to a plan. An **action** such as `count` or writing a file runs it. Because Spark sees the whole plan first, it can drop unused columns, filter at the file reader and choose how to join.

The plan is a DAG, cut into **stages** at each shuffle. Within a stage, each partition is processed by one **task**, and several steps run back to back without moving data. A **driver** process plans and hands out tasks. **Executor** processes on the workers run them.

If a worker dies, Spark recomputes the lost partitions from the steps that created them. `cache()` keeps a result that you will use more than once, so it is not recomputed each time.

This PySpark job needs a Spark installation and data in storage, so it has no output:

```python
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("sales-by-city").getOrCreate()
orders = spark.read.parquet("s3a://example-shop/orders/")     # large
stores = spark.read.parquet("s3a://example-shop/stores/")     # small

result = (
    orders.where(F.col("day") >= "2026-01-01")
    .join(stores.hint("broadcast"), "store_id")
    .groupBy("city")
    .agg(F.sum("rupees").alias("rupees"))
)
result.explain()   # in the plan, "Exchange" marks a shuffle
result.write.mode("overwrite").parquet("s3a://example-shop/sales_by_city/")
```

### Joins

A join needs matching keys on the same machine. There are two main ways to arrange that:

| Strategy | What moves | Good when |
|---|---|---|
| **Broadcast join** | A full copy of the small table to every executor | One side fits in memory |
| **Sort-merge join** | Both tables are shuffled by the key, sorted, then merged | Both sides are large |

Spark broadcasts a table automatically when it estimates its size under 10 MB by default. The `broadcast` hint asks for it when the estimate is wrong or the table is a little larger.

### Skew

Real keys are uneven. One city, one seller or one `null` user ID can own most rows. All rows of one key go to one task, so one task runs for an hour while the others finish in a minute. This is **data skew**.

**Adaptive query execution** (AQE) helps. It changes the plan while the job runs, using the sizes measured after each shuffle. It is on by default since Spark 3.2. It can merge many tiny shuffle partitions, switch a sort-merge join to a broadcast join, and split oversized partitions in sort-merge joins. By default a partition counts as skewed when it is more than 5 times the median size and also above 256 MB. The current release line in December 2026 is Spark 4.3.

## Worked example

Map, shuffle and reduce from scratch, with one hot key. The partitioner uses `crc32` because Python's built-in `hash` of a string changes between runs.

```python
import random
import zlib
from collections import Counter

rng = random.Random(1)
CITIES = ["mumbai", "pune", "delhi", "surat", "indore", "kochi", "patna", "agra"]
WEIGHTS = [70, 6, 6, 4, 4, 4, 3, 3]                 # one city has most of the orders
# four input partitions, as if the file were split into four blocks
INPUT = [[(rng.choices(CITIES, WEIGHTS)[0], rng.randrange(100, 500)) for _ in range(2500)]
         for _ in range(4)]
REDUCERS = 4

def partition(key):
    return zlib.crc32(key.encode()) % REDUCERS       # same key, same reducer

def shuffle(map_outputs):
    boxes = [[] for _ in range(REDUCERS)]
    for output in map_outputs:
        for key, value in output:
            boxes[partition(key)].append((key, value))
    return boxes

def reduce_sum(records):
    totals = Counter()
    for key, value in records:
        totals[key] += value
    return totals

def show(title, boxes):
    sizes = [len(b) for b in boxes]
    print(f"{title:<22} records per reducer: {sizes}  total moved: {sum(sizes)}")

# 1. plain: every record crosses the network
boxes = shuffle(INPUT)
show("no combiner", boxes)
plain = sum((reduce_sum(b) for b in boxes), Counter())

# 2. combiner: each map task adds up its own records first
combined = shuffle([list(reduce_sum(part).items()) for part in INPUT])
show("with combiner", combined)
assert sum((reduce_sum(b) for b in combined), Counter()) == plain

# 3. when records cannot be combined (think of a join), split the hot key
def salted(part):
    return [(f"{k}#{i % 8}" if k == "mumbai" else k, v) for i, (k, v) in enumerate(part)]

spread = shuffle([salted(part) for part in INPUT])
show("hot key salted", spread)
stage_one = [list(reduce_sum(b).items()) for b in spread]
stage_two = shuffle([[(k.split("#")[0], v) for k, v in out] for out in stage_one])
show("second stage", stage_two)
assert sum((reduce_sum(b) for b in stage_two), Counter()) == plain

print("mumbai total:", plain["mumbai"], "all cities:", sum(plain.values()))
```

Output:

```text
no combiner            records per reducer: [0, 1350, 8000, 650]  total moved: 10000
with combiner          records per reducer: [0, 12, 12, 8]  total moved: 32
hot key salted         records per reducer: [1773, 3080, 2747, 2400]  total moved: 10000
second stage           records per reducer: [0, 3, 10, 2]  total moved: 15
mumbai total: 2096522 all cities: 2983595
```

Read the first line. Reducer 2 has 8,000 of 10,000 records and reducer 0 has none. With few distinct keys, hashing cannot spread load evenly, and more reducers would not split Mumbai.

The **combiner** (partial sums on the map side) moves 32 records and removes the problem, because a sum can be done in pieces. Spark does this for you in `groupBy().sum()`, and in the older RDD interface `reduceByKey` does it while `groupByKey` does not.

**Salting** is for work that cannot be pre-combined. Adding a small number to the hot key spreads it over several tasks, and a second step removes the number. In a join, the other table's matching rows must be copied once for every salt value.

## Where it is used

- **Warehouse and lakehouse jobs:** building large tables from raw files. See [lakehouse](lakehouse.md).
- **Log and event processing:** sessions, daily totals, deduplication over billions of rows.
- **Machine learning data preparation:** features and training sets over long histories.
- **Search indexing:** building an index from a large set of documents.
- **Backfills:** recomputing years of history after a logic change, usually started by an [orchestrator](pipelines_and_orchestration.md).

## Choices and trade-offs

| Tool | Gives you | Costs you |
|---|---|---|
| SQL in your warehouse | Nothing new to run | Less control, cost follows usage |
| DuckDB or Polars on one machine | Very fast to start, easy to debug | Bounded by that machine |
| Spark | Scales out, survives worker failures, batch and streaming | Cluster setup, memory tuning, slower feedback |
| Shell tools on files | Nothing to install, streams through data | Awkward for joins and complex logic |

**When you do not need Spark.** A single server can hold a lot of memory, and DuckDB can also spill to disk to handle data larger than that memory. In a well-known 2014 article, Adam Drake processed about 3.5 GB of chess game records with a shell pipeline in seconds, against minutes for a Hadoop cluster job he compared it with. Start on one machine. Move to a cluster when the data no longer fits your time budget there, and you have measured that.

## Common mistakes

1. **Calling `collect()` on a big result.** It brings every row to the driver, which runs out of memory.
2. **Ignoring the plan.** Run `explain()` and count the `Exchange` steps. Surprising ones often come from an unneeded `distinct` or `repartition`.
3. **Writing row-by-row Python functions.** A Python UDF (user defined function) moves data out of Spark's engine and hides the logic from the optimiser. Use built-in functions when one exists.
4. **Too many or too few partitions.** Thousands of tiny ones waste time on scheduling. A few huge ones spill to disk. The default for shuffle partitions is 200, which AQE can reduce but which may be too low to begin with for very large data.
5. **Caching everything.** Cache only what is reused, and `unpersist()` it afterwards.
6. **Writing millions of tiny files.** The next job spends its time listing and opening them.

## What strong engineers know

- **Find the slow stage, then the slow task.** In the Spark web UI, compare the longest task in a stage with the median one. A large gap means skew. All tasks slow means too much work per task or a slow source.
- **Skew often comes from bad values.** A huge `null`, `0` or `"unknown"` key is common. Filter it out before the join or handle it separately, which is better than any tuning setting.
- **Write output so a retry is harmless.** Jobs fail halfway. Overwrite a whole partition or commit through a table format, and never append blindly to a shared folder.
- **The cheapest data is the data you do not read.** Partition files by a column you filter on, such as date, select only needed columns, and use a columnar format. This often beats doubling the cluster.
- **Cluster time is money, so measure in cost.** A job that runs twice as fast on four times the machines costs twice as much. Choose from the deadline and the bill together.

## Practice

1. **Break the hash (30 min).** In the worked example, change `REDUCERS` to 8 and then 100. *Done when* you can explain why the largest reducer does not shrink below Mumbai's share without salting.
2. **Build a join (1.5 hours).** Extend the code with a small table of city populations. Implement both a broadcast join and a shuffle join. *Done when* both give identical rows and you can state how many records each moved.
3. **Read a real plan (1 hour).** Install PySpark on your own machine if you can, run a group by and a join, and call `explain()`. *Done when* you can point at each shuffle and name the join strategy.

## Check yourself

<details><summary>1. Why is <code>filter</code> cheap and <code>groupBy</code> often expensive?</summary>

A filter works on each partition alone. A group by needs all rows of a key in one place, so data is shuffled.
</details>

<details><summary>2. Nothing happens when you run a line that joins two tables. Why?</summary>

Transformations are lazy. Spark records the step and computes it only when an action asks for a result.
</details>

<details><summary>3. When is a broadcast join a bad idea?</summary>

When the "small" table is not small. Every executor holds a full copy, so memory runs out and sending it costs more than a shuffle.
</details>

<details><summary>4. 199 tasks finish in 20 seconds and one runs for 30 minutes. Will adding machines help?</summary>

No. That task holds one partition and runs on one core. Find the hot key, then filter it, salt it or let adaptive execution split it in a join.
</details>

<details><summary>5. Why can a combiner be used for a sum but not directly for a median?</summary>

Sums of parts add up to the whole sum. The median of partial medians is not the median of all values, so the values must be brought together or approximated.
</details>

## Watch and read

- [MapReduce: Simplified Data Processing on Large Clusters](https://research.google/pubs/mapreduce-simplified-data-processing-on-large-clusters/), Dean and Ghemawat. The paper, very readable.
- [MIT 6.5840 schedule, Spring 2026](https://pdos.csail.mit.edu/6.824/schedule.html). A distributed systems course that opens with MapReduce and a lab to build it.
- [Bringing the Unix Philosophy to Big Data](https://www.youtube.com/watch?v=S0mviKhVmBI), Bryan Cantrill. Map and reduce seen as ordinary command line tools run next to the data.
- [Command-line Tools can be 235x Faster than your Hadoop Cluster](https://adamdrake.com/command-line-tools-can-be-235x-faster-than-your-hadoop-cluster.html), Adam Drake. Read before asking for a cluster.

## Sources

Checked December 2026.

- [Apache Spark: news and releases](https://spark.apache.org/news/index.html) (4.3.0, October 2026)
- [Spark documentation: performance tuning](https://spark.apache.org/docs/latest/sql-performance-tuning.html) (AQE, skew, broadcast, defaults)
- [Spark documentation: RDD programming guide](https://spark.apache.org/docs/latest/rdd-programming-guide.html) (lazy transformations, shuffle cost, caching, recomputation)
- [Spark documentation: EXPLAIN](https://spark.apache.org/docs/latest/sql-ref-syntax-qry-explain.html) (`Exchange` in plans)
- [DuckDB documentation: Tuning Workloads](https://duckdb.org/docs/2.0/guides/performance/how_to_tune_workloads.html) (spilling to disk)
- [Google Research: MapReduce: Simplified Data Processing on Large Clusters](https://research.google/pubs/mapreduce-simplified-data-processing-on-large-clusters/)
- [Adam Drake: Command-line Tools can be 235x Faster than your Hadoop Cluster](https://adamdrake.com/command-line-tools-can-be-235x-faster-than-your-hadoop-cluster.html)

_Last reviewed: 2026-12_
