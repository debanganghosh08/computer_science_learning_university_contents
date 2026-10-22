# OV06A · Building a Modern Data Platform

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 7 | 4 (≈ 120 hours) | L3 → L4 | [DEN305](../../../03_majors/data_engineering/year_3/DEN305_lakehouse_architecture_parquet_iceberg_and_delta/README.md), [DAN304](../../../03_majors/data_analysis/year_3/DAN304_analytics_engineering_dbt_modeling_and_semantic/README.md), [CLD305](../../../03_majors/cloud_engineering/year_3/CLD305_cloud_storage_and_managed_databases/README.md) | [OV06B](../OV06B_semantic_layers_and_self_serve_analytics_with_ai/README.md), [DEN401](../../../03_majors/data_engineering/year_4/DEN401_data_quality_observability_and_data_contracts/README.md), [DEN402](../../../03_majors/data_engineering/year_4/DEN402_cloud_data_platforms_snowflake_bigquery/README.md), [THS501](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) |

Part of the [OV06 Data Platform and Analytics Engineering overlap](../README.md), which joins the [Data Engineering major](../../../03_majors/data_engineering/README.md) and the [Data Analysis major](../../../03_majors/data_analysis/README.md), with [Cloud Engineering](../../../03_majors/cloud_engineering/README.md) supplying storage, compute and cost control.

**What this course assumes from each side.** From the data-engineering side: [DEN305](../../../03_majors/data_engineering/year_3/DEN305_lakehouse_architecture_parquet_iceberg_and_delta/README.md) (Parquet, Iceberg and Delta, partitioning, snapshots) plus [DEN301](../../../03_majors/data_engineering/year_3/DEN301_data_modeling_and_warehousing/README.md) and [DEN304](../../../03_majors/data_engineering/year_3/DEN304_orchestration_and_pipelines_airflow_and_dagster/README.md) (modelling and orchestration). From the analytics side: [DAN304](../../../03_majors/data_analysis/year_3/DAN304_analytics_engineering_dbt_modeling_and_semantic/README.md) (dbt, modelling discipline, the beginnings of a semantic layer) and the querying depth of [DAN301](../../../03_majors/data_analysis/year_3/DAN301_spreadsheets_to_sql_analytical_querying_in_depth/README.md). From the cloud side: [CLD305](../../../03_majors/cloud_engineering/year_3/CLD305_cloud_storage_and_managed_databases/README.md) (object storage, managed databases, storage classes and costs).

**Where the boundaries are.** The prerequisite courses each teach one component well. This course is the join: **one platform** that analysts, analytics engineers, data scientists and ML teams all use, with guarantees you can measure and a cost you can defend. It does not re-teach Spark internals, Kafka, dbt syntax or dimensional modelling; it decides how those pieces fit, who owns each boundary, and what the platform promises. The consumption layer — metrics, semantic models and AI-assisted self-serve — is [OV06B](../OV06B_semantic_layers_and_self_serve_analytics_with_ai/README.md) next semester.

## Why this course matters now

Every company has data in a dozen systems and a queue of questions it cannot answer. The modern answer is a platform: open table formats on object storage, a catalog, engines that read the same tables, transformation in version control, orchestration, quality gates, lineage and access control. The architecture has a name and a literature — Armbrust and colleagues' lakehouse argument ([CIDR 2021](https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf)) and the Delta Lake design ([VLDB 2020](https://www.vldb.org/pvldb/vol13/p3411-armbrust.pdf)) — and in practice most platforms are now built on Apache Iceberg or Delta tables that Trino, Spark, DuckDB and the cloud warehouses can all read. Demand follows: big-data specialists are the fastest-growing job to 2030 in the World Economic Forum's survey of employers, with data analysts and scientists also in the top ranks ([WEF 2025](https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf)). AI tools have changed the daily work: they write SQL, generate dbt models, draft ingestion code and explain unfamiliar tables competently. They do not decide your partitioning, know which of two nearly identical revenue tables is authoritative, notice that a backfill double-counted a week, or tell a product team that its schema change will break nine dashboards tomorrow. The engineer who can design the platform, give it contracts and measure its cost and reliability is the one teams cannot work without.

## Learning outcomes

By the end you can:

1. **Design** a data platform as a product: its users, its layers, its golden paths, its SLAs per dataset, and its written non-goals.
2. **Build** ingestion that survives reality: incremental extracts, log-based change data capture, SaaS connectors, event streams, schema drift, late data and replayable backfills.
3. **Operate** open table formats at platform level: partitioning and clustering choices, compaction, snapshot expiry and maintenance as scheduled services.
4. **Run** a catalog as the platform's source of truth for tables, schemas, ownership and permissions.
5. **Choose** query engines with evidence, and **explain** the trade-offs you rejected, including concurrency and caching behaviour.
6. **Industrialise** transformation: environments, CI with tests on sample data, model contracts, incremental models, documentation that stays true.
7. **Guarantee** quality: freshness, volume, schema and distribution checks, producer contracts, an incident process and per-dataset SLAs.
8. **Instrument** lineage and observability end to end, and **answer** "what broke, what depends on it, and who must be told" in minutes.
9. **Enforce** access control, PII classification, masking, retention and deletion that propagates across a lakehouse.
10. **Measure and reduce** cost per query, per pipeline and per team, and **report** it with the performance trade-offs named.
11. **Migrate** a workload between engines or platforms with dual-run parity testing and a decommissioning plan.
12. **Verify** AI-written SQL, models and pipelines with parity checks, contract tests and cost estimates before they reach production.

## Chapters and lessons

### Chapter 1 · The platform and its users (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Who consumes data | Analysts, analytics engineers, data scientists, ML platforms, product features, finance and regulators; the different guarantees each needs | Interview three classmates in these roles; record their top three needs and their tolerance for staleness |
| 1.2 The layers | Sources, ingestion, raw storage, table format, catalog, transformation, serving, consumption, governance, observability; what each layer owns | Draw the architecture; mark build / buy / managed and the owner of every boundary |
| 1.3 Reference designs and their trade-offs | Warehouse-first, lakehouse, and hybrid designs ([Armbrust et al., 2021](https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf)); centralised teams versus decentralised ownership (the data-mesh argument) and what each requires to work | Write a decision record for the course platform, including the reversal cost |
| 1.4 SLAs as the product | Freshness, completeness, availability and correctness promises per dataset tier; why "best effort" is a decision | Define three dataset tiers with their promises and their consequences |
| 1.5 Platform metrics | Time to first query for a new analyst, time to add a source, pipeline success rate, data incident count, cost per team | Define five platform metrics and where each is measured from |

**Check your understanding:** Why do an ML team and a finance team need different guarantees from the same table? Which layer of your architecture would be hardest to replace, and what does that imply? Why is a dataset with no stated freshness promise a liability?

### Chapter 2 · Ingestion that survives reality (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Extraction patterns | Full refresh, incremental by watermark, log-based change data capture (Debezium and database write-ahead logs), API pagination, file drops | Implement incremental extraction with a watermark; prove idempotency by running it twice |
| 2.2 Change data capture in practice | Inserts, updates, deletes and tombstones; snapshot plus stream bootstrapping; ordering guarantees; schema changes mid-stream | Capture changes from a transactional database into a table; verify a delete propagates |
| 2.3 Streams into the lakehouse | Kafka and streaming sources (from [DEN303](../../../03_majors/data_engineering/year_3/DEN303_streaming_systems_kafka_and_flink/README.md)) landing as tables; exactly-once concerns, small-file pressure, micro-batch sizing | Land a stream into an Iceberg or Delta table; measure file count and query latency |
| 2.4 Connectors and when to write your own | Managed and open-source connector frameworks (Airbyte, Meltano and friends); maintenance cost, rate limits, incremental support | Replace one hand-written extractor with a connector and compare maintenance surface |
| 2.5 Drift, late data and backfills | Schema drift policy (add, rename, type change), late-arriving events, replayable and bounded backfills, watermarks for correctness | Run a backfill that re-processes one week without double-counting; prove it with row counts |

**Check your understanding:** Why is log-based capture usually cheaper than frequent full extracts, and when is it not? What should a pipeline do when a source adds a column, and what should it never do automatically? How would you detect that a backfill double-counted?

### Chapter 3 · Storage and table formats as a platform decision (week 3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 File layout economics | Parquet row groups, column pruning, compression choices, file size targets, the small-files problem | Measure the same query over 10,000 small files and after compaction |
| 3.2 Table format behaviour | Snapshots, time travel, schema and partition evolution, concurrent writers and commit conflicts (Iceberg and Delta) | Evolve a partition scheme without rewriting history; show queries still correct |
| 3.3 Partitioning and clustering | Choosing keys from real query patterns, hidden partitioning, sort and cluster keys, skew; why bad partitioning costs more than bad SQL | Re-partition one table from its actual query log; report scan bytes before and after |
| 3.4 Maintenance as a service | Compaction, snapshot expiry, orphan-file cleanup, statistics refresh, scheduled and monitored like any other job | Automate maintenance with alerts; report storage saved and query improvement |
| 3.5 Tiering and retention | Hot/warm/cold storage classes, retention by dataset tier, legal holds, the cost of time travel | Implement a retention policy with a dry run and an approval step |

**Check your understanding:** Why does a 2 KB-per-file table cost more to query than the same data in 200 MB files? What does time travel cost you in storage, and when is it worth it? Which partition key would you choose if 90% of queries filter by date and 10% by customer?

### Chapter 4 · Catalogs and metadata as infrastructure (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 What a catalog is for | Table discovery, schema, snapshot pointers, permissions, ownership; why multiple engines need one catalog | Register tables in a catalog and read them from two engines |
| 4.2 Catalog options | Iceberg REST catalogs, cloud catalogs and managed governance catalogs, legacy metastores; migration and lock-in | Compare two catalog options against your requirements; record the decision |
| 4.3 Ownership and documentation | Owner, steward, tier, description and column-level documentation as required fields; documentation that fails CI when missing | Enforce required metadata in CI; report the coverage figure |
| 4.4 Schemas for streams | Schema registries, compatibility modes, producer-side validation, evolution rules | Reject an incompatible producer change in a test; show the error the producer sees |
| 4.5 Metadata as an API | Programmatic access for lineage, cost, quality and discovery tools; keeping one source of truth | Build a small internal API or CLI that answers three metadata questions |

**Check your understanding:** What breaks when two engines keep their own table metadata? Why should missing documentation be able to fail a build? Which compatibility mode would you require from producers, and what does it forbid?

### Chapter 5 · Query engines (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 The engine landscape | Distributed SQL engines (Trino, Spark SQL), single-node analytical engines ([DuckDB](https://duckdb.org/docs/)), cloud warehouses; separation of storage and compute | Run the same three queries on three engines over the same tables; report time and cost |
| 5.2 Reading a query plan | Scan pruning, join order, broadcast versus shuffle joins, spills; diagnosing from the plan rather than guessing | Improve a slow query by 5× using the plan only; document each step |
| 5.3 Concurrency and isolation | Queues, resource groups, warehouse sizing, workload classes, noisy-neighbour control | Protect interactive query p95 while a heavy batch job runs |
| 5.4 Caching and materialisation | Result caching, materialised views, pre-aggregates, incremental refresh; staleness as a product decision | Add a materialisation and report the cost and freshness trade |
| 5.5 Benchmarking honestly | Designing a benchmark from your own workload, warm versus cold, repeated runs, why published benchmark numbers rarely transfer | Build a workload benchmark from your query log and publish the method |

**Check your understanding:** When is a single-node engine the right answer for a "big data" problem? Why can the same query cost ten times more on the same engine on a different day? What does a materialised view actually buy, and who pays for it?

### Chapter 6 · Transformation at platform scale (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Environments | Development, staging and production separation; zero-copy clones or sampled dev data; preview environments per pull request | Give every pull request a working preview environment |
| 6.2 Testing transformations | Unit tests on logic with fixed inputs, assertion tests on outputs, sample-data tests in CI, run time budget | Build a CI suite that runs in under 10 minutes on sampled data |
| 6.3 Incremental models | Merge strategies, late data, idempotency, full-refresh triggers, correctness checks against a full rebuild | Convert one model to incremental; prove parity with a full rebuild |
| 6.4 Contracts and shared models | Column contracts, deprecation policy, consumer registration, breaking-change process; the shared modelling language (Kimball dimensional design) as the team's vocabulary | Publish a contract for one mart table; break it deliberately in CI and show the failure |
| 6.5 Documentation and discoverability | Generated docs, column descriptions, exposures (which dashboards depend on which model), ownership | Publish the docs site; a classmate finds the authoritative revenue table unaided |

**Check your understanding:** Why does an incremental model need a parity test? What belongs in a table contract besides column names and types? How should a breaking change be announced so that nine downstream dashboards do not break?

### Chapter 7 · Orchestration and the data developer workflow (week 7)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Task graphs versus assets | Scheduling work versus declaring the data that should exist; what each model makes easy ([Airflow](https://airflow.apache.org/docs/) and [Dagster](https://docs.dagster.io/) as the two reference approaches) | Model the same pipeline both ways; compare failure handling and backfills |
| 7.2 Triggers | Schedules, sensors, event-driven runs, data-arrival triggers, dependency-based freshness | Replace a fixed schedule with an arrival trigger; measure the freshness gain |
| 7.3 Failure and recovery | Retries with backoff, partial failures, poison inputs, idempotent tasks, safe reruns, backfill concurrency limits | Recover a failed multi-step run without reprocessing successful partitions |
| 7.4 SLAs and alerting | Per-dataset freshness SLAs, alert routing to owners, paging policy, alert fatigue | Implement SLA monitoring with owner routing; tune one noisy alert |
| 7.5 The developer experience | Local development, one-command setup, fast feedback, a new analytics engineer's first merged change | Measure and then halve the time from clone to first passing local run |

**Check your understanding:** Why does asset-based thinking simplify backfills? Which pipeline failures should never page a human? What single change would most reduce your platform's time to first contribution?

### Chapter 8 · Quality, contracts and observability (week 8)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 The check categories | Freshness, volume, schema, uniqueness, referential integrity, distribution, business rules; where each belongs | Add checks in all seven categories to one critical table |
| 8.2 Gates versus monitors | Blocking a pipeline versus alerting and continuing; circuit breakers for downstream consumers; quarantine tables | Implement a gate and a monitor; justify which failure gets which |
| 8.3 Producer contracts | Agreements with upstream service teams, validation at the boundary, versioning, who is paged when a contract breaks (depth in [DEN401](../../../03_majors/data_engineering/year_4/DEN401_data_quality_observability_and_data_contracts/README.md)) | Write and enforce one producer contract; simulate a violation |
| 8.4 Lineage | Column-level lineage, open standards for emitting it ([OpenLineage](https://openlineage.io/docs/)), impact analysis before a change | Answer "what breaks if I drop this column?" from lineage in under two minutes |
| 8.5 Data incidents | Severity ladder, incident channel, consumer communication, correcting published numbers, blameless review | Run a drill: a wrong number reached a dashboard; detect, correct and communicate |

**Check your understanding:** Why is a freshness check more valuable than a null check on most tables? When should bad data be quarantined rather than rejected? What do you tell a team whose published report was wrong for three days?

### Chapter 9 · Access, privacy and governance (week 9)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Access models | Role-based and attribute-based access, group design that survives reorganisations, access requests with expiry, break-glass | Implement access for three roles; demonstrate an expiring grant |
| 9.2 Column and row controls | Masking policies, row-level filters, tokenisation, aggregate-only access, differential-privacy-style thresholds where appropriate | Serve one table at three sensitivity levels from a single source |
| 9.3 Classification | PII discovery and tagging, data classes, propagation of tags through transformations, alerting on unclassified sensitive columns | Classify your tables; alert on a new unclassified column with likely PII |
| 9.4 Legal duties in the platform | Purpose limitation, lawful basis, retention, deletion propagation across tables, snapshots and backups under the [DPDP Act](https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf) and [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj) (engineering depth in [DEN404](../../../03_majors/data_engineering/year_4/DEN404_data_governance_lineage_and_privacy_engineering/README.md) and [OV07](../../OV07_privacy_engineering/README.md)) | Implement a deletion request that reaches tables, snapshots and derived marts; prove it |
| 9.5 Audit | Query logs, access logs, admin action logs, retention of audit data, answering an auditor's question | Answer three auditor questions from logs alone |

**Check your understanding:** Why is time travel a privacy problem? What is the difference between masking and tokenisation, and when does each fail? How would you prove that a deleted user is gone from every derived table?

### Chapter 10 · Cost and performance engineering (week 10)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Where the money goes | Storage, compute, egress, managed services, idle warehouses, repeated full scans; measuring each | Produce a cost breakdown for one month and rank the five largest line items |
| 10.2 Attribution | Tagging queries and pipelines to teams, per-query cost estimation, showback reports, the unattributed bucket | Attribute spend to three teams with under 5% unattributed |
| 10.3 Levers | Partition pruning, file sizing, materialisation, warehouse right-sizing, auto-suspend, query result caching, killing runaway queries, tiering cold data | Apply three levers; report savings and the performance effect of each |
| 10.4 Guardrails | Query cost limits, scan-byte limits, concurrency caps, budget alerts, a review path for expensive dashboards | Enforce a scan limit; show a blocked runaway query and the message the user sees |
| 10.5 Reporting | Cost per team, per dataset and per dashboard; the conversation with a team whose dashboard costs more than its value | Publish a cost report and defend one recommendation under challenge |

**Check your understanding:** Why can a single dashboard be your largest compute cost? Which lever risks correctness if applied carelessly? What would you tell a team asked to cut data costs by 30% in a month?

### Chapter 11 · Reliability and migration (weeks 11–12)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Platform SLOs and on-call | Availability and freshness SLOs, error budgets, runbooks per dataset tier, a data on-call rotation that is humane | Define two SLOs with burn-rate alerts and write three runbooks |
| 11.2 Schema evolution without breaking consumers | Additive change, expand-and-contract, deprecation windows, consumer notification from lineage | Execute a breaking change safely with a measured deprecation window |
| 11.3 Disaster scenarios | Accidental table drop, bad backfill, corrupted partition, catalog loss, region outage; recovery using snapshots and backups | Recover from a dropped table and a bad backfill; measure recovery time |
| 11.4 Migration method | Dual-run, parity testing on row counts and metric values, cutover criteria, rollback, decommissioning the old path | Migrate one workload to a second engine with a parity report |
| 11.5 Game day | Injected failures across ingestion, transformation and serving | Run a 90-minute game day; publish the after-action report |

**Check your understanding:** Why is "we will keep both systems running for a while" a plan that needs an end date? What parity evidence would convince a finance team to accept a migration? Which disaster would your current platform recover from worst?

### Chapter 12 · AI in data platform work (weeks 13–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 12.1 What the tools do well | Generating SQL and transformation models, drafting ingestion code, explaining unfamiliar schemas, writing tests and documentation, summarising query logs | Generate five artifacts; record which passed review unchanged |
| 12.2 Verification that catches real errors | Parity checks against a trusted result, row and sum reconciliation, contract tests, dry-run scan estimates before execution, plan review | Build the verification harness every AI-written model must pass |
| 12.3 Metadata enrichment | Using models to draft column descriptions and classifications, with human approval and sampling audits | Draft documentation for 50 columns; audit a sample and report the error rate |
| 12.4 Agents that touch data | Read-only roles, scan and cost limits, query approval, audit; what must never be automated (consumption-side depth in [OV06B](../OV06B_semantic_layers_and_self_serve_analytics_with_ai/README.md)) | Design the permission model for a data agent and test its limits |
| 12.5 Failure log | The errors you actually found: joins that silently fan out, filters on the wrong grain, time zones, currency and unit mix-ups, deprecated table choices | Publish your own dated failure log with evidence and a test per entry |

**Check your understanding:** Why is a fan-out join the most dangerous AI SQL error? What verification would catch a wrong-grain filter that still returns plausible numbers? Which AI data task would you automate fully, and which never?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Platform charter, layers and SLAs | Charter with tiers, non-goals and five metrics |
| 2 | 2 | Lab 2 · Ingestion: incremental, CDC and a stream | Idempotency and backfill proof |
| 3 | 3 | Lab 3 · Layout, partitioning and maintenance | Scan-bytes before/after report |
| 4 | 4 | Lab 4 · Catalog, ownership and schema registry | **P1 due** (ingest-to-query slice) |
| 5 | 5 | Lab 5 · Engine comparison and plan tuning | Workload benchmark with method |
| 6 | 6 | Lab 6 · Environments, CI and contracts | Preview environment per pull request |
| 7 | 7 | Lab 7 · Orchestration, triggers and SLAs | Recovery evidence from a partial failure |
| 8 | 8 | Lab 8 · Quality checks, lineage and an incident drill | Mid-term (AI off): design and debugging |
| 9 | 9 | Lab 9 · Access, masking and deletion propagation | **P2 due** (governance and quality layer) |
| 10 | 10 | Lab 10 · Cost attribution and guardrails | Cost report with ranked levers |
| 11 | 11 | Lab 11 · Breaking change and disaster recovery | Recovery time measurements |
| 12 | 11 | Lab 12 · Migration with parity testing | Parity report and cutover criteria |
| 13 | 12 | Lab 13 · AI verification harness | Failure log with tests |
| 14 | 12 | Game day and platform review | **P3 due** |
| 15 | Review | Live platform exercise and oral defence of P3 | Final exam |

## Working with AI in this course

- **Use AI for:** first drafts of SQL and transformation models, ingestion scaffolding, test and documentation generation, reading unfamiliar schemas, summarising query logs to find expensive patterns, and drafting runbooks.
- **Do without AI (drills):** reading a query plan and diagnosing a slow query; choosing partition keys from a query log; designing contracts and SLAs; reconciling two tables that disagree; the mid-term and the final exercise are AI-off.
- **Verify AI output by:** running every generated model through parity checks against a trusted result and reconciling row counts and sums; dry-running to estimate scan bytes and cost before execution; enforcing contract tests; reviewing the plan for unintended fan-out; sampling generated documentation against the actual data.
- **Where AI still fails here:** keep a dated log with artifacts. Expect joins that silently multiply rows, filters applied at the wrong grain, aggregations that double-count after a backfill, confident use of a deprecated table when two similar ones exist, time-zone and currency errors, and invented column names that happen to compile in one dialect.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (13, each with code, measured numbers and a short write-up) | 25% |
| Projects P1–P3 | 35% |
| Mid-term (AI off): platform design and query/pipeline debugging | 10% |
| Final: live platform exercise (AI off) + oral defence of P3 | 30% |

**Mastery gate.** You pass when you can, with AI tools off: (1) add a new source to your platform end to end — ingestion, table, contract, tests, documentation, access — in under three hours; (2) given a slow and expensive query, cut its cost by at least 5× and explain each step from the plan; (3) given a schema change request, name every affected consumer from lineage and produce a safe migration plan; (4) reconcile two tables that disagree about the same metric and state which is authoritative and why.

## Industry reality

The components in this course are the ones job descriptions name: Iceberg or Delta on object storage, a catalog, Trino or Spark or a cloud warehouse, dbt-style transformation in version control, Airflow or Dagster, quality and lineage tooling, and a governance layer. The literature is public and short: the lakehouse paper ([CIDR 2021](https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf)), the Delta Lake paper ([VLDB 2020](https://www.vldb.org/pvldb/vol13/p3411-armbrust.pdf)), the Iceberg table specification, and Kleppmann's *Designing Data-Intensive Applications* for the systems reasoning underneath. Indian systems make good case material from public descriptions: UPI's transaction volumes published monthly by NPCI, ONDC's network data, and the open data published by government portals. Roles: Data Platform Engineer, Analytics Engineer, Data Infrastructure Engineer, Data Reliability Engineer, and increasingly "Data Platform SRE". Big-data specialists top the WEF's fastest-growing list to 2030 ([WEF 2025](https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf)).

**Interview questions from this course**

1. *Design a platform for a company with 200 million rows a day from Postgres, Kafka and five SaaS tools.* Strong answer: CDC from Postgres, stream landing with compaction, connectors for SaaS with incremental support, Iceberg or Delta on object storage with one catalog, transformation in version control with CI, tiered SLAs, quality gates on critical tables, lineage, access control and cost guardrails — and names what it would not build in year one.
2. *A dashboard shows last month's revenue 4% lower than finance's number. How do you find out why?* Strong answer: identify both definitions and grains, check freshness and completeness for the period, look for a backfill or late data, reconcile row-level with a sample, check currency and time zones, then fix the authority problem — one definition, documented, contracted.
3. *Your warehouse bill doubled. What are the first five things you check?* Strong answer: most expensive queries and dashboards, scan bytes per query and pruning effectiveness, idle warehouse time and auto-suspend, new full-refresh pipelines or failed-and-retried jobs, and a change in file sizes or partitioning; then guardrails.
4. *How do you stop upstream schema changes from breaking the platform?* Strong answer: producer contracts with validation at the boundary, schema registry compatibility modes, additive-change policy with expand-and-contract, consumer registry from lineage, a deprecation window, and alerting that pages the producer, not only the consumer.
5. *What makes a table trustworthy?* Strong answer: named owner, documented definitions and grain, tier with freshness and completeness SLAs, tests that run on every change, lineage to its sources, a contract for consumers, and a visible incident history.

## Resources (free first)

- **Architecture:** Armbrust et al., "Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics" (CIDR 2021) — https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf ; Armbrust et al., "Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores" (VLDB 2020) — https://www.vldb.org/pvldb/vol13/p3411-armbrust.pdf ; Apache Iceberg table specification — https://iceberg.apache.org/spec/ ; Melnik et al., "Dremel: Interactive Analysis of Web-Scale Datasets" (VLDB 2010)
- **Books:** Martin Kleppmann, *Designing Data-Intensive Applications* (O'Reilly, 2017); Ralph Kimball and Margy Ross, *The Data Warehouse Toolkit*, 3rd edition (Wiley, 2013); Zhamak Dehghani, *Data Mesh* (O'Reilly, 2022)
- **Engines and tools:** Trino documentation — https://trino.io/docs/current/ ; Apache Spark — https://spark.apache.org/docs/latest/ ; DuckDB — https://duckdb.org/docs/ ; dbt — https://docs.getdbt.com/ ; SQLMesh — https://sqlmesh.readthedocs.io/ ; Apache Airflow — https://airflow.apache.org/docs/ ; Dagster — https://docs.dagster.io/ ; Debezium — https://debezium.io/documentation/
- **Quality, lineage and governance:** OpenLineage — https://openlineage.io/docs/ ; Great Expectations — https://docs.greatexpectations.io/ ; Apache Iceberg documentation, including table maintenance — https://iceberg.apache.org/docs/latest/
- **Free data for labs:** data.gov.in — https://data.gov.in/ ; NPCI UPI statistics — https://www.npci.org.in/what-we-do/upi/product-statistics ; New York City TLC trip records — https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; GHTorrent-style public datasets on BigQuery public data — https://cloud.google.com/bigquery/public-data
- **Paid, optional:** cloud warehouse trials (Snowflake, BigQuery, Databricks) for Chapter 5 comparisons; every lab also runs on open-source engines with free tiers or local DuckDB.

## Sources

All checked October 2026.

- M. Armbrust et al., "Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics", CIDR 2021 — https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf
- M. Armbrust et al., "Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores", VLDB 2020 — https://www.vldb.org/pvldb/vol13/p3411-armbrust.pdf
- Apache Iceberg, table specification — https://iceberg.apache.org/spec/
- S. Melnik et al., "Dremel: Interactive Analysis of Web-Scale Datasets", VLDB 2010 — cited by title, authors and year; the paper is linked from the VLDB 2010 proceedings
- World Economic Forum, *Future of Jobs Report 2025* (big-data specialists as the fastest-growing role to 2030) — https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf
- OpenLineage specification and documentation — https://openlineage.io/docs/
- Digital Personal Data Protection Act, 2023 (India) — https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf ; Regulation (EU) 2016/679 (GDPR) — https://eur-lex.europa.eu/eli/reg/2016/679/oj
- M. Kleppmann, *Designing Data-Intensive Applications* (O'Reilly, 2017); R. Kimball and M. Ross, *The Data Warehouse Toolkit*, 3rd ed. (Wiley, 2013); Z. Dehghani, *Data Mesh* (O'Reilly, 2022) — books cited by title, author and year

_Last reviewed: 2026-10_
