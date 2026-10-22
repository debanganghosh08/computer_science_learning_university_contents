# OFF401 · Red Teaming, Adversary Emulation and Purple Teaming

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 7 | 4 (≈ 120 hours) | L3 → L4 | [OFF301](../../year_3/OFF301_ethics_law_rules_of_engagement_and_methodology/README.md); [OFF303](../../year_3/OFF303_network_and_infrastructure_security_testing/README.md) and [OFF305](../../year_3/OFF305_reporting_remediation_and_bug_bounty_practice/README.md) strongly recommended | [OFF501](../../year_5/OFF501_frontier_seminar_ai_driven_vulnerability/README.md), [IND401](../../../../05_shared_years_3_to_5/IND401_industry_co_op_studio/README.md), [SEC401 Detection Engineering and Threat Hunting](../../../cybersecurity_defense/year_4/SEC401_detection_engineering_and_threat_hunting/README.md) |

Part of the [Ethical Hacking and Offensive Security (Authorized Testing) major](../../README.md).

**Scope of this course, stated plainly.** The catalogue title is "Red Teaming, Adversary Emulation and Purple Teaming", and the content is scoped to **planning, governance, threat-informed exercise design, detection validation and measurement**. That is deliberate, and it is also how the discipline is taught responsibly: a red team's value comes from its scenario design, its safety engineering, its deconfliction and its findings for the defenders, not from its tooling. This course does **not** teach command-and-control development, implant or payload construction, evasion or anti-detection techniques, credential-theft or lateral-movement tradecraft, or any procedure for reaching systems you are not authorised to test. Those are operational attack instructions and are out of scope across this major. Teams that need them teach them in-house, under contract, to people already inside an authorised engagement.

**What you can do at the end.** Design and govern a threat-informed exercise that a bank or a regulator would accept; run a purple-team programme that measurably improves detection; validate controls against MITRE ATT&CK in your own lab with public detection-validation tooling; measure time to detect and time to contain; and write the exercise report that changes the defenders' roadmap. You practise exclusively in the isolated lab you built in OFF303, extended here, with the blue-team telemetry switched on.

## Why this course matters now

Threat-led exercises are becoming a regulatory expectation rather than a luxury. The EU's DORA regulation requires threat-led penetration testing for significant financial entities, carried out under the ECB's TIBER-EU framework; the Bank of England's CBEST does the same in the UK; SEBI's cyber resilience framework and the RBI's cyber security expectations push Indian regulated entities in the same direction. At the same time the adversary's speed has changed what an exercise must measure. Mandiant's *M-Trends 2026* reports access hand-offs between intrusion groups in as little as 22 seconds and voice phishing as a leading initial vector; Anthropic's November 2025 report on the GTG-1002 campaign described an intrusion in which an AI agent performed 80–90% of the tactical work, which MITRE ATT&CK now tracks as campaign C0062. If an adversary can move in seconds and automate the tedious parts, the only exercises worth running are the ones that answer "would we see it, how fast, and what would we do", which is exactly what purple teaming is for. The scarce professional is not someone with a clever technique; it is someone who can design the scenario from threat intelligence, run it without breaking anything, and hand the defenders a measured, prioritised improvement plan.

## Learning outcomes

By the end you can:

1. **Distinguish** the exercise types — vulnerability assessment, penetration test, red team, purple team, adversary emulation, assumed breach, tabletop, control validation — and **choose** the one that answers a stated question for a given maturity level.
2. **Govern** an exercise: multi-stakeholder authorisation, a control team, white cards, legal and HR boundaries, data-handling rules, deconfliction, abort criteria, and the regulated frameworks' requirements (TIBER-EU, CBEST, DORA).
3. **Build** a threat-informed scenario: from threat intelligence to an emulation plan mapped to MITRE ATT&CK, with objectives, crown jewels, start conditions and success criteria.
4. **Design** safety into an exercise so that the worst plausible outcome is recoverable, and **run** the control-team process that keeps it that way.
5. **Validate detections** at technique level in your own lab using public tooling (Atomic Red Team, MITRE CALDERA), and **measure** coverage honestly rather than by counting rules.
6. **Run** a purple-team cycle: hypothesis, emulation, observation, rule development, retest, with the blue team in the room.
7. **Measure** an exercise: time to detect, time to triage, time to contain, control efficacy, coverage change, and the metrics that mislead.
8. **Map** findings to defensive frameworks — ATT&CK, MITRE D3FEND countermeasures, MITRE Engage for adversary engagement — and **write** the report that changes the detection and architecture roadmap.
9. **Handle** the human dimension ethically: social-engineering consent and duty of care to employees, what the published evidence says about awareness training, and how to run people-focused exercises without harming people.
10. **Assess** how AI changes both sides: documented adversary use of AI, AI-assisted defence, and what that means for scenario design and for the detection backlog.

## Chapters and lessons

### Chapter 1 · What exercises are for (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 The question behind the exercise | Assessments find weaknesses; red teams test assumptions; purple teams build capability; tabletops test decisions. Matching the exercise to the maturity level | For six organisations at different maturities, choose the exercise and justify it |
| 1.2 Why immature organisations should not buy a red team | If basic controls, inventory and monitoring are missing, the exercise will succeed and teach nothing; the readiness checklist | Write a readiness checklist and apply it to two described organisations |
| 1.3 Objectives, not findings | Flag-based objectives tied to business impact ("can a customer database be read from a developer laptop?"); crown-jewel analysis | Derive three objectives from a business risk register |
| 1.4 The boundary of this course | Planning, governance, emulation design, detection validation, measurement; why tradecraft is not taught here and where it is learned under contract | Write your own statement of scope for exercise work |

**Check your understanding:** Why does a red team that always wins indicate a wasted budget? What does "test assumptions" mean in practice? Which exercise would you recommend to a company with no central logging, and why?

### Chapter 2 · Governance, law and regulated frameworks (weeks 2–3)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Authorisation at exercise scale | Who must sign: board or executive sponsor, system owners, third-party providers, HR for people-focused activity; what each signature authorises | Build the authorisation matrix for a multi-system exercise |
| 2.2 The control team | Its composition and powers, the single deconfliction channel, white cards, "is this you?" checks, the record it keeps, who can stop the exercise | Write the control-team charter and the deconfliction protocol |
| 2.3 Boundaries and prohibitions | No destructive action, no production data exfiltration, no deception of individuals beyond approved scope, no physical entry without separate authority, fragile and safety-critical systems excluded | Write the prohibition list and the justification for each item |
| 2.4 Regulated frameworks | TIBER-EU (ECB) and CBEST (Bank of England) structure: threat intelligence provider, red team provider, white team, testing phases, closure; DORA's threat-led testing duties; India: SEBI's cyber resilience framework and RBI expectations for regulated entities | Compare two frameworks' governance requirements in a table |
| 2.5 Data and legal risk | Engagement data classification, encryption and destruction, duties under India's DPDP Act and the GDPR, incident-reporting duties that your own activity can trigger (CERT-In's six-hour rule), liability and insurance | Write the engagement data-handling schedule and the reporting-trigger note |

**Check your understanding:** Why does a red team exercise need a control team that can stop it instantly? What does a white card do, and when should one be issued? Which part of your own activity could trigger a regulatory incident report, and how do you prevent that?

### Chapter 3 · Threat-informed scenario design (weeks 4–5)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 From intelligence to scenario | Priority intelligence requirements, relevant threat profiles for the sector and geography, public reporting as the source; why generic scenarios teach little | Build a threat profile for one Indian sector from public reporting |
| 3.2 ATT&CK as a planning language | Tactics, techniques, sub-techniques; ATT&CK v19 (April 2026) and its structure; groups, software and campaigns; the limits of technique counting | Select and justify 15 techniques for your scenario, with sources |
| 3.3 Emulation plans | The Center for Threat-Informed Defense's published adversary emulation plans and how to read one; writing your own plan: phases, behaviours, expected observables | Write a phase-by-phase emulation plan at behaviour level |
| 3.4 Start conditions | Assumed breach, insider-perspective, external-only; why assumed breach usually buys more learning per rupee | Choose a start condition for three scenarios and defend each |
| 3.5 Success criteria and instrumentation | What counts as success for the red team, for the blue team and for the exercise; what must be logged to answer the question | Define the measurement plan before the exercise exists |

**Check your understanding:** Why does an emulation plan describe behaviours rather than tools? Why is "we got domain admin" a weak result? What must you instrument before day one to be able to measure time to detect?

### Chapter 4 · Safety engineering for exercises (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Blast radius | Thinking in worst plausible outcomes; identifying irreversible actions in advance and removing them from the plan | Blast-radius analysis for a planned exercise with mitigations |
| 4.2 Change control | Recording every change made, reversibility, cleanup criteria, artefacts left behind and their removal, proof of cleanup | Write the change and cleanup register, then prove a clean lab |
| 4.3 Fragile environments | Industrial control and safety systems, medical devices, legacy embedded systems, shared hosting; the "model, do not touch" principle | Write the exclusion policy and the alternative evidence for excluded systems |
| 4.4 Exercise incidents | Outage caused by the exercise, a real intrusion discovered mid-exercise, a defender escalating to law enforcement, exercise data leaking | Four one-page playbooks with the first call in each |
| 4.5 Your own operational security | Protecting engagement data and infrastructure, access control within the team, logging your own activity for deconfliction and dispute resolution | Write the team's data and access policy |

**Check your understanding:** Why must irreversible actions be removed at the planning stage rather than avoided in the moment? What happens, in order, when a defender finds evidence of a real intruder during your exercise? Why is proof of cleanup a deliverable?

### Chapter 5 · Purple teaming: the operating model (weeks 7–8)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 What purple teaming is | Red and blue working together by design: hypothesis, emulate, observe, improve, retest; why it outperforms adversarial exercises for building capability | Run one full cycle on a single technique in your lab |
| 5.2 Detection validation tooling | Atomic Red Team tests and MITRE CALDERA used against your own systems to check whether a rule fires; selecting tests that match your threat profile | Validate 15 techniques' detections and record the result per test |
| 5.3 Coverage, honestly | Why a rule's existence is not coverage; ATT&CK Navigator layers, DeTT&CT-style scoring with data-source quality, the "detected in lab, not in production" gap | Produce a coverage layer with a quality score, not a count |
| 5.4 Detection engineering hand-off | Writing the rule, testing it for false positives, tuning, deployment, documentation, ownership; the hand-off contract with the detection team | Write three detections from exercise observations and tune them |
| 5.5 Running the cadence | Weekly or monthly cycles, backlog of techniques, regression of old detections, reporting the trend | Design a 12-week purple-team programme with a measurable goal |

**Check your understanding:** Why does a detection that fires in the lab often fail in production? What is the difference between coverage and visibility? Why does regression testing of old detections matter more as the estate changes?

### Chapter 6 · The blue team's view (week 9)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Telemetry that decides outcomes | Host, identity, network and cloud data sources; what each one can and cannot see; the cost of retention | Score your lab's data sources for quality and coverage |
| 6.2 How an alert becomes a response | Triage, enrichment, escalation, containment decisions, the human factors of alert fatigue | Walk one exercise alert through the full response process |
| 6.3 Deception and engagement | Honeytokens, canary accounts and files, MITRE Engage concepts; the ethics and limits of deception | Deploy three honeytokens in your lab and measure what they catch |
| 6.4 Countermeasure mapping | MITRE D3FEND as the defensive counterpart to ATT&CK; mapping exercise findings to countermeasures and architecture changes | Map your exercise findings to D3FEND and to an architecture backlog |

**Check your understanding:** Which single data source would most improve your lab's detection, and why? Why is time to triage often worse than time to detect? What makes a honeytoken a high-quality signal?

### Chapter 7 · The human dimension, done ethically (week 10)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Consent and duty of care | Who consents to people-focused exercises, what employees are told before and after, avoiding harm, never using distressing pretexts, HR and legal involvement | Write the consent, pretext-approval and debrief policy |
| 7.2 What the evidence says | Lain, Kostiainen and Čapkun's large-scale phishing study (IEEE S&P 2022) and the 2025 IEEE S&P study of embedded phishing training at a large health system, which found very small effects on click rates; implications for what exercises should measure | Write a one-page evidence summary and what you would stop doing |
| 7.3 Better people-focused measures | Reporting rate rather than click rate, time to report, technical controls that remove the decision (phishing-resistant authentication, attachment handling), process controls for voice-based requests | Design a people-focused exercise that measures reporting and process |
| 7.4 Culture and blame | How exercises damage trust, reporting without punishment, debriefing people kindly, telling leadership the truth about the control failure rather than the person | Write the post-exercise communication to staff and to leadership |

**Check your understanding:** Why is click rate a weak metric? Why can an exercise that embarrasses staff make the organisation less safe? Which technical control removes the user's decision entirely, and what does it cost?

### Chapter 8 · Running and reporting an exercise (weeks 11–12)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Execution discipline | Daily control-team sync, the activity log, pausing when something unexpected happens, keeping the measurement plan alive | Run a three-day exercise in your lab with a full control process |
| 8.2 The narrative | Timeline, attack path graph, decision points, what the defenders saw at each step; writing for the blue team's benefit | Produce the narrative and path graph for your exercise |
| 8.3 Findings at every layer | Prevention, detection, response, architecture, process, people; grouping by root cause, prioritising by what reduces adversary options | Write ten findings across all six layers with owners |
| 8.4 Measuring and closing | Time to detect, triage and contain; coverage before and after; the improvement plan; the retest exercise | Produce the measurement report and the retest plan |
| 8.5 Reporting to leadership | Translating exercise outcomes into risk decisions and budget; the single page that gets a detection programme funded | Write the one-page executive outcome |

**Check your understanding:** Why does the narrative matter more than the finding list in an exercise report? What does "reduces adversary options" prioritise differently from CVSS? What does a retest need to be comparable?

### Chapter 9 · AI on both sides of the exercise (weeks 13–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Documented adversary use of AI | Anthropic's GTG-1002 report (November 2025) and ATT&CK campaign C0062; Google's Threat Intelligence Group AI Threat Tracker (November 2025); OpenAI's disruption reports; experimental vs operational use | Build an evidence table: claim, source, status, confidence |
| 9.2 What it changes for scenario design | Speed and scale assumptions, phases that become cheap, the ones that do not; what to measure when an adversary is partly automated | Revise your emulation plan's timeline assumptions with reasoning |
| 9.3 AI in the defender's loop | Alert triage assistance, detection drafting, log summarisation; published evaluations and their error modes; deskilling risk | Measure an assistant on 20 alerts you have already triaged |
| 9.4 Agents as new attack surface | AI agents and automation platforms inside the estate as identities with permissions; prompt injection through content they read; why they belong in the exercise's scope | Threat-model one agent in your lab and add it to the scenario |

**Check your understanding:** Why did Mandiant report that 2025 breaches were not mainly the direct result of AI while Anthropic documented an AI-run campaign? What assumption in your plan changes if the adversary automates reconnaissance? Why is an internal AI agent a target worth including in an exercise?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Exercise selection and readiness | Readiness checklists |
| 2 | 2 | Lab 2 · Authorisation matrix and control-team charter | Charter |
| 3 | 2 | Lab 3 · Framework comparison and data schedule | Comparison table |
| 4 | 3 | Lab 4 · Threat profile and technique selection | Threat profile; **P1 due** |
| 5 | 3 | Lab 5 · Emulation plan and measurement plan | Emulation plan |
| 6 | 4 | Lab 6 · Blast radius, cleanup, incident playbooks | Safety pack |
| 7 | 5 | Lab 7 · Purple-team cycle on one technique | Cycle record |
| 8 | 5 | Lab 8 · Detection validation across 15 techniques | Coverage layer |
| 9 | 6 | Lab 9 · Telemetry scoring and honeytokens | **P2 due** |
| 10 | 7 | Lab 10 · People-focused exercise design and evidence review | Policy and design |
| 11 | 8 | Lab 11 · Three-day exercise with control process | Activity log |
| 12 | 8 | Lab 12 · Narrative, findings, measurement report | Exercise report |
| 13 | 9 | Lab 13 · AI evidence table and assistant measurement | Error table |
| 14 | 9 | P3 retest exercise and leadership debrief | **P3 due** |
| 15 | Review | Oral examination: design and defend an exercise for an unseen organisation | Final exam (AI off) |

## Working with AI in this course

- **Use AI for:** summarising threat reporting into a profile, drafting emulation-plan prose, writing detection rules and validation scripts to be tested, drafting report narrative and executive summaries, and generating report-quality diagrams from your data.
- **Do without AI (drills):** scenario design, the technique selection and its justification, severity and prioritisation of findings, the control-team decisions, the oral examination. The judgement is the product; a generated scenario is a generic scenario.
- **Verify AI output by:** checking every ATT&CK technique identifier, group name and campaign reference against the ATT&CK site; opening every cited report and confirming the claim and the date; testing every generated detection rule in the lab for both firing and false positives; keeping engagement data out of third-party services entirely.
- **Where AI still fails here (show it, do not assume it):** Lab 13 measures it. Assistants invent technique identifiers and group attributions, mis-cite threat reports, and produce detection rules that look plausible and never fire. Anthropic's own report on an AI-run intrusion describes the agent overstating and inventing findings — the same failure mode you must design around when you use one.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs 1–13 | 25% |
| P1 · Exercise governance and scenario pack | 15% |
| P2 · Purple-team programme with measured coverage improvement | 25% |
| P3 · Full exercise, report and retest | 20% |
| Final oral examination (AI off) | 15% |

**Mastery gate.** You pass when you can, without AI tools: (1) take an unseen organisation's description and produce, in four hours, an exercise recommendation with a readiness assessment, an authorisation matrix, a control-team charter, a threat-informed scenario with ATT&CK-mapped objectives, a measurement plan and a safety analysis; (2) validate a set of detections in a lab and report coverage with data-source quality rather than rule counts; (3) show a measured improvement in detection for at least ten techniques across one purple-team cycle, with the rules you wrote and their false-positive behaviour; (4) present an exercise's outcome to a non-technical leadership panel and defend the prioritisation; (5) prove every action in your exercise was authorised, logged, reversible and cleaned up.

## Industry reality

This work is done by internal red teams at banks, large technology companies and government bodies, by consultancies delivering regulated threat-led tests, and increasingly by purple-team or "adversarial emulation" functions inside security engineering organisations. In India, regulated entities under SEBI's cyber resilience framework and the RBI's expectations are the main buyers, alongside large enterprises serving regulated clients. Public anchors used in this course: MITRE ATT&CK (v19, April 2026) with its groups, software and campaigns, including campaign C0062; MITRE CALDERA and Red Canary's Atomic Red Team for detection validation; MITRE D3FEND and MITRE Engage; the Center for Threat-Informed Defense's published adversary emulation plans; TIBER-EU, CBEST and DORA for governance; *M-Trends 2026* for adversary speed and initial vectors; and the published research on phishing-exercise effectiveness.

**Interview questions from this course**

1. *A CISO asks for a red team exercise. What do you ask before agreeing?* Strong answer: what decision will the result inform; readiness (inventory, logging, detection capability, response process); crown jewels and objectives; what is off limits; who can authorise; whether a purple-team programme or an assumed-breach exercise would teach more at this maturity; and the measurement plan.
2. *How do you keep an exercise safe?* Strong answer: remove irreversible actions at planning; exclude fragile and safety-critical systems; control team with stop authority and a single deconfliction channel; white cards; change and cleanup register with proof; incident playbooks; data handling and destruction; your own activity log.
3. *What is the difference between coverage and detection?* Strong answer: coverage is a claim about techniques; detection is a tested behaviour. Validate per technique with tooling in a representative environment, score data-source quality, separate "rule exists", "rule fires in lab", "rule fires in production", "alert reaches an analyst", "analyst acts" — and report the weakest link.
4. *Our phishing simulation click rate is not improving. What do you recommend?* Strong answer: the published evidence shows training effects on click rate are small; move to reporting rate and time to report, and to technical controls that remove the decision (phishing-resistant authentication, attachment and link handling, process controls for voice requests); stop punitive framing; measure the control, not the person.
5. *How would an adversary using AI change your exercise plan?* Strong answer: compress the timeline for reconnaissance, enumeration and summarisation; assume faster hand-offs; measure time to detect against a shorter window; include internal AI agents and automation as identities in scope; cite the documented cases rather than speculating, and state the uncertainty.

## Resources (free first)

- **Frameworks and taxonomies:** [MITRE ATT&CK](https://attack.mitre.org/) · [ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/) · [MITRE D3FEND](https://d3fend.mitre.org/) · [MITRE Engage](https://engage.mitre.org/) · [MITRE ATLAS](https://atlas.mitre.org/) · Center for Threat-Informed Defense adversary emulation plans
- **Validation tooling (own lab only):** [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) · [MITRE CALDERA](https://caldera.mitre.org/)
- **Governance:** ECB, TIBER-EU framework (2018) · Bank of England, CBEST · Regulation (EU) 2022/2554 (DORA) · SEBI's Cybersecurity and Cyber Resilience Framework for regulated entities · [CERT-In](https://www.cert-in.org.in/)
- **Threat reporting:** [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026) · [Anthropic, GTG-1002 report](https://www.anthropic.com/news/disrupting-AI-espionage) · [Google Threat Intelligence Group AI Threat Tracker](https://cloud.google.com/blog/topics/threat-intelligence/threat-actor-usage-of-ai-tools) · [Verizon DBIR](https://www.verizon.com/business/resources/reports/dbir/)
- **Research:** Lain, Kostiainen and Čapkun, "Phishing in Organizations: Findings from a Large-Scale and Long-Term Study", IEEE Symposium on Security and Privacy 2022 · Ho et al., study of embedded phishing training at a large US health system, IEEE Symposium on Security and Privacy 2025 · Alahmadi, Axon and Martinovic, "99% False Positives: A Qualitative Study of SOC Analysts' Perspectives on Security Alarms", USENIX Security 2022
- **Related courses:** [SEC401 Detection Engineering and Threat Hunting](../../../cybersecurity_defense/year_4/SEC401_detection_engineering_and_threat_hunting/README.md) · [SEC402 Digital Forensics and Incident Response](../../../cybersecurity_defense/year_4/SEC402_digital_forensics_and_incident_response/README.md) · [SEC501 Frontier Seminar: Threat Intelligence](../../../cybersecurity_defense/year_5/SEC501_frontier_seminar_threat_intelligence/README.md)

## Sources

All checked 2026-10.

- MITRE ATT&CK, updates April 2026 (v19) — https://attack.mitre.org/resources/updates/updates-april-2026/ ; campaign C0062 — https://attack.mitre.org/campaigns/C0062/
- Anthropic, report on the GTG-1002 espionage campaign (13 Nov 2025), describing an AI agent performing 80–90% of tactical work — https://www.anthropic.com/news/disrupting-AI-espionage
- Google Threat Intelligence Group, *AI Threat Tracker* (Nov 2025) — https://cloud.google.com/blog/topics/threat-intelligence/threat-actor-usage-of-ai-tools
- Google Cloud / Mandiant, *M-Trends 2026* (access hand-offs in 22 seconds; voice phishing as a leading initial vector) — https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026
- ECB, TIBER-EU framework (2018); Regulation (EU) 2022/2554 (DORA), threat-led penetration testing provisions; Bank of England, CBEST
- Lain, Kostiainen and Čapkun, "Phishing in Organizations: Findings from a Large-Scale and Long-Term Study", IEEE S&P 2022
- Red Canary, Atomic Red Team — https://github.com/redcanaryco/atomic-red-team ; MITRE CALDERA — https://caldera.mitre.org/
- MITRE D3FEND — https://d3fend.mitre.org/ ; MITRE Engage — https://engage.mitre.org/

_Last reviewed: 2026-10_
