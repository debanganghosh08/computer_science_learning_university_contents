# OV04B · Labs and projects

Build on the platform from [OV04A](../OV04A_ml_platform_engineering/README.md) if you took it. Where you have GPU access (cloud credits, a consumer GPU, an Indian GPU cloud or the IndiaAI route described in [CLD404](../../../03_majors/cloud_engineering/year_4/CLD404_ai_infrastructure_in_the_cloud_gpus_inference/README.md)), run the self-hosted fleet labs on a small open-weight model; where you do not, each lab states the reduced version — a CPU-served small model, plus provider free tiers for the gateway, evaluation and cost work. Budget alarms and spending caps are set in Lab 1 and never removed.

**The measurement rule.** Every performance, quality and cost claim states the hardware or provider, the model and version, the engine or client version, the input and output length distribution, the concurrency, the number of repeated runs, and percentiles rather than averages. Datasheet or marketing figures are never accepted as measurements.

**Data rule.** Use public or synthetic prompts and documents only. Never send personal data belonging to anyone else through a provider API in these labs, and record in each submission which provider processed what.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Platform map, tenant contract and model inventory | Draw the LLM layer; write the one-page tenant contract; build the model inventory with pinned versions, licences and end-of-life dates; set spend caps | Architecture diagram, tenant contract, inventory table, spend-cap evidence, decision record for buy / host / both with reversal cost | 4 h |
| 2 · Gateway v1 | Two providers behind one OpenAI-compatible interface, streaming, per-team keys, token and currency budgets, redaction | Gateway code, the incompatibility list you had to absorb, budget degradation demonstrated, redaction tests including one deliberate PII leak attempt | 7 h |
| 3 · Self-hosted fleet | Serve one open-weight model with vLLM or SGLang on your cluster; measure cold start; drain a replica mid-stream | Deployment manifests, cold-start time before and after your fix, proof no stream was dropped during a rollout, memory accounting | 6 h |
| 4 · Engine benchmarks | Static versus continuous batching; prefix caching; two engines on identical hardware and traffic | Throughput and p99 per configuration, prefix-caching effect on time to first token, engine decision record with its conditions | 6 h |
| 5 · Latency-throughput curve and capacity plan | Concurrency sweep with realistic length distributions; KV-cache memory arithmetic; fleet sizing for a stated peak | The curve with the SLO-respecting operating point marked, KV-cache computation shown by hand then verified, capacity plan justifying every number | 6 h |
| 6 · Cascade and batch path | Two-stage cascade with escalation; move a nightly workload to a batch path; halve one prompt's cost | Cost/quality/latency frontier plot, batch saving measured, prompt reduction with evidence quality held | 5 h |
| 7 · Prompt registry and canary | Prompts, tool schemas and settings as versioned artifacts with review; percentage canary with automatic rollback | Registry and audit trail, canary configuration, rollback triggered by a quality signal, a reproduced logged response with the residual gap documented | 5 h |
| 8 · Evaluation service | Dataset storage and versioning, runners, judges, result storage; onboard two tenant suites | Service code, two suites running, 200-case golden set for one feature with its sampling rule and leakage control | 7 h |
| 9 · Judge calibration and CI gates | Judge agreement with 50 human labels; variance-aware gate that blocks a planted regression | Agreement analysis with the judge's unusable region, gate configuration, blocked regression and an unblocked benign change, gate cost per pull request | 6 h |
| 10 · LoRA fine-tune and multi-adapter serving | Curate data with deduplication and eval-set decontamination; fine-tune a small model; serve three adapters from one base | Curation pipeline with a contamination check and provenance manifest, before/after evaluation, memory and p99 for multi-adapter versus separate deployments | 7 h |
| 11 · Tracing, token attribution and anomaly alerts | OpenTelemetry GenAI spans across gateway, retrieval, tools and model; token accounting; runaway-loop detection | End-to-end trace with the slowest hop named, attribution report with under 5% unattributed, unit-economics report for two features, a simulated runaway loop stopped within 10 minutes | 6 h |
| 12 · Gateway policy, residency and audit | Model allow-lists, input and output classifiers, in-region routing, consent-aware logging | Policy tests with a bypass audit, proof no payload left the region for one tenant, three auditor-style questions answered from logs in under 10 minutes | 5 h |
| 13 · Game day and AI-generated artifacts | Inject a provider outage, a GPU node failure, a bad prompt release and a cost spike; review AI-generated platform artifacts | Game-day timeline with detection and recovery times per failure, after-action report with five dated actions, five generated artifacts with review verdicts and three planted failures your generated eval harness caught | 6 h |

## Projects

### P1 · The gateway every team calls (L1, ~6 hours)

**Real-world inspiration.** Uber routes model access for close to 30 teams through one OpenAI-compatible interface ([Uber, Jul 2024](https://www.uber.com/blog/genai-gateway/)). The reason is not elegance: it is that per-team keys scattered across repositories make spend, data terms and provider migrations unanswerable.

**What to build.** A gateway that at least two illustrative tenants use for all model access, with reliability, budget and privacy features that are demonstrated rather than described.

**Acceptance criteria**
- One interface fronts at least two backends (two providers, or one provider and one self-hosted model); streaming works through the gateway; the absorbed incompatibilities are documented.
- Per-tenant keys, model allow-lists and token-plus-currency budgets; exceeding a soft budget degrades the tenant to a cheaper model rather than failing, demonstrated.
- Retry, timeout and shedding policies are measured under an injected 20% backend error rate, reporting both p99 latency and the cost multiplier the policy caused.
- A provider-outage drill keeps both tenants answering within a stated quality floor, using a fallback path.
- Caching is implemented with a cache key that includes model, parameters and access scope; hit rate and saving are measured on a real workload, and one case where semantic caching would be wrong is documented.
- Redaction before egress is tested with deliberate PII attempts; the audit log answers "who called which model with what policy" for every request.

**Stretch goals.** Add hedged requests and measure the latency/cost trade; add a per-tenant rate limiter with fair queueing under contention.

**What it proves to an employer.** You can centralise model access without becoming the bottleneck — the first thing an LLM platform team builds.

### P2 · Evaluation and release gates as a service (L2, ~15 hours)

**Real-world inspiration.** A prompt edit, an index rebuild or a provider's model update can degrade ten products at once with no error in any log. Judge models help but carry known biases ([Zheng et al., 2023](https://arxiv.org/abs/2306.05685)), so the service must measure its own graders.

**What to build.** A shared evaluation service that product teams point at their features, plus the CI gate that uses it and the quality reporting that follows a release.

**Acceptance criteria**
- Teams bring their own suites; the service owns datasets with versions, runners, judges, result storage and comparison views; two tenant suites are onboarded.
- One golden set of at least 200 cases is built from real traffic with a documented sampling rule, leakage control and a development/holdout split.
- Judge agreement with at least 50 human labels is measured and reported, including the region where the judge must not be trusted; a rubric is used where a score fails.
- The gate is variance-aware (repeated sampling, intervals), blocks a planted regression, does not block a benign change, and runs inside a stated time and cost budget per pull request.
- Every result records the change events that produced it — model version, prompt version, index build, tool schema, engine version — so any regression is attributable.
- Running one suite across two model versions produces a comparison table and a written recommendation.
- Online quality signals (edits, retries, abandonment, sampled human review) detect a simulated silent quality drop within 24 hours.
- A per-tenant quality report is published; you defend one number under challenge.

**Stretch goals.** Add a cost-aware gate that fails a change which improves quality by less than a stated margin while raising cost by more than a stated amount; add automatic flake detection for unstable cases.

**What it proves to an employer.** You can make LLM quality a controlled, measured property of a release process instead of an impression.

### P3 · An organisation's LLM platform (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** The platform Michelangelo had to become when generative AI arrived ([Uber, May 2024](https://www.uber.com/blog/from-predictive-to-generative-ai/)): one layer serving many product teams with gateway, inference, evaluation, cost control and incident response. Two illustrative tenants here: a support assistant with retrieval, and a document-summarisation batch workload.

**What to build.** The full LLM layer on top of the cluster from OV04A (or a minimal equivalent), serving both tenants through self-service, with measured guarantees.

**Acceptance criteria**
1. **Self-service.** A new tenant gets a key, a model allow-list, a budget, a prompt-registry space, an eval-suite template and dashboards from one templated request in under 15 minutes, with no manual action from you afterwards (proven by an audit of your own changes).
2. **Inference.** A self-hosted fleet serves the interactive tenant at a stated time-to-first-token SLO and a stated concurrency on named hardware; the curve, the operating point and the KV-cache arithmetic are all in the submission.
3. **Routing and portfolio.** Interactive and batch traffic are separated with priority classes; the batch workload runs on a cheaper path; the model inventory is pinned with licences and end-of-life dates, and one deprecation migration is rehearsed end to end (shadow evaluation, canary, cutover, rollback).
4. **Prompt and index releases.** Prompts, tool schemas and retrieval indexes are versioned artifacts with review and canary rollout; a quality-signal regression triggers automatic rollback, demonstrated.
5. **Evaluation gates.** P2's service gates both tenants; no prompt, model, index or tool change reaches production without a passing suite; a planted regression is blocked and visible to the tenant.
6. **Adaptation.** One fine-tuned adapter is trained, evaluated before and after on a decontaminated set, registered, served alongside the base model, and given a written retirement criterion.
7. **Observability and economics.** Traces across gateway, retrieval, tools and model; tokens attributed to tenant, feature and environment with under 5% unattributed; cost per successful task reported for both tenants; one feature's cost cut by at least 25% with evidence that quality held.
8. **Controls.** Model allow-lists, input and output policies, redaction, in-region routing for one tenant with proof no payload left the region, and an audit trail that answers three auditor questions in under 10 minutes.
9. **Reliability.** Availability, latency and *quality* SLOs with burn-rate alerts; runbooks for the five most likely failures; a game day covering a provider outage, a GPU node failure, a bad prompt release and a cost spike, with detection and recovery times; a blameless postmortem with five dated, testable actions.
10. **Honesty.** One page naming what the platform does not support, the shared-responsibility split with product teams, the three largest risks, and what you would build next.

**Stretch goals.** Add a third tenant with a different interaction pattern (an agentic workload) and report which guarantees had to change; publish an anonymised architecture write-up as a portfolio piece.

**What it proves to an employer.** You can run the model layer a whole organisation depends on — fast, measured, governed and recoverable. This is the LLMOps and AI platform engineering interview, answered with evidence.

## Feeds into

- The [OV04 capstone](../README.md): P3 is the generative half of the capstone platform; [OV04A](../OV04A_ml_platform_engineering/README.md) P3 is the predictive half.
- [OV05A Securing LLM Applications and Agents](../../OV05_ai_security_safety/OV05A_securing_llm_applications_and_agents/README.md): the gateway controls here are the enforcement point for the application-level defences built there.
- [AIE403 LLMOps: Observability, Guardrails, Cost and Latency](../../../03_majors/ai_engineering/year_4/AIE403_llmops_observability_guardrails_cost_and_latency/README.md) and [AIE501](../../../03_majors/ai_engineering/year_5/AIE501_frontier_seminar_long_horizon_autonomous_agents/README.md): the platform view meets the application and agent views.
- [MLE501 Frontier Seminar: ML Research Engineering and Reproducing Papers](../../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md): your inference benchmarks and judge-calibration data are research material.
- [THS501 Thesis or Capstone I](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md): serving-efficiency measurement, judge reliability and cost-per-successful-task modelling are all thesis-sized questions.
- [IND401 Industry Co-op Studio](../../../05_shared_years_3_to_5/IND401_industry_co_op_studio/README.md): P3 is the artifact most AI platform teams ask about in interviews.

_Last reviewed: 2026-10_
