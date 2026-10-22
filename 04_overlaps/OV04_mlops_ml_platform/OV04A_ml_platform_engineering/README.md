# OV04A · ML Platform Engineering

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 7 | 4 (≈ 120 hours) | L3 → L4 | [MLE303](../../../03_majors/machine_learning_engineering/year_3/MLE303_training_pipelines_feature_stores_and_experiment/README.md), [OPS303](../../../03_majors/devops_sre_platform_engineering/year_3/OPS303_observability_metrics_logs_traces/README.md), [CLD303](../../../03_majors/cloud_engineering/year_3/CLD303_containers_and_kubernetes/README.md); corequisites [MLE401](../../../03_majors/machine_learning_engineering/year_4/MLE401_mlops_deployment_monitoring_and_retraining/README.md), [OPS401](../../../03_majors/devops_sre_platform_engineering/year_4/OPS401_platform_engineering_and_internal_developer/README.md); recommended [CLD404](../../../03_majors/cloud_engineering/year_4/CLD404_ai_infrastructure_in_the_cloud_gpus_inference/README.md) | [OV04B](../OV04B_llmops_at_scale/README.md), [MLE501](../../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md), [THS501](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) |

Part of the [OV04 MLOps and ML Platform Engineering overlap](../README.md), which joins the [Machine Learning Engineering major](../../../03_majors/machine_learning_engineering/README.md) and the [DevOps, SRE and Platform Engineering major](../../../03_majors/devops_sre_platform_engineering/README.md), with [Cloud Engineering](../../../03_majors/cloud_engineering/README.md) supplying the hardware layer.

**What this course assumes from each side.** From the ML side: [MLE303](../../../03_majors/machine_learning_engineering/year_3/MLE303_training_pipelines_feature_stores_and_experiment/README.md) (you have built a training pipeline, used a feature store and tracked experiments) and, alongside, [MLE401](../../../03_majors/machine_learning_engineering/year_4/MLE401_mlops_deployment_monitoring_and_retraining/README.md), which deploys, monitors and retrains *one* model. From the platform side: [OPS303](../../../03_majors/devops_sre_platform_engineering/year_3/OPS303_observability_metrics_logs_traces/README.md) (metrics, logs, traces, SLOs) and, alongside, [OPS401](../../../03_majors/devops_sre_platform_engineering/year_4/OPS401_platform_engineering_and_internal_developer/README.md), which treats a platform as a product with golden paths. From the cloud side: [CLD303](../../../03_majors/cloud_engineering/year_3/CLD303_containers_and_kubernetes/README.md) (you can run workloads on Kubernetes). This course is the join: **many** teams' models on **one** platform you operate. The generative-AI layer on top is [OV04B](../OV04B_llmops_at_scale/README.md) next semester; nothing in this course is repeated there.

## Why this course matters now

Most organisations do not fail at training models; they fail at the second, third and tenth model. Each team rebuilds GPU access, pipelines, a registry and a serving stack, and none of it is reproducible six months later. Sculley and colleagues named the pattern a decade ago: the model is a small box in a large system of configuration, data dependencies and glue code ("Hidden Technical Debt in Machine Learning Systems", NeurIPS 2015). The industry answer is a platform. Uber's Michelangelo is the best-documented example — one internal platform that grew from predictive models to generative AI ([Uber, May 2024](https://www.uber.com/blog/from-predictive-to-generative-ai/)) — and internal platforms are now normal rather than exotic: 90% of organisations reported adopting at least one internal platform ([DORA 2025](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report)), and 82% of container users run Kubernetes in production, which the CNCF frames as the operating layer for AI workloads ([CNCF, Jan 2026](https://www.cncf.io/reports/the-cncf-annual-cloud-native-survey/)). AI coding tools already generate Kubernetes manifests, Terraform modules, Helm charts, pipeline DAGs and dashboards quickly and often correctly. What they cannot do is decide what the platform guarantees: which team gets the GPU at 2 a.m., what "reproducible" means in your organisation, whether a 30-second job-start latency is acceptable, and who is paged when the serving path degrades. That judgement, plus the measurement that supports it, is this course.

## Learning outcomes

By the end you can:

1. **Define** an ML platform as a product: its users, its golden paths, its guarantees as written SLOs, and what it deliberately does not support.
2. **Build** a GPU-capable Kubernetes foundation with device plugins, node pools, partitioning and storage suited to training and inference, and **measure** what each choice costs.
3. **Implement** multi-tenant scheduling with per-team quotas, borrowing, priorities, gang scheduling and preemption, and **prove** fairness and recovery behaviour under contention.
4. **Deliver** self-service: a new team gets a namespace, quotas, a notebook, a pipeline template and a serving template from one templated request in minutes, with RBAC and cost guardrails attached.
5. **Operate** training-job and pipeline services (distributed training, retries, caching, artifact lineage) and **explain** the trade-offs between the engines you did not pick.
6. **Guarantee** reproducibility: trace any production model to code, data snapshot, parameters, environment and evaluation run, and rebuild it within a stated tolerance.
7. **Run** a serving golden path with autoscaling, batching, canary and automatic rollback, and **meet** a stated p99 latency at a stated throughput.
8. **Instrument** the platform with OpenTelemetry, define platform SLIs and SLOs, and **report** error budgets honestly.
9. **Attribute** GPU-hours and storage to teams with less than 5% unattributed, and **raise** utilisation with evidence.
10. **Evaluate** AI-generated platform code and operational suggestions against tests, policy checks and measurements before they reach the cluster.

## Chapters and lessons

### Chapter 1 · The platform as a product (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Who the users are | Research scientist, ML engineer, data engineer, product engineer, security reviewer; what each needs in the first hour; why "one platform for everyone" fails | Interview three classmates playing these personas; write their top three jobs-to-be-done |
| 1.2 Golden paths, not mandates | The OPS401 idea applied to ML: a paved road for the common case, an escape hatch with a support boundary | Draft the platform's two golden paths and its written non-goals |
| 1.3 What a platform is made of | Compute and scheduling, workspaces, pipelines, data and features, registry, serving, observability, cost; the Michelangelo case study | Draw the reference architecture and mark build / buy / reuse for each box |
| 1.4 Build, buy or managed | Kubeflow, Ray, Flyte, Metaflow, managed stacks (SageMaker, Vertex AI, Azure ML, Databricks); migration cost and lock-in as engineering facts, not opinions | Write a one-page decision record for the course platform with reversal cost |
| 1.5 Success metrics | Adoption, time to first trained model, time to production, platform SLOs, cost per team; vanity metrics to avoid | Define five metrics and where each is measured from |

**Check your understanding:** A research team says the platform slows them down and they will run jobs on their own machines; what do you measure before responding? Why is "every team must use the platform" a failure mode rather than a policy? Which of your eight components would you buy first if you had one engineer?

### Chapter 2 · The cluster underneath (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 GPUs in Kubernetes | Device plugins, the NVIDIA GPU Operator, drivers and the container toolkit, node feature discovery, node pools per accelerator type | Bring up a GPU node pool and run a benchmark container that reports the device it got |
| 2.2 Sharing one GPU | Time-slicing, MIG partitions, MPS; what each does to isolation, latency and memory; when sharing is wrong | Measure one training job alone, time-sliced and on a MIG slice; tabulate throughput loss |
| 2.3 Placement | Taints, tolerations, node selectors, topology-aware scheduling, pod anti-affinity, spot and preemptible pools | Pin a multi-GPU job to one node and show the difference against spread placement |
| 2.4 Storage for ML | Object storage versus shared filesystems; dataset caching on node-local NVMe; checkpoint write throughput; CSI drivers | Measure epoch time reading the same dataset from object storage, a shared filesystem and a local cache |
| 2.5 Networking for training | Why multi-node training is bandwidth-bound; NCCL basics, RDMA and the cloud instance families that expose it (detail in CLD404) | Run a two-node collective benchmark; report achieved bandwidth against the instance specification |

**Check your understanding:** Why can a four-GPU single-node job beat a four-node single-GPU job on the same hardware budget? When is MIG better than time-slicing, and what does it cost you? What breaks first when 40 pods read a 500 GB dataset from object storage at once?

### Chapter 3 · Scheduling, quota and fairness (week 3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Why the default scheduler is not enough | Partial placement of distributed jobs, deadlock, starvation; batch versus service workloads on one cluster | Reproduce a deadlock with two half-placed multi-pod jobs |
| 3.2 Queues and quotas | Kueue cluster queues and local queues, nominal quota, cohorts and borrowing, admission versus scheduling | Give three teams quotas with borrowing; show a borrowed GPU returned on demand |
| 3.3 Gang scheduling and preemption | All-or-nothing admission, priority classes, preemption policy, checkpoint-and-resume as the contract that makes preemption safe | Preempt a borrowing job and prove it resumes from its last checkpoint |
| 3.4 Spot capacity | Interruption handling, checkpoint cadence, cost-versus-wall-clock trade-off, which workloads must never be spot | Run the same job on on-demand and spot; report cost, wall-clock and restarts |
| 3.5 Scheduling SLOs | Job wait time by queue and priority, quota utilisation, starvation alerts | Build the scheduling dashboard used in P1 |

**Check your understanding:** Why is "fair" ambiguous between equal shares, guaranteed shares and borrowed shares? What contract must a job honour before you are allowed to preempt it? A team's jobs always wait two days; name three different causes and the metric that distinguishes them.

### Chapter 4 · Self-service surfaces (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Tenant vending | Namespace, quota, service account, RBAC, network policy, secrets scope, cost labels created as one unit from code | Write the tenant template; create a tenant in under 15 minutes end to end |
| 4.2 The developer portal | Templates and a software catalogue (Backstage from OPS401); the request-to-ready path; self-service without a ticket | Publish three templates: training job, pipeline, model service |
| 4.3 Workspaces | Managed notebooks (JupyterHub, Kubeflow notebooks) versus remote dev containers and IDE attach; idle culling; image policy; why notebooks must not be the production path | Stand up notebooks with idle shutdown; measure how much GPU time culling saves in a week |
| 4.4 Guardrails | Admission policy for resource requests and images, quota defaults, budget alerts at tenant level, blocking of "accidental" eight-GPU notebooks | Enforce three policies with tests, including one deliberate violation |
| 4.5 Documentation as interface | Golden-path quickstarts, runnable examples, support boundary, office hours | Write the quickstart and have a classmate follow it without help; record every stumble |

**Check your understanding:** Why does a platform with excellent features and no quickstart lose to a worse platform with one? What should happen automatically when a tenant is deleted? Which guardrail would you remove first if teams complained it blocked legitimate work?

### Chapter 5 · Training jobs and pipelines as a service (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Job abstractions | Kubernetes Jobs and JobSet, the Kubeflow training operators (PyTorchJob and friends), `torchrun` and MPI patterns, Ray jobs and clusters | Submit the same distributed job through two abstractions; compare failure behaviour |
| 5.2 Pipelines | Kubeflow Pipelines, Argo Workflows, Flyte, Metaflow, Airflow and Dagster (from the data side); DAGs, caching, retries, parameterisation | Implement one pipeline twice (two engines) and list what changed and what did not |
| 5.3 Failure as normal | Node loss, OOM, straggler detection, idempotent steps, step-level retry versus job restart, checkpoint strategy | Kill a worker mid-epoch; measure lost work before and after your checkpoint change |
| 5.4 Artifacts and lineage | Content-addressed artifacts, step inputs and outputs recorded automatically, cache hits, dataset snapshot references | Show a pipeline rerun that skips 60% of steps from cache and explain why the rest reran |
| 5.5 Hyperparameter search as a platform feature | Katib or Ray Tune as a service, early stopping, quota interaction with many small jobs | Run a 20-trial search inside a quota; report GPU-hours and the stopping rule's saving |

**Check your understanding:** Why can caching make a pipeline *wrong* if artifacts are not content-addressed? What does a platform owe a user whose job dies at hour nine of ten? Why do many small search trials stress a scheduler differently from one large job?

### Chapter 6 · Data and features on the platform (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 The boundary with data engineering | What the lakehouse owns (see [DEN305](../../../03_majors/data_engineering/year_3/DEN305_lakehouse_architecture_parquet_iceberg_and_delta/README.md)) and what the ML platform owns; dataset snapshots and table-format time travel as reproducibility tools | Register a training dataset as an immutable snapshot reference; prove two runs read identical rows |
| 6.2 Feature stores, honestly | Offline and online stores, point-in-time joins, training/serving skew, Feast as the open reference; when a feature store is overkill | Build one feature with offline and online paths; inject and then detect a skew |
| 6.3 Serving-time data access | Latency budgets for online lookups, caching, fallback values, what happens when the feature store is down | Measure p99 of the online lookup; add a fallback and show the effect on model output |
| 6.4 Data quality gates | Schema and distribution checks before training; contracts with producing teams; failing a pipeline for the right reasons | Add a gate that stops a run on a shifted feature; show the alert and the owner it routes to |
| 6.5 Access control over training data | Per-tenant data scopes, PII handling, audit of who trained on what (policy depth in [DEN404](../../../03_majors/data_engineering/year_4/DEN404_data_governance_lineage_and_privacy_engineering/README.md)) | Demonstrate one tenant unable to read another's training data, with the denial logged |

**Check your understanding:** What is training/serving skew, and why is it a platform problem rather than a modelling mistake? Why does "retrain on the latest data" break reproducibility unless you do something extra? Which is worse: a pipeline that fails on a data-quality gate, or one that trains happily on broken data?

### Chapter 7 · Experiments, registry and reproducibility (week 7)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Tracking as infrastructure | MLflow or equivalent run as a platform service: backing store, artifact store, retention, multi-tenancy, availability | Run tracking as a service with per-tenant isolation; restore it from backup |
| 7.2 The registry and promotion | Model versions, stages and aliases, approval metadata, the promotion workflow from staging to production | Implement a promotion that requires a passing evaluation run and a named approver |
| 7.3 Reproducibility in practice | Pinned environments and base images, seeds and determinism limits, hardware and library non-determinism, what "within tolerance" means | Rebuild a model from its record; report the metric delta and explain its cause |
| 7.4 Documentation that travels with the model | Model cards (Mitchell et al., 2019) and dataset documentation (Gebru et al., 2018) generated from the run record | Auto-generate a model card at promotion; review a classmate's for honesty |
| 7.5 Deletion and lineage obligations | Which artifacts you may delete, which you must keep, how to answer "which models used this dataset?" | Answer the lineage question for three datasets with a single query |

**Check your understanding:** Why is bit-exact reproduction often impossible on GPUs, and what should the platform promise instead? What stops a well-meaning engineer from promoting an unevaluated model? If a user asks you to delete a dataset, what else must change?

### Chapter 8 · The serving golden path (weeks 8–9)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Serving runtimes | KServe and Seldon as Kubernetes-native serving; NVIDIA Triton and ONNX Runtime as execution backends; custom FastAPI services and their real cost to operate | Deploy one model three ways; compare p99, memory and lines of code you must maintain |
| 8.2 Autoscaling | Request-based and concurrency-based scaling, scale-to-zero and cold starts, keeping GPU models warm, queueing versus shedding | Measure cold-start time and the p99 effect of scale-to-zero; decide the policy |
| 8.3 Batching and throughput | Dynamic batching, batch-size versus latency curves, CPU-versus-GPU break-even for small models | Plot latency against throughput at four batch sizes; state the operating point and why |
| 8.4 Safe release | Canary and shadow traffic, automatic rollback on error-rate or latency regression, model-output comparison before cutover | Ship a canary with automatic rollback; trigger it with a deliberately bad model |
| 8.5 Multi-model and many-small-models | Multi-model serving, model-per-tenant patterns, loading on demand, memory accounting | Serve 50 small models in one deployment; report memory per model and p99 |
| 8.6 The hand-off to monitoring | What serving must emit for MLE401-style drift and performance monitoring: inputs sampled, predictions logged, ground truth joined later | Log predictions with sampling and join labels a day later; measure storage cost |

**Check your understanding:** Why does scale-to-zero suit some models and ruin others? What must a canary compare for a model that has no immediate ground truth? Which is cheaper for a 5 ms CPU model: a GPU with batching, or more CPU replicas — and how do you prove it?

### Chapter 9 · Observability and SLOs for a platform (week 10)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Platform SLIs | Job admission latency, pipeline success rate, serving availability and latency, registry availability, notebook start time | Define five SLIs with precise numerators and denominators |
| 9.2 Instrumentation | OpenTelemetry traces across submit → schedule → run → serve; GPU metrics (DCGM exporter); log structure and retention cost | Trace one request end to end across three services |
| 9.3 SLOs and error budgets | Target setting from user expectation, burn-rate alerts, what you stop shipping when the budget is gone | Write the SLO document and the burn-rate alerts for two SLIs |
| 9.4 Tenant-visible observability | Per-team dashboards, why users must see their own queue position and failures, self-service debugging | Build the tenant dashboard; a classmate diagnoses a planted failure using only it |
| 9.5 Silent failures | A stopped metrics exporter, a quota that silently rejects, a serving path that returns stale models | Add three silent-failure detectors with tests |

**Check your understanding:** Why is "cluster uptime" a poor platform SLI? Which single dashboard would you give a frustrated user to cut your support load most? What alert would have caught a model serving endpoint that answered successfully from a six-week-old model?

### Chapter 10 · Cost, capacity and utilisation (week 11)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Attribution | Labels and namespaces to cost, Kubernetes cost tooling (OpenCost), shared-cost allocation rules, the unattributed bucket | Attribute a month of simulated spend; keep unattributed under 5% |
| 10.2 Utilisation truth | Allocated versus used GPU memory and SM occupancy; idle notebooks; reserved-but-queued capacity; the metric that exposes each | Report fleet GPU utilisation three ways and explain the differences |
| 10.3 Levers | Right-sizing, bin-packing, spot, reservations and committed use, queue consolidation, scale-to-zero, model-size reduction (depth in [MLE404](../../../03_majors/machine_learning_engineering/year_4/MLE404_efficient_inference_quantization_distillation/README.md)) | Pick two levers; measure the saving and the side effects |
| 10.4 Showback and chargeback | Monthly team reports, budgets and alerts, the politics of chargeback, FinOps practice (see [CLD403](../../../03_majors/cloud_engineering/year_4/CLD403_finops_and_cloud_cost_engineering/README.md)) | Produce a showback report a team lead could argue with — and defend it |
| 10.5 Capacity planning | Demand forecast from queue history, lead times for GPU capacity, headroom policy, what to do when the forecast is wrong | Forecast next quarter's GPU need from your queue data with stated assumptions |

**Check your understanding:** Why can 100% GPU allocation coexist with 20% GPU utilisation? Which costs more in a typical ML platform: training or idle? What do you tell a team whose bill tripled because another team's quota changed?

### Chapter 11 · Operating and securing a multi-tenant platform (weeks 12–13)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Isolation | Namespace boundaries, pod security standards, no-privileged policy, secrets handling, image provenance; runtime depth in [OV01B](../../OV01_cloud_security/OV01B_kubernetes_and_container_security/README.md) | Verify tenant isolation with a test suite, including one attempted cross-tenant read |
| 11.2 Upgrades without outages | Cluster and operator upgrades, API deprecations, draining GPU nodes with running jobs, version skew policy | Upgrade the cluster with jobs running; report lost work and how you reduced it |
| 11.3 On-call for a platform | Runbooks per SLO, paging policy, escalation, the on-call handover document; blameless review | Write three runbooks; run one as a drill with a classmate |
| 11.4 Game days | Failure injection: GPU node loss, object-store throttling, registry outage, quota misconfiguration | Run a 90-minute game day and publish the after-action report |
| 11.5 Roadmap and adoption | Deprecating a path nobody should use, migration support, measuring adoption instead of asserting it | Write a deprecation plan for one feature with dates and migration tooling |

**Check your understanding:** What is the safest way to drain a node running an 11-hour training job? Why is a blameless review cheaper than the incident it follows? How would you know a golden path is being avoided rather than used?

### Chapter 12 · AI in platform engineering (week 14)
| Lesson | What you learn | Practice |
|---|---|---|
| 12.1 What the tools do well | Generating manifests, Helm charts, Terraform modules, pipeline DAGs, dashboards and runbook drafts with Claude, ChatGPT, Gemini and the cloud providers' assistants | Generate three artifacts; record what passed review unchanged and what did not |
| 12.2 Verification before apply | Policy-as-code checks, `kubectl --dry-run=server`, plan review, schema validation, cost estimation in CI | Add an AI-output gate to CI: policy, dry run, cost diff, required human approval |
| 12.3 Agentic operations, scoped | Read-only diagnosis versus pull-request remediation versus direct apply; blast radius and reversibility as the deciding axes (see [OPS403](../../../03_majors/devops_sre_platform_engineering/year_4/OPS403_aiops_and_agentic_operations/README.md)) | Design and justify the permission model for a diagnosis agent |
| 12.4 Where it misleads | Confident manifests for API versions that do not exist, GPU resource syntax errors, scheduler behaviour explained plausibly and wrongly | Collect five failures of your own with evidence; add a regression test for each |

**Check your understanding:** Which platform changes should never be applied by an agent, whatever its accuracy? Why is a plausible-but-wrong explanation of scheduler behaviour more dangerous than a syntax error? What would convince you to raise an agent's permissions?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Platform charter and reference architecture | Charter with non-goals and five metrics |
| 2 | 2 | Lab 2 · GPU foundation and storage benchmarks | Benchmark table (sharing, storage, network) |
| 3 | 3 | Lab 3 · Queues, quotas and preemption | Contention test report |
| 4 | 4 | Lab 4 · Tenant vending and templates | **P1 due** (self-service platform slice) |
| 5 | 5 | Lab 5 · Training and pipeline services | Two-engine comparison note |
| 6 | 6 | Lab 6 · Dataset snapshots and one feature end to end | Skew detection evidence |
| 7 | 7 | Lab 7 · Tracking, registry and rebuild | Reproducibility report |
| 8 | 8 | Lab 8 · Serving golden path | — |
| 9 | 8 | Lab 8 (cont.) · Canary and rollback | Mid-term (AI off): design and debugging |
| 10 | 9 | Lab 9 · SLIs, SLOs and tracing | SLO document |
| 11 | 10 | Lab 10 · Cost attribution and utilisation | **P2 due** (cost and capacity report) |
| 12 | 11 | Lab 11 · Isolation tests and a live upgrade | Isolation test suite |
| 13 | 11 | Lab 12 · Game day | After-action report |
| 14 | 12 | Lab 13 · AI-output gate in CI | **P3 due** |
| 15 | Review | Live platform exercise and oral defence of P3 | Final exam |

## Working with AI in this course

- **Use AI for:** first drafts of manifests, operators' custom resources, Helm values, Terraform modules, dashboard JSON, pipeline DAGs and runbooks; explaining an unfamiliar controller log; summarising upgrade release notes; writing test harnesses for your own labs.
- **Do without AI (drills):** reading a pending pod's events and scheduler messages and diagnosing why it will never schedule; computing a latency/throughput operating point from measurements; designing the quota and borrowing model; the mid-term and the final exercise are AI-off.
- **Verify AI output by:** running policy-as-code checks and a server-side dry run before any apply; diffing generated infrastructure plans and reading every resource that will be destroyed; load-testing generated serving configurations rather than trusting the stated concurrency; checking API versions against the cluster's own discovery output.
- **Where AI still fails here:** collect your own evidence in a log with dates and artifacts. Expect to find invented or deprecated API fields, GPU resource requests written in forms the device plugin ignores (so the pod silently gets no GPU), autoscaling settings that pass review and then thrash under load, and confident explanations of preemption behaviour that your contention test disproves.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (13, each with code, measurements and a short write-up) | 25% |
| Projects P1–P3 | 35% |
| Mid-term (AI off): platform design and cluster debugging | 10% |
| Final: live platform exercise (AI off) + oral defence of P3 | 30% |

**Mastery gate.** You pass when you can, with AI tools off: (1) onboard a new tenant to a working training-and-serving path in under 15 minutes while a classmate watches; (2) given a pending GPU pod and a contended queue, explain in five minutes why it is not running and what change fixes it without harming another tenant; (3) take any production model on your platform and reproduce it from its record within a tolerance you state in advance; (4) present a one-page cost-and-utilisation report with a defensible improvement plan.

## Industry reality

Uber's Michelangelo shows the arc most platforms follow: a system built for predictive models that had to absorb generative AI without being rebuilt ([Uber, May 2024](https://www.uber.com/blog/from-predictive-to-generative-ai/)). The components you build here have public counterparts: Kubeflow and Ray as the open compute layer, Kueue as the batch scheduler ([Kubernetes SIG project](https://kueue.sigs.k8s.io/docs/overview/)), MLflow as the registry, KServe as the serving layer, Feast as the feature store, OpenCost for attribution. In job terms this is the MLOps, ML platform and ML infrastructure engineer market: AI and ML specialists are the third fastest-growing role globally to 2030 ([WEF 2025](https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf)), while the AI Index 2026 records the gap this course addresses — organisational AI use at 88% but agent deployment "in the single digits across nearly all business functions" ([AI Index 2026](https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf)). Platform work is where pilots become production.

**Interview questions from this course**

1. *Three teams share 16 GPUs. Design the scheduling policy.* Strong answer: nominal quotas per team with a shared cohort for borrowing, priority classes, gang admission for distributed jobs, preemption only for workloads that checkpoint, measured job-wait SLOs per queue, and a named rule for who wins at 2 a.m.
2. *A model in production cannot be reproduced. What did the platform fail to record?* Strong answer: immutable dataset snapshot reference, code commit, environment image digest, parameters, hardware and library versions, evaluation run; then explains why GPU non-determinism means the promise is "within tolerance" and how the tolerance is set.
3. *Serving p99 doubled after a deploy with no code change. How do you investigate?* Strong answer: separate queueing from compute using traces, check batching and autoscaling behaviour, replica count and node placement, GPU contention from a co-scheduled job, model artifact or runtime version change; mentions the canary that should have caught it.
4. *How do you attribute GPU cost to teams, and what do you do about 25% utilisation?* Strong answer: labels to cost tooling with explicit shared-cost rules; distinguishes allocated from used; then levers in order of safety: idle culling, right-sizing, bin-packing, queue consolidation, spot for restartable work, and model-side efficiency.
5. *Would you let an agent fix platform incidents automatically?* Strong answer: separates diagnosis from change, requires reversibility and small blast radius for autonomy, routes everything else through pull requests with policy checks, and names the metrics that would justify widening its scope.

## Resources (free first)

- **Platform and SRE practice:** *Site Reliability Engineering* (Beyer, Jones, Petoff, Murphy, 2016), free online — https://sre.google/books/ ; *Team Topologies* (Skelton and Pais, 2019) for platform-team shape; DORA research — https://dora.dev/
- **ML systems:** Sculley et al., "Hidden Technical Debt in Machine Learning Systems" (NeurIPS 2015) — https://papers.nips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html ; Google, "Rules of Machine Learning" — https://developers.google.com/machine-learning/guides/rules-of-ml ; Chip Huyen, *Designing Machine Learning Systems* (O'Reilly, 2022)
- **Scheduling and compute:** Kueue documentation — https://kueue.sigs.k8s.io/docs/ ; Kubeflow — https://www.kubeflow.org/docs/ ; Ray — https://docs.ray.io/en/latest/ ; NVIDIA GPU Operator — https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/index.html
- **Lifecycle services:** MLflow — https://mlflow.org/docs/latest/index.html ; Feast — https://docs.feast.dev/ ; KServe — https://kserve.github.io/website/latest/ ; NVIDIA Triton Inference Server — https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/index.html
- **Observability and cost:** OpenTelemetry — https://opentelemetry.io/docs/ ; Prometheus — https://prometheus.io/docs/ ; NVIDIA DCGM exporter — https://github.com/NVIDIA/dcgm-exporter ; OpenCost — https://www.opencost.io/docs/
- **Documentation practice:** Mitchell et al., "Model Cards for Model Reporting" (FAT* 2019) — https://arxiv.org/abs/1810.03993 ; Gebru et al., "Datasheets for Datasets" (2018) — https://arxiv.org/abs/1803.09010
- **Paid, optional:** managed platform trials (SageMaker, Vertex AI, Databricks) and the CKA/CKAD certifications; no lab requires them.

## Sources

All checked October 2026.

- Uber, "From Predictive to Generative – How Michelangelo Accelerates Uber's AI Journey" (2 May 2024) — https://www.uber.com/blog/from-predictive-to-generative-ai/
- D. Sculley et al., "Hidden Technical Debt in Machine Learning Systems", NeurIPS 2015 — https://papers.nips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html
- Google Cloud / DORA, 2025 DORA report announcement — https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report
- CNCF Annual Cloud Native Survey (20 Jan 2026) — https://www.cncf.io/reports/the-cncf-annual-cloud-native-survey/
- World Economic Forum, *Future of Jobs Report 2025* — https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf
- Stanford HAI, *AI Index Report 2026* — https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf
- Kueue project documentation (Kubernetes SIG Scheduling) — https://kueue.sigs.k8s.io/docs/overview/
- M. Mitchell et al., "Model Cards for Model Reporting" (2019) — https://arxiv.org/abs/1810.03993
- T. Gebru et al., "Datasheets for Datasets" (2018) — https://arxiv.org/abs/1803.09010
- B. Beyer, C. Jones, J. Petoff, N. R. Murphy (eds.), *Site Reliability Engineering* (O'Reilly, 2016) — https://sre.google/books/

_Last reviewed: 2026-10_
