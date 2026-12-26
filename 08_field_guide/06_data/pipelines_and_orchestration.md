# Data pipelines and orchestration

> Moving and reshaping data on a schedule, so that it still comes out right after failures, reruns and late arrivals.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Data modelling and warehousing](data_modeling_warehousing.md), [Algorithms](../03_cs_core/algorithms.md) | [DEN304](../../03_majors/data_engineering/year_3/DEN304_orchestration_and_pipelines_airflow_and_dagster/README.md), [DEN401](../../03_majors/data_engineering/year_4/DEN401_data_quality_observability_and_data_contracts/README.md) |

## What it is and why it exists

A script copies yesterday's orders into a reporting table every night. It works for a month. Then the source times out at 2 a.m. and nothing runs. You run it by hand in the morning, and it had half finished, so some orders are now in the table twice. The next week a developer renames a column and the dashboard shows zero revenue.

A **data pipeline** is a series of steps that moves data from sources to places where it is used. **Orchestration** is the job of running those steps: in the right order, at the right time, with retries, and with a record of what happened.

Three words appear everywhere:

- **Task:** one step, such as "extract orders".
- **DAG** (directed acyclic graph): tasks plus arrows saying which must finish first. "Acyclic" means no arrow path leads back to its start.
- **Run:** one execution of the DAG, usually for one slice of data such as one day.

Two orders of work are common. In **ETL** (extract, transform, load) you change the data before loading it into the target. In **ELT** (extract, load, transform) you load the raw data first and transform it inside the warehouse with SQL. ELT keeps the raw copy, so you can redo a transformation without asking the source again. ETL is still right when data must be cleaned or masked before it may be stored.

## How it works

```mermaid
flowchart LR
    E1["Extract orders"] --> T["Join and clean"]
    E2["Extract customers"] --> T
    T --> Q{"Quality checks pass?"}
    Q -->|"yes"| L["Load into the warehouse"]
    Q -->|"no"| A["Stop and alert"]
    L --> R["Refresh reports"]
```

An orchestrator reads this graph, starts every task whose inputs are ready, runs independent tasks at the same time, retries failures and keeps logs. It should not do heavy data work itself. It tells a warehouse or a cluster to do it.

### Idempotent tasks

A task is **idempotent** if running it twice with the same input leaves the same result as running it once. This is the most important property of a pipeline, because retries and reruns will happen.

| Way of writing | Run twice | Idempotent |
|---|---|---|
| Append with `INSERT` | Rows are doubled | No |
| Replace the whole table | Same table | Yes, but slow for large history |
| Delete one day's rows, then insert them, in one transaction | Same rows | Yes |
| Upsert on a unique key | Same rows | Yes, if the key is truly unique |

Two habits follow. A task must take its date range from the run, never from the clock. `today()` inside a task means a rerun next week reads different data. And a task should write one slice, so that replacing the slice is safe.

A **backfill** creates runs for past dates, for example after adding a new column or fixing a bug. With idempotent, date-sliced tasks a backfill is routine. Without them it is a risky manual job.

### Apache Airflow 3

Airflow is a widely used open-source orchestrator. You write the DAG in Python. The release current in December 2026 is 3.4.1. This block needs a running Airflow installation, so it has no output:

```python
from datetime import datetime
from airflow.sdk import dag, task, CronDataIntervalTimetable

@dag(
    schedule=CronDataIntervalTimetable("0 0 * * *", timezone="UTC"),
    start_date=datetime(2026, 3, 1),
    catchup=False,
    default_args={"retries": 2},
)
def daily_orders():
    @task
    def extract(**context):
        start = context["data_interval_start"]      # from the run, not from the clock
        end = context["data_interval_end"]
        return f"/data/raw/orders_{start:%Y-%m-%d}.csv"   # read [start, end) and write here

    @task
    def load(path: str):
        ...                                          # replace that day's partition

    load(extract())

daily_orders()
```

Passing the return value of `extract` to `load` also creates the arrow between them. Pass small things such as a file path, not the data itself.

Note the explicit timetable. In Airflow 3, a plain cron string (and `@daily`) by default gives a run that is a point in time: its `data_interval_start` and `data_interval_end` are both the trigger time. If your task means "the day that just ended", ask for a data interval, as above.

For backfills there is a command:

```bash
airflow backfill create --dag-id daily_orders --from-date 2026-03-01 --to-date 2026-03-07
```

Airflow 3 can also schedule by data: a DAG can run when another task updates an **asset**, instead of at a fixed hour. This removes the guess of "the upstream job is usually done by 3 a.m."

### Dagster: assets first

Dagster turns the view around. You declare the **assets** you want to exist (tables, files, models) and the functions that compute them. The dependency graph comes from which asset uses which:

```python
import dagster as dg

@dg.asset
def raw_orders() -> None: ...

@dg.asset(deps=[raw_orders])
def daily_sales() -> None: ...
```

It needs the `dagster` package. A task-first view answers "did the job run?". An asset-first view answers "is this table up to date?", which is what a user of the data asks.

### Quality, contracts and lineage

A **data quality check** is a query that looks for bad data: missing keys, duplicates, negative prices, a row count far from normal. Put it between the transform and the publish step, so bad data stops there.

A **data contract** is a written agreement between the team that produces data and the teams that use it: column names and types, meaning, freshness, who to contact, and how changes are announced. The Open Data Contract Standard describes such a contract as a YAML file. A contract helps only if something checks it automatically, for example in the producer's build.

**Lineage** is the map of which tables and jobs produced which. It answers two urgent questions: "this number is wrong, where did it come from?" and "if I change this column, what breaks?" OpenLineage is an open framework for collecting this information from different tools.

## Worked example

A tiny orchestrator: a DAG, retries, a quality check, one transaction per load and a backfill. Python's `graphlib` does the ordering.

```python
import sqlite3
from graphlib import TopologicalSorter

# what the source system holds for each day: (order_id, rupees)
SOURCE = {
    "2026-03-01": [("o1", 500), ("o2", 250)],
    "2026-03-02": [("o3", 900)],
    "2026-03-03": [("o4", 1200), ("o5", -300)],     # a bad row
}

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE sales (day TEXT, order_id TEXT, rupees INTEGER)")
network_calls = {}

def extract(day, box):
    network_calls[day] = network_calls.get(day, 0) + 1
    if day == "2026-03-02" and network_calls[day] == 1:      # fails once, then works
        raise ConnectionError("source timed out")
    box["rows"] = list(SOURCE[day])

def check(day, box):
    ids = [order_id for order_id, _ in box["rows"]]
    if not ids:
        raise ValueError("no rows")
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate order_id")
    if any(rupees < 0 for _, rupees in box["rows"]):
        raise ValueError("negative amount")

def load(day, box):
    with db:                                                  # one transaction: all or nothing
        db.execute("DELETE FROM sales WHERE day = ?", (day,))
        db.executemany("INSERT INTO sales VALUES (?, ?, ?)",
                       [(day, order_id, rupees) for order_id, rupees in box["rows"]])

def report(day, box):
    box["total"] = db.execute("SELECT SUM(rupees) FROM sales WHERE day = ?", (day,)).fetchone()[0]

TASKS = {"extract": extract, "check": check, "load": load, "report": report}
NEEDS = {"extract": [], "check": ["extract"], "load": ["check"], "report": ["load"]}  # the DAG

def run(day, retries=2):
    box, state = {}, {}
    for name in TopologicalSorter(NEEDS).static_order():
        if any(state[up] != "ok" for up in NEEDS[name]):
            state[name] = "skipped"
            continue
        for attempt in range(1, retries + 2):
            try:
                TASKS[name](day, box)
                state[name] = "ok"
                break
            except Exception as error:
                print(f"  {day} {name} attempt {attempt} failed: {error}")
                state[name] = "failed"
                if isinstance(error, ValueError):             # bad data: retrying will not help
                    break
    print(day, " ".join(f"{n}={s}" for n, s in state.items()), "total:", box.get("total", "-"))

def table():
    return db.execute("SELECT COUNT(*), SUM(rupees) FROM sales").fetchone()

print("backfill of three days")
for day in SOURCE:
    run(day)
print("rows, rupees:", table())

print("source fixed, rerun the bad day, then rerun a good day")
SOURCE["2026-03-03"] = [("o4", 1200)]
run("2026-03-03")
run("2026-03-01")
print("rows, rupees:", table())

print("the same reload written as a plain append")
db.execute("INSERT INTO sales SELECT * FROM sales WHERE day = '2026-03-01'")
print("rows, rupees:", table())
```

Output:

```text
backfill of three days
2026-03-01 extract=ok check=ok load=ok report=ok total: 750
  2026-03-02 extract attempt 1 failed: source timed out
2026-03-02 extract=ok check=ok load=ok report=ok total: 900
  2026-03-03 check attempt 1 failed: negative amount
2026-03-03 extract=ok check=failed load=skipped report=skipped total: -
rows, rupees: (3, 1650)
source fixed, rerun the bad day, then rerun a good day
2026-03-03 extract=ok check=ok load=ok report=ok total: 1200
2026-03-01 extract=ok check=ok load=ok report=ok total: 750
rows, rupees: (4, 2850)
the same reload written as a plain append
rows, rupees: (6, 3600)
```

Three things to notice. The timeout was retried and the bad row was not, because a retry cannot fix data. The bad day published nothing, not even its one good row. And rerunning 1 March changed nothing, while the plain append added 750 rupees that were never earned.

A real orchestrator adds what is missing here: a scheduler, waiting between retries, parallel workers, saved state, alerts and a web page.

## Where it is used

- **Warehouse loading.** Nightly or hourly runs that feed the facts and dimensions of a [data model](data_modeling_warehousing.md).
- **Machine learning.** Building training data, retraining and scoring are pipelines with the same rules.
- **Copying databases.** Change data capture streams each change from an application database, often through [Kafka](kafka_and_streaming.md).
- **Regular reports and exports.** Invoices, settlement files, regulatory submissions, where running twice by mistake is costly.
- **Search and recommendation indexes.** Rebuilt on a schedule from the main data.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| `cron` and a script | Almost nothing to run or learn | No retries, history or dependencies unless you write them |
| A self-hosted orchestrator | Retries, backfills, a view of every run | A service to deploy, secure and upgrade |
| A managed orchestrator | Less operational work | A bill and some limits |
| Task-first (classic Airflow) | Fits any kind of job | The data produced is implicit |
| Asset-first (Dagster, Airflow assets) | Freshness and lineage are clear | You must model your outputs |
| Full reload | Simple and self-correcting | Too slow or costly as history grows |
| Incremental load | Fast | Must handle late and changed rows |

Start small. One script that is idempotent, logs clearly and alerts on failure beats a large platform that nobody understands. Move to an orchestrator when jobs depend on each other, or when you have rerun something by hand more than twice.

For incremental loads you need a way to find new rows. A column such as `updated_at` works if every write sets it, but it never shows deleted rows. Reading the database's change log catches deletes too, at the price of more machinery.

## Common mistakes

1. **Appending without a key.** The first retry duplicates data.
2. **Using the current time inside a task.** Reruns and backfills then process the wrong slice.
3. **Heavy work in the DAG file.** Airflow parses these files again and again, so database calls or large imports at the top level slow everything.
4. **Passing data between tasks through memory or local disk.** The next task may run on another machine. Write to shared storage and pass the location.
5. **Alerting on every retry.** People stop reading alerts. Alert when data is late or wrong.
6. **Checking only that the job succeeded.** A job can succeed and load zero rows.
7. **One giant task.** A failure at minute 55 repeats all 55 minutes, and you cannot tell which part broke.

## What strong engineers know

- **Design the rerun before the first run.** Ask "what happens if this runs twice, or for last March?" The answer decides the keys, the partitioning and the write method, which are hard to change later.
- **Late data is normal.** Orders from yesterday evening can arrive this morning. Reprocess a few recent days on every run, or your totals will be slightly low for ever and nobody will know why.
- **Write, check, then publish.** Load into a staging table, run the checks there, and swap or copy into the public table only if they pass. Readers then never see a half-built or bad table.
- **Upstream changes cause the worst incidents.** A renamed column or a new status value often does not crash anything. It silently changes numbers. Checks on schema and allowed values, plus a contract with the producer, catch this.
- **Freshness is a promise with a number.** "Sales data for yesterday is ready by 7 a.m." can be measured and alerted on. "The pipeline should be fast" cannot.

## Practice

1. **Branch the DAG (45 min).** Add an `extract_customers` task and a join that needs both extracts. *Done when* a failure in either extract skips the join and everything after it.
2. **Stage and publish (1 hour).** Load into `sales_staging`, check it there, then copy to `sales` in one transaction. *Done when* a failing check leaves `sales` unchanged.
3. **Persist run state (2 hours).** Record each task's day and result in a table, and on restart run only what has not succeeded. *Done when* killing the script halfway and starting again gives the same final totals.

## Check yourself

<details><summary>1. Why is "delete the day, then insert" safe only inside one transaction?</summary>

Without it, a crash after the delete leaves the day empty, and readers can see the gap. A transaction makes both changes visible together or not at all.
</details>

<details><summary>2. A task failed because the source returned a duplicate key. Should the orchestrator retry it three times?</summary>

Usually not. The same input gives the same error. Retries help with temporary faults such as timeouts. Bad data needs a person or a rule that sets the bad rows aside.
</details>

<details><summary>3. What is the difference between ETL and ELT, and why keep raw data?</summary>

They differ in whether data is transformed before or after it is loaded into the target. A raw copy lets you fix a transformation and rebuild without the source, which may have changed by then.
</details>

<details><summary>4. A DAG has <code>schedule="@daily"</code> in Airflow 3 and the task reads rows between <code>data_interval_start</code> and <code>data_interval_end</code>. It loads nothing. Why?</summary>

By default both values are the trigger time, so the range is empty. Use a data interval timetable.
</details>

<details><summary>5. What question does lineage answer that logs do not?</summary>

Which tables and reports depend on this one, and which sources feed it. Logs tell you what one run did.
</details>

## Watch and read

- [Apache Airflow: core concepts, Dags](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html). The model of tasks, dependencies and runs.
- [Apache Airflow: best practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html). Short and practical: treat tasks like transactions.
- [Dagster: defining assets](https://dagster.io/docs/guides/build/assets/defining-assets). The asset-first way.
- [Open Data Contract Standard](https://bitol-io.github.io/open-data-contract-standard/latest/). See what a full contract can contain.

## Sources

Checked December 2026.

- [Apache Airflow: release notes](https://airflow.apache.org/docs/apache-airflow/stable/release_notes.html) (3.4.1, 11 December 2026)
- [Apache Airflow: best practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html)
- [Apache Airflow: timetables](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html)
- [Apache Airflow: Backfill](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/backfill.html)
- [Apache Airflow: asset-aware scheduling](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html)
- [Apache Airflow: TaskFlow](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/taskflow.html)
- [Dagster: defining assets](https://dagster.io/docs/guides/build/assets/defining-assets)
- [Python documentation: graphlib](https://docs.python.org/3/library/graphlib.html)
- [Open Data Contract Standard](https://bitol-io.github.io/open-data-contract-standard/latest/)
- [OpenLineage: about](https://openlineage.io/docs/)

_Last reviewed: 2026-12_
