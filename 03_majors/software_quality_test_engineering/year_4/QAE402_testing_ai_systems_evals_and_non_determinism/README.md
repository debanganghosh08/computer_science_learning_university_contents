# QAE402 · Testing AI Systems: Evals and Non-Determinism

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 7 | 4 (≈ 120 hours) | L3 → L4 | [QAE302](../../year_3/QAE302_test_automation_engineering_ui_and_api/README.md); uses [QAE301](../../year_3/QAE301_testing_foundations_and_test_design_techniques/README.md) (oracles) and [FND116](../../../../01_year_1_foundations/semester_2/FND116_probability_and_statistics_i/README.md) | [QAE404](../QAE404_quality_engineering_leadership_and_metrics/README.md), [QAE501](../../year_5/QAE501_frontier_seminar_property_based_testing_fuzzing/README.md); the natural route into overlap OV12 (Agent Infrastructure and Platform Engineering) and its course OV12B on agent evaluation |

Part of the [Software Quality and Test Engineering major](../../README.md). Every course before this one assumed that the same input produces the same output. This one does not. When a feature is built on a language model, a retrieval index or a classifier, "expected result" becomes a distribution, a rubric or a property — and the test engineer's job becomes building the evidence that a change made the product better rather than different. [AIE305](../../../ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md) teaches evaluation from the builder's side; this course teaches it from the side of the person who has to sign the release.

## Why this course matters now

AI features now ship inside ordinary products: support assistants, summarisers, search, document extraction, code helpers, agents that take actions. The engineering guidance that exists is explicit about what testing them requires. Anthropic's January 2026 engineering article distinguishes capability evals from regression evals and *pass@k* (at least one success in k attempts) from *pass^k* (all k attempts succeed), and recommends starting with 20–50 tasks drawn from real failures rather than a large synthetic set ([Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)). Capgemini's World Quality Report 2025–26 ranked generative AI the top skill for quality engineers (63%) while finding only 15% of organisations had scaled it, and 60% struggling with secure, scalable test data ([Capgemini](https://www.capgemini.com/insights/research-library/world-quality-report-2025-26/)). DORA's 2025 research found AI adoption positively related to delivery throughput and negatively related to delivery stability ([DORA 2025](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report)). Meanwhile the field's own benchmarks have taught expensive lessons about contamination, label errors and saturation, and regulation is arriving: the EU AI Act sets staged obligations for general-purpose and high-risk AI systems, and NIST's AI Risk Management Framework with its generative-AI profile is the reference most engineering teams are asked about. A product team without an eval suite cannot answer the only question that matters at release time: did this prompt, model or index change help, and how sure are we?

## Learning outcomes

By the end you can:

1. **Explain** every source of non-determinism in an AI feature (sampling, model version, batching and kernel effects, retrieval drift, tool environments) and **control** or **report** each.
2. **Build** an eval suite from real failures: task definitions, inputs, graders, slices, and a held-out set with leakage controls.
3. **Choose and implement** graders — exact, structural, programmatic, rubric-based model judges — and **measure** judge–human agreement with a proper reliability statistic.
4. **Report** results with the right statistics: *pass@k* and *pass^k*, variance across runs and seeds, bootstrap confidence intervals, and a power calculation done before the experiment.
5. **Test** retrieval systems: retrieval quality metrics, groundedness and citation checking, index and document drift.
6. **Test** agents: outcome and trajectory evals, tool-call correctness, sandboxed environments, resets, cost and latency budgets, long-horizon flakiness.
7. **Test** safety and robustness: prompt-injection and jailbreak suites, personal-data leakage, over-refusal, guardrail precision and recall, red-team sets, mapped to OWASP's LLM Top 10 and NIST's framework.
8. **Test** classical ML components: data validation, drift, slice performance, calibration, fairness metrics and their trade-offs.
9. **Gate** releases: evals in CI with noise bands and cost control, prompt and model version pinning, canary and shadow evaluation, rollback, and production feedback mined back into the suite.
10. **Write** an AI quality report that states what was measured, how sure you are, and what risk remains.

## Chapters and lessons

### Chapter 1 · What breaks when output is a distribution (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Sources of non-determinism | Sampling (temperature, top-p, seeds), model and endpoint version changes, batching and floating-point kernel effects, retrieval index updates, tool and environment state, time and locale | Run one prompt 100 times at two temperatures; quantify output variation on three measures |
| 1.2 The oracle problem, again | Revisiting [QAE301](../../year_3/QAE301_testing_foundations_and_test_design_techniques/README.md) Chapter 8: specified, differential, metamorphic, regression, implicit and human oracles applied to generative output | For one AI feature, list every available oracle and what each can and cannot catch |
| 1.3 Assertions that survive | Asserting properties and constraints (format, schema, citation present, no personal data, length, refusal or non-refusal) instead of exact strings | Convert 10 brittle string assertions into property assertions |
| 1.4 Eval suite versus test suite | What carries over from deterministic testing (fixtures, CI, isolation, flake discipline) and what does not (single expected value, pass/fail per run) | Draw your team's test portfolio with the AI feature added; mark what changes |

**Check your understanding:** Why is a single failing run not a failing test here? Which traditional testing practice becomes *more* important when outputs vary? Why does an exact-match assertion on generated text usually become a maintenance cost rather than a safeguard?

### Chapter 2 · Designing the eval suite (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Start from real failures | Mining support tickets, logs and incident reports for 20–50 tasks; why a small, real set beats a large synthetic one | Build a 30-task set for a provided feature from its real failure log |
| 2.2 Capability versus regression evals | Capability: can it do the job at all? Regression: did this change break what worked? Different sets, different thresholds, different cadence | Split your set into both kinds; state the cadence and threshold for each |
| 2.3 Slices | Per-language (Hindi, Hinglish, Tamil), per-user-type, per-document-type, per-difficulty; why an aggregate average hides the failing slice | Report your baseline per slice; find the slice that fails |
| 2.4 Behavioural and metamorphic tests | CheckList-style behavioural testing (Ribeiro et al., ACL 2020): invariance, directional expectation, minimum functionality; metamorphic relations for generative features | Write 10 behavioural tests and 5 metamorphic relations for your feature |
| 2.5 Data hygiene | Held-out sets, leakage from documentation and public data, canaries, versioning the eval set itself, who may see it | Version your eval set; write the rule for who can read the held-out half |

**Check your understanding:** Why do 30 real tasks beat 3,000 generated ones? What goes wrong when the same set is used to iterate and to judge? Which slice would you add first for an Indian consumer product?

### Chapter 3 · Graders (week 3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 The grader ladder | Exact and normalised match, schema and structural checks, programmatic checkers (run the generated code, execute the query, validate the JSON), reference-based metrics and their weakness, rubric-based model judges | Grade the same 30 outputs with three graders; compare their disagreements |
| 3.2 LLM-as-judge, done carefully | Rubric design, pairwise versus absolute scoring, position and verbosity bias, self-preference, reference answers, calibration prompts (Zheng et al., NeurIPS 2023) | Build a rubric judge; measure position bias by swapping the order |
| 3.3 Judge–human agreement | Human labelling protocol, at least two annotators, Cohen's κ or Krippendorff's α, resolving disagreement, re-measuring after every judge change | Label 60 outputs with a classmate; report agreement with the judge and between yourselves |
| 3.4 Cost and drift of judges | Judge cost per eval run, pinning the judge model, re-validating the judge when it changes, cheaper graders for CI and expensive ones for releases | Build a two-tier grading plan with its cost per run |

**Check your understanding:** Why must a judge be validated against humans before it gates anything? Why is pairwise judging often more reliable than a 1–5 score? What happens to your historical results when the judge model changes?

### Chapter 4 · Statistics you cannot skip (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 *pass@k* versus *pass^k* | At least one success in k attempts versus all k succeeding; which one a user experiences; reporting both | Compute both for your suite at k = 1, 3 and 5; explain the gap to a product manager |
| 4.2 Variance | Run-to-run variation, seeds where available, repeated sampling, variance across eval-set construction | Run your suite 10 times unchanged; report the spread before claiming any improvement |
| 4.3 Confidence and power | Bootstrap confidence intervals, binomial intervals for pass rates, paired comparisons, how many tasks you need to detect a 5-point change, multiple comparisons across slices | Do the power calculation for your P2; state the smallest detectable difference |
| 4.4 Reporting honestly | Error bars on every number, number of runs, the exact model and prompt version, the cost, what the suite does not cover | Rewrite a provided "our accuracy improved to 94%" claim into a defensible one |

**Check your understanding:** Why is a 2-point improvement on a 30-task suite usually noise? Why does the number of runs belong next to every number? Which is the worse error for your product, an undetected regression or a false alarm?

### Chapter 5 · Benchmarks, and why yours must be private (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 What public benchmarks measure | Well-known suites (knowledge, reasoning, coding, tool use, agentic tasks) and what their scores do and do not predict about your product | Pick two public benchmarks; write what each would and would not tell you about your feature |
| 5.2 Contamination and saturation | Training-data leakage, canaries, time-split evaluation, benchmarks saturating, label errors found in popular benchmarks | Run a leakage check on a public set; report the method and its limits |
| 5.3 Construct validity | Does the benchmark measure the capability it names? Item-level inspection; aggregate scores hiding the distribution | Inspect 30 items from a public benchmark; report item-level problems |
| 5.4 Your private set | Building a product-specific held-out set, protecting it from leaking into prompts, logs, tickets or training data; rotation policy | Write the leakage-protection policy for your held-out set |

**Check your understanding:** Why can a model top a public leaderboard and fail your 30-task suite? What is the cheapest contamination check you can actually run? Why does your held-out set need an access-control story?

### Chapter 6 · Testing retrieval systems (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Two systems, two sets of bugs | Retrieval quality (recall@k, precision, nDCG, MRR) and generation quality; diagnosing which half failed | For 30 failures, attribute each to retrieval or generation with evidence |
| 6.2 Groundedness and citations | Checking every claim against the retrieved context, citation presence and correctness, answerability and "I don't know" behaviour, abstention as a desirable outcome | Build a citation checker; measure unsupported-claim rate on 50 answers |
| 6.3 Index and document drift | Re-indexing, chunking changes, stale and deleted documents, permissions leaking across users, multilingual documents | Change the chunking strategy; measure the eval delta and the cost |
| 6.4 Hallucination measurement | What can be measured (unsupported claims against a known context) and what cannot (open-domain truth); self-consistency and ensemble checks as weak signals | Report your feature's unsupported-claim rate with a confidence interval |

**Check your understanding:** Why is "the model hallucinated" usually an incomplete bug report? Why does abstention need to be a pass, not a fail, in some tasks? Which retrieval metric matters most for a support assistant, and why?

### Chapter 7 · Testing agents (weeks 7–8)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Outcome versus trajectory | Grading the end state (did the refund happen exactly once?) versus the path (did it call the right tools, in a safe order, without unnecessary cost?) | Grade 20 agent runs both ways; find a case where the outcome passed and the trajectory should fail |
| 7.2 Environments and resets | Sandboxed environments, seeded fixtures, deterministic fakes for tools, idempotency, reset between tasks, test isolation under parallelism | Build a resettable sandbox for one agent task; prove 50 clean runs |
| 7.3 Tool-call correctness | Schema validity, argument correctness, dangerous-action gating, retries and duplicates, partial failure, timeouts | Add tool-call assertions; inject a tool failure and check the recovery |
| 7.4 Long-horizon and cost | Step budgets, loops, stalls, cost and latency per task as first-class pass criteria, *pass^k* for reliability | Report cost, steps and *pass^k* for your task set; set budgets |
| 7.5 Human-in-the-loop tasks | Simulated users, multi-turn evals, scripted interlocutors, where a real human is unavoidable | Build a scripted-user eval for a two-turn task |

**Check your understanding:** Why is *pass^k* the number you would quote to a customer? Why is a non-resettable environment fatal to an agent eval? What makes a trajectory eval worth its extra cost?

### Chapter 8 · Safety, security and robustness (week 9)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 The LLM threat picture | OWASP's Top 10 for LLM Applications: prompt injection (direct and indirect), insecure output handling, data disclosure, excessive agency, supply-chain and plugin risks | Map 10 risks from the list onto your own feature; write a test for each top-three risk |
| 8.2 Prompt injection as a test class | Indirect injection through documents, web pages, tickets and test fixtures; privilege boundaries; expected safe behaviour as the assertion | Build an injection suite against your own app in a lab environment; report the defence rate |
| 8.3 Guardrails as a classifier | Treating a guardrail as a component with precision and recall; false blocks (over-refusal) as a product bug; measuring on a labelled set | Measure your guardrail's confusion matrix on 100 labelled prompts |
| 8.4 Data protection in evals | Personal data in prompts, logs and eval sets; synthetic data; retention settings of third-party services; DPDP Rules 2025 exposure | Audit one eval pipeline for personal data; replace it with synthetic data |
| 8.5 Frameworks you will be asked about | NIST AI RMF and its generative-AI profile; the EU AI Act's staged obligations (check the current implementation timeline); internal model and system cards | Write the evidence list an auditor would ask for about your feature |

**Check your understanding:** Why is over-refusal a defect and not a safe default? Why is indirect prompt injection a *testing* problem and not only a security one? What is the minimum evidence your release needs if the feature is in scope for a regulated use?

### Chapter 9 · Classical ML components (week 10)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Data tests first | Schema validation, range and null checks, distribution shift, label quality, training-serving skew | Write data tests for a provided dataset; break each on purpose |
| 9.2 Model tests | Slice performance, calibration, robustness to perturbation, invariance tests, threshold selection for the operating point | Build a slice report; find the slice where the model is badly calibrated |
| 9.3 Fairness, honestly | Group metrics, the impossibility of satisfying several fairness criteria at once, documenting the trade-off chosen | Compute two fairness metrics for one model; explain the trade-off you would recommend |
| 9.4 Monitoring | Drift detection, delayed labels, proxy metrics, retraining triggers; links to [MLE304](../../../machine_learning_engineering/year_3/MLE304_model_evaluation_fairness_and_robustness/README.md) | Design the monitoring plan and its alert thresholds |

**Check your understanding:** Why do data tests catch more production incidents than model tests? What does a calibration problem look like to a user? Why can you not satisfy every fairness definition at once?

### Chapter 10 · Evals in the pipeline and the release decision (weeks 11–12)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 What runs where | Cheap deterministic checks per commit, a small eval slice per pull request, the full suite nightly and pre-release, the expensive judge only at release | Implement the three-tier plan in CI (with [QAE304](../../year_3/QAE304_testing_in_ci_cd_and_test_infrastructure/README.md)) |
| 10.2 Gating with noise | Thresholds with noise bands from measured variance, repeated runs, caching, flaky-eval quarantine, cost caps per run | Gate a 5-point regression without false alarms over 10 clean runs |
| 10.3 Version pinning and changelogs | Pinning model, prompt, index and tool versions; a changelog that lets you attribute a regression; re-running history after a model deprecation | Reproduce a last-month result exactly, or explain precisely why you cannot |
| 10.4 Canary, shadow and online | Shadow evaluation on real traffic, canary releases with automatic rollback, A/B tests with product metrics, guardrail metrics, the difference between offline eval wins and online wins | Design the canary and rollback policy for a prompt change |
| 10.5 Tooling | promptfoo, Inspect, OpenAI Evals and similar open tools; tracing with OpenTelemetry's generative-AI conventions; vendor eval platforms and lock-in | Run your suite through one open-source framework; report what it gained |

**Check your understanding:** Why does an offline eval win sometimes fail online? Which three versions must appear in every eval result? What is your rollback trigger, in numbers?

### Chapter 11 · Production feedback and the human loop (week 13)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Observability for AI features | Tracing prompts, retrievals and tool calls; sampling conversations; privacy-safe logging; cost and latency dashboards | Instrument one feature; find the 1% slowest and worst-rated interactions |
| 11.2 Mining failures back into evals | Turning complaints, thumbs-down signals and incidents into new eval tasks; preventing the suite from drifting toward only easy cases | Add 10 tasks mined from production signals; report the suite's new baseline |
| 11.3 Human evaluation at scale | Annotation guidelines, pilot rounds, inter-rater reliability, annotator fatigue and ethics, cost per label, when experts are required | Run a 60-item human eval with two annotators and report reliability |
| 11.4 Incidents | AI-specific incident review: what the model did, what the system allowed it to do, what the eval suite missed; blameless postmortems | Write the postmortem for a provided AI incident, including the eval you would add |

**Check your understanding:** Why does an eval suite get easier over time if nobody curates it? What makes an AI incident different from a normal one? Which human-evaluation cost is always underestimated?

### Chapter 12 · The AI quality report (week 14)
| Lesson | What you learn | Practice |
|---|---|---|
| 12.1 Writing it | What was measured, on what set, with what graders and what agreement, with what statistics, at what cost, and what risk remains | Draft the report for P3 |
| 12.2 Residual risk for AI features | Saying "we do not know" precisely; slices not covered; failure modes seen but not quantified | Write the residual-risk section a release manager can act on |
| 12.3 Defending it | Questions from product, security, legal and leadership; what to do when told the number is not good enough | P3 panel defence |

**Check your understanding:** What is the one sentence at the top of your report? Which uncertainty would you refuse to hide? What would you need to turn a "we do not know" into a number?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Quantify non-determinism | — |
| 2 | 2 | Lab 2 · Build a 30-task eval set from real failures | Eval set v1 |
| 3 | 3 | Lab 3 · Three graders and judge–human agreement | **P1 due** |
| 4 | 4 | Lab 4 · pass@k, pass^k, intervals, power | Statistics report |
| 5 | 5 | Lab 5 · Contamination and item inspection | — |
| 6 | 6 | Lab 6 · RAG: attribution, citations, drift | — |
| 7 | 7 | Lab 7 · Agent sandbox and trajectory grading | Mid-term (AI off) |
| 8 | 7 | Lab 8 · Budgets, pass^k and tool failures | **P2 due** |
| 9 | 8 | Lab 9 · Injection suite and guardrail matrix | — |
| 10 | 9 | Lab 10 · Data and slice tests for a classical model | — |
| 11 | 10 | Evals in CI with noise bands | Gate demo |
| 12 | 10 | Canary, shadow and rollback design | — |
| 13 | 11 | Production mining and human eval | Human-eval report |
| 14 | 12 | P3 | **P3 due** |
| 15 | Review | P3 panel | Final exam (AI off): read eval results, decide the release |

## Working with AI in this course

- **Use AI for:** drafting candidate eval tasks that you then verify against real failure data; writing graders and parsers; generating synthetic test data and adversarial variations; summarising long traces; drafting rubric text that you then calibrate against human labels; building dashboards.
- **Do without AI (drills):** the eval-set design and the mining of real failures; the grader choice; the human labelling you do yourself; the statistics (intervals, power, *pass^k*) by hand at least once; the residual-risk statement; the mid-term and the final. The whole value of this role is independent judgement about what "correct" means.
- **Verify AI output by:** checking every generated eval task against a real source (ticket, log, incident) before it enters the suite; measuring every judge against human labels with a reliability statistic before it gates anything; re-running every claimed improvement 10 times; pinning and recording model, prompt and index versions for every number; keeping the held-out set out of every prompt.
- **Where AI still fails here (show it):** your labs must report measured rates for: judge scores that disagree with careful human labels (with κ or α), judge position and verbosity bias, generated eval tasks that are unanswerable or mis-labelled, "improvements" inside your measured noise band, confident unsupported claims in RAG answers, and over-refusals from guardrails. Anchors from the engineering literature: starting at 20–50 real tasks rather than large synthetic sets, and the *pass@k* versus *pass^k* distinction, both from Anthropic's evals guidance; and DORA's finding that AI adoption raised throughput while lowering stability, which is precisely the gap an eval gate is supposed to close.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (10) | 20% |
| P1, P2, P3 | 10%, 20%, 25% |
| Mid-term (AI off): grader design and statistics | 5% |
| Final exam (AI off) + P3 panel | 20% |

**Mastery gate.** You pass when you can: (1) given an unfamiliar AI feature and its failure logs, deliver in one working day a 30-task eval suite with graders, slices and a baseline reported with confidence intervals and both *pass@k* and *pass^k*; (2) show judge–human agreement for any model judge you use, measured with κ or α on at least 60 items labelled by two people, and state the threshold at which you would stop trusting it; (3) with AI off, read a provided set of eval results and decide the release in 45 minutes, stating what you measured, your confidence, and the residual risk in terms a product owner can act on; (4) demonstrate a CI gate that catches a 5-point regression and stays green across 10 clean runs.

## Industry reality

"AI evaluation engineer", "AI quality engineer" and "eval engineer" are new titles attached to an old discipline, and they are among the fastest-growing openings in this family (see the [market page](../../../../06_career_and_market_readiness/01_market_map/roles/QAE_software_quality_test_engineering.md)). The work sits in product teams shipping AI features, in platform teams that own eval infrastructure, in AI labs, and in services firms that now advertise assurance of "models, agents, decisions, controls and outcomes" (vendor marketing, [Coforge](https://www.coforge.com/capabilities/quality-engineering)). The public material that teams actually use is engineering writing and open tooling rather than textbooks: Anthropic's evals guidance, OWASP's LLM Top 10, NIST's AI RMF and generative-AI profile, and the open-source frameworks promptfoo, Inspect and OpenAI Evals. ISTQB's CT-AI and CT-GenAI syllabi are free and worth reading as reading lists, with unproven hiring value.

**Interview questions from this course**

1. *Design an eval for a customer-support assistant.* Strong answer: mines 30–50 real failures; defines tasks and slices (language, intent, document type); chooses graders per task (programmatic where possible, rubric judge where not) and validates the judge against humans; reports *pass@k* and *pass^k* with intervals; sets gates with a noise band; says what is out of scope.
2. *Our eval score went from 86% to 88% after a prompt change. Ship it?* Strong answer: what is the run-to-run variance; how many runs; how many tasks; is the difference inside the interval; which slices moved; did cost or latency regress; was the judge unchanged; shadow or canary before full rollout.
3. *How do you test a RAG system?* Strong answer: separate retrieval and generation; recall@k and nDCG for retrieval; groundedness and citation checking for generation; abstention behaviour; index and chunking drift; permission leakage across users; failure attribution on real cases.
4. *How do you test an agent that takes real actions?* Strong answer: sandboxed, resettable environments; outcome and trajectory grading; tool-call schema and argument assertions; dangerous-action gating and human approval; idempotency against duplicates; step, cost and latency budgets; *pass^k* for reliability; injected tool failures.
5. *What do you do about prompt injection?* Strong answer: treat untrusted content as untrusted input; test indirect injection through documents and fixtures; assert the safe behaviour; measure guardrail precision and recall including over-refusal; restrict agency and privileges; map to OWASP's LLM Top 10 and document residual risk.

## Resources (free first)

- **Engineering guidance:** [Anthropic, "Demystifying evals for AI agents" (9 Jan 2026)](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) ; [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) ; [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) and its generative-AI profile (NIST AI 600-1) ; [EU AI Act text and implementation pages](https://artificialintelligenceact.eu/) (check the current timeline).
- **Open tooling:** [promptfoo](https://www.promptfoo.dev/docs/intro/) ; [Inspect (UK AI Security Institute)](https://inspect.aisi.org.uk/) ; [OpenAI Evals](https://github.com/openai/evals) ; [RAGAS](https://docs.ragas.io/) ; [OpenTelemetry generative-AI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) ; [Great Expectations](https://docs.greatexpectations.io/) for data tests.
- **Papers:** Ribeiro et al., "Beyond Accuracy: Behavioral Testing of NLP Models with CheckList" (ACL 2020) — https://arxiv.org/abs/2005.04118 ; Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena" (NeurIPS 2023) — https://arxiv.org/abs/2306.05685 ; Yao et al., "τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-Domain Settings" (2024) ; Zhou et al., "WebArena: A Realistic Web Environment for Building Autonomous Agents" — https://arxiv.org/abs/2307.13854 ; Jimenez et al., "SWE-bench" — https://arxiv.org/abs/2310.06770.
- **Statistics:** [FND116 Probability and Statistics I](../../../../01_year_1_foundations/semester_2/FND116_probability_and_statistics_i/README.md) ; [DSC301 Statistical Inference and Modeling](../../../data_science/year_3/DSC301_statistical_inference_and_modeling/README.md) as an elective ; Evan Miller, "Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations" (2024).
- **Adjacent courses in this university:** [AIE305 Evaluating LLM Systems](../../../ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md) (builder's view, take it first if you can) ; [MLE304 Model Evaluation, Fairness and Robustness](../../../machine_learning_engineering/year_3/MLE304_model_evaluation_fairness_and_robustness/README.md) (classical ML) ; [AIE403 LLMOps](../../../ai_engineering/year_4/AIE403_llmops_observability_guardrails_cost_and_latency/README.md) (observability and guardrails in production).
- **Industry reports:** [Capgemini World Quality Report 2025–26](https://www.capgemini.com/insights/research-library/world-quality-report-2025-26/) ; [DORA 2025](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report) ; [Stanford HAI AI Index 2026](https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf).

## Sources

All checked October 2026.

- Anthropic, "Demystifying evals for AI agents" (9 Jan 2026): capability versus regression evals, *pass@k* versus *pass^k*, 20–50 tasks from real failures — https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- Capgemini, World Quality Report 2025–26 (generative AI top-ranked skill at 63%; 15% scaled; 60% struggling with test data) — https://www.capgemini.com/insights/research-library/world-quality-report-2025-26/
- Google Cloud, "Announcing the 2025 DORA report" (throughput up, stability down with AI adoption) — https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report
- OWASP Top 10 for LLM Applications — https://owasp.org/www-project-top-10-for-large-language-model-applications/
- NIST, AI Risk Management Framework (and the generative-AI profile, NIST AI 600-1) — https://www.nist.gov/itl/ai-risk-management-framework
- Ribeiro, Wu, Guestrin and Singh, "Beyond Accuracy: Behavioral Testing of NLP Models with CheckList" (ACL 2020) — https://arxiv.org/abs/2005.04118
- Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena" (NeurIPS 2023) — https://arxiv.org/abs/2306.05685
- Zhou et al., "WebArena" — https://arxiv.org/abs/2307.13854 ; Jimenez et al., "SWE-bench" — https://arxiv.org/abs/2310.06770
- PIB, DPDP Rules notified (14 Nov 2025) — https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014
- Coforge Quality Engineering page (services marketing for AI assurance) — https://www.coforge.com/capabilities/quality-engineering

Cited by title, author and year without a URL because the exact stable link could not be confirmed at the time of writing: Yao et al., "τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-Domain Settings" (2024); Evan Miller, "Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations" (Anthropic, 2024); NIST AI 600-1, "Generative Artificial Intelligence Profile" (2024), which is reachable from the framework page above; Gema et al., "Are We Done with MMLU?" (2024), on label errors in a popular benchmark.

_Last reviewed: 2026-10_
