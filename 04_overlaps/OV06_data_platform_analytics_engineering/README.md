# OV06 · Data Platform and Analytics Engineering

| Composed of | Overlap courses | When | Typical entry majors | Market pages |
|---|---|---|---|---|
| [DEN305](../../03_majors/data_engineering/year_3/DEN305_lakehouse_architecture_parquet_iceberg_and_delta/README.md) · [DAN304](../../03_majors/data_analysis/year_3/DAN304_analytics_engineering_dbt_modeling_and_semantic/README.md) · [CLD305](../../03_majors/cloud_engineering/year_3/CLD305_cloud_storage_and_managed_databases/README.md) | [OV06A](OV06A_building_a_modern_data_platform/README.md) · [OV06B](OV06B_semantic_layers_and_self_serve_analytics_with_ai/README.md) | Year 4 (semesters 7–8) | Data Engineering, Data Analysis, Cloud Engineering, Data Science, Backend Engineering | [DEN](../../06_career_and_market_readiness/01_market_map/roles/DEN_data_engineering.md) · [DAN](../../06_career_and_market_readiness/01_market_map/roles/DAN_data_analysis.md) · [CLD](../../06_career_and_market_readiness/01_market_map/roles/CLD_cloud_engineering.md) · [DSC](../../06_career_and_market_readiness/01_market_map/roles/DSC_data_science.md) |

## The job this overlap maps to

A **data platform engineer** builds the system that turns a company's scattered data into tables people can trust, and an **analytics engineer** turns those tables into defined metrics every team agrees on. In most organisations the two titles sit on the same platform and argue about the same bug: three dashboards, three numbers, nobody sure which is right.

Titles: Data Platform Engineer, Analytics Engineer, Analytics Platform Engineer, Data Infrastructure Engineer, Data Reliability Engineer, BI Engineer, Semantic Layer / Metrics Engineer. The work, concretely:

- land data from databases, event streams, SaaS tools and files into open table formats on object storage, incrementally and idempotently;
- run a catalog, partitioning, compaction and retention as scheduled services, not as heroics;
- industrialise transformation: environments, CI, tests, contracts, documentation;
- give every dataset an owner, a tier, freshness and completeness promises, lineage and an incident process;
- define metrics once in a semantic layer and serve them to dashboards, spreadsheets, notebooks, APIs and AI assistants;
- make self-serve fast, access-controlled and cheap — and measure whether people trust the answers.

## Why this overlap exists

Data engineers build pipelines and tables but often stop before the definitions; analysts define metrics inside dashboards where nobody can test or reuse them; cloud engineers own storage and cost but not semantics. The result is the familiar failure: pipelines are green, the warehouse bill doubles, and the quarterly number still has to be reconciled by hand the night before the board meeting.

| Composed course | Owns | Typical gap when taken alone |
|---|---|---|
| [DEN305](../../03_majors/data_engineering/year_3/DEN305_lakehouse_architecture_parquet_iceberg_and_delta/README.md) Lakehouse Architecture | Parquet, Iceberg and Delta, partitioning, snapshots | Catalogs and engines as one platform; consumption; cost per question |
| [DAN304](../../03_majors/data_analysis/year_3/DAN304_analytics_engineering_dbt_modeling_and_semantic/README.md) Analytics Engineering | dbt modelling, testing, first semantic layers | Ingestion, platform reliability, governance at scale, AI interfaces |
| [CLD305](../../03_majors/cloud_engineering/year_3/CLD305_cloud_storage_and_managed_databases/README.md) Cloud Storage and Managed Databases | Object storage, managed engines, storage economics | Data modelling, quality, lineage, metric semantics |

**Demand evidence (checked October 2026).** Big-data specialists are the fastest-growing job to 2030 in the World Economic Forum's employer survey, with data analysts and scientists also among the top growing roles ([WEF 2025](https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf)). The technical direction is equally public: the lakehouse argument ([Armbrust et al., CIDR 2021](https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf)) became the default architecture, and open table formats now let several engines read one copy of the data.

**Analysis.** AI raised the stakes rather than removing the work. An assistant that writes SQL against a raw warehouse schema inherits every ambiguity in it, and published benchmarks are blunt about the limits: accuracy falls sharply on realistic, dirty, large databases ([BIRD, Li et al., 2023](https://arxiv.org/abs/2305.03111)). A governed platform with a tested semantic layer is what makes an AI data interface safe to show a finance team — which is why these two courses belong together.

## Before you start

Catalog prerequisites for both overlap courses ([catalog.json](../../catalog.json)): **DEN305**, **DAN304** and **CLD305**. Neither course has a corequisite. If you come from data engineering, take DAN304 and ideally [DAN301](../../03_majors/data_analysis/year_3/DAN301_spreadsheets_to_sql_analytical_querying_in_depth/README.md) and [DAN302](../../03_majors/data_analysis/year_3/DAN302_business_statistics_and_experimentation/README.md) as electives — you will be defining business metrics, not only moving rows. If you come from data analysis, take DEN305 and ideally [DEN303](../../03_majors/data_engineering/year_3/DEN303_streaming_systems_kafka_and_flink/README.md) and [DEN304](../../03_majors/data_engineering/year_3/DEN304_orchestration_and_pipelines_airflow_and_dagster/README.md). Everyone benefits from [DEN301](../../03_majors/data_engineering/year_3/DEN301_data_modeling_and_warehousing/README.md) for dimensional modelling, which both courses assume as shared vocabulary.

## How to sequence the courses

| Semester | Prerequisites and composing courses | Overlap course |
|---|---|---|
| 5 (Y3) | DEN301, DEN305 (analysts take DEN305 as an elective); DAN301 | — |
| 6 (Y3) | DAN304 (engineers take it as an elective); CLD305; recommended DEN303, DEN304, DAN302 | — |
| 7 (Y4) | Recommended alongside: [DEN401](../../03_majors/data_engineering/year_4/DEN401_data_quality_observability_and_data_contracts/README.md) or [DEN402](../../03_majors/data_engineering/year_4/DEN402_cloud_data_platforms_snowflake_bigquery/README.md) | **OV06A** Building a Modern Data Platform |
| 8 (Y4) | Recommended alongside: [DAN401](../../03_majors/data_analysis/year_4/DAN401_ai_augmented_analytics_text_to_sql_copilots/README.md) or [DAN404](../../03_majors/data_analysis/year_4/DAN404_data_governance_quality_and_privacy_for_analysts/README.md) | **OV06B** Semantic Layers and Self-Serve Analytics with AI |
| 9–10 (Y5) | [THS501](../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md), [THS502](../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md) | Capstone below |

Division of labour: **OV06A** owns everything up to trustworthy marts — ingestion, table formats, catalog, engines, transformation, orchestration, quality, lineage, access, cost and operations. **OV06B** owns everything above them — metric semantics, correctness of generated queries, caching, access in the consumption layer, many surfaces from one definition, natural-language querying, evaluation, agent tooling and governance of self-serve. [DAN401](../../03_majors/data_analysis/year_4/DAN401_ai_augmented_analytics_text_to_sql_copilots/README.md) is the analyst's view of AI-assisted analytics; OV06B is the engineer's view of building and evaluating the service.

## The two overlap courses

| Course | Semester | What you can do at the end |
|---|---|---|
| [OV06A · Building a Modern Data Platform](OV06A_building_a_modern_data_platform/README.md) | 7 | Build and operate a platform: ingestion with CDC and streams, Iceberg or Delta with maintenance, one catalog, engine choice with evidence, transformation in CI with contracts, quality and lineage, access and deletion, cost guardrails, SLOs and migrations ([labs and projects](OV06A_building_a_modern_data_platform/projects.md)) |
| [OV06B · Semantic Layers and Self-Serve Analytics with AI](OV06B_semantic_layers_and_self_serve_analytics_with_ai/README.md) | 8 | Define metrics formally and implement them in a semantic layer, prove generated queries correct, serve four surfaces from one definition, build and *evaluate* a natural-language analytics assistant, expose metric tools to agents safely, and govern self-serve ([labs and projects](OV06B_semantic_layers_and_self_serve_analytics_with_ai/projects.md)) |

## Capstone: a platform an organisation can run on

**Scenario (illustrative).** A mid-sized Indian consumer business: a finance team that closes the books monthly and must defend every number, a product team that iterates weekly, an operations team watching hourly dashboards, and 200 staff who should not need SQL. Build the platform and the consumption layer that serve all four.

**Acceptance criteria (all measurable).**

1. **Breadth.** At least three sources — a transactional database through change data capture, an event stream, and files or an API — landing in open table formats with one catalog.
2. **Tiers that mean something.** Finance tables are correctness-first (reconciled to source within a declared tolerance, late data handled, frozen monthly snapshots with a restatement process); product tables are freshness-first with a stated maximum lag, measured over 14 days.
3. **Trust.** Every table has an owner, a tier, tests in CI, column-level lineage and a contract for consumers; an impact question ("what breaks if I drop this column?") is answered in under two minutes.
4. **Privacy.** A deletion request provably removes a subject from base tables, derived marts, snapshots and cached extracts, with the retention policy explaining what legally remains.
5. **Metrics.** At least 20 certified metrics with documented grain, additivity and time treatment, each with an independently computed golden value and a test; one definition change executed with lineage-based impact analysis and an effective date.
6. **Consistency.** Four surfaces (governed BI, metric API, live spreadsheet, embedded chart) return identical numbers for a 10-question regression set on every release.
7. **Self-serve with AI.** An assistant over the semantic layer, evaluated on at least 100 golden questions held out from tuning, reporting result accuracy, ambiguity handling, correct refusals, latency and cost per question — plus a stated list of question types that require a human analyst.
8. **Cost.** Spend attributed per team with under 5% unattributed; three levers applied with measured savings; guardrails that stop a runaway query or exploration with a helpful message.
9. **Operations.** Platform SLOs with burn-rate alerts; runbooks; one game day injecting failures in ingestion, transformation and serving, with detection and recovery times and five dated actions.
10. **Honesty.** One page naming what the platform and the assistant must not be used for, the three largest risks, and what you would build next.

## Roles it leads to

| Role | What people in it do | Entry route |
|---|---|---|
| Analytics Engineer | Model data and define metrics; own transformation, tests and documentation | OV06A P1 and OV06B P1 as portfolio evidence |
| Data Platform / Data Infrastructure Engineer | Build and run ingestion, storage, catalog, engines and orchestration as a product | OV06A P3 |
| Data Reliability Engineer | SLOs, quality, incidents, lineage and on-call for data | OV06A P2 plus [DEN401](../../03_majors/data_engineering/year_4/DEN401_data_quality_observability_and_data_contracts/README.md) |
| Analytics Platform / Metrics Engineer | Semantic layer, certified metrics, headless BI, caching and access | OV06B P1 and P3 |
| BI Engineer | Governed dashboards and embedded analytics on defined metrics | OV06B plus [DAN303](../../03_majors/data_analysis/year_3/DAN303_data_visualization_and_storytelling/README.md) |
| AI analytics engineer | Build and evaluate AI data interfaces and agent tooling over governed data | OV06B P2 plus [OV05A](../OV05_ai_security_safety/OV05A_securing_llm_applications_and_agents/README.md) if agents get write access |
| Data platform lead | Own the platform's roadmap, cost and contracts with producing and consuming teams | After two to four years in the roles above |

## Sources

All checked October 2026.

- World Economic Forum, *Future of Jobs Report 2025* — https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf
- M. Armbrust et al., "Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics", CIDR 2021 — https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf
- J. Li et al., "Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs" (BIRD), NeurIPS 2023 — https://arxiv.org/abs/2305.03111
- Apache Iceberg table specification — https://iceberg.apache.org/spec/
- Course prerequisites and paths: [`catalog.json`](../../catalog.json)

_Last reviewed: 2026-10_
