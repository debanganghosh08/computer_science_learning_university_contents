# OV06A · Labs and projects

Everything runs on infrastructure you control: a cloud account on free credits with object storage and a small warehouse trial, or a fully local stack (MinIO or local files, Iceberg or Delta, DuckDB and Trino in containers, dbt or SQLMesh, Dagster or Airflow). Each lab names what changes in the local version; no lab requires paid services. Use only public or synthetic data — the open sources in the course Resources, or generated data — never personal data from any real system. Every lab ships code in a repository, a short write-up with **measured** numbers, a budget-alarm screenshot where cloud services are used, and a teardown proof.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Platform charter, layers and SLAs | Write the charter (users, layers, owners, non-goals, five metrics); define three dataset tiers with freshness, completeness and availability promises | Charter (2 pages), architecture diagram with ownership marked, tier definitions, decision record with reversal cost | 4 h |
| 2 · Ingestion three ways | Incremental extraction with a watermark, log-based change data capture from a transactional database, and one stream landing as a table | Code, idempotency proof (two runs, identical results), delete propagated through CDC, backfill of one week with row-count reconciliation | 7 h |
| 3 · Layout, partitioning and maintenance | Compaction, partition choice from a real query log, scheduled maintenance with alerts | Scan-bytes and runtime before/after, file-count and storage figures, maintenance schedule with alert evidence | 6 h |
| 4 · Catalog, ownership and schemas | One catalog read by two engines; required metadata enforced in CI; a schema registry rejecting an incompatible producer change | Catalog configuration, cross-engine query proof, metadata coverage figure, rejected-change error message | 5 h |
| 5 · Engine comparison and plan tuning | Benchmark three engines on your own workload; make one query 5× cheaper from the plan alone | Benchmark method and results (warm and cold, repeated runs), the tuning write-up step by step | 6 h |
| 6 · Environments, CI and contracts | Dev/staging/prod separation, preview environment per pull request, test suite under 10 minutes, one published table contract | CI configuration, preview-environment evidence, test run time, a deliberate contract break failing CI | 6 h |
| 7 · Orchestration, triggers and SLAs | Task-graph and asset-based versions of one pipeline; arrival trigger replacing a schedule; SLA monitoring with owner routing | Both implementations with a comparison note, freshness gain measured, recovery from a partial failure without reprocessing successes | 6 h |
| 8 · Quality, lineage and a data incident | Seven categories of checks on a critical table; gates versus monitors; column-level lineage; an incident drill | Check code and test results, the gate/monitor justification, "what breaks if I drop this column" answered in under two minutes, incident timeline and consumer communication | 6 h |
| 9 · Access, masking and deletion | Three roles with expiring grants; one table served at three sensitivity levels; classification with alerting; deletion that reaches snapshots and marts | Access tests, masking evidence, unclassified-PII alert, deletion proof by query, three auditor answers | 6 h |
| 10 · Cost attribution and guardrails | Month cost breakdown, attribution to three teams, three levers applied, scan and concurrency guardrails | Cost report with ranked line items, under 5% unattributed, savings and performance effects per lever, blocked runaway query with its user message | 5 h |
| 11 · Breaking change and disaster recovery | Expand-and-contract migration with a deprecation window; recovery from a dropped table and a bad backfill | Consumer list from lineage, migration timeline, recovery time measurements, the runbooks you wrote | 5 h |
| 12 · Migration with parity testing | Move one workload to a second engine or platform; dual-run and prove parity | Parity report (row counts and metric values with tolerances), cutover criteria, rollback plan, decommissioning checklist | 6 h |
| 13 · AI verification harness | The checks every AI-written model must pass: parity, reconciliation, contract tests, dry-run cost, plan review | Harness code, five generated artifacts with verdicts, your dated failure log with a test per entry | 5 h |

## Projects

### P1 · One source, end to end (L1, ~6 hours)

**Real-world inspiration.** The platform's real test is how long it takes to add the next source. Teams with a good platform add one in a day; teams without one argue for a quarter.

**What to build.** A complete vertical slice for a single real public source (for example [NPCI UPI statistics](https://www.npci.org.in/what-we-do/upi/product-statistics), a [data.gov.in](https://data.gov.in/) dataset, or [NYC TLC trip records](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)): ingestion, table, transformation, tests, documentation, access and a dashboard-ready mart.

**Acceptance criteria**
- Ingestion is incremental and idempotent: running it twice produces identical results, proven by a checksum or row-count test.
- The table is registered in the catalog with owner, tier, description and column-level documentation; missing documentation fails CI.
- At least six quality checks run on every pipeline execution, including freshness and volume; a deliberately broken input is caught.
- A consumer-facing mart has a published contract; its grain is documented in one sentence and verified by a uniqueness test.
- Time from "source identified" to "queryable mart with tests" is measured and reported, with the three slowest steps named.
- One query over the mart is tuned with scan bytes reported before and after.

**Stretch goals.** Add a second source and a conformed dimension joining both; publish a small docs site generated from the project.

**What it proves to an employer.** You can take data from the outside world to a trustworthy table with tests, documentation and an owner — the daily work of an analytics or data platform engineer.

### P2 · The governance and quality layer (L2, ~15 hours)

**Real-world inspiration.** Most data platforms fail on trust, not on technology: nobody knows which table is authoritative, nobody is paged when a pipeline silently skips a day, and nobody can prove a deleted user is gone. Open standards exist for the plumbing ([OpenLineage](https://openlineage.io/docs/)), and data-protection law makes deletion and retention engineering requirements, not policies.

**What to build.** The layer that makes your platform trustworthy: contracts, tests, lineage, incident process, access control, classification and deletion propagation.

**Acceptance criteria**
- Every table has an owner, a tier and SLAs; a dashboard shows SLA compliance per tier for the last 30 days (simulated history is acceptable if labelled).
- At least two producer contracts are enforced at the ingestion boundary; a violation is detected, quarantined and routed to the producer, demonstrated.
- Column-level lineage is emitted to an open standard and answers impact questions for any column in under two minutes.
- Quality checks cover all seven categories on tier-1 tables; gates block and monitors alert, with the choice justified per check.
- Three roles have least-privilege access with expiring grants; one table is served at three sensitivity levels; a new unclassified column with likely PII raises an alert.
- A deletion request provably removes a subject from base tables, derived marts, snapshots and any cached extracts; the proof is a set of queries returning zero rows, and the retention policy explains what legally remains.
- A data-incident drill: a wrong number reaches a dashboard, is detected by a monitor, corrected, and communicated to consumers with a timeline; the review has five dated actions.

**Stretch goals.** Add anomaly detection on a metric with a measured false-positive rate; automate a weekly trust report per dataset tier.

**What it proves to an employer.** You can make data trustworthy and auditable — the difference between a pile of tables and a platform.

### P3 · A platform serving two consumer teams (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** A platform is judged by the teams on top of it. The two illustrative consumers here want different things from the same data: a finance team needs correctness and a monthly close it can defend, and a product analytics team needs freshness and fast iteration. Serving both from one platform without a special case for either is the real skill.

**What to build.** The platform end to end — at least three sources, a tiered model layer, orchestration, quality, lineage, access, cost guardrails and operations — serving both consumer teams through documented golden paths.

**Acceptance criteria**
1. **Self-service.** A new analytics engineer, given only your documentation, clones the repository and merges a working model change within one working day (a classmate attempts it; you log every stumble).
2. **Breadth.** At least three sources covering a database (CDC), a stream and files or an API; at least 15 models across staging, core and mart layers, each with documented grain.
3. **Dual guarantees.** Finance tables are tier 1 (correctness-first: full reconciliation, late-data handling, frozen monthly snapshots with a documented restatement process); product tables are tier 2 (freshness-first: a stated maximum lag, measured over 14 days).
4. **Correctness evidence.** A reconciliation report shows revenue (or an equivalent headline metric) agreeing between the raw source and the mart within a declared tolerance, with the causes of any difference explained.
5. **Reliability.** Platform SLOs with burn-rate alerts; pipeline success rate and freshness compliance reported; recovery from a dropped table and a bad backfill demonstrated with measured recovery times.
6. **Governance.** P2's layer applied across all three sources: contracts, lineage, tiers, access with expiry, classification, deletion propagation and audit answers.
7. **Cost.** Spend attributed per consumer team with under 5% unattributed; three levers applied with measured savings; guardrails that block a runaway query with a helpful message; a cost report per dashboard.
8. **Change safety.** One breaking schema change executed through expand-and-contract with a measured deprecation window and consumers notified from lineage; one workload migrated to a second engine with a parity report.
9. **Operations.** Runbooks for the five most likely failures; a 90-minute game day injecting failures in ingestion, transformation and serving, with detection and recovery times and an after-action report containing five dated actions.
10. **Honesty.** A one-page statement of what the platform does not support, what it would cost to add, and the three risks you would fix first with another month.

**Stretch goals.** Add a third consumer — an ML feature pipeline — and show which guarantees had to change (the platform side of this is [OV04A](../../OV04_mlops_ml_platform/OV04A_ml_platform_engineering/README.md)); publish an anonymised architecture write-up as a portfolio piece.

**What it proves to an employer.** You can build and run the platform an organisation's reporting and analytics depend on, serve consumers with conflicting needs, and defend its correctness, reliability and cost with numbers.

## Feeds into

- [OV06B · Semantic Layers and Self-Serve Analytics with AI](../OV06B_semantic_layers_and_self_serve_analytics_with_ai/README.md): the modelled marts, contracts and lineage from P3 are the foundation the semantic layer is defined over.
- [DEN401 Data Quality, Observability and Data Contracts](../../../03_majors/data_engineering/year_4/DEN401_data_quality_observability_and_data_contracts/README.md) and [DEN402 Cloud Data Platforms](../../../03_majors/data_engineering/year_4/DEN402_cloud_data_platforms_snowflake_bigquery/README.md): P2 and the engine comparison carry directly into both.
- [DEN404 Data Governance, Lineage and Privacy Engineering](../../../03_majors/data_engineering/year_4/DEN404_data_governance_lineage_and_privacy_engineering/README.md) and the [OV07 Privacy Engineering overlap](../../OV07_privacy_engineering/README.md): the deletion and classification work is the engineering half of privacy duties.
- [OV04A ML Platform Engineering](../../OV04_mlops_ml_platform/OV04A_ml_platform_engineering/README.md): dataset snapshots and contracts are what an ML platform needs for reproducibility.
- [THS501 Thesis or Capstone I](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md): partition and materialisation strategy, cost modelling and data-quality measurement are all thesis-sized questions.

_Last reviewed: 2026-10_
