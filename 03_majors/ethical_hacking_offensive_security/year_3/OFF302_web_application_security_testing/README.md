# OFF302 · Web Application Security Testing

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 3 · 5 | 4 (≈ 120 hours) | L2 → L3 | [CS213 Security Foundations](../../../../02_year_2_core_computer_science/semester_4/CS213_security_foundations/README.md); [OFF301](../OFF301_ethics_law_rules_of_engagement_and_methodology/README.md) strongly recommended first | [OFF305](../OFF305_reporting_remediation_and_bug_bounty_practice/README.md), [OFF402](../../year_4/OFF402_mobile_and_api_security_testing/README.md), [OFF404](../../year_4/OFF404_vulnerability_research_secure_code_review/README.md) |

Part of the [Ethical Hacking and Offensive Security (Authorized Testing) major](../../README.md).

**Scope of this course, stated plainly.** The catalogue title is "Web Application Security Testing", and that is what you learn: how to verify, on systems you are authorised to test, whether an application's security requirements hold. The content is deliberately scoped to concepts, defence and legal labs. You learn **why** each class of weakness exists, **how to look for it** on an authorised target, **how to prove it with the least intrusive evidence**, and **how to fix it in code and configuration**. You will not find working payloads, exploit chains, filter-bypass or evasion techniques, or any procedure aimed at systems you do not own. Where a technique is only useful for attacking without authority, this course names that it exists, explains the defence, and stops.

**Where you practise.** Deliberately vulnerable training applications you install yourself ([OWASP Juice Shop](https://owasp.org/www-project-juice-shop/), OWASP WebGoat), the [PortSwigger Web Security Academy](https://portswigger.net/web-security) labs, public capture-the-flag events ([picoCTF](https://picoctf.org/)), a licensed platform under its terms, your own applications, and — in the signature project — an insecure application **you write yourself** and then secure. Every engagement starts with the authorisation pack from [OFF301](../OFF301_ethics_law_rules_of_engagement_and_methodology/README.md).

## Why this course matters now

The web is where most breaches start, and the categories have been stable for years: broken access control leads the OWASP Top 10, and injection and misconfiguration remain in it edition after edition. What has changed is who writes the code. Veracode's 2025 study of 80 security-relevant coding tasks across more than 100 models found OWASP Top 10 weaknesses introduced in 45% of cases, and Google's 2025 DORA report found 90% of technology professionals using AI at work with 30% having little or no trust in what it produces. Automated scanners and AI agents now cover the mechanical half of web testing: crawling, fingerprinting, parameter fuzzing, known-CVE checks, report drafts. They do not cover the half that pays: object-level authorisation across tenants and roles, multi-step business logic, state and race conditions, and the judgement to tell a real finding from a scanner's guess. Application security engineers and testers who can verify requirements against a standard (OWASP ASVS), explain a fix a developer will accept, and write a regression test so the bug never returns are what teams are short of.

## Learning outcomes

By the end you can:

1. **Model** an application's trust boundaries, roles, tenants and data flows, and **derive** a test plan from them rather than from a tool's default scan.
2. **Select** an OWASP ASVS level, **turn** it into a traceable test catalogue using the Web Security Testing Guide, and **report** coverage against it.
3. **Explain** every OWASP Top 10 category — the mechanism, the conditions that make it possible, and the control that removes it — well enough to teach a developer.
4. **Test** access control systematically: horizontal and vertical authorisation, object-level and function-level checks, multi-tenant isolation, with an authorisation matrix.
5. **Review** authentication, session and token handling against NIST SP 800-63B and current practice (cookie attributes, `SameSite`, rotation, MFA, passkeys/WebAuthn).
6. **Identify** injection-class and rendering-class weaknesses by reasoning about where data crosses an interpreter boundary, and **implement** the structural fixes (parameterisation, contextual output encoding, Content Security Policy with nonces, Trusted Types).
7. **Analyse** server-side request forgery, unsafe deserialisation, file upload and path handling as trust-boundary failures, and **harden** the surrounding infrastructure.
8. **Find** business logic and state flaws (workflow skipping, quantity and price manipulation, race conditions on limited resources) that no scanner finds.
9. **Operate** the standard toolchain for authorised testing — an intercepting proxy, a template-based scanner, DAST in a pipeline, SAST on the source — and **triage** its output honestly, with false-positive rates you can state.
10. **Deliver** developer-ready outcomes: a reproducible finding, a minimal fix, a regression test in CI, and a retest that closes it.

## Chapters and lessons

### Chapter 1 · How the web breaks (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 The request as a trust boundary | Everything from the client is attacker-controlled: body, headers, cookies, path, method, order and timing; the server is the only place a rule can live | Rewrite ten "client-side validation" rules as server-side ones |
| 1.2 The standards you test against | OWASP Top 10 as shared vocabulary, ASVS as requirements, WSTG as the test catalogue, CWE for naming the weakness | Build the mapping table Top 10 → ASVS requirement → WSTG test → CWE |
| 1.3 Modern application shapes | Server-rendered, single-page app with an API, mobile backend, serverless, microservices behind a gateway; where authorisation ends up living in each | Draw trust boundaries for three real architectures you use |
| 1.4 Authorisation before testing | Scope for web work: domains, subdomains, environments, test accounts, data, third-party components; staging vs production | Write the scope annex for your own Juice Shop instance and one Academy account |

**Check your understanding:** Why is the browser never a security boundary? What does ASVS give a tester that the Top 10 cannot? In a single-page app, where must the authorisation decision be made, and why is that not the obvious place?

### Chapter 2 · Mapping the application (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Enumerating the surface | Routes, parameters, methods, content types, versions, error behaviour, client-side code as documentation; crawling vs reading the source | Produce a complete surface inventory for a training app |
| 2.2 Roles, tenants and states | Building a role matrix and a state machine of the user journey; where privilege changes hands | Draw the role matrix and state machine for a training app |
| 2.3 Technology identification | Frameworks, servers, dependencies, headers, build artefacts, source maps; dependency inventory and known-vulnerability lookup (OSV, GitHub advisories) | Inventory one app's dependencies and check them against OSV |
| 2.4 Public information, lawfully | Certificate transparency, public DNS data, published documentation and job posts; the limits set by provider terms and by the IT Act and CMA when the asset is not yours | Write the rules you will follow for pre-engagement information gathering |

**Check your understanding:** Why does reading the client bundle beat crawling? What does a role matrix let you test that a scanner cannot? Which information-gathering steps become unlawful the moment the asset is not in scope?

### Chapter 3 · Access control (weeks 3–4)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Why it is first | Authorisation lives in application semantics, so no generic filter can enforce it; the direct-object-reference class and the missing-function-check class | Explain both classes to a non-security developer in writing |
| 3.2 Testing method | The authorisation matrix: every role × every endpoint × every object, replayed with each identity; test accounts per role and per tenant; expected result recorded before the test | Build and run a full matrix for a training app with four roles |
| 3.3 Multi-tenancy | Tenant identifiers in tokens vs in requests, shared caches, exports and reports, background jobs, admin consoles | Test tenant isolation across two accounts on a training app |
| 3.4 Designing it out | Centralised policy enforcement, deny by default, scoped queries that cannot return another tenant's row, ReBAC/ABAC models (for example Google's Zanzibar design), framework authorisation layers | Refactor a vulnerable handler so the flaw is structurally impossible |
| 3.5 Detecting it | What a failed authorisation looks like in logs; alerting on cross-tenant access attempts; audit trails | Write the detection rule and the audit event for a cross-tenant attempt |

**Check your understanding:** Why do unguessable identifiers not fix broken access control? Why are exports and background jobs a common gap? What single architectural change removes most of this category?

### Chapter 4 · Authentication, sessions and tokens (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Credentials | NIST SP 800-63B guidance: length over composition, breached-password checks, rate limiting and lockout trade-offs, password storage with Argon2id or bcrypt | Review a login implementation against SP 800-63B and list the gaps |
| 4.2 Sessions | Cookie attributes (`Secure`, `HttpOnly`, `SameSite`), rotation on privilege change, fixation, idle and absolute timeouts, logout and revocation everywhere | Audit a training app's session lifecycle and fix two defects |
| 4.3 Tokens | JWT structure and its traps (algorithm confusion, unverified signatures, no expiry, no audience, storing them in `localStorage`), opaque tokens and introspection, refresh-token rotation | Review a token implementation and write the hardened version |
| 4.4 Recovery and MFA | Reset-token entropy, binding and single use, enumeration through error and timing differences, TOTP, push fatigue, WebAuthn and passkeys as phishing-resistant factors | Design a reset and MFA flow and write its abuse cases |
| 4.5 Federation | OAuth 2.1 and OpenID Connect: roles, authorisation code with PKCE, redirect-URI validation, state and nonce, why implicit flow was removed | Draw a correct and an incorrect OIDC flow and name the difference |

**Check your understanding:** Why is "exceeds authorised access" possible with a perfectly valid token? Why does a passkey defeat phishing where TOTP does not? What breaks if a session is not rotated when a user escalates to admin?

### Chapter 5 · Injection and the interpreter boundary (weeks 6–7)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 The one idea | Every injection class is data crossing into a place where it is parsed as code; the fix is structural separation, never filtering | Identify the interpreter boundary in eight code samples |
| 5.2 SQL and ORMs | Why parameterised statements and bound queries end the class; where ORMs still allow raw strings; stored procedures; least-privilege database accounts | Fix a vulnerable data layer; prove the fix with a test |
| 5.3 OS, LDAP, NoSQL, template and expression contexts | Why each exists, the safe API in each ecosystem, sandboxed template engines, server-side template handling | Write the safe version of five unsafe calls across languages |
| 5.4 Finding it responsibly | Error behaviour, type and timing differences as indicators; minimal, non-destructive proof; why you never run a destructive statement on a client's data | Document a finding on a training app with the least intrusive evidence |
| 5.5 Defence in depth | Input validation as allow-lists, query allow-listing, WAFs as speed bumps not fixes, database permissions, detection of anomalous queries | Add three layers to the fixed data layer and show what each stops |

**Check your understanding:** Why is escaping a worse fix than parameterisation? Why is a WAF a reporting control more than a protective one? What non-destructive evidence is enough for a report?

### Chapter 6 · Cross-site scripting and the browser's model (week 8)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 The three classes | Reflected, stored and DOM-based; sinks that execute (`innerHTML`, `eval`, dynamic attributes) and why the sink matters more than the source | Classify 12 cases by class and sink |
| 6.2 Contextual output encoding | HTML, attribute, JavaScript, URL and CSS contexts; template auto-escaping and the places frameworks stop helping | Write a context table and fix a template that breaks in three contexts |
| 6.3 Browser-side defences | Content Security Policy Level 3 with nonces and `strict-dynamic`, Trusted Types, `SameSite` cookies, subresource integrity, isolation headers | Deploy a nonce-based CSP on a small app with zero inline script |
| 6.4 Same-origin policy and friends | Origins, CORS and its misconfigurations, cross-site request forgery and the modern defence stack (tokens plus `SameSite`), clickjacking and framing controls | Audit a CORS configuration and a CSRF defence and fix both |
| 6.5 Impact and detection | What script execution in a user's session actually enables, session theft vs action-on-behalf, CSP violation reporting as telemetry | Set up CSP reporting and read a week of reports from your own app |

**Check your understanding:** Why can a DOM-based case exist with a perfectly safe server? Why does a nonce-based CSP beat an allow-list of hosts? Why is CSP reporting useful to a defender even when nothing is wrong?

### Chapter 7 · Server-side trust failures (week 9)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Server-side request forgery | Why the server's network position is the prize; cloud metadata services and the IMDSv2 defence; allow-lists, DNS rebinding as a bypass class, egress control | Harden a URL-fetching feature; show the allow-list and egress rules |
| 7.2 Unsafe deserialisation | Why object graphs carry behaviour in some formats; language-specific hazards (Java, Python `pickle`, PHP, .NET); safe formats and schema validation | Replace an unsafe format with schema-validated JSON and explain the change |
| 7.3 File upload and path handling | Content-type and extension checks are not validation; storage outside the web root, object storage with signed URLs, re-encoding, scanning, canonicalisation and traversal | Rebuild an upload feature with five controls and justify each |
| 7.4 XML and parsers | External entities and why parsers must be configured, not trusted; billion-laughs resource exhaustion; safe parser settings per language | Configure three parsers safely and show the before/after behaviour |
| 7.5 Misconfiguration and secrets | Debug endpoints, default accounts, verbose errors, directory listings, exposed admin panels, secrets in client bundles and repositories, security headers | Produce a configuration review checklist and run it on a training app |

**Check your understanding:** Why does blocking `127.0.0.1` not fix request forgery? Why is "validate then deserialise" the wrong order for some formats? What is the first thing you check on a newly deployed service?

### Chapter 8 · Business logic, state and concurrency (week 10)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Logic flaws | Workflow steps skipped or repeated, client-supplied prices and quantities, negative and overflow values, coupon and refund abuse, trust in hidden fields | Find three logic flaws in a training checkout flow and model each |
| 8.2 State machines as a test tool | Modelling the intended states, then testing every illegal transition | Build the state machine and test every illegal edge |
| 8.3 Concurrency | Time-of-check to time-of-use, double spending, limited-stock and limited-coupon races; the fixes: atomic operations, row locks, idempotency keys, unique constraints | Make a race-prone endpoint safe; prove it with 50 concurrent requests |
| 8.4 Why this stays human | No scanner has the domain model; how to extract the rules from documentation, support tickets and the developers | Interview a "product owner" classmate and derive ten abuse cases |

**Check your understanding:** Why can a perfectly authorised request still be an attack? What test proves an idempotency key works? Why do logic findings often have the highest business severity in a report?

### Chapter 9 · Tooling, pipelines and honest triage (week 11)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Intercepting proxies | Burp Suite Community and OWASP ZAP: proxy, history, repeater-style replay, scope configuration so you never touch out-of-scope hosts | Configure both with a strict scope and prove the scope holds |
| 9.2 Scanners and their limits | Template-based scanning (nuclei), DAST crawling limits, authenticated scanning, why coverage is the real metric | Scan a training app, then measure what the scanner missed against your manual findings |
| 9.3 SAST, SCA and secrets in CI | Semgrep and CodeQL rules, dependency scanning with OSV data, secret scanning; wiring gates into a pipeline without blocking delivery | Add four gates to a pipeline and tune the noisiest one |
| 9.4 Triage | Reproducing before reporting, false positives, duplicates, severity, the cost of a wrong finding to your credibility | Triage 30 raw tool findings into a clean list with evidence |

**Check your understanding:** Why does an unauthenticated scan of a logged-in application tell you almost nothing? What is a reasonable false-positive rate to report to a client? Why is one unreproducible finding worse than five missed ones?

### Chapter 10 · Verification, remediation and reporting (week 12)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Finding to fix | Root cause vs symptom, the minimal change, the systemic change, CWE mapping, who owns it | Write three findings as developer-ready tickets with patches |
| 10.2 Regression tests | Turning each finding into an automated test so it cannot return; security tests in the normal suite | Add regression tests for your findings to a CI pipeline |
| 10.3 ASVS verification report | Reporting coverage per requirement: verified, failed, not tested, and why | Produce the ASVS coverage report for one training app |
| 10.4 Retest and closure | Verifying fixes, partial fixes, compensating controls, re-rating, closing with evidence | Retest a classmate's fixes and write the closure note |

**Check your understanding:** Why is a regression test part of the finding, not an extra? What do you write when a fix is partial? Why does "not tested" belong in the report?

### Chapter 11 · AI in web security testing (weeks 13–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 What helps | Explaining unfamiliar frameworks, deriving abuse cases from a specification, drafting regression tests, reviewing a diff for a weakness class, writing remediation guidance for developers | Use an assistant across four tasks and score its usefulness per task |
| 11.2 What it gets wrong | Invented endpoints and findings, plausible but wrong severity, fixes that break functionality, no knowledge of your authorisation boundary | Measure its false-finding rate on an app you have fully tested |
| 11.3 AI-assisted code as a target | Patterns that recur in generated code: missing authorisation checks, string-built queries, permissive CORS, hardcoded secrets; reviewing generated code as a security gate | Review 200 lines of generated code and list weaknesses by CWE |
| 11.4 Prompt injection through target content | Target pages and API responses are untrusted input to your tools; isolating assistants, never giving them credentials or write access to the target | Show an assistant changing behaviour because of content in a page it read |

**Check your understanding:** Why is an AI agent with your test credentials a scope risk? What evidence turns an AI-suggested finding into a real one? Which weakness classes appear most in generated code, and why?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Lab build, scope and standards mapping | Scope annex |
| 2 | 2 | Lab 2 · Surface, roles and dependency inventory | Role matrix |
| 3 | 3 | Lab 3 · Authorisation matrix | — |
| 4 | 3 | Lab 4 · Tenant isolation and the structural fix | **P1 due** |
| 5 | 4 | Lab 5 · Authentication and session review | — |
| 6 | 5 | Lab 6 · Interpreter boundaries and safe data layers | Mid-term (AI off) |
| 7 | 5 | Lab 6 (cont.) · Defence in depth | — |
| 8 | 6 | Lab 7 · Output encoding, CSP and CORS | CSP deployed |
| 9 | 7 | Lab 8 · Server-side trust failures and hardening | **P2 due** |
| 10 | 8 | Lab 9 · Logic flaws and races | Race test results |
| 11 | 9 | Lab 10 · Toolchain, pipeline gates and triage | Triage report |
| 12 | 10 | Lab 11 · Fixes, regression tests, ASVS report | Retest note |
| 13 | 11 | Lab 12 · AI-assisted testing, measured | Error table |
| 14 | 11 | P3 workshop and peer retest | **P3 due** |
| 15 | Review | Practical exam on an unseen training target | Final exam (AI off) |

## Working with AI in this course

- **Use AI for:** deriving abuse cases from a specification, explaining an unfamiliar framework's authorisation layer, drafting regression tests and remediation text, reviewing your own code for weakness classes, and summarising long standards.
- **Do without AI (drills):** building the authorisation matrix, every finding's first reproduction, severity ratings, the mid-term and the final practical. The judgement is the product.
- **Verify AI output by:** reproducing every suggested finding yourself on an authorised target; running the suggested fix against the functional test suite; checking every cited CWE, requirement number and documentation link exists; confirming that no suggested step leaves your scope.
- **Where AI still fails here (show it, do not assume it):** Lab 12 measures it on an application you already know completely — count invented endpoints, invented findings, wrong severities and fixes that break behaviour. Published work supports the caution: Veracode's 2025 report found OWASP Top 10 weaknesses in 45% of security-relevant generated-code tasks, and Spracklen et al. (USENIX Security 2025) measured non-existent package recommendations, which is a supply-chain risk in any fix an assistant proposes.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs 1–12 | 25% |
| P1 · Authorisation and logic assessment | 10% |
| P2 · Break-it-yourself, fix-it-yourself application | 20% |
| P3 · Full WSTG/ASVS assessment with retest | 25% |
| Mid-term (AI off) + final practical (AI off) | 20% |

**Mastery gate.** You pass when you can, on an unseen deliberately vulnerable application in one working day and without AI tools: (1) produce a surface inventory, role matrix and ASVS-based test plan; (2) find and document at least six real weaknesses across at least four Top 10 categories, each with a reproduction, a CWE, a CVSS v4.0 vector and non-destructive evidence; (3) find at least one access-control and one business-logic flaw that the provided scanner output missed; (4) submit a minimal fix and a passing regression test for three of them; (5) show that every action you took was inside the written scope.

## Industry reality

Application security engineers, product security teams and penetration testers do this work daily; in India it is also the core of CERT-In empanelled audit work and of the security reviews that enterprise customers demand before signing. Public anchors used in this course: the OWASP Top 10, ASVS and Web Security Testing Guide; PortSwigger's Web Security Academy, which publishes the research behind many web weakness classes; the HTTP and cookie specifications; W3C's Content Security Policy Level 3 and Trusted Types; and the OAuth 2.1 and OpenID Connect specifications that most real authorisation bugs trace back to.

**Interview questions from this course**

1. *Our scanner report is clean. Are we secure?* Strong answer: no — scanners do not model roles, tenants, workflows or business rules; show what manual authorisation-matrix and logic testing add; state coverage, not absence of findings; ask what was in scope and whether the scan was authenticated.
2. *How would you test authorisation on a multi-tenant SaaS product?* Strong answer: role and tenant matrix, two accounts per tenant, every endpoint and object replayed under each identity, exports and background jobs included, expected results recorded in advance, plus a code-level check for scoped queries and centralised policy enforcement.
3. *A developer says they fixed cross-site scripting by escaping input on the way in. Is that enough?* Strong answer: no — encoding must be contextual and happen on output; input filtering breaks data and misses DOM sinks; the fix is template auto-escaping plus a nonce-based CSP and Trusted Types, with a regression test per sink.
4. *You find a weakness that lets you read another customer's data. What do you do next?* Strong answer: stop at minimal proof, do not enumerate or retrieve more data, record the single piece of evidence, report immediately through the agreed channel as a critical finding, note the data-protection duties triggered, and let the client decide on notification.
5. *How do you stop the same bug coming back?* Strong answer: root cause, structural fix (centralised authorisation, parameterised data layer, safe template), a regression test in CI, a SAST rule or Semgrep pattern for the class, developer guidance, and a check in the next retest.

## Resources (free first)

- **Standards:** [OWASP Top 10](https://owasp.org/www-project-top-ten/) · [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) · [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) · [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) · [CWE](https://cwe.mitre.org/) · NIST SP 800-63B, *Digital Identity Guidelines: Authentication* — https://pages.nist.gov/800-63-3/sp800-63b.html
- **Learning and practice (legal targets):** [PortSwigger Web Security Academy](https://portswigger.net/web-security) · [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) · OWASP WebGoat · [picoCTF](https://picoctf.org/) · [TryHackMe](https://tryhackme.com/) · [Hack The Box](https://www.hackthebox.com/)
- **Browser and protocol references:** [MDN Web Security](https://developer.mozilla.org/en-US/docs/Web/Security) · [W3C Content Security Policy Level 3](https://www.w3.org/TR/CSP3/) · [W3C Trusted Types](https://www.w3.org/TR/trusted-types/) · [RFC 6749 and RFC 9700 (OAuth 2.0 and security best current practice)](https://www.rfc-editor.org/rfc/rfc9700.html) · [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html) · [W3C WebAuthn](https://www.w3.org/TR/webauthn-3/)
- **Tools:** [OWASP ZAP](https://www.zaproxy.org/) · [Burp Suite Community](https://portswigger.net/burp/communitydownload) · [nuclei](https://github.com/projectdiscovery/nuclei) · [Semgrep](https://semgrep.dev/docs/) · [CodeQL](https://codeql.github.com/) · [OSV](https://osv.dev/) · [Argon2 reference](https://github.com/P-H-C/phc-winner-argon2)
- **Books (paid, optional):** Dafydd Stuttard and Marcus Pinto, *The Web Application Hacker's Handbook*, 2nd edition (2011) — dated tooling, still the clearest explanation of method; Michal Zalewski, *The Tangled Web* (No Starch, 2011) for the browser security model.

## Sources

All checked 2026-10.

- OWASP Top 10 project page (current edition and category history) — https://owasp.org/www-project-top-ten/
- OWASP Application Security Verification Standard — https://owasp.org/www-project-application-security-verification-standard/
- OWASP Web Security Testing Guide — https://owasp.org/www-project-web-security-testing-guide/
- NIST SP 800-63B, *Digital Identity Guidelines: Authentication and Lifecycle Management* — https://pages.nist.gov/800-63-3/sp800-63b.html
- W3C, Content Security Policy Level 3 — https://www.w3.org/TR/CSP3/ ; Trusted Types — https://www.w3.org/TR/trusted-types/
- IETF, RFC 9700, *Best Current Practice for OAuth 2.0 Security* — https://www.rfc-editor.org/rfc/rfc9700.html
- Veracode, "AI-Generated Code Poses Major Security Risks in Nearly Half of All Development Tasks" (30 Jul 2025) — https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
- Google Cloud, "Announcing the 2025 DORA report" (24 Sep 2025) — https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report
- Spracklen et al., "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs", USENIX Security 2025 — https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen

_Last reviewed: 2026-10_
