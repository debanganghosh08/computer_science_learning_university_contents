# OFF303 · Labs and projects

**Targets.** Everything here runs inside the isolated lab you build in Lab 2, on virtual machines you installed yourself, or on a licensed platform inside its terms. Your lab must not be able to reach the campus, hostel, home or ISP network: you prove this in Lab 2 and re-prove it in P1. Scanning or probing a network you do not own is a criminal offence in India, the United Kingdom, the United States and most other jurisdictions, regardless of intent (see [OFF301](../OFF301_ethics_law_rules_of_engagement_and_methodology/README.md)). Submissions containing evidence from any system outside your lab or a licensed platform fail the course.

**Discipline.** Every lab day produces a timestamped activity log: source address, target, tool, command, time, and what changed. The log is a graded deliverable, because in professional work it is the only thing that proves what you did and did not do.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Assessment plan and safety | Write an assessment plan in NIST SP 800-115 structure for your lab estate, with a pre-flight safety checklist and a do-not-touch policy | Plan, checklist, policy, and a one-page note on who could authorise each target | 3 h |
| 2 · Lab build with telemetry | Build a three-segment isolated lab (corporate, server, DMZ) with a router VM, at least six deliberately vulnerable or evaluation targets, and a telemetry pipeline (Sysmon/auditd, syslog, Zeek or Suricata, OpenSearch or Elastic) | Topology diagram, isolation evidence, target and licence register, a day of baseline telemetry, rebuild-from-code script | 8 h |
| 3 · Discovery and inventory | Discover and inventory the estate at layers 2–4, including IPv6 and UDP; reconcile against a deliberately wrong asset register | Inventory with confidence and owner columns, reconciliation report, and the commands with every flag explained | 4 h |
| 4 · TLS and cryptographic configuration | Audit five services with `testssl.sh`, fix chains, automate renewal with ACME, harden SSH and one database transport | Before/after audits, configuration diffs, renewal automation evidence | 4 h |
| 5 · CIS Benchmark audit | Audit one Linux and one Windows host against a CIS Benchmark level you choose and justify | Audit results, exception register with justifications, top-ten deviation list with fixes | 5 h |
| 6 · Remediation as code | Write an Ansible (or equivalent) hardening role, apply it to the whole lab, add drift detection | Playbook, before/after benchmark scores, drift alert firing on a deliberate change | 5 h |
| 7 · Authenticated assessment and prioritisation | Scan unauthenticated and authenticated; verify ten findings by hand; re-rank 200 findings with CVSS v4.0 environmental metrics, EPSS and KEV | Comparison table, verification notes (true/false/unverifiable), re-ranked plan with the top ten defended | 5 h |
| 8 · Local-network defences | Inventory plaintext and legacy protocols; deploy and verify DHCP snooping, dynamic ARP inspection, port security, 802.1X and message signing where the lab supports them; write three network detections | Defence verification per control, compatibility notes, three tested Zeek or Suricata rules | 6 h |
| 9 · Directory configuration audit | Audit the lab domain: privilege groups, delegation, service accounts, stale objects, object permissions; run a review tool (BloodHound Community Edition or PingCastle) against your own domain | Prioritised hardening list with the cause and fix for each class, plus the tool output converted into a remediation backlog | 6 h |
| 10 · Identity hardening | Implement tiered administration, group-managed service accounts, Local Administrator Password Solution, Protected Users; write five identity detections and a recovery runbook | Implementation evidence, re-run audit showing the change, detections tested, runbook | 6 h |
| 11 · Reachability matrix and policy review | Define expected reachability for three segments, automate the matrix, break a rule deliberately and show the test failing; review a provided 300-rule firewall policy | Automated matrix with evidence, failure demonstration, the ten worst rules with reasons and fixes | 5 h |
| 12 · Report and detection gap table | Turn one engagement's findings into a report grouped by root cause with a 90-day plan; replay your activity log against telemetry | Report draft, detection gap table (detected / not detected / rule that would catch it) | 4 h |
| 13 · Purple team day | Validate detections for ten ATT&CK techniques in your own lab with Atomic Red Team and CALDERA; measure coverage and fix the gaps | Coverage report before and after, the rules you wrote, ATT&CK Navigator layer | 5 h |

## Projects

### P1 · Lab, inventory and baseline (L1, ~6 hours)

**Real-world inspiration.** Every security team's first honest answer to "are we exposed?" depends on an asset inventory, and almost every organisation's inventory is wrong. CIS Controls 1 and 2 are first in the list for this reason.

**What to build.** Your isolated lab, documented as if it were a client estate, with a trustworthy baseline: inventory, ownership, configuration baseline, telemetry and the authorisation record that makes all of it legal.

**Acceptance criteria**
- Topology diagram and configuration evidence showing lab traffic cannot leave the isolated networks (tested, not asserted).
- Asset register of at least eight hosts with operating system, services, versions, owner, criticality and the authorisation covering each.
- Discovery results reconciled against the register: every discovered asset explained, every registered asset found or accounted for, confidence stated per service.
- A configuration baseline captured for every host (benchmark score, running services, listening ports, accounts) in a form you can diff later.
- Telemetry pipeline collecting host and network events, with one day of baseline data and a documented retention setting.
- A rebuild script that recreates the estate from code in under an hour, with licence terms recorded for every image used.
- An activity log for the whole project and a `LEGALITY.md` stating the authority for each target.

**Stretch goals.** Add a second site segment connected over a VPN and extend the matrix; add an IPv6-only segment and redo discovery; publish the rebuild code so classmates can reproduce your estate.

**What it proves to an employer.** You can establish the ground truth an infrastructure programme depends on, and you work with documented authority and an audit trail.

### P2 · Hardening and vulnerability management programme (L2, ~15 hours)

**Real-world inspiration.** Most infrastructure security work is not finding new weaknesses; it is running a programme that keeps a 500-host estate patched, hardened, inventoried and monitored, and proving it to an auditor. This is what internal security engineers and CERT-In empanelled auditors examine.

**What to build.** A complete programme for your lab estate, with the artefacts a real one needs:

1. **Benchmark compliance:** audits of all hosts against a chosen CIS Benchmark level, an exception register with justification and expiry per exception, and a hardening role in code that raises every host above an agreed score.
2. **Vulnerability management:** authenticated assessment of the whole estate, verification of the top findings, prioritisation with CVSS v4.0 environmental metrics plus EPSS and KEV, patch SLAs by severity and asset criticality, a compensating-control plan for at least one asset you cannot patch, and an exception process.
3. **Transport and credential hygiene:** TLS and SSH configuration standard applied estate-wide with automated certificate renewal; password and service-account policy mapped to NIST SP 800-63B; removal of legacy protocols with a documented compatibility plan.
4. **Identity hardening:** tiered administration, managed service accounts, local administrator password management, stale-object cleanup, and the re-run audit proving the improvement.
5. **Measurement:** four programme metrics (for example mean time to remediate by severity, benchmark drift, recurrence rate, inventory accuracy), measured twice, with the change explained.
6. **Governance:** mapping of the programme to ISO/IEC 27001:2022 Annex A controls and to CIS Controls, plus a one-page report to a hypothetical leadership team.

**Acceptance criteria**
- Every host's benchmark score improves measurably, and the improvement is reproduced by running the hardening role on a freshly rebuilt host.
- Drift detection fires on a deliberately reintroduced misconfiguration within one cycle.
- At least ten scanner findings verified by hand, with at least two shown to be false positives and the reason identified.
- The prioritised plan is defensible: for the top ten findings, EPSS, KEV status, exposure and asset criticality are all stated, and three of the ten are ranked differently from raw CVSS with the reason given.
- Identity audit shows no standing administrative credentials on workstation-tier hosts and no delegation or permission defect on the prioritised list.
- Metrics are measured at two points in time with the delta explained, not estimated.
- Nothing in the programme requires an action that would be unlawful without authorisation; the authority for each is recorded.

**Stretch goals.** Add a patch-testing pipeline that validates an update in a staging snapshot before production; add automated benchmark auditing to CI so every lab rebuild is scored; write the business case for one control with cost and risk-reduction reasoning.

**What it proves to an employer.** You can run the unglamorous programme that actually reduces risk, measure it honestly, and show an auditor the evidence.

### P3 · Full infrastructure assessment with detection gap analysis (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** The modern version of an infrastructure penetration test is not a list of CVEs — it is an assessment that tells the client what is exposed, what is misconfigured, whether their segmentation claims hold, and what their monitoring would have seen. Mature clients buy the last part most.

**What to build.** A full assessment of an unfamiliar lab estate — swap estates with a classmate (each of you authorises the other in writing, using the OFF301 pack), or use a deliberately vulnerable multi-host lab you have not seen before.

Deliverables:

1. **Engagement pack:** signed authorisation, scope annex, rules of engagement with stop conditions, fragile-asset list, deconfliction channel, activity log template.
2. **Plan:** objectives, techniques mapped to NIST SP 800-115, the coverage committed to, exclusions, and the safety controls.
3. **Execution:** discovery and inventory; TLS and cryptographic review; host and service configuration audit against a benchmark; authenticated vulnerability assessment with hand verification; local-network weakness-class review; directory and identity configuration audit; segmentation validation with a reachability matrix. Validation stays non-destructive throughout: you confirm a weakness exists by configuration, version and behaviour evidence, not by exploiting it.
4. **Detection gap analysis:** your own activity log replayed against the estate's telemetry, a table of detected and undetected activity mapped to ATT&CK, and the rules that would close each gap — written, deployed and tested.
5. **Report:** executive summary, methodology, findings grouped by root cause with CWE, CVSS v4.0 vectors, EPSS/KEV context, asset criticality, evidence and remediation; systemic findings (inventory, baseline, patch cadence, identity model, monitoring); a 30/60/90-day plan; residual risk and what was not tested.
6. **Debrief and retest:** present to the owner, defend two severities under challenge, then retest after their fixes and issue a closure report.
7. **Portfolio version:** a sanitised public write-up with no third-party data and no operational attack detail, dual-use reviewed by a classmate.

**Acceptance criteria**
- At least 20 findings across at least six areas (exposure, patching, configuration, transport, identity, segmentation, monitoring), each with evidence and a fix.
- At least three findings that the scanner output did not report, found by configuration review, policy review or reasoning.
- Segmentation validated with an automated matrix: at least one claimed boundary either proven or disproven with per-cell evidence.
- Detection gap table covers every technique class in your activity log; at least five new detections written, deployed and shown to fire.
- Report groups findings by root cause: no more than one third of the findings are host-specific.
- Severity ratings include environmental metrics from the estate's real criticality, and two are defended live.
- Retest closes at least 70% of findings with evidence, with every remaining finding explained.
- Activity log reconciles exactly with the telemetry record; no action outside scope.

**Stretch goals.** Run the engagement in an assumed-breach frame (start from one low-privilege host the owner gives you) and report what the identity model allowed — the preparation for [OFF401](../../year_4/OFF401_red_teaming_adversary_emulation_and_purple/README.md); add a cost model for the remediation plan; automate the whole assessment's evidence collection so a retest takes a day.

**What it proves to an employer.** You can assess an estate you have never seen, prove or disprove the client's own claims about it, and leave the defenders measurably better at seeing the next intrusion.

## Feeds into

- [OFF304 Cloud and Container Security Testing](../OFF304_cloud_and_container_security_testing/README.md): the same method applied where the network is software and the provider's policy limits what you may test.
- [OFF305 Reporting, Remediation and Bug Bounty Practice](../OFF305_reporting_remediation_and_bug_bounty_practice/README.md): the P3 report is rewritten to professional standard with full severity and remediation workflow.
- [OFF401 Red Teaming, Adversary Emulation and Purple Teaming](../../year_4/OFF401_red_teaming_adversary_emulation_and_purple/README.md): the lab, telemetry and detection-validation work in Lab 13 become threat-informed exercise design.
- [OFF403 AI and LLM Red Teaming](../../year_4/OFF403_ai_and_llm_red_teaming/README.md): the lab and authorisation discipline carry over to testing AI systems you deploy yourself.
- [SEC301 Network Security and Defense](../../../cybersecurity_defense/year_3/SEC301_network_security_and_defense/README.md) and [SEC401 Detection Engineering and Threat Hunting](../../../cybersecurity_defense/year_4/SEC401_detection_engineering_and_threat_hunting/README.md): the defensive side of everything in Chapters 7–10.
- [SAR303 Zero Trust Architecture](../../../security_architecture/year_3/SAR303_zero_trust_architecture/README.md): the architecture that the segmentation findings in Chapter 9 usually point to.

_Last reviewed: 2026-10_
