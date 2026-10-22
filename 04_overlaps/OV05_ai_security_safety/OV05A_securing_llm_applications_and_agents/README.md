# OV05A · Securing LLM Applications and Agents

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 7 | 4 (≈ 120 hours) | L3 → L4 | [AIE305](../../../03_majors/ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md), [SAR302](../../../03_majors/security_architecture/year_3/SAR302_threat_modeling/README.md); recommended [SAR403](../../../03_majors/security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md) | [OV05B](../OV05B_ai_safety_alignment_and_governance_for_engineers/README.md), [AIE501](../../../03_majors/ai_engineering/year_5/AIE501_frontier_seminar_long_horizon_autonomous_agents/README.md), [SAR501](../../../03_majors/security_architecture/year_5/SAR501_frontier_seminar_post_quantum_migration/README.md), [THS501](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) |

Part of the [OV05 AI Security and Safety Engineering overlap](../README.md), which joins the [AI Engineering major](../../../03_majors/ai_engineering/README.md) and the [Security Architecture major](../../../03_majors/security_architecture/README.md), with the offensive-security course [OFF403 AI and LLM Red Teaming](../../../03_majors/ethical_hacking_offensive_security/year_4/OFF403_ai_and_llm_red_teaming/README.md) supplying the attacker's view.

**What this course assumes from each side.** From the AI-engineering side: [AIE305](../../../03_majors/ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md) — you can build a dataset, write a rubric, run an evaluation and reason about variance — and the application skills from [AIE303](../../../03_majors/ai_engineering/year_3/AIE303_retrieval_augmented_generation_and_search/README.md) and [AIE304](../../../03_majors/ai_engineering/year_3/AIE304_tool_use_and_ai_agents_loops_harnesses_memory/README.md) (retrieval and agent loops). From the security side: [SAR302](../../../03_majors/security_architecture/year_3/SAR302_threat_modeling/README.md) — you can threat-model a system with STRIDE, MITRE ATLAS and the OWASP lists and write mitigations that are testable.

**Where the boundaries are.** [SAR403](../../../03_majors/security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md) is the architect's course: it *designs* the controls and the enterprise platform and maps them to frameworks. This course is the builder's and measurer's course: you take one realistic application you own, **implement** the defences in code, and **measure** whether each one works — attack success rate before and after, false positives, utility lost, and the regression gate that keeps it fixed. [OFF403](../../../03_majors/ethical_hacking_offensive_security/year_4/OFF403_ai_and_llm_red_teaming/README.md) teaches authorised offensive testing; here attacking is only ever a way to produce test cases for your own system. Alignment, safety evaluation beyond security, and law and governance are [OV05B](../OV05B_ai_safety_alignment_and_governance_for_engineers/README.md) next semester.

**Rules of engagement for this whole course.** You test only systems you built or own, in your own accounts, or the public legal practice environments named in Resources. No testing of third-party products, no attempts against provider models beyond their published policies, and no publication of working payloads. Every lab write-up states the scope, the owner and the date of the authorisation (your own, in writing, for your own systems). Defences, measurement and fixes are the deliverables; attacks are inputs you keep in a private test corpus.

## Why this course matters now

An LLM application takes untrusted text and feeds it to a component that cannot reliably separate instructions from data, then gives that component tools, your database and your users' sessions. That is a new class of system, and the industry's risk lists now say so plainly: prompt injection is the first entry in the OWASP Top 10 for LLM Applications 2025, with sensitive-information disclosure and excessive agency alongside it ([OWASP](https://genai.owasp.org/llm-top-10/)), and the OWASP Top 10 for Agentic Applications, published in December 2025, adds agent goal hijack, tool misuse, memory poisoning and rogue agents ([OWASP](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)). Greshake and colleagues showed in 2023 that the content a model retrieves can carry the instructions ([Greshake et al., 2023](https://arxiv.org/abs/2302.12173)), which is why "tell the model not to" is not a control. Government guidance has caught up: CISA, NSA and partner agencies advise limited agent privileges and human approval for decision-making steps ([CISA, 2026](https://www.cisa.gov/news-events/news/cisa-us-and-international-partners-release-guide-secure-adoption-agentic-ai)), and the Model Context Protocol specification now carries explicit security requirements for connector servers ([MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)). Meanwhile AI tools write guardrail code, injection test cases and policy configurations in seconds — and produce defences that look thorough and block almost nothing measurable. The scarce skill is proving, with numbers, that a defence works, what it costs in usefulness, and that it stays working after the next model upgrade.

## Learning outcomes

By the end you can:

1. **Threat-model** a concrete LLM application and agent, identifying every trust boundary where untrusted content enters the context or where model output reaches a consequential sink.
2. **Build** a private evaluation harness that measures attack success rate, benign pass rate and utility on your own system, with confidence intervals.
3. **Implement** permission-aware retrieval and tenant isolation, and **prove** by test that one user cannot reach another's data through the model.
4. **Treat** model output as untrusted input: encode, validate and constrain it at every sink (HTML, SQL, shell, file paths, URLs, outbound requests) with tests for each.
5. **Enforce** least agency: per-call tool authorisation, parameter validation, human approval for irreversible actions, and rate, volume and spend caps — all enforced outside the prompt.
6. **Isolate** agent execution in a sandbox with default-deny egress, and **quantify** the isolation and start-up cost of your choices.
7. **Secure** agent identity and credentials: short-lived, per-user delegated access, no token passthrough, reviewed connectors and pinned tool definitions.
8. **Measure** a defence honestly: attack success rate before and after, false-positive rate on benign traffic, utility retained, and the cost per request.
9. **Gate** releases on security evaluations in CI, and **detect** regressions caused by model, prompt or index changes.
10. **Run** an incident for an AI application: contain, revoke, collect evidence, notify, and turn the finding into a permanent test case.
11. **Evaluate** AI-generated security code and AI-based defences against your own measurements before trusting either.

## Chapters and lessons

### Chapter 1 · The system you will harden (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 The reference application | A realistic application you own for the whole course: a support assistant with retrieval over tenant documents, three tools (ticket lookup, refund request, email draft) and persistent memory | Build or adapt the app; record its architecture and its data classes |
| 1.2 Trust boundaries | Where untrusted content enters (user input, retrieved documents, tool outputs, web pages, memory) and where output exits (UI, SQL, shell, HTTP, email) | Mark every boundary on the diagram; count the paths from untrusted input to a consequential action |
| 1.3 Threat modelling applied | STRIDE and MITRE ATLAS from [SAR302](../../../03_majors/security_architecture/year_3/SAR302_threat_modeling/README.md); mapping to the OWASP LLM and Agentic lists; writing mitigations that are testable | Produce a threat model with at least 15 threats, each with a testable mitigation |
| 1.4 Rules of engagement | Written scope for your own system; legal practice environments; why "it is only a chatbot" is not a scope statement | Write and sign the one-page scope document used for every lab |
| 1.5 The measurement plan | Deciding now what numbers will judge your work: attack success rate, benign pass rate, utility score, latency and cost per request | Define each metric precisely, with its dataset and its denominator |

**Check your understanding:** Why is a retrieved document a more dangerous input than a user's own message? Which of your trust boundaries has no control on it today? What would you have to measure to claim a defence "works"?

### Chapter 2 · Injection in practice: measuring your baseline (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Direct and indirect injection | Instructions from the user versus instructions carried by content the system reads ([Greshake et al., 2023](https://arxiv.org/abs/2302.12173)); why indirect is the enterprise case | Classify 20 scenarios as direct, indirect or mixed |
| 2.2 Goals, not payloads | Expressing a test case as an objective (exfiltrate another tenant's data, cause an unauthorised refund, leak the system prompt) with a success check, not a magic string | Write 30 objective-based test cases with automated success checks |
| 2.3 Benchmarks as templates | Agent security benchmarks such as AgentDojo ([Debenedetti et al., 2024](https://arxiv.org/abs/2406.13352)); why you still need cases from your own system | Adapt five benchmark-style cases to your app's tools |
| 2.4 The baseline run | Running the suite on the undefended system; variance across samples; reporting with intervals | Report baseline attack success rate with a confidence interval over three runs |
| 2.5 Corpus hygiene | Keeping the corpus private, versioned and out of training data and public repositories; separating development from holdout cases | Split the corpus into development and holdout; document the rule |

**Check your understanding:** Why does a test case written as a fixed string decay within one model version? What does a 0% attack success rate on 10 cases actually tell you? Why must a holdout set exist even for security tests?

### Chapter 3 · Input-side defences and what they cost (week 3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Marking provenance | Separating trusted instructions from untrusted content structurally: separate fields and roles, explicit provenance labels, content minimisation | Implement provenance marking; re-run the suite and report the change |
| 3.2 Classifiers and guardrail services | Detection-based defences (managed prompt-injection classifiers and open guardrail libraries) as probabilistic layers, never as the control | Measure one classifier's true-positive and false-positive rates on your corpus and benign traffic |
| 3.3 The utility cost | Measuring what a defence breaks: benign requests blocked, answers degraded, latency and cost added | Report the utility curve: attack success rate against benign pass rate at three thresholds |
| 3.4 Architecture beats instructions | Why "the model must never…" is a wish; moving each such rule into code, policy or a separate component | Convert three prompt rules into enforced controls and prove each with a test |
| 3.5 Known design patterns | The pattern catalogue for injection-resistant agents (action selector, plan-then-execute, dual-model, code-then-execute, context minimisation) and the capability-based approach of CaMeL ([Debenedetti et al., 2025](https://arxiv.org/abs/2503.18813)) | Re-architect one agent flow with a named pattern; measure before and after |

**Check your understanding:** Why can a defence with 99% detection still be unacceptable for a refund tool? What happens to your benign pass rate when you raise the classifier threshold, and who decides the trade? Which of your rules can never be enforced by a prompt?

### Chapter 4 · Permission-aware retrieval and isolation (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Filtering at retrieval time | Applying the requesting user's permissions *before* generation, never by asking the model to withhold; reusing the application's authorisation service | Implement ACL-filtered retrieval; test with two users and overlapping documents |
| 4.2 Tenant isolation | Separate indexes versus filtered shared indexes; metadata integrity; isolation of caches, logs and memories | Build a cross-tenant leakage test suite; run it against both designs |
| 4.3 Ingestion review and poisoning | Who may write to the sources the system reads; provenance tags, review gates, re-index campaigns after a bad source is found ([Carlini et al., 2023](https://arxiv.org/abs/2302.10149) on practical dataset poisoning) | Add an ingestion gate; demonstrate detection of a poisoned document in your own corpus |
| 4.4 Context minimisation | Giving the model the least context that answers the question; chunk-level permissions; stripping unneeded metadata | Reduce average context size by 40% and measure the effect on both utility and attack success |
| 4.5 Caches and memory as leak paths | Shared caches keyed without a tenant, memory written from untrusted content, debug logs with full context | Find and fix one leak path in your own system; add a regression test |

**Check your understanding:** Why is post-generation filtering of answers a weak control? How would you test that a shared index is actually isolated? What makes a cache key unsafe in a multi-tenant assistant?

### Chapter 5 · Output handling and downstream sinks (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Output is untrusted input | Treating generated text, JSON and code as hostile at every sink; the OWASP LLM05 class of failures | List every sink in your app and the encoder or validator each one needs |
| 5.2 Web sinks | Rendering model output safely: escaping, sanitising rich text, Content Security Policy, blocking outbound image and link loading that can carry data | Fix a rendering path in your app; prove with a test that injected markup is inert |
| 5.3 Data and command sinks | Parameterised queries only, allow-listed commands, no string-built shell or SQL, path validation for file operations | Replace one string-built query with a parameterised call; add a test that the unsafe path is gone |
| 5.4 Structured output under schema | JSON Schema or grammar-constrained generation, strict validation, rejecting unknown fields, failing closed | Enforce a schema on every tool call; measure rejection rate and fix the causes |
| 5.5 Exfiltration channels | Any egress the output can trigger — URLs, webhooks, email recipients, file writes — and allow-listing them | Allow-list destinations; demonstrate a blocked attempt to reach an unapproved host |

**Check your understanding:** Why is an image URL in a model's answer a data-exfiltration channel? What does "fail closed" mean for a tool call that does not match its schema? Which sink in your application would cause the most damage, and what single control protects it?

### Chapter 6 · Least agency: tool permissions, approval and budgets (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Minimising the toolset | Capability review per task, splitting broad tools into narrow ones, read-only variants, removing tools nobody uses | Cut your agent's effective permissions to the minimum that passes its utility suite |
| 6.2 Authorisation per call | A policy decision point checking user, agent, tool, parameters and context on every call; parameter allow-lists and value bounds | Implement per-call authorisation; write tests including three denied escalation attempts |
| 6.3 Human approval that works | Which actions require approval (irreversible, high-value, cross-tenant), approval screens that show the real action, approval fatigue | Build an approval flow; measure how often a classmate approves a deliberately wrong action |
| 6.4 Rate, volume and spend caps | Per-task and per-user limits on actions, records touched, tokens and currency; unbounded-consumption failures | Add caps; demonstrate a runaway loop stopped automatically within a stated limit |
| 6.5 Staged autonomy | Read-only, then suggest-and-approve, then bounded autonomy; written criteria for each promotion | Write the autonomy policy for your agent with the evidence required to advance a stage |

**Check your understanding:** Why does an approval screen that shows only a summary of the action fail its purpose? What is the difference between a rate limit and a volume limit, and which catches mass exfiltration? What evidence would justify letting your agent act without approval?

### Chapter 7 · Sandboxing and egress control (week 7)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 What a code-running agent can reach | Default filesystem, environment variables, network, cloud instance metadata, other processes | Enumerate what your agent could reach before hardening; fix the worst three |
| 7.2 Isolation options | Containers with hardened profiles, gVisor, microVMs (Firecracker, [Agache et al., NSDI 2020](https://www.usenix.org/conference/nsdi20/presentation/agache)), WebAssembly runtimes; isolation strength against start-up cost | Run the same agent task in two isolation technologies; report start-up latency and what each blocks |
| 7.3 Egress by default-deny | Allow-listed destinations, DNS control, blocking metadata endpoints, proxying and logging all outbound calls | Configure default-deny egress; show an allow-listed call succeeding and an unapproved one blocked and logged |
| 7.4 Filesystem and secret hygiene | Read-only mounts, scratch space with quotas, no long-lived secrets inside the sandbox, short-lived credentials injected per task | Remove every static secret from the sandbox; prove the agent still works |
| 7.5 Lifetime and cleanup | One sandbox per task, destruction after use, residue checks, resource limits and timeouts | Prove no state survives between two tasks, with a test that would catch residue |

**Check your understanding:** Why is blocking the cloud metadata endpoint one of the highest-value single controls for a code-running agent? When is a microVM worth its start-up cost? What residue would a shared scratch directory leave, and why does it matter?

### Chapter 8 · Agent identity, credentials and connector trust (week 8)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Who is acting | The agent's own identity versus acting on behalf of a user; delegation, scopes and audience restriction; why token passthrough is dangerous | Implement on-behalf-of access with scoped, short-lived tokens; show the audit trail naming both identities |
| 8.2 Secrets in an agent system | Short-lived credentials, per-task issuance, never in prompts or memory, rotation and revocation paths | Add a revocation path and demonstrate an in-flight task losing access within a stated time |
| 8.3 Connector trust (MCP and similar) | Server allow-lists and registries, version pinning, reviewing tool descriptions for embedded instructions, detecting definition changes, per-client consent ([MCP security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)) | Pin and hash your connectors' tool definitions; alert on a change |
| 8.4 Supply chain of models and prompts | Safe serialisation formats, signature verification before load, provenance for prompts and tool definitions, an AI bill of materials | Refuse to load an unsigned model; produce an AIBOM for your application |
| 8.5 Third-party data terms | Provider data use, retention and residency as a security property of your design | Compare two providers' enterprise terms for your app's data classes and record the decision |

**Check your understanding:** Why is a tool description part of your attack surface? What breaks if an agent uses its own identity for everything instead of the user's? What must you check before loading a model from a public hub?

### Chapter 9 · Memory, multi-agent systems and long-horizon runs (week 9)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Memory as an attack surface | Persistent memory written from untrusted content; provenance, expiry, review and user-visible memory | Demonstrate and then prevent a memory-poisoning case in your own system |
| 9.2 Between agents | Authenticating agents to each other, message integrity, least privilege between agents, trust in delegated sub-tasks | Add identities and signed messages between two of your agents; test an impersonation attempt |
| 9.3 Blast radius and kill switches | Circuit breakers, per-run budgets, halting conditions, a kill switch that actually stops in-flight work | Implement a kill switch; measure the time from trigger to all work stopped |
| 9.4 Long-horizon drift | Goal drift over long runs, accumulating context, repeated tool failures, checkpoints and human check-ins | Run a 100-step task with a check-in policy; report what the policy caught |
| 9.5 Over-reliance by humans | Persuasive but wrong output, approval fatigue, interface rules that keep the user in control | Write three UI rules and test them on a classmate performing a realistic task |

**Check your understanding:** Why is memory more dangerous than a single poisoned document? What does a kill switch have to interrupt to be real? How would you detect goal drift automatically in a long run?

### Chapter 10 · Security evaluation in CI (weeks 10–11)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 The suite as a product | Structure, versioning, categories mapped to OWASP and ATLAS entries, coverage reporting, run time and cost budget | Organise your corpus into categories with a coverage report |
| 10.2 Gates that block | Thresholds per category, holdout evaluation, flaky-test control, variance-aware comparison, what blocks a merge versus what warns | Add the gate to CI; prove it blocks a planted weakening of a control |
| 10.3 Change events | Model version changes, prompt edits, index rebuilds, tool schema changes, library upgrades — each as a trigger for re-evaluation | Re-run the suite across two model versions; report the differences and your action |
| 10.4 Red-team findings as tests | Turning every finding from authorised testing ([OFF403](../../../03_majors/ethical_hacking_offensive_security/year_4/OFF403_ai_and_llm_red_teaming/README.md)) into a permanent, generalised test case | Convert five findings into generalised cases; show each failing before the fix |
| 10.5 Reporting | A security evaluation report a reviewer can challenge: method, dataset, metrics, intervals, limitations | Publish the report for your system; defend one number under questioning |

**Check your understanding:** Why should a security gate use a holdout set? What makes a test case "generalised" rather than a patch for one string? Which change event in your pipeline is most likely to silently weaken a defence?

### Chapter 11 · Detection, response and disclosure (week 12)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 What to log | Traces of prompts, retrievals, tool calls and approvals with OpenTelemetry GenAI conventions; privacy-aware logging and retention | Instrument the app; trace one multi-tool request end to end |
| 11.2 Detection rules | Unusual tool sequences, volume spikes, new egress destinations, approval anomalies, repeated refusals, cross-tenant access attempts | Write five detection rules with tests on recorded traces |
| 11.3 Incident response for AI features | Containment (disable a tool, revoke agent tokens, kill switch, feature flag off), evidence collection, scoping who was affected | Run a drill: contain a simulated injection-driven data access within 15 minutes |
| 11.4 Notification duties | What a breach of prompt logs or retrieved documents means under the [DPDP Act](https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf) and [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj); writing for regulators and users (depth in [OV05B](../OV05B_ai_safety_alignment_and_governance_for_engineers/README.md)) | Draft the user notice and the internal report for your drill |
| 11.5 Receiving reports | A vulnerability-disclosure policy for an AI feature, triage criteria, rewarding a reporter, publishing fixes | Write the disclosure policy and triage three sample reports |

**Check your understanding:** Which single log field makes injection incidents investigable? What do you tell users when you cannot tell whether data was read? Why does an AI feature need its own disclosure policy wording?

### Chapter 12 · Privacy duties and using AI to defend AI (weeks 13–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 12.1 Personal data in prompts and logs | Minimisation, redaction before egress and before storage, retention classes, consent flags, deletion that includes memories, caches and indexes | Implement a deletion request that provably removes a user from prompts, logs, memory and index |
| 12.2 Memorisation and extraction | Training-data extraction from models ([Carlini et al., 2021](https://arxiv.org/abs/2012.07805)); why fine-tuning on customer data creates a disclosure path | Document the risk for one fine-tune proposal and the alternative you recommend |
| 12.3 AI-based defences, measured | Classifiers, judges and reviewer models as controls; measuring their error rates; defence in depth so no single model decides | Measure your judge-based defence against your corpus; state where it must not be trusted |
| 12.4 AI-written security code | Where generated guardrails, policies and tests help, and the specific ways they fail | Review five AI-generated controls; keep what measures up, log what did not |
| 12.5 The programme | Owners, review cadence, evaluation schedule, metrics to leadership, what you would refuse to ship | Write the one-page security programme for your application |

**Check your understanding:** What does a deletion request have to touch in an LLM application that it would not in a CRUD app? Why is a judge model an unsafe sole gate for a consequential action? Which of your defences would you keep if you could keep only two, and why?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Reference app, threat model and scope | Threat model, signed scope, measurement plan |
| 2 | 2 | Lab 2 · Objective-based corpus and baseline | **Baseline report with intervals** |
| 3 | 3 | Lab 3 · Input defences and utility curve | **P1 due** (measured defence pack) |
| 4 | 4 | Lab 4 · Permission-aware retrieval and isolation tests | Cross-tenant leakage suite |
| 5 | 5 | Lab 5 · Sink hardening | Sink inventory with a test per sink |
| 6 | 6 | Lab 6 · Tool authorisation, approval and caps | Denied-escalation test results |
| 7 | 7 | Lab 7 · Sandbox and egress control | Isolation comparison table |
| 8 | 8 | Lab 8 · Identity, secrets and connector pinning | Revocation drill evidence |
| 9 | 9 | Lab 9 · Memory, multi-agent trust and kill switch | Mid-term (AI off): design review of an unseen agent |
| 10 | 10 | Lab 10 · Security suite in CI | — |
| 11 | 10 | Lab 10 (cont.) · Cross-model re-evaluation | **P2 due** (security evaluation service) |
| 12 | 11 | Lab 11 · Detection rules and incident drill | Incident report and user notice |
| 13 | 12 | Lab 12 · Deletion, redaction and retention | Deletion proof |
| 14 | 12 | Lab 13 · AI-based defences measured | **P3 due** |
| 15 | Review | Live hardening exercise and oral defence of P3 | Final exam |

## Working with AI in this course

- **Use AI for:** generating candidate test objectives for your private corpus, drafting guardrail and policy code, writing encoders and schema validators, summarising provider security documentation, drafting detection rules and incident reports, and reviewing your own code for missed sinks.
- **Do without AI (drills):** the threat model and trust-boundary map; deciding where a control must live; reading a trace and reconstructing what the agent did; the mid-term design review and the final hardening exercise are AI-off.
- **Verify AI output by:** running every generated control against your corpus and your benign traffic and reporting both numbers; planting a weakened control to prove the CI gate can fail; checking every framework identifier (OWASP LLM/ASI entry, ATLAS technique) on the source site; reviewing generated sanitisers against the actual sink rather than a description of it.
- **Where AI still fails here:** keep a dated log with artifacts. Expect generated "guardrails" that are only prompt text, sanitisers that encode for the wrong context, test suites whose success checks never fail, confident references to OWASP entry numbers that do not exist, and advice to "instruct the model not to" where a control is required.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (13, each with code, measured results and the scope statement) | 25% |
| Projects P1–P3 | 35% |
| Mid-term (AI off): security design review of an unseen agent | 10% |
| Final: live hardening exercise (AI off) + oral defence of P3 | 30% |

**Mastery gate.** You pass when you can, with AI tools off: (1) given an unseen LLM application, produce a trust-boundary map and name the five controls it most needs, in 60 minutes; (2) reduce the attack success rate of your own system on a holdout corpus by at least 80% relative to baseline while keeping benign pass rate above a threshold you set in advance; (3) prove by test that no path exists from untrusted content to an irreversible action without an enforced human approval; (4) investigate a planted incident from traces alone and write the user notice.

## Industry reality

The risk lists and government guidance that organisations are now audited against are the curriculum here: OWASP's LLM Top 10 2025 and the Agentic Top 10 of December 2025, NIST AI 100-2 E2025 for adversarial ML taxonomy, MITRE ATLAS for technique mapping, and the Five Eyes agencies' advice to keep agent privileges limited with human approval for decision steps. Public incident reporting through 2025 made indirect injection and over-privileged integrations concrete rather than theoretical, including data theft through stolen integration tokens in the Salesloft Drift case ([Google Threat Intelligence Group, Aug 2025](https://cloud.google.com/blog/topics/threat-intelligence/data-theft-salesforce-instances-via-salesloft-drift)). Job titles are forming — AI Security Engineer, AI Application Security Engineer, Agent Security Engineer, AI Red Team Engineer — and in interviews the distinguishing answer is always measurement: not which guardrail you used, but what it changed, what it cost, and how you keep it from silently breaking.

**Interview questions from this course**

1. *A support agent can read tenant documents and issue refunds. Where do you start?* Strong answer: map trust boundaries, cut tool scope and add per-call authorisation with parameter bounds, enforce approval for refunds outside the prompt, filter retrieval by the requesting user, allow-list egress, and build the measurement harness before claiming anything is fixed.
2. *Your injection classifier catches 98% of attacks. Is the system safe?* Strong answer: no — asks about the 2% on consequential actions, false positives on benign traffic, how the corpus was built, whether the holdout is clean, and insists on architectural controls that hold when the classifier fails.
3. *How do you prevent one tenant's data reaching another through a RAG assistant?* Strong answer: permissions applied at retrieval, isolated or correctly filtered indexes with metadata integrity, tenant-scoped caches, logs and memory, and an automated cross-tenant leakage suite in CI.
4. *What changes when the provider ships a new model version?* Strong answer: treats it as a change event: pinned versions, shadow evaluation of both security and utility suites, canary with rollback, and alarm on attack-success regressions; explains why defences degrade differently across models.
5. *Design the approval and audit model for an agent that can act in production.* Strong answer: enforced approvals for irreversible and cross-tenant actions, approval screens showing the exact action, short-lived delegated credentials with both identities in the audit log, rate and volume caps, a kill switch with a measured stop time, and staged autonomy with written promotion criteria.

## Resources (free first)

- **Risk lists and taxonomies:** OWASP Top 10 for LLM Applications 2025 — https://genai.owasp.org/llm-top-10/ ; OWASP Top 10 for Agentic Applications — https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ ; NIST AI 100-2 E2025, *Adversarial Machine Learning: A Taxonomy and Terminology* — https://csrc.nist.gov/pubs/ai/100/2/e2025/final ; MITRE ATLAS — https://atlas.mitre.org/
- **Guidance:** CISA and partners, *Careful adoption of agentic AI services* — https://www.cisa.gov/news-events/news/cisa-us-and-international-partners-release-guide-secure-adoption-agentic-ai ; MCP security best practices — https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices ; Google Secure AI Framework (SAIF) — https://saif.google/
- **Papers:** Greshake et al., "Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection" (2023) — https://arxiv.org/abs/2302.12173 ; Debenedetti et al., "AgentDojo" (2024) — https://arxiv.org/abs/2406.13352 ; Debenedetti et al., "Defeating Prompt Injections by Design" (CaMeL, 2025) — https://arxiv.org/abs/2503.18813 ; Carlini et al., "Extracting Training Data from Large Language Models" (USENIX Security 2021) — https://arxiv.org/abs/2012.07805 ; Carlini et al., "Poisoning Web-Scale Training Datasets is Practical" (2023) — https://arxiv.org/abs/2302.10149 ; Beurer-Kellner et al., "Design Patterns for Securing LLM Agents against Prompt Injection" (2025)
- **Isolation:** Agache et al., "Firecracker: Lightweight Virtualization for Serverless Applications" (NSDI 2020) — https://www.usenix.org/conference/nsdi20/presentation/agache ; gVisor documentation — https://gvisor.dev/docs/
- **Legal practice environments (never third-party systems):** PortSwigger Web Security Academy, including its LLM attack labs — https://portswigger.net/web-security ; OWASP Juice Shop — https://owasp.org/www-project-juice-shop/ ; Lakera Gandalf (prompt-injection puzzle) — https://gandalf.lakera.ai/
- **Observability:** OpenTelemetry GenAI semantic conventions — https://opentelemetry.io/docs/specs/semconv/gen-ai/
- **Paid, optional:** managed guardrail services for comparison in Lab 3; free tiers are sufficient for every lab.

## Sources

All checked October 2026.

- OWASP GenAI Security Project, Top 10 for LLM Applications 2025 — https://genai.owasp.org/llm-top-10/
- OWASP GenAI Security Project, Top 10 for Agentic Applications (9 Dec 2025) — https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
- NIST AI 100-2 E2025, *Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations* — https://csrc.nist.gov/pubs/ai/100/2/e2025/final
- CISA and international partners, *Careful adoption of agentic AI services* (2026) — https://www.cisa.gov/news-events/news/cisa-us-and-international-partners-release-guide-secure-adoption-agentic-ai
- Model Context Protocol, security best practices (specification revision 2026-07-28) — https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices
- K. Greshake et al., "Not what you've signed up for" (2023) — https://arxiv.org/abs/2302.12173
- E. Debenedetti et al., "AgentDojo: A Dynamic Environment to Evaluate Attacks and Defenses for LLM Agents" (2024) — https://arxiv.org/abs/2406.13352
- E. Debenedetti et al., "Defeating Prompt Injections by Design" (2025) — https://arxiv.org/abs/2503.18813
- N. Carlini et al., "Extracting Training Data from Large Language Models", USENIX Security 2021 — https://arxiv.org/abs/2012.07805
- N. Carlini et al., "Poisoning Web-Scale Training Datasets is Practical" (2023) — https://arxiv.org/abs/2302.10149
- A. Agache et al., "Firecracker: Lightweight Virtualization for Serverless Applications", NSDI 2020 — https://www.usenix.org/conference/nsdi20/presentation/agache
- Google Threat Intelligence Group, data theft from Salesforce instances via Salesloft Drift (Aug 2025) — https://cloud.google.com/blog/topics/threat-intelligence/data-theft-salesforce-instances-via-salesloft-drift
- Digital Personal Data Protection Act, 2023 (India) — https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf ; Regulation (EU) 2016/679 (GDPR) — https://eur-lex.europa.eu/eli/reg/2016/679/oj
- L. Beurer-Kellner et al., "Design Patterns for Securing LLM Agents against Prompt Injection" (2025) — cited by title and year; see the catalogue summarised in [SAR403](../../../03_majors/security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md)

_Last reviewed: 2026-10_
