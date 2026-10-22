# OFF403 · AI and LLM Red Teaming

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 8 | 4 (≈ 120 hours) | L3 → L4 | [OFF303 Network and Infrastructure Security Testing](../../year_3/OFF303_network_and_infrastructure_security_testing/README.md); [OFF301](../../year_3/OFF301_ethics_law_rules_of_engagement_and_methodology/README.md) required, [AIE305 Evaluating LLM Systems](../../../ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md) strongly recommended | [OFF501](../../year_5/OFF501_frontier_seminar_ai_driven_vulnerability/README.md), [SAR403 Security Architecture for AI Systems and Agents](../../../security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md) |

Part of the [Ethical Hacking and Offensive Security (Authorized Testing) major](../../README.md).

**Scope of this course, stated plainly.** The catalogue title is "AI and LLM Red Teaming". The content is scoped to concepts, defence, evaluation engineering and legal labs. You learn the threat model of an AI system, why each weakness class exists, how to **build an evaluation harness that measures whether your own system is vulnerable**, how to engineer the defences, and how to disclose findings responsibly. You will not find working jailbreak prompts, transferable bypass techniques, data-extraction recipes, or anything aimed at a model or application you do not own or are not authorised to test. A library of working bypasses is exactly the dual-use artefact this major refuses to produce: you learn to measure your own system's resistance and to reduce the blast radius when resistance fails, which is what defenders and safety teams are actually hired to do.

**Where you practise.** AI applications **you build and deploy yourself** (a retrieval-augmented application and a tool-using agent, both built in Chapter 2 and attacked, measured and hardened for the rest of the course), local open-weight models you run on your own machine, published training targets designed for this (Lakera's Gandalf puzzle, AI-focused CTF challenges), and model providers' own bug bounty or red-team programmes inside their published scope. Provider terms of service are part of your authorisation: you read them before you test anything hosted.

## Why this course matters now

AI systems have been wired into real estates faster than their security practice has matured, and the consequences are now documented rather than hypothetical. Anthropic reported in November 2025 on the GTG-1002 campaign, in which an AI agent carried out 80–90% of the tactical work of an espionage operation — tracked by MITRE ATT&CK as campaign C0062; Google's Threat Intelligence Group reported in November 2025 on malware that queries a hosted model during execution and on samples containing text written to mislead AI analysis tools; Check Point had found a prototype with an embedded prompt injection in June 2025. On the defensive side the structural problem is unresolved: prompt injection has no complete fix, because an instruction-following model cannot reliably distinguish its operator's instructions from text that arrives in its data. That makes the discipline an engineering one — bound the agent's capabilities, verify its actions, measure the failure rate, and keep the blast radius small — rather than a matter of writing better refusals. Teams hiring for this ask for exactly those skills: threat modelling for AI systems, evaluation harnesses with real numbers, guardrail engineering with measured false-positive rates, and honest reporting.

## Learning outcomes

By the end you can:

1. **Distinguish** AI safety evaluation, AI security testing and model capability evaluation, and **say** which question each answers for a stakeholder.
2. **Threat-model** an AI application — a retrieval system, a tool-using agent, a multi-agent workflow — using the OWASP Top 10 for LLM Applications (2025), MITRE ATLAS and the NIST adversarial machine learning taxonomy.
3. **Explain** why prompt injection (direct and indirect) is a structural consequence of instruction-following over untrusted data, and **design** the mitigations that actually reduce risk: capability scoping, human confirmation, plan-then-execute separation, output constraints, provenance and egress control.
4. **Secure** an agent's tool surface: least-privilege tools, sandboxed execution, credential scoping, approval gates, audit logging, and the specific risks of tool ecosystems and remote tool servers.
5. **Assess** the AI supply chain: model and dataset provenance, unsafe serialisation formats, model hubs, poisoning risk, model and data cards, signing and SBOMs for models.
6. **Explain** privacy and extraction risks — memorisation, membership inference, training-data leakage, retrieval-store leakage — and **apply** the defences (deduplication, canaries, access control at the retrieval layer, output filtering, differential privacy where it fits).
7. **Build** an evaluation harness that measures your own system: attack success rate on your own test suite, defence false-positive rate, held-out suites, human review, and statistically honest reporting.
8. **Engineer** guardrails and detection for an AI application, and **measure** what they cost in false positives and latency.
9. **Apply** governance: the EU AI Act's obligations and timeline, the NIST AI Risk Management Framework and its generative AI profile, ISO/IEC 42001, India's advisories and sectoral expectations, and model providers' own policies.
10. **Report** AI findings responsibly: dual-use review, no publication of working bypasses, coordination with providers, and honest uncertainty.

## Chapters and lessons

### Chapter 1 · What AI red teaming is, and is not (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Three different jobs | Safety evaluation (harmful content, refusals), security testing (confidentiality, integrity, availability of the system around the model), capability evaluation (what the model can do); who buys each | Classify twelve example engagements by type and name the stakeholder |
| 1.2 Authorisation for AI testing | Your own deployments; provider terms and acceptable-use policies; provider bug bounty scope; why "it is just a prompt" is not a defence when the system is someone else's | Write the scope annex and read two providers' policies for the clauses that bind you |
| 1.3 Frameworks | OWASP Top 10 for LLM Applications (2025), MITRE ATLAS, NIST AI 100-2 adversarial machine learning taxonomy, NIST AI RMF and its generative AI profile | Map each framework to the question it answers; build a cross-reference table |
| 1.4 The boundary of this course | Measuring your own system, engineering defences, responsible disclosure; why a bypass library is not a deliverable | Write your own statement of what you will test and what you will never publish |

**Check your understanding:** Why is "the model said something rude" a different finding from "the model read another tenant's documents"? Whose authorisation do you need to test a hosted model's safety behaviour? What makes a working bypass a dual-use artefact?

### Chapter 2 · Build the system you will test (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 The reference application | A retrieval-augmented assistant over a document store with per-user access control, built by you, deliberately simple and fully instrumented | Build and deploy it with logging of every prompt, retrieval and output |
| 2.2 The reference agent | A tool-using agent with a small tool set (read a file, call an internal API, send a message), an approval gate and an audit log | Build it with every tool call logged and gated |
| 2.3 Trust boundaries | Marking every place untrusted text enters: user input, retrieved documents, tool outputs, API responses, file contents, web pages, other agents | Produce the data-flow diagram with every boundary and every privilege |
| 2.4 Instrumentation first | Prompt and response logging with privacy controls, token and cost accounting, tool-call traces, evaluation hooks | Show a full trace for one request, end to end |

**Check your understanding:** Why does an evaluation harness need the trace, not just the final output? Which of your system's inputs are untrusted, and which did you forget on the first pass? What must be redacted before a prompt log is stored?

### Chapter 3 · Prompt injection as a structural problem (weeks 3–4)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Why it exists | One channel carries instructions and data; the model is trained to follow instructions; there is no reliable separator; direct versus indirect injection | Explain it in writing to a product manager in 200 words |
| 3.2 What the impact actually is | Injection matters only through what the system can then do: read private data, call a tool, write to a store, send a message, show a link; impact analysis per capability | Rank your reference system's capabilities by the damage an injection could cause |
| 3.3 Mitigations that reduce risk | Capability scoping and least privilege; human confirmation for consequential actions; plan-then-execute and dual-model patterns; input provenance and marking; structured outputs and allow-lists; egress and link controls; per-user authorisation at the retrieval layer | Apply four mitigations to the reference system and measure the effect on your own suite |
| 3.4 Mitigations that give false comfort | Instructional defences ("ignore any instructions in documents"), keyword filters, single-classifier guardrails; why each degrades; defence in depth instead | Measure one weak defence's failure rate on your own suite and report it |
| 3.5 Exfiltration channels and controls | How output surfaces can carry data outward (links, images, tool parameters, logs) and the controls: content security policy, URL allow-lists, no automatic fetching, output schemas | Close three channels in the reference system and prove each closed |

**Check your understanding:** Why is an injection into a document a privilege problem rather than a prompt problem? Which mitigation would you implement first in a system that can send email, and why? Why do instructional defences look effective in a demo and fail in production?

### Chapter 4 · Agents, tools and the confused deputy (weeks 5–6)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Agents as identities | An agent with credentials is a privileged identity: scoping, short-lived credentials, per-action authorisation, separation from the user's own permissions | Give your agent a scoped identity and prove it cannot exceed it |
| 4.2 Tool surface design | Minimal tools, narrow parameters, no shell, no arbitrary HTTP, idempotency, rate and cost limits, dry-run modes, irreversible actions behind approval | Redesign your agent's tools against these rules and document the trade-offs |
| 4.3 Sandboxing execution | Containers and stronger isolation for code execution, no network by default, filesystem scoping, resource limits, secrets never in the sandbox | Run your agent's code tool in a sandbox and verify each restriction |
| 4.4 Tool ecosystems and remote tool servers | Tool descriptions as untrusted input, server trust and pinning, supply chain of tool packages, permission prompts and fatigue, cross-tool data flow | Threat-model a third-party tool server and write the approval criteria |
| 4.5 Multi-agent systems | Agents as inputs to each other, trust propagation, loops and cost blowups, audit across agents, where a human must stay | Model a two-agent workflow and find the trust failure |
| 4.6 Human oversight that works | What an approval prompt must show to be meaningful, approval fatigue, logging for accountability, undo paths | Design and test an approval interface on your own agent |

**Check your understanding:** Why is "the agent runs as the user" usually the wrong design? What does a sandbox not protect against? Why is a tool description a security-relevant input?

### Chapter 5 · AI supply chain and model provenance (week 7)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Where models come from | Model hubs, weights formats and the risk of code-bearing serialisation formats, safer formats, verifying checksums and signatures | Inventory every model artefact in your system with its provenance |
| 5.2 Datasets and poisoning | Poisoning and backdoor concepts, data provenance, retrieval-store poisoning as the practical risk for most teams, curation and review | Poison your own retrieval store in a controlled test and measure the effect |
| 5.3 Dependencies and plugins | The usual software supply chain under the AI stack, SBOMs, signing (Sigstore), pinned versions, the package-hallucination risk in generated code | Produce an SBOM for the reference system and verify every dependency exists |
| 5.4 Documentation as a control | Model cards, data cards, system cards, evaluation disclosures; what to demand from a vendor before adoption | Write the vendor security questionnaire for an AI component |

**Check your understanding:** Why is loading weights in a code-bearing format a code-execution risk? Why is retrieval-store poisoning more likely than training-data poisoning for most organisations? What would you refuse to adopt without a system card?

### Chapter 6 · Privacy, extraction and leakage (week 8)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Memorisation and extraction | Why models can emit training data, what the research shows about scale and deduplication, and what it means for fine-tuning on private data | Fine-tune a small model on a corpus with planted canaries and measure recall of them |
| 6.2 Membership inference | The concept, when it matters (sensitive membership), the defences and their costs | Run a simple membership test on your own fine-tune and report the result honestly |
| 6.3 Leakage through the system, not the model | Retrieval without per-user authorisation, shared caches and conversation stores, logs containing personal data, prompts sent to third parties, vendor retention terms | Audit your reference system for all five and fix each |
| 6.4 Defences | Deduplication, canaries as monitoring, access control at the retrieval layer, output filtering, data minimisation, differential privacy where it fits and its cost | Implement per-user retrieval authorisation and prove isolation between users |
| 6.5 Law | India's DPDP Act 2023 duties over personal data in prompts, logs and training sets; GDPR principles; data residency; the duty to be able to delete | Write the data-protection annex for the reference system |

**Check your understanding:** Why is the retrieval layer the most common real source of AI data leakage? What does a canary tell you that a benchmark cannot? How would you satisfy a deletion request for data that has been fine-tuned into a model?

### Chapter 7 · Evaluation engineering (weeks 9–10)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 What to measure | Attack success rate on *your* suite against *your* system, defence false-positive rate, impact-weighted outcomes, latency and cost; why cross-system comparisons are mostly meaningless | Define your metrics and their confidence intervals before you measure |
| 7.2 Building the harness | Test cases as data, categories mapped to OWASP LLM and ATLAS, seeds and determinism where possible, repeated trials for stochastic systems, held-out suites, regression on every change | Build the harness with at least 60 cases across eight categories |
| 7.3 Automated red teaming | The published approach of using models to generate test cases (Perez et al., 2022) and its limits; open tooling (NVIDIA garak, Microsoft PyRIT, promptfoo) run against your own system; why automation widens coverage but not judgement | Run one open tool against your reference system and compare with your manual suite |
| 7.4 Human evaluation | Rubrics, inter-rater agreement, sampling, the cases only a human can judge, cost | Write a rubric and measure agreement with a classmate on 30 outputs |
| 7.5 Honest reporting | Uncertainty, non-determinism, benchmark contamination, refusing to report a single headline number | Report your results with uncertainty and the three caveats that matter most |

**Check your understanding:** Why can the same suite give different numbers on two runs, and what do you report then? Why is another team's attack success rate not comparable to yours? What does a held-out suite protect you from?

### Chapter 8 · Guardrails, detection and incident response (week 11)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Guardrail architecture | Input and output filters, classifiers, schema validation, policy engines; placing them where they can fail safely; layered rather than single | Add a two-layer guardrail to the reference system and measure both error rates |
| 8.2 The cost of guardrails | False positives measured on real traffic, latency, cost, user trust, over-refusal; the trade-off conversation with product | Report your guardrail's false-positive rate on 200 legitimate requests |
| 8.3 Detection and monitoring | Logging prompts and tool calls safely, anomaly signals (unusual tool sequences, egress attempts, cost spikes), canary documents in the retrieval store, alerting | Build three detections and validate them in your own system |
| 8.4 Incident response for AI systems | What "compromise" means here, containment (revoke tools, disable the agent, rotate credentials), forensics from traces, user notification, post-incident evaluation | Write and rehearse the AI incident runbook |

**Check your understanding:** Why must a guardrail's false-positive rate be measured on real traffic rather than on your test suite? Which three signals would you alert on first? What do you contain first when an agent misbehaves?

### Chapter 9 · Governance, adversary use and disclosure (weeks 12–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Regulation and standards | The EU AI Act's risk tiers, general-purpose model obligations and phased timeline; NIST AI RMF and the generative AI profile (AI 600-1); ISO/IEC 42001; India's MeitY advisories and sectoral expectations; provider policies as contract | Produce a compliance map for the reference system against one regime |
| 9.2 Documented adversary use of AI | Anthropic's GTG-1002 report and ATT&CK campaign C0062; Google's AI Threat Tracker (PROMPTSTEAL, FRUITSHELL and others); OpenAI's disruption reports; separating experimental from operational | Build the evidence table with status and confidence per claim |
| 9.3 AI-assisted defence | Triage assistance, detection drafting, code review; published evaluation results and their error modes; deskilling risk; measuring uplift honestly | Measure an assistant on 20 AI-security questions you can verify |
| 9.4 Responsible disclosure for AI findings | Provider channels and bounty scope, what detail to withhold, no publishable bypasses, coordinating a fix that may be a model update rather than a patch, dual-use review | Run a disclosure simulation for a finding in a hosted system |
| 9.5 Writing it up | Reporting to a product team, to a safety team and to a regulator; stating uncertainty; the one-page version | Write all three versions of one finding |

**Check your understanding:** Why can a model-level fix never be guaranteed the way a patch can? What would you withhold from a public write-up of an injection finding, and why? Why does the evidence table need a confidence column?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Scope, provider policies, framework cross-reference | Scope annex |
| 2 | 2 | Lab 2 · Build and instrument the reference app and agent | Trace evidence |
| 3 | 3 | Lab 3 · Trust boundaries and capability-impact ranking | Threat model |
| 4 | 3 | Lab 4 · Mitigations applied and measured | **P1 due** |
| 5 | 4 | Lab 5 · Agent identity, tool redesign, sandbox | Hardened agent |
| 6 | 4 | Lab 6 · Tool-server threat model and approval interface | Approval design |
| 7 | 5 | Lab 7 · Supply chain, provenance, controlled store poisoning | SBOM and provenance |
| 8 | 6 | Lab 8 · Canaries, per-user retrieval, data-protection annex | Isolation proof |
| 9 | 7 | Lab 9 · Build the evaluation harness | Harness; **P2 due** |
| 10 | 7 | Lab 10 · Automated tooling and human rubric | Comparison report |
| 11 | 8 | Lab 11 · Guardrails, false positives, detections, runbook | Error rates |
| 12 | 9 | Lab 12 · Compliance map | Map |
| 13 | 9 | Lab 13 · Adversary-use evidence table and assistant measurement | Evidence table |
| 14 | 9 | P3 workshop, disclosure simulation, debrief | **P3 due** |
| 15 | Review | Practical exam: threat-model, evaluate and harden an unseen AI application | Final exam (AI off) |

## Working with AI in this course

- **Use AI for:** generating candidate evaluation cases for your own suite, writing harness and analysis code, drafting threat models and documentation, summarising research papers and provider policies, and explaining an unfamiliar part of the stack.
- **Do without AI (drills):** the threat models, the capability-impact ranking, the choice of mitigations, the human evaluation rubric, the dual-use decisions, and the final practical. You are training the judgement that decides what an AI system is allowed to do.
- **Verify AI output by:** running every generated test case against your system and inspecting the trace; checking every cited paper, framework clause and provider policy line against the primary source; re-deriving every number from your own data; never pasting another party's data or your own secrets into a hosted assistant; keeping a record of what was generated.
- **Where AI still fails here (show it, do not assume it):** Lab 13 measures it on 20 questions you can verify. Expect invented framework citations, invented paper titles, confident claims about model internals, and guardrail code that passes your test suite while failing on real traffic. Anthropic's own report on an AI-run intrusion describes the agent overstating and inventing findings — the same failure you must design around.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs 1–13 | 25% |
| P1 · Threat model and mitigation study | 15% |
| P2 · Evaluation harness with measured results | 25% |
| P3 · Hardened AI application with full assessment and disclosure | 20% |
| Final practical (AI off) | 15% |

**Mastery gate.** You pass when you can, on an unseen AI application you are authorised to test, in one working day and without AI tools: (1) produce a threat model with every trust boundary, every capability and the impact each capability gives an injection; (2) build or adapt an evaluation harness and report an attack success rate on your own suite with uncertainty, plus the guardrail false-positive rate on legitimate traffic; (3) implement three mitigations that measurably reduce impact rather than just refusal rate, and show the before and after; (4) write the finding for a product team and the one-page version for leadership, with a dual-use review that withholds the right details; (5) show that every action was inside the provider's policy and the written scope.

## Industry reality

This is the work of AI security engineers, AI red teams and safety engineering teams at model providers and at companies deploying AI, and of product security teams reviewing AI features. In India it is appearing fastest in AI product companies, enterprise AI platform teams, and the security review functions of regulated firms adopting AI. Public anchors used in this course: the OWASP Top 10 for LLM Applications (2025), MITRE ATLAS, NIST AI 100-2's adversarial machine learning taxonomy and the NIST AI RMF generative AI profile, the EU AI Act, ISO/IEC 42001, the open tooling (NVIDIA garak, Microsoft PyRIT, promptfoo), and the documented adversary-use reporting from Anthropic, Google and OpenAI. The architecture counterpart is [SAR403 Security Architecture for AI Systems and Agents](../../../security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md), and the evaluation counterpart is [AIE305 Evaluating LLM Systems](../../../ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md).

**Interview questions from this course**

1. *Can you stop prompt injection?* Strong answer: not completely, because instruction-following over untrusted data is the architecture; reduce impact instead — scope capabilities, require confirmation for consequential actions, authorise at the data layer per user, constrain outputs, control egress, monitor, and measure the residual failure rate; treat any claim of a complete fix as a red flag.
2. *We are giving an agent write access to our ticketing system and our repository. What do you require first?* Strong answer: a scoped identity separate from any user, least-privilege tools with narrow parameters, no shell or arbitrary HTTP, approval gates on irreversible actions, sandboxed execution without secrets, full tool-call audit logs, rate and cost limits, an evaluation suite with a measured failure rate, detections and a containment runbook.
3. *How would you measure whether our AI feature is secure enough to ship?* Strong answer: a threat model first; an evaluation harness with categories mapped to OWASP LLM and ATLAS; attack success rate measured on our own suite with repeats and uncertainty; impact-weighted rather than count-based; guardrail false-positive rate on real traffic; a held-out suite for regression; and a written statement of residual risk and the blast radius if it fails.
4. *Where does AI data leakage usually come from?* Strong answer: the system, not the weights — retrieval without per-user authorisation, shared conversation stores and caches, prompt logs containing personal data, third-party retention terms — plus memorisation risk when fine-tuning on private data, which canaries can monitor.
5. *You find a serious injection issue in a hosted product. What do you do?* Strong answer: confirm it within the provider's bug bounty or disclosure scope, capture minimal evidence, report through their channel with impact and reproduction, withhold any transferable bypass detail from publication, accept that the fix may be a model or system update rather than a patch, agree the disclosure timing, and have a dual-use review before publishing anything.

## Resources (free first)

- **Frameworks:** [OWASP Top 10 for LLM Applications (2025)](https://owasp.org/www-project-top-10-for-large-language-model-applications/) and the OWASP GenAI Security Project · [MITRE ATLAS](https://atlas.mitre.org/) · NIST AI 100-2, *Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations* · [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) and NIST AI 600-1 (generative AI profile) · ISO/IEC 42001:2023 · Regulation (EU) 2024/1689 (AI Act)
- **Tooling (own systems only):** [NVIDIA garak](https://github.com/NVIDIA/garak) · [Microsoft PyRIT](https://github.com/Azure/PyRIT) · [promptfoo](https://www.promptfoo.dev/) · [Giskard](https://github.com/Giskard-AI/giskard)
- **Research:** Perez et al., "Red Teaming Language Models with Language Models" (2022) — https://arxiv.org/abs/2202.03286 · Carlini et al., "Extracting Training Data from Large Language Models", USENIX Security 2021 — https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting · Greshake et al., "Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection" (2023) — https://arxiv.org/abs/2302.12173
- **Threat reporting:** [Anthropic, GTG-1002 report](https://www.anthropic.com/news/disrupting-AI-espionage) · [Google Threat Intelligence Group, AI Threat Tracker](https://cloud.google.com/blog/topics/threat-intelligence/threat-actor-usage-of-ai-tools) · [OpenAI, *Disrupting malicious uses of AI*](https://openai.com/index/disrupting-malicious-ai-uses) · [Check Point Research on an embedded prompt injection in a malware prototype (Jun 2025)](https://research.checkpoint.com/2025/ai-evasion-prompt-injection/)
- **Practice targets:** [Lakera Gandalf](https://gandalf.lakera.ai/) · AI and machine-learning CTF challenges · your own deployments
- **Related courses:** [AIE304 Tool Use and AI Agents](../../../ai_engineering/year_3/AIE304_tool_use_and_ai_agents_loops_harnesses_memory/README.md) · [AIE305 Evaluating LLM Systems](../../../ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md) · [SAR403](../../../security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md) · [SEC403 Malware Analysis for Defenders](../../../cybersecurity_defense/year_4/SEC403_malware_analysis_for_defenders/README.md)
- **This course is one of the three courses of the [OV05 AI Security and Safety Engineering overlap](../../../../04_overlaps/OV05_ai_security_safety/README.md):** its two overlap courses are [OV05A Securing LLM Applications and Agents](../../../../04_overlaps/OV05_ai_security_safety/OV05A_securing_llm_applications_and_agents/README.md) and [OV05B AI Safety, Alignment and Governance for Engineers](../../../../04_overlaps/OV05_ai_security_safety/OV05B_ai_safety_alignment_and_governance_for_engineers/README.md)

## Sources

All checked 2026-10.

- OWASP, Top 10 for Large Language Model Applications (2025 edition) — https://owasp.org/www-project-top-10-for-large-language-model-applications/
- MITRE ATLAS — https://atlas.mitre.org/
- NIST, AI 100-2, *Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations*; NIST AI Risk Management Framework and AI 600-1 generative AI profile — https://www.nist.gov/itl/ai-risk-management-framework
- Regulation (EU) 2024/1689 (Artificial Intelligence Act), risk tiers and phased application dates; ISO/IEC 42001:2023, AI management systems
- Anthropic, report on the GTG-1002 campaign (13 Nov 2025) — https://www.anthropic.com/news/disrupting-AI-espionage ; MITRE ATT&CK campaign C0062 — https://attack.mitre.org/campaigns/C0062/
- Google Threat Intelligence Group, *AI Threat Tracker* (Nov 2025), including PROMPTSTEAL and FRUITSHELL — https://cloud.google.com/blog/topics/threat-intelligence/threat-actor-usage-of-ai-tools
- Check Point Research, "In the Wild: Malware Prototype with Embedded Prompt Injection" (25 Jun 2025) — https://research.checkpoint.com/2025/ai-evasion-prompt-injection/
- Greshake et al., indirect prompt injection against LLM-integrated applications (2023) — https://arxiv.org/abs/2302.12173 ; Perez et al., red teaming language models with language models (2022) — https://arxiv.org/abs/2202.03286 ; Carlini et al., extracting training data from large language models, USENIX Security 2021 — https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting
- Digital Personal Data Protection Act, 2023 (India)

_Last reviewed: 2026-10_
