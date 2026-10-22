# QAE403 · Security and Accessibility Testing

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 8 | 4 (≈ 120 hours) | L3 → L4 | [QAE303](../../year_3/QAE303_performance_and_load_testing/README.md) (catalog prerequisite); the material draws on [CS213](../../../../02_year_2_core_computer_science/semester_4/CS213_security_foundations/README.md), [QAE302](../../year_3/QAE302_test_automation_engineering_ui_and_api/README.md) and [QAE304](../../year_3/QAE304_testing_in_ci_cd_and_test_infrastructure/README.md) | [QAE501](../../year_5/QAE501_frontier_seminar_property_based_testing_fuzzing/README.md); feeds overlap [OV03 DevSecOps](../../../../04_overlaps/OV03_devsecops/README.md) and the [QAE flagship project](../../../../06_career_and_market_readiness/05_industry_projects/QAE_software_quality_test_engineering.md) |

Part of the [Software Quality and Test Engineering major](../../README.md). Two kinds of quality are usually missing from a test plan until a regulator, an auditor or a lawsuit adds them: whether the product can be misused, and whether it can be used at all by people who navigate with a keyboard, a screen reader or 400% zoom. Both are testable, both have standards with numbered requirements, and both have automated tools that cover only part of the ground. This course makes you the engineer who builds those gates into the pipeline and tells the truth about what they cover.

**Scope and conduct.** This is a defensive course inside a quality-engineering major, not an offensive-security course. You test systems you own or are explicitly authorized in writing to test, and you practise techniques only in legal environments built for it (PortSwigger Web Security Academy, OWASP Juice Shop and WebGoat run locally, TryHackMe, Hack The Box). The course teaches concepts, defences, methodology, standards and law — never step-by-step attacks on real systems, never working exploit payloads, never evasion. Offensive testing as a profession is a separate major in this university (ethical hacking and offensive security, the OFF courses); the rules of engagement are shared with [PRO301](../../../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/README.md).

## Why this course matters now

Both halves have become compliance obligations in India, not just good practice. SEBI's July 2025 circular requires accessibility audits of regulated entities' digital platforms and refers to IAAP-certified auditors ([Deque summary](https://www.deque.com/blog/sebi-sets-a-new-standard-for-digital-accessibility-in-finance-in-india/)). The DPDP Rules were notified in November 2025, which makes copying real personal data into a test environment a legal exposure rather than a bad habit ([PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014)). Internationally, WCAG 2.2 is the reference standard, EN 301 549 is the European procurement standard, and the European Accessibility Act's requirements applied to in-scope products and services from June 2025. On the security side, the volume of code has grown faster than review: Veracode's 2025 study of 80 security-relevant coding tasks across more than 100 models found OWASP Top 10 vulnerabilities introduced in 45% of test cases ([Veracode](https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/)), and code models recommend packages that do not exist at rates of at least 5.2% for commercial and 21.7% for open models, which attackers can exploit by registering those names ([Spracklen et al., USENIX Security 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen)). Automated tools help with both: scanners in CI, axe-core for accessibility. They also mislead, because a clean scan is not a secure or accessible product — W3C's own guidance says evaluation tools cannot determine conformance on their own.

## Learning outcomes

By the end you can:

1. **State** the legal and ethical boundary of your testing: authorization, scope, applicable Indian law (IT Act 2000, DPDP Act 2023 and Rules 2025, CERT-In directions), and the disclosure process.
2. **Choose** the right tool class for a risk — SAST, DAST, IAST, SCA, secret scanning, container and infrastructure scanning — and **place** each in the pipeline with a measured false-positive rate.
3. **Use** OWASP ASVS as a requirements source and the Web Security Testing Guide as a methodology, and **derive** test cases from a threat model.
4. **Design** test matrices for authentication, session management and authorization, including multi-tenant isolation and object-level authorization.
5. **Verify** that defences against the common vulnerability classes hold, using scanners and safe canary techniques against your own applications, and **report** findings with CVSS severity and business priority.
6. **Build** supply-chain assurance into CI: dependency and container scanning, SBOMs, provenance, secret scanning and rotation drills.
7. **Audit** a product against WCAG 2.2 at AA: automated checks, keyboard-only testing, screen readers (NVDA, VoiceOver, TalkBack), zoom and reflow, contrast, motion, forms and error handling.
8. **Write** an accessibility conformance report and a remediation plan ordered by user impact.
9. **Gate** both security and accessibility in the pipeline with known false-positive rates and audited overrides, and **measure** what the gates miss.
10. **Evaluate** AI assistance in both areas — scanner triage, suggested fixes, generated code's security record, accessibility overlays — by measurement.

## Chapters and lessons

### Chapter 1 · Rules first: authorization, scope and law (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Authorization | Written scope, in-scope and out-of-scope assets, test windows, rate limits, data-handling rules, named contacts, stop conditions; why verbal permission is not permission | Write the authorization document and scope for your own project target |
| 1.2 Indian law for testers | IT Act 2000 (notably sections 43 and 66 on unauthorized access and damage), DPDP Act 2023 and the DPDP Rules 2025, CERT-In incident-reporting directions, sectoral rules (SEBI, RBI) | Summarise, in one page, what you may and may not do at work without written authorization |
| 1.3 Disclosure | Coordinated disclosure, bug-bounty scopes and safe harbour, CVE and CERT-In reporting routes, what to do when a finding affects a third party | Write the disclosure plan for a finding in a dependency you do not own |
| 1.4 Accessibility obligations | WCAG 2.2 as the technical standard; EN 301 549 and Section 508 for procurement; the European Accessibility Act; India's Rights of Persons with Disabilities Act 2016, the GIGW guidelines for government sites, and SEBI's 2025 circular for regulated financial entities | Map your target product to the obligations that would apply if it were sold in India and in the EU |

**Check your understanding:** Why is "it is our own staging environment" not always sufficient authorization? Which Indian rule turns a convenient test-data practice into a legal risk? What is the first thing you do when a scan finds a vulnerability in a vendor's component?

### Chapter 2 · The team's security testing toolbox (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Tool classes | SAST (code), DAST (running app), IAST (instrumented), SCA (dependencies), secret scanning, container and image scanning, infrastructure-as-code scanning; what each can and cannot see | Place 10 real vulnerability classes against the tool class that can detect them |
| 2.2 Requirements, not vibes | OWASP ASVS levels as a requirements source; OWASP Top 10 (web) and API Security Top 10 as risk checklists; the Web Security Testing Guide as methodology | Turn 15 ASVS requirements into test cases with pass criteria |
| 2.3 Naming and rating findings | CWE for the class, CVE for the instance, CVSS for severity, EPSS for exploitation likelihood, CISA's known-exploited catalogue; severity versus priority | Rate 10 findings with CVSS and then reorder them by business priority; explain each move |
| 2.4 False positives as a metric | Measuring a scanner's precision on your codebase before making it blocking; triage queues that stay small | Measure the false-positive rate of one scanner over 30 pull requests |

**Check your understanding:** Why can a SAST tool never confirm an authorization bug? Why is CVSS a bad release-priority list on its own? What happens to a team when a noisy scanner becomes a required check?

### Chapter 3 · Threat modelling for testers (week 3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Models | Data-flow diagrams, trust boundaries, STRIDE as a prompt list, attack trees, abuse cases and "evil user stories" | Threat-model your target's main flow; produce 20 abuse cases |
| 3.2 From threat to test | Converting each threat into a test with a clear oracle: what the system must do when misused | Write test cases for your top 8 threats, with expected safe behaviour |
| 3.3 Risk ordering | Combining the threat model with QAE301's risk analysis; what to test first with two days | Order your threats by impact and likelihood; defend the top five |
| 3.4 Architecture-level thinking | Where a tester's findings belong to design rather than code; working with security architects (see [SAR302 Threat Modeling](../../../security_architecture/year_3/SAR302_threat_modeling/README.md)) | Reclassify 5 findings as design issues and write the design recommendation |

**Check your understanding:** Why does a threat model produce better tests than a vulnerability checklist? What is the oracle for an abuse case? Which of your findings cannot be fixed in code?

### Chapter 4 · Authentication, sessions and authorization (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Authentication | Password policy guidance (NIST SP 800-63B), credential stuffing and rate limiting, account lockout trade-offs, MFA and OTP flows, password reset and enumeration, device trust | Build the authentication test matrix for your target; find the weakest path |
| 4.2 Sessions | Session lifetime and idle timeout, logout and revocation, session fixation, cookie attributes (`HttpOnly`, `Secure`, `SameSite`), token storage choices, JWT validation requirements (signature, algorithm, audience, expiry) | Test session termination across tabs and devices; test one token-validation requirement per test |
| 4.3 Authorization | Role and attribute models, broken object-level authorization, horizontal and vertical privilege checks, multi-tenant data isolation, forced browsing to known identifiers | Build a role × endpoint × object matrix and run it; report every cell that should fail and does not |
| 4.4 Cross-site request forgery and clickjacking | How the defences work (tokens, `SameSite`, origin checks, framing policy) and how to test that they are present and effective | Verify defence presence and behaviour on 5 state-changing endpoints |

**Check your understanding:** Why is an authorization matrix a tester's most productive security artefact? Why does logout need testing on more than one device? What does a correct JWT check include beyond "the signature verified"?

### Chapter 5 · Input handling: what the classes are and how to test the defence (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 The classes, conceptually | Injection (SQL, command, template), cross-site scripting, server-side request forgery, insecure deserialization, path traversal, XML external entities, open redirect, file-upload abuse; the one-sentence mechanism for each | For each class, write the mechanism and the defence in one sentence; no payloads |
| 5.2 How the defences work | Parameterised queries and prepared statements, output encoding by context, allowlists and canonicalisation, Content Security Policy, metadata-endpoint protections, safe parsers and disabled external entities, signed and scoped uploads | For your target, locate each defence in the code or configuration and name the test that proves it is active |
| 5.3 Testing that the defence holds | Scanner-driven verification, safe canary strings that are detectable but inert, negative tests (input must be rejected or neutralised), unit-level tests of encoders and validators, regression tests for every fixed finding | Add defence-verification tests to your automated suite for 6 inputs |
| 5.4 Practising safely | Legal practice ranges: PortSwigger Web Security Academy, OWASP Juice Shop and WebGoat run locally, TryHackMe, Hack The Box; why your employer's production is never a practice range | Complete a set of Academy labs in your own account; summarise the defence lesson from each |

**Check your understanding:** Why is "the scanner found no XSS" weaker evidence than "every output path is context-encoded and unit-tested"? Why does a canary string belong in a test while a working payload does not? Which defence in your target is implemented inconsistently?

### Chapter 6 · DAST and security gates in CI (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Running DAST properly | OWASP ZAP baseline and full scans, authenticated scanning with session management, seeding the crawl with your own test suite's routes, scan duration budgets | Run a baseline scan on every pull request and a full scan nightly against your own app |
| 6.2 Triage | Deduplication, confirming or dismissing each alert with evidence, suppression files with expiry dates and owners, tracking fixed findings as regression tests | Triage 30 alerts; justify every suppression with an owner and a date |
| 6.3 Gate design | What blocks a merge (new high-severity confirmed findings, new secrets, new known-exploited dependency CVEs) versus what only reports; measured false-positive rates; audited overrides | Implement the gate set; show each one blocking a deliberately bad change |
| 6.4 API and mobile surfaces | API-specific scanning from an OpenAPI specification, authorization testing per endpoint, mobile app transport and storage checks (with [QAE305](../../year_3/QAE305_mobile_and_cross_browser_testing/README.md)) | Scan your API from its specification; compare findings with your manual matrix from Chapter 4 |

**Check your understanding:** Why does an unauthenticated scan miss most of a real application? What must accompany every suppression? Which gate would you make blocking first, and why that one?

### Chapter 7 · Supply chain, secrets and configuration (week 7)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Dependencies | Lockfiles, transitive dependency trees, SCA tools, reachability analysis, patch cadence, end-of-life components; prioritising with EPSS and the known-exploited catalogue | Produce a prioritised dependency remediation plan for your target |
| 7.2 Provenance and SBOMs | CycloneDX and SPDX formats, generating and consuming an SBOM, signing and verification (Sigstore), SLSA provenance levels; typosquatting and hallucinated package names | Generate an SBOM; verify every dependency exists and is the package intended |
| 7.3 Secrets | Secret scanning in code and history, rotation drills, secrets in CI logs and test artefacts, least-privilege tokens, OIDC to cloud instead of long-lived keys | Run a rotation drill: detect a planted secret, rotate it, prove the old one fails |
| 7.4 Configuration and images | Container image scanning, base-image currency, IaC scanning, CIS Benchmarks, HTTP security headers, TLS configuration checks | Fix 5 configuration findings; re-scan and show the delta |

**Check your understanding:** Why is reachability analysis worth more than a raw CVE count? What does an SBOM let you answer on the morning a vulnerable library is announced? Why is rotation, not detection, the hard part of secret management?

### Chapter 8 · Accessibility: the standards (week 8)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 WCAG 2.2 structure | Principles (perceivable, operable, understandable, robust), guidelines, success criteria, levels A/AA/AAA, conformance requirements, "accessibility supported" | Map 20 success criteria to the components of your target |
| 8.2 The criteria that catch most products | Non-text content, keyboard operability and no keyboard trap, focus visible and focus appearance, focus not obscured, target size, dragging alternatives, contrast (text and non-text), reflow at 400% zoom, text spacing, labels and instructions, error identification and suggestion, status messages, consistent help, redundant entry, accessible authentication | Audit your target against this subset; record a pass, fail or not-applicable with evidence per criterion |
| 8.3 Names, roles and values | The accessibility tree, accessible name computation, native semantics first, ARIA roles and states, the ARIA Authoring Practices patterns, when ARIA makes things worse | Fix 5 components so their name, role and value are correct without ARIA where possible |
| 8.4 Beyond the web | Mobile accessibility (TalkBack and VoiceOver semantics, touch target size, system font scaling), documents (PDF tagging), media (captions, transcripts, audio description) | Audit one mobile screen and one PDF |

**Check your understanding:** Why is native HTML semantics preferred to an ARIA role? Which WCAG 2.2 criterion do single-page applications fail most often, in your experience of the audit? What does "accessibility supported" add to a conformance claim?

### Chapter 9 · Automated accessibility testing (week 9)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Tools | axe-core and its integrations (`@axe-core/playwright`, jest-axe), Lighthouse accessibility audits, pa11y, browser accessibility inspectors; rule sets and tags | Add axe checks to 20 Playwright tests; triage every violation |
| 9.2 What automation cannot decide | Meaningful alternative text, logical reading and focus order, correct headings, error-message usefulness, whether a custom widget behaves as its role promises; W3C's guidance that tools cannot determine conformance alone | For 10 provided defects, mark which an automated tool can detect and which it cannot |
| 9.3 Gating in CI | Failing on new violations rather than on the whole backlog, per-component checks in unit tests, visual regression for focus indicators, baseline and burn-down | Implement a "no new violations" gate; show it blocking a regression |
| 9.4 Scale and context | The WebAIM Million annual report as a signal of how common detectable failures are on home pages; why your own backlog matters more than the global number | Measure your target's violation density per page; set a burn-down target |

**Check your understanding:** Why is "zero axe violations" not a conformance claim? Why gate on *new* violations? Which part of an audit will always need a human?

### Chapter 10 · Manual and assistive-technology testing (weeks 10–11)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Keyboard-only | Tab order, skip links, focus management in dialogs and menus, focus restoration after close, visible focus, no traps, shortcut conflicts | Complete three core flows with the mouse unplugged; log every blocker |
| 10.2 Screen readers | NVDA with Firefox or Chrome on Windows, VoiceOver on macOS and iOS, TalkBack on Android; headings, landmarks and rotor navigation; forms mode; live regions and status messages | Complete the same flows with a screen reader; report what was announced and what was silent |
| 10.3 Vision and motion | Zoom to 400% and reflow, text spacing overrides, contrast measurement including non-text, dark mode, reduced motion, colour-only information, high contrast and forced colours | Run the vision and motion checks on 5 screens |
| 10.4 Cognitive and input | Clear labels and instructions, error recovery, timeouts and extensions, redundant entry, accessible authentication alternatives, voice control and switch access basics | Test timeout and error recovery on a form; propose fixes |
| 10.5 Testing with disabled people | Why expert audits are not a substitute for user testing, recruiting and paying participants, consent, running a session respectfully, acting on what you hear | Write the protocol for a 45-minute session with a screen-reader user |

**Check your understanding:** Why does a screen-reader pass sometimes contradict an automated pass? What does the mouse-unplugged test find that axe never will? Why pay participants?

### Chapter 11 · Reporting, remediation and programme (week 12)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Security reports developers fix | Finding, affected component, evidence, impact in business terms, CVSS and priority, reproduction in a safe form, the fix and the regression test; no payloads in the ticket | Write 5 findings as tickets a developer can act on |
| 11.2 Accessibility reports | Issue, criterion, user impact ("a screen-reader user cannot complete checkout"), location, evidence, suggested fix, severity by impact; the structure of an accessibility conformance report | Write the conformance report for your audit |
| 11.3 Remediation planning | Ordering by user impact and risk, quick wins versus design changes, design-system fixes that remove whole classes, definition-of-done changes, training | Produce a 90-day remediation plan with owners |
| 11.4 Prevention | Shift-left: component-level accessibility tests in the design system (link to [FE303](../../../frontend_engineering/year_3/FE303_css_design_systems_and_accessibility/README.md) and [FE305](../../../frontend_engineering/year_3/FE305_frontend_testing_and_tooling/README.md)), secure defaults, linting, security and accessibility acceptance criteria in stories | Add both kinds of acceptance criteria to 10 stories |

**Check your understanding:** Why does a design-system fix beat 40 page-level fixes? What belongs in a security ticket, and what must never? How do you order a backlog of 200 accessibility issues?

### Chapter 12 · AI in both halves (weeks 13–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 12.1 AI-generated code's security record | Veracode's finding of OWASP Top 10 vulnerabilities in 45% of security-relevant tasks; hallucinated package names as a supply-chain vector; what this means for your gates | Measure your own corpus: generate 20 security-relevant snippets and scan them; report the rate |
| 12.2 AI for triage and fixes | LLM triage of scanner output (precision and recall against a labelled set), suggested patches and their review requirements, auto-fix pull requests | Evaluate an AI triage prompt on 50 labelled alerts against a baseline |
| 12.3 AI for accessibility | Suggested alternative text and label text and why a human must verify it; generated ARIA that breaks semantics; automated "accessibility overlays" and the criticism of them (the Overlay Fact Sheet) | Have a model write alternative text for 20 images; score each against your own judgement |
| 12.4 What stays human | Authorization decisions, threat modelling, exploitability judgement, user impact, conformance claims, disclosure | Write your team's policy for AI use in security and accessibility testing |

**Check your understanding:** Why is an AI-suggested security patch a review problem rather than a time saving? What is wrong with generated alternative text that describes the image correctly? Why do accessibility overlays attract criticism from disabled users?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Authorization, scope and legal memo | Scope document (AI off) |
| 2 | 2 | Lab 2 · Tool classes and scanner precision | — |
| 3 | 3 | Lab 3 · Threat model and abuse cases | **P1 starts** |
| 4 | 4 | Lab 4 · Authorization matrix | **P1 due** |
| 5 | 5 | Lab 5 · Defence verification tests and Academy labs | — |
| 6 | 6 | Lab 6 · ZAP in CI with triage and gates | Gate demo |
| 7 | 7 | Lab 7 · SBOM, dependency plan and rotation drill | Mid-term (AI off) |
| 8 | 8 | Lab 8 · WCAG 2.2 criterion-by-criterion audit | — |
| 9 | 9 | Lab 9 · axe in the suite and a no-new-violations gate | **P2 due** |
| 10 | 10 | Lab 10 · Keyboard-only and screen-reader passes | — |
| 11 | 10 | Vision, motion, cognitive checks; user-session protocol | — |
| 12 | 11 | Reports and remediation plan | Conformance report |
| 13 | 12 | AI triage and alternative-text measurement | Measurement report |
| 14 | 12 | P3 | **P3 due** |
| 15 | Review | P3 panel | Final exam (AI off): findings triage and audit reasoning |

## Working with AI in this course

- **Use AI for:** explaining a CVE advisory or a WCAG success criterion in plain language (then reading the source); drafting ZAP automation configuration and axe integration code; clustering and summarising scanner output; drafting remediation tickets from your own findings; generating synthetic test data; drafting the first version of a report structure.
- **Do without AI (drills):** the authorization and scope document; the threat model; the authorization matrix; every exploitability judgement; the keyboard-only and screen-reader passes; the conformance claim; the mid-term and the final. A conformance or security claim is a professional statement, and it must be yours.
- **Verify AI output by:** checking every claimed vulnerability against the running application yourself before filing it; checking every WCAG claim against the numbered success criterion text; never accepting a suggested patch without a regression test and a review; confirming every suggested dependency exists and is the intended package; verifying generated alternative text against the image's purpose in context, not its contents.
- **Where AI still fails here (show it):** your logs must report measured rates: scanner alerts confirmed versus dismissed by an AI triage assistant against your labels; invented CVE identifiers or advisory details; suggested fixes that change behaviour or break a test; generated ARIA that overrides correct native semantics; alternative text that is accurate but useless in context (decorative images described, functional icons described visually rather than by action). Published anchors: OWASP Top 10 weaknesses in 45% of security-relevant AI coding tasks (Veracode 2025), and package hallucination rates of 5.2% to 21.7% (USENIX Security 2025).

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (10) | 20% |
| P1, P2, P3 | 10%, 20%, 25% |
| Mid-term (AI off): threat model, matrix and triage | 5% |
| Final exam (AI off) + P3 panel | 20% |

**Mastery gate.** You pass when you can: (1) given written authorization for an unfamiliar application, deliver in two days a security test report containing a threat model, an executed authorization matrix, confirmed findings with evidence and business-impact ratings, and at least three regression tests that prove each fix; (2) audit a product against the WCAG 2.2 AA subset in Chapter 8 and produce a conformance report plus a remediation plan that a developer and a product owner both accept, with the keyboard-only and screen-reader evidence attached; (3) demonstrate CI gates for both halves that block a deliberately bad change, with measured false-positive rates and audited, expiring overrides; (4) with AI off, triage 20 mixed scanner alerts in 45 minutes, correctly separating confirmed, unexploitable and false findings with reasons.

## Industry reality

These are two of the clearest routes from a testing role into a specialism that pays. On the accessibility side, SEBI's 2025 circular made audits a requirement for regulated financial entities in India and referred to IAAP-certified auditors, which gives those certifications real value for audit work in Indian finance (see the [major's certification table](../../README.md)); accessibility consultancies, product design-system teams and public-sector suppliers all hire for it. On the security side, quality engineers who can run DAST and dependency gates properly are the bridge between development and security teams, and this is the skill set the DevSecOps overlap formalises ([OV03](../../../../04_overlaps/OV03_devsecops/README.md)). Public practice to study: OWASP's ASVS, Top 10, API Top 10 and WSTG, all free; ZAP's automation framework; axe-core's open rule set; the Overlay Fact Sheet, signed by accessibility practitioners and disabled users, as an example of a community refusing a technical shortcut; the WebAIM Million as an annual measurement of how common detectable failures are.

**Interview questions from this course**

1. *What is the difference between SAST, DAST and SCA, and which would you make blocking first?* Strong answer: static code analysis, running-application testing, dependency analysis; blocking starts with secret scanning and known-exploited dependency CVEs because their precision is high; SAST and DAST block only after their false-positive rates are measured on this codebase.
2. *How would you test authorization in a multi-tenant SaaS product?* Strong answer: a role × endpoint × object matrix including cross-tenant object identifiers; negative tests as first-class; tests at the API layer, not the UI; automated in CI for every new endpoint; plus a design conversation about enforcing tenancy in one place.
3. *Our automated accessibility scan is clean. Are we WCAG 2.2 AA conformant?* Strong answer: no; automation covers a subset of criteria; name the human-only checks (alternative-text meaningfulness, focus order, headings, error usefulness, custom-widget behaviour, screen-reader announcement); describe the full audit and the conformance report, and that conformance is a claim with evidence.
4. *A scanner reports 200 findings. What do you do on Monday?* Strong answer: deduplicate, confirm or dismiss with evidence, rate by exploitability and business impact (CVSS plus EPSS plus known-exploited lists), fix the reachable and exploitable first, convert each fix into a regression test, suppress with owners and expiry, and measure the scanner's precision to decide whether it should be blocking.
5. *You found a serious vulnerability in a vendor's component. Walk me through the next 48 hours.* Strong answer: contain and assess exposure internally, notify the right internal owners, follow coordinated disclosure with the vendor, consider CERT-In reporting obligations and customer notification duties, document everything, and do not test further than the authorization allows.

## Resources (free first)

- **Security standards and methodology:** [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) ; [OWASP Top 10](https://owasp.org/www-project-top-ten/) ; [OWASP API Security Top 10](https://owasp.org/www-project-api-security/) ; [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) ; [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) ; [NIST SP 800-63B digital identity guidelines](https://pages.nist.gov/800-63-3/sp800-63b.html) ; [CWE](https://cwe.mitre.org/) ; [CVSS](https://www.first.org/cvss/) ; [EPSS](https://www.first.org/epss/) ; [CISA Known Exploited Vulnerabilities catalogue](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) ; [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks).
- **Security tools:** [OWASP ZAP](https://www.zaproxy.org/docs/) and its [automation framework](https://www.zaproxy.org/docs/automate/) ; [Semgrep](https://semgrep.dev/docs/) ; [CodeQL](https://codeql.github.com/) ; [Trivy](https://trivy.dev/) ; [Grype](https://github.com/anchore/grype) ; [Checkov](https://www.checkov.io/) ; [Gitleaks](https://github.com/gitleaks/gitleaks) ; [Sigstore](https://www.sigstore.dev/) ; [SLSA](https://slsa.dev/) ; [CycloneDX](https://cyclonedx.org/) ; [SPDX](https://spdx.dev/) ; [testssl.sh](https://testssl.sh/) ; [Mozilla Observatory](https://developer.mozilla.org/en-US/observatory).
- **Legal practice ranges:** [PortSwigger Web Security Academy](https://portswigger.net/web-security) (free) ; [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) and [WebGoat](https://owasp.org/www-project-webgoat/) run locally ; [TryHackMe](https://tryhackme.com/) ; [Hack The Box](https://www.hackthebox.com/) ; [picoCTF](https://picoctf.org/).
- **Accessibility standards:** [WCAG 2.2](https://www.w3.org/TR/WCAG22/) ; [Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/) ; [How to Meet WCAG (quick reference)](https://www.w3.org/WAI/WCAG22/quickref/) ; [WAI-ARIA](https://www.w3.org/TR/wai-aria-1.2/) and [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/) ; [EN 301 549](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/) ; [Section 508](https://www.section508.gov/) ; [W3C, "Selecting Web Accessibility Evaluation Tools"](https://www.w3.org/WAI/test-evaluate/tools/selecting/) ; India's [GIGW guidelines](https://guidelines.india.gov.in/).
- **Accessibility tools and practice:** [axe-core](https://github.com/dequelabs/axe-core) and [axe DevTools](https://www.deque.com/axe/) ; [@axe-core/playwright](https://www.npmjs.com/package/@axe-core/playwright) ; [pa11y](https://pa11y.org/) ; [Lighthouse](https://developer.chrome.com/docs/lighthouse/) ; [NVDA](https://www.nvaccess.org/) (free) ; [WebAIM resources](https://webaim.org/) including the [WebAIM Million](https://webaim.org/projects/million/) and the screen-reader user survey ; [Overlay Fact Sheet](https://overlayfactsheet.com/) ; [Accessibility Insights](https://accessibilityinsights.io/).
- **Indian law and rules:** [IT Act 2000](https://www.meity.gov.in/information-technology-act-2000) ; [DPDP Act 2023](https://www.meity.gov.in/data-protection-framework) and the DPDP Rules 2025 ([PIB announcement](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014)) ; [CERT-In](https://www.cert-in.org.in/) directions ; [Rights of Persons with Disabilities Act 2016](https://www.indiacode.nic.in/handle/123456789/2155).
- **Paid, optional:** Stuttard and Pinto, *The Web Application Hacker's Handbook* (dated but still the best structural overview, read defensively); IAAP certifications (CPACC, WAS) if accessibility audit work is your target.

## Sources

All checked October 2026.

- Deque, summary of SEBI's accessibility circular (31 Jul 2025; revised 29 Aug 2025; reference to IAAP-certified auditors) — https://www.deque.com/blog/sebi-sets-a-new-standard-for-digital-accessibility-in-finance-in-india/
- PIB, DPDP Rules notified (14 Nov 2025) — https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014
- W3C, WCAG 2.2 Recommendation — https://www.w3.org/TR/WCAG22/ ; W3C WAI, "Selecting Web Accessibility Evaluation Tools" (tools cannot determine conformance alone) — https://www.w3.org/WAI/test-evaluate/tools/selecting/
- Veracode, "AI-Generated Code Poses Major Security Risks in Nearly Half of All Development Tasks" (30 Jul 2025; OWASP Top 10 issues in 45% of 80 security-relevant tasks across 100+ models) — https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
- Spracklen et al., "We Have a Package for You!" (USENIX Security 2025; 5.2% commercial and 21.7% open-model package hallucination rates) — https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen
- OWASP ASVS, Top 10, API Security Top 10 and Web Security Testing Guide — https://owasp.org/www-project-application-security-verification-standard/ , https://owasp.org/www-project-top-ten/ , https://owasp.org/www-project-api-security/ , https://owasp.org/www-project-web-security-testing-guide/
- NIST SP 800-63B, Digital Identity Guidelines (authentication) — https://pages.nist.gov/800-63-3/sp800-63b.html
- CISA, Known Exploited Vulnerabilities catalogue — https://www.cisa.gov/known-exploited-vulnerabilities-catalog ; FIRST, CVSS — https://www.first.org/cvss/ and EPSS — https://www.first.org/epss/
- WebAIM Million (annual measurement of detectable WCAG failures on home pages; see the current year's figure on the page) — https://webaim.org/projects/million/
- Overlay Fact Sheet (practitioner and disabled-user criticism of accessibility overlays) — https://overlayfactsheet.com/

Cited without a URL because the exact stable link could not be confirmed at the time of writing: the European Accessibility Act (Directive (EU) 2019/882) and the date from which its requirements applied to in-scope products and services (June 2025) — check the EU's official accessibility pages; IS 17802 (the Indian standard for ICT accessibility); and CERT-In's 2022 directions on incident reporting timelines, which should be read from cert-in.org.in directly.

_Last reviewed: 2026-10_
