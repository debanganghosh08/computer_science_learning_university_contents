# OV04A · Labs and projects

Everything runs on a cluster you control: a managed Kubernetes cluster with one or two GPU nodes on cloud credits, a single-node cluster with a consumer GPU, or an Indian GPU cloud or the IndiaAI compute route described in [CLD404](../../../03_majors/cloud_engineering/year_4/CLD404_ai_infrastructure_in_the_cloud_gpus_inference/README.md). Where you have no GPU, run the same labs with a fake device plugin and CPU workloads: the scheduling, quota, lineage, SLO and cost work is identical, and each lab says what changes. Every lab ships code in a repository, a short write-up with **measured** numbers (never estimates), and a teardown proof. Budget alarms are set in Lab 1 and never removed.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Platform charter and foundation | Write the charter (users, two golden paths, non-goals, five metrics); create the cluster, namespaces, budget alarm and teardown script | Charter (2 pages), reference-architecture diagram with build/buy marks, cluster bootstrap code, budget alarm evidence | 4 h |
| 2 · GPU foundation and benchmarks | Install the device plugin or GPU operator; benchmark GPU sharing (whole / time-sliced / partitioned), three storage paths and a two-node collective | Benchmark table with throughput loss per sharing mode, epoch time per storage path, achieved network bandwidth versus specification | 5 h |
| 3 · Queues, quotas and preemption | Three tenants with nominal quotas, a borrowing cohort, priority classes and gang admission; a scripted contention test | Queue manifests, contention report (wait time per queue before/after), proof a preempted job resumed from checkpoint | 6 h |
| 4 · Tenant vending and templates | One templated request creates namespace, quota, RBAC, network policy, cost labels and three starter templates | Template code, timed walkthrough (target < 15 min), classmate's stumble log from the quickstart | 5 h |
| 5 · Training and pipeline services | Run one distributed job through two abstractions; implement one pipeline on two engines; add caching and checkpointing | Job and pipeline code, failure-behaviour comparison, cache-hit evidence, lost-work measurement after a killed worker | 6 h |
| 6 · Datasets and one feature end to end | Immutable dataset snapshots; one feature with offline and online paths; a data-quality gate | Proof two runs read identical rows, measured online-lookup p99, injected skew detected and alerted | 5 h |
| 7 · Tracking, registry and rebuild | Tracking and registry as multi-tenant services with backup/restore; promotion gated on an evaluation run; auto-generated model card | Service manifests, restore evidence, blocked promotion of an unevaluated model, rebuild report with metric delta | 5 h |
| 8 · Serving golden path | Deploy one model three ways; tune batching; canary with automatic rollback; prediction logging with sampling | Latency/throughput curve with chosen operating point, cold-start measurement, rollback triggered by a bad model, logging cost per million predictions | 8 h |
| 9 · SLIs, SLOs and tracing | Five SLIs with exact definitions, end-to-end trace, burn-rate alerts, tenant dashboard, three silent-failure detectors | SLO document, trace screenshot, alert tests, classmate's diagnosis of a planted failure using only the dashboard | 5 h |
| 10 · Cost attribution and utilisation | Attribute a month of (simulated or real) spend; report utilisation three ways; apply two levers | Attribution report with unattributed share, utilisation definitions and figures, before/after saving with side effects named | 5 h |
| 11 · Isolation and a live upgrade | Tenant isolation test suite; upgrade the cluster or operators with jobs running | Test suite including a denied cross-tenant read, upgrade log, lost-work measurement and the mitigation you added | 4 h |
| 12 · Game day | Inject GPU node loss, object-store throttling and a registry outage | Timeline, detection and recovery times per failure, after-action report with dated actions | 4 h |
| 13 · AI-output gate in CI | Policy checks, server-side dry run, plan diff and cost diff on every generated change, with required human approval | CI configuration, five AI-generated artifacts with review verdicts, your log of AI failures with evidence | 4 h |

## Projects

### P1 · The self-service slice (L1, ~6 hours)

**Real-world inspiration.** Internal platforms are judged in their first hour. The DORA research links platform adoption to developer experience, and 90% of organisations report at least one internal platform ([DORA 2025](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report)); the ones people use are the ones that get them to a result before they lose interest.

**What to build.** The onboarding path for a new ML team: one request creates their tenant, and a documented quickstart takes them from zero to a trained model and a served endpoint.

**Acceptance criteria**
- One templated action creates namespace, resource quota, service account, RBAC, network policy and cost labels; deleting the tenant removes all of them (proven by a test).
- A classmate who has never seen your platform follows the quickstart unaided and reaches a served prediction in under 60 minutes; you record every place they stumbled.
- Time from request to "ready to submit a job" is measured and under 15 minutes.
- Three guardrails are enforced with tests: a resource-request ceiling, an image policy, and a tenant budget alert.
- The charter's written non-goals are visible in the quickstart, so users know where the paved road ends.

**Stretch goals.** Publish templates through a developer portal catalogue; add a self-service "delete my tenant" flow with a grace period.

**What it proves to an employer.** You can turn infrastructure into a product that someone else can use without you in the room.

### P2 · GPU capacity: scheduling, utilisation and cost (L2, ~15 hours)

**Real-world inspiration.** Accelerator capacity is the scarcest resource in most AI organisations, and the common failure is not a shortage but a distribution problem: one team holds idle GPUs while another queues for days. Kueue exists because the default scheduler cannot express that policy ([Kueue documentation](https://kueue.sigs.k8s.io/docs/overview/)).

**What to build.** A capacity system with a written policy, enforced quotas, a contention test suite, and an attribution and utilisation report that a team lead can challenge.

**Acceptance criteria**
- A written policy states guaranteed shares, borrowing rules, priority classes and the preemption contract (which workloads may be preempted and what they must do to be safe).
- Under a scripted contention test, the guaranteed tenant's job starts within 5 minutes; borrowing jobs are preempted cleanly and resume from checkpoints with less than 10 minutes of lost work, measured.
- Gang admission prevents partial placement: a distributed job either runs fully or waits, demonstrated with a deliberately oversized job.
- GPU-hours are attributed to tenants with under 5% unattributed; the report distinguishes allocated, reserved-but-queued and actually used.
- Two levers are applied (for example idle culling and right-sizing) with the measured saving, and the side effects stated honestly.
- Job-wait-time SLOs per queue exist with alerts, and the dashboard shows each tenant its own queue position.

**Stretch goals.** Add a spot pool with interruption handling and compare cost against wall-clock for the same job set; forecast next quarter's capacity from queue history.

**What it proves to an employer.** You can make scarce accelerators fair, predictable and accounted for — the daily argument in every ML platform team.

### P3 · A multi-tenant ML platform for two teams (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** Uber's Michelangelo serves many teams through one platform ([Uber, May 2024](https://www.uber.com/blog/from-predictive-to-generative-ai/)). Your version is small but must make the same promises. Both tenants here are predictive-model teams; the generative-AI layer is deliberately out of scope and is built in [OV04B](../OV04B_llmops_at_scale/README.md).

**What to build.** A platform serving two illustrative tenants — a fraud-scoring team (tabular model, real-time inference) and a demand-forecasting team (batch pipeline, scheduled retraining) — through self-service only. You may not make manual changes on their behalf during the assessment.

**Acceptance criteria**
1. **Self-service.** Both tenants were onboarded with P1's template; neither needed a manual action from you after onboarding (proven by an audit of your own changes).
2. **Pipelines.** Each tenant's training runs on a schedule and on demand, is idempotent, resumes from checkpoints, and reuses cached steps where inputs are unchanged.
3. **Reproducibility.** Any model in production traces to code commit, dataset snapshot, parameters, image digest and evaluation run; a rebuild reproduces the headline metric within a tolerance you stated before running it.
4. **Promotion gate.** A model cannot reach production without a passing evaluation run and a named approver; a planted regression is blocked and the block is visible to the tenant.
5. **Serving.** The fraud model meets p99 < 50 ms at 500 requests per second on your hardware (state the hardware); releases go out by canary with automatic rollback, demonstrated once with a bad model.
6. **Observability.** Five platform SLIs with SLOs and burn-rate alerts; per-tenant dashboards; three silent-failure detectors; predictions sampled and logged for later drift analysis.
7. **Cost.** Monthly showback per tenant with under 5% unattributed, fleet utilisation reported with definitions, and one improvement shipped with a measured effect.
8. **Operations.** Runbooks for the three most likely incidents; one game day with injected GPU node loss and a registry outage; an after-action report with at least five dated actions.
9. **Security.** Tenant isolation test suite passes, including a denied cross-tenant data read that appears in the audit log.

**Stretch goals.** Add a third tenant with a different framework to test how general your golden path really is; add a review agent that comments on tenants' pipeline pull requests, with its precision measured against your own review verdicts.

**What it proves to an employer.** You can build and run the shared system that an ML organisation depends on, with guarantees you can measure and defend under questioning.

## Feeds into

- [OV04B · LLMOps at Scale](../OV04B_llmops_at_scale/README.md): the cluster, scheduling, registry, observability and cost layers built here carry the gateway, inference fleets and evaluation services added there.
- The [OV04 capstone](../README.md): P3 is the predictive half of the capstone platform.
- [MLE501 Frontier Seminar: ML Research Engineering and Reproducing Papers](../../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md): your reproducibility tolerance data is seminar material.
- [THS501 Thesis or Capstone I](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md): scheduling fairness, GPU utilisation and reproducibility measurement are all thesis-sized questions.
- [IND401 Industry Co-op Studio](../../../05_shared_years_3_to_5/IND401_industry_co_op_studio/README.md): P3 is the portfolio artifact most ML platform teams ask about in interviews.

_Last reviewed: 2026-10_
