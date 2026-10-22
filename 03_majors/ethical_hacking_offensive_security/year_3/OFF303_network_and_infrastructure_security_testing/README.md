# OFF303 · Network and Infrastructure Security Testing

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 3 · 5 | 4 (≈ 120 hours) | L2 → L3 | [CS213 Security Foundations](../../../../02_year_2_core_computer_science/semester_4/CS213_security_foundations/README.md); [OFF301](../OFF301_ethics_law_rules_of_engagement_and_methodology/README.md) strongly recommended first | [OFF304](../OFF304_cloud_and_container_security_testing/README.md), [OFF305](../OFF305_reporting_remediation_and_bug_bounty_practice/README.md), [OFF401](../../year_4/OFF401_red_teaming_adversary_emulation_and_purple/README.md), [OFF403](../../year_4/OFF403_ai_and_llm_red_teaming/README.md) |

Part of the [Ethical Hacking and Offensive Security (Authorized Testing) major](../../README.md).

**Scope of this course, stated plainly.** The catalogue title is "Network and Infrastructure Security Testing". The content is scoped to concepts, defence, hardening, detection and legal labs. You learn how networks and server estates are assessed: inventory, configuration review, authenticated vulnerability assessment, segmentation validation, credential-policy review, and the hardening and detection work that follows. You learn **what each class of weakness is, why it works, what it looks like in logs, and how to remove it**. You will not find exploitation procedures, exploit or implant code, credential-attack recipes, lateral-movement tradecraft, or evasion techniques. Where a technique exists only to gain access without authority, this course names the class, gives the defence, and stops.

**Where you practise.** A lab you build yourself: a hypervisor on your own machine, an isolated host-only network, and intentionally vulnerable virtual machines that exist for training (Metasploitable, VulnHub images, the GOAD "Game of Active Directory" lab from Orange Cyberdefense, a Windows evaluation domain you install yourself), plus licensed platforms (Hack The Box, TryHackMe) inside their terms and public CTFs. Nothing in this course is ever pointed at a campus, hostel, employer, ISP or cloud network you do not own. The authorisation pack from OFF301 comes first, every time.

## Why this course matters now

Infrastructure findings are where incidents actually begin. Mandiant's *M-Trends 2026* reports exploited vulnerabilities and stolen credentials as leading initial vectors and measures attacker hand-offs in seconds, not hours; CISA's emergency directive ED 25-03 (September 2025) ordered US federal agencies to find and mitigate compromised network edge devices, a class of asset that is often unpatched because nobody owns it. The vulnerability pipeline that infrastructure teams depend on is under strain: NIST said in April 2026 that CVE submissions grew 263% between 2020 and 2025 and narrowed which records it enriches, and the MITRE-run CVE programme needed an emergency contract extension in April 2025. The practical consequence for a tester is that "we scanned and patched the criticals" is no longer a strategy. The valuable skills are asset discovery that finds the forgotten device, authenticated configuration review against a benchmark, segmentation validation that proves a blast radius is contained, prioritisation using exploitation data rather than raw CVSS, and the ability to tell an operations team exactly what to change on Monday.

## Learning outcomes

By the end you can:

1. **Build and document** an isolated multi-host lab (hypervisor, host-only networks, routed segments, a small directory domain) and **justify** each isolation control.
2. **Plan** an infrastructure assessment using NIST SP 800-115 and PTES: objectives, techniques, rules, logging and post-execution steps.
3. **Discover and inventory** assets, services, versions and owners in an authorised range, and **explain** why inventory quality bounds every other control.
4. **Review** TLS and cryptographic configuration against current guidance and **fix** what you find.
5. **Audit** host and service configuration against CIS Benchmarks and SCAP content, and **remediate** with configuration as code.
6. **Run** authenticated vulnerability assessment, **triage** results with CVSS v4.0, EPSS and CISA KEV, and **produce** a patch and mitigation plan with realistic SLAs.
7. **Explain** the main local-network weakness classes (plaintext protocols, name-resolution spoofing, relay of authentication, rogue infrastructure) at a mechanism level and **deploy** the standard defences (802.1X, DHCP snooping, dynamic ARP inspection, message signing, protocol hardening).
8. **Assess** directory and identity hygiene at a configuration level (privilege tiering, delegation, service accounts, password policy, administrative paths) and **recommend** the hardening model.
9. **Validate** network segmentation and firewall policy, including micro-segmentation and zero-trust assumptions, with a documented reachability matrix.
10. **Show** what each test looks like in defenders' telemetry and **write** the detection and logging improvements your findings justify.

## Chapters and lessons

### Chapter 1 · Method, authority and safety (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 What infrastructure testing answers | Exposure, patch state, configuration drift, segmentation, credential hygiene, detection coverage; which question each technique answers | For four client objectives, pick the technique and say what it will not show |
| 1.2 NIST SP 800-115 and PTES in practice | Planning, execution, post-execution; techniques classified as review, identification and validation | Write an assessment plan for your lab in SP 800-115's structure |
| 1.3 Safety and blast radius | Fragile devices (medical, industrial, legacy embedded), scan intensity, change windows, denial-of-service risk, do-not-touch lists, OT boundaries | Write a pre-flight safety checklist and a do-not-touch policy |
| 1.4 Authority in network work | Who owns an address range; shared hosting and virtual machine neighbours; ISP and cloud terms; why "it responded to a ping" is not consent | Trace ownership for five addresses and state what you would need in writing |

**Check your understanding:** Why can a routine scan take down a device, and whose fault is that in the report? What does SP 800-115 call the difference between identification and validation? Why is an IP address a weak definition of scope?

### Chapter 2 · Building the lab (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Topology | Hypervisor choice, host-only vs NAT vs internal networks, a router virtual machine, separate "corporate", "server" and "DMZ" segments | Build the three-segment lab and prove no traffic leaves it |
| 2.2 Targets that exist to be tested | Metasploitable, VulnHub images, deliberately vulnerable directory labs (GOAD), evaluation editions of server operating systems, containers of vulnerable services | Install at least six targets and record versions and licences |
| 2.3 Telemetry from day one | Sysmon or auditd, a syslog collector, Suricata or Zeek on a mirror, an Elastic or OpenSearch stack; why you test with the lights on | Capture one day of baseline telemetry and document the pipeline |
| 2.4 Reproducibility | Snapshots, infrastructure as code (Vagrant, Ansible), rebuild scripts, documenting licence terms | Rebuild the whole lab from code in under an hour |

**Check your understanding:** Why is "host-only" not the same as isolated? Why build detection before testing? What must your lab documentation contain for a reviewer to call it safe?

### Chapter 3 · Discovery and inventory (week 3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Layer 2 and 3 discovery | ARP and neighbour discovery, ICMP, TCP and UDP probing, IPv6's effect on sweeping, rate and timing choices | Inventory your lab with `nmap` and explain every flag you used |
| 3.2 Service and version identification | Banner and protocol fingerprinting, confidence levels, why versions are often wrong, UDP's unreliability | Produce a service inventory with a confidence column |
| 3.3 Passive and public sources | Passive DNS, certificate transparency, internet-wide scan datasets, and the terms and legal limits of each; why passive comes before active on an unfamiliar estate | Build a public-information profile for a domain you own |
| 3.4 Inventory as a control | Reconciling discovery with the asset register, finding unowned assets, tagging owners, CIS Controls 1 and 2 | Reconcile your lab inventory with a deliberately wrong asset register |

**Check your understanding:** Why does an unowned asset outrank a medium-severity finding? Why is UDP discovery incomplete by nature? What does certificate transparency reveal that DNS does not?

### Chapter 4 · Transport security and cryptographic configuration (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 TLS versions and suites | TLS 1.2 and 1.3, deprecated versions and suites, forward secrecy, downgrade risk, why protocol-level attacks drove the changes | Audit five lab services with `testssl.sh` and rate each |
| 4.2 Certificates and PKI hygiene | Chains, expiry, name mismatches, internal certificate authorities, revocation, OCSP stapling, automated renewal with ACME | Fix a broken chain and automate renewal in the lab |
| 4.3 Other cryptographic surfaces | SSH key and algorithm configuration, VPN configuration, database and message-broker TLS, email transport, secrets at rest | Harden SSH and one database's transport and verify both |
| 4.4 Guidance and compliance | Mozilla server-side TLS guidance, NIST SP 800-52 and SP 800-57, and what an auditor asks for | Produce a compliant configuration profile and justify each line |

**Check your understanding:** Why does a certificate expiring tomorrow outrank a weak cipher suite in practice? What does forward secrecy protect against that nothing else does? Why is automated renewal a security control?

### Chapter 5 · Host and service hardening review (weeks 5–6)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Benchmarks and baselines | CIS Benchmarks, DISA STIGs, vendor hardening guides; benchmark level choice; exceptions with justification | Audit a Linux and a Windows host against a CIS Benchmark |
| 5.2 Automated configuration audit | OpenSCAP and SCAP content, Lynis, `auditd`/Sysmon configuration, Windows security baselines | Run OpenSCAP and Lynis; reconcile their findings with the benchmark |
| 5.3 Local privilege hygiene | Service accounts, `sudo` policy, scheduled tasks, file and registry permissions, unquoted paths, writable service binaries — as misconfiguration classes and their fixes | Find and fix five privilege-hygiene defects in the lab |
| 5.4 Patch and lifecycle management | Patch SLAs, maintenance windows, end-of-life software, firmware and network devices, compensating controls when patching is impossible | Write a patch policy and a plan for one unpatchable device |
| 5.5 Remediation as code | Ansible or similar for hardening, drift detection, proving a fix stayed fixed | Hardening playbook applied to the whole lab, with drift detection |

**Check your understanding:** Why does a benchmark need exceptions, and what makes an exception acceptable? Why do configuration findings often outnumber missing patches? What is the compensating control for a device that cannot be patched?

### Chapter 6 · Vulnerability assessment and prioritisation (week 7)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Scanner mechanics | Unauthenticated vs authenticated (credentialed) scanning, agents, plugin logic, why authenticated results are far more accurate | Scan the lab both ways and compare finding counts and accuracy |
| 6.2 False positives and negatives | Version inference errors, backported patches, disabled features, how to verify a finding without exploiting it | Verify ten scanner findings and classify each as true, false or unverifiable |
| 6.3 Prioritisation that survives a management meeting | CVSS v4.0 base vs environmental, EPSS probabilities, CISA KEV, SSVC decisions, asset criticality, exposure | Re-rank a 200-finding report and defend the top ten |
| 6.4 Programme view | Vulnerability management as a process (ISO/IEC 27001 Annex A), metrics, recurrence, exception registers, reporting to leadership | Design the programme and its four metrics for a 500-host estate |

**Check your understanding:** Why is an authenticated scan both more accurate and more dangerous? What does EPSS not know about your network? Why is recurrence a better metric than open-finding count?

### Chapter 7 · Local network weakness classes and their defences (week 8)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Plaintext and legacy protocols | Why anything unencrypted on a shared segment is a design fault; inventorying legacy protocols; migration paths | Inventory plaintext protocols in the lab and plan their removal |
| 7.2 Name resolution and address assignment | How name-resolution fallback and address assignment can be abused as a class, and the defences: disabling legacy resolution, DHCP snooping, dynamic ARP inspection, port security, 802.1X | Deploy the defences in the lab and verify each with a test case |
| 7.3 Authentication relay as a class | Why challenge-response protocols can be relayed, and the defences: message signing and channel binding, extended protection, segmenting management traffic | Enable signing requirements and document the compatibility work |
| 7.4 Rogue infrastructure and wireless | Rogue access points and switches, WPA3 and enterprise authentication, management-frame protection, guest isolation, detection of rogues | Write the wireless hardening standard and the rogue-detection rule |
| 7.5 Detection on the wire | Zeek and Suricata signatures for the classes above, baselining, where network detection beats host detection | Write and test three network detections in the lab |

**Check your understanding:** Why does disabling one legacy name-resolution protocol remove a whole class of risk? Why is message signing the structural fix rather than a mitigation? What is the cheapest detection for rogue infrastructure?

### Chapter 8 · Directory and identity infrastructure (weeks 9–10)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 How a directory is designed to work | Kerberos and ticket flow, group policy, trusts, replication, DNS dependency; the privilege model | Draw the authentication flow and the privilege tiers in your lab domain |
| 8.2 Misconfiguration classes | Over-privileged groups, dangerous delegation settings, weak service-account passwords, stale accounts, permissive object permissions, administrative credentials cached on workstations — the class, its cause, and the fix for each | Audit the lab domain and produce a prioritised hardening list |
| 8.3 The hardening model | Tiered administration and privileged access workstations, Local Administrator Password Solution, group-managed service accounts, Protected Users, credential hygiene, just-in-time admin | Implement tiering and managed service accounts in the lab |
| 8.4 Review tooling | Configuration-review and attack-path analysis tools used by defenders (for example BloodHound Community Edition and PingCastle) run against your own domain to produce a hardening backlog | Run both against your lab, convert output into a remediation plan |
| 8.5 Detection and recovery | Identity telemetry worth collecting, detections for privilege change and anomalous authentication, forest recovery planning, backups | Write five identity detections and a recovery runbook |

**Check your understanding:** Why is tiered administration the single highest-value directory control? Why is an attack-path graph a defender's tool? What identity events must you keep for 180 days, and where does that requirement come from in India?

### Chapter 9 · Segmentation, zero trust and policy validation (week 11)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Why segmentation is tested, not assumed | Firewall rule drift, any-any rules, forgotten routes, management planes, dual-homed hosts | Build the reachability matrix for your lab's three segments |
| 9.2 Validation method | Defining expected reachability first, testing from each segment, documenting evidence, automating the matrix | Automate the matrix and fail a deliberately broken rule |
| 9.3 Firewall and policy review | Rule review by hand, shadowed and permissive rules, object hygiene, change control, policy as code | Review a provided 300-rule policy and report the ten worst rules |
| 9.4 Zero trust and micro-segmentation | NIST SP 800-207 concepts, identity-based policy, service mesh and host firewalls, what zero trust does not remove | Convert one lab segment to host-based micro-segmentation |

**Check your understanding:** Why does a reachability matrix need expected results written first? Why do management interfaces break more segmentation designs than user traffic? What does zero trust still require from network controls?

### Chapter 10 · Reporting, purple teaming and AI (weeks 12–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Reporting infrastructure findings | Grouping by root cause rather than host, systemic findings, remediation that operations can schedule, risk acceptance | Write a report with five systemic findings and a 90-day plan |
| 10.2 Showing the defenders | Replaying your own activity log against the telemetry: what was detected, what was not, and what rule would have caught it | Produce the detection gap table for your whole engagement |
| 10.3 Detection validation | Running detection-validation tooling (Atomic Red Team, MITRE CALDERA) against your own lab to test rules, mapped to ATT&CK, as a purple-team exercise | Validate ten ATT&CK techniques' detections and report coverage |
| 10.4 AI in infrastructure assessment | Where assistants help (explaining a configuration, drafting hardening code, summarising scan output, writing detections) and where they fail (invented CVEs and settings, wrong platform versions, confident nonsense about your topology) | Measure your assistant's error rate on 20 configuration questions you know the answer to |

**Check your understanding:** Why does grouping findings by root cause change what gets fixed? Why is a detection gap table more valuable to a mature client than a vulnerability list? What would you never let an assistant do on an engagement, and why?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Assessment plan and safety checklist | Plan |
| 2 | 2 | Lab 2 · Lab build with telemetry | Isolation and rebuild evidence |
| 3 | 3 | Lab 3 · Discovery and inventory reconciliation | Inventory; **P1 due** |
| 4 | 4 | Lab 4 · TLS and cryptographic configuration | Hardened services |
| 5 | 5 | Lab 5 · CIS Benchmark audit | Audit results |
| 6 | 5 | Lab 6 · Remediation as code and drift detection | Hardening playbook |
| 7 | 6 | Lab 7 · Authenticated assessment and prioritisation | Re-ranked report |
| 8 | 7 | Lab 8 · Local-network defences and detections | Defences verified; mid-term (AI off) |
| 9 | 8 | Lab 9 · Directory configuration audit | Hardening list |
| 10 | 8 | Lab 10 · Tiering, managed accounts, identity detections | **P2 due** |
| 11 | 9 | Lab 11 · Reachability matrix and policy review | Matrix automated |
| 12 | 10 | Lab 12 · Report and detection gap table | Report draft |
| 13 | 10 | Lab 13 · Detection validation (purple team day) | Coverage report |
| 14 | 10 | P3 workshop and client debrief | **P3 due** |
| 15 | Review | Practical exam on an unseen lab estate | Final exam (AI off) |

## Working with AI in this course

- **Use AI for:** explaining an unfamiliar protocol, service or configuration setting; drafting hardening playbooks, detection rules and reachability test scripts; summarising long scanner output; turning findings into operations-friendly remediation language.
- **Do without AI (drills):** reading your own scan output before any tool summarises it; benchmark audits; the directory hardening list; the mid-term and the final practical. You must be able to justify every setting you recommend from primary documentation.
- **Verify AI output by:** checking every CVE, setting name, command flag and benchmark control against the vendor's documentation or the benchmark itself; applying the change in the lab and testing the effect; confirming the platform and version match your estate; never pasting client topology, addresses or credentials into a third-party service.
- **Where AI still fails here (show it, do not assume it):** Lab 10.4 measures it. Assistants invent registry keys, group policy paths, CVE numbers and vendor defaults, and they will confidently recommend settings that do not exist on your version. Infrastructure changes are high-blast-radius, so an unverified suggestion here breaks production rather than a web page.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs 1–13 | 25% |
| P1 · Lab build and inventory baseline | 10% |
| P2 · Hardening and vulnerability management programme | 20% |
| P3 · Full infrastructure assessment with detection gap analysis | 25% |
| Mid-term (AI off) + final practical (AI off) | 20% |

**Mastery gate.** You pass when you can, on an unseen lab estate in one working day and without AI tools: (1) produce an accurate inventory with owners and a confidence column; (2) audit two hosts against a CIS Benchmark and report the ten highest-value deviations with fixes; (3) run and verify an authenticated vulnerability assessment and re-rank its output with CVSS v4.0, EPSS and KEV into a defensible 30-day plan; (4) build and validate a reachability matrix that proves or disproves one claimed segmentation boundary; (5) deliver a detection gap table from your own activity log; (6) show that every action was inside the written scope and recorded.

## Industry reality

This is the daily work of infrastructure penetration testers, internal security engineering teams, vulnerability management teams and CERT-In empanelled auditors in India. Public anchors used in this course: NIST SP 800-115 as the assessment method, CIS Benchmarks and DISA STIGs as the hardening baselines, NIST SP 800-207 for zero trust, CISA's Known Exploited Vulnerabilities catalogue and emergency directives (including ED 25-03 on compromised edge devices), FIRST's CVSS v4.0 and EPSS, MITRE ATT&CK for describing behaviour, and the NSA/CISA hardening guidance series. The defensive counterpart courses are [SEC301 Network Security and Defense](../../../cybersecurity_defense/year_3/SEC301_network_security_and_defense/README.md) and [SEC401 Detection Engineering and Threat Hunting](../../../cybersecurity_defense/year_4/SEC401_detection_engineering_and_threat_hunting/README.md).

**Interview questions from this course**

1. *You are given a /16 and two weeks. How do you start?* Strong answer: authority and ownership first, then passive sources, then staged active discovery with rate limits and a do-not-touch list; reconcile with the asset register; prioritise by exposure and criticality; agree the fragile-asset list and the deconfliction channel before any scan.
2. *An authenticated scan reports 4,000 findings. What do you give the client?* Strong answer: deduplicate by root cause, group by owner and fix, prioritise with environmental CVSS plus EPSS and KEV, verify the top findings by hand, deliver a 30/60/90 plan with systemic recommendations (patch cadence, baseline, inventory) rather than a 4,000-row spreadsheet.
3. *How do you prove a network segment is actually isolated?* Strong answer: define expected reachability, test from inside every adjacent segment including management networks, cover all protocols and both IP versions, automate the matrix for retests, check routing and dual-homed hosts, and record evidence per cell.
4. *What are the three highest-value hardening changes in a Windows domain?* Strong answer: tiered administration with privileged access workstations, removing standing privilege and cached admin credentials (managed service accounts, Local Administrator Password Solution, just-in-time elevation), and enforcing signing and modern authentication while removing legacy protocols — each with the compatibility work it implies.
5. *Your test was never detected. Is that good news?* Strong answer: no — it is a detection finding; produce the gap table from the activity log, propose rules and telemetry, validate them with detection-validation tooling, and re-run; a quiet test means the next real intruder is quiet too.

## Resources (free first)

- **Method and standards:** [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final) · [NIST SP 800-207 (Zero Trust Architecture)](https://csrc.nist.gov/pubs/sp/800/207/final) · [Penetration Testing Execution Standard](http://www.pentest-standard.org/) · [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) · [CIS Controls](https://www.cisecurity.org/controls) · [MITRE ATT&CK](https://attack.mitre.org/)
- **Tools (defensive and assessment):** [Nmap](https://nmap.org/book/) · [testssl.sh](https://testssl.sh/) · [OpenSCAP](https://www.open-scap.org/) · [Lynis](https://cisofy.com/lynis/) · [Greenbone/OpenVAS](https://www.greenbone.net/en/community-edition/) · [Zeek](https://docs.zeek.org/) · [Suricata](https://docs.suricata.io/) · [Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) · [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) · [MITRE CALDERA](https://caldera.mitre.org/) · BloodHound Community Edition and PingCastle (directory review)
- **Hardening guidance:** [Mozilla server-side TLS configuration](https://wiki.mozilla.org/Security/Server_Side_TLS) · NIST SP 800-52 Rev. 2 (TLS) · NIST SP 800-57 (key management) · Microsoft security baselines and the Security Compliance Toolkit (Microsoft Learn) · NSA/CISA hardening guidance series
- **Legal practice environments:** [Hack The Box](https://www.hackthebox.com/) · [TryHackMe](https://tryhackme.com/) · [VulnHub](https://www.vulnhub.com/) · Metasploitable (Rapid7) · GOAD, *Game of Active Directory* (Orange Cyberdefense) · [OverTheWire](https://overthewire.org/wargames/)
- **Threat reporting for context:** [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026) · [CISA advisories and directives](https://www.cisa.gov/news-events/cybersecurity-advisories) · [CERT-In](https://www.cert-in.org.in/)

## Sources

All checked 2026-10.

- NIST, SP 800-115, *Technical Guide to Information Security Testing and Assessment* (2008) — https://csrc.nist.gov/pubs/sp/800/115/final
- NIST, SP 800-207, *Zero Trust Architecture* (2020) — https://csrc.nist.gov/pubs/sp/800/207/final
- Google Cloud / Mandiant, *M-Trends 2026* — https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026
- CISA, Emergency Directive ED 25-03 (Sep 2025) — https://www.cisa.gov/news-events/directives/ed-25-03-identify-and-mitigate-potential-compromise-cisco-devices
- NIST, "NIST updates NVD operations to address record CVE growth" (15 Apr 2026), reporting 263% growth in CVE submissions from 2020 to 2025 — https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth
- The Record, "CISA extends CVE program contract with MITRE" (Apr 2025) — https://therecord.media/cisa-extends-cve-program-contract-with-mitre
- FIRST, CVSS v4.0 — https://www.first.org/cvss/v4-0/specification-document ; EPSS — https://www.first.org/epss/ ; CISA KEV catalogue — https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- CERT-In directions of 28 April 2022 under §70B(6) of the IT Act, 2000 (including log retention for 180 days within India) — https://www.cert-in.org.in/
- Center for Internet Security, CIS Benchmarks — https://www.cisecurity.org/cis-benchmarks

_Last reviewed: 2026-10_
