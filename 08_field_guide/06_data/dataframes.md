# Working with data in Python: pandas, Polars and DuckDB

> Tables in your program: filter, join and summarise millions of rows without writing the loops yourself.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 30 minutes | [Python](../02_programming/python.md), [Relational databases and SQL](../03_cs_core/relational_databases.md) | [DSC303](../../03_majors/data_science/year_3/DSC303_data_wrangling_at_scale_pandas_polars_and_spark/README.md) |

## What it is and why it exists

You have a file with ten million orders and want total sales per city. A Python `for` loop over dictionaries works, but it is slow and uses a lot of memory, and you have to write the grouping yourself.

A **dataframe** is a table held by your program: named columns, each with one data type, and rows across them. Operations work on whole columns at once.

Three tools are common:

- **pandas:** the long-established dataframe library. A huge amount of code, tutorials and other libraries expect it.
- **Polars:** a newer dataframe library written in Rust, with a query optimiser and multi-core execution.
- **DuckDB:** an analytical database that runs inside your Python process. You write SQL, directly over files or dataframes. No server is needed.

The same ideas sit under all three, and under [Spark](spark_and_batch.md) too.

## How it works

### Columns, not rows

```mermaid
flowchart TD
    T["Table: order_id, city, amount"] --> R["Row layout: 1, Pune, 250, then 2, Delhi, 900"]
    T --> C["Column layout: 1, 2, 3, then Pune, Delhi, Pune, then 250, 900, 120"]
    R --> R1["Good for reading or changing one whole record"]
    C --> C1["Good for scanning a few columns of many rows"]
```

In a **columnar** layout, the values of one column sit next to each other in memory, all with the same type. Summing `amount` touches only that column, compresses well, and suits the CPU cache.

**Vectorised** means one instruction from you runs a compiled loop over a whole column. This sample needs numpy:

```python
import numpy as np

city = np.array(["Pune", "Delhi", "Pune", "Kochi", "Delhi", "Pune"])   # one array per column
amount = np.array([250, 900, 120, 400, 150, 80], dtype=np.int64)

big = amount >= 150                        # vectorised: no Python loop
print(big)
names, codes = np.unique(city[big], return_inverse=True)
totals = np.bincount(codes, weights=amount[big])
print({str(n): int(t) for n, t in zip(names, totals)})

small = np.array([100, 120], dtype=np.int8)
print("int8 overflow:", (small + small).tolist())
print("NaN == NaN:", bool(np.nan == np.nan))
```

Output:

```text
[ True  True False  True  True False]
{'Delhi': 1050, 'Kochi': 400, 'Pune': 250}
int8 overflow: [-56, -16]
NaN == NaN: False
```

The last two lines are traps. A small integer type wraps around silently, and `NaN` (not a number, often used for "missing") is not equal to itself. Each tool treats overflow and missing values a little differently, so check yours.

### Group by and join

A **group by** is three steps: split the rows by a key, apply a summary to each group, combine the results.

A **join** matches rows of two tables on a key. The usual method is a **hash join**: build a lookup table from the smaller side, then probe it once for each row of the other side.

### Lazy evaluation

In **eager** mode, each line runs at once and creates a new intermediate table. In **lazy** mode, your lines only describe the query. Nothing runs until you ask for the result, so the library can see the whole plan and improve it.

```mermaid
flowchart LR
    Q["Your query: read, join, filter, group"] --> O["Optimiser"]
    O --> P["Predicate pushdown: filter while reading"]
    O --> J["Projection pushdown: read only needed columns"]
    P --> X["Run in chunks on all cores"]
    J --> X
    X --> R["Result"]
```

A **predicate** is a filter condition. **Projection** means choosing columns. With Parquet files, which store data by column with statistics for each block, both can avoid reading most of the file. See [lakehouse](lakehouse.md).

**Arrow** is a standard columnar memory format from the Apache project. Libraries that understand it can pass tables to each other with little or no copying.

### Data larger than memory

You rarely need every row at once. Read a chunk, update running totals, throw the chunk away. Engines that work this way are called **streaming** or **out of core**.

```python
import csv, io, random
from collections import Counter

rng = random.Random(1)
cities = ["Delhi", "Kochi", "Pune"]
lines = ["order_id,city,amount,note"] + [
    f"{i},{rng.choice(cities)},{rng.randint(50, 500)},text we never need" for i in range(100_000)]
big_file = io.StringIO("\n".join(lines))              # stands in for a file on disk

def chunks(handle, columns, size=10_000):
    batch = []
    for row in csv.DictReader(handle):
        batch.append([row[c] for c in columns])       # keep only the needed columns
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch

totals, count, largest = Counter(), 0, 0
for batch in chunks(big_file, ["city", "amount"]):    # one chunk in memory at a time
    count += 1
    largest = max(largest, len(batch))
    for city, amount in batch:
        if int(amount) >= 400:                        # filter as early as possible
            totals[city] += int(amount)               # keep only running totals

print(f"chunks: {count}, most rows held at once: {largest:,}")
print(dict(sorted(totals.items())))
```

Output:

```text
chunks: 10, most rows held at once: 10,000
{'Delhi': 3289956, 'Kochi': 3331467, 'Pune': 3303450}
```

Sums and counts combine easily across chunks. A median or a sort needs more: the engine must spill partial results to disk.

## Worked example

**Question:** for orders of 400 or more, what is the total per city? The same question in three tools. Each needs its own library installed and two Parquet files, so no output is shown.

pandas:

```python
import pandas as pd

orders = pd.read_parquet("orders.parquet", columns=["customer", "amount"])
customers = pd.read_parquet("customers.parquet", columns=["customer", "city"])

result = (
    orders[orders["amount"] >= 400]
    .merge(customers, on="customer", how="left", validate="many_to_one")
    .groupby("city", as_index=False, dropna=False)
    .agg(total=("amount", "sum"))
)
```

Polars, lazy:

```python
import polars as pl

result = (
    pl.scan_parquet("orders.parquet")                 # nothing is read yet
    .filter(pl.col("amount") >= 400)
    .join(pl.scan_parquet("customers.parquet"), on="customer", how="left")
    .group_by("city")
    .agg(pl.col("amount").sum().alias("total"))
    .sort("city")
    .collect()                                        # now it runs
)
```

DuckDB:

```python
import duckdb

result = duckdb.sql("""
    SELECT c.city, SUM(o.amount) AS total
    FROM 'orders.parquet' AS o
    LEFT JOIN 'customers.parquet' AS c USING (customer)
    WHERE o.amount >= 400
    GROUP BY c.city
    ORDER BY c.city
""").df()                                             # .pl() gives a Polars frame
```

Two details in the pandas version matter. `validate` makes it stop with an error if a customer appears twice on the right side. `dropna=False` keeps orders with no city, which pandas would otherwise remove from the result without a message. In Polars and DuckDB, check that the customer key is unique before you join.

**Why validate?** Here is what a duplicate key does.

```python
from collections import defaultdict

orders = [(1, "c1", 250), (2, "c2", 900), (3, "c1", 120), (4, "c9", 400)]   # id, customer, amount
customers = [("c1", "Pune"), ("c2", "Delhi"), ("c2", "Mumbai")]             # c2 appears twice

def left_join(left, right, key):
    lookup = defaultdict(list)                 # build a hash table on the smaller side
    for k, value in right:
        lookup[k].append(value)
    for row in left:                           # probe it once per row of the other side
        for value in lookup.get(row[key], [None]):
            yield (*row, value)

joined = list(left_join(orders, customers, key=1))
totals = defaultdict(int)                      # group by city, keeping one running sum each
for _, _, amount, city in joined:
    totals[city] += amount

print("rows before and after the join:", len(orders), len(joined))
print("real total:", sum(o[2] for o in orders), "  total after join:", sum(totals.values()))
print(dict(totals))
```

Output:

```text
rows before and after the join: 4 5
real total: 1670   total after join: 2570
{'Pune': 370, 'Delhi': 900, 'Mumbai': 900, None: 400}
```

One duplicated customer added 900 to the company's sales. No error appeared.

**Missing keys** behave differently in SQL, which keeps them as their own group. In the output, the first line has an empty city.

```sql
CREATE TABLE orders(id INT, customer TEXT, amount INT);
INSERT INTO orders VALUES (1,'c1',250), (2,'c2',900), (3,'c1',120), (4,NULL,400);
CREATE TABLE customers(customer TEXT, city TEXT);
INSERT INTO customers VALUES ('c1','Pune'), ('c2','Delhi');

SELECT c.city, COUNT(*), SUM(o.amount)
FROM orders o LEFT JOIN customers c ON o.customer = c.customer
GROUP BY c.city ORDER BY c.city;

-- NULL is never equal to anything, not even NULL
SELECT COUNT(*) FROM orders WHERE customer = NULL;
SELECT COUNT(*) FROM orders WHERE customer IS NULL;
```

Output:

```text
|1|400
Delhi|1|900
Pune|2|370
0
1
```

## Where it is used

- **Analysis notebooks:** loading, cleaning and plotting, the daily work of [data analysis](data_analysis.md).
- **Feature preparation** for machine learning, before the data reaches a model.
- **Small pipelines:** a scheduled script that reads files, transforms them and writes Parquet. See [pipelines and orchestration](pipelines_and_orchestration.md).
- **Querying files in place:** DuckDB can run SQL over Parquet and CSV files without loading them into a database first.
- **Tests and CI:** checking data quality rules on a sample before a release.

### What changed recently

If you learned these tools earlier, check your habits:

- **pandas 3.0** (January 2026) made **Copy-on-Write** the rule: a filtered or selected result behaves as a copy, so chained assignment such as `df[mask]["col"] = 0` no longer changes `df`. Use `df.loc[mask, "col"] = 0`. Text columns now get a `str` type instead of `object`.
- **Polars 2.0** (October 2026) runs lazy queries on its streaming engine by default. Do not assume row order after a join or group by. Sort, or set `maintain_order`.
- **DuckDB 2.0** (October 2026) is a long-term support release. By default, new database files it creates cannot be opened by 1.x versions.

## Choices and trade-offs

| Tool | Choose it when | Watch out for |
|---|---|---|
| pandas | Data fits comfortably in memory and other libraries expect pandas | Memory use, and eager execution of every step |
| Polars | Larger data on one machine, pipelines you want optimised | A different API, and no row index as in pandas |
| DuckDB | You think in SQL, or data sits in many files | Built for analysis, not for many small writes by many users |
| A database server such as PostgreSQL | Many users and applications share changing data | Setup and operation |
| Spark | Data or compute is beyond one large machine | A cluster, slower startup, more to debug |

You can mix them: clean with Polars, query with DuckDB, hand a small result to a plotting library through pandas. One modern machine handles far more than many teams expect, so try it before building a cluster.

## Common mistakes

1. **Looping over rows** with `iterrows` or `apply` when a column expression exists. It is often many times slower.
2. **Joining without checking keys.** Compare row counts before and after, or use `validate` in pandas.
3. **Losing missing keys** in a pandas group by, because `dropna` defaults to `True`.
4. **Reading every column.** Name the columns you need, especially with Parquet.
5. **Using floats for money.** Rounding errors add up. Store integer paise or a decimal type.
6. **Running notebook cells out of order.** The variables no longer match the code you see. Restart and run everything before trusting a result.
7. **Mixing time zones.** Store timestamps in UTC and convert for display.

## What strong engineers know

- **Estimate memory before loading.** A CSV can take several times its file size in memory, depending on types and text columns. Check types, use categories for repeated strings, and load a sample first.
- **Read the query plan.** `explain` in Polars and `EXPLAIN` in DuckDB show whether your filter reached the file scan. A function written in Python inside a lazy query usually blocks that and runs one row or batch at a time.
- **Types are a contract.** Declare them when reading. An ID column guessed as a number loses leading zeros, and one odd value can turn a numeric column into text.
- **The join is where numbers go wrong.** Know the grain of both sides (what one row means) before you join, and aggregate to the right grain first.
- **Test transforms with tiny tables.** Five handmade rows with a duplicate, a missing value and an empty group find more bugs than a look at ten million rows.

## Practice

1. **Build group by (45 min).** Write `group_by(rows, key, column)` in plain Python that returns count, sum and mean. *Done when* it agrees with the same query in SQLite, including rows with a missing key.
2. **Three tools, one question (2 hours).** Pick any public CSV and answer one question with pandas, Polars and DuckDB. *Done when* all three give the same numbers and you can explain any difference.
3. **Go past memory (half a day).** Generate a file larger than your free memory allows for a simple load, then total it by group using chunks or a streaming engine. *Done when* you watch memory stay flat while it runs.

## Check yourself

<details><summary>1. Why is a columnar layout good for "average price of all products"?</summary>

Only the price column has to be read, and its values sit together with one type, which suits compression and the CPU.
</details>

<details><summary>2. A lazy query reads a huge Parquet file, filters to one day and selects two columns. What can the optimiser do?</summary>

Skip blocks whose statistics show they cannot contain that day, and read only the needed columns. These are predicate and projection pushdown.
</details>

<details><summary>3. After a left join the row count grew. What does that mean?</summary>

A key appears more than once in the right table. Each matching left row was repeated.
</details>

<details><summary>4. Why can a sum be computed in chunks more easily than a median?</summary>

Sums of chunks add up to the total sum. The median of chunk medians is not the overall median, so the engine needs the values sorted or a good approximation.
</details>

<details><summary>5. In pandas 3, why does `df[df["a"] > 1]["b"] = 0` leave `df` unchanged?</summary>

The first selection behaves as a copy, so the assignment changes that temporary object. Use one step: `df.loc[df["a"] > 1, "b"] = 0`.
</details>

## Watch and read

- [DuckDB, the SQLite for analytics](https://www.youtube.com/watch?v=PFUZlNQIndo), Mark Raasveldt, CMU Database Group. Why a database inside your process makes sense, from one of its creators.
- [I don't like notebooks](https://www.youtube.com/watch?v=7jiPeIFXb6U), Joel Grus. Hidden state and other traps, worth knowing even if you love notebooks.
- [I Like Notebooks](https://www.youtube.com/watch?v=9Q6sLbz37gk), Jeremy Howard. The case for the other side.
- [Polars user guide: lazy API](https://docs.pola.rs/user-guide/concepts/lazy-api/).

## Sources

Checked December 2026.

- [pandas 3.0.0 release notes](https://pandas.pydata.org/docs/whatsnew/v3.0.0.html)
- [pandas user guide: group by](https://pandas.pydata.org/docs/user_guide/groupby.html) (missing keys are dropped by default)
- [pandas: merge](https://pandas.pydata.org/docs/reference/api/pandas.merge.html) (`validate`)
- [Polars: release of Polars 2.0](https://pola.rs/posts/release-polars-2/)
- [Polars: upgrading to 2.0](https://docs.pola.rs/releases/upgrade/2/)
- [Polars user guide: lazy query optimisations](https://docs.pola.rs/user-guide/lazy/optimizations/)
- [DuckDB release calendar](https://duckdb.org/release_calendar)
- [DuckDB: migrating to 2.0](https://duckdb.org/docs/2.0/operations_manual/migration) (storage format)
- [DuckDB: querying Parquet files](https://duckdb.org/docs/2.0/guides/file_formats/query_parquet)
- [DuckDB: tuning workloads](https://duckdb.org/docs/2.0/guides/performance/how_to_tune_workloads.html) (larger than memory processing)
- [DuckDB: Python data ingestion and conversion](https://duckdb.org/docs/current/clients/python/conversion)
- [Apache Arrow columnar format](https://arrow.apache.org/docs/format/Columnar.html)

_Last reviewed: 2026-12_
