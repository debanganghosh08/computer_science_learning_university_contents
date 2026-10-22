# Ethical Hacking and Offensive Security (Authorized Testing) (OFF)

| Entry requirement | Years | Major courses | Market page | Interview loop |
|---|---|---|---|---|
| [CS213 Security Foundations](../../02_year_2_core_computer_science/semester_4/CS213_security_foundations/README.md) | 3–5 | OFF301–305, OFF401–404, OFF501 | [OFF roles and market (2026)](../../06_career_and_market_readiness/01_market_map/roles/OFF_ethical_hacking_offensive_security.md) | [AI-driven interviews](../../06_career_and_market_readiness/04_ai_driven_interviews/) |

## Read this before anything else: the licence to do this work

**This major trains authorised testers, and nothing else.** The work in it is lawful only because of a document: a written authorisation from someone who owns the system and has the power to permit the test, with a scope, a window and rules of engagement. Without that document, the same keystroke that a client pays for is a criminal offence. That is not a disclaimer attached to the curriculum; it is the first course ([OFF301](year_3/OFF301_ethics_law_rules_of_engagement_and_methodology/README.md)), the first thing an employer checks, and the reason the profession exists at all.

**The law, in the jurisdictions this curriculum's readers work in.**

- **India.** The Information Technology Act, 2000 makes unauthorised access, downloading, damage and introduction of contaminants civilly liable under §43 and criminal under §66; §66C and §66D cover identity and impersonation offences; §70 and §70A protect declared "protected systems" and critical information infrastructure, where penalties are higher. CERT-In's directions of 28 April 2022, issued under §70B(6), add a six-hour incident-reporting duty and log-retention requirements for a wide range of entities — duties your findings often trigger.
- **United States.** The Computer Fraud and Abuse Act, 18 U.S.C. §1030. The Supreme Court narrowed "exceeds authorized access" in *Van Buren v. United States* (2021), and the Department of Justice announced in May 2022 that good-faith security research should not be charged under the Act. Neither change is a licence: contract, tort and state computer-crime law remain.
- **United Kingdom and EU.** The Computer Misuse Act 1990 has **no statutory research defence**, which is the subject of a continuing reform debate; Germany's §202c StGB criminalises preparing certain "hacking tools". EU instruments pull the other way for *authorised* work: DORA (Regulation (EU) 2022/2554) obliges significant financial entities to run threat-led penetration testing, governed through the ECB's TIBER-EU framework, and NIS2 and the Cyber Resilience Act create vulnerability-reporting duties.
- **Data protection on top of the crime.** The moment a test returns someone else's personal data, India's DPDP Act 2023 and the GDPR (where it applies) attach new duties about minimisation, storage and deletion — duties you own, not the client.

**What this major teaches, and what it deliberately does not.** Every course is scoped to **concepts, defence and legal labs**: why a class of weakness exists, how to look for it on a target you are authorised to test, how to prove it with the least intrusive evidence, how to fix it in code and configuration, and how to write it up so it gets fixed. You will not find working payloads, exploit chains, filter-bypass or evasion techniques, or any procedure aimed at systems you do not own. Where a technique is useful only for attacking without authority, the courses name that it exists, explain the defence, and stop. Operational attack tradecraft is learned later, under supervision, inside an employer's authorised programme — not from a public syllabus.

**Where labs run.** Your own isolated machines and virtual networks; cloud accounts you own; deliberately vulnerable training targets (OWASP Juice Shop, OWASP crAPI, PortSwigger's Web Security Academy); public capture-the-flag events (picoCTF, OverTheWire); licensed platforms (TryHackMe, Hack The Box); and bug bounty programmes inside their published scope. Nothing else, ever.

**Neighbouring majors.** [Cybersecurity Defense (SEC)](../cybersecurity_defense/README.md) trains the defenders who detect and respond; [Security Architecture (SAR)](../security_architecture/README.md) trains the people who design systems so the weaknesses are not there to find. Testers work with both constantly — in purple-team exercises, design reviews and remediation. If you want to break into systems without permission, this is the wrong curriculum and the wrong career; it ends in a criminal record, not a salary.

## 1. Who this major is for, and the roles it leads to

It suits people who read specifications closely, enjoy understanding exactly how a system is supposed to behave so they can tell when it does not, write clearly under deadline, and are comfortable being the person who says "that is out of scope, get it in writing". The stereotype of the lone breaker is wrong: most of the job is scoping calls, methodology, evidence handling and reports that developers accept.

| Role | What people in it actually do | Where this major prepares you |
|---|---|---|
| Junior penetration tester / VAPT analyst | Run scoped assessments under supervision, verify scanner output, write findings, retest fixes | [OFF301](year_3/OFF301_ethics_law_rules_of_engagement_and_methodology/README.md), [OFF302](year_3/OFF302_web_application_security_testing/README.md), [OFF305](year_3/OFF305_reporting_remediation_and_bug_bounty_practice/README.md) |
| Penetration tester (web, network, cloud) | Own engagements end to end: scope, test, evidence, report, debrief, retest | OFF302, [OFF303](year_3/OFF303_network_and_infrastructure_security_testing/README.md), [OFF304](year_3/OFF304_cloud_and_container_security_testing/README.md) |
| Application security (AppSec) engineer | Review designs and code, run the security pipeline, triage reports, teach developers, own the fix | OFF302, [OFF404](year_4/OFF404_vulnerability_research_secure_code_review/README.md), [SAR305](../security_architecture/year_3/SAR305_secure_sdlc_and_devsecops_architecture/README.md) as an elective |
| Mobile and API security tester | Assess Android and iOS apps and their backends against MASVS and the API Security Top 10 | [OFF402](year_4/OFF402_mobile_and_api_security_testing/README.md) |
| Cloud security tester / reviewer | Review cloud identity, guardrails, containers and clusters inside the provider's testing policy | OFF304 |
| Red team operator / adversary emulation engineer | Plan and run governed, threat-informed exercises; validate detections with defenders (purple teaming) | [OFF401](year_4/OFF401_red_teaming_adversary_emulation_and_purple/README.md) |
| AI red team engineer (emerging) | Threat-model AI applications and agents; build and run evaluation harnesses that measure defences | [OFF403](year_4/OFF403_ai_and_llm_red_teaming/README.md) |
| Vulnerability researcher / secure code reviewer | Review unfamiliar code for weakness classes, write static-analysis rules, disclose responsibly | OFF404, [OFF501](year_5/OFF501_frontier_seminar_ai_driven_vulnerability/README.md) |
| Bug bounty hunter (independent, alongside a job) | Work inside published programme scope, submit reproducible reports, handle duplicates and disclosure | OFF305 |
| Lead consultant → principal consultant / red team lead | Scope and price work, manage clients and juniors, sign off reports, own methodology | All of the above, plus [PRO301](../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/README.md) and [LCH502](../../05_shared_years_3_to_5/LCH502_career_launch_and_founder_studio/README.md) |

**Market in one paragraph** (details and sources on the [OFF market page](../../06_career_and_market_readiness/01_market_map/roles/OFF_ethical_hacking_offensive_security.md), checked October 2026). No official occupation separates penetration testers: they are counted with information security analysts, which the US Bureau of Labor Statistics projects to grow 21% from 2025 to 2035. ISC2's 2024 study found application security and penetration testing each cited as a skills gap by 24% of security professionals; in India, application security was the third most-cited skills need (38%) in ISC2's September 2026 study. Budgets are tight at the same time: 36% of organisations reported budget cuts and 39% hiring freezes in ISC2's 2025 study. The practical reading (**analysis**) is that testing tied to a regulatory requirement keeps being bought while discretionary red-team work is cut first, so compliance-driven skills — scope, methodology, evidence, reporting — travel better than tool collections. Indian pay for the title "Penetration Tester" is self-reported at an average base of ₹5.1 lakh with a wide range (Payscale, June 2026); do not plan a career on bug bounty income, for which no reliable public median exists.

## 2. How AI is changing authorised security testing

All facts below were checked in October 2026. Paragraphs marked **Analysis** are interpretation, not measurement; vendor statements are labelled as claims.

**What has changed (measured or documented).**

- **Mechanical testing is cheap and getting cheaper.** Scanners automated the easy findings years before language models; assistants now also draft enumeration plans, summarise scanner output, explain unfamiliar code and protocols, and produce first-draft findings and remediation text.
- **Generated code is a growing source of the weaknesses testers find.** Veracode's 2025 study of security-relevant coding tasks across more than 100 models found OWASP Top 10 weaknesses introduced in 45% of cases; Spracklen et al. (USENIX Security 2025) measured code models recommending packages that do not exist, which creates a supply-chain weakness class that did not previously exist at this scale.
- **AI systems are now a target class with their own standards.** Prompt injection, sensitive-information disclosure and excessive agency head the OWASP Top 10 for LLM Applications 2025; the OWASP Top 10 for Agentic Applications (December 2025) adds goal hijack, tool misuse and memory poisoning; NIST AI 100-2 E2025 is the adversarial machine-learning taxonomy; MITRE ATLAS is the behaviour taxonomy. This is a whole course ([OFF403](year_4/OFF403_ai_and_llm_red_teaming/README.md)) and half of an overlap ([OV05](../../04_overlaps/OV05_ai_security_safety/README.md)).
- **Attackers use AI, but the fundamentals still decide breaches.** Anthropic reported in November 2025 that a state-sponsored group used an AI agent for 80–90% of the tactical work in an espionage campaign, while noting the AI "occasionally hallucinated credentials". Google's Threat Intelligence Group documented the first malware querying a language model in live operations (PROMPTSTEAL, November 2025). Mandiant's *M-Trends 2026* nonetheless states it does "not consider 2025 to be the year where breaches were the direct result of AI", with exploits (32%) and voice phishing (11%) leading initial access.
- **Automated discovery is a real research frontier, not a product you can buy and trust.** Benchmarks and competition results are the evidence base, and reading them critically — construct validity, contamination, cost accounting — is the subject of [OFF501](year_5/OFF501_frontier_seminar_ai_driven_vulnerability/README.md).

**What is being automated (analysis).** Asset-discovery summaries, first-pass review of scanner output, repetitive configuration checks, finding write-ups and remediation drafts, developer-facing explanations, report formatting, and triage of large static-analysis outputs into candidate lists.

**What is growing in value (analysis).**

1. **Authorisation and scope discipline.** Nobody will delegate the decision to touch a production system to a tool.
2. **Business-impact judgement**: chaining low-severity issues into a real risk and explaining it to the person who funds the fix.
3. **Logic and authorisation flaws**, which have no signature and which tools reliably miss.
4. **Verification.** An AI-drafted finding is worthless until someone reproduces it; false findings cost a client's trust faster than missed ones.
5. **Testing AI systems**, where the weakness classes are new and the defences are measured, not asserted.
6. **Reporting and remediation**, because the product of this job is a document that changes what engineers build.

**How this major responds.** Every course names the AI tools that do work in its area, sets AI-off drills for the judgement parts, and requires a documented verification method. OFF301's final examination is AI-off; OFF305 requires every claim to be traced to a reproduction you ran; OFF403 treats AI systems as the target; OFF501 treats automated discovery as a research question with a measurement burden.

## 3. The 5-year path

### Years 1–2: common core (courses that matter most for this major in bold)

| Year · Semester | Courses (bold = critical for OFF) | Why it matters here |
|---|---|---|
| 1 · 1 | **[FND101](../../01_year_1_foundations/semester_1/FND101_programming_i_computational_thinking_with_python/README.md)** Programming I, **[FND102](../../01_year_1_foundations/semester_1/FND102_how_computers_work_bits_hardware/README.md)** How Computers Work, [FND103](../../01_year_1_foundations/semester_1/FND103_discrete_mathematics_for_computing/README.md) Discrete Maths, **[FND104](../../01_year_1_foundations/semester_1/FND104_the_developers_toolkit_linux_shell_git/README.md)** Linux, Shell and Git, [FND105](../../01_year_1_foundations/semester_1/FND105_ai_native_learning_and_building/README.md) AI-Native Learning, **[FND106](../../01_year_1_foundations/semester_1/FND106_technical_communication_and_professional_skills/README.md)** Technical Communication | Python for small tools; Linux fluency; writing is half of this job |
| 1 · 2 | **[FND111](../../01_year_1_foundations/semester_2/FND111_programming_ii_object_oriented_and_typed/README.md)** Programming II, [FND112](../../01_year_1_foundations/semester_2/FND112_data_structures_and_algorithms_i/README.md) DSA I, FND113 Linear Algebra and Calculus, **[FND114](../../01_year_1_foundations/semester_2/FND114_web_foundations_http_html_css_and_javascript/README.md)** Web Foundations, **[FND115](../../01_year_1_foundations/semester_2/FND115_databases_i_data_modeling_and_sql/README.md)** Databases I and SQL, [FND116](../../01_year_1_foundations/semester_2/FND116_probability_and_statistics_i/README.md) Probability and Statistics | HTTP, browsers, sessions and SQL are the substrate of web and API testing |
| 2 · 3 | [CS201](../../02_year_2_core_computer_science/semester_3/CS201_algorithms_and_complexity/README.md) Algorithms, **[CS202](../../02_year_2_core_computer_science/semester_3/CS202_computer_architecture_and_systems_programming/README.md)** Architecture and C, **[CS203](../../02_year_2_core_computer_science/semester_3/CS203_operating_systems/README.md)** Operating Systems, **[CS204](../../02_year_2_core_computer_science/semester_3/CS204_computer_networks/README.md)** Computer Networks, **[CS205](../../02_year_2_core_computer_science/semester_3/CS205_software_engineering_i_design_testing/README.md)** Software Engineering I, CS206 Maths for ML | Memory, processes, privileges and protocols explain most weakness classes; C and architecture for memory-safety review |
| 2 · 4 | **[CS213](../../02_year_2_core_computer_science/semester_4/CS213_security_foundations/README.md)** Security Foundations (entry requirement), **[CS215](../../02_year_2_core_computer_science/semester_4/CS215_cloud_and_devops_foundations/README.md)** Cloud and DevOps, **[CS211](../../02_year_2_core_computer_science/semester_4/CS211_database_systems_internals/README.md)** Database Internals, [CS212](../../02_year_2_core_computer_science/semester_4/CS212_distributed_systems_i/README.md) Distributed Systems I, [CS214](../../02_year_2_core_computer_science/semester_4/CS214_machine_learning_foundations/README.md) ML Foundations, [CS216](../../02_year_2_core_computer_science/semester_4/CS216_programming_languages_compilers_and_interpreters/README.md) Compilers | Threat modelling, cryptography, authentication and law; cloud for OFF304; ML for OFF403; parsers and grammars for OFF404 |

### Years 3–5: the major

| Year · Semester | Major courses | Shared and overlap courses | Typical electives |
|---|---|---|---|
| 3 · 5 | [OFF301 Ethics, Law, Rules of Engagement and Methodology](year_3/OFF301_ethics_law_rules_of_engagement_and_methodology/README.md) · [OFF302 Web Application Security Testing](year_3/OFF302_web_application_security_testing/README.md) · [OFF303 Network and Infrastructure Security Testing](year_3/OFF303_network_and_infrastructure_security_testing/README.md) | [PRO301 Professional Practice: Ethics, Law and Responsible AI](../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/README.md) | [SEC303 Identity and Access Management](../cybersecurity_defense/year_3/SEC303_identity_and_access_management/README.md) or [SAR302 Threat Modeling](../security_architecture/year_3/SAR302_threat_modeling/README.md) |
| 3 · 6 | [OFF304 Cloud and Container Security Testing](year_3/OFF304_cloud_and_container_security_testing/README.md) · [OFF305 Reporting, Remediation and Bug Bounty Practice](year_3/OFF305_reporting_remediation_and_bug_bounty_practice/README.md) | [CAR301 Career Lab I](../../05_shared_years_3_to_5/CAR301_career_lab_i_dsa_mastery_portfolio_and_open/README.md) | [SAR305 Secure SDLC and DevSecOps Architecture](../security_architecture/year_3/SAR305_secure_sdlc_and_devsecops_architecture/README.md) or [SEC302 Security Operations](../cybersecurity_defense/year_3/SEC302_security_operations_soc_siem_and_monitoring/README.md) |
| 4 · 7 | [OFF401 Red Teaming, Adversary Emulation and Purple Teaming](year_4/OFF401_red_teaming_adversary_emulation_and_purple/README.md) · [OFF402 Mobile and API Security Testing](year_4/OFF402_mobile_and_api_security_testing/README.md) | [IND401 Industry Co-op Studio](../../05_shared_years_3_to_5/IND401_industry_co_op_studio/README.md); overlap course A | [SEC401 Detection Engineering and Threat Hunting](../cybersecurity_defense/year_4/SEC401_detection_engineering_and_threat_hunting/README.md) |
| 4 · 8 | [OFF403 AI and LLM Red Teaming](year_4/OFF403_ai_and_llm_red_teaming/README.md) · [OFF404 Vulnerability Research, Secure Code Review and Responsible Disclosure](year_4/OFF404_vulnerability_research_secure_code_review/README.md) | [CAR401 Career Lab II](../../05_shared_years_3_to_5/CAR401_career_lab_ii_interviews_system_design_and_ai/README.md); overlap course B | [SAR403 Security Architecture for AI Systems and Agents](../security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md) |
| 5 · 9 | [OFF501 Frontier Seminar: AI-Driven Vulnerability Discovery and Defense](year_5/OFF501_frontier_seminar_ai_driven_vulnerability/README.md) | [RES501 Research Methods](../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md) · [RES502 Reading, Reproducing and Extending Papers](../../05_shared_years_3_to_5/RES502_reading_reproducing_and_extending_papers/README.md) · [THS501 Thesis or Capstone I](../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) | — |
| 5 · 10 | — | [THS502 Thesis or Capstone II](../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md) · [LCH502 Career Launch and Founder Studio](../../05_shared_years_3_to_5/LCH502_career_launch_and_founder_studio/README.md) | One advanced elective from another major |

Prerequisite chains inside the major (from [`catalog.json`](../../catalog.json)): all five Year 3 courses need only CS213, but **take OFF301 first** — the other four assume its authorisation, methodology and severity material. Then OFF301 → OFF401; OFF302 → OFF402; OFF303 → OFF403; OFF304 → OFF404; OFF401 + OFF403 → OFF501.

**Mastery gates by stage.**

- **End of Year 3:** you can turn a one-paragraph client request into a signed authorisation pack (scope annex, rules of engagement with stop conditions, authorisation letter, third-party permission list) in three hours with AI off; plan and run an assessment of an authorised web application and an authorised network segment against a named methodology; rate findings with CVSS v4.0 and defend each rating under challenge; and deliver a report a developer can act on without asking you a question.
- **End of Year 4:** you can govern and run a threat-informed exercise with a control team and abort criteria; assess a mobile application and its API against MASVS; threat-model an AI application and build an evaluation harness that *measures* whether its defences work; and review unfamiliar code for weakness classes, write your own static-analysis rules, and take a finding through coordinated disclosure.
- **End of Year 5:** you can read the primary literature on automated vulnerability discovery critically, design and run a measurement study whose results another group can reproduce, and publish it without making the world less safe.

## 4. Skill map by level

| Level | You can… | Evidence |
|---|---|---|
| L0 · Absolute beginner | Use Linux and a terminal; explain what HTTP, DNS, a hash and HTTPS do; follow a lab setup without breaking anything outside it | FND104, FND114 labs |
| L1 · Foundations | Explain TCP/IP, sessions, authentication, file permissions and the OWASP Top 10 by root cause; solve guided exercises on legal practice platforms | CS204, CS213, PortSwigger Web Security Academy |
| L2 · Practitioner (intern-ready) | Build and document an isolated lab; derive a test plan from an application's trust boundaries instead of a scanner's defaults; write a reproducible finding with evidence and a fix | OFF301 P1, OFF302 labs, OFF303 lab build |
| L3 · Professional (job-ready) | Scope and run an authorised assessment of web, network and cloud targets end to end; choose and justify an ASVS level; handle evidence and personal data lawfully; rate and defend severity; deliver a full engagement report and retest | OFF301–305 P3s; a public write-up of legal practice |
| L4 · Expert (senior, hard to replace) | Govern a red-team or purple-team exercise against a stated threat model; assess mobile, API and AI systems; measure defences before and after; review code for weakness classes and write the detection and the fix; lead disclosure with unresponsive vendors | OFF401–404 P3s; IND401; the flagship project |
| L5 · Research and frontier | Evaluate a benchmark's validity; build and measure an automated discovery or defence pipeline; publish reproducible research with dual-use judgement applied | OFF501 P3; THS501–THS502 |

## 5. Recommended overlaps and electives

Choose one overlap in Year 4 (two overlap courses). Each maps to a real job family.

| Overlap | Composed of | Why a tester takes it | Job it maps to |
|---|---|---|---|
| [OV05 AI Security and Safety Engineering](../../04_overlaps/OV05_ai_security_safety/README.md) | AIE305, OFF403, SAR403 | OFF403 is already one of its three courses, so you take the other two and learn to build and keep the defence you tested | AI security engineer, AI red team engineer |
| [OV03 DevSecOps](../../04_overlaps/OV03_devsecops/README.md) | OPS301, SAR305, SEC302 | Testing moves left: supply chain, CI/CD and policy as code are where product security work now sits | DevSecOps engineer, product security engineer |
| [OV01 Cloud Security](../../04_overlaps/OV01_cloud_security/README.md) | CLD301, SAR401, SEC303 | Most assessments now include cloud identity, guardrails and clusters | Cloud security engineer, cloud security tester |
| [OV07 Privacy Engineering](../../04_overlaps/OV07_privacy_engineering/README.md) | DEN404, SEC305, PRO301 | Engagement data is personal data; DPDP and GDPR duties become engineering work | Privacy engineer, data protection track |

**Electives worth taking:**

- [SAR302 Threat Modeling](../security_architecture/year_3/SAR302_threat_modeling/README.md) — the cheapest way to find the flaws a test would find later.
- [SAR305 Secure SDLC and DevSecOps Architecture](../security_architecture/year_3/SAR305_secure_sdlc_and_devsecops_architecture/README.md) — where your findings must land to stay fixed.
- [SEC302 Security Operations](../cybersecurity_defense/year_3/SEC302_security_operations_soc_siem_and_monitoring/README.md) and [SEC401 Detection Engineering and Threat Hunting](../cybersecurity_defense/year_4/SEC401_detection_engineering_and_threat_hunting/README.md) — purple teaming only works if you understand what defenders see.
- [SEC303 Identity and Access Management](../cybersecurity_defense/year_3/SEC303_identity_and_access_management/README.md) — identity is where most modern intrusions are decided.
- [BE305 Authentication, Authorization and Backend Security](../backend_engineering/year_3/BE305_authentication_authorization_and_backend/README.md) — build the controls you review.
- [AIE304 Tool Use and AI Agents](../ai_engineering/year_3/AIE304_tool_use_and_ai_agents_loops_harnesses_memory/README.md) and [AIE305 Evaluating LLM Systems](../ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md) — prerequisites in spirit for OFF403.
- [CLD303 Containers and Kubernetes](../cloud_engineering/year_3/CLD303_containers_and_kubernetes/README.md) — before OFF304 if your major is not cloud.
- [EMB402 Embedded and IoT Security](../embedded_systems_iot/year_4/EMB402_embedded_and_iot_security/README.md) — for device and OT assessment work.

## 6. Flagship industry project

The [OFF flagship project](../../06_career_and_market_readiness/05_industry_projects/OFF_ethical_hacking_offensive_security.md) is the **secure rebuild of a vulnerable-by-design application**, run entirely on your own local copy. You threat-model it, review its code as a professional secure-code reviewer, write a findings report, then build and prove a hardened version: every fix has a regression test that fails on the original and passes on the hardened build, every control maps to a published standard (ASVS 5.0, CWE), and the security checks run in CI so the flaws cannot come back. The chatbot feature is hardened and measured against the OWASP LLM Top 10, and the app ships a disclosure policy and a `security.txt`.

It is deliberately a *defensive* flagship. Employers do not buy vulnerability lists; they buy fewer vulnerabilities. The public write-up describes weakness class, impact, fix and verification — never exploit detail. The course projects to reuse are OFF301 P1, OFF302 P3, OFF305 P3, OFF403 P3 and OFF404 P3.

## 7. Certifications worth having (optional, never required)

Certifications are résumé filters, not proof of skill; Indian consultancies and government-adjacent employers filter on them more than product companies do. What actually gets you hired is a public record of legal practice: write-ups, CTF results, the flagship project and reports a stranger can follow. **Names, versions, prices and exam formats change often — check the vendor's own page before paying.**

| Certification | Stage | Honest value note (checked October 2026) |
|---|---|---|
| PortSwigger Burp Suite Certified Practitioner | Year 3 | Practical web exam from the makers of Burp Suite, prepared for with the free Web Security Academy, so the cost of entry is low. A strong early signal for AppSec and web testing roles |
| CompTIA PenTest+ | Year 3–4 | Vendor-neutral and unusually strong on planning, scoping, legal and compliance and reporting — the parts of OFF301 and OFF305 that employers test. Knowledge plus performance-based questions; pair it with labs |
| Hack The Box CBBH / CPTS | Year 3–4 | Practical, report-heavy exams taken after HTB Academy paths. CBBH is web and bug-bounty oriented; CPTS is a full penetration test ending in a client-style report. Closer to the real deliverable than knowledge exams |
| TCM Security PNPT | Year 4 | A multi-day practical exam that ends in a professional report and a live debrief with an assessor. Lower cost than OSCP and explicitly report-weighted |
| OffSec OSCP (PEN-200) | Year 4 | The best-known hands-on certification: a roughly 24-hour practical exam against a lab network followed by a marked report. Still the most-requested filter for tester roles. Expensive, and OffSec has recently changed naming and validity (an OSCP+ variant with a renewal period) — confirm the current structure on OffSec's page |
| Cloud security certifications (AWS Security – Specialty, Microsoft AZ-500 or SC-100, Google Professional Cloud Security Engineer) | After OFF304 | Worth one, because almost every assessment now includes cloud configuration review and because the provider's own testing policy is part of your authorisation |
| GIAC GPEN / GWAPT | Year 4–5, or employer-paid | Well-respected penetration testing (GPEN) and web application (GWAPT) credentials tied to SANS courses, with hands-on question formats. Very expensive; normally employer-funded, not a student purchase |
| CREST (CPSA → CRT → CCT) | After graduation, for UK-facing work | CREST certifications function as the competence requirement in UK and other regulated testing schemes, which matter for CBEST- and CHECK-style engagements. Irrelevant if you will not work in those markets |
| CEH (EC-Council) | Optional | Appears in many Indian and public-sector job filters, and resellers cite recognition under the US DoD 8140 framework, so it can get a CV past HR. EC-Council markets an AI-integrated v13 (vendor claim). As evidence of hands-on skill it is weaker than any practical exam above |
| CERT-In empanelment | Not a personal certification | CERT-In empanels auditing **organisations**, not individuals. Working at an empanelled firm is the usual route to regulated assessment experience in India |

## 8. The interview loop

Typical loop (varies by employer; details on the [OFF market page](../../06_career_and_market_readiness/01_market_map/roles/OFF_ethical_hacking_offensive_security.md)):

1. **Fundamentals screen:** HTTP, browsers, authentication and session handling, common weakness classes by root cause, networking, Linux and Windows basics.
2. **Practical assessment in a provided lab:** find and document issues in an intentionally vulnerable application, inside the stated scope and time box.
3. **Report review:** you submit a sample report or write up a finding. Clarity, reproducibility, severity reasoning and the quality of the fix advice are scored — this round eliminates more candidates than the lab does.
4. **Ethics and legal scenario:** "you find customer data outside scope; what do you do, in order?" Answer with: stop, do not test further, record, report through the agreed channel, get scope extension in writing, note it as an unverified observation.
5. **Behavioural and client communication**, especially at consultancies: explaining risk to a non-specialist, handling a client who wants a finding downgraded, working with developers who disagree.

Some employers now allow or expect AI tools in take-homes and assess how you verify their output; others forbid them. Read each round's instructions. Prepare with the interview questions at the end of every OFF course README, [CAR401](../../05_shared_years_3_to_5/CAR401_career_lab_ii_interviews_system_design_and_ai/README.md), and the [AI-driven interviews](../../06_career_and_market_readiness/04_ai_driven_interviews/) section.

## 9. Fast track for working professionals

For people already working in development, IT or system administration, networking, QA or defensive security. Budget 12–18 months at 12–15 hours a week. Skip what you can already prove with a course mastery gate — but **do not skip OFF301**, whatever your background.

| Months | Do | Notes |
|---|---|---|
| 0–1 | CS213 (skim what you know); OFF301 Chapters 1–4 and P1 | The authorisation pack is the artefact that makes everything after it lawful |
| 1–4 | OFF302 labs and P3, plus the free PortSwigger Web Security Academy end to end | Fastest route to a junior AppSec or VAPT role; take Burp Suite Certified Practitioner if your target employers filter on certificates |
| 4–6 | OFF305 (reporting) and OFF301 Chapters 7–8 (severity, disclosure) | The report is the product; this is where most self-taught candidates are weakest |
| 6–9 | OFF303 or OFF304, depending on target role (network estate or cloud) | Build the isolated lab in OFF303 even if you choose cloud |
| 9–12 | OFF404 (secure code review) if you come from development; OFF402 if you come from mobile; OFF403 if you come from ML or AI engineering | Each one is the shortest path from your existing skill to a paid specialism |
| 12–15 | The flagship project, then OFF401 Chapters 1–4 for exercise governance | The flagship is the portfolio centrepiece; it is defensive, so it is safe to publish |

**Common transitions.**

- **Backend or full-stack developer → AppSec engineer:** OFF302, OFF404, OFF305. Your code-reading speed is the advantage; the gap is methodology and reporting.
- **System or network administrator → penetration tester:** OFF301, OFF303, OFF305.
- **Cloud or platform engineer → cloud security tester:** OFF301, OFF304, plus OV01 or OV03.
- **SOC analyst or detection engineer → purple team:** OFF301, OFF401, then OFF403.
- **QA or test engineer → AppSec:** OFF302 and OFF404; your test-design and evidence habits transfer directly.
- **ML or AI engineer → AI red team:** OFF301 (non-negotiable), OFF403, then OV05.

## Sources

All checked October 2026.

- OFF market page and its sources (BLS, ISC2 2024, 2025 and India 2026 studies, Payscale) — [roles/OFF_ethical_hacking_offensive_security.md](../../06_career_and_market_readiness/01_market_map/roles/OFF_ethical_hacking_offensive_security.md)
- US BLS, Occupational Outlook Handbook: Information Security Analysts (2025–35 projections) — https://www.bls.gov/ooh/computer-and-information-technology/information-security-analysts.htm
- ISC2, 2024 Cybersecurity Workforce Study — https://www.isc2.org/Insights/2024/09/Employers-Must-Act-Cybersecurity-Workforce-Growth-Stalls-as-Skills-Gaps-Widen ; 2025 study (4 Dec 2025) — https://www.isc2.org/Insights/2025/12/2025-ISC2-Cybersecurity-Workforce-Study ; India study (24 Sep 2026) — https://www.isc2.org/insights/2026/09/research-india-cybersecurity-workforce-reaches-a-turning-point-skills-ai
- Payscale India, Penetration Tester (self-reported; Jun 2026) — https://www.payscale.com/research/IN/Job=Penetration_Tester/Salary
- The Information Technology Act, 2000 (India, as amended), §§43, 66, 66C, 66D, 70, 70A, 72; CERT-In directions under §70B(6), 28 April 2022 — https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf ; Digital Personal Data Protection Act, 2023 (India)
- 18 U.S.C. §1030 — https://www.law.cornell.edu/uscode/text/18/1030 ; *Van Buren v. United States*, 593 U.S. (2021); US Department of Justice, revised CFAA charging policy (May 2022)
- Computer Misuse Act 1990 (UK) — https://www.legislation.gov.uk/ukpga/1990/18/contents ; Regulation (EU) 2022/2554 (DORA); ECB, TIBER-EU framework (2018); Bank of England, CBEST; Directive (EU) 2022/2555 (NIS2); Regulation (EU) 2024/2847 (Cyber Resilience Act)
- NIST, SP 800-115 *Technical Guide to Information Security Testing and Assessment* — https://csrc.nist.gov/pubs/sp/800/115/final
- OWASP Web Security Testing Guide — https://owasp.org/www-project-web-security-testing-guide/ ; Application Security Verification Standard 5.0.0 (30 May 2025) — https://github.com/OWASP/ASVS/releases/tag/v5.0.0_release ; Top 10:2025 — https://top10.owasp.org/2025 ; API Security Top 10 (2023) — https://owasp.org/API-Security/editions/2023/en/0x11-t10/ ; Top 10 for LLM Applications 2025 — https://genai.owasp.org/llm-top-10/ ; Top 10 for Agentic Applications (9 Dec 2025) — https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
- NIST AI 100-2 E2025, *Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations* — https://csrc.nist.gov/pubs/ai/100/2/e2025/final ; MITRE ATLAS — https://atlas.mitre.org/ ; MITRE ATT&CK — https://attack.mitre.org/
- FIRST, CVSS v4.0 specification — https://www.first.org/cvss/v4-0/specification-document ; EPSS — https://www.first.org/epss/ ; CISA Known Exploited Vulnerabilities catalogue — https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- ISO/IEC 29147:2018, *Vulnerability disclosure*; ISO/IEC 30111:2019, *Vulnerability handling processes*; RFC 9116 (`security.txt`) — https://www.rfc-editor.org/rfc/rfc9116.html
- Veracode, "AI-Generated Code Poses Major Security Risks in Nearly Half of All Development Tasks" (30 Jul 2025) — https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/ ; Spracklen et al., "We Have a Package for You!", USENIX Security 2025 — https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen
- Anthropic, "Disrupting the first reported AI-orchestrated cyber espionage campaign" (13 Nov 2025) — https://www.anthropic.com/news/disrupting-AI-espionage ; Google Threat Intelligence Group, *AI Threat Tracker* (Nov 2025) — https://cloud.google.com/blog/topics/threat-intelligence/threat-actor-usage-of-ai-tools ; Google Cloud / Mandiant, *M-Trends 2026* — https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026
- Legal practice environments: [PortSwigger Web Security Academy](https://portswigger.net/web-security) · [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) · [TryHackMe](https://tryhackme.com/) · [Hack The Box](https://www.hackthebox.com/) · [picoCTF](https://picoctf.org/) · [OverTheWire](https://overthewire.org/wargames/)
- Course codes, titles, prerequisites and paths: [`catalog.json`](../../catalog.json)

_Last reviewed: 2026-10_
