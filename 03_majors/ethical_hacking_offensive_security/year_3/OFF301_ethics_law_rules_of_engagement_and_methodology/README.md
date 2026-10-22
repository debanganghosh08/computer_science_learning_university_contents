# OFF301 · Ethics, Law, Rules of Engagement and Methodology

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 3 · 5 | 4 (≈ 120 hours) | L2 → L3 | [CS213 Security Foundations](../../../../02_year_2_core_computer_science/semester_4/CS213_security_foundations/README.md) | [OFF302](../OFF302_web_application_security_testing/README.md), [OFF303](../OFF303_network_and_infrastructure_security_testing/README.md), [OFF304](../OFF304_cloud_and_container_security_testing/README.md), [OFF305](../OFF305_reporting_remediation_and_bug_bounty_practice/README.md), [OFF401](../../year_4/OFF401_red_teaming_adversary_emulation_and_purple/README.md), [PRO301](../../../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/README.md) |

Part of the [Ethical Hacking and Offensive Security (Authorized Testing) major](../../README.md).

**Read this before anything else in this major.** Authorised security testing is a profession defined by its paperwork, not by its tools. The same keystroke is a paid engagement or a criminal offence depending on one document: a written authorisation from someone who owns the system and has the power to permit the test. This course teaches that document, the law behind it, the recognised methodologies that make a test defensible, and the ethics that make you employable for a career rather than a season.

**What this course does not contain.** No step-by-step exploitation procedures, no working exploit code, no payloads, no evasion or anti-detection techniques, and no tradecraft for reaching systems you are not authorised to test. Those are deliberately out of scope across this whole major. What you get instead: why each class of weakness exists, how to find it in systems you are allowed to test, how to prove it safely, how to fix it, and how to write it up. Every lab in this course and every lab in the courses it leads to runs on your own isolated machines, on training targets that exist to be tested, on public capture-the-flag events, or on a licensed platform or bug bounty program inside its published scope.

## Why this course matters now

Demand for testing is rising because regulators now require it. The EU's DORA regulation obliges significant financial entities to run threat-led penetration testing; the ECB's TIBER-EU framework and the Bank of England's CBEST set out how those tests are governed; India's CERT-In empanels auditing organisations that other organisations must use for certain assessments, and its April 2022 directions put a six-hour incident-reporting duty on a wide range of entities. At the same time the legal line around research has been moving: the US Supreme Court narrowed the reach of the Computer Fraud and Abuse Act in *Van Buren v. United States* (2021), the US Department of Justice announced in May 2022 that good-faith security research should not be charged under that Act, and the UK's Computer Misuse Act 1990 still has no research defence, which is the subject of an ongoing reform debate. Meanwhile AI tooling has made the mechanical parts of testing cheap: scanners, agents and language models now enumerate, summarise and draft. What stays scarce is a tester who can scope an engagement, say no to an out-of-scope request, rate a finding honestly, handle other people's data lawfully, and defend every action in a report that a lawyer may one day read.

## Learning outcomes

By the end you can:

1. **Distinguish** the engagement types (vulnerability assessment, penetration test, red team exercise, purple team exercise, configuration review, secure code review, bug bounty participation) and **choose** the right one for a stated objective and budget.
2. **Draft** a complete authorisation pack: scope definition, rules of engagement, testing window, emergency contacts, stop conditions, data-handling rules and an authorisation letter signed by someone with authority.
3. **Explain** the core computer-misuse offences in at least three jurisdictions (India, United States, United Kingdom) and **identify** which of your planned actions would be unlawful without authorisation.
4. **Check** third-party constraints before testing: cloud and SaaS provider testing policies, hosting terms, shared infrastructure, subprocessors, and assets you do not own.
5. **Apply** a recognised methodology end to end — PTES phases, NIST SP 800-115, OWASP WSTG for web, with MITRE ATT&CK as the shared taxonomy — and **justify** your coverage to a client.
6. **Handle** engagement data lawfully: minimisation, encryption, retention and destruction, under India's DPDP Act 2023 and the GDPR where it applies.
7. **Rate** findings with CVSS v4.0, temper them with exploitation likelihood (EPSS, CISA KEV) and business impact, and **defend** a rating you have been pushed to change.
8. **Run** a coordinated disclosure process under ISO/IEC 29147 and ISO/IEC 30111, including what to do when a vendor does not answer.
9. **Recognise and refuse** unethical work: testing without authority, scope creep, retaining client data, selling exploits, disclosure for pressure, and "beg bounty" behaviour.
10. **Plan** your own professional path: the licensed roles, the certifications that are actually asked for, the insurance and contracts a freelancer needs, and the record you keep to prove you tested within authority.

## Chapters and lessons

### Chapter 1 · The profession and its boundaries (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 What security testing is for | Testing as evidence for a decision: what to fix, what to accept, what to prove to an auditor; why "find everything" is never the goal | For three stated business goals, write the one question a test must answer |
| 1.2 Engagement types | Vulnerability assessment vs penetration test vs red team vs purple team vs code review vs configuration review; cost, depth, disruption | Match six client requests to the right engagement type and say why |
| 1.3 Who the people are | Internal security teams, consultancies, CERT-In empanelled auditors, bug bounty hunters, product security teams, regulators | Map an engagement's stakeholders and who can authorise what |
| 1.4 The boundary of this major | Concepts, defence, detection and legal practice; why operational attack procedure is not taught here and where it is learned under supervision (employer training, licensed labs) | Write your own one-page statement of what you will and will not do |

**Check your understanding:** Why can a vulnerability assessment be the right answer when a client asks for a red team? Who in an organisation can lawfully authorise a test of a system it rents from a cloud provider? What is the difference between knowing that a weakness class exists and knowing how to weaponise it?

### Chapter 2 · Computer-misuse law across jurisdictions (weeks 2–3)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 The common shape of the law | Every regime turns on "authorisation": access without it, exceeding it, impairing availability, intercepting communications, and handling data obtained unlawfully | Write the four-element test you would apply to any planned action |
| 2.2 India | Information Technology Act 2000: §43 (unauthorised access, civil liability), §43A, §65, §66, §66C and §66D, §70 and §70A (protected systems and critical information infrastructure), §72; CERT-In's §70B(6) directions of 28 April 2022 (six-hour reporting, log retention); NCIIPC's responsible vulnerability disclosure route | Write a memo on which Indian provisions your planned lab work touches |
| 2.3 United States | Computer Fraud and Abuse Act, 18 U.S.C. §1030; *Van Buren v. United States* (2021) on "exceeds authorized access"; the DOJ's May 2022 charging policy on good-faith research; the DMCA §1201 security-research exemption; state computer-crime statutes | Summarise how *Van Buren* changed the risk for a researcher in two paragraphs |
| 2.4 United Kingdom and EU | Computer Misuse Act 1990 §§1–3A and the absence of a statutory research defence; the reform debate; Germany's §202c StGB on "hacking tools"; NIS2 and the Cyber Resilience Act's vulnerability-reporting duties; DORA's threat-led testing | Compare the legal risk of the same action in Delhi, London and Berlin |
| 2.5 Data protection on top of the crime | India's DPDP Act 2023 and the rules made under it; GDPR Articles 5, 6 and 32; why finding personal data during a test creates new duties immediately | Write the "we found personal data" clause for your rules of engagement |

**Check your understanding:** Why is "the login page had no password" not a defence? Why does a narrow reading of "exceeds authorized access" still leave contract and tort risk? Which obligations attach to you the moment a test returns someone else's personal data?

### Chapter 3 · Authorisation that holds up (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 The authorisation pack | Master services agreement, statement of work, scope annex, rules of engagement, authorisation letter ("permission to test"), signatures and authority to sign | Assemble a full pack for an illustrative client from templates you write |
| 3.2 Scope that cannot be misread | Asset lists by IP, domain, account and application; in-scope and explicitly out-of-scope; shared hosting; third-party components; test accounts and data | Turn a vague scope ("our website") into an unambiguous annex |
| 3.3 Rules of engagement | Windows, rate limits, prohibited actions (denial of service, destructive change, social engineering of staff, physical entry), handling of discovered credentials and personal data, deconfliction, stop conditions, escalation and emergency contacts | Write rules of engagement with five stop conditions and justify each |
| 3.4 Third-party permission | Cloud provider testing policies (AWS's published penetration-testing policy, Microsoft's rules of engagement, Google Cloud's acceptable-use position), SaaS vendors, CDNs, payment processors, upstream ISPs | For a three-tier cloud application, list every party whose permission is needed |
| 3.5 Safe harbour and bounty terms | Program policy as the only authorisation a hunter has; disclose.io-style safe harbour language; what "out of scope" means legally | Review two real public bug bounty policies and extract the limits |

**Check your understanding:** Why is an email saying "go ahead" from a developer not authorisation? Why do cloud assessments usually start read-only? What exactly does safe harbour protect you from, and what does it not?

### Chapter 4 · Ethics for dual-use work (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Professional codes | ACM Code of Ethics and Professional Conduct, IEEE Code of Ethics, certification bodies' codes; duty of care to third parties who never hired you | Apply the ACM code to three engagement dilemmas |
| 4.2 Research ethics | Menlo Report principles (respect for persons, beneficence, justice, respect for law and public interest) applied to security research; institutional review | Write an ethics section for a planned measurement study |
| 4.3 Dual-use decisions | Publishing details that help defenders and attackers; delaying detail; refusing to produce working exploits; the market for exploits and why selling them ends careers | Decide and justify what to publish for three hypothetical findings |
| 4.4 Conflicts and pressure | A client asking you to soften a finding; a manager asking you to test something out of scope; a friend asking you to "check" their employer's site; the social-engineering consent problem | Script your refusal for each case, in writing, in one page |
| 4.5 Honesty about your own work | No invented findings, no copied reports, no unverified scanner output, no AI-written finding you have not reproduced | Audit a provided report for claims the evidence does not support |

**Check your understanding:** Why does "I was only testing" harm the profession more than the system? When is withholding technical detail the ethical choice, and when is it a cover-up? What do you owe to users whose data you touched during an authorised test?

### Chapter 5 · Methodology: PTES, NIST and OWASP (weeks 6–7)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Why methodology matters | Repeatability, coverage you can prove, comparable retests, defensibility; the risk of "I poked around until something worked" | Rewrite an ad-hoc test log as a methodology-mapped one |
| 5.2 PTES | The seven phases (pre-engagement, intelligence gathering, threat modelling, vulnerability analysis, exploitation, post-exploitation, reporting); the standard's age and what it still gets right | Map a planned lab engagement to all seven phases |
| 5.3 NIST SP 800-115 | Technical assessment techniques: review, target identification and analysis, validation; planning, execution, post-execution; assessment policy | Build an assessment plan in SP 800-115's structure |
| 5.4 OWASP and ASVS | Web Security Testing Guide as a test catalogue; Application Security Verification Standard levels L1–L3 as the requirements your tests verify | Choose an ASVS level for two applications and justify it |
| 5.5 ATT&CK, CWE and taxonomies | ATT&CK as a defensive taxonomy for describing behaviour; CWE for the weakness, CVE for the instance; mapping findings to all three | Map ten public findings to CWE and, where behaviour applies, ATT&CK |
| 5.6 Coverage and its limits | What a two-week test cannot cover; stating residual risk; why threat modelling and code review often beat testing on cost | Write the "what we did not test" section for an engagement |

**Check your understanding:** Why does a client who compares two vendors' reports need a named methodology? What does ASVS give you that the OWASP Top 10 does not? Why is ATT&CK a poor fit for a web application assessment?

### Chapter 6 · Running an engagement (weeks 8–9)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Pre-engagement | Scoping questionnaires, sizing and estimating days, pricing models, fixed scope vs time-boxed, kick-off call agenda | Run a mock scoping call and produce a quote with assumptions |
| 6.2 Logging your own activity | Timestamped activity logs, source addresses, test accounts, every change you made and reverted; why the blue team will ask | Keep a complete activity log for one lab day and submit it |
| 6.3 Deconfliction and safety | A single channel to the defenders, "is this you?" checks, fragile systems (medical, industrial, legacy), change freezes, blast-radius thinking | Write a deconfliction protocol and a pre-flight safety checklist |
| 6.4 Evidence handling | What to capture and what never to capture, screenshots with redaction, encrypted storage, chain of custody, destruction certificates | Process three pieces of evidence through your own handling procedure |
| 6.5 Incidents during a test | You broke production; you found an active intruder; you found illegal content; you exceeded scope by accident | Write the four playbooks, each one page, with who is called first |
| 6.6 Closing out | Debrief, retest, deliverables, data destruction, lessons for the next engagement | Produce a close-out checklist and a destruction certificate template |

**Check your understanding:** Why does an activity log protect you more than the client? What do you do, in order, in the first ten minutes after you find evidence of a real intruder? Why is data destruction a contractual deliverable?

### Chapter 7 · Risk, severity and prioritisation (week 10)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 CVSS v4.0 | Base, threat, environmental and supplemental metrics; what the score means and what it does not; common misuse | Score eight findings and compare with published scores |
| 7.2 Likelihood data | EPSS probabilities, CISA's Known Exploited Vulnerabilities catalogue, SSVC decision trees | Re-prioritise a 40-item backlog using EPSS and KEV |
| 7.3 Business impact | Asset criticality, data classification, regulatory exposure, compensating controls; why a medium can outrank a critical | Rate the same technical finding for a bank and a blog |
| 7.4 Defending a rating | Evidence, reproducibility, the counter-argument, when to agree to disagree in writing | Role-play a severity dispute with a client who wants a downgrade |

**Check your understanding:** Why can two honest testers score the same finding differently? What does EPSS add to CVSS, and what can it not tell you about your network? When is risk acceptance the right outcome of a finding?

### Chapter 8 · Disclosure and vulnerability handling (week 11)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 The standards | ISO/IEC 29147 (receiving and disclosing) and ISO/IEC 30111 (handling internally); security.txt (RFC 9116); the CERT Guide to Coordinated Vulnerability Disclosure | Write a `security.txt` and a disclosure policy for a small product team |
| 8.2 Timelines | 90-day norms, Google Project Zero's published policy, embargoes, multi-vendor coordination, when to disclose early | Draft a disclosure timeline for a finding affecting three vendors |
| 8.3 Identifiers and advisories | CVE and the CNA system, CWE mapping, GitHub Security Advisories, OSV, writing an advisory a user can act on | Write an advisory for a fixed issue in an open-source project |
| 8.4 When it goes wrong | Unresponsive vendors, legal threats, national CERT routes (CERT-In, NCIIPC, CISA, national CSIRTs), journalists | Write your escalation ladder with dates and decision points |

**Check your understanding:** Why does a vendor need ISO/IEC 30111 before ISO/IEC 29147 is useful? What are the costs of disclosing at day 90 when no patch exists? Why do you record every contact attempt?

### Chapter 9 · Governance, compliance and where testing fits (week 12)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Management systems | ISO/IEC 27001:2022 and Annex A controls on technical review and vulnerability management; the audit's view of your report | Map your report's findings to the controls they evidence |
| 9.2 Control frameworks | NIST SP 800-53 assessment procedures and SP 800-115's place in them; CIS Controls; PCI DSS testing requirements for payment environments | Show which framework requirement each lab satisfies |
| 9.3 Regulated testing programmes | TIBER-EU, CBEST, DORA threat-led testing, SEBI's cyber resilience framework for regulated entities, RBI expectations for banks, CERT-In empanelment | Compare two regulated programmes' governance requirements |
| 9.4 When testing is the wrong tool | Threat modelling, secure design review, code review and detection engineering as cheaper fixes; why pentesting a broken design wastes money | Recommend the cheapest intervention for five described problems |

**Check your understanding:** Why does an auditor care about your methodology section more than your findings? Why do regulated threat-led tests require a separate control team? What would you advise a start-up with no security team and ₹2 lakh to spend?

### Chapter 10 · AI in the engagement, and the career (weeks 13–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 What AI tools do here today | Drafting scope and report text, summarising scan output, triaging duplicates, explaining a weakness to a developer, writing remediation guidance; agent-driven scanners and their claims | Use an assistant for three engagement artefacts and mark every error |
| 10.2 Risks you own | Client data in prompts and vendor retention terms, invented findings, invented CVEs and citations, over-stated severity, confidentiality breach, prompt injection through target content | Write your AI-use policy for engagements and a clause for your contract |
| 10.3 Honest evidence | Every claim traced to a reproduction you ran yourself; recording which tool produced which text; AI-use disclosure to clients | Re-verify an AI-drafted findings list and record what did not survive |
| 10.4 The licensed career | Roles (internal tester, consultancy, red team under contract, product security engineer, bug bounty hunter, security engineer), the India and global market, certifications with an honest note, insurance, contracts, and the paper trail that keeps you safe | Write a two-year plan with the evidence you will produce each quarter |

**Check your understanding:** Why is pasting a client's report into a public assistant a contractual problem before it is a technical one? What would you have to show to prove an AI-reported finding is real? Which certification would you do first, and what does it actually prove to an employer?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Engagement-type triage | Personal conduct statement |
| 2 | 2 | Lab 2 · Jurisdiction comparison memo | — |
| 3 | 2 | Lab 2 (cont.) · Data-protection duties | Legal memo |
| 4 | 3 | Lab 3 · Build the authorisation pack | **P1 due** |
| 5 | 4 | Lab 4 · Ethics clinic (case studies and refusals) | Refusal scripts |
| 6 | 5 | Lab 5 · Methodology mapping (PTES, SP 800-115) | Assessment plan |
| 7 | 5 | Lab 6 · ASVS level selection and test catalogue | Test plan |
| 8 | 6 | Lab 7 · Mock scoping call and quote | Quote with assumptions |
| 9 | 6 | Lab 8 · Activity logging, deconfliction, evidence | Activity log; **P2 due** |
| 10 | 7 | Lab 9 · Severity calibration (CVSS, EPSS, KEV) | Re-prioritised backlog |
| 11 | 8 | Lab 10 · Disclosure simulation | Disclosure timeline |
| 12 | 9 | Lab 11 · Compliance mapping | Control mapping |
| 13 | 10 | Lab 12 · AI-assisted artefacts, audited | AI-use policy |
| 14 | 10 | P3 workshop and peer review | **P3 due** |
| 15 | Review | Oral examination: defend an engagement plan | Final exam (AI off) |

## Working with AI in this course

- **Use AI for:** first drafts of scope annexes, rules of engagement and report prose that you then correct line by line; turning a finding into developer-facing remediation advice; summarising a long standard; explaining an unfamiliar legal provision so you know what to look up in the primary text.
- **Do without AI (drills):** the jurisdiction memo, every severity rating, every refusal script, the oral examination. Judgement under pressure is the skill this course trains, and the final is AI-off.
- **Verify AI output by:** reading the primary source for every legal claim (the Act, the regulation, the standard, the provider's policy page) and quoting it; checking that every cited case, CVE, standard number and URL exists; confirming every finding against a reproduction you ran yourself; keeping a record of which text came from a tool.
- **Where AI still fails here (show it, do not assume it):** in Lab 12 you measure it. Assistants invent section numbers, misstate jurisdiction, cite cases that do not exist, and produce confident severity ratings with no environmental context. Published work shows the pattern more widely: Veracode's 2025 study of 80 security-relevant coding tasks across more than 100 models found OWASP Top 10 weaknesses introduced in 45% of cases, and Spracklen et al. (USENIX Security 2025) measured code models recommending packages that do not exist. Treat generated legal and security text as a draft by an unqualified intern.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs 1–12 | 25% |
| P1 · Authorisation pack | 10% |
| P2 · Engagement plan and methodology | 20% |
| P3 · Professional practice portfolio | 25% |
| Final oral examination (AI off) | 20% |

**Mastery gate.** You pass when you can, without AI tools: (1) take a one-paragraph client request and produce, in three hours, a scope annex, rules of engagement with stop conditions, and an authorisation letter that a lawyer would accept, plus a list of every third party whose permission is needed; (2) state, for a described action, whether it is lawful in India, the US and the UK without written authorisation, and name the provisions; (3) rate five unseen findings with CVSS v4.0, adjust for a stated business context, and defend each rating in a ten-minute challenge; (4) explain, for any lab in this major, exactly which authorisation makes it legal.

## Industry reality

Authorisation and methodology are the first things an employer or client checks. CERT-In publishes a list of empanelled information security auditing organisations that Indian entities use for assessments, and its 2022 directions set reporting duties that a tester's findings often trigger. In the EU, DORA requires threat-led penetration testing for significant financial entities, governed through the ECB's TIBER-EU framework; the Bank of England's CBEST plays the same role in the UK. NIST SP 800-115 remains the reference assessment guide cited by US federal programmes, and ISO/IEC 29147 and 30111 are the standards product teams are measured against when they receive reports. On the hunter side, HackerOne and Bugcrowd publish program policies that function as the only authorisation a researcher has, and the disclose.io project maintains model safe-harbour language that many programs adopt.

**Interview questions from this course**

1. *A client emails "please test our website this week". What do you send back before you start?* Strong answer: scoping questions (assets, environments, data, users, fragile systems, third parties), an engagement type recommendation, scope annex and rules of engagement for signature, the authorisation letter, emergency contacts, stop conditions, and confirmation of the cloud and SaaS providers' testing policies.
2. *You find a weakness that is out of scope but serious. What do you do?* Strong answer: stop, do not test further, record what you saw and how, report it through the agreed channel immediately, ask for scope extension in writing before touching it, note it in the report as an unverified observation with its evidence.
3. *How do you set severity when the client disagrees with you?* Strong answer: CVSS v4.0 base with threat and environmental metrics stated separately, exploitation likelihood from EPSS and KEV, business impact from the client's own asset and data classification, documented reasoning, disagreement recorded in the report rather than silently changed.
4. *What makes a bug bounty submission legal?* Strong answer: the program's published scope and policy, staying inside it, no access to third-party data, no persistence, no denial of service, honouring disclosure terms, understanding that safe harbour is a promise by that company only and does not bind other jurisdictions or affected third parties.
5. *Walk me through what you do if a test takes production down.* Strong answer: stop immediately, call the named emergency contact, hand over your timestamped activity log, help restore rather than diagnose blame, do not continue until authorised, write the incident up in the report with contributing factors, review the rules of engagement that allowed it.

## Resources (free first)

- **Methodology:** [NIST SP 800-115, *Technical Guide to Information Security Testing and Assessment*](https://csrc.nist.gov/pubs/sp/800/115/final) · [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) · [OWASP Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/) · [Penetration Testing Execution Standard](http://www.pentest-standard.org/) · OSSTMM v3 (ISECOM, 2010) · [MITRE ATT&CK](https://attack.mitre.org/) · [CWE](https://cwe.mitre.org/)
- **Law and policy (primary texts):** The Information Technology Act, 2000 (India, as amended) and CERT-In's directions of 28 April 2022 — [cert-in.org.in](https://www.cert-in.org.in/) · Digital Personal Data Protection Act, 2023 (India) · [18 U.S.C. §1030](https://www.law.cornell.edu/uscode/text/18/1030) · *Van Buren v. United States*, 593 U.S. (2021) · US Department of Justice policy on CFAA charging (May 2022) · [Computer Misuse Act 1990](https://www.legislation.gov.uk/ukpga/1990/18/contents) · Regulation (EU) 2022/2554 (DORA) · Directive (EU) 2022/2555 (NIS2) · Regulation (EU) 2024/2847 (Cyber Resilience Act)
- **Disclosure:** ISO/IEC 29147:2018 and ISO/IEC 30111:2019 · [RFC 9116 (`security.txt`)](https://www.rfc-editor.org/rfc/rfc9116.html) · [Google Project Zero disclosure policy](https://googleprojectzero.blogspot.com/p/vulnerability-disclosure-policy.html) · *The CERT Guide to Coordinated Vulnerability Disclosure* (Householder, Wassermann, Manion, King; CERT/CC) · [disclose.io](https://disclose.io/)
- **Severity:** [CVSS v4.0 specification (FIRST)](https://www.first.org/cvss/v4-0/specification-document) · [EPSS](https://www.first.org/epss/) · [CISA Known Exploited Vulnerabilities catalogue](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · SSVC (CERT/CC)
- **Ethics:** [ACM Code of Ethics](https://www.acm.org/code-of-ethics) · [IEEE Code of Ethics](https://www.ieee.org/about/corporate/governance/p7-8.html) · [The Menlo Report](https://www.dhs.gov/sites/default/files/publications/CSD-MenloPrinciplesCORE-20120803_1.pdf)
- **Provider testing policies:** [AWS penetration testing policy](https://aws.amazon.com/security/penetration-testing/) · Microsoft penetration testing rules of engagement · Google Cloud acceptable use and support policies
- **Legal practice environments:** [PortSwigger Web Security Academy](https://portswigger.net/web-security) · [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) · [TryHackMe](https://tryhackme.com/) · [Hack The Box](https://www.hackthebox.com/) · [picoCTF](https://picoctf.org/) · [OverTheWire](https://overthewire.org/wargames/)

## Sources

All checked 2026-10.

- NIST, SP 800-115 *Technical Guide to Information Security Testing and Assessment* (2008) — https://csrc.nist.gov/pubs/sp/800/115/final
- CERT-In, directions under §70B(6) of the IT Act, dated 28 April 2022 (incident reporting within six hours, log retention, KYC duties for service providers) — https://www.cert-in.org.in/
- *Van Buren v. United States*, 593 U.S. (2021), on the "exceeds authorized access" clause of 18 U.S.C. §1030; US Department of Justice, revised CFAA charging policy (May 2022)
- Computer Misuse Act 1990 (UK) — https://www.legislation.gov.uk/ukpga/1990/18/contents
- Regulation (EU) 2022/2554 (DORA), Articles on threat-led penetration testing; ECB, TIBER-EU framework (2018); Bank of England, CBEST
- FIRST, CVSS v4.0 specification (November 2023) — https://www.first.org/cvss/v4-0/specification-document ; EPSS — https://www.first.org/epss/
- CISA, Known Exploited Vulnerabilities catalogue — https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- ISO/IEC 29147:2018, *Vulnerability disclosure*; ISO/IEC 30111:2019, *Vulnerability handling processes*; ISO/IEC 27001:2022
- Veracode, "AI-Generated Code Poses Major Security Risks in Nearly Half of All Development Tasks" (30 Jul 2025) — https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
- Spracklen et al., "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs", USENIX Security 2025 — https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen

_Last reviewed: 2026-10_
