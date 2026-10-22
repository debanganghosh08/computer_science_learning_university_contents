# DEN · Data Engineering: interview question bank

| Role and market | Levels | Practise with | Score with |
|---|---|---|---|
| [DEN role page](../../01_market_map/roles/DEN_data_engineering.md) · [Data Engineering major](../../../03_majors/data_engineering/README.md) | NG → Mid → Sr | [Mock kit 4.7 SQL](../how_to_run_a_mock_with_any_llm.md#47-sql-45-minutes) · [Kit 4.3 system design](../how_to_run_a_mock_with_any_llm.md#43-system-design-60-minutes) · [Day 2 simulation](../simulation_days.md#2-day-2-backend-engineer-sde-2-mid-level) | [Rubrics](../rubrics.md), especially sections 7, 9 and 8 |

Data engineering loops test correctness under failure. Anyone can write a transformation that works once; the job is a pipeline that produces the same answer when it is re-run, when data arrives late, when a schema changes, when a worker dies mid-shuffle, and when someone asks you to restate last quarter. Agents now draft much of the code — Google's BigQuery Data Engineering Agent builds pipelines from natural language, and dbt v2 statically analyses models before they run — but measured end-to-end performance is still weak: on ELT-Bench the best agent tested built 3.9% of the required data models correctly ([arXiv 2504.04808](https://arxiv.org/abs/2504.04808)). Interviews have moved accordingly, towards modelling judgement, failure semantics and cost.

## 1. The typical loop

| Round | Duration | What it tests | AI policy you may meet | Mock brief |
|---|---|---|---|---|
| SQL assessment | 45–90 min | Window functions, deduplication, sessionisation, slowly changing dimensions, NULL traps | AI-off and proctored ([README §4](../README.md#4-online-assessments-and-ai-proctoring)) | Kit 4.7 |
| Coding | 45–60 min | Python (sometimes Scala or Java): parsing files and streams, idempotent logic, data structures | Usually AI-off | Kit 4.1 |
| Data modelling | 45–60 min | Grain, facts, dimensions, history, conformed definitions for a real business | AI-off, on a whiteboard | Kit 4.3 with a modelling question |
| Pipeline system design | 45–60 min | Batch and streaming design: idempotency, late data, backfills, quality checks, cost, monitoring | AI-off | Kit 4.3 |
| Spark or engine depth | 45 min | Stages, shuffles, skew, join strategies, reading the UI, when not to use Spark | AI-off | Kit 4.3, deep-dive section |
| Take-home or practical | 3 h – 2 days | Build a small pipeline with tests and a README | Often AI-allowed with disclosure, then a live defence | Day 2, take-home brief |
| Behavioural | 45 min | A data incident you ran; a stakeholder who disagreed with a number | AI-off | Kit 4.11, 4.12 |

**Level differences.** NG: SQL, coding and a simple modelling question; a take-home carries weight. Mid: modelling plus pipeline design decide the level, with one engine-depth round. Sr and staff: platform design (contracts between teams, catalogs, cost programmes, governance), migration leadership, and incident command including restatement.

**India notes.** Services firms and global capability centres often start with an aptitude plus SQL test, sometimes at a supervised centre such as TCS iON's NQT ([TCS iON](https://www.tcsion.com/hub/national-qualifier-test/)). Payments, lending and logistics employers ask reconciliation and streaming questions because of UPI-scale volumes, and privacy questions because the Digital Personal Data Protection Rules were notified in November 2025 with a phased compliance window ([PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014)).

## 2. How to use this bank

Answer aloud with a timer, then open the guide. Run any question as a mock by adding `QUESTION: <text>` to the matching brief in the [mock kit](../how_to_run_a_mock_with_any_llm.md). Tags show the lowest level at which a question is common. Where the curriculum prepares each cluster:

| Cluster | Courses |
|---|---|
| Modelling, warehousing, SQL depth | [DEN301](../../../03_majors/data_engineering/year_3/DEN301_data_modeling_and_warehousing/README.md) |
| Spark and batch processing | [DEN302](../../../03_majors/data_engineering/year_3/DEN302_batch_processing_with_spark/README.md) |
| Kafka, Flink, CDC, delivery semantics | [DEN303](../../../03_majors/data_engineering/year_3/DEN303_streaming_systems_kafka_and_flink/README.md) |
| Orchestration, backfills, idempotency | [DEN304](../../../03_majors/data_engineering/year_3/DEN304_orchestration_and_pipelines_airflow_and_dagster/README.md) |
| Lakehouse: Parquet, Iceberg, Delta | [DEN305](../../../03_majors/data_engineering/year_3/DEN305_lakehouse_architecture_parquet_iceberg_and_delta/README.md) |
| Quality, observability, contracts | [DEN401](../../../03_majors/data_engineering/year_4/DEN401_data_quality_observability_and_data_contracts/README.md) |
| Cloud platforms and cost | [DEN402](../../../03_majors/data_engineering/year_4/DEN402_cloud_data_platforms_snowflake_bigquery/README.md) |
| Unstructured data and retrieval pipelines | [DEN403](../../../03_majors/data_engineering/year_4/DEN403_data_engineering_for_ai_unstructured_data/README.md) |
| Governance, lineage, privacy, erasure | [DEN404](../../../03_majors/data_engineering/year_4/DEN404_data_governance_lineage_and_privacy_engineering/README.md) |

## 3. Questions

### SQL

**Q1 · NG · Deduplicate.** An at-least-once pipeline wrote orders into a table; some rows repeat with different ingestion timestamps. Keep one row per order, the latest version.

<details><summary>Answer guide</summary>

- **Testing:** the single most common data-engineering SQL pattern.
- **Strong answer:** `ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY updated_at DESC, ingested_at DESC) = 1`, with a deterministic tiebreaker so two runs give the same result. Say why `DISTINCT` is wrong (rows differ in the audit columns) and why `GROUP BY` with `MAX` per column is wrong (it mixes values from different versions into a row that never existed). Mention the upstream fix: an idempotent `MERGE` on a natural key, or a deduplication window keyed on an event ID.
- **Common mistakes:** `SELECT DISTINCT *`; no tiebreaker, so results are unstable; deduplicating after a join instead of before.
- **Follow-ups:** duplicates arrive days later; how does the deduplication window work then?
</details>

**Q2 · NG · NULL traps.** `WHERE status != 'cancelled'` drops rows you expected to keep. Explain, and list three more NULL traps.

<details><summary>Answer guide</summary>

- **Testing:** three-valued logic, which decides correctness of real queries.
- **Strong answer:** a comparison with NULL yields UNKNOWN, which the WHERE clause treats as not true, so rows with `status IS NULL` disappear; write `status IS DISTINCT FROM 'cancelled'` or add `OR status IS NULL`. Other traps: `NOT IN (subquery)` returns no rows if the subquery contains a NULL; `COUNT(col)` ignores NULLs while `COUNT(*)` does not; `SUM` over an all-NULL group returns NULL, not 0; aggregates silently skip NULLs so averages change denominators; `a = b` in a join drops unmatched NULL keys; and string concatenation with NULL yields NULL in some dialects.
- **Common mistakes:** "NULL means zero"; using `COALESCE` everywhere without deciding what missing means.
- **Follow-ups:** how do you test for these in CI rather than finding them in a dashboard?
</details>

**Q3 · Mid · Slowly changing dimension.** From a daily customer snapshot, build a type-2 dimension with `valid_from`, `valid_to` and a current flag.

<details><summary>Answer guide</summary>

- **Testing:** history modelling, a standard mid-level question.
- **Strong answer:** compare each day's snapshot to the current row with a hash of the tracked attributes; when it differs, close the old row (`valid_to` = the new effective date, current flag false) and insert a new one. Decide which attributes are tracked versus overwritten (type 1), use half-open intervals `[valid_from, valid_to)` so joins cannot double-count, use a surrogate key so facts point to a version, and handle late-arriving changes by re-opening the correct interval rather than appending. Make it idempotent so re-running a day changes nothing.
- **Common mistakes:** closed intervals that match two versions on the boundary; tracking every column, so the dimension explodes; non-idempotent loads.
- **Follow-ups:** a correction arrives for a change three months ago; what do you do to the facts?
</details>

**Q4 · Mid · Gaps and islands.** Report, per device, the continuous periods during which it was offline, from a status-event stream.

<details><summary>Answer guide</summary>

- **Testing:** window-function fluency beyond aggregation.
- **Strong answer:** order events per device, mark a new island where the status differs from the previous status (`LAG`), take a running `SUM` of that marker as the island ID, then group by (device, island) taking the min and max timestamps. For periods still open at the end of the window, decide a convention and state it. Discuss late events and out-of-order arrival, and whether the stream is a change log (only transitions) or a heartbeat (regular samples), because the query differs.
- **Common mistakes:** correlated subqueries per row; ignoring the still-open final period.
- **Follow-ups:** the same device reports from two regions with clock skew; how do you order events?
</details>

### Modelling and warehousing

**Q5 · Mid · Model a ride-hailing business.** Design the warehouse tables for trips, drivers, riders and payments.

<details><summary>Answer guide</summary>

- **Testing:** dimensional modelling (the classic reference is [Kimball and Ross, *The Data Warehouse Toolkit*, 3rd ed., 2013](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/books/data-warehouse-dw-toolkit/)).
- **Strong answer:** start by naming the business process and the grain: one row per completed trip in the trip fact, with foreign keys to date, time-of-day, driver, rider, city and vehicle-type dimensions, plus degenerate keys (trip ID) and additive measures (fare, distance, surge multiplier as a non-additive ratio, duration). Payments are a separate fact at payment grain, because a trip can have several payment attempts and a refund; joining them to the trip fact without aggregation causes fan-out. Drivers and riders are type-2 dimensions. Add an accumulating-snapshot fact for the trip lifecycle (requested, accepted, started, completed, cancelled) with one row per trip and milestone timestamps. State the late-arriving dimension policy and the timezone convention.
- **Common mistakes:** one wide table at mixed grain; storing surge as additive; no conformed city dimension, so two teams report different trip counts.
- **Follow-ups:** cancellations are 25% of requests; where do they live? How do you answer "trips per driver per week" cheaply?
</details>

**Q6 · Mid · Grain and metrics.** Two teams report different "active users". How do you fix it permanently?

<details><summary>Answer guide</summary>

- **Testing:** the organisational half of the job.
- **Strong answer:** compare the two definitions precisely (numerator event set, denominator, window, timezone, deduplication, inclusion of internal and bot traffic) and show where they diverge, usually one difference out of five. Then make one definition canonical in a modelled table or a semantic layer, with tests, documentation and an owner; deprecate the other with a migration path and a date; and expose it to BI and to any AI query tool from the same definition, so a chatbot cannot invent a third number. Add a reconciliation test that fails when the canonical metric drifts from a source-of-truth count.
- **Common mistakes:** picking a winner by seniority; adding a third table.
- **Follow-ups:** finance needs a different, auditable definition; how do both coexist?
</details>

**Q7 · NG · Normalise or denormalise?** When would you keep a star schema and when a wide table?

<details><summary>Answer guide</summary>

- **Testing:** trade-off reasoning rather than dogma.
- **Strong answer:** star schemas keep one place to change a conformed attribute, make history explicit and keep storage small; wide, pre-joined tables cut query cost and are easier for analysts and BI tools, at the price of duplication and re-materialisation when a dimension changes. On columnar engines with cheap storage, a denormalised serving layer built *from* a modelled core is usually the right compromise: model once, materialise for consumption, keep lineage. Decide by access patterns, change frequency of dimensions, and whether history must be queryable.
- **Common mistakes:** "modern warehouses make modelling unnecessary"; denormalising the source of truth.
- **Follow-ups:** a dimension attribute is corrected for 2 million rows; what does each design cost you?
</details>

### Batch processing and Spark

**Q8 · Mid · Read the Spark UI.** A job's last stage runs 40 minutes; 199 tasks finish in seconds and one runs the whole time. Diagnose and fix.

<details><summary>Answer guide</summary>

- **Testing:** skew, the most common Spark problem.
- **Strong answer:** key skew: one join or group key holds most of the rows (a null placeholder, a default merchant, a bot user). Confirm from the stage's task-duration and shuffle-read distributions and by counting rows per key on a sample. Fixes: filter or handle the degenerate key separately; salt the hot key and aggregate in two passes; broadcast the small side if it fits so no shuffle happens; enable adaptive query execution so skewed partitions are split; pre-aggregate before the join. Also check that the partition count matches the cluster and the data size, and that the file layout is not one giant file.
- **Common mistakes:** increasing executor memory until the task stops failing; repartitioning on the same skewed key.
- **Follow-ups:** the hot key is a real customer who is 30% of the business; now what?
</details>

**Q9 · Mid · Shuffle.** Explain what a shuffle does and name three ways to avoid one.

<details><summary>Answer guide</summary>

- **Testing:** execution-model understanding, not API trivia.
- **Strong answer:** a shuffle redistributes rows across the cluster by key, writing map outputs to disk and reading them over the network, so it is bounded by disk and network and sets the stage boundary. Avoid or shrink it by: broadcasting a small table instead of a hash join; pre-partitioning or bucketing both sides on the join key so the layout is already correct; aggregating before joining to reduce volume; using map-side combining; and projecting and filtering early so fewer bytes move. The underlying model goes back to resilient distributed datasets and the narrow/wide dependency distinction ([Zaharia et al., NSDI 2012](https://www.usenix.org/conference/nsdi12/technical-sessions/presentation/zaharia)).
- **Common mistakes:** confusing `repartition` and `coalesce`; "cache it" as the universal fix.
- **Follow-ups:** your job writes 200,000 tiny files; why, and what do you do?
</details>

**Q10 · NG · Not Spark.** When would you refuse to use Spark for a job?

<details><summary>Answer guide</summary>

- **Testing:** cost judgement.
- **Strong answer:** when the data fits one machine, which today means tens or even hundreds of gigabytes for a single-pass aggregation, a local engine (DuckDB, Polars, or the warehouse itself) is faster end to end, cheaper and far easier to debug — cluster startup alone can exceed the whole job. Also refuse when the work is latency-sensitive per request, when it is a handful of row lookups (that is a database), or when the transformation already belongs in the warehouse where the data lives. Keep Spark for genuinely large shuffles, heavy unstructured processing and long-running pipelines over object storage.
- **Common mistakes:** choosing the tool by résumé value.
- **Follow-ups:** the data will be 50× larger next year; does that change today's choice?
</details>

### Streaming

**Q11 · Mid · Exactly-once.** A payments stream must not double-count. What does "exactly-once" actually mean here?

<details><summary>Answer guide</summary>

- **Testing:** delivery semantics precisely.
- **Strong answer:** messages can always be delivered more than once; what systems provide is exactly-once *processing effects*, achieved by combining an idempotent or transactional producer, consumer offsets committed atomically with the output, and a sink that deduplicates or supports transactions. Kafka provides an idempotent producer and transactions spanning a read-process-write cycle within Kafka ([Kafka documentation](https://kafka.apache.org/documentation/)); Flink gets end-to-end guarantees by aligning checkpointed operator state with a two-phase-commit sink ([Flink documentation](https://nightlies.apache.org/flink/flink-docs-stable/)). Outside those boundaries — an HTTP call, an email, a non-transactional database — you must make the effect idempotent yourself with a deduplication key and a store of seen keys with a retention window.
- **Common mistakes:** claiming a configuration flag gives end-to-end exactly-once through an arbitrary sink.
- **Follow-ups:** the sink is a third-party API with no idempotency key; what do you do?
</details>

**Q12 · Mid · Late and out-of-order data.** Your 5-minute windowed aggregate is wrong for the last hour every evening.

<details><summary>Answer guide</summary>

- **Testing:** event time versus processing time.
- **Strong answer:** separate event time from processing time, window on event time, and use watermarks to decide when a window may be emitted; allow a lateness grace period and route data later than that to a side output rather than dropping it silently. Then answer the business question the framework cannot: do downstream consumers get a corrected value (update in place, requiring an idempotent sink and a versioned record) or an append-only correction? The conceptual framework is the Dataflow model's separation of *what*, *where in event time*, *when* results are emitted and *how* refinements relate ([Akidau et al., VLDB 2015](https://doi.org/10.14778/2824032.2824076)). Monitor watermark lag and the late-event count as first-class metrics.
- **Common mistakes:** windowing on arrival time; dropping late events with no counter.
- **Follow-ups:** a mobile client was offline for two days; what should happen to its events?
</details>

**Q13 · Mid · CDC.** Design change data capture from an operational PostgreSQL database into the lakehouse.

<details><summary>Answer guide</summary>

- **Testing:** a very common real task.
- **Strong answer:** read the write-ahead log with a log-based connector rather than polling an `updated_at` column, which misses deletes and hard updates ([Debezium documentation](https://debezium.io/documentation/)). Plan the initial snapshot and the handover to streaming without gaps or duplicates; preserve the operation type and the log position so ordering is recoverable; apply changes with a `MERGE` keyed on the primary key, keeping soft-delete markers so downstream deletes propagate. Handle schema evolution (added columns tolerated, type changes and drops reviewed), replication-slot growth if the consumer stalls, transaction boundaries if consistency across tables matters, and PII columns that must be masked or excluded at ingestion. Monitor replication lag.
- **Common mistakes:** `WHERE updated_at > last_run`, which loses deletes and rows updated inside the same second; letting a slot grow until the source database runs out of disk.
- **Follow-ups:** a column is dropped upstream on a Friday night; what happens to your pipeline?
</details>

### Orchestration and reliability

**Q14 · NG · Idempotency.** What makes a daily pipeline safely re-runnable?

<details><summary>Answer guide</summary>

- **Testing:** the single most important property of a batch pipeline.
- **Strong answer:** each run is parameterised by a logical interval (the data interval, not `now()`), writes to a partition determined by that interval, and replaces rather than appends — overwrite the partition, or `MERGE` on a key, or write to a new location and swap atomically. No reliance on wall-clock time, no mutable global state, no non-deterministic row ordering, and no side effects (emails, API calls) that cannot be repeated or are guarded by a deduplication key. Then re-running yesterday's task produces the same table, which is what makes backfills and recovery possible.
- **Common mistakes:** `INSERT INTO` with `CURRENT_DATE`; a task that is correct only on its first run.
- **Follow-ups:** how do you test idempotency automatically?
</details>

**Q15 · Mid · Backfill.** You must rebuild 18 months of a daily table after a logic fix, while the daily pipeline keeps running.

<details><summary>Answer guide</summary>

- **Testing:** operational planning (a standard Airflow-era problem; see [Airflow documentation](https://airflow.apache.org/docs/)).
- **Strong answer:** write to a parallel location or a new table version first, so consumers are never exposed to a half-rebuilt table; chunk by partition with bounded concurrency so the warehouse is not saturated and cost is predictable; run oldest-first if downstream aggregates depend on order; reconcile a sample of partitions old-versus-new and explain every difference before swapping; then swap with an atomic rename or a view repoint, keeping the old version for rollback. Communicate the restatement to consumers with the dates affected and the size of the change, and record it. Check whether dependent downstream tables also need rebuilding, and in what order.
- **Common mistakes:** backfilling in place; unlimited parallelism; no reconciliation, so the fix introduces a new error.
- **Follow-ups:** a dashboard is certified for an audit; what extra step do you take?
</details>

**Q16 · Mid · The pipeline is green and the data is wrong.** How is that possible, and what do you add?

<details><summary>Answer guide</summary>

- **Testing:** quality versus liveness, the core of data observability.
- **Strong answer:** task success only proves the code ran. Add assertions on the data: freshness (maximum event time versus now), volume (row count within an expected band for the weekday), schema (expected columns and types), uniqueness and not-null on keys, referential integrity against dimensions, accepted values for enumerations, distribution checks on key measures, and reconciliation against an independent source total. Run them as blocking tests before publishing, not as a dashboard somebody reads later, and make a failure stop the downstream rather than publish bad data. Tune for few false alarms, give each check an owner, and distinguish warn from fail ([dbt tests documentation](https://docs.getdbt.com/docs/build/data-tests)).
- **Common mistakes:** 400 checks nobody owns; alerts that fire so often they are muted.
- **Follow-ups:** a check fails at 02:00; should the pipeline block or publish with a warning? Who decides?
</details>

**Q17 · Sr · Data contracts.** A product team's schema change broke six downstream tables. Design the fix.

<details><summary>Answer guide</summary>

- **Testing:** platform and organisational design.
- **Strong answer:** make the interface explicit: a versioned schema for the produced events or tables with owner, semantics per field, nullability, SLAs for freshness and volume, and a deprecation policy. Enforce it in the producer's CI with a compatibility check (backward-compatible additions allowed; removals and type changes require a new version and a migration window), ideally with a schema registry for streams. Give consumers a declared dependency list so the blast radius is known, and publish lineage. Pair it with incentives: the producing team owns the contract and is paged for its breaches, which only works if the contract is few, clear and genuinely valuable. Start with the two or three highest-traffic interfaces, not with a company-wide mandate.
- **Common mistakes:** a document with no enforcement; a mandate that slows every producer and gets bypassed.
- **Follow-ups:** the producing team says the field was never meant to be public; how do you resolve that?
</details>

### Lakehouse and storage

**Q18 · Mid · Why a table format?** You already have Parquet files in object storage. What do Iceberg or Delta add?

<details><summary>Answer guide</summary>

- **Testing:** understanding the layer, not the brand.
- **Strong answer:** a directory of Parquet files has no atomic commits, no schema evolution guarantees, no row-level updates or deletes, no snapshot isolation for concurrent readers and writers, and expensive listing at scale. A table format adds a metadata layer with snapshots so a commit is atomic and readers see a consistent version, time travel and rollback, hidden partitioning and partition evolution, statistics for file pruning, and row-level deletes that make erasure and corrections feasible ([Iceberg specification](https://iceberg.apache.org/spec/); [Armbrust et al., *Delta Lake*, VLDB 2020](https://doi.org/10.14778/3415478.3415560)). Operational duties come with it: compaction of small files, snapshot expiry and orphan-file cleanup, or storage and listing costs grow.
- **Common mistakes:** describing it as "Parquet with extra steps"; forgetting maintenance jobs.
- **Follow-ups:** a legal erasure request covers rows across 4,000 files; how do you prove it is done?
</details>

**Q19 · Mid · Partitioning and file layout.** Queries filter on `event_date` and `country`. How do you lay the table out?

<details><summary>Answer guide</summary>

- **Testing:** the decision that dominates cost and performance.
- **Strong answer:** partition on the low-cardinality, always-filtered column (date, often month for long histories), and use clustering or sort order on the second column instead of a second partition level, to avoid tiny partitions. Target file sizes in the hundreds of megabytes so scans are efficient, and compact regularly. Use the format's statistics and column ordering so predicate pushdown can skip files; avoid partitioning on a high-cardinality column such as user ID, which creates millions of small files and makes metadata the bottleneck. Validate with the query plan's bytes-scanned figure before and after.
- **Common mistakes:** partitioning by hour and country and user; thousands of 2 MB files.
- **Follow-ups:** one country is 70% of the data; what do you change?
</details>

**Q20 · Mid · Cost.** The warehouse bill doubled in a month and "nobody changed anything". Find it.

<details><summary>Answer guide</summary>

- **Testing:** FinOps reasoning on a data platform.
- **Strong answer:** attribute spend before changing anything: query history by user, tool, warehouse and tag; bytes scanned and compute seconds per query; and the top 20 queries by cost. Usual causes: a dashboard refreshing every five minutes over a full table scan, a BI tool with no result cache, a reverse-ETL job added by another team, an exploratory `SELECT *` in a loop, a pipeline that lost its partition filter after a model change, small-file growth after a streaming ingest change, a cluster that stopped auto-suspending, or genuine growth. Fixes: partition filters enforced in the model, materialised aggregates for dashboards, result caching, right-sized and auto-suspending compute, quotas and per-team tags with budget alerts. Prove the saving with a before-and-after measurement.
- **Common mistakes:** shrinking the warehouse so every job slows; blaming the analysts without data.
- **Follow-ups:** design the cost report you would send monthly to each team.
</details>

### Data for AI

**Q21 · Mid · Document pipeline.** Build the ingestion pipeline for a retrieval system over 400,000 internal documents.

<details><summary>Answer guide</summary>

- **Testing:** the newer half of the role (rubric 7.10–7.16).
- **Strong answer:** stages: discovery and incremental sync from each source with change detection; parsing per format (PDF layout, tables, scanned pages needing OCR) with a quality check, because bad extraction caps the whole system; structure-aware chunking that keeps headings and tables intact, with metadata (document ID, section path, effective date, source, access groups); embedding with a pinned model version recorded per row, so a model change is a controlled re-embedding; an index with the same metadata for filtering; and deletion and update propagation, including tombstones. Operate it with freshness SLOs and index-lag monitoring, and keep the pipeline re-runnable from source so a re-embedding is a backfill, not a rebuild from scratch.
- **Common mistakes:** fixed-size chunking that splits tables; no permission metadata; no way to re-embed without re-parsing.
- **Follow-ups:** the embedding model is deprecated; what is your migration plan with no downtime?
</details>

**Q22 · Mid · Permissions and erasure.** The same corpus must respect source access control and honour deletion requests. How?

<details><summary>Answer guide</summary>

- **Testing:** governance built into the pipeline (rubric 7.7).
- **Strong answer:** copy access-control lists from the source into chunk metadata and filter inside the retrieval query by the requesting user's identity and groups, before anything reaches a model; never serve from a single all-reading service account. Sync permission changes and deletions quickly, re-check the source ACL for top results at query time to narrow the sync window, and include the permission scope in any cache key. For erasure, maintain lineage from source record to every derived store (lake table, index, cache, backups and training sets), use a table format that supports row-level deletes, and keep an audit trail that proves completion — which both the EU's GDPR right to erasure and India's DPDP framework expect. Test with users from different groups as part of CI.
- **Common mistakes:** filtering in the UI; a vector index with no identity metadata; forgetting derived copies and backups.
- **Follow-ups:** an embedding was computed from text that must now be deleted; is deleting the row enough?
</details>

### Reviewing AI-generated pipeline code

**Q23 · Mid · Review this AI-generated load.**

```python
df = pd.read_sql("SELECT * FROM orders WHERE updated_at > %s", con, params=[last_run])
df.to_sql("orders_raw", warehouse, if_exists="append", index=False)
redis.set("last_run", datetime.now().isoformat())
```

<details><summary>Answer guide</summary>

- **Testing:** catching the standard generated-pipeline failures (rubric 8.3, 8.4).
- **Strong answer:** (1) `updated_at`-based incremental loading misses deletes entirely and misses rows updated within the same timestamp granularity, and breaks if the source clock differs; (2) `append` with a watermark advanced *after* the write but outside the same transaction means a crash either duplicates or loses a batch — the load is neither idempotent nor atomic; (3) `datetime.now()` instead of the maximum `updated_at` actually read creates a silent gap for rows committed during the run; (4) `SELECT *` breaks on schema change and moves PII you may not be allowed to copy; (5) everything is loaded into memory with no chunking; (6) no retry, timeout, logging, row-count reconciliation or schema validation. Rewrite as a partition-scoped `MERGE` keyed on the primary key, with the watermark derived from the data and stored atomically with the output, or move to log-based CDC.
- **Common mistakes:** fixing only the `now()` call.
- **Follow-ups:** write the reconciliation query that would prove the load was complete.
</details>

**Q24 · Mid · Review this AI-generated dbt model.** The assistant wrote an incremental model with `unique_key='id'`, a `WHERE created_at > (select max(created_at) from {{ this }})` filter and no tests.

<details><summary>Answer guide</summary>

- **Testing:** analytics-engineering review.
- **Strong answer:** filtering on `created_at` misses updates to existing rows, so an incremental model with `unique_key` will never see them; filter on an update timestamp or ingestion time instead, with a lookback window for late data. `max()` over the target makes the first run and any full refresh behave differently from steady state, so both paths need testing. Missing: uniqueness and not-null tests on the key, a relationship test to the parent, freshness on the source, a defined grain in the model description, and an explicit strategy (`merge` versus `insert_overwrite`) matched to the warehouse. Also check that the model is deterministic — a window function with no tiebreaker or a `current_timestamp` in the select makes re-runs differ.
- **Common mistakes:** approving because the first run produced correct numbers.
- **Follow-ups:** how would you detect that updates are being missed, from production data alone?
</details>

### Incidents and behavioural

**Q25 · Mid · Run the incident.** At 09:00 finance says yesterday's revenue table is 40% low. Walk me through to resolution.

<details><summary>Answer guide</summary>

- **Testing:** incident method (rubric 6).
- **Strong answer:** communicate first — mark the table as suspect so nobody makes decisions on it, and give an expected next update time. Establish facts: which partitions, which sources, when the last good run was, what changed (deploys, upstream schema, a source outage, a credential expiry). Mitigate: if a source was incomplete, re-run that partition once the source is complete; if a logic bug, roll back and backfill. Verify with reconciliation against an independent total before unmarking. Then the write-up: timeline, impact (which reports and decisions used the bad number), root cause, and specific preventions — a freshness and volume check that would have caught it, a blocking test, a contract with the source, or a dependency sensor instead of a schedule.
- **Common mistakes:** fixing quietly without telling consumers; no reconciliation before declaring it resolved.
- **Follow-ups:** a board deck already used the number; what do you do?
</details>

**Q26 · Mid · The stakeholder disagrees with a number.** How do you handle it?

<details><summary>Answer guide</summary>

- **Testing:** the behavioural round data teams actually run (rubric 11).
- **Strong answer:** treat it as a possible defect in your pipeline, not a disagreement. Get their number and its exact definition and source, then reconcile mechanically: same window, timezone, filters, deduplication, inclusion rules; show where the two diverge, usually in one rule. Then decide which definition is right for the decision, make it canonical, document it, and add a test so the divergence cannot reappear. Report back with the difference explained rather than with "my query is correct".
- **Common mistakes:** defending the query; changing the number to match without finding the cause.
- **Follow-ups:** both definitions are legitimate for different purposes; how do you ship both without confusion?
</details>

**Q27 · Mid · AI in your workflow.** Where do you use assistants, and where do you refuse?

<details><summary>Answer guide</summary>

- **Testing:** the AI-collaboration dimension (rubric 8) for pipeline work.
- **Strong answer:** useful for first-draft SQL and dbt scaffolding, dialect translation, schema mapping, documentation, explaining an unfamiliar plan, and generating test cases. Verified always: the grain of every table, join cardinality, row-count reconciliation, and NULL semantics; generated SQL frequently looks right and aggregates at the wrong grain. Measured limits help here: the best text-to-SQL systems on BIRD reach roughly 83% execution accuracy against about 93% for human experts ([BIRD](https://bird-bench.github.io/)), and agents score far lower on real project tasks ([Spider 2.0](https://spider2-sql.github.io/); [ELT-Bench](https://arxiv.org/abs/2504.04808)). Refused or heavily guarded: anything touching production credentials, personal data in an unapproved tool, or an irreversible operation such as a partition overwrite without review.
- **Common mistakes:** "I check it" with no stated method; pasting production data into a chat tool.
- **Follow-ups:** the take-home allowed AI; show me a suggestion you rejected and why.
</details>

**Q28 · Sr · Migration.** You must move 300 pipelines off a legacy ETL tool without a reporting freeze.

<details><summary>Answer guide</summary>

- **Testing:** programme-level judgement.
- **Strong answer:** inventory and classify by consumer value and risk, and delete what nobody reads — usually a large fraction. Migrate in waves, running old and new in parallel and comparing outputs row by row or by reconciled aggregates with a documented tolerance, promoting only when a wave matches for a defined period. Keep consumers on a stable interface (views) so the implementation can change underneath them. Define a freeze on new work in the legacy tool, a sunset date, and ownership per wave. Measure progress by consumer-facing tables migrated and cost or incident reduction, not by scripts converted. Agents can convert much of the code; the irreducible work is the comparison and the decision to cut over.
- **Common mistakes:** a one-to-one rewrite including the pipelines nobody uses; cut-over with no parallel run.
- **Follow-ups:** a wave differs by 0.3% and nobody can explain it; do you promote it?
</details>

## Sources

Checked October 2026.

- Kleppmann, *Designing Data-Intensive Applications* (O'Reilly, 2017)
- Kimball and Ross, *The Data Warehouse Toolkit*, 3rd ed. (Wiley, 2013): https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/books/data-warehouse-dw-toolkit/
- Akidau et al., *The Dataflow Model* (VLDB 2015): https://doi.org/10.14778/2824032.2824076
- Zaharia et al., *Resilient Distributed Datasets* (NSDI 2012): https://www.usenix.org/conference/nsdi12/technical-sessions/presentation/zaharia
- Armbrust et al., *Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores* (VLDB 2020): https://doi.org/10.14778/3415478.3415560 ; Apache Iceberg table specification: https://iceberg.apache.org/spec/ ; Apache Parquet documentation: https://parquet.apache.org/docs/
- Apache Kafka documentation (idempotent producer, transactions, consumer offsets): https://kafka.apache.org/documentation/ ; Apache Flink documentation (checkpointing, event time, two-phase-commit sinks): https://nightlies.apache.org/flink/flink-docs-stable/ ; Debezium documentation: https://debezium.io/documentation/
- Apache Airflow documentation (data intervals, backfills, sensors): https://airflow.apache.org/docs/ ; dbt data tests: https://docs.getdbt.com/docs/build/data-tests
- BIRD text-to-SQL leaderboard: https://bird-bench.github.io/ ; Spider 2.0: https://spider2-sql.github.io/ ; *ELT-Bench* (arXiv 2504.04808): https://arxiv.org/abs/2504.04808
- Press Information Bureau, *Government notifies DPDP Rules* (Nov 2025): https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014
- TCS iON, *National Qualifier Test*: https://www.tcsion.com/hub/national-qualifier-test/
- Loop structure and AI policies: [DEN role page](../../01_market_map/roles/DEN_data_engineering.md), [Data Engineering major, section 8](../../../03_majors/data_engineering/README.md), and [section README §6](../README.md#6-company-policies-allowed-required-or-banned)

_Last reviewed: 2026-10_
