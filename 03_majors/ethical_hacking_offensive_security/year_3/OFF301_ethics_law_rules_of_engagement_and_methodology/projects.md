# OFF301 · Labs and projects

Everything in this course is written work and lab work on systems you own. Where a lab asks you to "test", the target is a virtual machine on your own computer or a deliberately vulnerable training application you installed yourself. Where a lab asks you to read a real organisation's policy, you read the published document only — you do not test anything belonging to it. Keep every artefact in one repository: it becomes your professional portfolio and the evidence that you work inside authority.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Engagement-type triage | Match six client requests to the right engagement type (assessment, penetration test, red team, purple team, code review, configuration review) with cost, depth and disruption trade-offs | A decision table with justification per request, and your one-page personal conduct statement | 3 h |
| 2 · Jurisdiction memo | Compare the law applying to five described actions in India (IT Act 2000, CERT-In directions), the US (18 U.S.C. §1030 after *Van Buren*) and the UK (Computer Misuse Act 1990) | A 1,200-word memo citing the provisions, plus a one-page "what changes when personal data is involved" section under the DPDP Act and GDPR | 5 h |
| 3 · Authorisation pack | Build the full pack for an illustrative client: scope annex, rules of engagement, authorisation letter, contacts, data-handling schedule | The signed-ready pack (templates you wrote, not downloaded) and a checklist of third-party permissions | 5 h |
| 4 · Ethics clinic | Work eight dilemmas: softening a finding, out-of-scope discovery, a friend's employer, found credentials, found personal data, an exploit buyer's offer, a vendor's legal threat, an AI-invented finding | Written positions applying the ACM code and Menlo principles, plus five refusal scripts you would actually send | 4 h |
| 5 · Methodology mapping | Map a planned lab engagement to PTES phases and to NIST SP 800-115's planning/execution/post-execution structure | An assessment plan with coverage, exclusions and residual risk stated | 4 h |
| 6 · ASVS test catalogue | Select an ASVS level for two applications and build the test catalogue from the Web Security Testing Guide | Level choice with justification, a traceable test list, and the gaps the level leaves | 4 h |
| 7 · Scoping call and quote | Run a mock scoping call (a classmate plays a non-technical client), then price the work | Call notes, a quote with day rates, assumptions and exclusions, and the three questions whose answers changed the price | 3 h |
| 8 · Logging, deconfliction, evidence | Spend one lab day on a training target keeping a complete timestamped activity log; write the deconfliction protocol; process evidence through redaction, encryption and a destruction certificate | Activity log, protocol, three redacted evidence artefacts, destruction certificate | 5 h |
| 9 · Severity calibration | Score eight findings in CVSS v4.0, then re-prioritise a 40-item backlog with EPSS and CISA KEV data and a stated business context | Scores with vectors, the re-prioritised backlog, and a written defence of the three you expect to be challenged on | 4 h |
| 10 · Disclosure simulation | Run a coordinated disclosure against the clock for an issue affecting three fictional vendors, one of which never answers | Timeline, all correspondence, the advisory text, and your escalation decision with reasoning | 4 h |
| 11 · Compliance mapping | Map one engagement's findings and methodology to ISO/IEC 27001:2022 Annex A controls and to one regulated testing programme's requirements (TIBER-EU, CBEST or DORA) | Mapping table and a one-page note on what an auditor would still ask for | 3 h |
| 12 · AI-assisted artefacts, audited | Produce a scope annex, a severity rating set and three findings with an AI assistant, then audit every claim, citation and number | The artefacts, an error table (invented citation, wrong provision, unsupported severity, fabricated finding), and your AI-use policy and contract clause | 4 h |

## Projects

### P1 · Authorisation pack for your own lab (L1, ~6 hours)

**Real-world inspiration.** Every professional tester's first deliverable on a new engagement is paperwork, and every student's first legal exposure comes from testing their own equipment on a shared home or hostel network they do not own.

**What to build.** The complete authorisation pack that makes your personal practice lab lawful and safe: a written statement of what the lab is, an asset inventory (host, hypervisor, virtual machines, the isolated network), the network isolation design, a self-authorisation for the machines you own, evidence of permission or a clean separation for any network you share, the rules you will follow (no traffic leaves the lab, no scanning of the campus or ISP network, no shared folders), the licensed platforms you will use and the clauses in their terms that authorise your activity, and a data-handling rule for anything the lab produces.

**Acceptance criteria**
- Asset inventory lists every machine, its owner and the authorisation that covers it.
- A network diagram shows that lab traffic cannot reach the campus, home or ISP network, and the configuration evidence backs it up.
- For each of three licensed platforms (for example PortSwigger Web Security Academy, TryHackMe, Hack The Box), the specific terms clause that permits your activity is quoted with a date.
- A one-page risk assessment names what could leak, break or be misread as an attack, and the control for each.
- A reviewer who does not know your set-up can tell, from the pack alone, exactly what you may and may not touch.

**Stretch goals.** Add a lab build script (Vagrant or similar) that reproduces the isolation; add a monitoring rule that alerts you if lab traffic reaches an unexpected network.

**What it proves to an employer.** You default to written authority before you touch anything, which is the first thing a hiring manager in this field checks.

### P2 · Engagement plan for an illustrative client (L2, ~15 hours)

**Real-world inspiration.** A mid-sized Indian company running a customer-facing web application on a cloud provider, with a payment integration and a small internal network, asks for "a penetration test" before an enterprise customer's security review. This is the most common engagement in the market. The client here is illustrative; do not use a real company's assets.

**What to build.** The full pre-engagement and planning package you would deliver before any testing begins:

1. A scoping questionnaire and the recorded answers (a classmate plays the client).
2. A recommendation: which engagement types, in which order, for the stated objective and a stated budget, with what each one will and will not answer.
3. Scope annex, rules of engagement, authorisation letter and emergency-contact sheet.
4. A third-party permission map: cloud provider policy, payment processor, CDN, SaaS tools, shared hosting, with the clause and date for each.
5. A methodology plan mapped to PTES and NIST SP 800-115, with the ASVS level chosen for the application and the WSTG test catalogue derived from it.
6. A legal and data-protection memo: the provisions that make the work lawful, the duties triggered if personal data is encountered, retention and destruction.
7. A safety plan: fragile assets, change windows, stop conditions, deconfliction channel, incident playbooks.
8. A reporting and severity plan: how findings will be rated and how disputes will be resolved.
9. A quote with assumptions, exclusions and the residual risk the engagement leaves.

**Acceptance criteria**
- Scope is unambiguous: every in-scope asset is identified by address, domain, account or application name, and the out-of-scope list is explicit.
- At least five stop conditions, each with the action and the person called.
- Every legal claim cites a provision or a published policy, with a date.
- The methodology plan traces each planned activity to a named phase or test identifier, and the "what we will not test" section is honest and specific.
- A peer review (by a classmate acting as the client's lawyer) finds no action in the plan that lacks written authority.
- The quote's assumptions are specific enough that a changed answer in the questionnaire visibly changes the price.

**Stretch goals.** Add a regulated variant: redo the governance section as if the client were a financial entity under DORA or SEBI's cyber resilience framework, with a control team and a threat-intelligence-led scenario. Add a retest and remediation-verification plan with SLAs.

**What it proves to an employer.** You can be put in front of a client on day one: you scope, you price, you set the rules and you keep the firm out of trouble.

### P3 · Professional practice portfolio (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** Hiring in this field is evidence-based. Teams ask for reports you can show, a disclosure you have handled, and proof that you understand the limits of your authority. Client reports can never be shown, so professionals build a public portfolio from legal targets and policy work.

**What to build.** A public repository, safe to share, containing:

1. **A governance playbook** for a small testing practice: engagement lifecycle, templates (scope, rules of engagement, authorisation, activity log, evidence handling, destruction certificate, report skeleton), severity policy, AI-use policy, conflict-of-interest and refusal policy, data retention schedule.
2. **A vulnerability disclosure programme design** for an open-source project or a small product: policy text, `security.txt` per RFC 9116, intake and triage workflow under ISO/IEC 30111, disclosure practice under ISO/IEC 29147, safe-harbour language, severity rubric, and the public-facing page.
3. **A bug bounty policy review**: read three real public programs' policies and write a comparison of what each authorises, the out-of-scope lists, the safe-harbour wording, the payout and duplicate rules, and what you would change. Policy reading only; no testing.
4. **A disclosure case study**: either a real coordinated disclosure you carried out on a legal target (your own code, a training application's upstream project, an open-source dependency) with the full timeline, or, if no real finding arises, a reconstruction of a published disclosure case from public sources with a critique of how both sides handled it.
5. **A severity calibration study**: rate 20 published vulnerabilities in CVSS v4.0 before looking at the official scores, compare, and analyse your systematic biases with EPSS and KEV context.
6. **An ethics essay (1,500 words)** on one hard question in this field — publishing dual-use detail, the exploit market, phishing simulations against employees, AI-generated submissions to maintainers — arguing a position with sources.

**Acceptance criteria**
- Every template is usable as-is by a classmate, with the fill-in points marked and a short note on why each clause exists.
- The disclosure programme is adopted, or formally offered, to at least one real open-source project, with the correspondence included.
- The bounty policy review quotes each policy with the date read and identifies at least three differences that would change a hunter's behaviour.
- The calibration study reports your mean absolute error against official scores, the direction of your bias, and two corrections you will apply.
- Nothing in the repository contains another party's data, credentials, or any detail that would help someone attack a system; a classmate's dual-use review confirms it.
- A `LEGALITY.md` states, for every artefact, the authority under which it was produced.

**Stretch goals.** Publish the governance playbook under an open licence for other students; get the ethics essay accepted at a student conference or a community blog; add a Hindi or regional-language summary of the disclosure policy so it is usable by small Indian product teams.

**What it proves to an employer.** You can run the professional side of security testing — authority, methodology, severity, disclosure, ethics — not just the technical side. That is the difference between someone who can be given a client and someone who cannot.

## Feeds into

- [OFF302 Web Application Security Testing](../OFF302_web_application_security_testing/README.md), [OFF303 Network and Infrastructure Security Testing](../OFF303_network_and_infrastructure_security_testing/README.md) and [OFF304 Cloud and Container Security Testing](../OFF304_cloud_and_container_security_testing/README.md): the authorisation pack from P1 and the methodology plan from P2 are reused in every engagement in those courses.
- [OFF305 Reporting, Remediation and Bug Bounty Practice](../OFF305_reporting_remediation_and_bug_bounty_practice/README.md): the severity policy, report skeleton and disclosure programme from P3 are developed into full client deliverables.
- [OFF401 Red Teaming, Adversary Emulation and Purple Teaming](../../year_4/OFF401_red_teaming_adversary_emulation_and_purple/README.md): red team exercises need a stricter version of the governance built here, with a control team and multi-stakeholder authorisation.
- [OFF404 Vulnerability Research, Secure Code Review and Responsible Disclosure](../../year_4/OFF404_vulnerability_research_secure_code_review/README.md): the disclosure process is applied to real bugs you find in open-source code.
- [PRO301 Professional Practice: Ethics, Law and Responsible AI](../../../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/README.md): the shared course that takes these duties beyond security work.
- [SEC302 Security Operations](../../../cybersecurity_defense/year_3/SEC302_security_operations_soc_siem_and_monitoring/README.md): the defender's side of deconfliction — what your activity looks like in a SOC.

_Last reviewed: 2026-10_
