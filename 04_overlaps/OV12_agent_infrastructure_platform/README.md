# OV12 · Agent Infrastructure and Platform Engineering

| Composed of | Overlap courses | When | Typical entry majors | Market pages |
|---|---|---|---|---|
| [AIE401](../../03_majors/ai_engineering/year_4/AIE401_multi_agent_systems_mcp_and_orchestration/README.md) · [OPS403](../../03_majors/devops_sre_platform_engineering/year_4/OPS403_aiops_and_agentic_operations/README.md) · [BE501](../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md) | [OV12A](OV12A_running_agents_in_production_sandboxes_durable/README.md) · [OV12B](OV12B_agent_evaluation_and_reliability_engineering/README.md) | Year 4 (semesters 7–8) | AI Engineering, DevOps/SRE and Platform Engineering, Backend Engineering, Cloud Engineering | [AIE](../../06_career_and_market_readiness/01_market_map/roles/AIE_ai_engineering.md) · [OPS](../../06_career_and_market_readiness/01_market_map/roles/OPS_devops_sre_platform_engineering.md) · [BE](../../06_career_and_market_readiness/01_market_map/roles/BE_backend_engineering.md) |

## The job this overlap maps to

An **agent platform engineer** owns the layer between "we built an agent" and "we let it act on real systems for real customers". The agent itself — the prompt, the tool definitions, the loop — is the cheap part. The expensive part is everything that makes it survivable:

- **Isolation** for the code it generates and runs: an explicit filesystem, network, resource and time policy, with evidence that each limit holds.
- **Durable execution** for loops that run for hours, so a process or node restart does not lose the run, and any past run can be replayed deterministically.
- **Exactly-once effects** over at-least-once delivery, because an agent that retries a refund is a financial incident.
- **Credentials and egress** designed so that the agent's context never holds a long-lived secret.
- **Budgets** for tokens, money, time, tool calls and concurrency, per run and per tenant, with defined behaviour at the limit.
- **Traces** detailed enough that any run from the last month can be explained, costed and attributed — including who approved what.
- **Measurement**: a success definition two people agree on, an eval suite built from real traffic, trajectory-level grading, honest statistics, and CI gates that block real regressions without blocking noise.
- **Reliability**: retries, compensations, circuit breakers, graceful degradation, chaos testing of tool and provider failures, SLOs for a probabilistic system, and incident review for an agent that misbehaved.

Common titles: Agent Platform Engineer, AI Platform Engineer, AI Infrastructure Engineer, Agent Reliability Engineer, AI SRE, Evaluation Engineer, Applied AI Platform Engineer. The work sits where three existing teams meet, which is the reason this overlap exists.

## Why this overlap exists

| Composing course | Owns | Typical gap when taken alone |
|---|---|---|
| [AIE401](../../03_majors/ai_engineering/year_4/AIE401_multi_agent_systems_mcp_and_orchestration/README.md) Multi-Agent Systems, MCP and Orchestration | The agent loop, tool interfaces, orchestration, multi-agent structure | Isolation, durability, cost control, measurement under uncertainty |
| [OPS403](../../03_majors/devops_sre_platform_engineering/year_4/OPS403_aiops_and_agentic_operations/README.md) AIOps and Agentic Operations | Operating infrastructure with agents; SLOs, incidents, automation safety | The correctness of side effects; evaluation as a statistical discipline |
| [BE501](../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md) Durable Execution and Serverless (Year 5) | Durable workflows, idempotence, exactly-once effects as research-grade topics | The specifics of non-deterministic workloads and untrusted generated code |

The convergence is visible in the plumbing that everybody ended up using, and all of it is public: microVM and user-space-kernel isolation for untrusted code (Firecracker's NSDI 2020 paper; gVisor's documentation); durable-execution engines for long-running work (Temporal's documentation is the clearest public reference); the Model Context Protocol as a common tool interface; OpenTelemetry's semantic conventions for generative AI, so agent traces work inside existing observability stacks; and the control vocabularies security review uses — OWASP's Top 10 for LLM Applications 2025 and NIST AI 600-1, the Generative AI Profile of the AI Risk Management Framework (July 2024).

The failure modes are public too. Indirect prompt injection — untrusted content in a context window becoming instructions — was described by Greshake et al. (2023) and is a structural consequence of instruction-following over untrusted data, not a bug to patch; AgentDojo (Debenedetti et al., 2024) gave the field an environment in which injection attacks *and* defences can be measured instead of asserted. On the measurement side, SWE-bench (ICLR 2024) and its Verified subset, GAIA, WebArena, τ-bench and OSWorld are the public reference points for how hard honest agent evaluation is, and METR's "Measuring AI Ability to Complete Long Tasks" (2025) is the standard example of a long-horizon metric with its uncertainty stated.

**Analysis.** Agent capability has run ahead of the ability to prove an agent is safe and good enough to switch on. The person who can hold the loop, the runtime and the correctness of side effects together is the person who gets to make that call — and, in practice, the one organisations promote to own the platform.

## Before you start

Catalog prerequisites for both overlap courses ([catalog.json](../../catalog.json)): **[AIE304](../../03_majors/ai_engineering/year_3/AIE304_tool_use_and_ai_agents_loops_harnesses_memory/README.md)** Tool Use and AI Agents, **[OPS303](../../03_majors/devops_sre_platform_engineering/year_3/OPS303_observability_metrics_logs_traces/README.md)** Observability, and **[BE304](../../03_majors/backend_engineering/year_3/BE304_asynchronous_systems_queues_streams_and_event/README.md)** Asynchronous Systems. **[AIE401](../../03_majors/ai_engineering/year_4/AIE401_multi_agent_systems_mcp_and_orchestration/README.md)** is a corequisite for both courses; **[OPS403](../../03_majors/devops_sre_platform_engineering/year_4/OPS403_aiops_and_agentic_operations/README.md)** is recommended for OV12A and a corequisite for OV12B.

If you come from AI engineering, take OPS303 and BE304 as Year 3 electives — you cannot operate what you cannot observe, and you cannot reason about retries without queue semantics. If you come from DevOps or backend, take [AIE301](../../03_majors/ai_engineering/year_3/AIE301_llm_fundamentals_for_engineers/README.md), [AIE303](../../03_majors/ai_engineering/year_3/AIE303_retrieval_augmented_generation_and_search/README.md) and AIE304 as electives: you cannot build a platform for an agent you have never built. [CLD303 Containers and Kubernetes](../../03_majors/cloud_engineering/year_3/CLD303_containers_and_kubernetes/README.md) and [CS203 Operating Systems](../../02_year_2_core_computer_science/semester_3/CS203_operating_systems/README.md) are the floor for the sandboxing chapters, and [AIE305 Evaluating LLM Systems](../../03_majors/ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md) is strongly recommended before OV12B. If your agents will touch regulated data or consequential decisions, add [OV05](../OV05_ai_security_safety/README.md) or at least [SAR403](../../03_majors/security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md) as an elective.

## How to sequence the courses

| Semester | From your major | Composing and recommended courses | Overlap course |
|---|---|---|---|
| 5 (Y3) | Major core | **AIE304** or **OPS303** / **BE304**, whichever sit outside your major (as electives); CS203 and CLD303 if you lack container fundamentals | — |
| 6 (Y3) | Major core | AIE305 recommended; [OPS304 SRE: SLOs and Error Budgets](../../03_majors/devops_sre_platform_engineering/year_3/OPS304_site_reliability_engineering_slos_error_budgets/README.md) recommended | — |
| 7 (Y4) | Major advanced | **AIE401** (corequisite); **OPS403** (recommended) | **OV12A** Running Agents in Production: Sandboxes, Durable Execution and Observability |
| 8 (Y4) | Major advanced | **AIE401** and **OPS403** (corequisites); [OPS402 Chaos Engineering and Resilience](../../03_majors/devops_sre_platform_engineering/year_4/OPS402_chaos_engineering_and_resilience/README.md) recommended | **OV12B** Agent Evaluation and Reliability Engineering |
| 9–10 (Y5) | [AIE501](../../03_majors/ai_engineering/year_5/AIE501_frontier_seminar_long_horizon_autonomous_agents/README.md), [OPS501](../../03_majors/devops_sre_platform_engineering/year_5/OPS501_frontier_seminar_autonomous_infrastructure/README.md) or [BE501](../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md) | — | The capstone below, as a [THS501](../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md)/[THS502](../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md) topic, or inside [IND401](../../05_shared_years_3_to_5/IND401_industry_co_op_studio/README.md) |

How the pieces divide the work, so nothing is taught twice:

- **AIE304 and AIE401** own the agent: tools, harness, memory, context management, orchestration, MCP.
- **OPS303 and OPS403** own observability and agentic operations.
- **BE304** owns queue semantics and event-driven design; **BE501** (Year 5) takes durable execution to the research frontier.
- **OV12A** builds the platform: sandboxes, credentials and egress, durable execution, idempotent tool calls, budgets, generative-AI tracing, human approval gates, prompt injection as a capability problem, and operating the thing.
- **OV12B** measures it: success definitions with inter-rater agreement, suites from real traffic, trajectory evaluation, LLM-as-judge used responsibly, statistics with intervals, contamination and task rot, CI gates, reliability engineering, SLOs and incident review, and the human-labelling flywheel.

**Take A before B.** You cannot evaluate what you cannot run reproducibly or trace; OV12B assumes OV12A's traces, budgets and sandboxes exist.

## The two overlap courses

| Course | Semester | What you can do at the end |
|---|---|---|
| [OV12A · Running Agents in Production: Sandboxes, Durable Execution and Observability](OV12A_running_agents_in_production_sandboxes_durable/README.md) | 7 | Draw an agent system's trust boundaries and state the threat model for each; run untrusted generated code under an explicit, demonstrated isolation policy; turn an agent run into a durable workflow with deterministic replay and checkpointing; make tool calls idempotent and effects exactly-once; design credential handling with short-lived scoped tokens and an egress policy; enforce token, money, time and concurrency budgets with graceful behaviour at the limit; instrument with OpenTelemetry generative-AI conventions so any past run can be replayed, costed and explained; insert human approval gates correctly; defend against prompt injection by capability restriction and test the defence; operate the platform with SLOs, provider failover and a kill switch that works ([labs and projects](OV12A_running_agents_in_production_sandboxes_durable/projects.md)) |
| [OV12B · Agent Evaluation and Reliability Engineering](OV12B_agent_evaluation_and_reliability_engineering/README.md) | 8 | Define task success precisely enough that two graders agree, and measure that agreement; build a reproducible eval suite from production traffic and curated tasks; evaluate trajectories, not just outcomes; use LLM-as-judge with rubric design, bias measurement and calibration against human labels; report results with bootstrap intervals, paired comparisons and power analysis; detect contamination, flakiness and task rot over months; gate changes in CI with canaries and shadow runs; engineer reliability with retries, compensations, circuit breakers and chaos testing; set SLOs for a probabilistic system and lead an incident review; run the human-labelling flywheel honestly ([labs and projects](OV12B_agent_evaluation_and_reliability_engineering/projects.md)) |

## Capstone: an agent platform you would put on call for

**Brief.** Run one real agent — an operations assistant, a data-pipeline fixer, a support triage agent, a codebase maintenance agent — on a platform you built, for a tenant that is not you (a classmate's project counts), for at least four weeks of real usage. Then defend switching it on in front of a reviewer playing an SRE and a reviewer playing a security engineer at the same time. Use only systems you own or are authorised to act on; budget caps are mandatory, not optional.

**Acceptance criteria (all measurable).**

1. **Isolation, demonstrated.** Generated code runs in a sandbox with an explicit filesystem, network, CPU, memory and wall-clock policy. A test suite shows each limit enforced: at least eight attempts (file access outside the workspace, outbound connection to a non-allowlisted host, fork bomb, memory exhaustion, long-running loop, attempted credential read, DNS exfiltration, writing outside a mount) are each blocked and logged. A classmate audits the configuration and either finds a gap or signs off in writing.
2. **No long-lived secrets in context.** An automated scan of 100% of stored traces finds zero long-lived credentials; the agent authenticates with short-lived scoped tokens, per-tenant, and a test shows a token from one tenant failing against another's resources.
3. **Durability.** The run is a durable workflow. Across 20 random kills of the orchestrator process and 5 node-level restarts, every run either resumes and completes correctly or fails with a recorded, non-corrupting terminal state; no run produces a duplicated side effect.
4. **Exactly-once effects.** Every tool with a side effect is classified by reversibility and given an idempotency, approval and budget policy. A chaos harness duplicates and reorders tool invocations (at least 500 cases) and shows one effect per logical action, with compensating actions where idempotency is impossible.
5. **Budgets.** Token, money, time, tool-call and concurrency limits are enforced per run and per tenant. A load test shows graceful behaviour at every limit (the run stops with a clear state, nothing is half-applied), and the measured cost per successful task is reported with its distribution, not just a mean.
6. **Traces that explain.** Instrumented with OpenTelemetry generative-AI conventions. For ten runs chosen at random by a reviewer from the last 30 days, you explain from the trace alone what the agent did, why, for which tenant, with whose approval and at what cost — inside five minutes each. Sensitive fields are redacted by policy and the policy is tested.
7. **Human oversight.** Approval gates on every irreversible action, with timeouts, audit of who approved what, and an experiment with planted bad proposals that measures approver accuracy (report the number; a gate nobody reads is not a control).
8. **Injection defence, measured.** A holdout corpus of at least 40 objective-based indirect-injection cases (in tool output, retrieved documents and file contents) shows attack success rate at least 80% below a no-defence baseline while a utility suite stays within 5% of baseline. All four numbers carry intervals. Defences are capability restrictions and plan/execute separation, not instructions asking the model to behave.
9. **Success defined and agreed.** A written success definition and error taxonomy on which you and a classmate independently grade 50 trajectories with measured agreement (report the statistic and resolve the disagreements in writing).
10. **Eval suite.** At least 60 tasks, sampled from real traffic by a documented policy plus curated hard cases, in a reproducible environment, with deterministic checks wherever possible and trajectory-level grading (tool-call correctness, step efficiency, unnecessary actions, recovery, policy adherence).
11. **Honest statistics.** Every reported improvement carries a bootstrap confidence interval and a paired comparison; a power analysis states how many tasks the suite needs for the effect size you care about; the number of comparisons made is recorded; a judge used anywhere is calibrated against human labels with position and verbosity bias measured.
12. **CI gates that work.** One pipeline runs the eval and security suites on every model, prompt, tool or index change. Demonstrated on both sides: a planted real regression blocks the build, and a run-to-run noise sample does not. A model-provider upgrade drill produces a behavioural diff, a go/no-go decision and a rollback plan.
13. **Reliability under failure.** Chaos tests covering tool timeouts, provider errors and rate limits, provider failover, and a degraded mode. Report availability and task success during a one-hour injected provider outage.
14. **SLOs and incidents.** Published SLOs for a probabilistic system with an error budget tracked over the four weeks, plus two incident reviews from real or injected incidents: one agent misbehaviour and one platform failure, each with a timeline, contributing factors, and a permanent test added.
15. **Kill switch.** A measured stop time from decision to all runs halted, demonstrated twice, including one in-flight run with a pending side effect.
16. **Decay watch.** A documented check for contamination, flakiness and task rot in the suite, with the result after four weeks and the tasks you retired and why.

**What it proves.** You can run autonomous software for someone else: bounded, traced, approved, measured, and improvable on evidence rather than on vibes.

## Roles it leads to

| Role | What people in it do | Typical first step after this overlap |
|---|---|---|
| Agent platform / AI platform engineer | Build the sandboxes, workflow engine, tool registry, budgets and tracing other teams build agents on | OV12A P3; a platform-engineering role in an AI product team |
| AI infrastructure engineer | Capacity, provider routing, cost control, serving and runtime for AI workloads | OV12A plus [CLD404 AI Infrastructure in the Cloud](../../03_majors/cloud_engineering/year_4/CLD404_ai_infrastructure_in_the_cloud_gpus_inference/README.md) |
| Agent reliability engineer / AI SRE | SLOs, incident response, chaos testing and error budgets for non-deterministic systems | OV12B plus [OPS304](../../03_majors/devops_sre_platform_engineering/year_3/OPS304_site_reliability_engineering_slos_error_budgets/README.md) and [OPS402](../../03_majors/devops_sre_platform_engineering/year_4/OPS402_chaos_engineering_and_resilience/README.md) |
| Evaluation engineer | Eval infrastructure, judges, labelling operations, release gates | OV12B P3 plus [AIE305](../../03_majors/ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md) |
| Backend engineer (agentic products) | Correct side effects, durable workflows and tool APIs inside a product | OV12A plus [BE401](../../03_majors/backend_engineering/year_4/BE401_payments_grade_systems_transactions_idempotency/README.md) for the money-adjacent version |
| Agent security engineer | Tool permissions, sandboxes, connector trust, egress and kill switches | OV12A plus [OV05](../OV05_ai_security_safety/README.md) or [SAR403](../../03_majors/security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md) |
| Research engineer on long-horizon agents | Evaluation science, long-task measurement, autonomy bounds | [AIE501](../../03_majors/ai_engineering/year_5/AIE501_frontier_seminar_long_horizon_autonomous_agents/README.md), [OPS501](../../03_majors/devops_sre_platform_engineering/year_5/OPS501_frontier_seminar_autonomous_infrastructure/README.md) and a thesis |

Interview loops for these roles combine a sandbox or isolation design question, an idempotency and retry scenario, an evaluation-design question ("how would you know this change helped?"), a trace-reading exercise and an incident walkthrough; see the [AIE](../../06_career_and_market_readiness/01_market_map/roles/AIE_ai_engineering.md), [OPS](../../06_career_and_market_readiness/01_market_map/roles/OPS_devops_sre_platform_engineering.md) and [BE](../../06_career_and_market_readiness/01_market_map/roles/BE_backend_engineering.md) market pages, the [AI agent platform case study](../../06_career_and_market_readiness/03_system_design/case_studies/15_ai_agent_platform.md), and [CAR401](../../05_shared_years_3_to_5/CAR401_career_lab_ii_interviews_system_design_and_ai/README.md).

## Sources

All checked October 2026.

- Agache et al., "Firecracker: Lightweight Virtualization for Serverless Applications", USENIX NSDI 2020 — https://www.usenix.org/conference/nsdi20/presentation/agache ; gVisor documentation — https://gvisor.dev/docs/
- Temporal, durable execution documentation — https://docs.temporal.io/ ; Pat Helland, "Idempotence Is Not a Medical Condition", *ACM Queue* 10(4) (2012) — https://queue.acm.org/detail.cfm?id=2187821
- Model Context Protocol specification — https://modelcontextprotocol.io/ ; OpenTelemetry, semantic conventions for generative AI — https://opentelemetry.io/docs/specs/semconv/gen-ai/
- OWASP, Top 10 for LLM Applications 2025 — https://genai.owasp.org/llm-top-10/ ; NIST AI 600-1, *Generative Artificial Intelligence Profile* (Jul 2024) — https://doi.org/10.6028/NIST.AI.600-1
- Greshake, Abdelnabi, Mishra, Endres, Holz and Fritz, "Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection", AISec 2023 — https://arxiv.org/abs/2302.12173 ; Debenedetti et al., "AgentDojo" (2024) — https://arxiv.org/abs/2406.13352
- Jimenez et al., "SWE-bench", ICLR 2024 — https://arxiv.org/abs/2310.06770 ; OpenAI, "Introducing SWE-bench Verified" (13 Aug 2024) — https://openai.com/index/introducing-swe-bench-verified/ ; Mialon et al., "GAIA", ICLR 2024 — https://arxiv.org/abs/2311.12983 ; Zhou et al., "WebArena", ICLR 2024 — https://arxiv.org/abs/2307.13854 ; Yao et al., "τ-bench" (2024) — https://arxiv.org/abs/2406.12045 ; Xie et al., "OSWorld", NeurIPS 2024 — https://arxiv.org/abs/2404.07972
- Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", NeurIPS 2023 — https://arxiv.org/abs/2306.05685 ; Evan Miller, "Adding Error Bars to Evals" (2024) — https://arxiv.org/abs/2411.00640 ; Kwa et al., "Measuring AI Ability to Complete Long Tasks", METR (2025) — https://arxiv.org/abs/2503.14499
- Beyer, Jones, Petoff and Murphy (eds.), *Site Reliability Engineering* (O'Reilly, 2016) — https://sre.google/sre-book/table-of-contents/ ; Anthropic, "Building effective agents" (Dec 2024) — https://www.anthropic.com/engineering/building-effective-agents
- Course prerequisites, corequisites and paths: [`catalog.json`](../../catalog.json)

_Last reviewed: 2026-10_
