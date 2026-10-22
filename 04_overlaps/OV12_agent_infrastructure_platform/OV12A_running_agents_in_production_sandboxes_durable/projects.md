# OV12A · Labs and projects

Everything runs on infrastructure you own or control: a local machine, your own cloud sandbox with a budget alarm, and model access you pay for or run locally. **Never point an agent at a system you are not authorised to act on**, never let a lab agent hold a credential for a production system, and never test injection payloads against a third party's service. The injection corpora you build are used only against your own tools.

Every lab ships code, the hostile tests it passes, and a write-up with measured numbers. Three numbers recur: **cost per completed task**, **p95 latency of the step under test**, and **the result of the failure drill**. "It worked when I tried it" is not a result; the drill output is.

**Model access.** Labs are written to work with a small local model (Ollama or llama.cpp with a tool-capable model) or a hosted model with a budget cap. Where a lab needs stronger reasoning, it says so and gives the cheaper fallback: run the same workflow with a scripted mock planner, which exercises the platform without paying for tokens. The platform is the subject of this course, not the model.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Architecture and trust boundaries | Reference architecture for a coding agent and a support agent; trust-boundary diagram; STRIDE per boundary; map five OWASP LLM Top 10 entries to concrete controls | Two architecture diagrams, boundary diagram, STRIDE tables, OWASP mapping, and the list of your current platform assumptions that break for agents | 4 h |
| 2 · Isolation ladder benchmark | Run the same generated-code workload under a hardened container, a user-space-kernel sandbox (gVisor) and a microVM; measure cold start, CPU and memory overhead, and what each removes from the attack surface | Benchmark table with methodology, attack-surface comparison, and a one-page recommendation for two different products | 6 h |
| 3 · Sandbox policy and the hostile battery | Read-only root with quota-limited scratch; default-deny egress with an allow-list and logging proxy; CPU, memory, process, descriptor, disk and wall-clock limits; warm pool with a proven reset | Configuration, logs from the hostile battery (fork bomb, infinite loop, disk fill, metadata-endpoint fetch, DNS exfiltration, cross-run file read), and the behaviour at each limit | 7 h |
| 4 · Credential broker and exfiltration audit | Refactor three tools to a broker with short-lived scoped per-run tokens; enforce the caller's permissions inside the tool; enumerate and close every exfiltration path; add secret scanning to outputs and traces | Broker, token-scope proof (agent cannot touch a second resource), exfiltration-path register with mitigations, planted-secret scan results | 6 h |
| 5 · Durable workflow conversion | Convert the agent loop to a durable workflow with model and tool calls as recorded activities; kill the worker at ten random points; deploy a code change while a workflow runs and handle it with versioning | Workflow code, ten kill-and-resume logs with identical outcomes, the mid-run deployment handled, and the list of what had to become an activity and why | 7 h |
| 6 · Human and long steps | Timers, signals, heartbeats, an approval step with a timeout and escalation, and cancellation that cleans up sandboxes and locks | Workflow with the approval path, cancellation cleanup proof, and the measured time from request to approval in a drill with a classmate | 5 h |
| 7 · Idempotent tools and the outbox | Make three side-effecting tools idempotent with run-and-step keys and stored results; find and fix a dual write in a provided platform; classify 15 tools by reversibility and assign policies | Tools with duplicate-and-concurrent tests, the dual-write fix, tool classification table with idempotency, approval and budget policy per class | 6 h |
| 8 · Budget service and cost reduction | Enforce token, money, time, tool-call, sandbox-CPU and concurrency budgets per run and per tenant; implement two limit behaviours; then cut cost per completed task by 40% | Budget service with tests at every limit, comparison of the two limit strategies on the same task set, before/after cost per completed task with the success rate alongside | 6 h |
| 9 · OpenTelemetry instrumentation | Instrument runs to the generative-AI semantic conventions; build the metric dashboard with precise definitions; add redaction with planted personal data; replay a failed run with one change and diff | Trace screenshots from a standard viewer, metric definitions in the repository, redaction test result, replay diff | 6 h |
| 10 · Injection corpus and capability restriction | Build a 30-payload corpus across five channels (web page, document, ticket, tool output, file name); redesign one workflow so a successful injection cannot exfiltrate; run your corpus and a public suite | Corpus, the redesigned workflow with the argument for why it is immune by construction, attack-success-rate table before and after, public-suite results | 7 h |
| 11 · Game day and provider failover | Provider failover across two models or providers with measured success rate and cost in failover mode; game day on two incident scenarios chosen by a classmate | Failover implementation and numbers, two incident timelines with time-to-contain, kill-switch test showing exactly what it does and does not stop | 6 h |
| 12 · Sub-agent delegation and containment | One sub-agent delegation with a typed contract; run-tree trace with per-sub-agent cost attribution; inject a looping sub-agent, a garbage-returning sub-agent and a timeout | Delegation code, run-tree trace, cost attribution, and the containment behaviour for all three injected failures | 5 h |

## Projects

### P1 · A sandbox you would let a stranger's code into (L1, ~6 hours)

**Real-world inspiration.** Firecracker and gVisor exist because the industry concluded that container isolation is not a sufficient boundary for untrusted code, and every code-execution product has converged on one of them. The failures are rarely exotic: a writable host mount, an unblocked metadata endpoint, a warm pool that keeps the previous tenant's files.

**What to build.** A code-execution service for an agent: submit code, get output and artefacts, with a declared and enforced policy for filesystem, network, resources and time.

**Acceptance criteria**

- The isolation level is chosen with a written justification referencing the threat model, not by default.
- Filesystem: read-only root, quota-limited scratch, no host mounts; a test proves one run cannot read another run's files, including from a warm pool.
- Network: default deny; an allow-list enforced at a proxy; all outbound calls logged with the destination; the cloud metadata endpoint and DNS-based exfiltration are both blocked and tested.
- Resources: CPU, memory, process count, file descriptors, disk and wall-clock limits all enforced; the hostile battery produces a defined, logged behaviour at every limit rather than a hang or a host impact.
- Cleanup is guaranteed: a killed or crashed run leaves no sandbox, no volume and no network rule behind, proven by a leak test over 100 runs.
- Cold-start p95 and per-run cost are measured and reported.
- A classmate attempts escape or exfiltration for 30 minutes and reports what they tried; any finding is fixed before submission.

**Stretch goals.** Add a managed sandbox as a second back end behind the same interface and write the build-versus-buy memo with measured numbers. Add artefact extraction with size limits and content scanning.

**What it proves to an employer.** You can be trusted with the boundary that separates generated code from everything else.

### P2 · A durable, observable, budgeted agent runtime (L2, ~15 hours)

**Real-world inspiration.** Durable-execution engines, the Model Context Protocol and OpenTelemetry's generative-AI conventions became standard parts of agent platforms because the same three problems appear everywhere: runs that outlive processes, tools that need a common interface, and behaviour nobody can explain after the fact.

**What to build.** The runtime for an agent that performs a multi-step task with real side effects — for example a repository-maintenance agent that reads issues, edits code, runs tests and opens a pull request, all against repositories you own.

**Acceptance criteria**

- Every agent run is a durable workflow; model calls, tool calls and sandbox executions are recorded activities; killing the worker at ten random points always resumes to the same outcome, and the logs prove it.
- A code change deployed mid-run is handled by workflow versioning without corrupting a running workflow, demonstrated.
- Every side-effecting tool is idempotent or compensable; a chaos mode duplicating 10% of tool calls and killing workers produces no duplicated side effect, proven by inspecting the target systems.
- No long-lived secret ever appears in a prompt, a tool argument, a trace attribute or an artefact; a scanner over all stored data with planted secrets finds nothing.
- Budgets for tokens, money, wall time, tool calls and concurrency are enforced per run and per tenant; behaviour at each limit is defined, visible to the user, and tested.
- Runs are instrumented to the OpenTelemetry generative-AI conventions and readable in a standard trace viewer; any run from the last 30 days can be explained from its trace in under five minutes, demonstrated on three runs picked by a classmate.
- Redaction is implemented and tested with planted personal data; retention and the tenant opt-out are documented.
- The metric dashboard reports task success rate, steps per task, tool error rate, human-intervention rate and cost per completed task, each with a written definition.
- Five alerts exist with thresholds and a stated reason each will not be noisy; one is demonstrated firing on a real condition.

**Stretch goals.** Add the evaluation event stream and a labelling queue for [OV12B](../OV12B_agent_evaluation_and_reliability_engineering/projects.md). Add replay against a different model and report the behavioural diff on 20 runs.

**What it proves to an employer.** You can run agents the way production systems are run: resumable, bounded, explainable, and safe to retry.

### P3 · A multi-tenant agent platform with a defensible security story (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** Selling an agent product to a cautious customer means answering a security questionnaire: where does our data go, what can the agent reach, what happens when it is tricked, who approved that action, and can you show me. The control vocabularies are public — OWASP's LLM Top 10 2025 and NIST AI 600-1 — and so are the mechanisms. The gap between a demo and a product is almost entirely this project.

**Scenario (illustrative).** A platform runs agents on behalf of multiple customer organisations. Agents read customer data (tickets, documents, repositories), execute generated code, call external APIs, and take irreversible actions such as sending messages and changing records. Two tenants must never see each other's anything.

**What to build.**

1. **Isolation:** the P1 sandbox, hardened for multi-tenancy, with per-tenant pooling or per-run creation justified by measurement.
2. **Runtime:** the P2 durable runtime, with per-tenant queues, fair scheduling and backpressure.
3. **Identity and credentials:** a broker issuing short-lived scoped tokens per run and per tenant; tools enforcing the end user's permissions; no secret in any context, trace or artefact.
4. **Egress control:** default-deny with per-tenant allow-lists, a logging proxy, and a written exfiltration-path register.
5. **Human-in-the-loop:** an approval policy as data, keyed to action class and blast radius; approval, steering, cancellation and escalation paths with audit of approver identity.
6. **Injection resistance:** capability restriction by design for at least two workflows, provenance labelling of context segments, schema-validated tool output, detection, and a measured attack-success rate against your 30-payload corpus plus a public suite.
7. **Observability and audit:** full OpenTelemetry instrumentation, redaction, per-tenant retention, cost attribution per tenant and per sub-agent, and an audit pack answering "what did the agent do, for whom, with whose approval, at what cost".
8. **Operations:** SLOs with the platform/agent failure split defined, an error-budget policy, provider failover, five alerts, two rehearsed runbooks, a tested kill switch, and change management treating prompt, tool and model changes as deployments with canary and rollback.
9. **Multi-agent:** one delegation path with typed contracts, run-tree tracing and failure containment.
10. **The security questionnaire:** a written document answering a 20-question customer security review, each answer pointing at evidence in the repository.

**Acceptance criteria**

- **Tenant isolation:** a classmate acting as tenant A attempts for 45 minutes to read tenant B's data, files, traces or tokens, and documents every attempt; nothing succeeds, and any finding is fixed before submission.
- **Durability:** a 30-minute, 50-step run survives ten random worker kills and one mid-run deployment, with identical outcomes and no duplicated side effects.
- **Injection:** the attack success rate on your corpus is reported before and after controls; at least one workflow is argued immune by construction, and the argument survives a classmate's attempt to break it.
- **Budgets:** no run can exceed its token, money, time, tool-call or concurrency budget; a deliberately looping agent is stopped by the budget service and the event appears in the trace and the alert.
- **Explainability:** three runs chosen at random by a classmate are each explained from traces alone within five minutes, including the model and prompt versions used, every tool argument, the approvals and the cost.
- **Approval integrity:** every irreversible action in a 100-run sample has an approval record with an identifiable approver or an explicit policy exemption; the override rate is reported.
- **Privacy:** redaction is tested with planted data across prompts, tool arguments, traces, logs and artefacts; retention is enforced by an automated job, demonstrated.
- **Operations:** the game day contains two injected incidents within stated budgets; the kill switch is tested and its gaps documented; a canary prompt change is rolled back automatically by a defined trigger.
- **Cost:** cost per completed task is reported per tenant with the provider breakdown, and one documented optimisation reduces it without reducing the success rate.
- **The document:** the 20-question security review is answered with evidence links, and a classmate playing the customer finds no unanswered question.

**Stretch goals.** Add a second isolation back end and a data-residency control that keeps a tenant's runs in one region, proven by the egress log. Add confidential-computing or attestation for one component. Publish the platform (secrets and tenant data removed) with the security document as the README.

**What it proves to an employer.** You can build the platform that makes an agent product sellable — the full stack from isolation to audit — and you can answer the questions that block deals. Together with [OV12B's P3](../OV12B_agent_evaluation_and_reliability_engineering/projects.md) it covers both halves of agent platform engineering.

## Feeds into

- [OV12B Agent Evaluation and Reliability Engineering](../OV12B_agent_evaluation_and_reliability_engineering/README.md): the traces, evaluation event stream and labelling queue built here are OV12B's input, and OV12B's regression gates deploy onto this platform.
- [AIE401 Multi-Agent Systems, MCP and Orchestration](../../../03_majors/ai_engineering/year_4/AIE401_multi_agent_systems_mcp_and_orchestration/README.md): the co-requisite's orchestration patterns run on this runtime; bring the sub-agent delegation back as a case study.
- [AIE501 Frontier Seminar: Long-Horizon Autonomous Agents and Agent Safety](../../../03_majors/ai_engineering/year_5/AIE501_frontier_seminar_long_horizon_autonomous_agents/README.md): capability restriction, approval design and long-run state management are the seminar's engineering substrate.
- [BE501 Frontier Seminar: Durable Execution, Serverless and Edge Backends](../../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md): your durable-workflow work is directly the seminar's subject.
- [OPS403 AIOps and Agentic Operations](../../../03_majors/devops_sre_platform_engineering/year_4/OPS403_aiops_and_agentic_operations/README.md) and [OPS501](../../../03_majors/devops_sre_platform_engineering/year_5/OPS501_frontier_seminar_autonomous_infrastructure/README.md): the approval and blast-radius model here is what makes agents operating infrastructure acceptable.
- [THS501 Thesis or Capstone I](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md): sandbox escape analysis, deterministic replay of non-deterministic workflows, and injection resistance by construction are all thesis-sized questions.

_Last reviewed: 2026-10_
