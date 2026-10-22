# OV12A · Running Agents in Production: Sandboxes, Durable Execution and Observability

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 7 | 4 (≈ 120 hours) | L3 → L4 | [AIE304](../../../03_majors/ai_engineering/year_3/AIE304_tool_use_and_ai_agents_loops_harnesses_memory/README.md), [OPS303](../../../03_majors/devops_sre_platform_engineering/year_3/OPS303_observability_metrics_logs_traces/README.md), [BE304](../../../03_majors/backend_engineering/year_3/BE304_asynchronous_systems_queues_streams_and_event/README.md); corequisite [AIE401](../../../03_majors/ai_engineering/year_4/AIE401_multi_agent_systems_mcp_and_orchestration/README.md); recommended [OPS403](../../../03_majors/devops_sre_platform_engineering/year_4/OPS403_aiops_and_agentic_operations/README.md) | [OV12B](../OV12B_agent_evaluation_and_reliability_engineering/README.md), [AIE501](../../../03_majors/ai_engineering/year_5/AIE501_frontier_seminar_long_horizon_autonomous_agents/README.md), [BE501](../../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md), [OPS501](../../../03_majors/devops_sre_platform_engineering/year_5/OPS501_frontier_seminar_autonomous_infrastructure/README.md), [THS501](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) |

The first of the two courses in the **[OV12 Agent Infrastructure and Platform Engineering](../README.md)** overlap, built on [AIE401](../../../03_majors/ai_engineering/year_4/AIE401_multi_agent_systems_mcp_and_orchestration/README.md) × [OPS403](../../../03_majors/devops_sre_platform_engineering/year_4/OPS403_aiops_and_agentic_operations/README.md) × [BE501](../../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md). OV12A builds the platform an agent runs on: isolation for the code it executes, durable execution for loops that run for hours, credentials it cannot leak, budgets it cannot blow through, and traces that make its behaviour explainable after the fact. [OV12B](../OV12B_agent_evaluation_and_reliability_engineering/README.md) then measures whether the agent is any good and keeps it good as models change. Take A before B: you cannot evaluate what you cannot run reproducibly or trace.

**What it assumes from each parent major**

- From **[AI engineering](../../../03_majors/ai_engineering/README.md)**: [AIE304](../../../03_majors/ai_engineering/year_3/AIE304_tool_use_and_ai_agents_loops_harnesses_memory/README.md) for the agent loop itself — tool definitions, harnesses, memory, context management — and [AIE401](../../../03_majors/ai_engineering/year_4/AIE401_multi_agent_systems_mcp_and_orchestration/README.md) (co-requisite) for multi-agent orchestration and the Model Context Protocol. OV12A does not teach prompting or agent design; it assumes you have a working agent and asks how it survives contact with production.
- From **[DevOps, SRE and platform engineering](../../../03_majors/devops_sre_platform_engineering/README.md)**: [OPS303](../../../03_majors/devops_sre_platform_engineering/year_3/OPS303_observability_metrics_logs_traces/README.md) for metrics, logs, traces and OpenTelemetry, which this course extends to non-deterministic workloads, and [OPS403](../../../03_majors/devops_sre_platform_engineering/year_4/OPS403_aiops_and_agentic_operations/README.md) (recommended) for agents operating infrastructure rather than being operated.
- From **[backend engineering](../../../03_majors/backend_engineering/README.md)**: [BE304](../../../03_majors/backend_engineering/year_3/BE304_asynchronous_systems_queues_streams_and_event/README.md) for queues, streams, at-least-once delivery and idempotency. An agent run is a long-lived, failure-prone distributed workflow with side effects; everything BE304 says about exactly-once effects applies, with a non-deterministic planner in the middle.

## Why this course matters now

Agents moved from demonstrations to production between 2024 and 2026, and the hard parts turned out to be infrastructure rather than prompting. A coding agent runs arbitrary generated code, which means a sandbox with a real isolation boundary: Firecracker microVMs and gVisor exist precisely because container isolation was judged insufficient for untrusted code ([Agache et al., NSDI 2020](https://www.usenix.org/conference/nsdi20/presentation/agache); [gVisor](https://gvisor.dev/docs/)). An agent that works for two hours across dozens of tool calls cannot lose its state when a pod restarts, which is why durable-execution engines became standard plumbing ([Temporal documentation](https://docs.temporal.io/)). An agent that reads a web page, a ticket or a log file can be instructed by that content, which is the indirect prompt-injection problem documented by Greshake and colleagues in 2023 ([AISec](https://arxiv.org/abs/2302.12173)) and catalogued as the first entry in the OWASP Top 10 for LLM Applications 2025 ([OWASP](https://genai.owasp.org/llm-top-10/)). Interoperability standardised fast: the Model Context Protocol gave tools a common interface ([specification](https://modelcontextprotocol.io/)), and OpenTelemetry added generative-AI semantic conventions so that agent traces can be read with ordinary observability tooling ([OpenTelemetry](https://opentelemetry.io/docs/specs/semconv/gen-ai/)).

AI writes much of an agent platform's code, and it is genuinely good at tool handlers, trace instrumentation and workflow scaffolding. What it does not do is decide the trust boundary. Whether the sandbox may reach the internet, which credential the agent ever holds, what a replay of a non-deterministic workflow is allowed to re-execute, how much money one run can spend, and what an agent must ask a human before doing — those are engineering judgements with consequences, and the platform engineer who makes them well is the reason an agent product can be sold to a regulated customer.

## Learning outcomes

By the end you can:

1. **Draw** the trust boundaries of an agent system — model provider, harness, tool server, sandbox, data stores, human — and **state** the threat model for each.
2. **Run** untrusted generated code in an isolated sandbox with an explicit filesystem, network, resource and time policy, and **demonstrate** that each limit holds.
3. **Build** an agent run as a durable workflow that survives process and node restarts, with deterministic replay, checkpointing and resumable long-running steps.
4. **Make** tool calls idempotent and side effects exactly-once-in-effect over at-least-once delivery, with compensating actions where that is impossible.
5. **Design** credential handling so that the agent's context never holds a long-lived secret: scoped, short-lived tokens, per-tenant isolation, and an egress policy.
6. **Enforce** budgets: tokens, money, time, tool-call count, concurrency and rate limits per run, per tenant and per tool, with graceful behaviour at the limit.
7. **Instrument** an agent with OpenTelemetry generative-AI conventions so that any past run can be replayed, costed and explained, including prompts, tool arguments and decisions, with sensitive data handled lawfully.
8. **Insert** humans correctly: approval gates, confirmation semantics, timeouts on human steps, and audit of who approved what.
9. **Defend** against prompt injection through tool output and data, using capability restriction rather than persuasion, and **test** those defences.
10. **Operate** the platform: SLOs for a non-deterministic system, provider failover, capacity planning, incident response for agent misbehaviour, and a kill switch that works.

## Chapters and lessons

### Chapter 1 · The anatomy of an agent platform (week 1)

| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Components | Harness, model provider, tool servers, sandbox, state store, queue, scheduler, observability, human-approval service, budget service; which of these you build and which you buy | Draw the reference architecture for a coding agent and for a customer-support agent; mark the differences |
| 1.2 Trust boundaries | Where untrusted text enters, where untrusted code executes, where credentials live, which component can be made to act on an attacker's behalf | Produce the trust-boundary diagram and a STRIDE table per boundary |
| 1.3 What is different from a normal service | Non-determinism, unbounded runtime, cost per request measured in cents not microseconds, output that cannot be fully validated, and side effects in the real world | List the assumptions of your existing service platform that break here |
| 1.4 Reading the field | Anthropic's "Building effective agents" on workflow-versus-agent design; the Model Context Protocol specification; OWASP Top 10 for LLM Applications 2025; NIST AI 600-1 generative-AI profile | Map five OWASP entries to concrete controls in your architecture |

**Check your understanding:** Which component in your design can be persuaded by data it reads? Why is "unbounded runtime" a platform problem rather than an agent problem? What in your architecture would you remove if the agent needed no internet access?

### Chapter 2 · Sandboxing untrusted execution (weeks 2–3)

| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 The isolation ladder | Process with `seccomp` and user namespaces, container, gVisor (user-space kernel), Kata and Firecracker microVMs, full VM, WebAssembly with WASI; start-up time, overhead and the attack surface each removes | Benchmark cold start and CPU overhead across three options on the same workload |
| 2.2 Filesystem policy | Read-only root, writable scratch with quota, no host mounts, per-run ephemeral volumes, artefact extraction without handing over a host path | Build the per-run workspace; prove the agent cannot read another run's files |
| 2.3 Network policy | Default-deny egress, explicit allow-lists, DNS control, blocking cloud metadata endpoints, proxying and logging all outbound calls, why "just block private ranges" is not enough | Implement an egress proxy; prove the allow-list holds and every call is logged |
| 2.4 Resource and time limits | CPU, memory, process count, file descriptors, disk, wall-clock timeouts; what happens at the limit; the fork-bomb and the infinite-loop tests | Set limits; run the hostile test battery; report the behaviour at each limit |
| 2.5 Multi-tenancy | Per-tenant isolation, noisy neighbours, pooling versus per-run creation, warm pools and their leakage risk, cleanup guarantees | Build a warm pool with a proven reset; show no state leaks between tenants |
| 2.6 Managed options | Code-execution sandboxes as a service and managed compute platforms; the build-versus-buy decision on isolation strength, latency, cost and data residency | Compare one managed sandbox and your own on the same five tests; write the decision memo |

**Check your understanding:** What exactly does gVisor remove from the attack surface that a container does not? Why is a warm pool a security decision and not only a latency one? Which of your limits would a long-running data-processing task legitimately hit, and what should happen then?

### Chapter 3 · Credentials and the egress problem (week 4)

| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 The rule | No long-lived secret in the model's context, ever; the agent asks a broker, the broker acts; why a secret in a prompt is a secret in a log, a trace and a provider's systems | Refactor one tool to use a broker; show no secret appears in any trace or log |
| 3.2 Short-lived, scoped tokens | Token exchange, audience and scope restriction, per-run identity, OAuth for tool access, workload identity to cloud resources, MCP authorisation | Issue a per-run token scoped to one resource; prove the agent cannot touch a second |
| 3.3 The confused deputy | An agent acting with its own privileges on a user's request; acting on behalf of a user instead; per-user permission checks inside the tool, not in the prompt | Build a tool that enforces the caller's permissions; defeat a prompt that asks it not to |
| 3.4 Data exfiltration paths | Egress as the exfiltration channel: URLs the agent can fetch, images it can render, webhooks, DNS, "helpful" summaries sent to a third party; the combination of private data, untrusted content and external communication as the dangerous one | Enumerate every exfiltration path in your platform and close or monitor each |
| 3.5 Secrets hygiene in artefacts | Agent-written code committing a key, logs capturing a token, traces capturing a payload; redaction and detection | Add secret scanning to agent outputs and traces; test it with planted samples |

**Check your understanding:** Why is "the agent has a read-only API key" still a problem? What is the confused deputy in your own design? Which egress path would you keep even though it is an exfiltration channel, and what compensates for it?

### Chapter 4 · Durable execution (weeks 5–6)

| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 The problem | A run lasting hours across dozens of tool calls, a deploy mid-run, an out-of-memory kill, a provider timeout; why retrying from the start is both expensive and unsafe | Measure the cost of a restarted run in your current design |
| 4.2 Event sourcing and replay | The workflow history as the source of truth, deterministic replay, what must be a recorded activity rather than inline code (clocks, randomness, network, model calls) | Convert your agent loop to a durable workflow; kill the worker mid-run and resume |
| 4.3 Determinism rules | Why replay breaks on a code change, versioning and patching running workflows, the non-determinism of the model itself recorded as an activity result | Deploy a code change while a workflow is running; handle it without corrupting the run |
| 4.4 Long and human steps | Timers, signals, waiting days for a human, heartbeats for long activities, cancellation and cleanup | Implement a workflow that waits for approval with a timeout and an escalation path |
| 4.5 The engines | Temporal, Restate, DBOS, AWS Step Functions, and a hand-rolled queue-plus-state-machine; event sourcing from BE304; choosing by operational cost and language support | Implement the same workflow two ways; compare code size, failure behaviour and operational burden |
| 4.6 State and context | Where conversation state, memory and artefacts live; checkpointing a large context; compaction as a workflow step; resuming a compacted run faithfully | Checkpoint and resume a run with a compacted context; measure the behavioural difference |

**Check your understanding:** Why must a model call be an activity rather than inline code? What happens to a running workflow when you rename a function, and how do you avoid finding out in production? Which part of your agent state is too large for the workflow history, and where does it go instead?

### Chapter 5 · Tool calls with side effects (week 7)

| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Idempotency for tools | Idempotency keys derived from the run and step, request fingerprinting, stored results, concurrent duplicate handling; Helland's "Idempotence Is Not a Medical Condition" | Make three side-effecting tools idempotent; prove with a duplicate-and-concurrent test |
| 5.2 Exactly-once in effect | At-least-once delivery plus idempotent receivers; the dual-write problem between the workflow and an external system; the outbox pattern | Find and fix the dual write in a provided agent platform |
| 5.3 When you cannot be idempotent | Sending an email, posting to a channel, charging a card; compensating actions, confirmation-before-action, and the "ask a human" fallback | Classify 15 tools into idempotent, compensable and irreversible; assign a policy to each class |
| 5.4 Tool contracts | Schemas, validation, typed errors the model can act on, timeouts, retries with backoff and jitter, partial results, pagination, output size limits | Rewrite a tool's contract so that a retry is always safe and errors are actionable |
| 5.5 Tool-call concurrency | Parallel tool calls, ordering constraints, shared-resource contention, deadlocks between agents, per-tool rate limits | Run parallel tool calls against one resource; find and fix the race |

**Check your understanding:** Which of your tools is irreversible, and what protects it? Why does a retry on a non-idempotent tool sometimes look like a model hallucination in the trace? What does an "actionable error" look like to a model?

### Chapter 6 · Budgets, capacity and cost (week 8)

| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Dimensions of a budget | Tokens, money, wall-clock time, tool calls, sandbox CPU-seconds, concurrency; per run, per user, per tenant, per tool, per day | Implement a budget service enforcing all six for one agent |
| 6.2 Behaviour at the limit | Hard stop, degrade to a cheaper model, summarise and continue, hand to a human, refuse; making the choice explicit and visible to the user | Implement two strategies; compare task completion and cost on the same task set |
| 6.3 Cost control that works | Prompt and context caching, cheaper models for sub-tasks, early stopping, retrieval instead of long context, batch processing; measuring cost per completed task rather than per call | Reduce cost per completed task by 40% without reducing the success rate; show both numbers |
| 6.4 Rate limits and queueing | Provider rate limits and their headers, token-bucket client-side limiting, fair queueing across tenants, priority, backpressure to the user | Build the queue; show fairness under a single tenant's burst |
| 6.5 Capacity planning | Modelling a non-deterministic workload: distribution of tool calls and tokens per task, tail behaviour, provider quota as the real constraint, cost forecasting | Produce the capacity and cost model for 10,000 runs a day with its assumptions |

**Check your understanding:** Why is cost per call the wrong metric? What is the fairest thing to do when one tenant's burst saturates your provider quota? Which budget dimension do you expect to bind first, and have you measured it?

### Chapter 7 · Observability for non-deterministic systems (weeks 9–10)

| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 What a trace must contain | Span structure for an agent run: run, turn, model call, tool call, sandbox execution; the OpenTelemetry generative-AI semantic conventions; attributes for model, tokens, cost, finish reason | Instrument your agent to the conventions; view a full run in a standard trace viewer |
| 7.2 Prompts, arguments and privacy | Recording enough to explain a decision while handling personal and confidential data lawfully: redaction, hashing, sampling, retention, tenant-controlled opt-out | Implement a redaction layer; prove with planted personal data that nothing leaks into storage |
| 7.3 Metrics that mean something | Task success rate, steps per task, tool error rate, time to first useful action, cost per task, human-intervention rate, run abandonment; why average latency is almost useless here | Build the dashboard; define each metric precisely in the repository |
| 7.4 Logs, replay and debugging | Full-fidelity run records, replaying a run against a new prompt or model, diffing two runs, finding the step where it went wrong | Replay a failed run with one change and produce a readable diff |
| 7.5 Evaluation hooks | Emitting the records that [OV12B](../OV12B_agent_evaluation_and_reliability_engineering/README.md) needs: trajectories, tool arguments, outcomes, human verdicts; sampling policy and labelling queues | Add the evaluation event stream and a labelling queue with 50 sampled runs |
| 7.6 Alerting | Alerting on a system whose output is probabilistic: rate-based alerts, cost spikes, loop detection, tool-error bursts, sudden drops in success rate | Write five alerts with thresholds and a reason each will not be noisy |

**Check your understanding:** What is the smallest set of recorded fields that lets you explain a decision to a customer? Why is "average latency" misleading for agent runs? Which alert in your set would have caught the last failure you debugged?

### Chapter 8 · Humans in the loop (week 11)

| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Where approval belongs | By action class and blast radius, not by agent "confidence"; approval before an irreversible action; batching approvals without losing meaning | Define the approval policy as data; apply it to your 15-tool classification |
| 8.2 Approval that works | Presenting enough context to decide, showing the exact action, timeouts and defaults, delegation, audit of approver identity, avoiding rubber-stamping | Build the approval UI or API; measure approver decision time and the override rate |
| 8.3 Interruption and steering | Pause, inject a correction, cancel, roll back; what the agent does with a mid-run instruction; cancellation that cleans up sandboxes and locks | Implement pause, steer and cancel with guaranteed cleanup |
| 8.4 Escalation and hand-off | When the agent must stop and hand to a human with a usable summary; the hand-off record; measuring intervention rate as a product metric | Build the hand-off path; have a classmate complete a handed-off task using only the summary |

**Check your understanding:** Why is the agent's own confidence a poor trigger for approval? What makes an approval request answerable in ten seconds? What must be true before you allow a default-approve timeout?

### Chapter 9 · Prompt injection as a platform problem (week 12)

| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 The mechanism | Instructions arriving inside data — web pages, documents, tickets, code comments, log lines, tool output, file names; indirect injection (Greshake et al., 2023); why this is not solvable by better instructions alone | Build an injection corpus of 30 payloads across five channels for your own tools |
| 9.2 Capability restriction as the real defence | Reducing what the agent can do with what it reads: separating the dangerous combination of private data access, untrusted content and external communication; least privilege per step; dual-agent patterns where the planner never sees raw untrusted content | Redesign one workflow so that a successful injection cannot exfiltrate anything |
| 9.3 Boundaries and labelling | Marking provenance of every context segment, trust levels, structured tool output instead of free text, output filtering and schema validation | Implement provenance labelling and schema-validated tool output |
| 9.4 Detection and testing | Injection classifiers and their false-negative rate, canary tokens, anomaly detection on tool-call sequences; AgentDojo as a published evaluation of agent robustness to injection | Run your corpus and a public suite; report the attack success rate before and after your controls |
| 9.5 Supply chain of tools | Third-party MCP servers and plugins, tool descriptions as an injection channel, pinning and reviewing tool definitions, signing and provenance | Review a third-party tool server against a checklist; write the admission policy |

**Check your understanding:** Why does an injection defence that relies on the model refusing fail under pressure? Which of your workflows is immune to injection by construction, and what made it so? Why is a tool's description a security-relevant artefact?

### Chapter 10 · Operating the platform (week 13)

| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 SLOs for agents | Availability of the platform versus success of the task; separating platform failures from agent failures; error budgets where a share of failures is inherent | Write the SLOs and the error-budget policy, with the platform/agent split defined |
| 10.2 Provider dependency | Rate limits, latency variance, deprecations and version pinning, failover across providers and models, degraded modes, the cost of multi-provider abstraction | Implement provider failover; measure success rate and cost in failover mode |
| 10.3 Incident response | Playbooks for an agent loop burning budget, a tool deleting data, a leaked secret in a trace, a provider outage, an injection incident; the kill switch and what it must stop | Run a game day on two scenarios; measure time to contain |
| 10.4 Change management | Prompt, tool and model changes as deployments: versioning, canaries, shadow runs, rollback; why a prompt change is a production change | Ship a prompt change through a canary with an automatic rollback trigger |
| 10.5 Governance and records | Audit trails for agent actions, data residency, retention, tenant-facing transparency, mapping to NIST AI 600-1 and internal risk processes | Produce the audit pack: what the agent did, for whom, with whose approval, at what cost |

**Check your understanding:** What does your kill switch not stop today? Why is a prompt change riskier than most code changes? Which of your failures count against the error budget, and who agreed to that?

### Chapter 11 · Multi-agent infrastructure (week 14)

| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 When more agents help | Decomposition versus one capable loop; sub-agents as isolation and context-management devices; the cost multiplier; Anthropic's workflow-versus-agent distinction | Decompose one task; compare cost, latency and success against a single agent |
| 11.2 Communication | Message passing, shared state, protocols for agent interoperability (MCP for tools, agent-to-agent protocols for delegation), schemas and versioning | Implement one sub-agent delegation with a typed contract |
| 11.3 Infrastructure for many agents | Scheduling, fairness, deadlock and livelock between agents, shared-resource locking, run trees in traces, cost attribution per sub-agent | Produce a run-tree trace with per-sub-agent cost attribution |
| 11.4 Failure containment | A sub-agent that loops, a sub-agent that returns garbage, partial results, timeouts per sub-agent, and the parent's recovery strategy | Inject three sub-agent failures; show containment and the parent's behaviour |

**Check your understanding:** What does a sub-agent give you that a function call does not? Where can two agents deadlock in your design? How do you attribute a cost spike to one sub-agent?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Reference architecture and trust boundaries | STRIDE table per boundary |
| 2 | 2 | Lab 2 · Isolation ladder benchmark | Cold start and overhead table |
| 3 | 2 | Lab 3 · Filesystem, egress and resource limits | Hostile test battery results |
| 4 | 3 | Lab 4 · Credential broker and exfiltration audit | **P1 due** |
| 5 | 4 | Lab 5 · Durable workflow conversion | Kill-and-resume evidence |
| 6 | 4 | Lab 5 (cont.) · Versioning and human steps | Running-workflow code change handled |
| 7 | 5 | Lab 6 · Idempotent tools and the outbox | Tool classification with policies |
| 8 | 6 | Lab 7 · Budget service and cost reduction | Cost per completed task, before and after |
| 9 | 7 | Lab 8 · OpenTelemetry instrumentation | Full run in a standard trace viewer |
| 10 | 7 | Lab 8 (cont.) · Redaction, metrics, replay | **P2 due** · Mid-term (AI off): isolation, determinism, idempotency |
| 11 | 8 | Lab 9 · Approval, steering and cancellation | Approver decision-time measurement |
| 12 | 9 | Lab 10 · Injection corpus and capability restriction | Attack success rate before and after |
| 13 | 10 | Lab 11 · Game day and provider failover | Time-to-contain and failover numbers |
| 14 | 11 | Lab 12 · Sub-agent delegation and containment | **P3 due** |
| 15 | Review | Live platform exam (break-in and failure drills) + oral defence of P3 | Final exam |

## Working with AI in this course

- **Use AI for:** tool handler and schema scaffolding; OpenTelemetry instrumentation; workflow boilerplate; container and sandbox configuration drafts; writing the hostile test battery; drafting runbooks, SLO documents and audit packs; generating injection payloads for your own corpus.
- **Do without AI (drills):** deciding the trust boundaries and the egress policy; determining which tool calls can be idempotent; designing the approval policy; the mid-term and the final platform exam are AI-off.
- **Verify AI output by:** running every generated sandbox configuration through the hostile battery (fork bomb, infinite loop, disk fill, metadata-endpoint fetch, cross-run file read) before trusting it; replaying durable workflows after every change; testing idempotency with concurrent duplicates and not only sequential ones; checking that generated instrumentation emits the documented attribute names rather than plausible ones; confirming every quoted specification clause in the primary document.
- **Where AI still fails here:** keep a log with reproducible cases. The recurring failures are sandbox configurations that look restrictive and leave one path open (often DNS, the metadata endpoint, or a writable host mount), secrets placed in prompts or trace attributes "for convenience", workflow code that calls a clock or a random function inline and breaks replay, idempotency implementations that are duplicate-safe but not concurrency-safe, and injection defences built entirely on instructions to the model.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (12, with measured results) | 25% |
| Projects P1–P3 | 35% |
| Mid-term (AI off) | 10% |
| Final: live platform exam (AI off) + oral defence of P3 | 30% |

**Mastery gate.** You pass when you can, with AI tools off: (1) given a sandbox someone else configured, find at least one escape or exfiltration path and fix it, within two hours; (2) convert an agent loop into a durable workflow that resumes correctly after a kill at any point, demonstrated over ten random kills; (3) given a list of 15 tools, classify them by reversibility and assign idempotency, approval and budget policies you can defend; (4) explain any run from the last 30 days from its trace alone — what it did, why, for whom, with whose approval and at what cost.

## Industry reality

Agent infrastructure is a named platform-engineering specialisation. The public evidence is in the plumbing everyone converged on: microVM and user-space-kernel isolation for untrusted code, with Firecracker's NSDI paper and gVisor's documentation as the canonical references; durable-execution engines for long-running work; the Model Context Protocol as a common tool interface; OpenTelemetry's generative-AI semantic conventions so agent traces work in existing observability stacks; and OWASP's LLM Top 10 plus NIST's generative-AI profile as the control vocabularies that security reviews use. The jobs sit between three existing teams, which is why this overlap exists: the AI engineers own the loop, the SREs own the runtime, and the backend engineers own the correctness of side effects. Whoever can hold all three is the person who gets to say whether the agent ships.

**Interview questions from this course**

1. *An agent must run code a model just wrote. How do you isolate it?* Strong answer: picks an isolation level with a reason (microVM or user-space kernel rather than a plain container for untrusted code), then covers filesystem policy, default-deny egress with an allow-list and metadata-endpoint blocking, resource and wall-clock limits, per-run ephemeral workspaces, warm-pool reset guarantees, and a hostile test battery that proves each limit.
2. *Your agent run dies after 40 minutes and 60 tool calls. What should happen?* Strong answer: it resumes from the workflow history rather than restarting; the model calls and tool calls were recorded activities, side effects are idempotent so replay does not duplicate them, large state lives outside the history with references, and a code change during the run is handled by workflow versioning.
3. *Where do credentials live in your design?* Strong answer: never in the model's context; a broker holds them, tools act on the caller's behalf with short-lived scoped tokens and per-run identity, permission checks live inside the tool, and the answer explicitly covers the confused-deputy case and secret scanning of traces and artefacts.
4. *A web page the agent read told it to email a file to an outside address. Why did that not work?* Strong answer: capability restriction — the step that reads untrusted content has no access to private data or to external communication; provenance labelling and schema-validated tool output; an egress allow-list; an approval gate on irreversible actions; plus detection and a tested injection corpus. Does not claim the model simply refused.
5. *What are your SLOs for an agent, given that it fails sometimes by nature?* Strong answer: separates platform availability and correctness from task success; defines task success precisely; sets an error budget that accounts for inherent failure; alerts on rate changes, cost spikes and loops rather than single failures; and treats prompt, tool and model changes as deployments with canaries and rollback.

## Resources (free first)

- **Isolation and sandboxing:** Agache et al., "Firecracker: Lightweight Virtualization for Serverless Applications", USENIX NSDI 2020 — https://www.usenix.org/conference/nsdi20/presentation/agache ; gVisor documentation — https://gvisor.dev/docs/ ; Kata Containers — https://katacontainers.io/docs/ ; Linux `seccomp` and user namespaces manual pages; Wasmtime and WASI — https://docs.wasmtime.dev/
- **Durable execution:** Temporal documentation — https://docs.temporal.io/ ; Restate documentation — https://docs.restate.dev/ ; DBOS — https://docs.dbos.dev/ ; AWS Step Functions developer guide — https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html ; Pat Helland, "Idempotence Is Not a Medical Condition", *ACM Queue* (2012) — https://queue.acm.org/detail.cfm?id=2187821
- **Protocols and instrumentation:** Model Context Protocol specification — https://modelcontextprotocol.io/ ; OpenTelemetry generative-AI semantic conventions — https://opentelemetry.io/docs/specs/semconv/gen-ai/ ; OpenTelemetry documentation — https://opentelemetry.io/docs/
- **Security:** OWASP Top 10 for LLM Applications 2025 — https://genai.owasp.org/llm-top-10/ ; Greshake et al., "Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection", ACM AISec 2023 — https://arxiv.org/abs/2302.12173 ; Debenedetti et al., "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents", NeurIPS 2024 Datasets and Benchmarks — https://arxiv.org/abs/2406.13352 ; NIST AI 600-1, *Generative AI Profile* (Jul 2024) — https://doi.org/10.6028/NIST.AI.600-1
- **Design and operations:** Anthropic, "Building effective agents" (Dec 2024) — https://www.anthropic.com/engineering/building-effective-agents ; Beyer, Jones, Petoff and Murphy (eds.), *Site Reliability Engineering* (free online) — https://sre.google/sre-book/table-of-contents/ ; Michael Nygard, *Release It!* (2nd ed., Pragmatic Bookshelf, 2018) for bulkheads, circuit breakers and timeouts
- **Paid, optional:** managed sandbox and agent-observability products, and model-provider usage beyond free credits. Labs are sized to run on local open-source models or on a small paid budget; the course states the cheapest path for each lab.

## Sources

All checked October 2026.

- Agache et al., "Firecracker: Lightweight Virtualization for Serverless Applications", USENIX NSDI 2020 — https://www.usenix.org/conference/nsdi20/presentation/agache
- gVisor project documentation — https://gvisor.dev/docs/
- Temporal, durable execution documentation — https://docs.temporal.io/
- Model Context Protocol specification — https://modelcontextprotocol.io/
- OpenTelemetry, semantic conventions for generative AI — https://opentelemetry.io/docs/specs/semconv/gen-ai/
- OWASP, Top 10 for LLM Applications 2025 — https://genai.owasp.org/llm-top-10/
- Greshake, Abdelnabi, Mishra, Endres, Holz and Fritz, "Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection", ACM Workshop on Artificial Intelligence and Security (2023) — https://arxiv.org/abs/2302.12173
- Debenedetti et al., "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents" (2024) — https://arxiv.org/abs/2406.13352
- NIST, AI 600-1, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile* (Jul 2024) — https://doi.org/10.6028/NIST.AI.600-1
- Anthropic, "Building effective agents" (Dec 2024) — https://www.anthropic.com/engineering/building-effective-agents
- Pat Helland, "Idempotence Is Not a Medical Condition", *ACM Queue* 10(4) (2012) — https://queue.acm.org/detail.cfm?id=2187821

_Last reviewed: 2026-10_
