# OV04B · LLMOps at Scale

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 8 | 4 (≈ 120 hours) | L3 → L4 | [MLE303](../../../03_majors/machine_learning_engineering/year_3/MLE303_training_pipelines_feature_stores_and_experiment/README.md), [OPS303](../../../03_majors/devops_sre_platform_engineering/year_3/OPS303_observability_metrics_logs_traces/README.md), [CLD303](../../../03_majors/cloud_engineering/year_3/CLD303_containers_and_kubernetes/README.md); corequisites [MLE401](../../../03_majors/machine_learning_engineering/year_4/MLE401_mlops_deployment_monitoring_and_retraining/README.md), [OPS401](../../../03_majors/devops_sre_platform_engineering/year_4/OPS401_platform_engineering_and_internal_developer/README.md), [CLD404](../../../03_majors/cloud_engineering/year_4/CLD404_ai_infrastructure_in_the_cloud_gpus_inference/README.md); [OV04A](../OV04A_ml_platform_engineering/README.md) strongly recommended | [AIE501](../../../03_majors/ai_engineering/year_5/AIE501_frontier_seminar_long_horizon_autonomous_agents/README.md), [MLE501](../../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md), [THS501](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) |

Part of the [OV04 MLOps and ML Platform Engineering overlap](../README.md), which joins the [Machine Learning Engineering major](../../../03_majors/machine_learning_engineering/README.md) and the [DevOps, SRE and Platform Engineering major](../../../03_majors/devops_sre_platform_engineering/README.md), with [Cloud Engineering](../../../03_majors/cloud_engineering/README.md) supplying GPU capacity.

**What this course assumes from each side.** From the ML side: [MLE303](../../../03_majors/machine_learning_engineering/year_3/MLE303_training_pipelines_feature_stores_and_experiment/README.md) and [MLE401](../../../03_majors/machine_learning_engineering/year_4/MLE401_mlops_deployment_monitoring_and_retraining/README.md) (model lifecycle, monitoring, retraining). From the platform side: [OPS303](../../../03_majors/devops_sre_platform_engineering/year_3/OPS303_observability_metrics_logs_traces/README.md) and [OPS401](../../../03_majors/devops_sre_platform_engineering/year_4/OPS401_platform_engineering_and_internal_developer/README.md) (SLOs, golden paths, platform as product). From the cloud side: [CLD303](../../../03_majors/cloud_engineering/year_3/CLD303_containers_and_kubernetes/README.md) and, alongside, [CLD404](../../../03_majors/cloud_engineering/year_4/CLD404_ai_infrastructure_in_the_cloud_gpus_inference/README.md) (GPU instance families, inference engines, managed AI services).

**Where the boundaries are.** [OV04A](../OV04A_ml_platform_engineering/README.md) built the cluster, scheduling, registry, serving golden path, SLOs and cost attribution for predictive models; this course assumes that layer exists and never rebuilds it. [AIE403](../../../03_majors/ai_engineering/year_4/AIE403_llmops_observability_guardrails_cost_and_latency/README.md) covers LLMOps for *one application team*; this course is the view across many teams. [AIE305](../../../03_majors/ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md) teaches how to design an evaluation; here you run evaluation as a shared service. Security of LLM applications and agents is [OV05A](../../OV05_ai_security_safety/OV05A_securing_llm_applications_and_agents/README.md); this course stops at the platform controls that make that work enforceable.

## Why this course matters now

Since 2023, organisations have acquired a second AI platform problem on top of the first. Dozens of product teams need model access, and if each one holds its own provider key, nobody can answer basic questions: what are we spending, on which features, under which data terms, and what happens when the provider deprecates the model next quarter. The pattern that answers them is a gateway: Uber routes model access for close to 30 teams through one OpenAI-compatible interface ([Uber, Jul 2024](https://www.uber.com/blog/genai-gateway/)). Below the gateway sits an inference problem with its own engineering: continuous batching and paged attention made self-hosted serving economic ([Kwon et al., SOSP 2023](https://arxiv.org/abs/2309.06180)), and the latency a user feels splits into two different costs — time to first token, set by prefill, and time per output token, set by memory bandwidth during decode ([Pope et al., 2022](https://arxiv.org/abs/2211.05102)). Above the gateway sits an evaluation problem: a provider's silent model update, or a prompt change nobody evaluated, can degrade ten products at once with no error in any log. The AI Index 2026 records organisational AI use at 88% while agent deployment stays "in the single digits across nearly all business functions" ([AI Index 2026](https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf)); the distance between those numbers is largely the work in this course. AI tools write gateway configuration, eval harnesses and dashboards competently. They cannot decide your fallback policy, your token budget per team, which evaluation gates a release, or whether a 400 ms time-to-first-token is acceptable for your product.

## Learning outcomes

By the end you can:

1. **Design and operate** an LLM gateway for many teams: per-team keys, routing, retries, streaming, rate limits, budgets, caching, fallback and audit logging.
2. **Run** a self-hosted inference fleet (vLLM or SGLang on Kubernetes) and **explain** continuous batching, paged attention, prefix caching and parallelism in terms of the hardware they exploit.
3. **Measure** LLM serving properly: time to first token, inter-token latency, throughput and goodput against concurrency, and **choose** an operating point from the curve rather than a guess.
4. **Plan capacity** for a token workload, including KV-cache memory, context length, quantisation trade-offs and headroom for traffic spikes.
5. **Manage** a model portfolio: routing between small and large models, cascades, batch paths for offline work, and migration when a provider deprecates a model.
6. **Version** prompts, templates, tool definitions and retrieval indexes as release artifacts with canaries and rollback, separate from code deploys.
7. **Operate** evaluation as a platform service: golden datasets, offline suites, judge models calibrated against human labels, CI gates, and online quality signals.
8. **Build** fine-tuning and adapter pipelines (LoRA-class) with data curation, before/after evaluation, licence checks and multi-adapter serving.
9. **Attribute** every token to a team, feature and request, report cost per successful task, and **cut** cost without quietly cutting quality.
10. **Enforce** platform-level safety, privacy and compliance controls, and **run** incidents for provider outages, deprecations, cost spikes and silent quality regressions.

## Chapters and lessons

### Chapter 1 · The organisation's LLM layer (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 What is different from predictive ML | Non-determinism by default, token-metered marginal cost, dependence on an external vendor's roadmap, quality that is invisible to HTTP status codes | List ten failure modes and mark which ones a 200 OK hides |
| 1.2 The gateway pattern | One OpenAI-compatible interface for all teams (Uber's GenAI Gateway); what it centralises and what it must not block | Draw the platform: gateway, inference fleets, provider APIs, eval service, observability, cost |
| 1.3 Buy, host or both | Provider APIs, managed hosting, self-hosted open-weight models; the cost, latency, residency and control axes; why most organisations run a mix | Write the decision record for the course platform, with the reversal cost for each option |
| 1.4 The tenant contract | What a product team gets (a key, a model allow-list, a budget, SLOs, logs) and owes (eval suite, owner, data classification) | Draft the one-page tenant contract used for the rest of the course |
| 1.5 Model inventory | Model versions, pinning, deprecation dates, system cards, licences of open-weight models | Build the model inventory table with pinned versions, licences and end-of-life dates |

**Check your understanding:** Why does a token-metered API change the economics of a feature that a fixed-cost model did not? What question about last month's spend can a team with its own provider key not answer? Why is pinning a model version both necessary and a maintenance debt?

### Chapter 2 · Gateway engineering (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Interface and compatibility | OpenAI-compatible request and response shapes, streaming with server-sent events, tool-call fields, differences between providers that leak through | Proxy two providers behind one interface; list every incompatibility you had to absorb |
| 2.2 Reliability features | Timeouts, retries with jitter, hedged requests, circuit breakers, queueing, load shedding; why naive retries multiply cost | Implement retry and shedding policies; measure cost and p99 under an injected 20% error rate |
| 2.3 Multi-tenancy | Keys per team and environment, rate limits, token and currency budgets with hard and soft stops, per-tenant model allow-lists | Enforce a budget that degrades a tenant to a cheaper model instead of failing |
| 2.4 Caching | Exact-match response caching, provider prompt caching, semantic caching and its risks, cache keys that include model and parameters | Measure hit rate and saving for one real workload; find a case where semantic caching would be wrong |
| 2.5 Fallback and routing | Primary/secondary providers, cross-region fallback, self-hosted fallback, keeping behaviour acceptable when the fallback is weaker | Run a provider-outage drill; the assistant must keep answering within a stated quality floor |
| 2.6 Audit and privacy at the edge | Request/response logging with redaction, consent flags, retention classes, what must never be logged | Implement redaction with tests, including one deliberate PII leak attempt |

**Check your understanding:** Why can a retry policy be a cost incident rather than a reliability feature? What belongs in a cache key besides the prompt text? Which gateway feature would you build first for a 20-team organisation, and why?

### Chapter 3 · Inference engines (weeks 3–4)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 How generation uses the hardware | Prefill (compute-bound) versus decode (memory-bandwidth-bound); why batch size helps decode; arithmetic intensity in plain numbers ([Pope et al., 2022](https://arxiv.org/abs/2211.05102)) | Compute the theoretical tokens per second for one GPU and model, then measure the gap |
| 3.2 Continuous batching and paged attention | Iteration-level scheduling (Orca, OSDI 2022), KV-cache paging ([vLLM, SOSP 2023](https://arxiv.org/abs/2309.06180)), preemption and swapping | Compare static batching with continuous batching on the same traffic; report throughput and p99 |
| 3.3 KV cache and prefix reuse | KV-cache memory arithmetic per token and per sequence, prefix caching for shared system prompts, cache eviction | Measure the effect of prefix caching on time to first token for a long shared prompt |
| 3.4 Parallelism | Tensor, pipeline and data parallelism for serving; when a model must be split; interconnect sensitivity | Serve a model that does not fit one GPU; report the overhead against a single-GPU smaller model |
| 3.5 Engines and runtimes | vLLM, SGLang ([Zheng et al., 2024](https://arxiv.org/abs/2312.07104)), TensorRT-LLM, llama.cpp; structured-output and grammar support; which to pick for which workload | Benchmark two engines on identical hardware and traffic; state the decision and its conditions |
| 3.6 Quantisation for serving | Weight-only and KV-cache quantisation, accuracy checks that must accompany it (toolchain depth in [MLE404](../../../03_majors/machine_learning_engineering/year_4/MLE404_efficient_inference_quantization_distillation/README.md)) | Quantise one model; report throughput gain and quality change on your eval suite |
| 3.7 Fleet mechanics on Kubernetes | Weight loading and image size, cold starts of tens of gigabytes, warm pools, autoscaling signals that actually correlate with load, draining a replica mid-stream | Cut cold-start time by half and prove no stream was dropped during a rollout |

**Check your understanding:** Why does adding users improve tokens-per-second-per-GPU up to a point and then ruin latency? What limits concurrency more often: GPU compute or KV-cache memory? Why is request-count autoscaling a poor signal for an LLM fleet, and what is better?

### Chapter 4 · Performance, capacity and token SLOs (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 The right metrics | Time to first token, inter-token latency, end-to-end latency, output tokens per second, goodput under an SLO; percentiles per route | Define the platform's five token SLIs precisely |
| 4.2 Benchmarking honestly | Realistic input/output length distributions, warm-up, concurrency sweeps, repeated runs, reporting hardware and engine versions | Produce a latency-throughput curve and mark the SLO-respecting operating point |
| 4.3 Capacity planning | Peak concurrency from traffic history, KV-cache memory per concurrent request, replicas needed, headroom and queue policy | Size the fleet for a stated peak; justify every number |
| 4.4 Load shaping | Priority classes for interactive versus background traffic, admission control, batch APIs for offline jobs, deadline-aware queueing | Protect interactive p95 while a large batch job runs |
| 4.5 Regression detection | Performance tests in CI, alerting on TTFT drift, engine and model upgrades as performance events | Catch a planted 2× TTFT regression automatically |

**Check your understanding:** Why is average latency almost useless for a streaming interface? Two configurations have the same throughput but different goodput — what differs? What would you cut first if your fleet is at capacity and a launch is tomorrow?

### Chapter 5 · The model portfolio and routing (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Right-sizing by task | Classification and extraction on small models, reasoning-heavy work on large ones; measuring quality per task rather than per model | Move one task to a smaller model and prove quality held on your eval suite |
| 5.2 Cascades and routers | Cheap-first with escalation on low confidence or verification failure; routing on task type; the accuracy/cost frontier | Build a two-stage cascade; plot cost against quality against latency |
| 5.3 Offline and batch paths | Batch endpoints and queued jobs for non-interactive work; the latency-for-price trade | Move a nightly summarisation workload to a batch path; report the saving |
| 5.4 Context-length economics | Cost and latency as context grows, retrieval instead of stuffing, prompt-cache-friendly prompt design | Halve prompt cost on one feature without quality loss, measured |
| 5.5 Deprecation migrations | Provider end-of-life notices, shadow evaluation of the successor model, staged cutover, rollback plan | Run a migration drill: evaluate, canary and cut over one feature to a new model |

**Check your understanding:** When is a cascade more expensive than always using the large model? Why does a model swap need its own evaluation even when benchmarks say the new model is better? What makes a prompt cache-friendly?

### Chapter 6 · Prompts, tools and indexes as release artifacts (week 7)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Configuration is now product behaviour | Prompts, system messages, tool schemas, temperature and retrieval settings as versioned artifacts with owners and review | Put one feature's prompts in a registry with review required; show the audit trail |
| 6.2 Releasing without a code deploy | Flagged rollout, percentage canary, instant rollback, who may change what in production | Canary a prompt change to 5% of traffic with automatic rollback on a quality signal |
| 6.3 Retrieval index versioning | Index builds as artifacts, embedding-model changes as breaking changes, re-index campaigns (pipeline depth in [DEN403](../../../03_majors/data_engineering/year_4/DEN403_data_engineering_for_ai_unstructured_data/README.md)) | Change the embedding model and run a safe re-index with an evaluation gate |
| 6.4 Tool and schema changes | Tool contracts, versioning, backwards compatibility, failure semantics the model can understand | Version a tool schema and keep both versions serving during migration |
| 6.5 Reproducing an answer | Recording model version, parameters, prompt version, retrieved documents and seeds; what can and cannot be reproduced | Reproduce a logged response as closely as your records allow; document the residual gap |

**Check your understanding:** Why is a prompt edit a production change requiring the same care as a code deploy? What makes an embedding-model change a breaking change? A user complains about an answer from last Tuesday; what must you have logged to investigate?

### Chapter 7 · Evaluation as a platform service (weeks 8–9)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 What the platform owns | Dataset storage and versioning, runners, judges, result storage, comparison views, CI integration; teams own their own suites (designed in [AIE305](../../../03_majors/ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md)) | Stand up the eval service; onboard two tenant suites |
| 7.2 Golden datasets | Building from real traffic with consent, labelling, coverage of hard cases, refreshing without overfitting, leakage control | Build a 200-case golden set for one feature with a documented sampling rule |
| 7.3 Judge models, calibrated | LLM-as-judge agreement with human labels, position and verbosity bias ([Zheng et al., 2023](https://arxiv.org/abs/2306.05685)), when a rubric beats a score | Measure your judge's agreement with 50 human labels; report where it is unusable |
| 7.4 Gates in CI | Pass thresholds, variance-aware comparison, repeated sampling, blocking releases on regression, the cost of running gates on every pull request | Add a gate that blocks a planted regression and does not block a benign change |
| 7.5 Online quality | Implicit signals (edits, retries, abandonment, thumbs), sampled human review, alerting on drift, the provider-silently-changed-the-model case | Detect a simulated silent quality drop within 24 hours using online signals only |
| 7.6 Reporting | Quality dashboards per tenant, trend over releases, honest reporting of uncertainty | Publish the tenant quality report; defend one number against challenge |

**Check your understanding:** Why can a 2-point eval improvement be noise, and what makes it a signal? What does a judge model systematically get wrong about long answers? Which online signal would have caught a silent model change fastest in your platform?

### Chapter 8 · Fine-tuning and adaptation pipelines (week 10)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Choosing adaptation | Prompting, retrieval, tool use, fine-tuning: cost, latency and maintenance of each; the questions that decide it | Write the decision record for one task; include what would reverse the decision |
| 8.2 Parameter-efficient methods | LoRA ([Hu et al., 2021](https://arxiv.org/abs/2106.09685)) and QLoRA ([Dettmers et al., 2023](https://arxiv.org/abs/2305.14314)); what changes, what it costs, what it cannot fix | Fine-tune a small model with LoRA on a curated set; evaluate before and after |
| 8.3 Data curation | Deduplication, decontamination against eval sets, PII removal, provenance and licence records, synthetic data risks | Build the curation pipeline with a contamination check and a provenance manifest |
| 8.4 Serving adapters | Multi-adapter serving on one base model, adapter registry, per-tenant adapters, memory accounting | Serve three adapters from one base model; report memory and p99 against separate deployments |
| 8.5 Lifecycle | Retraining triggers, adapter versioning in the registry, rollback, and when to retire a fine-tune because the base model improved | Write the fine-tune lifecycle policy, including retirement criteria |

**Check your understanding:** Why does fine-tuning rarely fix a knowledge gap that retrieval would fix? What does eval-set contamination do to your release gates? When is a per-tenant adapter better than a per-tenant prompt?

### Chapter 9 · Observability and token cost (week 11)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Tracing a generation | OpenTelemetry GenAI semantic conventions, spans across gateway, retrieval, tools and model, correlating with the product request | Trace one multi-step feature end to end; find the slowest hop |
| 9.2 Token accounting | Input, output, cached and reasoning tokens per request; attribution to tenant, feature, environment and user class; the unattributed bucket | Attribute a week of traffic with under 5% unattributed |
| 9.3 Unit economics | Cost per request, per successful task and per active user; cache hit rate and its saving; why cost per token is the wrong headline | Publish a unit-economics report for two features and explain the difference |
| 9.4 Spend anomalies | Budget burn alerts, runaway-loop detection, per-key spike detection, abuse and scraping patterns | Detect a simulated runaway agent loop within 10 minutes and stop it |
| 9.5 Honest cost cutting | Smaller models, shorter prompts, caching, batch paths, quantisation: each with the quality check that must accompany it | Cut one feature's cost by 30% with evidence that quality held |

**Check your understanding:** Why is cost per successful task more useful than cost per token? How would you tell abuse from a popular feature? Which cost cut is most likely to be reversed in three months, and why?

### Chapter 10 · Platform controls for safety, privacy and compliance (week 12)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Controls that belong at the gateway | Model allow-lists, input and output classifiers, blocked-content handling, rate and budget limits, per-tenant policy configuration | Enforce two policies at the gateway with tests and a bypass audit |
| 10.2 Data handling | Redaction before egress, provider data-use and retention terms, region and residency routing, consent-aware logging ([DPDP Act 2023](https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf) and [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj) obligations in [DEN404](../../../03_majors/data_engineering/year_4/DEN404_data_governance_lineage_and_privacy_engineering/README.md)) | Route one tenant's traffic to an in-region model with proof that no payload left the region |
| 10.3 Approvals and documentation | Model onboarding review, system cards and licences recorded, documented risk assessment per tenant use case | Onboard a new model through your own approval checklist |
| 10.4 Abuse and misuse | Prompt-injection exposure at platform level and where the boundary to [OV05A](../../OV05_ai_security_safety/OV05A_securing_llm_applications_and_agents/README.md) lies; agent tool permissions as a platform concern | Document the shared-responsibility split between platform and product teams |
| 10.5 Evidence | Audit logs that answer "who called which model with what policy", retention, access control over prompt logs | Answer three auditor-style questions from logs alone, in under ten minutes |

**Check your understanding:** Which safety control is cheaper at the gateway than in twenty applications, and which is better left to the application? What must you know about a provider's data terms before a team sends customer data? Why are prompt logs a privacy liability as well as an asset?

### Chapter 11 · Reliability and incident response for the LLM layer (week 13)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Failure catalogue | Provider outage and partial degradation, rate-limit storms, context-length errors, tool timeouts, index corruption, silent quality regression, budget exhaustion | Write runbooks for the five most likely failures on your platform |
| 11.2 Degradation design | Graceful fallbacks, cached answers, reduced features, honest user messaging, keeping the product usable without the model | Ship a degraded mode and demonstrate it during an injected outage |
| 11.3 Error budgets for quality | SLOs on availability, latency and *quality*; what you stop shipping when the quality budget is spent | Define a quality SLO with a burn-rate alert and defend the threshold |
| 11.4 Game day | Inject provider outage, GPU node loss on the self-hosted fleet, a bad prompt release and a cost spike | Run a 90-minute game day; report detection and recovery times |
| 11.5 Postmortems in a non-deterministic system | Writing a postmortem when the trigger cannot be reproduced exactly; evidence standards; action items that are testable | Publish a blameless postmortem with five dated, testable actions |

**Check your understanding:** How do you page someone for a quality regression without paging on noise? What makes a non-reproducible incident still investigable? Why is "the provider changed the model" an action item for you, not an excuse?

### Chapter 12 · Running the LLM platform as a product, with AI (week 14)
| Lesson | What you learn | Practice |
|---|---|---|
| 12.1 Adoption | Onboarding time, documentation, migration help for teams holding their own keys, deprecating direct provider access | Measure onboarding time for a new tenant; cut it with one change |
| 12.2 Using AI to build the platform | Generating gateway configuration, eval harnesses, load-test scripts, dashboards and runbooks; where review is cheap and where it is not | Generate three artifacts; record review verdicts and defects found |
| 12.3 Verifying AI-written evaluation code | The special danger of a broken eval that always passes; test-the-test practice, planted-failure fixtures | Plant three failures and prove your generated harness catches all three |
| 12.4 The platform roadmap | Buy-versus-build revisited yearly, provider risk, open-weight strategy, what you will refuse to support | Write the one-year roadmap with risks and one deliberate non-goal |

**Check your understanding:** Why is an eval harness the worst place to accept unreviewed generated code? What would make you move a workload from a provider API to your own fleet, or back? Which platform feature would you deprecate if usage data said nobody used it?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Platform map, tenant contract and model inventory | Tenant contract, model inventory with licences and EOL dates |
| 2 | 2 | Lab 2 · Gateway v1 | Two providers behind one interface, budgets, redaction tests |
| 3 | 3 | Lab 3 · Self-hosted fleet | **P1 due** (gateway with budgets and fallback) |
| 4 | 3 | Lab 4 · Engine benchmarks | Engine comparison with decision record |
| 5 | 4 | Lab 5 · Latency-throughput curve and capacity plan | Capacity plan for a stated peak |
| 6 | 5 | Lab 6 · Cascade and batch path | Cost/quality/latency frontier plot |
| 7 | 6 | Lab 7 · Prompt registry and canary | Prompt rollback evidence |
| 8 | 7 | Lab 8 · Eval service | — |
| 9 | 7 | Lab 8 (cont.) · Judge calibration and CI gates | Mid-term (AI off): performance and evaluation reasoning |
| 10 | 8 | Lab 9 · LoRA fine-tune and multi-adapter serving | **P2 due** (evaluation and release gate service) |
| 11 | 9 | Lab 10 · Tracing, token attribution and anomaly alerts | Unit-economics report |
| 12 | 10 | Lab 11 · Gateway policy, residency routing and audit answers | Auditor Q&A transcript |
| 13 | 11 | Lab 12 · Game day | After-action report |
| 14 | 12 | Lab 13 · AI-generated artifacts under review | **P3 due** |
| 15 | Review | Live platform exercise and oral defence of P3 | Final exam |

## Working with AI in this course

- **Use AI for:** gateway and engine configuration drafts, load-test and benchmark scripts, dashboard and alert definitions, first drafts of runbooks and tenant documentation, exploratory analysis of token-usage data, and summarising provider release notes.
- **Do without AI (drills):** computing KV-cache memory and capacity by hand; reading a latency-throughput curve and choosing an operating point; deciding whether an eval difference is signal or noise; designing the fallback and budget policy; the mid-term and the final exercise are AI-off.
- **Verify AI output by:** load-testing every generated serving configuration instead of trusting its comments; planting failures to prove a generated eval harness can fail; checking generated cost arithmetic against the provider's own billing export; running policy and redaction tests with deliberate violations.
- **Where AI still fails here:** keep a dated log with artifacts. Expect invented engine flags and provider parameters, confident but wrong token-accounting formulas (especially for cached and reasoning tokens), eval harnesses that silently pass because a judge prompt returns an unparsed string, and capacity advice that ignores KV-cache memory entirely.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (13, each with code, measurements and a short write-up) | 25% |
| Projects P1–P3 | 35% |
| Mid-term (AI off): inference performance and evaluation reasoning | 10% |
| Final: live platform exercise (AI off) + oral defence of P3 | 30% |

**Mastery gate.** You pass when you can, with AI tools off: (1) given a token workload and one GPU type, size a fleet and justify every number, including KV-cache memory and headroom; (2) take a logged quality complaint and trace it to a model version, prompt version and retrieved context within 30 minutes; (3) cut one feature's token cost by at least 25% and demonstrate on an eval suite that quality held; (4) run a provider-outage drill in which every tenant keeps serving within a stated quality floor.

## Industry reality

Public engineering writing shows this role clearly: Uber's GenAI Gateway centralises model access for close to 30 teams behind one interface ([Uber, Jul 2024](https://www.uber.com/blog/genai-gateway/)), and Michelangelo's evolution shows an existing ML platform absorbing generative AI rather than being replaced ([Uber, May 2024](https://www.uber.com/blog/from-predictive-to-generative-ai/)). The open-source layer you build on is the same one industry uses: vLLM and SGLang for inference, KServe and Ray Serve for fleets, OpenTelemetry's GenAI conventions for tracing. Titles are still settling — LLMOps Engineer, AI Platform Engineer, Inference Platform Engineer, AI Infrastructure Engineer — but the interview is consistent: can you make model access cheap, fast, measured and safe for teams you do not control.

**Interview questions from this course**

1. *Design the gateway for 30 product teams.* Strong answer: one compatible interface, per-team keys and model allow-lists, budgets with graceful degradation, retries with hedging limits, caching with correct cache keys, fallback across providers and a self-hosted fleet, redaction and consent-aware logging, and per-team observability; names what it deliberately does not centralise.
2. *Your p95 time to first token doubled but GPU utilisation fell. Explain.* Strong answer: separates queueing from compute, looks at prefill contention from long prompts, prefix-cache hit rate, KV-cache pressure limiting concurrency, autoscaling on the wrong signal, a replica draining mid-rollout, or a change in input-length distribution; proposes the measurement that distinguishes them.
3. *A provider releases a new version of the model you use and deprecates the old one in 60 days. What is your plan?* Strong answer: pin and inventory, shadow-evaluate the successor on golden sets per feature, canary by percentage with rollback, watch online quality signals, migrate feature by feature with owners and dates, and keep a fallback until the window closes.
4. *How would you prove a prompt change is safe to ship?* Strong answer: versioned artifact, eval suite with variance-aware comparison and repeated sampling, canary at small traffic share with a quality signal and automatic rollback, and online monitoring afterwards; mentions the planted-regression test for the gate itself.
5. *Spend tripled last month. Find out why.* Strong answer: attribute by tenant, feature and environment; look at request volume, input and output length, cache hit rate, retry amplification, model mix and agent loop depth; then act with the quality check that must accompany each cut.

## Resources (free first)

- **Inference systems:** Kwon et al., "Efficient Memory Management for Large Language Model Serving with PagedAttention" (SOSP 2023) — https://arxiv.org/abs/2309.06180 ; Yu et al., "Orca: A Distributed Serving System for Transformer-Based Generative Models" (OSDI 2022) — https://www.usenix.org/conference/osdi22/presentation/yu ; Pope et al., "Efficiently Scaling Transformer Inference" (2022) — https://arxiv.org/abs/2211.05102 ; Zheng et al., "SGLang" (2024) — https://arxiv.org/abs/2312.07104 ; Dao et al., "FlashAttention" (2022) — https://arxiv.org/abs/2205.14135
- **Serving stacks:** vLLM documentation — https://docs.vllm.ai/en/latest/ ; SGLang — https://docs.sglang.ai/ ; NVIDIA TensorRT-LLM — https://nvidia.github.io/TensorRT-LLM/ ; KServe — https://kserve.github.io/website/latest/ ; Ray Serve — https://docs.ray.io/en/latest/serve/index.html
- **Gateway and observability:** LiteLLM proxy documentation — https://docs.litellm.ai/ ; OpenTelemetry GenAI semantic conventions — https://opentelemetry.io/docs/specs/semconv/gen-ai/ ; Prometheus — https://prometheus.io/docs/
- **Evaluation:** Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena" (NeurIPS 2023) — https://arxiv.org/abs/2306.05685 ; HELM — https://crfm.stanford.edu/helm/ ; Chip Huyen, *AI Engineering* (O'Reilly, 2025)
- **Adaptation:** Hu et al., "LoRA" (2021) — https://arxiv.org/abs/2106.09685 ; Dettmers et al., "QLoRA" (2023) — https://arxiv.org/abs/2305.14314 ; Hugging Face PEFT documentation — https://huggingface.co/docs/peft/index
- **Operations:** *Site Reliability Engineering* (Beyer et al., 2016) — https://sre.google/books/ ; Uber engineering blog (GenAI Gateway, Michelangelo) — https://www.uber.com/blog/
- **Paid, optional:** provider credits for a small fleet of experiments; managed inference trials. Every lab can run on one GPU, or on CPU with a small model where the lab says so.

## Sources

All checked October 2026.

- Uber, "Navigating the LLM Landscape: Uber's Innovation with GenAI Gateway" (11 Jul 2024) — https://www.uber.com/blog/genai-gateway/
- Uber, "From Predictive to Generative – How Michelangelo Accelerates Uber's AI Journey" (2 May 2024) — https://www.uber.com/blog/from-predictive-to-generative-ai/
- W. Kwon et al., "Efficient Memory Management for Large Language Model Serving with PagedAttention", SOSP 2023 — https://arxiv.org/abs/2309.06180
- G.-I. Yu et al., "Orca: A Distributed Serving System for Transformer-Based Generative Models", OSDI 2022 — https://www.usenix.org/conference/osdi22/presentation/yu
- R. Pope et al., "Efficiently Scaling Transformer Inference" (2022) — https://arxiv.org/abs/2211.05102
- L. Zheng et al., "SGLang: Efficient Execution of Structured Language Model Programs" (2023/2024) — https://arxiv.org/abs/2312.07104
- L. Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", NeurIPS 2023 — https://arxiv.org/abs/2306.05685
- E. Hu et al., "LoRA: Low-Rank Adaptation of Large Language Models" (2021) — https://arxiv.org/abs/2106.09685
- T. Dettmers et al., "QLoRA: Efficient Finetuning of Quantized LLMs" (2023) — https://arxiv.org/abs/2305.14314
- Stanford HAI, *AI Index Report 2026* — https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf
- OpenTelemetry, generative-AI semantic conventions — https://opentelemetry.io/docs/specs/semconv/gen-ai/
- Regulation (EU) 2016/679 (GDPR) — https://eur-lex.europa.eu/eli/reg/2016/679/oj ; Digital Personal Data Protection Act, 2023 (India) — https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf

_Last reviewed: 2026-10_
