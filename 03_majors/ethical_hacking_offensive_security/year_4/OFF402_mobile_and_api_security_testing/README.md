# OFF402 · Mobile and API Security Testing

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 7 | 4 (≈ 120 hours) | L3 → L4 | [OFF302 Web Application Security Testing](../../year_3/OFF302_web_application_security_testing/README.md) | [OFF404](../OFF404_vulnerability_research_secure_code_review/README.md), [OFF305](../../year_3/OFF305_reporting_remediation_and_bug_bounty_practice/README.md), [IND401](../../../../05_shared_years_3_to_5/IND401_industry_co_op_studio/README.md) |

Part of the [Ethical Hacking and Offensive Security (Authorized Testing) major](../../README.md).

**Scope of this course, stated plainly.** The catalogue title is "Mobile and API Security Testing", and the content is scoped to concepts, defence and legal labs. You learn the platform security models of Android and iOS, the weakness classes that mobile clients and their APIs suffer from, how to verify an application against the OWASP Mobile Application Security Verification Standard and the OWASP API Security Top 10, and how to engineer the fixes. You will not find working exploits, payloads, protection-bypass or anti-detection procedures, licence-bypass techniques, or any method aimed at an application or API you do not own or are not authorised to test. Where a technique exists only to defeat someone else's protection without authority, this course names the class, explains why the protection is a speed bump rather than a control, gives the server-side fix, and stops.

**Where you practise.** Applications you build yourself, deliberately vulnerable training apps installed on your own device or emulator (the OWASP MASTG's own test apps, OWASP iGoat, InsecureShop, Damn Insecure and Vulnerable App), OWASP crAPI and other deliberately vulnerable API projects, and licensed platforms or bug bounty programs inside their published scope. Use your own device or an emulator, with your own accounts and test data only.

## Why this course matters now

For most users in India the application *is* the mobile app, and the app is a thin client in front of an API. That shifts the whole security problem: anything enforced on the device is advisory, because the device belongs to the user and may be fully controlled by whoever holds it. Meanwhile APIs have become the dominant surface — public, partner, mobile and internal — and the most common serious API finding is still the simplest: object-level authorisation that the server never checks, which is why it sits at the top of the OWASP API Security Top 10 (2023). The regulatory pressure in India is specific: payment and account aggregator APIs, the DPDP Act's duties over personal data, and app-store privacy declarations all turn a mobile finding into a compliance problem. AI tooling helps with the mechanical parts — decompiling, summarising a manifest, generating fuzz cases from an OpenAPI document — but cannot tell you whether a given user should be able to read a given object, which is where the real findings are.

## Learning outcomes

By the end you can:

1. **Explain** the Android and iOS security models — sandboxing, permissions, inter-process communication, keystores and hardware-backed keys, code signing and platform integrity — and **derive** what can and cannot be enforced on a device.
2. **Plan and run** a mobile assessment against the OWASP Mobile Application Security Verification Standard, using the Mobile Application Security Testing Guide as the test catalogue.
3. **Review** a mobile application statically: manifest and entitlements, exported components, permissions, hardcoded secrets, insecure storage, third-party SDK inventory and data flows.
4. **Assess** local data protection: keystore and keychain use, biometric-gated cryptography, cache and log leakage, backup exposure, and screen and clipboard handling.
5. **Analyse** transport security: TLS validation, certificate pinning and its real purpose, interception on your own device, and why pinning never substitutes for server-side authorisation.
6. **Identify and fix** platform-specific weakness classes: exported component exposure, deep link and app link hijacking, WebView and JavaScript-bridge risk, content provider exposure, and insecure inter-process communication.
7. **Test** APIs systematically against the OWASP API Security Top 10 (2023), with an authorisation matrix across roles, tenants, objects and functions.
8. **Review** API authorisation design: OAuth 2.1 and OpenID Connect flows, PKCE, scopes versus object-level checks, token binding, mutual TLS, and the common pitfalls that cause real breaches.
9. **Test** GraphQL, gRPC and webhook surfaces for their specific failure modes and **apply** the standard controls (depth and complexity limits, persisted queries, signature verification, replay protection).
10. **Automate** what should be automated: specification-driven testing from OpenAPI or GraphQL schemas, authorisation regression tests in CI, and mobile static analysis in a pipeline.

## Chapters and lessons

### Chapter 1 · The mobile threat model (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 The device is not yours | Rooted and jailbroken devices, emulators, instrumentation; the client as a hostile environment; what this means for every "client-side check" | List ten controls in a real app and classify each as enforceable or advisory |
| 1.2 Standards and method | OWASP MASVS 2.x profiles and MASTG test cases; choosing a profile for a banking app and a utility app | Choose profiles for two apps and derive the test catalogue |
| 1.3 Android's model | Application sandbox and user IDs, permissions and runtime grants, intents and exported components, Keystore and StrongBox, SELinux, Play Integrity signals | Draw Android's trust boundaries and mark where your app's data lives |
| 1.4 iOS's model | Sandbox and entitlements, Keychain and its protection classes, Secure Enclave, App Transport Security, code signing and provisioning | Draw the same for iOS and list the differences that matter to a tester |
| 1.5 Authorisation for mobile testing | Your own app and device; store terms; licensed platforms; bug bounty scope that includes mobile; why decompiling someone else's app may breach terms or law | Write the scope annex for your mobile lab, with the authority per target |

**Check your understanding:** Why is a feature flag checked on the device not a security control? What does hardware-backed key storage actually guarantee? Which parts of a mobile assessment need the backend owner's authorisation, not just the app owner's?

### Chapter 2 · Static review of a mobile application (weeks 2–3)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Package anatomy | Android APK/AAB structure, manifest, resources, native libraries, DEX; iOS IPA structure, `Info.plist`, entitlements, frameworks | Map the full contents of your own app's package |
| 2.2 Automated static analysis | MobSF and similar tools on your own builds; reading the report critically; false positives; integrating it into CI | Scan your app, triage every finding, and wire the scan into a pipeline |
| 2.3 What a static review finds | Hardcoded secrets and API keys, debug flags, exported components, permissive network configuration, obsolete SDKs, over-broad permissions, insecure storage calls | Review a deliberately vulnerable training app and list findings by MASVS requirement |
| 2.4 Third-party SDKs and data flows | SDK inventory, what each sends and where, analytics and advertising identifiers, consent, DPDP Act and store privacy declarations | Build the data-flow inventory for one app and check it against its privacy label |
| 2.5 Code and build hygiene | Dependency scanning for mobile, signing configuration, build-type leakage, source maps and symbols, logging in release builds | Produce the release-hardening checklist and apply it |

**Check your understanding:** Why does a secret in an app package have no confidentiality at all? Why are third-party SDKs often the biggest privacy finding? What should differ between a debug and a release build, and why does it often not?

### Chapter 3 · Local data protection (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Where data ends up | Preferences and plists, databases, files, caches, WebView storage, logs, crash reports, backups, screenshots and the app switcher, clipboard | Inventory everything your app writes during one user journey |
| 3.2 Doing it correctly | Android Keystore and iOS Keychain protection classes, encrypting at the right layer, keys that never leave hardware, data minimisation and deletion | Rebuild one feature's storage with hardware-backed keys and minimum retention |
| 3.3 Biometrics done right | Biometric prompts bound to a cryptographic operation rather than a boolean result; fallbacks; what biometrics do not prove | Implement a correct biometric-gated operation and explain the difference |
| 3.4 Backups and exports | Backup configuration, cloud sync of app data, share and export paths, device transfer | Audit backup exposure and close it; prove it with a backup inspection |

**Check your understanding:** Why is "biometric returned true" an unsafe design? Which storage location surprises developers most often, and why? What is the right retention for an authentication token on a shared family device?

### Chapter 4 · Transport, pinning and interception (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Doing TLS properly on mobile | Platform defaults (App Transport Security, Android network security configuration), hostname and chain validation, cleartext exceptions and why they persist | Audit and fix the network configuration of a training app |
| 4.2 Certificate pinning | What pinning is for (protecting against a compromised or user-installed trust anchor), pin management and rotation, outage risk, why it is not an authorisation control | Implement pinning with a safe rotation plan in your own app |
| 4.3 Interception for testing | Setting up a proxy against *your own* app on *your own* device or emulator with a user-installed trust anchor; why this is legitimate on your own target and prohibited elsewhere | Capture and document your own app's full API traffic |
| 4.4 When pinning blocks a legitimate test | How assessments handle it: the owner provides a non-pinned build or a test configuration, documented in the rules of engagement; never defeating a third party's protection | Write the rules-of-engagement clause for pinned applications |

**Check your understanding:** What threat does pinning remove, and what does it leave untouched? Why does a pinned build require cooperation from the owner during an assessment? What goes wrong operationally when pins are not rotated?

### Chapter 5 · Platform weakness classes (weeks 6–7)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Exported components and IPC | Exported activities, services, receivers and providers; intent handling as untrusted input; permission-protected components; iOS URL schemes and app extensions | Audit a training app's exported surface and harden it |
| 5.2 Deep links and app links | URL scheme collisions, verified app links and universal links, link parameters as untrusted input, authentication flows through links | Rebuild a deep-link handler safely with verification and validation |
| 5.3 WebViews and bridges | Loading remote content, JavaScript bridges as a trust boundary, file access settings, mixed content, content security policy inside a WebView | Harden a WebView-based screen and document each setting |
| 5.4 Content providers and shared storage | Exported providers, path permissions, scoped storage, file sharing with other apps | Fix a provider that exposes more than it should |
| 5.5 Platform integrity signals | Device integrity and attestation services, root and jailbreak detection, anti-tampering: what they are worth, why they are evaded, and why server-side checks must not depend on them | Design a server-side control that does not trust any device signal |

**Check your understanding:** Why is an intent from another app the same category of input as an HTTP request? Why is a JavaScript bridge a privilege boundary? Why should a server never trust a device-integrity claim as its only control?

### Chapter 6 · API security: authorisation first (weeks 8–9)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 The API Security Top 10 (2023) | Broken object-level authorisation, broken authentication, broken object property-level authorisation, unrestricted resource consumption, broken function-level authorisation, unrestricted access to sensitive business flows, server-side request forgery, misconfiguration, improper inventory management, unsafe consumption of APIs | Map each category to a concrete test and a concrete control |
| 6.2 The authorisation matrix for APIs | Roles × endpoints × objects × properties; test identities per role and tenant; expected results recorded first; mass-assignment and property-level checks | Build and run a full matrix against crAPI or your own API |
| 6.3 Business flows | Flows that are valuable to abuse (signup, discount, refund, booking, OTP), rate and quantity controls, bot and automation controls, cost-based abuse | Identify five abusable flows in a training API and design the controls |
| 6.4 Inventory and versions | Undocumented and deprecated endpoints, old versions left running, staging exposed to the internet, documentation drift; inventory as a control | Produce an API inventory and find the drift against the specification |
| 6.5 Consuming other APIs safely | Trusting third-party responses, SSRF through integrations, webhook verification, timeouts and circuit breakers | Harden one outbound integration with five controls |

**Check your understanding:** Why does object-level authorisation stay the top category year after year? What is the difference between function-level and object-level authorisation failure? Why is an undocumented endpoint a finding in itself?

### Chapter 7 · Identity for mobile and API clients (week 10)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 OAuth 2.1 and OpenID Connect for mobile | Authorisation code with PKCE, system browser rather than embedded WebView, redirect URI validation, custom scheme risks, refresh-token rotation | Draw and implement a correct mobile authorisation flow |
| 7.2 Token handling | Access versus refresh versus ID tokens, audience and scope validation, lifetime choices, revocation, storage on device, token binding and sender-constrained tokens (DPoP, mutual TLS) | Review a token implementation and harden three aspects |
| 7.3 Device and session lifecycle | Device registration, multiple sessions, logout everywhere, re-authentication for sensitive actions, step-up authentication, account recovery on mobile | Design the session lifecycle for a payments-style app |
| 7.4 Machine-to-machine and partner access | Client credentials, key management, mutual TLS, API keys and why they are not authentication, partner scoping and quota | Review a partner integration's identity design and fix two gaps |

**Check your understanding:** Why is PKCE mandatory for a mobile client? Why is an API key not an identity? What must a server check about a token beyond its signature?

### Chapter 8 · GraphQL, gRPC and specification-driven testing (week 11)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 GraphQL | Introspection exposure, query depth and complexity, aliasing and batching abuse, field-level authorisation, persisted queries, error verbosity | Secure a GraphQL endpoint with limits and field-level checks, with tests |
| 8.2 gRPC and binary protocols | Reflection, metadata and authorisation, TLS requirements, proxy-unfriendly testing, schema-driven test generation | Test a gRPC service's authorisation from its schema |
| 8.3 Webhooks and asynchronous surfaces | Signature verification, replay windows, idempotency, SSRF through callback URLs, queue and event authorisation | Harden a webhook receiver and prove replay protection |
| 8.4 Specification-driven testing | OpenAPI and GraphQL schemas as test oracles; property-based API testing (for example Schemathesis) against your own services; contract tests; authorisation regression tests in CI | Generate and run a specification-driven suite against your own API |

**Check your understanding:** Why does disabling introspection not secure a GraphQL API? Why is batching a resource-consumption problem? What does a specification-driven test suite find that a manual test misses, and vice versa?

### Chapter 9 · Reporting, remediation and AI (weeks 12–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Reporting mobile and API findings | Which findings belong to the client and which to the server; MASVS and API Top 10 references; evidence from your own device; severity when the "attacker" is the device owner | Write five findings with correct ownership and severity reasoning |
| 9.2 Fixes that belong on the server | Moving every decision server-side, authorisation at the data layer, property-level filtering, quotas; what to keep on the client and why | Rewrite three client-side controls as server-side ones |
| 9.3 Compliance and privacy | DPDP Act duties for app data, store privacy declarations, consent and SDK disclosure, data residency and sector rules for payments | Produce the privacy annex for one app's assessment |
| 9.4 AI in mobile and API testing | Where it helps (summarising a manifest or decompiled code, generating test cases from a specification, writing regression tests, explaining platform APIs) and where it fails (invented platform APIs, wrong platform version behaviour, invented endpoints, no model of your authorisation rules) | Measure your assistant on 20 platform questions and on test generation from a specification you know |
| 9.5 AI inside the app | Apps embedding model calls: keys on the device, prompts and user data leaving the device, injected content from the API shaping behaviour; the controls | Threat-model an AI feature in a mobile app and apply three controls |

**Check your understanding:** Why is "the user can modify their own client" sometimes not a finding at all? What is the server-side equivalent of every client-side check you removed? Why is an API key for a model provider shipped in an app a severe finding?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Mobile lab, scope and platform models | Scope annex |
| 2 | 2 | Lab 2 · Package anatomy and static analysis in CI | Static findings |
| 3 | 2 | Lab 3 · SDK and data-flow inventory | Privacy inventory |
| 4 | 3 | Lab 4 · Local storage, keystore and biometrics | Rebuilt storage |
| 5 | 4 | Lab 5 · TLS, pinning and own-app interception | Traffic documentation; **P1 due** |
| 6 | 5 | Lab 6 · Exported surface, deep links, WebViews | Hardened app |
| 7 | 5 | Lab 7 · Providers and device-signal independence | Server-side control |
| 8 | 6 | Lab 8 · API authorisation matrix | Matrix results |
| 9 | 6 | Lab 9 · Business flows, inventory drift, outbound integrations | **P2 due** |
| 10 | 7 | Lab 10 · Mobile identity flow and token hardening | Flow implemented |
| 11 | 8 | Lab 11 · GraphQL, gRPC, webhooks, specification-driven suite | Suite in CI |
| 12 | 9 | Lab 12 · Findings, server-side fixes, privacy annex | Report draft |
| 13 | 9 | Lab 13 · AI measurement and in-app AI threat model | Error table |
| 14 | 9 | P3 workshop and client debrief | **P3 due** |
| 15 | Review | Practical exam: assess an unseen app and its API | Final exam (AI off) |

## Working with AI in this course

- **Use AI for:** explaining unfamiliar platform APIs and manifest entries, summarising decompiled code of your own app, generating test cases and property-based tests from a specification, drafting regression tests and remediation text, and writing the privacy data-flow documentation.
- **Do without AI (drills):** the authorisation matrix, the first review of every finding, severity and ownership decisions, and the final practical. Deciding who should be allowed to see which object is the whole job.
- **Verify AI output by:** checking every platform API, manifest attribute and configuration key against the official Android or Apple documentation for the version you target; running every generated test against a known-good and known-bad implementation; reproducing every suggested finding on your own device; confirming no suggested action leaves your authorised scope.
- **Where AI still fails here (show it, do not assume it):** Lab 13 measures it. Assistants invent platform APIs and permission names, give behaviour from the wrong OS version, hallucinate endpoints that are not in the specification, and cannot know your authorisation rules — so their "authorisation findings" are guesses. Treat generated platform advice as a pointer to the documentation, never as the answer.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs 1–13 | 25% |
| P1 · Mobile static and storage assessment | 10% |
| P2 · API authorisation and abuse-flow assessment | 20% |
| P3 · Full MASVS and API Top 10 assessment with fixes | 25% |
| Final practical (AI off) | 20% |

**Mastery gate.** You pass when you can, on an unseen deliberately vulnerable app and its API in one working day and without AI tools: (1) produce the MASVS-based test plan and the API authorisation matrix; (2) find and document at least eight findings including at least one object-level authorisation failure, one local data-protection failure and one platform-component exposure, each with the MASVS requirement or API Top 10 category, a CWE, a CVSS v4.0 vector and evidence from your own device; (3) correctly separate findings that must be fixed on the server from those that can be fixed on the client, and explain why the client-side ones are weaker; (4) submit server-side fixes and regression tests for three of them; (5) show every action was within the written scope and on your own device and accounts.

## Industry reality

Mobile and API assessment is the core of product security work at consumer companies, banks, payment providers and marketplaces — in India especially where the mobile app is the primary channel and payment and lending APIs are regulated. Public anchors used in this course: the OWASP Mobile Application Security project (MASVS and MASTG), the OWASP API Security Top 10 (2023), Android's and Apple's own platform security documentation, the OAuth 2.1 and OpenID Connect specifications with RFC 9700's security guidance, and the deliberately vulnerable projects crAPI, iGoat and the MASTG test applications. The architecture counterpart is [SAR402 Identity Architecture at Scale](../../../security_architecture/year_4/SAR402_identity_architecture_at_scale/README.md).

**Interview questions from this course**

1. *Our app checks whether the device is rooted and refuses to run. Is that a security control?* Strong answer: it is a risk signal at best; it can be defeated because the device belongs to the user; it must never be the only control; every decision it influences must also be enforced server-side with authorisation and transaction limits.
2. *How do you test for broken object-level authorisation?* Strong answer: enumerate roles, tenants and object types; create test identities; record expected access before testing; replay every endpoint with every identity against objects you should and should not see, including nested and property-level data and exports; automate it as a regression suite.
3. *A developer wants to store the session token in shared preferences for convenience. What do you advise?* Strong answer: platform-protected storage (Keystore or Keychain with the right protection class), short-lived access tokens with rotation, sender-constrained tokens where supported, no tokens in logs or backups, and revocation server-side — because device compromise must not mean permanent account access.
4. *Where does certificate pinning help, and where is it oversold?* Strong answer: it protects against a compromised or user-installed trust anchor on the client's own device; it does not stop a determined device owner, does not authorise anything, and adds outage risk if pins are not rotated; never let it substitute for server-side authorisation.
5. *An API's documentation lists 40 endpoints and you find 56. What do you report?* Strong answer: improper inventory management as a finding in its own right; the undocumented endpoints assessed individually; the governance fix (specification as source of truth, gateway enforcement, deprecation process, staging separation), because undocumented endpoints are untested endpoints.

## Resources (free first)

- **Mobile standards:** [OWASP Mobile Application Security (MASVS and MASTG)](https://mas.owasp.org/) · [Android security documentation](https://source.android.com/docs/security) and [Android developer security guidance](https://developer.android.com/privacy-and-security/security-tips) · Apple Platform Security guide (Apple) · [Android Keystore](https://developer.android.com/privacy-and-security/keystore) · [Apple Keychain services](https://developer.apple.com/documentation/security/keychain_services)
- **API standards:** [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/) · [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) · [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) · [RFC 9700, OAuth 2.0 security best current practice](https://www.rfc-editor.org/rfc/rfc9700.html) · [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html) · [RFC 9449, DPoP](https://www.rfc-editor.org/rfc/rfc9449.html)
- **Tools:** [MobSF](https://github.com/MobSF/Mobile-Security-Framework-MobSF) · [OWASP ZAP](https://www.zaproxy.org/) · Burp Suite Community · [Schemathesis](https://schemathesis.readthedocs.io/) · [Semgrep](https://semgrep.dev/docs/) · [OSV](https://osv.dev/)
- **Legal training targets:** [OWASP crAPI](https://github.com/OWASP/crAPI) · OWASP MASTG test applications (`mas.owasp.org`) · OWASP iGoat (iOS) · InsecureShop and Damn Insecure and Vulnerable App (Android) · [PortSwigger Web Security Academy API topics](https://portswigger.net/web-security/api-testing)
- **Privacy and compliance:** Digital Personal Data Protection Act, 2023 (India) · Google Play data safety and Apple App Store privacy requirements (store documentation)

## Sources

All checked 2026-10.

- OWASP Mobile Application Security project: MASVS and MASTG — https://mas.owasp.org/
- OWASP API Security Top 10 (2023 edition) — https://owasp.org/API-Security/
- Android Open Source Project, security documentation — https://source.android.com/docs/security
- Apple, *Apple Platform Security* guide (Apple Inc., current edition)
- IETF, RFC 9700, *Best Current Practice for OAuth 2.0 Security* — https://www.rfc-editor.org/rfc/rfc9700.html ; RFC 9449, *OAuth 2.0 Demonstrating Proof of Possession (DPoP)* — https://www.rfc-editor.org/rfc/rfc9449.html
- OWASP crAPI (deliberately vulnerable API for training) — https://github.com/OWASP/crAPI
- Digital Personal Data Protection Act, 2023 (India)
- Veracode, "AI-Generated Code Poses Major Security Risks in Nearly Half of All Development Tasks" (30 Jul 2025) — https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/

_Last reviewed: 2026-10_
