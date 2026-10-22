# OV12B · Agent Evaluation and Reliability Engineering

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 8 | 4 (≈ 120 hours) | L3 → L4 | [AIE304](../../../03_majors/ai_engineering/year_3/AIE304_tool_use_and_ai_agents_loops_harnesses_memory/README.md), [OPS303](../../../03_majors/devops_sre_platform_engineering/year_3/OPS303_observability_metrics_logs_traces/README.md), [BE304](../../../03_majors/backend_engineering/year_3/BE304_asynchronous_systems_queues_streams_and_event/README.md); corequisites [AIE401](../../../03_majors/ai_engineering/year_4/AIE401_multi_agent_systems_mcp_and_orchestration/README.md), [OPS403](../../../03_majors/devops_sre_platform_engineering/year_4/OPS403_aiops_and_agentic_operations/README.md); strongly recommended [OV12A](../OV12A_running_agents_in_production_sandboxes_durable/README.md) | [AIE501](../../../03_majors/ai_engineering/year_5/AIE501_frontier_seminar_long_horizon_autonomous_agents/README.md), [OPS501](../../../03_majors/devops_sre_platform_engineering/year_5/OPS501_frontier_seminar_autonomous_infrastructure/README.md), [BE501](../../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md), [THS501](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) |

The second of the two courses in the **[OV12 Agent Infrastructure and Platform Engineering](../README.md)** overlap, built on [AIE401](../../../03_majors/ai_engineering/year_4/AIE401_multi_agent_systems_mcp_and_orchestration/README.md) × [OPS403](../../../03_majors/devops_sre_platform_engineering/year_4/OPS403_aiops_and_agentic_operations/README.md) × [BE501](../../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md). [OV12A](../OV12A_running_agents_in_production_sandboxes_durable/README.md) made agents runnable, traceable, bounded and safe. OV12B answers the question that follows: is it any good, how would you know, and how do you keep it good when the model underneath changes next month? It assumes OV12A's traces, budgets and sandboxes exist, and it does not re-teach isolation or durable execution.

**What it assumes from each parent major**

- From **[AI engineering](../../../03_majors/ai_engineering/README.md)**: [AIE304](../../../03_majors/ai_engineering/year_3/AIE304_tool_use_and_ai_agents_loops_harnesses_memory/README.md) for the agent loop, and [AIE401](../../../03_majors/ai_engineering/year_4/AIE401_multi_agent_systems_mcp_and_orchestration/README.md) (co-requisite) for orchestration and multi-agent structure. You already know how to build an agent and how to write a prompt; this course is about measurement, not capability.
- From **[DevOps, SRE and platform engineering](../../../03_majors/devops_sre_platform_engineering/README.md)**: [OPS303](../../../03_majors/devops_sre_platform_engineering/year_3/OPS303_observability_metrics_logs_traces/README.md) for observability and [OPS403](../../../03_majors/devops_sre_platform_engineering/year_4/OPS403_aiops_and_agentic_operations/README.md) (co-requisite) for agentic operations. SLOs, error budgets, canaries, chaos testing, incident review and postmortems are taken as known practice and applied to a system whose failures are partly inherent.
- From **[backend engineering](../../../03_majors/backend_engineering/README.md)**: [BE304](../../../03_majors/backend_engineering/year_3/BE304_asynchronous_systems_queues_streams_and_event/README.md) for the failure semantics of distributed calls — retries, timeouts, partial failure — which is what agent reliability engineering is mostly about once the model is held constant.
- **Statistics note.** The course needs confidence intervals, paired tests, agreement statistics and power analysis. These are taught here from scratch at the level needed; students who have taken a statistics course will move faster.

## Why this course matters now

Agent benchmarks matured quickly and so did the ways of misreading them. SWE-bench put software-engineering agents on a shared task set ([Jimenez et al., ICLR 2024](https://arxiv.org/abs/2310.06770)) and OpenAI's human-validated SWE-bench Verified subset followed in August 2024 because a share of the original tasks were unsolvable or ambiguous ([OpenAI](https://openai.com/index/introducing-swe-bench-verified/)). GAIA tested assistants on questions that are easy for people and hard for systems ([Mialon et al., ICLR 2024](https://arxiv.org/abs/2311.12983)); WebArena put agents in a reproducible web environment ([Zhou et al., ICLR 2024](https://arxiv.org/abs/2307.13854)); τ-bench added the realistic case of an agent talking to a user while following a policy ([Yao et al., 2024](https://arxiv.org/abs/2406.12045)); OSWorld moved to whole-computer tasks ([Xie et al., NeurIPS 2024](https://arxiv.org/abs/2404.07972)). Meanwhile the statistics of evaluation got the attention it needed: Miller's "Adding Error Bars to Evals" (2024) made the case that most reported eval numbers lacked the uncertainty estimates that would make them comparable ([Anthropic](https://arxiv.org/abs/2411.00640)), and METR's time-horizon work framed agent capability as a distribution over task length rather than a single score ([Kwa et al., 2025](https://arxiv.org/abs/2503.14499)).

This is where the engineering is. A benchmark number tells you almost nothing about whether your agent works for your users, and a 2% improvement on 50 tasks is usually noise. Your own eval suite, built from real traffic, with trajectory-level inspection, known-flaky tasks quarantined, confidence intervals on every claim, regression gates in CI and a plan for the day the model provider ships an update — that is the artefact. AI will write your judge prompts and your eval harness; it will not tell you that your judge prefers longer answers, that your test set has leaked into your few-shot examples, or that your success rate rose because your judge got more lenient.

## Learning outcomes

By the end you can:

1. **Define** task success for a real agent precisely enough that two people grade 50 trajectories and agree, and **measure** that agreement.
2. **Build** an eval suite from production traffic and curated tasks, with a reproducible environment, deterministic checks where possible, and a documented sampling policy.
3. **Evaluate** trajectories, not only outcomes: tool-call correctness, step efficiency, recovery from errors, unnecessary actions, and policy adherence.
4. **Use** LLM-as-judge correctly: rubric design, pairwise comparison, position and verbosity bias measurement, calibration against human labels, and the cases where a judge must not be used.
5. **Report** results with uncertainty: bootstrap confidence intervals, paired comparisons, power analysis for the number of tasks you need, and multiple-comparison discipline.
6. **Detect and manage** contamination, flakiness, environment drift and task rot in a suite you maintain over months.
7. **Gate** changes in CI: regression thresholds, canaries, shadow runs, and the policy for a model-provider upgrade.
8. **Engineer** reliability: retries and compensations, circuit breakers, timeouts, graceful degradation, fallback paths, and chaos testing of tool and provider failures.
9. **Set** SLOs for a probabilistic system, run error budgets honestly, and **lead** an incident review for an agent failure.
10. **Build** the human-labelling flywheel: queues, guidelines, quality control, and the feedback loop into evals and prompts — without letting it become self-congratulatory.

## Chapters and lessons

### Chapter 1 · What "works" means (week 1)

| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Success is a definition, not a measurement | Outcome correctness, user-goal satisfaction, policy compliance, cost and latency constraints; writing a success definition that two graders apply identically | Write the success definition for one real agent; have a classmate grade 50 trajectories with it |
| 1.2 Agreement | Cohen's kappa and Krippendorff's alpha, why raw agreement percentage misleads, adjudication, and improving guidelines until agreement rises | Measure agreement on those 50; revise the definition; measure again |
| 1.3 The levels of evaluation | Unit (one tool, one prompt), trajectory (the whole run), task suite (many runs), online (real users); what each can and cannot tell you | Map your agent's known failures to the level that would have caught each |
| 1.4 Reading the benchmark literature properly | SWE-bench and SWE-bench Verified and why the subset exists; GAIA; WebArena; τ-bench; OSWorld; MLE-bench; AgentBench; HELM as an evaluation framework; what each measures and what it leaves out | For two benchmarks, write what a high score does and does not predict about your product |

**Check your understanding:** Why did SWE-bench need a human-validated subset? What is your agent's success definition in one sentence, and would a stranger apply it the same way? Which evaluation level is missing from your current setup?

### Chapter 2 · Building a suite from your own traffic (week 2)

| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Mining traffic | Sampling from OV12A's trace stream: stratified by task type, outcome, cost and tenant; over-sampling failures; privacy and consent for using real data | Build the sampler; produce a 200-task candidate pool with the sampling policy written down |
| 2.2 Turning a run into a task | Capturing the initial state, inputs, fixtures and expected outcome; de-identification; making the task runnable offline; mocking external services faithfully | Convert 20 traces into reproducible tasks; prove each runs twice with the same result |
| 2.3 Environments | Containerised environments with fixed state, database snapshots, recorded HTTP interactions, time freezing, seeded randomness; the environment as the hard part of agent evaluation | Build the environment harness; measure task setup time and flakiness over 20 repeats |
| 2.4 Checkers | Deterministic checks first (exit code, test suite, database state, schema validation), then rubric checks, then judges; the hierarchy and why you push work down it | Write a deterministic checker for 10 tasks and a rubric for 10 more; report what each cost to build |
| 2.5 Suite hygiene | Splitting development and held-out sets, keeping a frozen regression set, rotating the development set, documenting every task's provenance and licence | Define the split policy; freeze a regression set and record its hashes |

**Check your understanding:** Why is a held-out set that you look at every week no longer held out? What makes an agent task reproducible, and which part of yours is not? Why is a deterministic checker worth ten times its development cost?

### Chapter 3 · Trajectory evaluation (week 3)

| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Beyond the final answer | Right answer by luck, right answer at ten times the cost, right answer after a destructive action; why outcome-only metrics hide the failures that matter in production | Find three runs in your traces that pass on outcome and fail on process |
| 3.2 Process metrics | Steps per task, redundant and repeated calls, tool-selection accuracy, argument correctness, recovery rate after a tool error, loop detection, time to first useful action | Implement all seven over your trace data; report distributions, not means |
| 3.3 Policy adherence | Checking that the agent followed required procedure (asked before acting, cited a source, respected scope), as in τ-bench's policy-following setting | Encode three policies as automatic checks; measure violation rate |
| 3.4 Error taxonomy | Building a failure taxonomy from real runs: misunderstanding, planning error, tool misuse, tool failure, context loss after compaction, hallucinated state, premature stop, injection-induced action | Classify 100 failures; report the distribution and what each class implies for a fix |
| 3.5 Counterfactual inspection | Replaying a run with one change (prompt, model, tool, one step's output) to find what caused the failure; minimal reproducing trajectories | Reduce one failing run to a minimal reproduction |

**Check your understanding:** Which failure class is most common for your agent, and what is the cheapest fix for it? Why do you report distributions of steps per task rather than the mean? What is a minimal reproduction for a non-deterministic failure?

### Chapter 4 · LLM-as-judge, used responsibly (week 4)

| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 When a judge is appropriate | Open-ended output with no deterministic check; never for a question a checker could answer; never as the only measure of a safety-relevant property | Decide for 15 of your checks whether a judge is appropriate, and justify each |
| 4.2 Rubrics | Writing a rubric a human could apply: criteria, anchors, examples, a decision procedure; binary and ordinal scales over vague 1–10 scores | Write a rubric; have two classmates apply it and measure agreement |
| 4.3 Known biases | Position and order effects, verbosity preference, self-preference for a model's own style, sensitivity to formatting; mitigations (randomised order, pairwise comparison, reference answers) as discussed in the MT-Bench and Chatbot Arena work (Zheng et al., 2023) | Measure position bias and verbosity bias in your own judge, quantitatively |
| 4.4 Calibration against humans | Treating the judge as a classifier against human labels: agreement, precision and recall per class, where it systematically errs, and the correction factor | Calibrate your judge on 100 human-labelled examples; report its error profile |
| 4.5 Judge drift and cost | Judges change when the judge model is upgraded; pinning the judge version, re-calibrating on a change, the cost of judging at scale, sampling instead of judging everything | Pin and version your judge; re-run calibration under a judge change and report the shift |

**Check your understanding:** Why does a judge score that improves after a prompt change need a second explanation? What does pairwise comparison fix that scoring does not? When is your judge's error profile too large to use the metric at all?

### Chapter 5 · Statistics for evals (weeks 5–6)

| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Uncertainty, always | Binomial confidence intervals for success rates, bootstrap intervals for derived metrics, clustered uncertainty when tasks come in families; Miller, "Adding Error Bars to Evals" (2024) | Re-report your last three results with intervals; see which differences disappear |
| 5.2 How many tasks | Power analysis for detecting a given improvement, the cost of a task, the trade-off between suite size and runs per task, variance from the agent's own non-determinism | Compute the suite size needed to detect a 3-point improvement at 80% power; then decide what you can afford |
| 5.3 Paired comparison | Running both variants on the same tasks and the same seeds, McNemar's test for paired binary outcomes, variance reduction from pairing | Compare two prompts paired and unpaired; report both intervals |
| 5.4 Multiplicity | The number of comparisons you silently made, correction methods, pre-registering the metric you will decide on, the "best of eight prompts" trap | Pre-register a decision rule for your next change; follow it even when inconvenient |
| 5.5 Repeated runs | Variance from temperature and provider non-determinism, pass@k versus pass^k and which matters for a product, averaging across seeds | Measure your agent's run-to-run variance on 20 tasks; decide how many repeats your suite needs |
| 5.6 Long-horizon framing | Capability as a distribution over task length and difficulty rather than a single number; METR's time-horizon approach; reporting by task-length bucket | Bucket your suite by expected human time and report success per bucket |

**Check your understanding:** How many tasks do you need before a 2-point difference means something? Why does pairing reduce the number of tasks you need? What did you decide last month that you could not defend with an interval?

### Chapter 6 · Contamination, flakiness and rot (week 7)

| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Contamination | Public benchmarks in training data; your own tasks leaking into prompts, few-shot examples or documentation; canary strings; detecting suspicious perfection | Run the contamination checks on your suite; quarantine anything suspicious |
| 6.2 Flaky tasks | Tasks that pass or fail for environmental reasons; measuring per-task flakiness over repeats; quarantine and repair policy; the danger of a flaky suite in a CI gate | Measure flakiness over 10 repeats per task; quarantine everything above your threshold |
| 6.3 Environment and dependency drift | External APIs changing, package versions, dates and clocks, model deprecations; pinning and recording the environment with every result | Pin the environment; re-run a month-old result and reconcile any difference |
| 6.4 Task rot and suite maintenance | Tasks that stop measuring anything (too easy, now impossible, ambiguous); a review cadence; retiring tasks with a record; keeping the frozen regression set honest | Review 50 tasks; retire, fix or keep each with a written reason |
| 6.5 Saturation | What to do when your suite is at 95%: harder tasks, longer horizons, stricter checkers, new failure classes from production | Add ten tasks targeting your current top failure class; report the new suite's difficulty profile |

**Check your understanding:** Why is a suite at 98% worse than one at 70%? How do you tell contamination from genuine capability? Which of your tasks would you bet are flaky, and have you measured it?

### Chapter 7 · Gating changes (week 8)

| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Evals in CI | Fast tier on every change, full suite nightly, cost and time budgets for the gate, caching, parallelism; what a failing gate must tell the author | Build the two-tier gate with a cost cap; report the time and money per run |
| 7.2 Thresholds that work | Absolute versus relative thresholds, intervals rather than point comparisons, noise-aware gates, flaky-task exclusion, and who can override a gate | Define the gate policy; demonstrate it blocking a real regression and not blocking noise |
| 7.3 Prompt, tool and model as deployments | Versioning all three, canary and shadow runs, staged rollout by tenant, automatic rollback triggers | Canary a prompt change with an automatic rollback trigger; demonstrate the rollback |
| 7.4 The provider upgrade | A model deprecation or upgrade notice arrives: pinned versions, a re-evaluation plan, behavioural diffs on a fixed task set, prompt adjustments, the rollback path, and telling customers | Run the full upgrade drill between two models; produce the behavioural-diff report and the decision |
| 7.5 Online evaluation | A/B tests with the right unit of randomisation, guardrail metrics, interleaving, the ethics of experimenting on users, and reconciling online with offline results | Design an A/B test for one change with its guardrails and required sample size |

**Check your understanding:** Why must a gate be noise-aware before anyone will respect it? What is the unit of randomisation for an agent A/B test, and why does it matter? What is your plan for the day your model is deprecated with 90 days' notice?

### Chapter 8 · Reliability engineering (weeks 9–10)

| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Failure modes of the stack | Provider errors and rate limits, timeouts, truncated or malformed output, tool failures, sandbox exhaustion, context overflow, infinite loops, stuck human steps | Build the failure-mode table with observed frequency from your traces |
| 8.2 Retries done right | What to retry and what never to retry, backoff with jitter, retry budgets, idempotency as the precondition (from OV12A), retry storms | Implement a retry budget; show it prevents a storm under an injected provider outage |
| 8.3 Bulkheads and breakers | Circuit breakers per tool and per provider, bulkheads per tenant, load shedding, timeouts at every layer, fail-fast versus queueing (Nygard's patterns) | Add breakers and bulkheads; demonstrate containment when one tool fails |
| 8.4 Graceful degradation | Cheaper model, fewer tools, narrower scope, human hand-off, honest refusal; measuring quality in each degraded mode so you know what you are promising | Implement two degraded modes and measure success rate and cost in each |
| 8.5 Chaos for agents | Injecting tool errors, latency, malformed tool output, provider 429s and 500s, truncated responses, and a tool that silently returns wrong data; measuring the agent's recovery rate | Run a chaos suite of ten injections; report recovery rate and the worst case |
| 8.6 Self-healing, carefully | Automatic re-planning, re-prompting on malformed output, bounded self-correction loops; why unbounded self-correction burns budget and hides bugs | Add bounded self-correction; measure the success gain and the cost gain together |

**Check your understanding:** Which of your failure modes must never be retried? What does your agent do when a tool returns plausible but wrong data, and how did you test that? Which degraded mode would you be comfortable describing to a customer?

### Chapter 9 · SLOs, incidents and error budgets (week 11)

| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 SLIs for a probabilistic system | Separating platform correctness (did we execute what we were asked) from task success (did it work); SLIs for availability, latency distribution, success rate, cost per task, intervention rate | Write the SLI definitions and the measurement query for each |
| 9.2 SLOs and error budgets | Choosing targets with the product owner, inherent failure in the budget, burn-rate alerts, what the team does when the budget is exhausted | Write the SLO document and the error-budget policy with the freeze rule |
| 9.3 Incident response for agents | Playbooks: a regression after a prompt change, a provider degradation, a loop burning budget, a tool returning wrong data at scale, an agent that took a harmful action | Run a game day on two scenarios; measure detection and containment time |
| 9.4 Postmortems | Blameless review where part of the cause is a probabilistic component; writing an action list that is not "improve the prompt"; tracking actions to completion | Write the postmortem for your game day with at least five dated actions |
| 9.5 Customer communication | Explaining a probabilistic failure honestly, what you can and cannot promise, status pages for agent quality, and the trace-based explanation a customer can read | Draft the customer note for one incident, with the trace-based explanation |

**Check your understanding:** What share of failures is in your error budget by design, and who agreed? Why is "improve the prompt" a bad postmortem action? What can you promise a customer about an agent, in writing?

### Chapter 10 · The human flywheel (week 12)

| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Labelling operations | Queues, guidelines, worker training, throughput, cost per label, gold questions and quality control, adjudication of disagreements | Run a 200-label operation with two labellers and gold questions; report quality and cost |
| 10.2 Feedback from users | Thumbs, corrections, abandonment and retries as implicit labels; selection bias in who gives feedback; weighting | Build the feedback pipeline; quantify its bias against a random sample |
| 10.3 Closing the loop without fooling yourself | Using labels to improve prompts, tools and evals; the self-agreement trap where the system learns to satisfy its own judge; frozen holdouts and periodic human audits | Design the audit schedule that keeps the loop honest; compute its cost |
| 10.4 Annotation for hard cases | Expert review for domain tasks, dual review for safety-relevant decisions, documenting ambiguity instead of forcing a label | Identify the 10 most ambiguous tasks in your suite and document them as ambiguous rather than scoring them |

**Check your understanding:** What is the self-agreement trap, and what in your setup prevents it? Why is user feedback a biased sample, and in which direction? What does it cost to keep your labels trustworthy for a year?

### Chapter 11 · Safety, regressions and the frontier (weeks 13–14)

| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Safety-relevant evals | Evaluating refusal and over-refusal, harmful-action avoidance, scope adherence, and robustness to injection (using OV12A's corpus and AgentDojo); why safety metrics need their own frozen sets | Build a 50-case safety set with both false-negative and false-positive (over-refusal) cases; report both rates |
| 11.2 Regression beyond accuracy | Cost, latency, step count, intervention rate and safety as gated metrics; a change that raises accuracy and doubles cost is a regression | Add all five to the gate; show a change that passes accuracy and fails the gate |
| 11.3 Evaluating multi-agent systems | Attributing failure in a run tree, evaluating sub-agents separately and jointly, cost attribution, and the question of whether the decomposition helps at all | Evaluate a two-agent system against a single agent on the same suite, with intervals |
| 11.4 The open problems | Evaluating long-horizon work where no reference answer exists, environments that are expensive to build, reward hacking and specification gaming in agent tasks, human-time-equivalent measures | Write a two-page critique of one public agent benchmark, with a concrete improvement proposal |
| 11.5 AI writing your evals | Generating tasks, rubrics and judge prompts with AI; the risks (tasks that match the generator's biases, rubrics that reward style, generated tasks that leak into prompts); the human review that makes it usable | Generate 30 tasks with AI, review them by hand, and report the rejection rate with reasons |

**Check your understanding:** Why does a safety set need to be frozen and small rather than large and rotating? What does your gate do with a change that is more accurate and twice as expensive? Which part of your suite was written by AI, and who checked it?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Success definition and grader agreement | Agreement before and after revision |
| 2 | 2 | Lab 2 · Suite from traffic, environments, checkers | Frozen regression set with hashes |
| 3 | 3 | Lab 3 · Trajectory metrics and error taxonomy | **P1 due** |
| 4 | 4 | Lab 4 · Judge rubric, bias measurement, calibration | Judge error profile |
| 5 | 5 | Lab 5 · Intervals, power, paired comparison | Re-reported past results |
| 6 | 5 | Lab 5 (cont.) · Variance and task-length buckets | Suite-size decision with the arithmetic |
| 7 | 6 | Lab 6 · Contamination, flakiness, rot review | Quarantine list and task review |
| 8 | 7 | Lab 7 · Two-tier CI gate and canary rollback | **P2 due** |
| 9 | 8 | Lab 8 · Failure-mode table, retries, breakers | Mid-term (AI off): statistics and gate design |
| 10 | 8 | Lab 9 · Chaos suite and degraded modes | Recovery-rate report |
| 11 | 9 | Lab 10 · SLOs, game day, postmortem | SLO document and error-budget policy |
| 12 | 10 | Lab 11 · Labelling operation and feedback bias | Label quality and cost report |
| 13 | 11 | Lab 12 · Safety set and the model-upgrade drill | Behavioural-diff report |
| 14 | 11 | Integration week | **P3 due** |
| 15 | Review | Live evaluation exam (defend a result under attack) + oral defence of P3 | Final exam |

## Working with AI in this course

- **Use AI for:** drafting candidate tasks and rubrics for human review; writing eval harness and metric code; summarising failure clusters for you to verify; drafting SLO documents, runbooks and postmortem templates; generating chaos-injection cases.
- **Do without AI (drills):** writing the success definition; reading 100 trajectories and building the error taxonomy by hand; the statistics (intervals, power, paired tests); deciding a gate threshold; the mid-term and the final evaluation exam are AI-off.
- **Verify AI output by:** hand-reviewing every generated task and recording the rejection rate with reasons; checking every generated metric implementation against a hand-computed value on five examples; measuring your judge's bias and calibration rather than assuming it; recomputing every reported number from raw run records; confirming that generated statistical code uses a paired test when the design is paired.
- **Where AI still fails here:** keep an evidence log. Expect generated tasks that are ambiguous or unsolvable (the reason SWE-bench Verified exists), rubrics that reward verbosity and confident tone, judge prompts with position bias nobody measured, metric code that averages when it should bucket, statistical code that ignores pairing and clustering, and failure "clusters" that are the generator's own categories rather than yours. The one habit that catches nearly all of it: read 100 trajectories by hand before trusting any aggregate.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (12, with measured results) | 25% |
| Projects P1–P3 | 35% |
| Mid-term (AI off): statistics and gate design | 10% |
| Final: live evaluation exam (AI off) + oral defence of P3 | 30% |

**Mastery gate.** You pass when you can, with AI tools off: (1) given an agent and 100 of its runs, produce a success definition, an error taxonomy and the three changes most likely to help, with evidence for the ranking; (2) given a claimed improvement, determine whether it is real — naming the interval, the pairing, the number of comparisons made and the contamination risk — and defend the verdict under questioning; (3) build a CI gate that blocks a real regression and does not block noise, demonstrated on both; (4) run a model-upgrade drill and produce a go/no-go decision with a behavioural diff and a rollback plan.

## Industry reality

"Evals" became a job between 2024 and 2026. Teams shipping agent products hire for it under titles such as AI quality engineer, evaluation engineer, applied AI engineer and AI reliability engineer, and the work is the content of this course: a suite built from real traffic, trajectory inspection, judges that are calibrated, numbers with intervals, gates in CI, and an on-call rotation for a system that fails probabilistically. The public artefacts show the direction of travel: SWE-bench Verified exists because benchmark task quality had to be human-validated; τ-bench exists because policy-following in a conversation is a different thing from task completion; METR's time-horizon work reframed capability as a distribution over task length; and "Adding Error Bars to Evals" exists because the field was comparing numbers that were not comparable. The interview question is nearly always the same: "how would you know if this agent got worse?" — and the answer is this syllabus.

**Interview questions from this course**

1. *Our agent's success rate went from 71% to 74%. Ship it?* Strong answer: asks for the suite size, whether the comparison was paired on the same tasks and seeds, the confidence interval, the number of variants tried, whether flaky tasks were excluded, and whether cost, latency, step count and safety also moved; without those, 3 points on a small suite is noise.
2. *How do you build an eval suite for a new agent product?* Strong answer: start from real traffic with a documented sampling policy, over-sample failures, convert runs into reproducible tasks with fixed environments, build deterministic checkers wherever possible and judges only where necessary, split development and frozen regression sets, measure flakiness, and write the success definition first so two people agree.
3. *Your LLM judge says quality improved after a prompt change. What else could explain it?* Strong answer: the output got longer or more confident (verbosity bias), position or order effects, the judge model was upgraded, the judge rubric rewards style, or the change moved outputs towards the judge's own preferences; names calibration against human labels, pairwise comparison with randomised order, and a pinned judge version.
4. *The provider deprecates your model in 90 days. What is the plan?* Strong answer: pinned versions and a recorded baseline, re-run the frozen suite on the candidate model, produce a behavioural diff by task class and task length, adjust prompts and re-evaluate, canary by tenant with automatic rollback, keep the old path available as long as possible, and communicate the change with measured effects.
5. *A tool started returning wrong-but-plausible data for two days. How would you have caught it?* Strong answer: deterministic checks on tool output where possible, schema and plausibility validation, monitoring of tool output distributions, the frozen regression set running nightly, trajectory metrics (recovery rate, repeated calls) shifting, and a chaos test that injects silently wrong data as a standing part of the suite.

## Resources (free first)

- **Benchmarks and papers:** Jimenez et al., "SWE-bench: Can Language Models Resolve Real-World GitHub Issues?", ICLR 2024 — https://arxiv.org/abs/2310.06770 ; OpenAI, "Introducing SWE-bench Verified" (Aug 2024) — https://openai.com/index/introducing-swe-bench-verified/ ; Mialon et al., "GAIA: a benchmark for General AI Assistants", ICLR 2024 — https://arxiv.org/abs/2311.12983 ; Zhou et al., "WebArena: A Realistic Web Environment for Building Autonomous Agents", ICLR 2024 — https://arxiv.org/abs/2307.13854 ; Yao et al., "τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains" (2024) — https://arxiv.org/abs/2406.12045 ; Xie et al., "OSWorld", NeurIPS 2024 — https://arxiv.org/abs/2404.07972 ; Chan et al., "MLE-bench" (2024) — https://arxiv.org/abs/2410.07095 ; Liu et al., "AgentBench: Evaluating LLMs as Agents", ICLR 2024 — https://arxiv.org/abs/2308.03688 ; Liang et al., "Holistic Evaluation of Language Models", TMLR 2023 — https://arxiv.org/abs/2211.09110 ; Debenedetti et al., "AgentDojo" (2024) — https://arxiv.org/abs/2406.13352
- **Evaluation method:** Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", NeurIPS 2023 — https://arxiv.org/abs/2306.05685 ; Evan Miller, "Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations" (2024) — https://arxiv.org/abs/2411.00640 ; Kwa et al., "Measuring AI Ability to Complete Long Tasks" (METR, 2025) — https://arxiv.org/abs/2503.14499
- **Reliability practice:** Beyer, Jones, Petoff and Murphy (eds.), *Site Reliability Engineering* and *The Site Reliability Workbook* (both free online) — https://sre.google/books/ ; Michael Nygard, *Release It!* (2nd ed., 2018) for circuit breakers, bulkheads and timeouts; Rosenthal and Jones, *Chaos Engineering* (O'Reilly, 2020)
- **Tooling:** OpenTelemetry generative-AI semantic conventions — https://opentelemetry.io/docs/specs/semconv/gen-ai/ ; `inspect_ai` evaluation framework (UK AI Security Institute) — https://inspect.aisi.org.uk/ ; Langfuse — https://langfuse.com/docs ; Arize Phoenix — https://docs.arize.com/phoenix ; `promptfoo` — https://www.promptfoo.dev/docs/intro/ ; `statsmodels` and `scipy.stats` for the statistics; `pytest` for the gate
- **Statistics background:** Bruce, Bruce and Gedeck, *Practical Statistics for Data Scientists* (2nd ed., O'Reilly, 2020); the bootstrap chapters of Efron and Tibshirani, *An Introduction to the Bootstrap* (1993); free lecture notes from any introductory inference course, plus [DSC301](../../../03_majors/data_science/year_3/DSC301_statistical_inference_and_modeling/README.md) if you took it
- **Paid, optional:** hosted evaluation and tracing platforms beyond free tiers, and model usage for large suites. Every lab states a cheap path: small local models, a mock planner for platform-only tests, and sampling instead of full-suite runs.

## Sources

All checked October 2026.

- Jimenez, Yang, Wettig, Yao, Pei, Press and Narasimhan, "SWE-bench: Can Language Models Resolve Real-World GitHub Issues?", ICLR 2024 — https://arxiv.org/abs/2310.06770
- OpenAI, "Introducing SWE-bench Verified" (13 Aug 2024) — https://openai.com/index/introducing-swe-bench-verified/
- Mialon, Fourrier, Swift, Wolf, LeCun and Scialom, "GAIA: a benchmark for General AI Assistants", ICLR 2024 — https://arxiv.org/abs/2311.12983
- Zhou et al., "WebArena: A Realistic Web Environment for Building Autonomous Agents", ICLR 2024 — https://arxiv.org/abs/2307.13854
- Yao, Shinn, Razavi and Narasimhan, "τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains" (2024) — https://arxiv.org/abs/2406.12045
- Xie et al., "OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments", NeurIPS 2024 — https://arxiv.org/abs/2404.07972
- Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", NeurIPS 2023 — https://arxiv.org/abs/2306.05685
- Evan Miller, "Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations" (2024) — https://arxiv.org/abs/2411.00640
- Kwa et al., "Measuring AI Ability to Complete Long Tasks", METR (2025) — https://arxiv.org/abs/2503.14499
- Debenedetti et al., "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents" (2024) — https://arxiv.org/abs/2406.13352
- Beyer, Jones, Petoff and Murphy (eds.), *Site Reliability Engineering* (O'Reilly, 2016) — https://sre.google/sre-book/table-of-contents/
- OpenTelemetry, semantic conventions for generative AI — https://opentelemetry.io/docs/specs/semconv/gen-ai/

_Last reviewed: 2026-10_
