# OFF305 · Reporting, Remediation and Bug Bounty Practice

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 3 · 6 | 4 (≈ 120 hours) | L2 → L3 | [CS213 Security Foundations](../../../../02_year_2_core_computer_science/semester_4/CS213_security_foundations/README.md) (catalogue prerequisite); [OFF301](../OFF301_ethics_law_rules_of_engagement_and_methodology/README.md) and at least one of [OFF302](../OFF302_web_application_security_testing/README.md), [OFF303](../OFF303_network_and_infrastructure_security_testing/README.md), [OFF304](../OFF304_cloud_and_container_security_testing/README.md) strongly recommended, since this course reports their findings | [OFF401](../../year_4/OFF401_red_teaming_adversary_emulation_and_purple/README.md), [OFF404](../../year_4/OFF404_vulnerability_research_secure_code_review/README.md), [IND401](../../../../05_shared_years_3_to_5/IND401_industry_co_op_studio/README.md) |

Part of the [Ethical Hacking and Offensive Security (Authorized Testing) major](../../README.md).

**What this course is.** The report is the product. A finding nobody fixes is worth nothing, and a report that cannot be reproduced damages your credibility permanently. This course teaches the written and human half of security testing: evidence, severity, remediation that developers accept, retesting, programme metrics, vulnerability disclosure programmes, and participating in bug bounty programmes lawfully and profitably.

**Scope note.** Bug bounty practice here means working **inside a program's published scope**: reading the policy as the contract it is, staying within it, writing submissions that triage teams accept, handling duplicates and disputes professionally, and respecting disclosure terms. The course does not teach exploitation technique, and no lab asks you to test any system outside your own lab, a licensed platform, or a program that has invited testing in writing.

## Why this course matters now

Two pressures meet in this course. First, defenders are drowning in findings: NIST reported in April 2026 that CVE submissions grew 263% between 2020 and 2025 and narrowed which records it enriches, which means the work of deciding what matters has moved to the people writing and receiving reports. Second, AI has made it trivial to generate plausible security text, and maintainers are paying for it: the curl project's maintainer Daniel Stenberg has described in public how AI-generated, unverifiable vulnerability reports consume maintainer time, and in 2025 he said the volume forced changes to how the project accepts submissions. The consequence is that evidence and reproducibility, not volume, now decide whether a report is read. A tester who writes findings a developer can fix in an afternoon, rates severity honestly under pressure, verifies the fix, and runs a disclosure process by the standards (ISO/IEC 29147 and 30111) is more valuable than one who finds more bugs.

## Learning outcomes

By the end you can:

1. **Write** a finding that a developer can reproduce, understand and fix without asking you a question, including the root cause and both the local and the structural fix.
2. **Produce** a full engagement report: executive summary, methodology and coverage, findings by business risk, systemic observations, remediation plan, residual risk and what was not tested.
3. **Collect and handle** evidence lawfully: minimisation, redaction, encryption, retention and destruction, under India's DPDP Act 2023 and the GDPR where it applies.
4. **Rate** severity with CVSS v4.0, temper it with EPSS, CISA KEV and business context, and **defend** a rating under commercial pressure.
5. **Run** the remediation workflow: tickets, owners, SLAs, verification, regression tests, compensating controls, risk acceptance and exceptions.
6. **Measure** a vulnerability management or testing programme with metrics that change behaviour, and **report** them to a leadership audience.
7. **Design** a vulnerability disclosure programme (policy, `security.txt`, intake, triage, timelines) under ISO/IEC 29147 and ISO/IEC 30111, and **decide** whether a bounty is appropriate.
8. **Participate** in bug bounty programmes lawfully: reading policy as scope, submission quality, duplicate and out-of-scope handling, disputes, disclosure terms, reputation.
9. **Run** a coordinated disclosure to a vendor or open-source maintainer, including CVE assignment and advisory writing, and **handle** an unresponsive or hostile recipient.
10. **Use AI** to draft and check reporting artefacts while **detecting** and preventing invented findings, inflated severity and confidentiality breaches.

## Chapters and lessons

### Chapter 1 · The report is the product (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Who reads it | The executive who funds the fix, the engineering manager who schedules it, the developer who writes it, the auditor who files it, the next tester who retests it; one document, four jobs | Rewrite one finding four times for the four readers |
| 1.2 Report anatomy | Executive summary, scope and authorisation, methodology and coverage, findings, systemic observations, remediation roadmap, residual risk, appendices | Audit three published sample reports against this structure |
| 1.3 What destroys credibility | Unreproducible findings, scanner output pasted raw, inflated severity, copied text, missing scope, unexplained gaps | Mark up a bad report and list every trust-destroying element |
| 1.4 Writing for engineers | Plain language, no theatre, the exact request and response, the file and line, the configuration key, the fix as a diff | Turn five vague findings into developer-ready ones |

**Check your understanding:** Why does an executive summary need no technical detail but every business consequence? Why is one unreproducible finding more expensive than five missed ones? What belongs in an appendix rather than a finding?

### Chapter 2 · Evidence (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Minimum sufficient evidence | Proving impact with the least intrusive action; one record instead of a database; a screenshot of a boundary crossed, not of data | For six finding types, define the minimum evidence that proves impact |
| 2.2 Reproduction steps | Preconditions, accounts, state, exact requests, expected and actual results, timing; reproducibility by someone who is not you | Write steps for three findings; a classmate reproduces them cold |
| 2.3 Handling other people's data | Minimisation, redaction, masking, encryption at rest, access control, retention limits, destruction certificates, duties under the DPDP Act and GDPR | Process evidence through a full handling pipeline and certify destruction |
| 2.4 Evidence integrity | Timestamps, hashes, activity logs, chain of custody when a finding may become an incident or a legal matter | Produce a tamper-evident evidence pack for one finding |

**Check your understanding:** Why is retrieving 10,000 records worse than retrieving one, even when both prove the finding? What do you do when evidence inevitably contains personal data? Why does an activity log belong in the appendix?

### Chapter 3 · Severity and prioritisation (weeks 3–4)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 CVSS v4.0 in depth | Base, threat, environmental and supplemental metric groups; scoring decisions that change the result; documented known misuses of the score as risk | Score twelve findings; compare with official scores and analyse your bias |
| 3.2 Likelihood | EPSS probabilities and their calibration, CISA KEV as ground truth of exploitation, exploit availability, attacker economics | Re-prioritise a 100-item backlog with EPSS and KEV and explain three reversals |
| 3.3 Business risk | Asset criticality, data classification, regulatory exposure, compensating controls, aggregate risk from chained low findings | Rate the same finding for a bank, a hospital and a student project |
| 3.4 Decision frameworks | SSVC decision trees, risk acceptance, exception registers, when "won't fix" is the right answer | Build an SSVC-style tree for a client and run ten findings through it |
| 3.5 Defending a rating | Evidence first, the counter-argument, the written disagreement, when to escalate, never silently downgrading | Role-play three severity disputes, including one where you should concede |

**Check your understanding:** Why can two honest testers differ by two severity levels? What does environmental scoring need from the client that you cannot know alone? When is chaining three low findings a critical finding?

### Chapter 4 · Remediation that happens (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Root cause vs symptom | The local fix, the structural fix, the class fix (a lint rule, a framework default, a platform guardrail) | For five findings, write all three levels of fix |
| 4.2 Hand-off | Tickets with acceptance criteria, owners, effort estimates, dependencies, the developer's real constraints | Convert a report into a prioritised backlog a team can sprint |
| 4.3 Verification | Retesting, partial fixes, fixes that move the bug, regression tests, closure evidence | Retest a classmate's fixes and write the closure notes |
| 4.4 When it cannot be fixed | Compensating controls, monitoring as mitigation, risk acceptance with an expiry date, end-of-life software | Write three risk acceptances a board could sign |
| 4.5 Preventing recurrence | Security requirements, secure defaults, pipeline gates, developer guidance, retro with the engineering team | Design the prevention for the two most repeated findings |

**Check your understanding:** Why is a regression test part of the fix? What makes a risk acceptance legitimate rather than negligent? Why do the same findings recur after every test, and what changes that?

### Chapter 5 · Programme metrics and communication (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Metrics that change behaviour | Time to remediate by severity, recurrence rate, coverage, escape rate, exception age; vanity metrics to avoid | Design four metrics for a 300-engineer organisation and say what each will cause |
| 5.2 Reporting upward | One page for a board, risk in money and operational terms, trends not snapshots, asking for a decision not for attention | Write the one-page quarterly security report |
| 5.3 Governance fit | ISO/IEC 27001:2022 vulnerability management and technical review expectations, audit evidence, regulatory reporting duties (CERT-In timelines in India) | Map your programme to the controls and the reporting duties |
| 5.4 Difficult conversations | Delivering bad news, disagreement with engineering, a client who wants findings removed, a colleague who inflated a finding | Script and rehearse four conversations |

**Check your understanding:** Why does open-finding count mislead leadership? What does a board need to decide, and what information does that require? What do you do when a client asks you to delete a finding?

### Chapter 6 · Vulnerability disclosure programmes (weeks 7–8)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Why a programme exists | Reports arrive whether you want them or not; the cost of having no channel; legal risk on both sides | Write the business case for a VDP for a small product company |
| 6.2 The standards | ISO/IEC 29147 (disclosure) and ISO/IEC 30111 (internal handling); the CERT Guide to Coordinated Vulnerability Disclosure; `security.txt` (RFC 9116) | Write a complete policy, `security.txt` and internal handling workflow |
| 6.3 Safe harbour | What safe-harbour language does and does not protect; model language from the disclose.io project; scope and prohibited actions; third-party data | Draft safe-harbour text and list what it cannot cover |
| 6.4 Triage and intake | Deduplication, severity triage, communication templates, service levels for response, escalation, researcher relations | Triage 20 incoming reports (including three invalid and two duplicates) |
| 6.5 VDP vs bug bounty | When money helps and when it attracts noise; budget, triage cost, scope design, platform vs self-hosted; public-sector mandates (for example CISA's binding operational directive requiring federal civilian VDPs) | Recommend VDP or bounty for three organisations with reasons |

**Check your understanding:** Why must ISO/IEC 30111 work before a public policy is published? What does a researcher lose if the policy has no response SLA? Why can a bounty programme be the wrong first step?

### Chapter 7 · Being a professional bug bounty hunter (weeks 9–10)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Policy as contract | Reading scope, asset lists, prohibited techniques, rate limits, test accounts, data rules; the policy is your only authorisation | Read five real policies and extract the limits into a comparison table |
| 7.2 Submission quality | Title, impact, scope reference, reproduction steps, evidence, severity suggestion, suggested fix; what triage teams reject in seconds | Write three submission-quality reports from findings in your own lab |
| 7.3 Duplicates, informatives and disputes | Why duplicates happen, how to argue a severity or validity decision once and politely, when to walk away, reputation mechanics | Write a dispute message and its escalation, and a graceful acceptance |
| 7.4 Ethics and boundaries | No data exfiltration, no persistence, no testing of third parties, no public disclosure before terms allow, no extortion framing, "beg bounty" behaviour and why it blacklists you | Decide and justify five boundary cases |
| 7.5 Economics and sustainability | Time to first bounty, reward distributions, duplicate risk, program selection, specialisation, taxes and invoicing in India, burnout | Build a realistic 12-week plan with expected outcomes stated honestly |

**Check your understanding:** Why is a policy's out-of-scope list as important as its scope? What single element most often decides whether a report is accepted? Why is unsolicited "I found a vulnerability, pay me" messaging career-damaging?

### Chapter 8 · Coordinated disclosure in practice (weeks 11–12)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Making contact | Finding the right channel, first message content, proving good faith, setting a timeline without threatening | Draft first-contact messages for three recipient types |
| 8.2 Timelines and embargoes | 90-day norms, Google Project Zero's published policy, multi-vendor coordination, downstream distributors, when early disclosure protects users | Build a coordination plan for an issue affecting a library and its dependents |
| 8.3 Identifiers and advisories | The CVE programme and CNAs, GitHub Security Advisories, OSV, CWE mapping, writing an advisory users can act on | Request an identifier through the correct route and write the advisory |
| 8.4 When it goes wrong | Silence, denial, legal threats, a fix without credit, a partial fix; national CERT routes (CERT-In, NCIIPC, CISA); documenting everything | Write your escalation ladder and the record you would keep |
| 8.5 Publishing responsibly | Dual-use review, what detail helps defenders, withholding what only helps attackers, timing with patch availability | Write a public write-up and a dual-use review of it |

**Check your understanding:** Why do you record every contact attempt with a timestamp? What does a downstream distributor need that the upstream vendor does not? What detail would you remove from a write-up, and why?

### Chapter 9 · AI in reporting and triage (weeks 13–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Where it helps | Drafting executive summaries, converting findings into developer language, deduplicating a large backlog, translating reports, generating remediation guidance, checking your own report for gaps | Produce a report with AI assistance and track every edit you had to make |
| 9.2 Where it harms | Invented findings and citations, inflated severity, generic remediation that does not fit the stack, client data in prompts, breach of confidentiality terms | Measure its error rate on a report you wrote yourself |
| 9.3 The maintainer's side | The flood of AI-generated, unverified reports to open-source projects (curl's public account of it) and what it changed for submitters: verification first, evidence always | Triage ten reports, three of them AI-generated, and record your signals |
| 9.4 Policy and disclosure | Your AI-use policy, client contract clauses, disclosure of AI assistance, what never leaves your environment, local models for sensitive text | Write the policy and the contract clause; configure a local model for report drafting |

**Check your understanding:** What is the first check on any AI-drafted finding? Why do maintainers now ask whether a report was AI-generated? What client data may never enter a third-party service, and which clause says so?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Rewrite for four audiences | — |
| 2 | 2 | Lab 2 · Evidence pipeline and destruction | Evidence pack |
| 3 | 3 | Lab 3 · CVSS calibration | Bias analysis |
| 4 | 3 | Lab 4 · EPSS/KEV re-prioritisation and SSVC | **P1 due** |
| 5 | 4 | Lab 5 · Backlog hand-off and retest | Closure notes |
| 6 | 5 | Lab 6 · Metrics and the one-page report | Quarterly report |
| 7 | 6 | Lab 7 · Write a VDP (policy, `security.txt`, workflow) | Policy |
| 8 | 6 | Lab 8 · Triage 20 incoming reports | Triage decisions |
| 9 | 7 | Lab 9 · Policy comparison and submission quality | Comparison table |
| 10 | 7 | Lab 10 · Disputes and boundaries clinic | **P2 due** |
| 11 | 8 | Lab 11 · Coordinated disclosure simulation | Timeline and advisory |
| 12 | 8 | Lab 12 · Dual-use review and public write-up | Write-up |
| 13 | 9 | Lab 13 · AI-assisted report, measured | Error table |
| 14 | 9 | P3 workshop and client debrief | **P3 due** |
| 15 | Review | Written exam: report, rate and defend an unseen finding set | Final exam (AI off) |

## Working with AI in this course

- **Use AI for:** first drafts of executive summaries and remediation guidance, deduplicating large finding sets, translating a report into another language for a client, checking your own report against a structure checklist, and rewriting a finding for a different audience.
- **Do without AI (drills):** every severity rating, every reproduction, the triage decisions in Lab 8, the dispute messages, and the final exam. These are the judgement calls clients pay for.
- **Verify AI output by:** reproducing every finding yourself before it enters a report; checking every CVE, CWE, standard clause and link; re-deriving every severity from the metrics rather than accepting a number; reading the final document line by line against your evidence; keeping a record of what was generated.
- **Where AI still fails here (show it, do not assume it):** Lab 13 measures it on a report you wrote yourself — count invented findings, wrong CWE mappings, inflated severities and remediation that does not fit the technology. The receiving side already feels this: curl's maintainer has written publicly about the cost of AI-generated vulnerability reports, and other maintainers have tightened intake in response. A report that cannot be verified is worse than no report.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs 1–13 | 25% |
| P1 · Report rewrite and severity calibration | 10% |
| P2 · Disclosure programme and triage simulation | 20% |
| P3 · Client-grade engagement report, retest and bounty log | 25% |
| Final written exam (AI off) | 20% |

**Mastery gate.** You pass when you can, without AI tools: (1) take an unseen set of raw findings and evidence and produce, in four hours, a complete report with an executive summary a non-technical reader can act on, CVSS v4.0 vectors, business-adjusted priorities and a 30/60/90 remediation plan; (2) defend three severity ratings against informed challenge and concede correctly on the one where you are wrong; (3) triage 20 incoming disclosure reports into valid, duplicate, informative and out-of-scope with correct reasoning on at least 18; (4) design a disclosure programme that meets ISO/IEC 29147 and 30111 expectations; (5) show an evidence-handling trail with destruction certified.

## Industry reality

Reporting, triage and remediation workflow is what separates testers who are rehired from those who are not, and it is the whole job in product security and vulnerability management roles. Public anchors used in this course: ISO/IEC 29147 and 30111; the CERT Guide to Coordinated Vulnerability Disclosure; `security.txt` (RFC 9116); FIRST's CVSS v4.0 and EPSS; CISA's Known Exploited Vulnerabilities catalogue and its binding operational directive requiring vulnerability disclosure policies at US federal civilian agencies; the CVE programme and its CNA structure; HackerOne's and Bugcrowd's published program policies and disclosure guidelines; the disclose.io safe-harbour project; India's CERT-In reporting directions and NCIIPC's responsible vulnerability disclosure route.

**Interview questions from this course**

1. *What makes a vulnerability report good?* Strong answer: reproducible by someone else from the text alone, minimum sufficient evidence, impact in the business's own terms, correct severity with the metrics shown, root cause, a fix the team can implement, and a test that stops recurrence.
2. *A client asks you to lower a critical to a medium because of a release deadline. What do you do?* Strong answer: re-derive the rating from the metrics, listen for environmental facts you did not have, change it only if the facts change, otherwise keep the rating and record the client's disagreement and their risk acceptance in the report; never silently edit.
3. *How would you set up a vulnerability disclosure programme for a 50-person company?* Strong answer: internal handling first (ISO/IEC 30111: intake, owner, SLA, fix path), then a public policy (ISO/IEC 29147) with scope, prohibited actions, safe harbour and response times, `security.txt`, a monitored channel, triage capacity before publicity, and no bounty until triage can keep up.
4. *You find a serious bug in a program with no safe harbour and an unresponsive vendor. What do you do?* Strong answer: document everything, contact through every published channel with timestamps, involve a national CERT or a coordinator (CERT-In, NCIIPC, CERT/CC), set and communicate a reasonable timeline, consider a coordinator-mediated advisory, take legal advice before publishing, and never test further to "prove" it harder.
5. *How do you measure whether your security testing programme is working?* Strong answer: time to remediate by severity, recurrence of the same class, escape rate (findings found in production that testing should have caught), coverage against a standard, exception age — trends over time, tied to decisions, not an open-finding count.

## Resources (free first)

- **Disclosure standards:** ISO/IEC 29147:2018 and ISO/IEC 30111:2019 · *The CERT Guide to Coordinated Vulnerability Disclosure* (Householder, Wassermann, Manion, King; CERT/CC) · [RFC 9116, `security.txt`](https://www.rfc-editor.org/rfc/rfc9116.html) · [Google Project Zero disclosure policy](https://googleprojectzero.blogspot.com/p/vulnerability-disclosure-policy.html) · [disclose.io](https://disclose.io/)
- **Severity:** [CVSS v4.0 specification](https://www.first.org/cvss/v4-0/specification-document) · [EPSS](https://www.first.org/epss/) · [CISA KEV catalogue](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · SSVC (CERT/CC) · [CWE](https://cwe.mitre.org/)
- **Programmes and platforms:** [HackerOne disclosure guidelines](https://www.hackerone.com/disclosure-guidelines) · [Bugcrowd's vulnerability rating taxonomy](https://bugcrowd.com/vulnerability-rating-taxonomy) · [CVE programme](https://www.cve.org/) · [GitHub Security Advisories documentation](https://docs.github.com/en/code-security/security-advisories) · [OSV](https://osv.dev/)
- **India:** [CERT-In](https://www.cert-in.org.in/) (advisories, incident reporting directions, empanelment) · NCIIPC responsible vulnerability disclosure programme · Digital Personal Data Protection Act, 2023
- **Writing:** [OWASP Web Security Testing Guide, reporting chapter](https://owasp.org/www-project-web-security-testing-guide/) · public sample penetration test reports published by consultancies · Daniel Stenberg, "The I in LLM stands for intelligence" (2 Jan 2024) and his later posts on AI-generated reports to the curl project

## Sources

All checked 2026-10.

- ISO/IEC 29147:2018, *Information technology — Security techniques — Vulnerability disclosure*; ISO/IEC 30111:2019, *Vulnerability handling processes*
- IETF, RFC 9116, *A File Format to Aid in Security Vulnerability Disclosure* — https://www.rfc-editor.org/rfc/rfc9116.html
- FIRST, CVSS v4.0 specification (November 2023) — https://www.first.org/cvss/v4-0/specification-document ; EPSS — https://www.first.org/epss/
- CISA, Known Exploited Vulnerabilities catalogue — https://www.cisa.gov/known-exploited-vulnerabilities-catalog ; CISA Binding Operational Directive 20-01, requiring vulnerability disclosure policies for federal civilian agencies — https://www.cisa.gov/news-events/directives/bod-20-01-develop-and-publish-vulnerability-disclosure-policy
- NIST, "NIST updates NVD operations to address record CVE growth" (15 Apr 2026), reporting 263% growth in CVE submissions from 2020 to 2025 — https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth
- Daniel Stenberg, "The I in LLM stands for intelligence" (2 Jan 2024), and subsequent 2025 posts on the burden of AI-generated vulnerability reports on the curl project
- CERT-In directions of 28 April 2022 under §70B(6) of the IT Act, 2000 — https://www.cert-in.org.in/
- HackerOne, disclosure guidelines — https://www.hackerone.com/disclosure-guidelines ; Bugcrowd, Vulnerability Rating Taxonomy — https://bugcrowd.com/vulnerability-rating-taxonomy

_Last reviewed: 2026-10_
