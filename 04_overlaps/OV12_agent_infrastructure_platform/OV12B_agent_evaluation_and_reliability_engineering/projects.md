# OV12B · Labs and projects

The subject of this course is an agent you can run and change. Use the platform from [OV12A](../OV12A_running_agents_in_production_sandboxes_durable/projects.md) if you took it, or any agent you control: a coding agent on your own repositories, a support agent over a synthetic knowledge base, or a data-analysis agent over a public dataset. **Never evaluate using real customers' data without authorisation and de-identification**, and never run experiments on real users without their consent and a guardrail plan.

Every lab ships code, raw run records, and a write-up in which **every number has a confidence interval and every comparison states whether it was paired**. A result without uncertainty is not a result in this course. Every lab also reports the **cost and wall time of running the evaluation itself** — an eval nobody can afford to run is not a gate.

**Cost discipline.** Labs are sized for a small local model plus a modest hosted budget. Where a lab needs many runs, it says to reduce the suite rather than the rigour: 60 tasks with intervals beats 400 tasks with none. For platform-only tests, a scripted mock planner replaces the model entirely.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Success definition and agreement | Write the success definition for your agent; two people independently grade the same 50 trajectories; measure Cohen's kappa; revise the guidelines; measure again | Definition v1 and v2, both agreement figures, the adjudicated disagreements, and what the revision changed | 5 h |
| 2 · Suite from traffic | Stratified sampler over trace records with a written sampling policy; convert 20 traces into reproducible offline tasks with fixed environments; measure setup time and flakiness over 20 repeats | Sampler, 20 tasks each proven to run twice identically, environment harness, flakiness numbers, development/held-out/frozen split policy with hashes | 7 h |
| 3 · Checkers | Deterministic checkers for 10 tasks (exit codes, test suites, database state, schema validation) and rubrics for 10 more; report build cost per checker type | Checkers and rubrics, build-cost table, and the written rule for when you escalate from deterministic to rubric to judge | 5 h |
| 4 · Trajectory metrics and error taxonomy | Implement seven process metrics over trace data and report distributions; encode three policies as automatic checks; classify 100 real failures into a taxonomy you build by hand | Metric implementations with distribution plots, policy-violation rates, the taxonomy with 100 classified failures and the implied fix per class | 7 h |
| 5 · Judge calibration and bias | Write a rubric; measure position bias and verbosity bias in your judge quantitatively; calibrate against 100 human labels and report the error profile per class; pin and version the judge | Rubric, bias measurements with method, calibration report (agreement, precision and recall per class), the pinned judge configuration, and the shift observed under a judge change | 6 h |
| 6 · Statistics | Re-report your three most recent results with bootstrap or binomial intervals; power analysis for a 3-point improvement at 80% power; paired versus unpaired comparison of two prompts; pre-register a decision rule | Re-reported results (noting which differences vanished), power calculation with the suite-size decision and its cost, both comparisons, the pre-registration document | 6 h |
| 7 · Variance and task length | Measure run-to-run variance on 20 tasks at your production settings; decide repeats per task; bucket the suite by expected human time and report success per bucket | Variance measurements, the repeats decision with its arithmetic, success-by-task-length table | 4 h |
| 8 · Contamination, flakiness, rot | Run contamination checks (canary strings, suspicious perfection, leakage into prompts and few-shot examples); measure per-task flakiness over 10 repeats and quarantine; review 50 tasks for rot | Contamination report with quarantine list, flakiness table, task review with retire/fix/keep and a reason each, and ten new tasks targeting your top failure class | 6 h |
| 9 · CI gate and canary | Two-tier gate (fast on push, full nightly) with a cost cap; noise-aware thresholds using intervals and flaky-task exclusion; canary a prompt change with an automatic rollback trigger | Gate configuration, a run where it blocks a real regression, a run where it correctly does not block noise, canary and rollback demonstration, cost and time per gate run | 6 h |
| 10 · Failure modes, retries, breakers | Failure-mode table with observed frequency from traces; retry budgets with backoff and jitter; circuit breakers per tool and bulkheads per tenant; two degraded modes measured | Failure-mode table, retry-storm prevention evidence under an injected outage, containment demonstration, success rate and cost in each degraded mode | 6 h |
| 11 · Chaos suite | Ten injections: tool error, latency, malformed output, truncated response, provider 429 and 500, context overflow, stuck human step, silently wrong tool data, sandbox exhaustion; measure recovery rate per injection | Chaos harness, recovery-rate table, the worst case with its trace, and the bounded self-correction change with its success and cost deltas measured together | 6 h |
| 12 · SLOs, game day, labelling | SLI definitions with measurement queries, SLO document, error-budget policy with a freeze rule; a game day on two scenarios; a 200-label operation with gold questions and two labellers | SLI/SLO documents, game-day timelines with detection and containment times, postmortem with five dated actions, label quality and cost report, feedback-bias quantification | 7 h |
| 13 · Safety set and the upgrade drill | A 50-case safety set with both harmful-action and over-refusal cases, plus injection cases from OV12A; then a full model-upgrade drill between two models | Safety set with both error rates reported, behavioural-diff report by task class and task length, go/no-go decision with the rollback plan | 6 h |

## Projects

### P1 · An eval suite your team would trust (L1, ~6 hours)

**Real-world inspiration.** SWE-bench Verified exists because a share of the original benchmark's tasks were unsolvable or underspecified, and that could only be found by humans reading tasks one at a time. Every production eval suite goes through the same discovery: the suite is wrong before the agent is.

**What to build.** A reproducible evaluation suite for your agent: at least 60 tasks, fixed environments, a checker hierarchy, documented splits, and a report with uncertainty.

**Acceptance criteria**

- At least 60 tasks, with provenance recorded per task (mined from traffic, hand-written, or adapted from a public suite with its licence noted).
- Every task is reproducible: the same task run twice in a clean environment produces the same checker verdict, demonstrated over the whole suite.
- At least 20 tasks have deterministic checkers; the rest have rubrics or judges, and the written escalation rule explains each choice.
- Per-task flakiness is measured over at least five repeats; anything above a stated threshold is quarantined, not deleted, with a repair note.
- The suite is split into development, held-out and a frozen regression set; the frozen set's content hashes are recorded and it has not been inspected during development.
- A baseline report gives success rate with a confidence interval, process metrics as distributions, and cost and wall time for one full suite run.
- Two people grade 50 trajectories with your success definition and reach a stated agreement level; the disagreements are adjudicated and the definition revised.
- Contamination checks are run and documented, including a check that no task text appears in prompts or few-shot examples.

**Stretch goals.** Add a second agent (a different model or harness) and report a paired comparison. Add a public benchmark subset as an external reference point and discuss what it does and does not predict about your suite.

**What it proves to an employer.** You can build the measuring instrument, which is the prerequisite for every other improvement anyone will ask you to make.

### P2 · A regression gate that people respect (L2, ~15 hours)

**Real-world inspiration.** Gates get switched off when they are noisy, and nothing degrades faster than an agent nobody is gating. Making a probabilistic system's CI gate both sensitive and quiet is the engineering problem, and it is mostly statistics and flakiness management rather than tooling.

**What to build.** A full change-management pipeline for prompts, tools and models: a two-tier gate, canary deployment, rollback, and the statistics that make the gate trustworthy.

**Acceptance criteria**

- A fast tier runs on every change within a stated time and cost cap; a full tier runs nightly; both are configured in the repository and their cost per run is reported.
- Thresholds are interval-based rather than point comparisons, exclude quarantined flaky tasks, and are derived from the measured noise floor of the suite — which is itself reported with the method used.
- The gate blocks a genuinely injected regression (demonstrated) and does not block an equivalent-magnitude noise difference (demonstrated with at least ten repeated no-op runs, reporting the false-block rate).
- Gated metrics include accuracy, cost per completed task, p95 latency, step count, intervention rate and the safety set; a change that improves accuracy and doubles cost is shown failing the gate.
- Prompts, tools and model versions are all versioned; a canary rollout by tenant or traffic share is implemented with an automatic rollback trigger, and the rollback is demonstrated end to end.
- A pre-registered decision rule exists for one real change you made, and the write-up shows it was followed, including the number of variants tried and any multiplicity correction.
- An override path exists, with a named role and an audit record; the policy for when an override is acceptable is written down.
- An online evaluation design (A/B or interleaving) is specified with the unit of randomisation, guardrail metrics, required sample size and the ethics note; running it is optional, designing it is not.

**Stretch goals.** Add a nightly behavioural-diff report between the pinned model and the newest available model, so an upgrade is never a surprise. Add per-task-class gates so a regression in one class cannot be hidden by gains in another.

**What it proves to an employer.** You can make quality a property of the pipeline rather than of whoever happened to test it manually.

### P3 · Agent reliability programme (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** The public artefacts of this field — SWE-bench Verified, τ-bench's policy-following setting, METR's task-length framing, "Adding Error Bars to Evals", Google's SRE books — together describe a programme rather than a tool: define success, measure with uncertainty, gate changes, engineer for failure, run SLOs, review incidents, and keep humans in the loop honestly. Running that programme for one agent over a term is the portfolio piece.

**Scenario.** Take one agent and run its quality programme end to end for the whole course, with a dated log. The agent must do something with real side effects (editing repositories, updating records, sending messages in a channel you own) so that reliability engineering is not hypothetical.

**What to build.**

1. **The suite**, grown from P1 to at least 120 tasks across at least four task classes and three task-length buckets, with a frozen regression set, a safety set, and a measured noise floor.
2. **Trajectory evaluation**: the seven process metrics, policy-adherence checks, the hand-built error taxonomy maintained over the term with its distribution tracked.
3. **A calibrated judge** where judges are used: rubric, bias measurements, calibration against human labels, pinned version, and recalibration evidence after a judge change.
4. **The gate** from P2, operating on every change you make during the course.
5. **Reliability engineering**: failure-mode table with observed frequencies, retry budgets, circuit breakers, bulkheads, two measured degraded modes, bounded self-correction, and a standing chaos suite of at least ten injections running nightly.
6. **SLOs and error budget**: SLIs with measurement queries, targets agreed with a classmate acting as product owner, burn-rate alerts, a freeze rule, and the budget's actual consumption over the term.
7. **Incidents**: at least two game days plus every real failure that occurred, each with a blameless postmortem, dated actions and action completion tracked.
8. **The human flywheel**: a labelling operation with guidelines, gold questions, two labellers and measured quality; a user-feedback pipeline with its bias quantified; and the audit schedule that prevents the self-agreement trap.
9. **The model-upgrade drill**: a full behavioural diff between two models with a go/no-go decision, prompt adjustments, canary plan and rollback path.
10. **Three improvements shipped**, each with a pre-registered decision rule, a paired comparison, intervals, and the gate's verdict.

**Acceptance criteria**

- **Honesty:** every number in the final report has an interval and a stated method; every comparison states pairing, the number of variants tried, and any multiplicity correction. A classmate acting as a sceptical reviewer attacks three results for 30 minutes and finds no unstated assumption.
- **Suite quality:** flakiness is below a stated threshold for all non-quarantined tasks; the frozen set has never been used for development, and its first use is recorded; the contamination report covers the full suite.
- **Judge quality:** the judge's agreement with human labels and its error profile per class are reported; the write-up states which metrics the judge is not trusted for and why.
- **Gate behaviour:** over the term, the gate blocked at least one real regression and its false-block rate on no-op runs is reported; nobody overrode it without an audit record.
- **Reliability:** recovery rate per chaos injection is reported; the worst-case failure has a trace and a fix or an accepted-risk note; retry storms and cascading failures are demonstrably prevented.
- **SLOs:** the error budget's consumption is plotted over the term; at least one burn-rate alert fired and was acted on; the platform-failure versus task-failure split is measured, not asserted.
- **Incidents:** every incident, injected or real, has a postmortem whose actions are specific and tracked to completion; no action reads "improve the prompt" without a measurable sub-action.
- **Improvements:** the three shipped improvements each have a pre-registered rule, a paired result with an interval, and the cost and latency effect reported alongside accuracy; at least one improvement is honestly reported as not working.
- **Upgrade readiness:** the behavioural-diff report covers task class and task length, and the go/no-go decision and rollback plan are specific enough for someone else to execute.
- **Documentation:** a final report a new team member could use to take over the programme, plus the customer-facing statement of what can and cannot be promised about this agent.

**Stretch goals.** Publish the suite (de-identified, licences respected) with its documentation as an open benchmark for your task domain, including the known weaknesses. Write a two-page critique of a public agent benchmark with a concrete improvement proposal and send it to the maintainers. Add a multi-agent comparison showing whether decomposition helped, with intervals and cost attribution.

**What it proves to an employer.** You can own agent quality: define it, measure it defensibly, gate it, engineer around inherent failure, and run it as a programme with SLOs and incident discipline. With [OV12A's P3](../OV12A_running_agents_in_production_sandboxes_durable/projects.md) this is the complete agent-platform portfolio, and it answers the interview question these teams always ask: "how would you know if it got worse?"

## Feeds into

- [OV12A Running Agents in Production](../OV12A_running_agents_in_production_sandboxes_durable/README.md): the gate, chaos suite and SLOs built here run on that platform, and its traces and labelling queue are this course's raw material. The two P3 projects are designed to be presented together.
- [AIE501 Frontier Seminar: Long-Horizon Autonomous Agents and Agent Safety](../../../03_majors/ai_engineering/year_5/AIE501_frontier_seminar_long_horizon_autonomous_agents/README.md): evaluating long-horizon work with no reference answer, reward hacking and specification gaming are the seminar's open problems, and your error taxonomy is evidence for them.
- [OPS501 Frontier Seminar: Autonomous Infrastructure and Self-Healing Systems](../../../03_majors/devops_sre_platform_engineering/year_5/OPS501_frontier_seminar_autonomous_infrastructure/README.md): SLOs, error budgets and bounded self-correction for probabilistic systems continue there.
- [BE501 Frontier Seminar: Durable Execution, Serverless and Edge Backends](../../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md): the reliability patterns (retry budgets, breakers, bulkheads, compensations) applied to long-running workflows.
- [CAR401 Career Lab II](../../../05_shared_years_3_to_5/CAR401_career_lab_ii_interviews_system_design_and_ai/README.md): the eval and reliability programme is the strongest system-design story for AI-platform interviews; bring P3 as the case study.
- [THS501 Thesis or Capstone I](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) and [THS502](../../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md): judge calibration, evaluation of long-horizon tasks, and statistical methods for small expensive eval suites are all thesis-sized questions.

_Last reviewed: 2026-10_
