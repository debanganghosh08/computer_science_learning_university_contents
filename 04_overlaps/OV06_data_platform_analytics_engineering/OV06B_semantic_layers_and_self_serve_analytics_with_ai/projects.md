# OV06B · Labs and projects

Build on the platform from [OV06A](../OV06A_building_a_modern_data_platform/README.md) if you took it; otherwise start from a local stack (DuckDB or Trino over public data, dbt or SQLMesh, one semantic-layer tool, one open-source BI tool). Use public or synthetic data only — the open sources in the course Resources — and never personal data from a real system. Every lab ships code, a short write-up with **measured** numbers, and the golden values it was checked against.

**The correctness rule.** Any metric you deliver has at least one golden value computed independently (by hand, in a spreadsheet, or in a second engine) and a test that fails if the metric drifts from it. A metric without a golden value is marked as not done.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Conflicting definitions and the baseline | Find three conflicting definitions of one metric; map the user groups and their recurring questions; measure the current request queue | Charter with non-goals, user map, the three definitions with their numeric difference, queue baseline (count and median age) | 4 h |
| 2 · Formal definitions and a metric tree | Ten metrics defined formally (measure, aggregation, filters, grain, time treatment); one metric tree that reconciles | Definitions table, the averaging-a-ratio error demonstrated with its size, fiscal-quarter and trailing-28-day metrics tested against hand-computed values | 5 h |
| 3 · Semantic layer in two tools | Implement the same three metrics in two semantic-layer tools; read and explain the generated SQL; block an unsafe combination | Both configurations, a comparison of what each tool can express, the refusal message for the unsafe combination, generated-SQL walkthrough | 6 h |
| 4 · Traps and the metric test suite | Reproduce fan-out, chasm, grain mismatch and duplicate-dimension errors; build the suite that catches all four; reconcile one metric to its source | Error sizes per trap, suite code and run, reconciliation report with tolerance and residual causes | 6 h |
| 5 · Pre-aggregation, caching and guardrails | Pre-aggregations from the query log; access-aware caching; scan and concurrency limits | Latency p50/p95 per surface before and after, storage cost of rollups, proof of no cross-user cache leakage, blocked expensive question with its message | 6 h |
| 6 · Row-level security and exports | Row-level rules for three roles; metric visibility; tenant scoping in an embed; export controls and audit | 12-case access matrix results, refused tampered tenant parameter with its log entry, export audit log, three auditor answers | 5 h |
| 7 · Four surfaces, one definition | Serve the same metrics through a BI dashboard, an API, a live spreadsheet connection and an embedded chart | Four working surfaces, identical numbers across all four (shown side by side), freshness displayed everywhere, maintenance-effort comparison with the old dashboard | 6 h |
| 8 · Natural language to a semantic query | Build both paths (NL → semantic query, NL → raw SQL) and compare on the same questions | Both implementations, per-question correctness table, classification of failure types, the metadata retrieval step with its measured accuracy gain | 7 h |
| 9 · Clarification, explanation and refusal | Clarifying questions for ambiguous inputs; an "explain this answer" panel; refusal categories | Five ambiguous questions answered with one good clarification each, explain panel with query, filters, freshness and lineage, correct-refusal rate | 5 h |
| 10 · Golden set and evaluation gate | 100 golden questions with verified results; five evaluation metrics; a release gate | Golden set (with holdout), the five metrics with intervals, grader calibration against human labels, the gate blocking a planted metadata regression | 7 h |
| 11 · Metric tools for an agent | Metric-level tool set, read-only role, scan/row/cost limits, provenance handling for free-text fields, audit | Tool definitions, ten agent tasks with verdicts, a stopped runaway exploration, one planted-instruction case handled, monthly audit report | 6 h |
| 12 · Certification, change and deprecation | Certify three metrics; execute one definition change with impact analysis; deprecate two unused dashboards | Certification records and badges visible on a surface, change announcement with effective date and restatement decision, deprecation evidence from usage data | 5 h |
| 13 · Uncertainty, causal guards and readouts | Uncertainty on three charts; a causal-phrasing guard; an experiment readout that withholds early results | Charts with intervals and small-sample warnings, guard behaviour on ten causal questions, readout surface refusing a peeked result | 5 h |
| 14 · AI summary review | Ten AI-written summaries of your own dashboards, classified error by error | Error taxonomy with counts, the two summary patterns you would allow, the dated failure log with a test per entry | 4 h |

## Projects

### P1 · A governed metric layer (L1, ~6 hours)

**Real-world inspiration.** The semantic-layer category exists because every organisation rediscovers the same problem: definitions duplicated across tools drift, and nobody can say which number is right. Tools differ ([dbt](https://docs.getdbt.com/), [Cube](https://cube.dev/docs), [Malloy](https://docs.malloydata.dev/), LookML-style modelling); the discipline does not.

**What to build.** A semantic layer for one business area (orders and revenue, or sessions and engagement) that two surfaces consume, with tests and ownership.

**Acceptance criteria**
- At least eight metrics and six dimensions defined formally, each with grain, additivity and time treatment documented in one line.
- Every metric has an independently computed golden value and a test; the suite runs in CI on every change.
- At least one unsafe metric–dimension combination is refused with a clear error rather than returning a wrong number.
- Two surfaces (for example a BI dashboard and an API client) return identical numbers for five questions, shown side by side.
- One existing dashboard is migrated and reconciled number by number before the switch; the reconciliation table is part of the submission.
- Each metric has an owner and a certification status visible to users.

**Stretch goals.** Add a metric tree whose levels reconcile automatically with a test; implement the same metrics in a second tool and report what did not translate.

**What it proves to an employer.** You can turn vague business language into tested definitions that many tools share — the core of analytics engineering.

### P2 · An evaluated self-serve analytics assistant (L2, ~15 hours)

**Real-world inspiration.** Natural-language querying is sold as solved and measured as not: BIRD showed execution accuracy falling sharply on realistic, dirty, large databases compared with earlier benchmarks ([Li et al., 2023](https://arxiv.org/abs/2305.03111)). A team that ships one responsibly does so with its own golden set and a gate.

**What to build.** An assistant that answers questions over your semantic layer, explains itself, refuses well, and is measured by an evaluation suite with a release gate.

**Acceptance criteria**
- The assistant produces **semantic queries**, not raw SQL, and every answer shows the metric, dimensions, filters, grain, freshness and lineage.
- A golden set of at least 100 real questions with verified expected results, split into development and holdout; the holdout is used only for release decisions.
- Reported with intervals: result-match accuracy, execution success rate, ambiguity-handling rate (asked instead of guessed), correct-refusal rate, and latency and cost per question.
- On ambiguous questions, the assistant asks one useful clarifying question at least 80% of the time instead of assuming; the measurement method is stated.
- Refusal categories are implemented for out-of-scope, missing-data and causal questions, with messages that tell the user what to do next.
- The release gate re-runs on model, prompt, metadata and semantic-definition changes and blocks a planted metadata regression; a benign change does not block.
- A trust report compares assistant answers with analyst answers on a sample of real questions and reports the request-queue change against the Chapter 1 baseline.

**Stretch goals.** Add a second model and report accuracy, latency and cost per question for both; add per-question cost attribution to teams.

**What it proves to an employer.** You can ship an AI data interface with evidence instead of a demonstration, and say exactly where it must not be trusted.

### P3 · The self-serve analytics platform for an organisation (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** The illustrative organisation: a mid-sized Indian consumer business with a finance team that closes the books monthly, a product team that iterates weekly, an operations team that watches hourly dashboards, and 200 staff who should not need SQL. One definition set has to serve all of them, with access control, cost limits and an AI interface that nobody has to double-check by hand.

**What to build.** The full consumption layer: certified metrics, four surfaces, access control, caching and cost guardrails, the evaluated assistant, agent tooling, governance process and a decision-quality layer.

**Acceptance criteria**
1. **Breadth.** At least 20 certified metrics across three business areas, each with owner, documented grain, golden value and tests; a metric catalogue people can browse.
2. **Consistency.** Four surfaces (governed BI, metric API, live spreadsheet connection, embedded chart) return identical numbers for a 10-question regression set, proven on every release.
3. **Access.** Row-level and column-level rules for at least four roles with a passing access matrix of at least 20 cases; tenant scoping on the embed with a refused tampering attempt; export controls with an audit log.
4. **Performance and cost.** Interactive p95 targets per surface met and reported; pre-aggregations chosen from the query log with their storage cost; cost per question measured and attributed per team with under 5% unattributed; guardrails that block runaway questions with helpful messages.
5. **Assistant.** P2's assistant in place, with its evaluation report on the holdout set, refusal behaviour, explain panel, and a stated list of question types for which a human analyst is required.
6. **Agent access.** Metric-level tools with read-only credentials, scan, row and cost limits, provenance handling for free-text fields, and a monthly audit report naming cost and question volume.
7. **Governance.** A certification process with three metrics taken through it; one definition change executed with lineage-based impact analysis, an effective date and a restatement decision; two deprecations justified by usage data; a literacy session delivered with a measured outcome.
8. **Decision quality.** Uncertainty shown on charts with small-sample warnings; a causal-phrasing guard; an experiment readout surface that refuses early results; ten AI summaries reviewed with an error taxonomy.
9. **Programme evidence.** A dashboard of programme metrics (request queue, certified coverage, self-serve share, accuracy, cost per question, trust survey) with the Chapter 1 baseline and next quarter's targets.
10. **Honesty.** One page naming what self-serve in your organisation must not be used for, the three biggest remaining risks, and what you would build next with another month.

**Stretch goals.** Run a two-week pilot with classmates as the business users and report adoption, accuracy and complaints; publish an anonymised write-up of the metric standard as a portfolio piece.

**What it proves to an employer.** You can make an organisation's numbers consistent, fast, governed and answerable in plain language — and prove the answers are right. This is the work that analytics platform and analytics engineering teams are hired for.

## Feeds into

- [DAN401 AI-Augmented Analytics: Text-to-SQL, Copilots and Their Failure Modes](../../../03_majors/data_analysis/year_4/DAN401_ai_augmented_analytics_text_to_sql_copilots/README.md): the service built here is what those copilots should query; your evaluation data is the evidence behind that course's failure-mode catalogue.
- [DAN404 Data Governance, Quality and Privacy for Analysts](../../../03_majors/data_analysis/year_4/DAN404_data_governance_quality_and_privacy_for_analysts/README.md): certification, access and export governance carry straight over.
- [OV05A Securing LLM Applications and Agents](../../OV05_ai_security_safety/OV05A_securing_llm_applications_and_agents/README.md): the agent-over-data tooling needs that course's controls if it is ever given write access.
- The [OV06 capstone](../README.md): P3 is the consumption half of the overlap's capstone platform.
- [THS501 Thesis or Capstone I](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md): semantic-layer-grounded question answering, ambiguity handling and trust measurement are open questions with publishable results.
- [LCH502 Career Launch and Founder Studio](../../../05_shared_years_3_to_5/LCH502_career_launch_and_founder_studio/README.md): a governed self-serve layer is a common first product for a small data consultancy.

_Last reviewed: 2026-10_
