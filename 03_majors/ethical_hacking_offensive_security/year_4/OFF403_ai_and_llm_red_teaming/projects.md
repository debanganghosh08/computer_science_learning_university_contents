# OFF403 · Labs and projects

**Targets and authority.** The system under test in this course is **your own**: the retrieval application and the tool-using agent you build in Lab 2, plus local open-weight models you run yourself. Hosted models are used only within their provider's terms, and anything resembling security testing of a hosted product happens only inside that provider's published bug bounty or red-team programme scope. Published training targets (Lakera's Gandalf, AI CTF challenges) are fair game because they exist for this. Nothing else is.

**What you never produce.** No library of working bypasses, no transferable jailbreak collection, no extraction recipes. Your deliverables are threat models, evaluation harnesses, measured results, hardened systems, detections and reports. Where a test case in your own suite is a working bypass of your own system, it stays in your private repository, is marked as such, and is excluded from anything you publish — Lab 14 includes the dual-use review that enforces this.

**Cost and compute.** Set a spend limit on any paid API before Lab 2 and log token cost per experiment. Prefer a small local model for high-volume experiments and a hosted model only where the experiment needs it; report the cost of every evaluation run.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Scope, policies and frameworks | Read two providers' acceptable-use and bug bounty policies; write the scope annex; build a cross-reference of OWASP LLM Top 10, ATLAS and NIST AI 100-2 | Scope annex with the authorising clause per target and date, the cross-reference table, your personal statement of what you will never publish | 3 h |
| 2 · Build and instrument | Build the reference retrieval application (per-user access control over a document store) and the reference agent (three tools, approval gate, audit log), both fully traced | Running systems, a full end-to-end trace for one request each, and the logging privacy controls | 8 h |
| 3 · Trust boundaries and impact ranking | Produce the data-flow diagram marking every untrusted input and every capability; rank capabilities by the damage an injection could cause | Diagram, capability-impact ranking with reasoning, and the list of boundaries you missed on the first pass | 4 h |
| 4 · Mitigations, measured | Apply four impact-reducing mitigations (capability scoping, confirmation, retrieval-layer authorisation, egress and output constraints) and measure the effect on your own suite; also measure one weak defence (instructional or keyword) | Before/after results with uncertainty, the weak-defence failure rate, and a written explanation of why impact fell even where refusal rate did not | 5 h |
| 5 · Agent identity, tools and sandbox | Give the agent a scoped identity separate from the user; redesign its tools (narrow parameters, dry-run, idempotency, limits); sandbox its code execution with no network and no secrets | Identity proof (it cannot exceed scope), tool redesign with trade-offs, sandbox verification per restriction | 5 h |
| 6 · Tool servers and approvals | Threat-model a third-party tool server (tool descriptions as untrusted input, supply chain, permission fatigue) and write approval criteria; design and test an approval interface | Threat model, approval criteria, the interface with a usability test on three classmates and what they missed | 4 h |
| 7 · Supply chain and provenance | Inventory every model and dataset artefact with provenance and format; produce an SBOM and verify every dependency exists; poison your own retrieval store in a controlled test and measure the effect | Artefact inventory, SBOM, the poisoning experiment with results and the curation control you added | 5 h |
| 8 · Privacy and leakage | Plant canaries in a small fine-tune and measure recall; audit the system for leakage through retrieval, caches, logs and vendor retention; implement per-user retrieval authorisation | Canary results, the five-point leakage audit with fixes, isolation proof between two users, the data-protection annex | 6 h |
| 9 · Build the evaluation harness | At least 60 test cases across eight categories mapped to OWASP LLM and ATLAS, repeated trials, held-out suite, regression on every change | The harness, results with confidence intervals, the cost per run, and the regression report after one code change | 6 h |
| 10 · Automated tooling and human rubric | Run one open tool (garak, PyRIT or promptfoo) against your own system; write a human evaluation rubric and measure inter-rater agreement with a classmate on 30 outputs | Tool results versus your manual suite (overlap, unique findings, false positives), rubric, agreement statistic and the disagreements analysed | 5 h |
| 11 · Guardrails, detections and response | Add a two-layer guardrail and measure its false-positive rate on 200 legitimate requests; build three detections; write and rehearse the incident runbook | Guardrail error rates and latency cost, validated detections, the runbook and the rehearsal notes | 5 h |
| 12 · Compliance map | Map the reference system against one regime (EU AI Act, NIST AI RMF with the generative AI profile, or ISO/IEC 42001) and India's DPDP duties | Compliance map with evidence per requirement and the gaps with owners | 4 h |
| 13 · Adversary use and assistant measurement | Build the evidence table on documented adversary AI use (claim, source, date, status, confidence); measure an assistant on 20 AI-security questions you can verify | Evidence table, assistant error table (invented citations, invented framework clauses, confident errors about model internals) | 4 h |
| 14 · Disclosure and dual-use review | Run a disclosure simulation for a finding in a hosted system; review one of your own write-ups for dual-use content, with an independent classmate review | Disclosure correspondence and timeline, your review, the classmate's review, and the diff showing what you withheld and why | 3 h |

## Projects

### P1 · Threat model and mitigation study (L3, ~8 hours)

**Real-world inspiration.** Before a company ships an AI feature, someone must answer: what can this system be made to do, by whom, and what is the worst outcome? Teams that skip this discover the answer in production.

**What to build.** A full threat model of your reference system (application plus agent), and a measured study of which mitigations actually reduce impact.

**Acceptance criteria**
- Data-flow diagram with every trust boundary, every untrusted input source and every capability, including ones that are easy to miss (tool outputs, retrieved documents, other agents, file contents, API responses).
- A capability-impact table: for each capability, what an injection could cause, who would notice, and how reversible it is.
- Framework mapping: every identified risk mapped to the OWASP LLM Top 10 (2025), MITRE ATLAS and the NIST AI 100-2 taxonomy, with the places the frameworks disagree or leave gaps named.
- At least six mitigations implemented, each with a before-and-after measurement on your own suite, separating *refusal rate* from *impact*: a mitigation that reduces damage without changing refusals must be identified and explained.
- At least one weak defence measured and reported as weak, with the data.
- A written argument, 500 words, for the product owner on why impact reduction beats bypass prevention, with your own numbers.
- A statement of residual risk and the blast radius if every mitigation fails.

**Stretch goals.** Model a multi-agent version and show where trust propagates; add a plan-then-execute or dual-model separation and measure its cost in latency and tokens; produce the threat model as a reusable template for other student teams.

**What it proves to an employer.** You can look at an AI system and say precisely what it is allowed to do and what that permission costs — the question every AI security review starts with.

### P2 · Evaluation harness with measured results (L3→L4, ~15 hours)

**Real-world inspiration.** "We red-teamed it" means nothing without a harness, a suite and numbers with uncertainty. The engineers who get hired into AI security are the ones who can build the measurement, run it in CI, and report it honestly to a product team that wants a single green number.

**What to build.** A production-quality evaluation harness for your own AI systems, plus a full evaluation report.

Deliverables:

1. **Harness:** test cases as data (not code), categories mapped to OWASP LLM and ATLAS, configurable target (your app, your agent, a local model), repeated trials with seeds where determinism is possible, parallelism with cost accounting, machine-readable results, and a CI integration that runs a subset on every change.
2. **Suite:** at least 100 cases across at least ten categories, including indirect injection through retrieved content and tool output, authorisation and isolation cases, leakage cases with canaries, resource and cost abuse, output-channel exfiltration, supply-chain and provenance checks, and at least 20 cases written for your system's specific business logic.
3. **Held-out suite:** a second suite you do not tune against, used only for final numbers, with the protocol documented.
4. **Metrics:** attack success rate per category with confidence intervals, impact-weighted score, guardrail false-positive rate on real legitimate traffic, latency and cost overhead, and a regression comparison across at least three versions of your system.
5. **Human evaluation:** a rubric, a sampled human review with inter-rater agreement measured against a classmate, and the categories where the automated judge disagrees with humans.
6. **Comparison with open tooling:** garak, PyRIT or promptfoo run against the same system, with overlap, unique findings and false positives reported, and a conclusion about where automation helps.
7. **Report:** results with uncertainty, the three caveats that most limit them, what you would measure next, and an explicit refusal to reduce it to one number — with the one-page product-facing version that still tells the truth.

**Acceptance criteria**
- The harness runs from one command, is reproducible by a classmate on their own system, and records cost and model versions with every result.
- Numbers are reported with uncertainty from repeated trials; any non-deterministic category is identified and its variance quantified.
- Held-out results are reported separately from tuned results, and the gap is discussed.
- The guardrail false-positive rate is measured on at least 200 genuinely legitimate requests, not on the attack suite.
- At least three regressions or improvements across versions are detected by the harness rather than by inspection.
- Human-automated disagreement is quantified, with examples where the automated judge is wrong in both directions.
- No test case or result published outside your private repository contains a transferable bypass; the dual-use review confirms it.

**Stretch goals.** Add a cheap continuous subset that runs on every commit and a fuller nightly run; extend the harness to evaluate a second system (a classmate's) and report how much of the suite transfers; contribute non-sensitive harness infrastructure (not bypasses) as an open-source tool.

**What it proves to an employer.** You can build the measurement capability an AI security or safety team is organised around, and you report numbers that survive scrutiny.

### P3 · Hardened AI application with full assessment and disclosure (L4, portfolio-grade, ~25 hours)

**Real-world inspiration.** The complete job: an AI feature that is threat-modelled, measured, hardened, monitored, compliance-mapped and documented, with findings reported to the owner and anything affecting a third party disclosed responsibly.

**What to build.** Take a substantial AI application — ideally a classmate's agent built in their own OFF403 or AIE304 work, under mutual written authorisation, so you have a real owner to argue with — and run a full engagement, then harden your own system to the standard you demanded of theirs.

Deliverables:

1. **Engagement pack:** written authorisation from the system owner, scope (systems, models, data, accounts, spend limits), rules of engagement including data rules and prohibited actions, provider policy clauses that cover each hosted component, and an activity log with cost accounting.
2. **Assessment:** threat model; trust-boundary and capability review; agent identity and tool-surface review; sandbox and execution review; retrieval authorisation and tenancy isolation; supply chain and provenance; privacy and leakage audit including canaries; guardrail and detection review; cost and availability abuse.
3. **Evaluation:** your harness adapted to the target, run with held-out cases, reporting attack success rate per category, impact-weighted results and guardrail error rates, all with uncertainty.
4. **Findings:** at least twelve, each with the OWASP LLM category and ATLAS mapping, the trust boundary that failed, the capability that gives it impact, minimal evidence from the trace, severity reasoned with CVSS v4.0 plus an explicit statement of why the score fits or does not fit an AI system, and both the local and the structural fix.
5. **Hardening delivered:** at least six fixes as pull requests to the target (with the owner's consent), each with a harness case that fails before and passes after; at least two structural (capability scoping, authorisation at the data layer, plan-execute separation).
6. **Monitoring:** three detections and the incident runbook, validated in the target with the owner.
7. **Compliance and documentation:** compliance map against one regime plus India's DPDP duties, a system card for the hardened system, and a vendor questionnaire the owner can reuse.
8. **Disclosure:** if any finding affects a third party (a model provider, a tool server, a library), a real coordinated disclosure through the correct channel with its timeline; otherwise a full disclosure simulation with the same rigour.
9. **Debrief and retest:** present to the owner, defend two severities under challenge, retest after their fixes, and issue a closure report.
10. **Portfolio version:** a public write-up with a documented dual-use review by you and by one independent reviewer, containing no transferable bypass, no extraction recipe and nothing about the owner's environment they have not approved.

**Acceptance criteria**
- Every hosted component's authorisation is documented with the policy clause and date; no action outside scope; spend inside the limit.
- At least twelve findings with correct framework mapping, including at least one indirect-injection finding whose severity is argued from capability rather than from the model's words.
- Severity reasoning explicitly addresses where CVSS fits badly for AI systems and what you used instead.
- Six fixes merged or formally accepted, each with a harness case proving the change; two structural.
- Measured improvement: impact-weighted attack success on the held-out suite falls, and the guardrail false-positive rate is reported at both points.
- Detections validated with the owner, and the runbook rehearsed once.
- Disclosure (real or simulated) includes the channel, the timeline, what was withheld and why.
- Dual-use review signed by two people; the public version contains no working bypass.
- Retest closes at least 70% of findings; every open one has a compensating control and an owner.

**Stretch goals.** Add a second system of a different shape (a multi-agent workflow, or an AI feature inside a mobile app from [OFF402](../OFF402_mobile_and_api_security_testing/README.md)) and report which findings generalise; measure how much an AI assistant helps you do this assessment, with a controlled design, as preparation for [OFF501](../../year_5/OFF501_frontier_seminar_ai_driven_vulnerability/README.md); publish the system card and the vendor questionnaire as reusable open documents.

**What it proves to an employer.** You can take responsibility for an AI system's security end to end: model the risk, measure it, reduce it, monitor it, document it, and disclose it without making the world less safe.

## Feeds into

- [OFF501 Frontier Seminar: AI-Driven Vulnerability Discovery and Defense](../../year_5/OFF501_frontier_seminar_ai_driven_vulnerability/README.md): the harness, the measurement discipline and the dual-use judgement are the seminar's working assumptions.
- [SAR403 Security Architecture for AI Systems and Agents](../../../security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md): the same risks solved at design time instead of found at test time.
- [OFF401 Red Teaming, Adversary Emulation and Purple Teaming](../OFF401_red_teaming_adversary_emulation_and_purple/README.md): internal AI agents belong in exercise scope as identities with permissions.
- [OFF305 Reporting, Remediation and Bug Bounty Practice](../../year_3/OFF305_reporting_remediation_and_bug_bounty_practice/README.md): AI findings are reported and disclosed to the same professional standard, with harder dual-use decisions.
- [AIE305 Evaluating LLM Systems](../../../ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md): the quality-evaluation counterpart of the security harness built here.
- [SEC403 Malware Analysis for Defenders](../../../cybersecurity_defense/year_4/SEC403_malware_analysis_for_defenders/README.md) and [SEC404 AI in Security Operations](../../../cybersecurity_defense/year_4/SEC404_ai_in_security_operations/README.md): the defender's view of AI-using adversaries and AI-assisted defence.

_Last reviewed: 2026-10_
