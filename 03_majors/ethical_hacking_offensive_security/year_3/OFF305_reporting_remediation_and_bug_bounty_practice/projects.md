# OFF305 · Labs and projects

**Where the findings come from.** This course is about what you do with findings, so the findings themselves come from work you already own: your engagements in [OFF302](../OFF302_web_application_security_testing/README.md), [OFF303](../OFF303_network_and_infrastructure_security_testing/README.md) and [OFF304](../OFF304_cloud_and_container_security_testing/README.md), your own lab, provided raw finding sets, and — only where a program has invited testing in writing — submissions inside a bug bounty program's published scope. No lab asks you to test anything else.

**Confidentiality.** Treat every classmate's environment as a client: their findings are theirs, evidence is handled under your pipeline from Lab 2, and nothing is published without their written consent. One leaked classmate report is treated as a failed course outcome, exactly as it would end an engagement.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Four audiences | Rewrite one real finding for an executive, an engineering manager, a developer and an auditor; then mark up a deliberately bad report | The four versions with a note on what changed and why, and the annotated bad report with every trust-destroying element named | 3 h |
| 2 · Evidence pipeline | Define minimum sufficient evidence for six finding types; write reproduction steps a classmate can follow cold; run evidence through redaction, encryption, retention and certified destruction | Evidence standard, three reproductions verified by a classmate, a tamper-evident evidence pack, destruction certificate | 4 h |
| 3 · CVSS calibration | Score twelve findings in CVSS v4.0 before seeing official scores; analyse your systematic bias | Vectors, comparison, mean absolute error, direction of bias, two corrections you will apply | 4 h |
| 4 · Likelihood and decisions | Re-prioritise a 100-item backlog with EPSS and KEV; build an SSVC-style decision tree for a stated organisation and run ten findings through it | Re-ranked backlog with three reversals explained, the decision tree, the ten decisions | 4 h |
| 5 · Hand-off and retest | Convert a report into a sprint-ready backlog with owners, acceptance criteria and estimates; retest a classmate's fixes | Backlog, retest results, closure notes including one partial fix and one fix that moved the bug | 5 h |
| 6 · Metrics and leadership reporting | Design four programme metrics, compute them from a provided dataset, write the one-page quarterly report | Metric definitions with the behaviour each will cause, the computed values, the one-pager | 4 h |
| 7 · Write a disclosure programme | Policy, `security.txt` (RFC 9116), safe-harbour text, internal handling workflow under ISO/IEC 30111, response SLAs | The complete programme pack, plus a list of what safe harbour cannot cover | 5 h |
| 8 · Triage simulation | Triage 20 incoming reports (valid, duplicate, informative, out of scope, three AI-generated and unverifiable) with communication templates | Triage decisions with reasoning, the five reply templates, and the signals you used on the AI-generated ones | 4 h |
| 9 · Policy comparison and submission quality | Read five real bug bounty policies and extract scope, prohibited actions, data rules and disclosure terms; write three submission-grade reports from your own lab findings | Comparison table with dates read, three reports in the format a triage team expects | 4 h |
| 10 · Disputes and boundaries | Write a severity dispute, its escalation, and a graceful acceptance; decide five boundary cases (third-party data, persistence, out-of-scope asset, public disclosure timing, payment pressure) | The three messages, the five decisions with reasoning, and the one case where you would withdraw entirely | 3 h |
| 11 · Coordinated disclosure simulation | Run disclosure against the clock for an issue affecting a library and two dependents, one recipient silent | Full timeline, all correspondence, the advisory text with CWE mapping, the escalation decision | 5 h |
| 12 · Dual-use review | Write a public write-up of one finding, then review it for detail that only helps an attacker; a classmate reviews it independently | Write-up, your review, the classmate's review, and the diff showing what you removed | 3 h |
| 13 · AI-assisted report, measured | Produce a full report with AI assistance on findings you know completely; measure the result | Report, an error table (invented finding, wrong CWE, inflated severity, unfit remediation), your AI-use policy and contract clause, and a local-model configuration for sensitive drafting | 4 h |

## Projects

### P1 · Report rescue and severity calibration (L1, ~6 hours)

**Real-world inspiration.** Consultancies routinely inherit a previous vendor's report that the client could not act on, and the first job is to turn it into something a team can schedule.

**What to build.** Take a provided weak report (raw scanner output, inconsistent severities, no methodology, no evidence) covering about 25 findings, plus the underlying lab environment, and rebuild it as a professional deliverable.

**Acceptance criteria**
- Every retained finding is verified in the lab; every unverifiable finding is removed and listed as "reported by the previous vendor, not reproducible", with what you tried.
- Each finding has: root cause, CWE, the requirement or control it breaks, minimum sufficient evidence, reproduction steps, local fix, structural fix, and a CVSS v4.0 vector.
- Severities re-derived from the metrics, with EPSS and KEV context where a known vulnerability is involved, and at least four changes from the original with the reason given.
- Findings grouped by root cause: no more than one third are single-host or single-endpoint items.
- Executive summary of at most 400 words that a non-technical reader can act on, with the three decisions being asked for.
- A 30/60/90-day remediation plan with owners and effort estimates, and a residual-risk statement.
- A calibration appendix comparing your severities with the original and with official scores where they exist.

**Stretch goals.** Produce a second version of the report for an auditor, mapped to ISO/IEC 27001 Annex A controls; add a one-page version in Hindi or another Indian language for a non-English-speaking client stakeholder.

**What it proves to an employer.** You can turn noise into a plan, and you will not pass on a finding you have not verified.

### P2 · Disclosure programme and triage operation (L2, ~15 hours)

**Real-world inspiration.** Any product that is used gets unsolicited vulnerability reports. Companies that have no channel receive them on social media; companies with an untriaged bounty programme drown. Setting this up well is a standard product-security task, and in some sectors it is mandated.

**What to build.** A complete vulnerability disclosure programme for a real open-source project (ideally one you contribute to) or for a small product company you define, and then operate it for two weeks against a simulated and, if possible, real intake.

Deliverables:

1. **Internal handling (ISO/IEC 30111):** intake channel, triage owner, severity rubric, fix path, SLAs by severity, escalation, release coordination, record keeping.
2. **External policy (ISO/IEC 29147):** scope and asset list, prohibited actions, data rules, response and fix timelines, credit policy, disclosure terms, safe-harbour text with its limits stated honestly.
3. **Mechanics:** `security.txt` per RFC 9116, a monitored channel, an encryption option (PGP or an equivalent), templates for acknowledgement, request for information, validity decisions, fix notification and public credit.
4. **Decision document:** VDP or bounty, with budget, triage capacity, expected volume and the reasoning; if a bounty, the reward table and its logic.
5. **Operation:** two weeks of live triage. Handle the 20 simulated reports from Lab 8 plus any real submissions, with response times recorded against your SLA.
6. **Advisory practice:** produce two advisories (one for a real fixed issue if available, otherwise a reconstruction) with CWE mapping, affected versions, and user action; request an identifier through the correct route for a real issue.
7. **Retrospective:** what your SLAs cost, what you would change, where researchers would be frustrated, what volume would break your design.

**Acceptance criteria**
- The programme is adopted by, or formally offered to, a real project, with the correspondence included; if offered and declined, the response is included.
- Internal handling exists before the public policy, with named owners and realistic SLAs.
- Policy and safe-harbour text reviewed by a classmate acting as a hostile lawyer; their objections and your responses are included.
- All 20 simulated reports triaged correctly with reasoning, including correct identification of duplicates, out-of-scope items and unverifiable AI-generated submissions.
- Every response meets your own published SLA, or the breach is recorded and explained.
- Two advisories written to a standard a downstream user can act on.
- A one-page comparison of your programme against two real programmes' policies, with the dates you read them.

**Stretch goals.** Automate intake triage with a scoring checklist (not an automatic verdict) and measure its agreement with your decisions; add a researcher-facing FAQ; write the regulatory annex for an Indian entity covered by CERT-In's reporting directions.

**What it proves to an employer.** You can build and run the receiving side of security research, which is what a product security team actually needs when it hires.

### P3 · Client-grade engagement report, retest and bounty log (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** The deliverable a consultancy hires on: a full engagement report, a defended debrief, a retest that closes findings, and a professional record of lawful bounty participation. A sanitised version is the strongest single artefact in a tester's portfolio.

**What to build.** Three connected pieces.

**Part A · The report (about 15 hours).** Take your own fullest engagement from OFF302, OFF303 or OFF304 and produce the client-grade report: scope and authorisation, methodology and coverage against a named standard, findings ordered by business risk with full metadata, systemic observations, remediation roadmap with effort and owners, residual risk, "what we did not test", and appendices (activity log, evidence index, tool versions, severity method). Then deliver a 30-minute debrief to the environment's owner, including a severity challenge you must handle live, and write the debrief minutes with the decisions taken.

**Part B · The retest (about 8 hours).** After the owner fixes what they choose to fix, retest every finding. Produce a closure report: closed with evidence, partially fixed with the remaining risk, fixed elsewhere, or risk accepted with an expiry. Add regression tests or detection rules for at least five findings so they cannot silently return, and write the recurrence-prevention recommendations.

**Part C · The bounty and disclosure log (about 7 hours).** A professional record of lawful participation: at least three programs selected with written reasoning from their policies; a documented time budget; every submission you made, with the policy clause that authorised the activity, the submission text, the outcome (accepted, duplicate, informative, rejected) and what you learned; or, where no valid finding arises in the time budget, a rigorous analysis of what you tested within scope, why nothing was found, and the economics of your attempt. Plus one coordinated disclosure handled end to end on a legal target (your own code, an open-source dependency, a training application's upstream project) with its full timeline, or a critique-based case study of a published disclosure if none arises.

**Acceptance criteria**
- The report is reproducible: a third party can re-derive every finding from it, and the owner confirms this in writing.
- Severity: every rating has its vector and its environmental justification; at least two are challenged in the debrief and handled correctly (defended or conceded with reasoning).
- Coverage is stated against a named standard, with every gap justified.
- The closure report accounts for 100% of findings, with evidence for every closure; at least five regression tests or detections are merged and shown working.
- The bounty log contains, for every action taken, the program clause that authorised it; no activity outside any program's scope; no third-party data retained.
- The disclosure (or case study) includes the full timeline, the advisory, the CWE mapping, and a dual-use review of anything public.
- Evidence handling: full chain from capture to certified destruction, with personal data minimised and documented.
- The public portfolio version is reviewed by a classmate for client confidentiality and dual-use content, and their sign-off is included.

**Stretch goals.** Produce an audit-ready version mapped to ISO/IEC 27001 Annex A and one regulator's expectations; run a double-blind reporting experiment where two classmates write reports from the same findings and compare what each client would do; publish the recurrence-prevention guidance as a short open document other student teams can use.

**What it proves to an employer.** You can be put in front of a client with a report, defend it, close the loop, and operate in bug bounty and disclosure channels without creating legal or reputational risk.

## Feeds into

- [OFF401 Red Teaming, Adversary Emulation and Purple Teaming](../../year_4/OFF401_red_teaming_adversary_emulation_and_purple/README.md): exercise reporting is a different genre — narrative, attack path and detection outcomes — built on the reporting discipline here.
- [OFF404 Vulnerability Research, Secure Code Review and Responsible Disclosure](../../year_4/OFF404_vulnerability_research_secure_code_review/README.md): the disclosure programme and advisory practice are applied to real bugs you find in upstream code.
- [OFF402 Mobile and API Security Testing](../../year_4/OFF402_mobile_and_api_security_testing/README.md) and [OFF403 AI and LLM Red Teaming](../../year_4/OFF403_ai_and_llm_red_teaming/README.md): both produce findings that are reported to this standard.
- [IND401 Industry Co-op Studio](../../../../05_shared_years_3_to_5/IND401_industry_co_op_studio/README.md): the report and debrief are the artefacts a co-op host will judge you on.
- [SEC305 Governance, Risk and Compliance](../../../cybersecurity_defense/year_3/SEC305_governance_risk_and_compliance/README.md): where severity, exceptions and metrics meet the organisation's risk register.
- [06 Career and market readiness · portfolio](../../../../06_career_and_market_readiness/06_portfolio_resume_github/README.md): the sanitised report and disclosure log are portfolio centrepieces.

_Last reviewed: 2026-10_
