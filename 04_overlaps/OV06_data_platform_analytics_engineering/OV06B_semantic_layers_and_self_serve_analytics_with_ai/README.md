# OV06B · Semantic Layers and Self-Serve Analytics with AI

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 8 | 4 (≈ 120 hours) | L3 → L4 | [DEN305](../../../03_majors/data_engineering/year_3/DEN305_lakehouse_architecture_parquet_iceberg_and_delta/README.md), [DAN304](../../../03_majors/data_analysis/year_3/DAN304_analytics_engineering_dbt_modeling_and_semantic/README.md), [CLD305](../../../03_majors/cloud_engineering/year_3/CLD305_cloud_storage_and_managed_databases/README.md); [OV06A](../OV06A_building_a_modern_data_platform/README.md) strongly recommended | [DAN401](../../../03_majors/data_analysis/year_4/DAN401_ai_augmented_analytics_text_to_sql_copilots/README.md), [DAN404](../../../03_majors/data_analysis/year_4/DAN404_data_governance_quality_and_privacy_for_analysts/README.md), [THS501](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md), [LCH502](../../../05_shared_years_3_to_5/LCH502_career_launch_and_founder_studio/README.md) |

Part of the [OV06 Data Platform and Analytics Engineering overlap](../README.md), which joins the [Data Engineering major](../../../03_majors/data_engineering/README.md) and the [Data Analysis major](../../../03_majors/data_analysis/README.md), with [Cloud Engineering](../../../03_majors/cloud_engineering/README.md) underneath.

**What this course assumes from each side.** From the analytics side: [DAN304](../../../03_majors/data_analysis/year_3/DAN304_analytics_engineering_dbt_modeling_and_semantic/README.md) (dbt modelling and a first encounter with semantic layers), [DAN301](../../../03_majors/data_analysis/year_3/DAN301_spreadsheets_to_sql_analytical_querying_in_depth/README.md) (window functions, grain, careful SQL), [DAN302](../../../03_majors/data_analysis/year_3/DAN302_business_statistics_and_experimentation/README.md) (statistics and experiments) and [DAN305](../../../03_majors/data_analysis/year_3/DAN305_product_and_business_analytics_metrics_funnels/README.md) (what business metrics mean). From the data-engineering side: [DEN305](../../../03_majors/data_engineering/year_3/DEN305_lakehouse_architecture_parquet_iceberg_and_delta/README.md) and [DEN301](../../../03_majors/data_engineering/year_3/DEN301_data_modeling_and_warehousing/README.md) (tables, grain, dimensional modelling). From the cloud side: [CLD305](../../../03_majors/cloud_engineering/year_3/CLD305_cloud_storage_and_managed_databases/README.md).

**Where the boundaries are.** [OV06A](../OV06A_building_a_modern_data_platform/README.md) built the platform up to trustworthy marts; this course builds the **consumption layer** on top and never re-teaches ingestion, table formats or orchestration. [DAN401](../../../03_majors/data_analysis/year_4/DAN401_ai_augmented_analytics_text_to_sql_copilots/README.md) is the analyst's course on *using* copilots and knowing their failure modes; this course is the engineer's course on *building and evaluating* the service those copilots query, including the semantic layer that makes their answers correct. [DAN303](../../../03_majors/data_analysis/year_3/DAN303_data_visualization_and_storytelling/README.md) covers visual design; here a chart is only ever the surface of a defined metric.

## Why this course matters now

Ask three teams for last month's active users and you get three numbers. The cause is rarely bad SQL; it is that the definition lives in four dashboards, two notebooks and someone's head. A semantic layer fixes the cause: entities, dimensions and measures defined once, in version control, with owners and tests, and every surface — BI tool, spreadsheet, notebook, API, chat — asking the same definition for an answer. That mattered before AI; with AI it is the difference between a useful assistant and a confident liar. Text-to-SQL on a raw warehouse schema looks impressive in demonstrations and remains unreliable in production: the Spider benchmark ([Yu et al., 2018](https://arxiv.org/abs/1809.08887)) and then BIRD ([Li et al., 2023](https://arxiv.org/abs/2305.03111)), which deliberately added dirty values, large schemas and efficiency, showed that execution accuracy on realistic databases stays far below what a finance team would accept. A question answered against a governed semantic layer has a much smaller space in which to go wrong: the model chooses among named metrics and dimensions instead of inventing joins. The engineering job — define the semantics, make generated queries provably correct, cache them so they are fast, control who may see what, evaluate the assistant honestly, and measure whether people trust the answers — is this course.

## Learning outcomes

By the end you can:

1. **Diagnose** why an organisation's numbers disagree, and **separate** definition problems from data problems.
2. **Model** metrics formally: entities, dimensions, measures, grain, additivity, time grains, period-over-period, filters and metric trees.
3. **Implement** a semantic layer in a named tool and **generate** queries from semantic requests rather than hand-written SQL.
4. **Prove** correctness: build a test suite that catches fan-out, grain mismatch, non-additive measures, slowly changing dimensions, time-zone and fiscal-calendar errors.
5. **Make it fast**: pre-aggregations, materialised rollups, caching with correct invalidation, and a measured interactive latency target at a stated cost.
6. **Enforce** row-level and column-level access in the consumption layer, with multi-tenant scoping and auditable question logs.
7. **Serve** many surfaces from one definition: BI tools, spreadsheets, notebooks, APIs and embedded analytics.
8. **Build** a natural-language analytics interface that queries the semantic layer, asks clarifying questions, shows its query and refuses when it should.
9. **Evaluate** that interface with a golden question set, execution and result accuracy, ambiguity and abstention behaviour, and a release gate.
10. **Expose** data to agents safely: metric-level tools, read-only roles, scan and cost limits, approval and audit.
11. **Govern** self-serve: metric certification, definition-change workflow, deprecation, literacy, and measured adoption and trust.
12. **Protect** decision quality: uncertainty shown honestly, causal claims resisted, experiment readouts read correctly, and AI summaries checked.

## Chapters and lessons

### Chapter 1 · Why self-serve fails (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 The three-numbers problem | Definitions duplicated across dashboards and notebooks; "active user" with four meanings; what it costs an organisation | Find three conflicting definitions of one metric in a real open dataset project or your OV06A platform; document each |
| 1.2 Who asks questions | Executives, product managers, operations, support, sales, finance, analysts; frequency, latency tolerance and skill of each | Build the user map with each group's top five recurring questions |
| 1.3 The consumption layer's job | One definition, many surfaces; governed self-serve versus "everyone gets SQL access"; the analyst's queue as the metric to move | Measure the current request queue (count, median age) as your baseline |
| 1.4 Trust as the product | Why a correct answer nobody believes is worthless; the ingredients of trust (lineage, freshness, certification, reproducibility) | Define your trust scorecard: five observable signals |
| 1.5 Non-goals | What self-serve should never promise (causal claims, unbounded exploration without cost limits, replacing analysts) | Write the one-page charter with non-goals |

**Check your understanding:** Why does adding a dashboard often make the disagreement worse? Which user group's questions should the semantic layer serve first, and why? What would convince a finance director to trust a self-serve number?

### Chapter 2 · Metric semantics (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 The vocabulary | Entities, dimensions, measures, metrics, grain; a metric as a measure plus an aggregation plus a filter plus a grain | Write formal definitions for ten of your organisation's metrics |
| 2.2 Additivity | Additive, semi-additive (balances) and non-additive measures (distinct counts, ratios, averages); why ratios must be computed, never averaged | Break one metric by averaging a ratio; show the error size on real data |
| 2.3 Time | Time grains, period-over-period, trailing windows, calendars (fiscal years, Indian financial year, week start), time zones and event versus ingestion time | Implement a trailing-28-day and a fiscal-quarter metric; test both against hand-computed values |
| 2.4 Metric trees | Decomposing a headline metric into drivers (revenue = orders × average order value), consistency between levels | Build the metric tree for one headline metric; verify the levels reconcile |
| 2.5 Ownership and certification | Owner, definition, source models, tests, status (draft, certified, deprecated); a definition change as a reviewed event | Publish the metric catalogue entry template and fill three entries |

**Check your understanding:** Why is "average conversion rate across regions" usually wrong? What is the grain of your most-used metric, and what happens when a dimension is coarser? Who should be allowed to change the definition of revenue?

### Chapter 3 · Implementing a semantic layer (week 3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 The tool landscape | dbt's semantic layer and MetricFlow, Cube, Malloy, LookML-style modelling, warehouse-native semantic views; what each can express | Define the same three metrics in two tools; list what one supports and the other does not |
| 3.2 From request to SQL | How a semantic request (metrics, dimensions, filters, grain) becomes SQL; join-path selection; the generated query as a reviewable artifact | Read the generated SQL for three requests; explain each join the engine chose |
| 3.3 Multi-fact models | Joining two fact tables safely, conformed dimensions, denying unsafe combinations rather than returning wrong numbers | Configure your layer to refuse one unsafe metric–dimension combination with a clear error |
| 3.4 Versioning and CI | Semantic definitions in version control, tests on every change, preview environments, change review by the metric owner | Add CI that blocks a definition change without owner approval and a passing test |
| 3.5 Migration from dashboards | Extracting definitions from existing dashboards and notebooks, reconciling them, retiring duplicates | Migrate one real dashboard onto the semantic layer; reconcile every number before switching |

**Check your understanding:** Why is a generated query easier to trust than a hand-written one, once the layer is tested? What should the layer do when a requested combination is ambiguous? Why must the first migrated dashboard be reconciled number by number?

### Chapter 4 · Correctness in generated queries (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 The classic traps | Fan-out joins that multiply rows, chasm traps across two facts, grain mismatch, duplicate dimension rows | Reproduce each trap deliberately on your data; record the size of the error |
| 4.2 Distinct counts and ratios | Why distinct counts cannot be summed across partitions, approximate counting and when it is acceptable, ratio metrics defined as numerator and denominator | Implement a distinct-count metric correctly at three grains; compare with the naive version |
| 4.3 Slowly changing dimensions | As-of joins, current versus historical attribute, restating history or not, the business decision behind each | Build one metric both ways (current and historical attribute) and explain who needs which |
| 4.4 The metric test suite | Golden values computed independently, invariants (totals reconcile across grains), property tests (filters never increase a sum), regression tests on every change | Build the suite; it must catch all four traps from 4.1 |
| 4.5 Reconciliation with systems of record | Agreeing with the source system within a declared tolerance, explaining residual differences, frozen period snapshots | Reconcile one metric to its source and publish the tolerance and the explanation |

**Check your understanding:** Why does adding one dimension sometimes double a sum? When is an approximate distinct count acceptable, and who must agree? What invariant would have caught your worst metric bug?

### Chapter 5 · Performance and caching (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Interactive latency targets | What "fast enough" means for a dashboard, a filter change and an ad-hoc question; measuring p50 and p95 per surface | Set latency targets per surface and measure the current state |
| 5.2 Pre-aggregation | Rollups by grain and dimension set, choosing which to build from the query log, size versus coverage | Add pre-aggregations covering 80% of queries; report latency and storage |
| 5.3 Caching and invalidation | Result caches, cache keys that include access scope, invalidation on data refresh, stale-while-revalidate, the correctness risk of caching per user | Implement caching with access-aware keys; prove no cross-user leakage |
| 5.4 Cost control | Cost per question, scan limits, concurrency caps, expensive-query review, who pays for an exploratory session | Add guardrails; show a blocked expensive question and its user message |
| 5.5 Freshness as a contract | Surfacing "data as of" everywhere, agreeing freshness per metric, the trade with cost | Display freshness on every surface; measure the lag actually achieved |

**Check your understanding:** Why is a cache key without the access scope a security bug? How would you decide which pre-aggregations to build? What should a dashboard show when the pipeline is late?

### Chapter 6 · Access control in the consumption layer (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Row-level security | Filtering by the asking user's scope, where it must be enforced, testing it per role, performance implications | Implement row-level rules for three roles; test with a matrix of 12 cases |
| 6.2 Column and metric visibility | Masking sensitive dimensions, metrics only some roles may see, aggregate-only access with minimum-group thresholds | Serve one metric to two roles at different granularity |
| 6.3 Multi-tenancy | Tenant scoping in embedded analytics, token-based scoping, defence against parameter tampering | Build an embedded surface where a tampered tenant parameter is refused and logged |
| 6.4 Exports and downloads | Spreadsheet exports as the governance hole, watermarking, export limits and logs, personal data leaving the platform | Add export controls and an export audit log |
| 6.5 Auditing questions | Logging who asked what, retention of question logs, privacy of the question log itself | Answer three auditor questions about access from logs alone |

**Check your understanding:** Why is row-level security in the BI tool only weaker than in the semantic layer? What is the risk of a 50,000-row export with no watermark? Why can a question log itself be sensitive?

### Chapter 7 · One definition, many surfaces (week 7)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Headless analytics | Serving metrics over SQL, REST and GraphQL interfaces; the metric API as the organisation's contract | Expose your metrics over an API; query them from two different clients |
| 7.2 BI tools on top | Connecting a BI tool to the semantic layer instead of raw tables; what breaks; governed versus free-form exploration | Rebuild one dashboard on the governed path and compare maintenance effort |
| 7.3 Spreadsheets and notebooks | The surfaces people actually use; live connections instead of copied CSVs; reproducibility | Provide a spreadsheet live connection; test what a user does when offline |
| 7.4 Embedded analytics | Analytics inside a product, per-tenant performance, caching per tenant, cost attribution to customers | Embed one chart with tenant scoping and measure per-tenant latency |
| 7.5 Alerts and subscriptions | Metric thresholds, anomaly alerts, subscription digests, alert fatigue in business teams | Ship one metric alert; tune it until a week passes without a false alarm |

**Check your understanding:** Why does a copied CSV break trust even when its numbers were right? What changes about caching when analytics are embedded for 500 customers? Which of your surfaces is hardest to govern, and what would you do about it?

### Chapter 8 · Natural language over governed data (weeks 8–9)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 The architecture choice | Natural language to a *semantic query* versus natural language to raw SQL; why constraining the output space is the main defence against wrong answers | Implement both paths for ten questions; compare correctness and failure types |
| 8.2 What the benchmarks say | Spider ([Yu et al., 2018](https://arxiv.org/abs/1809.08887)) and BIRD ([Li et al., 2023](https://arxiv.org/abs/2305.03111)): execution accuracy, dirty values, large schemas, efficiency; why benchmark scores overstate production readiness | Write a one-page critique of a published accuracy claim for your own context |
| 8.3 Giving the model the right context | Metric and dimension catalogues, descriptions, synonyms, example questions, business glossary, retrieval over metadata rather than whole schemas | Build the metadata retrieval step; measure the accuracy gain it produces |
| 8.4 Ambiguity and clarification | Detecting underspecified questions (which time grain? which region definition?), asking one good clarifying question, defaults that are visible | Make your assistant ask for clarification on five ambiguous questions instead of guessing |
| 8.5 Showing the work | Returning the semantic query, the generated SQL, the filters applied, the freshness and the lineage with every answer | Add an "explain this answer" panel; test it on a sceptical classmate |
| 8.6 Refusing well | Out-of-scope questions, missing data, causal questions, questions needing an analyst; refusal messages that help | Implement refusal categories; measure how often refusal is correct |

**Check your understanding:** Why does a semantic layer shrink the model's space for being wrong? What single piece of metadata most improves accuracy on your own questions? When should the assistant refuse rather than answer?

### Chapter 9 · Evaluating an analytics assistant (week 10)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 The golden question set | Collecting real questions, writing expected results (not expected SQL), coverage across metrics and difficulty, holdout discipline | Build 100 golden questions with verified expected results |
| 9.2 Metrics that matter | Result-match accuracy, execution success, ambiguity-handling rate, correct-refusal rate, latency and cost per question; why "query similarity" is useless | Report all five metrics for your assistant with intervals |
| 9.3 Graders | Automated result comparison with tolerances, judge models for explanations, human review of a sample, inter-rater agreement | Calibrate your grader; report where it disagrees with humans |
| 9.4 Release gates | Thresholds per category, re-evaluation on model, prompt, metadata and semantic-definition changes, blocking a regression | Add the gate; prove it blocks a planted metadata regression |
| 9.5 Trust measurement in the wild | Agreement with analyst answers on sampled real questions, user-reported errors, abandonment, repeat use, the request-queue change | Publish the trust report; compare with your Chapter 1 baseline |

**Check your understanding:** Why is expected *result* a better target than expected SQL? What does a high accuracy and a falling usage rate mean together? Which change event in your stack most often breaks assistant accuracy?

### Chapter 10 · Agents and tools over data (week 11)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Tool design | Metric-level tools (list metrics, describe metric, query metric) rather than "run this SQL"; tool descriptions as the model's documentation | Implement the metric tool set; test it with an agent on ten tasks |
| 10.2 Guardrails | Read-only roles, scan and row limits, time-outs, cost ceilings per session, allow-listed exports | Enforce limits; demonstrate a stopped runaway exploration |
| 10.3 Agent-specific risks | Untrusted content in data fields influencing an agent, over-broad credentials, data exfiltration through exports and messages (defence depth in [OV05A](../../OV05_ai_security_safety/OV05A_securing_llm_applications_and_agents/README.md)) | Add provenance handling for free-text fields and test one planted-instruction case |
| 10.4 When agents may write | Writing back (annotations, tickets, forecasts) under approval; never silent writes to curated tables | Design and justify one write path with approval and audit |
| 10.5 Audit and accountability | Every agent question and answer logged with identity and cost; monthly review; who owns a wrong number an agent produced | Produce the monthly agent audit report for your platform |

**Check your understanding:** Why is a "run SQL" tool more dangerous than a "query metric" tool? What would stop an agent from exporting a customer list? Who is accountable when an agent's number reaches a board slide?

### Chapter 11 · Governing self-serve (week 12)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Certification | Draft, certified and deprecated metrics; the review that certifies; visible badges on every surface | Certify three metrics through your own process; show the badge in the BI tool |
| 11.2 Change management | Proposing a definition change, impact analysis from lineage, announcement, restatement of history or not, effective dates | Execute one definition change with impact analysis and a dated announcement |
| 11.3 Deprecation | Retiring metrics and dashboards nobody uses, usage data as the evidence, the grace period | Deprecate two unused dashboards with evidence and a migration note |
| 11.4 Literacy | Teaching grain, additivity and uncertainty to business users; documentation people read; office hours | Run a 45-minute session for classmates playing business users; measure what stuck |
| 11.5 Programme metrics | Request-queue size and age, certified-metric coverage, self-serve question share, accuracy, cost per question, trust survey | Publish the programme dashboard and set next quarter's targets |

**Check your understanding:** What evidence justifies deleting a dashboard someone built? Why does a definition change need an effective date? Which programme metric would you be judged on, and which would you actually watch?

### Chapter 12 · Decision quality, and AI's failure log (weeks 13–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 12.1 Uncertainty on the surface | Confidence intervals in dashboards, small-sample warnings, seasonality, why a 3% week-on-week move is often noise | Add uncertainty to three charts; test whether users change their reading |
| 12.2 Correlation and causation | Why self-serve tools invite causal claims; guarding the interface; routing causal questions to experiments and causal methods ([DSC304](../../../03_majors/data_science/year_3/DSC304_experimental_design_and_causal_inference/README.md), [DAN302](../../../03_majors/data_analysis/year_3/DAN302_business_statistics_and_experimentation/README.md)) | Add a guard that detects causal phrasing and responds usefully |
| 12.3 Experiment readouts | Reading an A/B result correctly, peeking, multiple comparisons, practical significance (Kohavi, Tang and Xu, *Trustworthy Online Controlled Experiments*, 2020) | Build an experiment readout surface that refuses to show a result before its sample is reached |
| 12.4 How AI summaries mislead | Narrative smoothing, selective highlighting, invented causes, plausible but unsupported comparisons | Review ten AI-written summaries of your own dashboards; classify every error |
| 12.5 The failure log and the programme | Your dated log of AI errors with a test for each; the one-page plan for running self-serve analytics responsibly | Publish the failure log and the programme plan |

**Check your understanding:** Why is an AI summary more dangerous than a wrong chart? What would you put in front of an executive who wants a cause for a 5% dip? Which of your own AI failures would recur tomorrow without a test?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Conflicting definitions and the baseline | Charter, user map, request-queue baseline |
| 2 | 2 | Lab 2 · Formal metric definitions and metric tree | Ten formal definitions; reconciling metric tree |
| 3 | 3 | Lab 3 · Semantic layer in two tools | **P1 due** (governed metric layer) |
| 4 | 4 | Lab 4 · Traps and the metric test suite | Suite catching all four traps |
| 5 | 5 | Lab 5 · Pre-aggregation, caching and guardrails | Latency and cost report |
| 6 | 6 | Lab 6 · Row-level security and export controls | 12-case access matrix results |
| 7 | 7 | Lab 7 · Four surfaces from one definition | Governed dashboard, API, spreadsheet, embed |
| 8 | 8 | Lab 8 · Natural language to semantic query | — |
| 9 | 8 | Lab 9 · Clarification, explanation and refusal | Mid-term (AI off): metric design and debugging |
| 10 | 9 | Lab 10 · Golden set and evaluation gate | **P2 due** (evaluated assistant) |
| 11 | 10 | Lab 11 · Metric tools for an agent, with limits | Agent audit report |
| 12 | 11 | Lab 12 · Certification, change and deprecation | Programme dashboard with targets |
| 13 | 12 | Lab 13 · Uncertainty, causal guards and readouts | Experiment readout surface |
| 14 | 12 | Lab 14 · AI summary review | **P3 due** |
| 15 | Review | Live question clinic and oral defence of P3 | Final exam |

## Working with AI in this course

- **Use AI for:** drafting metric descriptions and synonyms for the catalogue, generating candidate golden questions for human verification, drafting semantic-layer configuration, writing tests, and summarising query logs to find what users actually ask.
- **Do without AI (drills):** computing golden values by hand; diagnosing a fan-out or grain error from a generated query; designing the metric tree; the mid-term and the final question clinic are AI-off.
- **Verify AI output by:** checking every generated metric against an independently computed golden value; reading the generated SQL for fan-out and grain before accepting a definition; testing access rules with a role matrix rather than trusting configuration; planting a metadata regression to prove the evaluation gate can fail.
- **Where AI still fails here:** keep a dated log with artifacts. Expect ratio metrics defined as averages of ratios, distinct counts summed across partitions, filters applied after aggregation, time zones and fiscal calendars silently wrong, confident selection of a deprecated metric when two similar ones exist, and summaries that assert a cause the data cannot support.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (14, each with code, measured numbers and a short write-up) | 25% |
| Projects P1–P3 | 35% |
| Mid-term (AI off): metric design and query debugging | 10% |
| Final: live question clinic (AI off) + oral defence of P3 | 30% |

**Mastery gate.** You pass when you can, with AI tools off: (1) given a business question in plain words, produce a formal metric definition with grain, additivity and time treatment, and implement it with a passing golden-value test, in 45 minutes; (2) find the error in a generated query that returns a plausible but wrong number, and name the invariant that would have caught it; (3) reconcile one metric to a system of record and state the tolerance and the residual causes; (4) report your assistant's accuracy, ambiguity and refusal behaviour honestly, including where you would not let a finance team rely on it.

## Industry reality

Semantic layers moved from a Looker-specific idea to a category: dbt's semantic layer with MetricFlow, Cube, Malloy and warehouse-native semantic views all implement the same core — define once, query everywhere — and vendors now market "AI-ready" semantics for exactly the reason this course gives: a constrained query space is easier to get right. The honest state of natural-language querying is published and worth reading: Spider established the task, and BIRD showed accuracy drops sharply on realistic, dirty, large databases ([Li et al., 2023](https://arxiv.org/abs/2305.03111)). Roles: Analytics Engineer, Analytics Platform Engineer, Semantic Layer / Metrics Engineer, BI Engineer, and increasingly "AI analytics engineer" for the evaluation and tooling work in Chapters 8–10. Interviews in this area are concrete: define a metric precisely, spot a fan-out, explain how you would make a chatbot's numbers trustworthy, and say how you measured trust.

**Interview questions from this course**

1. *Three dashboards disagree about monthly active users. What do you do?* Strong answer: compare definitions and grains first, not the SQL; pick one owner and one definition; implement it in the semantic layer with golden-value tests; reconcile each dashboard number before migrating; deprecate duplicates with an announcement and an effective date.
2. *Define "revenue" so an AI assistant can answer questions about it.* Strong answer: measure, aggregation, filters, grain, currency and conversion rule, recognition timing, refunds and taxes, time zone and calendar, allowed dimensions, forbidden combinations, owner, tests, certification status.
3. *Your text-to-SQL assistant is 85% accurate on a benchmark. Would you ship it to finance?* Strong answer: no — asks which benchmark and how it maps to their questions, demands a golden set of the organisation's own questions, separates result accuracy from execution success, insists on showing the query and freshness, defines refusal behaviour and an escalation path, and sets a gate for model and metadata changes.
4. *How do you keep self-serve fast and cheap?* Strong answer: pre-aggregations chosen from the query log, access-aware caching with correct invalidation, scan and concurrency limits, cost per question measured and attributed, expensive-dashboard review, and freshness agreed per metric rather than maximised everywhere.
5. *An executive asks why signups dropped 5%.* Strong answer: checks the metric definition and data freshness first, then seasonality and sample size, segments honestly, states uncertainty, refuses to assert a cause the data cannot support, and proposes an experiment or a causal design for the real question.

## Resources (free first)

- **Semantic layers:** dbt documentation, including the semantic layer and MetricFlow — https://docs.getdbt.com/ ; Cube documentation — https://cube.dev/docs ; Malloy — https://docs.malloydata.dev/ ; Google Looker documentation (LookML modelling) — https://cloud.google.com/looker/docs
- **Modelling foundations:** Ralph Kimball and Margy Ross, *The Data Warehouse Toolkit*, 3rd edition (Wiley, 2013); Martin Kleppmann, *Designing Data-Intensive Applications* (O'Reilly, 2017)
- **Natural-language querying:** Yu et al., "Spider: A Large-Scale Human-Labeled Dataset for Complex and Cross-Domain Semantic Parsing and Text-to-SQL Task" (EMNLP 2018) — https://arxiv.org/abs/1809.08887 ; Li et al., "Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs" (BIRD, NeurIPS 2023) — https://arxiv.org/abs/2305.03111 ; the Spider leaderboard and dataset — https://yale-lily.github.io/spider
- **Decisions and experiments:** Ron Kohavi, Diane Tang and Ya Xu, *Trustworthy Online Controlled Experiments* (Cambridge University Press, 2020); the experiment guide at https://exp-platform.com/
- **Engines for labs:** DuckDB — https://duckdb.org/docs/ ; Trino — https://trino.io/docs/current/ ; Apache Superset (open-source BI) — https://superset.apache.org/docs/intro ; Metabase (open-source BI) — https://www.metabase.com/docs/latest/
- **Safety of data agents:** OWASP Top 10 for LLM Applications 2025 — https://genai.owasp.org/llm-top-10/
- **Free data for labs:** data.gov.in — https://data.gov.in/ ; NPCI UPI statistics — https://www.npci.org.in/what-we-do/upi/product-statistics ; NYC TLC trip records — https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page
- **Paid, optional:** hosted semantic-layer and BI tiers; every lab runs on open-source tools or free tiers.

## Sources

All checked October 2026.

- T. Yu et al., "Spider: A Large-Scale Human-Labeled Dataset for Complex and Cross-Domain Semantic Parsing and Text-to-SQL Task", EMNLP 2018 — https://arxiv.org/abs/1809.08887
- J. Li et al., "Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs" (BIRD), NeurIPS 2023 — https://arxiv.org/abs/2305.03111
- dbt Labs documentation (semantic layer, MetricFlow, model contracts) — https://docs.getdbt.com/
- Cube documentation (semantic layer, pre-aggregations) — https://cube.dev/docs
- Malloy documentation — https://docs.malloydata.dev/
- Google Looker documentation (LookML) — https://cloud.google.com/looker/docs
- OWASP Top 10 for LLM Applications 2025 — https://genai.owasp.org/llm-top-10/
- R. Kohavi, D. Tang and Y. Xu, *Trustworthy Online Controlled Experiments* (Cambridge University Press, 2020); R. Kimball and M. Ross, *The Data Warehouse Toolkit*, 3rd ed. (Wiley, 2013) — books cited by title, author and year

_Last reviewed: 2026-10_
