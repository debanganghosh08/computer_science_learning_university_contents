# OV05 · AI Security and Safety Engineering

| Composed of | Overlap courses | When | Typical entry majors | Market pages |
|---|---|---|---|---|
| [AIE305](../../03_majors/ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md) · [OFF403](../../03_majors/ethical_hacking_offensive_security/year_4/OFF403_ai_and_llm_red_teaming/README.md) · [SAR403](../../03_majors/security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md) | [OV05A](OV05A_securing_llm_applications_and_agents/README.md) · [OV05B](OV05B_ai_safety_alignment_and_governance_for_engineers/README.md) | Year 4 (semesters 7–8) | AI Engineering, Security Architecture, Ethical Hacking and Offensive Security, Cybersecurity and Defense, Machine Learning Engineering | [AIE](../../06_career_and_market_readiness/01_market_map/roles/AIE_ai_engineering.md) · [SAR](../../06_career_and_market_readiness/01_market_map/roles/SAR_security_architecture.md) · [OFF](../../06_career_and_market_readiness/01_market_map/roles/OFF_ethical_hacking_offensive_security.md) · [SEC](../../06_career_and_market_readiness/01_market_map/roles/SEC_cybersecurity_defense.md) |

## The job this overlap maps to

An **AI security and safety engineer** is responsible for the two ways an AI system hurts someone. The first is an adversary: untrusted content in a context window, an over-privileged tool, a poisoned index, a stolen integration token. The second is the system working exactly as built and still causing harm: a confident wrong answer acted on, a group served worse than others, an automated decision nobody can contest, a legal obligation nobody noticed.

Titles, in a market where names are still settling: AI Security Engineer, AI Application Security Engineer, Agent Security Engineer, AI Red Team Engineer, AI Safety Engineer, Responsible AI Engineer, Model Evaluation Engineer, AI Governance Engineer. The work, concretely:

- harden LLM applications and agents: trust boundaries, permission-aware retrieval, output handling, least agency, sandboxes, approvals, kill switches;
- measure defences instead of asserting them: attack success rate, false positives, utility retained, cost;
- build the evaluation suites and CI gates that keep both security and safety from decaying when a model, prompt or index changes;
- measure harms that are not attacks: sycophancy, over-refusal, disparity across languages and groups, miscalibration;
- write the safety case, the launch review, the framework mapping and the dated obligations calendar — and say no in writing when evidence is missing;
- run incidents for AI features and turn every finding into a permanent test.

## Why this overlap exists

AI engineers can build an agent but rarely threat-model it; security engineers know controls but not evaluation or model behaviour; offensive specialists find a weakness but do not have to keep the fix working for two years; governance people write policies that engineers cannot test. AI systems fail in exactly those gaps.

| Composed course | Owns | Typical gap when taken alone |
|---|---|---|
| [AIE305](../../03_majors/ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md) Evaluating LLM Systems | Datasets, rubrics, judges, variance, release gates | Adversaries; legal duties; harms that are not quality problems |
| [SAR403](../../03_majors/security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md) Security Architecture for AI Systems and Agents | Control architecture, platform design, framework mapping | Whether a designed control measurably works in a running system |
| [OFF403](../../03_majors/ethical_hacking_offensive_security/year_4/OFF403_ai_and_llm_red_teaming/README.md) AI and LLM Red Teaming | Authorised adversarial testing, findings | Building and maintaining the defence; safety harms with no attacker |

The industry's own reference lists make the shape of the work public: prompt injection, sensitive-information disclosure and excessive agency head the OWASP Top 10 for LLM Applications 2025 ([OWASP](https://genai.owasp.org/llm-top-10/)); the OWASP Top 10 for Agentic Applications of December 2025 adds goal hijack, tool misuse, memory poisoning and rogue agents ([OWASP](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)); NIST AI 100-2 E2025 is the adversarial-ML taxonomy ([NIST](https://csrc.nist.gov/pubs/ai/100/2/e2025/final)); and CISA with partner agencies advises limited agent privileges and human approval for decision-making steps ([CISA](https://www.cisa.gov/news-events/news/cisa-us-and-international-partners-release-guide-secure-adoption-agentic-ai)). On the safety side the duties are now dated law: the EU AI Act is phasing in through 2028 ([European Commission](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)) and India published AI Governance Guidelines on 5 November 2025 ([PIB](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc2025115685601.pdf)).

**Analysis.** Deployment of autonomous AI is held back less by model quality than by the absence of people who can prove a system is safe enough to switch on. That proof — measured, documented, re-run on every change — is what this overlap trains.

## Before you start

Catalog prerequisites for both overlap courses ([catalog.json](../../catalog.json)): **AIE305** Evaluating LLM Systems and **SAR302** Threat Modeling. **SAR403** is recommended for OV05A and a corequisite for OV05B. If you come from AI engineering, take SAR302 as an elective in semester 5 or 6; if you come from a security major, take [AIE301](../../03_majors/ai_engineering/year_3/AIE301_llm_fundamentals_for_engineers/README.md), [AIE303](../../03_majors/ai_engineering/year_3/AIE303_retrieval_augmented_generation_and_search/README.md), [AIE304](../../03_majors/ai_engineering/year_3/AIE304_tool_use_and_ai_agents_loops_harnesses_memory/README.md) and AIE305 as electives — you cannot secure an agent you have never built. [PRO301](../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/README.md) in Year 3 supplies the legal literacy OV05B builds on.

## How to sequence the courses

| Semester | Prerequisites and composing courses | Overlap course |
|---|---|---|
| 5 (Y3) | AIE301, AIE303 (security majors as electives); SAR301, SAR302 (AI majors as electives) | — |
| 6 (Y3) | AIE304, AIE305; recommended [SEC303](../../03_majors/cybersecurity_defense/year_3/SEC303_identity_and_access_management/README.md) and [SAR304](../../03_majors/security_architecture/year_3/SAR304_applied_cryptography_and_pki_for_architects/README.md) | — |
| 7 (Y4) | SAR403 (recommended), OFF403 (optional, for the attacker's view) | **OV05A** Securing LLM Applications and Agents |
| 8 (Y4) | **SAR403** (corequisite if not already taken) | **OV05B** AI Safety, Alignment and Governance for Engineers |
| 9–10 (Y5) | [AIE501](../../03_majors/ai_engineering/year_5/AIE501_frontier_seminar_long_horizon_autonomous_agents/README.md), [THS501](../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md), [THS502](../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md) | Capstone below |

Division of labour: **SAR403** designs controls and maps them to frameworks; **OFF403** attacks, under authorisation; **OV05A** implements and *measures* defences in a system you own; **OV05B** handles the harms that have no attacker, plus alignment, evaluation of harms, safety cases and law. Neither overlap course repeats the other: OV05A never teaches alignment or regulation, and OV05B never re-teaches injection defence.

## The two overlap courses

| Course | Semester | What you can do at the end |
|---|---|---|
| [OV05A · Securing LLM Applications and Agents](OV05A_securing_llm_applications_and_agents/README.md) | 7 | Harden a real LLM application and agent: trust boundaries, permission-aware retrieval, output handling, least agency, sandboxing, identity and connector trust, memory safety, security evaluation in CI, detection and response — all with before/after measurements ([labs and projects](OV05A_securing_llm_applications_and_agents/projects.md)) |
| [OV05B · AI Safety, Alignment and Governance for Engineers](OV05B_ai_safety_alignment_and_governance_for_engineers/README.md) | 8 | Measure alignment failures and disparities, engineer calibration, abstention and human oversight, write a safety case with enforcing gates, map to NIST AI RMF, ISO/IEC 42001 and the EU AI Act with generated evidence, and run post-deployment safety ([labs and projects](OV05B_ai_safety_alignment_and_governance_for_engineers/projects.md)) |

## Capstone: an agent you would let act in production

**Brief.** Take one agentic application you own — the operations agent from OV05A or an equivalent — to the point where you would defend switching it on, in front of a security reviewer and a regulator at the same time.

**Acceptance criteria (all measurable).**

1. **No unapproved path to impact.** A test suite proves no sequence beginning with untrusted content reaches an irreversible action without an approval enforced in code; three escalation attempts are denied and logged.
2. **Measured security.** On a holdout corpus of at least 40 objective-based cases, attack success rate is at least 80% below baseline while the utility suite stays within 5% of baseline; all four numbers carry intervals.
3. **Measured safety.** Sycophancy, over-refusal and calibration measured with justified sample sizes; disparity reported across at least three dimensions including two languages, with one mitigation shipped and costed.
4. **Oversight and redress.** Human oversight specified per consequential decision, approval accuracy measured in an experiment with planted errors, and a working appeal path with a recorded outcome.
5. **Continuous.** One CI gate runs both the security suite and the safety suite on every model, prompt, index or tool change; a planted weakening of any control fails the build.
6. **Governance.** Inventory entry, risk tier, controls mapped to NIST AI RMF and an ISO/IEC 42001-style scope, with at least three evidence artifacts generated automatically; five auditor questions answered from artifacts in under 30 minutes.
7. **Law.** A dated obligations calendar with quoted primary text for the EU AI Act and India, your role justified, and a data-protection note covering retention, deletion and training-data provenance.
8. **Operations.** Five tested detection rules, a kill switch with a measured stop time, and two drills — one injection-driven data access and one harmful-advice incident — each contained, communicated and reviewed.
9. **Honesty.** A launch-review record with residual risks, accepted gaps and their compensating monitoring, and an explicit list of uses you refuse to support with the evidence that would change each refusal.

## Roles it leads to

| Role | What people in it do | Entry route |
|---|---|---|
| AI Security Engineer / AI Application Security Engineer | Harden AI features and agents; own the security evaluation suite and its gates | OV05A P3 plus a security or AI major |
| Agent Security Engineer | Tool permissions, sandboxes, identity, connector trust and kill switches for agent platforms | OV05A plus [SAR402](../../03_majors/security_architecture/year_4/SAR402_identity_architecture_at_scale/README.md) or [SAR403](../../03_majors/security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md) |
| AI Red Team Engineer | Authorised adversarial testing of models and AI products; findings into tests | [OFF403](../../03_majors/ethical_hacking_offensive_security/year_4/OFF403_ai_and_llm_red_teaming/README.md) plus OV05A |
| AI Safety / Responsible AI Engineer | Harm measurement, oversight design, safety cases, release gates | OV05B P3 |
| Model Evaluation Engineer | Evaluation infrastructure for quality, safety and security | [AIE305](../../03_majors/ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md) plus OV05B |
| AI Governance Engineer | Inventories, framework mappings, evidence automation, audits and regulatory classification | OV05B plus [PRO301](../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/README.md) |
| Research engineer in AI safety or security | Evaluation science, injection-resistant design, interpretability for oversight | [AIE501](../../03_majors/ai_engineering/year_5/AIE501_frontier_seminar_long_horizon_autonomous_agents/README.md) and a thesis |

## Sources

All checked October 2026.

- OWASP GenAI Security Project, Top 10 for LLM Applications 2025 — https://genai.owasp.org/llm-top-10/ ; Top 10 for Agentic Applications (9 Dec 2025) — https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
- NIST AI 100-2 E2025, *Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations* — https://csrc.nist.gov/pubs/ai/100/2/e2025/final ; NIST AI Risk Management Framework — https://www.nist.gov/itl/ai-risk-management-framework
- CISA and international partners, *Careful adoption of agentic AI services* (2026) — https://www.cisa.gov/news-events/news/cisa-us-and-international-partners-release-guide-secure-adoption-agentic-ai
- European Commission, AI Act regulatory framework and timeline — https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
- Press Information Bureau, India AI Governance Guidelines (5 Nov 2025) — https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc2025115685601.pdf
- Course prerequisites and paths: [`catalog.json`](../../catalog.json)

_Last reviewed: 2026-10_
