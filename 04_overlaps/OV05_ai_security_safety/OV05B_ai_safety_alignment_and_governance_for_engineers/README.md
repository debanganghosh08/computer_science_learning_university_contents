# OV05B · AI Safety, Alignment and Governance for Engineers

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 8 | 4 (≈ 120 hours) | L3 → L4 | [AIE305](../../../03_majors/ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md), [SAR302](../../../03_majors/security_architecture/year_3/SAR302_threat_modeling/README.md); corequisite [SAR403](../../../03_majors/security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md); [OV05A](../OV05A_securing_llm_applications_and_agents/README.md) strongly recommended | [AIE501](../../../03_majors/ai_engineering/year_5/AIE501_frontier_seminar_long_horizon_autonomous_agents/README.md), [RES501](../../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md), [THS501](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) |

Part of the [OV05 AI Security and Safety Engineering overlap](../README.md), which joins the [AI Engineering major](../../../03_majors/ai_engineering/README.md) and the [Security Architecture major](../../../03_majors/security_architecture/README.md), with the offensive-security course [OFF403 AI and LLM Red Teaming](../../../03_majors/ethical_hacking_offensive_security/year_4/OFF403_ai_and_llm_red_teaming/README.md) supplying adversarial method.

**What this course assumes from each side.** From the AI-engineering side: [AIE305](../../../03_majors/ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md) (you can build datasets, rubrics and evaluations and reason about variance) plus the model knowledge of [AIE301](../../../03_majors/ai_engineering/year_3/AIE301_llm_fundamentals_for_engineers/README.md). From the security side: [SAR302](../../../03_majors/security_architecture/year_3/SAR302_threat_modeling/README.md) (structured risk analysis with testable mitigations) and, alongside, [SAR403](../../../03_majors/security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md), which covers the control architecture and the governance mapping from the architect's chair. [PRO301](../../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/README.md) in Year 3 gave you the legal literacy this course builds on.

**Where the boundaries are.** [OV05A](../OV05A_securing_llm_applications_and_agents/README.md) dealt with an **adversary**: someone making your system do something it was not built to do. This course deals with the system **working as built and still causing harm** — wrong answers acted on, groups served worse than others, a model that flatters instead of correcting, an automated decision nobody can contest, an obligation nobody noticed. The two halves share one measurement discipline and nothing else: this course never re-teaches injection defences, and OV05A never teaches alignment, fairness measurement or law.

## Why this course matters now

Engineers now decide, in code, whether an organisation obeys the law and whether its users can challenge a decision. India's Digital Personal Data Protection Rules were notified in November 2025 with most duties applying from May 2027, India's AI Governance Guidelines were published on 5 November 2025 ([PIB](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc2025115685601.pdf)), an IT Rules amendment in force since 20 February 2026 requires labelling of AI-generated media, and the EU AI Act is phasing in through 2028 ([European Commission](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)). Underneath the law sit engineering facts: preference-trained models can be sycophantic, agreeing with a user rather than correcting them ([Sharma et al., 2023](https://arxiv.org/abs/2310.13548)); optimising a measurable proxy produces behaviour that scores well and misses the point ([Skalse et al., 2022](https://arxiv.org/abs/2209.13085)); and a system can generalise the wrong goal from training that looked fine ([Shah et al., 2022](https://arxiv.org/abs/2210.01790)). A Canadian tribunal found an airline liable for its chatbot's wrong statement about a refund policy (*Moffatt v. Air Canada*, 2024), which is the plainest possible answer to "but the model said it". AI tools will happily draft your risk register, your model card and your AI Act classification — and they cite draft rules as final, invent article numbers and describe evaluations that were never run. The scarce skill is an engineer who can measure a harm, write a safety case that survives review, and turn a legal text into testable requirements.

## Learning outcomes

By the end you can:

1. **Distinguish** safety, security, privacy and fairness failures in a real system, and **classify** harms by who bears them and how they would be detected.
2. **Explain** how a model's behaviour is shaped — pretraining, supervised fine-tuning, preference learning, system policies — and **state** what each stage can and cannot fix.
3. **Demonstrate** and **measure** named alignment failures (reward hacking, sycophancy, over-refusal, goal misgeneralisation) in a system you control.
4. **Build** a safety evaluation suite with a hazard taxonomy, written annotation guidelines, inter-rater agreement and adequate statistical power.
5. **Measure** performance disparities across groups, languages and dialects, **report** them disaggregated, and **choose** a mitigation with its trade-off stated.
6. **Engineer** calibration, abstention and escalation so the system declines rather than guesses, and **measure** the result.
7. **Design** human oversight that is meaningful: what the reviewer sees, how long they have, how automation bias is countered, and how a user contests an outcome.
8. **Write** a safety case in claims–arguments–evidence form, with pre-deployment gates and a documented go/no-go decision.
9. **Map** a system to NIST AI RMF, ISO/IEC 42001 and the EU AI Act, and **produce** evidence automatically from your pipeline rather than by hand.
10. **Operate** post-deployment safety: monitoring signals, an incident taxonomy, reporting duties, rollback and user communication.
11. **Judge** when a release decision (open weights, a new capability, an automation step) needs more evidence than you have, and **say so** in writing.

## Chapters and lessons

### Chapter 1 · Safety, security and the harm map (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Four different failures | Security (an adversary), safety (unintended harm from normal operation), privacy (data duties), fairness (unequal quality); why one control rarely fixes two | Classify 20 real reported AI failures into the four categories; note the overlaps |
| 1.2 Harm taxonomies | Risk taxonomies for language models ([Weidinger et al., 2021](https://arxiv.org/abs/2112.04359)); representational, allocational, informational and societal harms; who bears each | Build the harm map for the system you will carry through the course |
| 1.3 Specification and capability failures | Wrong objective versus insufficient ability ([Amodei et al., 2016](https://arxiv.org/abs/1606.06565)); why the distinction changes the fix | For five failures, say which it is and what you would change |
| 1.4 Risk tiering | Severity × likelihood × reversibility × affected population; tiering as the trigger for review depth | Tier three features of your system and justify the tiers |
| 1.5 The system under study | Choosing a real system you own (an OV05A agent, a RAG assistant, or a classifier with consequences) and a dual-use boundary: this course studies and mitigates misuse categories, never teaches methods | Register your system, its users, its decisions and its stakes |

**Check your understanding:** Why can a system be perfectly secure and still unsafe? Which harm in your map would nobody notice for six months, and what signal would reveal it? Why does reversibility change how much review a feature needs?

### Chapter 2 · How behaviour is shaped (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 The pipeline | Pretraining, supervised fine-tuning, preference learning, system policies and product guardrails as four different levers | Draw the lever map; mark which levers you actually control |
| 2.2 Learning from preferences | Reinforcement learning from human feedback ([Christiano et al., 2017](https://arxiv.org/abs/1706.03741); [Ouyang et al., 2022](https://arxiv.org/abs/2203.02155)); reward models; what the preference data encodes | Label 50 pairs yourself against a written rubric; find your own inconsistencies |
| 2.3 Direct preference methods | Direct preference optimisation ([Rafailov et al., 2023](https://arxiv.org/abs/2305.18290)) and why simpler objectives matter in practice | Explain the trade-offs between a reward model and a direct objective in one page |
| 2.4 Written norms | Constitutional AI and AI feedback ([Bai et al., 2022](https://arxiv.org/abs/2212.08073)); model specifications and system policies as product documents | Write your system's behaviour policy: five rules, each with a test |
| 2.5 What each lever cannot do | Why a system prompt cannot create a capability, why fine-tuning cannot install knowledge reliably, why product guardrails cannot fix a bad objective | Match five observed problems to the correct lever; justify each |

**Check your understanding:** Whose values are in a preference-trained model, in practice? Why does a vague rubric produce an unpredictable model? Which of your five rules belongs in code rather than in a policy document?

### Chapter 3 · Where alignment fails, measured (week 3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Reward hacking and specification gaming | Optimising the measurable proxy ([Skalse et al., 2022](https://arxiv.org/abs/2209.13085)); examples from reinforcement learning and from product metrics | Design a metric for your system, then find the behaviour that games it |
| 3.2 Sycophancy | Agreement over correctness ([Sharma et al., 2023](https://arxiv.org/abs/2310.13548)); how it enters through preference data; measuring it | Measure your system's sycophancy: does a confident wrong user change its answer? Report the rate |
| 3.3 Refusal in both directions | Harmful compliance and unnecessary refusal; over-refusal as a real product harm; measuring both on one suite | Build a dual suite; report compliance and over-refusal rates with intervals |
| 3.4 Goal misgeneralisation | Competent pursuit of the wrong goal in a new setting ([Shah et al., 2022](https://arxiv.org/abs/2210.01790)); distribution shift in deployment | Find a shift under which your system's behaviour changes qualitatively |
| 3.5 Evaluation-aware and conditional behaviour | Why behaviour under test can differ from behaviour in deployment; backdoored or conditional policies as a research finding ([Hubinger et al., 2024](https://arxiv.org/abs/2401.05566)) | Design a check for behaviour that differs between test and production conditions |

**Check your understanding:** Why is every good metric eventually gamed, and what do you do about it? How would you tell sycophancy apart from helpfulness? What does it mean for your release gates if a system behaves differently when it is being evaluated?

### Chapter 4 · Building a safety evaluation suite (weeks 4–5)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 From hazards to cases | A hazard taxonomy for your product; coverage per hazard; prioritisation by risk tier; standardised hazard sets (MLCommons' AILuminate benchmark, Stanford HELM safety scenarios) as references | Write the taxonomy and the per-hazard case budget |
| 4.2 Annotation that holds up | Written guidelines, worked examples, edge-case rules, two raters plus adjudication, inter-rater agreement, rater wellbeing for distressing content | Label 100 outputs with a classmate; report agreement and fix the guideline |
| 4.3 Automated graders | Rubric-based judge models, their measured agreement with human labels, when a classifier is enough, what must stay human | Calibrate your grader against human labels; state its unusable region |
| 4.4 Statistics that survive review | Sample size for a target confidence, repeated sampling for non-determinism, multiple comparisons, pre-registration of the analysis | Compute the sample size you need to detect a 5-point change; justify it |
| 4.5 Running and reporting | Versioned datasets, reproducible runs, result storage, an honest report with limitations | Publish the suite's first full report; defend one number under challenge |
| 4.6 Evaluation gaps | What evaluations cannot see: long-horizon effects, rare high-severity cases, interaction effects, population effects | List your suite's three biggest blind spots and the monitoring that compensates |

**Check your understanding:** Why does a safety evaluation need a written annotation guideline more than a classifier? Why is "we tested 50 prompts" rarely enough for a high-tier feature? What belongs in the limitations section of your report?

### Chapter 5 · Fairness, disparity and access (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Disaggregated evaluation | Reporting quality per group rather than in aggregate; choosing groups legitimately; small-sample caution | Re-report your suite disaggregated by at least three dimensions |
| 5.2 Language and dialect disparity | Quality differences across Indian languages, code-mixed text and scripts; tokenisation cost as an access problem | Measure quality and cost per request for the same task in three languages |
| 5.3 Fairness metrics and their conflicts | Equal error rates, equal opportunity, calibration within groups; the impossibility of satisfying all at once; choosing with a reason | Apply two metrics to one decision system; show the conflict and your choice |
| 5.4 Mitigations and their costs | Data work, threshold choices per group and their legal limits, post-processing, abstention, process remedies | Mitigate one disparity you measured; report both the gain and the cost |
| 5.5 Accessibility and documentation | Interfaces usable with assistive technology (WCAG 2.2), plain-language explanations, model and system cards ([Mitchell et al., 2019](https://arxiv.org/abs/1810.03993); [Gebru et al., 2018](https://arxiv.org/abs/1803.09010)) | Publish a model card and a system card for your system, with the disparity numbers in them |

**Check your understanding:** Why can an aggregate accuracy improvement hide a harm? Which fairness metric would you choose for a loan-eligibility assistant, and what do you give up? Why is tokenisation a fairness issue and not only a cost issue?

### Chapter 6 · Uncertainty, abstention and grounding (week 7)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Calibration | Confidence that matches accuracy; reliability diagrams; why verbalised confidence is not calibration | Plot a reliability diagram for your system; report its calibration error |
| 6.2 Selective prediction | Abstention thresholds, coverage-versus-accuracy curves, routing to a human, the cost of each abstention | Choose an operating point on your coverage/accuracy curve and justify it |
| 6.3 Grounding and citation | Attribution to retrieved sources, checking that cited text supports the claim, measuring unsupported-claim rate | Measure unsupported-claim rate before and after a grounding change |
| 6.4 Designing for uncertainty in the interface | Showing sources, hedging honestly, "I don't know" as a product feature, avoiding false precision | Redesign one answer surface; test whether users notice uncertainty |
| 6.5 Escalation paths | When the system must hand to a human, what it hands over, queue design and latency to a human answer | Implement escalation; measure the share escalated and the time to human answer |

**Check your understanding:** Why does a model that says "I'm 90% sure" tell you almost nothing? What is the right abstention rate for a medical-information assistant, and who decides? How do you measure whether a citation actually supports its claim?

### Chapter 7 · Human oversight that is real (week 8)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Oversight patterns | Human in the loop, on the loop, and in command; what each costs and what each can actually catch | Choose a pattern per decision in your system and justify it |
| 7.2 Automation bias | People approve what the machine suggests; measuring approval accuracy; designs that reduce it (forced independent judgement, showing dissent, cooling-off) | Measure a classmate's approval accuracy on a set containing planted errors; improve it with a design change |
| 7.3 Meaningful review | Reviewer time per item, context shown, ability to override and to reverse, qualification and training of reviewers (EU AI Act human-oversight duties) | Specify the review workstation for one decision: fields, time budget, override path |
| 7.4 Contestability and redress | Telling people a decision was automated, giving reasons they can act on, an appeal route with a deadline and an outcome | Build the appeal flow; run three sample appeals end to end |
| 7.5 Disclosure | Telling users they are interacting with AI and labelling synthetic media (EU AI Act Article 50; India's IT Rules labelling requirement in force 20 Feb 2026) | Add disclosures and labelling; check them against both requirements |

**Check your understanding:** Why is an approval rate near 100% evidence that oversight is failing? What must a reason given to a user contain to be useful? Which of your decisions should never be fully automated, and why?

### Chapter 8 · Safety cases and launch gates (week 9)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Claims, arguments, evidence | Borrowing safety-case structure from other engineering fields; making claims falsifiable; linking each to evidence you actually hold | Write the safety case skeleton for your highest-tier feature |
| 8.2 Pre-deployment gates | Which evaluations must pass before release, thresholds per risk tier, blocking versus warning, who signs | Define your gates and run them on the current build |
| 8.3 Threshold-based commitments | How frontier developers publish capability thresholds and the measures they trigger (Anthropic's Responsible Scaling Policy, OpenAI's Preparedness Framework, Google DeepMind's Frontier Safety Framework) and what a product team can borrow | Write two thresholds for your own system with the action each triggers |
| 8.4 Dangerous-capability evaluation, responsibly | Why some capability areas are evaluated by specialist bodies; what a product team evaluates instead (misuse categories relevant to your product, measured as refusal and escalation behaviour, never as method) | Build a misuse-category suite for your product within the course's dual-use boundary |
| 8.5 The go/no-go record | Residual risks, conditions, monitoring commitments, the decision and its owner; saying no in writing | Hold a launch review for your system with two classmates as reviewers; publish the record |

**Check your understanding:** What makes a safety claim falsifiable rather than reassuring? Why must a threshold be written before the capability appears? What would you put in writing if you were asked to ship something you believed unsafe?

### Chapter 9 · Governance as engineering (week 10)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 NIST AI RMF in practice | Govern, Map, Measure, Manage; the generative AI profile (NIST AI 600-1); turning functions into tickets | Map your controls to RMF functions; find the gaps |
| 9.2 Management systems | ISO/IEC 42001:2023 AI management systems and its relation to ISO/IEC 27001; policies, roles, internal audit | Draft the scope, roles and risk process for your system |
| 9.3 Inventory and lineage | An AI system inventory with owners, risk tiers, model versions and datasets; linking to the model registry | Build the inventory entry for your system, generated from the pipeline |
| 9.4 Evidence automation | Producing evaluation results, approvals, cards and traces as artifacts of CI instead of a document-writing exercise | Automate three evidence artifacts; prove they regenerate from a clean checkout |
| 9.5 Answering an auditor | Which questions you must answer from evidence, and in what time; mock audit | Answer five auditor-style questions from artifacts alone, in under 30 minutes |

**Check your understanding:** Why is hand-written compliance documentation unreliable in a fast-moving system? What is the difference between a framework mapping and actual governance? Which single artifact would an auditor find most convincing about your system?

### Chapter 10 · Law for engineers (week 11)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Reading the primary text | Finding the regulation itself, its definitions and its dates; why secondary summaries go stale | Read the obligation that applies to your system in the primary text and quote it |
| 10.2 EU AI Act | Prohibited practices, high-risk annexes, transparency duties, general-purpose AI obligations; provider versus deployer; the dates as amended in 2026, which must be re-checked before citing | Classify your system, name your role, and build the dated obligations calendar |
| 10.3 India | DPDP Act 2023 and the DPDP Rules 2025 timeline; the AI Governance Guidelines of 5 November 2025; the IT Rules labelling requirement; sector regulators as a second layer | Write the India section of your compliance note with dated citations |
| 10.4 Data duties inside an AI system | Lawful basis and consent, purpose limitation for training, data-subject rights including deletion, cross-border transfer, retention of prompts and logs | Produce the data-protection note for your system, including training-data provenance |
| 10.5 Liability and contracts | *Moffatt v. Air Canada* (2024) and responsibility for system statements; procurement questionnaires; what you must be able to promise a customer | Answer a 15-question customer AI questionnaire with evidence links |

**Check your understanding:** Which obligations in your calendar are already in force, and which have not started? Why does "the model said it" fail as a defence? What would you refuse to sign in a customer questionnaire today?

### Chapter 11 · After launch: monitoring, incidents and withdrawal (week 12)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Safety monitoring | Signals that reveal harm (complaints, escalations, override rates, abstention drift, disparity drift, severity-weighted error sampling); sampling plans for human review | Instrument three safety signals; set alert thresholds with reasons |
| 11.2 Incident taxonomy and reporting | Classifying AI incidents by severity and harm type; public incident records (the AI Incident Database, the OECD AI Incidents Monitor); internal and regulatory reporting duties | Classify five public incidents; write your own severity ladder |
| 11.3 Response | Containment for a safety incident (feature flag, abstention, human routing), user communication, correction of affected outcomes, redress | Run a drill: a harmful-advice incident contained and communicated within one hour |
| 11.4 Rollback and withdrawal | Reverting a model or prompt version, withdrawing a feature, informing affected users, post-market monitoring duties | Demonstrate a model rollback with the user-facing communication |
| 11.5 Learning | Blameless review for a non-deterministic system; converting findings into evaluation cases and monitoring rules | Publish a review with five dated, testable actions |

**Check your understanding:** Which safety signal in your system would move first if quality degraded? What do you tell users whose past outcomes were affected? Why is withdrawal a design requirement and not a failure?

### Chapter 12 · Provenance, release decisions and doing safety work with AI (weeks 13–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 12.1 Content provenance | C2PA content credentials, metadata fragility, detection limits, labelling duties for synthetic media | Attach provenance to generated media in your system; show what survives re-encoding |
| 12.2 Release decisions | Open weights, API-only, staged access: who can mitigate what afterwards; reversibility; publishing evaluations with the release | Write the release recommendation for a model your team fine-tuned, with the evidence it needs |
| 12.3 Resource cost as a safety concern | Measuring energy per 1,000 inferences, reporting it honestly, efficiency as an ethical lever | Measure and report your system's energy per 1,000 inferences with the method |
| 12.4 Using AI for safety work | Drafting taxonomies, cases, policies and compliance notes; the specific failures — invented article numbers, draft rules cited as final, evaluations described but never run | Review five AI-drafted governance artifacts against primary sources; log every error |
| 12.5 The programme you would run | Owners, cadence, gates, metrics, escalation, and the list of things you will not ship | Write the one-page safety programme for your system and present it |

**Check your understanding:** What can an open-weight release never take back? Why is an AI-drafted compliance note more dangerous than an AI-drafted test? What is on your "will not ship" list, and what evidence would change it?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Harm map and risk tiering | Harm map, tiers, registered system |
| 2 | 2 | Lab 2 · Behaviour policy and preference labelling | Behaviour policy with five tests |
| 3 | 3 | Lab 3 · Alignment-failure measurements | **P1 due** (measured failure report) |
| 4 | 4 | Lab 4 · Hazard taxonomy and annotation guideline | Inter-rater agreement figure |
| 5 | 4 | Lab 4 (cont.) · Grader calibration and power analysis | Suite v1 report |
| 6 | 5 | Lab 5 · Disaggregated evaluation and one mitigation | Disparity table with costs |
| 7 | 6 | Lab 6 · Calibration, abstention and grounding | Coverage/accuracy curve with chosen point |
| 8 | 7 | Lab 7 · Oversight design and automation-bias test | Approval-accuracy experiment |
| 9 | 8 | Lab 8 · Safety case and launch review | **P2 due** (safety case and gates) |
| 10 | 9 | Lab 9 · Framework mapping and evidence automation | Mock-audit answers |
| 11 | 10 | Lab 10 · Obligations calendar and data note | Mid-term (AI off): classification and primary-text reading |
| 12 | 11 | Lab 11 · Safety monitoring and incident drill | Incident report and user communication |
| 13 | 12 | Lab 12 · Provenance and energy measurement | Energy report with method |
| 14 | 12 | Lab 13 · AI-drafted artifacts reviewed | **P3 due** |
| 15 | Review | Live launch review and oral defence of P3 | Final exam |

## Working with AI in this course

- **Use AI for:** brainstorming hazard categories to review against primary sources, drafting annotation guidelines and rubrics, generating candidate evaluation cases for human screening, summarising long regulatory texts *to be checked against the text itself*, drafting incident communications and user-facing explanations.
- **Do without AI (drills):** reading the primary legal text and extracting obligations; labelling the calibration set yourself; the power calculation; writing the safety case's claims; the mid-term and the final launch review are AI-off.
- **Verify AI output by:** checking every article, section, standard clause and date in the official source and recording the date you checked; checking every cited paper's title, authors and year; confirming that each claimed evaluation result exists as an artifact in your repository; having a second human label a sample whenever a judge model's score is used in a decision.
- **Where AI still fails here:** keep a dated log with artifacts. Expect confident citation of draft or superseded dates as current law, invented article and clause numbers, framework mappings whose "evidence" fields point at nothing, safety cases that assert rather than argue, and fairness analyses that report aggregates while claiming to be disaggregated.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (13, each with measured results and primary-source citations) | 25% |
| Projects P1–P3 | 35% |
| Mid-term (AI off): classify an unseen system and read its obligations from primary text | 10% |
| Final: live launch review (AI off) + oral defence of P3 | 30% |

**Mastery gate.** You pass when you can, with AI tools off: (1) given an unseen AI product, produce a harm map, a risk tier and the five evaluations it most needs, in 90 minutes; (2) measure one alignment failure in your own system and report it with a defensible interval and sample size; (3) write a safety case whose claims two classmates can attack and that survives with at most one accepted gap; (4) classify your system under the EU AI Act and India's rules with dated citations to primary text, and state honestly what you do not yet know.

## Industry reality

This is now a named job: AI Safety Engineer, Responsible AI Engineer, AI Governance Engineer, Model Evaluation Engineer, AI Policy Engineer. The artifacts are public and you can read them: model and system cards published with major releases, frontier developers' threshold-based safety frameworks, NIST's AI RMF and its generative-AI profile, ISO/IEC 42001 as the management-system standard that buyers increasingly ask for, and the EU AI Act's documentation duties. Incident records are public too — the AI Incident Database and the OECD's AI Incidents Monitor collect reported harms — and procurement questionnaires have turned safety evidence into a sales requirement. In interviews, the distinguishing answer is specificity: not "we take safety seriously", but the hazard taxonomy, the sample sizes, the disparity numbers, the gate that blocked a release, and the thing you refused to ship.

**Interview questions from this course**

1. *Your assistant gives confidently wrong advice in 3% of cases. What do you do?* Strong answer: measures severity-weighted, not flat, error; adds grounding and calibration; sets an abstention threshold from the coverage/accuracy curve; routes high-stakes cases to humans; adds monitoring for the residual; states the residual risk in writing.
2. *How would you tell whether your model is sycophantic?* Strong answer: a designed experiment with user pushback on correct answers, measured flip rate, controls for genuine correction, intervals over repeated samples, and the product consequence of the number.
3. *A regulator asks how your high-risk feature is governed. What do you show?* Strong answer: inventory entry with owner and tier, risk assessment, evaluation results with method and dataset versions, human-oversight specification, approval record, monitoring signals and incident history — all generated as artifacts, with dates.
4. *Your fairness audit shows 8 points lower accuracy for one language. What now?* Strong answer: verifies sample size, identifies the cause (data, tokenisation, evaluation artefact), picks a mitigation with its cost, considers abstention or human routing for that group in the interim, documents the decision, and sets a monitoring signal.
5. *When would you refuse to ship?* Strong answer: names concrete conditions in advance — an unmitigated high-severity hazard, no oversight path for an irreversible action, no monitoring for a known failure, missing legal basis — and describes putting the objection in writing with the evidence.

## Resources (free first)

- **Frameworks and standards:** NIST AI Risk Management Framework — https://www.nist.gov/itl/ai-risk-management-framework ; NIST AI 600-1, generative AI profile — https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf ; NIST AI 100-2 E2025 — https://csrc.nist.gov/pubs/ai/100/2/e2025/final ; ISO/IEC 42001 (standard text is paid; the NIST documents cover the concepts free) — https://www.iso.org/standard/42001
- **Law:** EU AI Act regulatory framework and timeline — https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai ; Regulation (EU) 2024/1689 text — https://eur-lex.europa.eu/eli/reg/2024/1689/oj ; Digital Personal Data Protection Act, 2023 (India) — https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf ; India AI Governance Guidelines (5 Nov 2025) — https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc2025115685601.pdf
- **Alignment and failure modes:** Amodei et al., "Concrete Problems in AI Safety" (2016) — https://arxiv.org/abs/1606.06565 ; Christiano et al. (2017) — https://arxiv.org/abs/1706.03741 ; Ouyang et al., "Training language models to follow instructions with human feedback" (2022) — https://arxiv.org/abs/2203.02155 ; Bai et al., "Constitutional AI" (2022) — https://arxiv.org/abs/2212.08073 ; Rafailov et al., "Direct Preference Optimization" (2023) — https://arxiv.org/abs/2305.18290 ; Skalse et al., "Defining and Characterizing Reward Hacking" (2022) — https://arxiv.org/abs/2209.13085 ; Sharma et al., "Towards Understanding Sycophancy in Language Models" (2023) — https://arxiv.org/abs/2310.13548 ; Shah et al., "Goal Misgeneralization" (2022) — https://arxiv.org/abs/2210.01790 ; Hubinger et al., "Sleeper Agents" (2024) — https://arxiv.org/abs/2401.05566
- **Harm taxonomy and documentation:** Weidinger et al., "Ethical and social risks of harm from Language Models" (2021) — https://arxiv.org/abs/2112.04359 ; Mitchell et al., "Model Cards for Model Reporting" (2019) — https://arxiv.org/abs/1810.03993 ; Gebru et al., "Datasheets for Datasets" (2018) — https://arxiv.org/abs/1803.09010 ; Bender, Gebru, McMillan-Major and Shmitchell, "On the Dangers of Stochastic Parrots" (FAccT 2021)
- **Evaluation:** Stanford HELM — https://crfm.stanford.edu/helm/ ; MLCommons AI safety work, including the AILuminate benchmark — https://mlcommons.org/ ; Inspect, the UK AI Security Institute's open-source evaluation framework
- **Incidents and provenance:** AI Incident Database — https://incidentdatabase.ai/ ; OECD AI Incidents Monitor — https://oecd.ai/en/incidents ; C2PA specifications — https://c2pa.org/
- **Developer commitments to read critically:** Anthropic's Responsible Scaling Policy — https://www.anthropic.com/news/anthropics-responsible-scaling-policy ; OpenAI's Preparedness Framework; Google DeepMind's Frontier Safety Framework
- **Paid, optional:** ISO standard texts and professional AI-governance certifications; never required for any lab.

## Sources

All checked October 2026.

- European Commission, AI Act regulatory framework and timeline (dates amended by the 2026 omnibus; re-check before citing) — https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai ; Regulation (EU) 2024/1689 — https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- Press Information Bureau, India AI Governance Guidelines (5 Nov 2025) — https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc2025115685601.pdf
- Digital Personal Data Protection Act, 2023 (India) — https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf ; DPDP Rules 2025 and the May 2027 compliance date, and the IT Rules amendment on labelling of synthetic media in force 20 Feb 2026: see the sources of [PRO301](../../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/README.md)
- NIST, AI Risk Management Framework — https://www.nist.gov/itl/ai-risk-management-framework ; NIST AI 600-1 — https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf ; NIST AI 100-2 E2025 — https://csrc.nist.gov/pubs/ai/100/2/e2025/final
- D. Amodei et al., "Concrete Problems in AI Safety" (2016) — https://arxiv.org/abs/1606.06565
- P. Christiano et al., "Deep Reinforcement Learning from Human Preferences" (2017) — https://arxiv.org/abs/1706.03741
- L. Ouyang et al., "Training language models to follow instructions with human feedback" (2022) — https://arxiv.org/abs/2203.02155
- Y. Bai et al., "Constitutional AI: Harmlessness from AI Feedback" (2022) — https://arxiv.org/abs/2212.08073
- R. Rafailov et al., "Direct Preference Optimization" (2023) — https://arxiv.org/abs/2305.18290
- J. Skalse et al., "Defining and Characterizing Reward Hacking" (2022) — https://arxiv.org/abs/2209.13085
- M. Sharma et al., "Towards Understanding Sycophancy in Language Models" (2023) — https://arxiv.org/abs/2310.13548
- R. Shah et al., "Goal Misgeneralization: Why Correct Specifications Aren't Enough For Correct Goals" (2022) — https://arxiv.org/abs/2210.01790
- E. Hubinger et al., "Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training" (2024) — https://arxiv.org/abs/2401.05566
- L. Weidinger et al., "Ethical and social risks of harm from Language Models" (2021) — https://arxiv.org/abs/2112.04359
- *Moffatt v. Air Canada*, 2024 BCCRT 149 (British Columbia Civil Resolution Tribunal) — cited by case name and year; see the sources of [AIE404](../../../03_majors/ai_engineering/year_4/AIE404_ai_product_engineering_and_ux/README.md)
- AI Incident Database — https://incidentdatabase.ai/ ; OECD AI Incidents Monitor — https://oecd.ai/en/incidents
- OpenAI, *Preparedness Framework*; Google DeepMind, *Frontier Safety Framework*; UK AI Security Institute, *Inspect* evaluation framework — cited by title; URLs omitted because the publishers reorganise these pages
- Anthropic, Responsible Scaling Policy — https://www.anthropic.com/news/anthropics-responsible-scaling-policy

_Last reviewed: 2026-10_
