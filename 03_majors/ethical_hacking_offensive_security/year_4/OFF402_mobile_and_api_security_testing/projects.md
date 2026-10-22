# OFF402 · Labs and projects

**Targets and devices.** Every lab runs on an application you wrote, a deliberately vulnerable training application you installed yourself (OWASP MASTG test apps, OWASP iGoat, InsecureShop, Damn Insecure and Vulnerable App, OWASP crAPI), or a licensed platform or bug bounty program inside its published scope. Use **your own device or an emulator**, your own accounts and synthetic test data. Do not decompile, instrument or intercept an application you do not own or have not been authorised to test: store terms and computer-misuse law both apply (see [OFF301](../../year_3/OFF301_ethics_law_rules_of_engagement_and_methodology/README.md)).

**Device hygiene.** Keep a dedicated test device or emulator profile with no personal accounts, no real payment instruments and no contacts. If you install a user trust anchor for proxying your own app, remove it when the lab ends and record that in the lab log.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Mobile lab and platform models | Set up device or emulator, proxy, build tooling; draw Android and iOS trust boundaries for one app; classify ten of its controls as enforceable or advisory | Lab inventory, both trust diagrams, the control classification, the scope annex with authority per target | 4 h |
| 2 · Package anatomy and static analysis | Map an application package completely; run MobSF on your own build; triage every finding; wire the scan into CI | Package map, triaged findings against MASVS requirements, pipeline configuration and a failing build demonstration | 5 h |
| 3 · SDK and data-flow inventory | Inventory every third-party SDK, what it sends and where; compare against the app's store privacy declaration | Data-flow inventory, the comparison with discrepancies, and the consent and disclosure gaps | 4 h |
| 4 · Local data protection | Inventory everything the app writes during one user journey; rebuild one feature with hardware-backed keys, correct biometric-gated cryptography and minimum retention; audit backups | Storage inventory, the rebuilt feature with tests, backup audit before and after | 5 h |
| 5 · Transport and own-app interception | Audit and fix network security configuration; implement pinning with a rotation plan; capture and document your own app's full API traffic | Configuration diffs, pinning implementation and rotation plan, traffic documentation, the rules-of-engagement clause for pinned builds | 5 h |
| 6 · Exported surface, deep links, WebViews | Audit exported components and URL handling; rebuild a deep-link handler with verification and input validation; harden a WebView and its bridge | Exported-surface audit, hardened handler and WebView with each setting justified, tests | 5 h |
| 7 · Providers and device-signal independence | Fix an over-exposed content provider; design a server-side control that depends on no device signal | Provider fix with a test, the server-side control design and its implementation | 4 h |
| 8 · API authorisation matrix | Build and execute roles × endpoints × objects × properties against crAPI or your own API, with expected results recorded first | The matrix with results, every deviation as a finding with the API Top 10 category and CWE | 6 h |
| 9 · Business flows and inventory | Identify five abusable business flows and design their controls; produce an API inventory and find drift against the specification; harden one outbound integration | Flow analysis with controls implemented, inventory with drift list, hardened integration with five named controls | 5 h |
| 10 · Mobile identity | Implement authorisation code with PKCE in the system browser; harden token audience, lifetime, storage and revocation; design the session lifecycle for a payments-style app | Working flow with diagrams, token review before and after, session lifecycle design with step-up rules | 5 h |
| 11 · GraphQL, gRPC, webhooks and specification-driven testing | Secure a GraphQL endpoint (depth, complexity, field-level authorisation, persisted queries); test a gRPC service's authorisation from its schema; harden a webhook receiver; generate a specification-driven suite with Schemathesis | Implementations with tests, the generated suite in CI, and a comparison of what it found versus your manual testing | 6 h |
| 12 · Findings and server-side fixes | Write five findings with correct client/server ownership and severity reasoning; rewrite three client-side controls as server-side ones; produce the privacy annex | Findings, the three rewrites with tests, privacy annex referencing DPDP duties and store declarations | 4 h |
| 13 · AI measurement and in-app AI | Ask an assistant 20 verifiable platform questions; generate tests from a specification you know completely; threat-model an AI feature in a mobile app | Error table (invented API, wrong OS version behaviour, invented endpoint, authorisation guess), test-generation accuracy, threat model with three controls applied | 4 h |

## Projects

### P1 · Mobile static and storage assessment (L2, ~6 hours)

**Real-world inspiration.** Before any dynamic testing, a mobile reviewer answers three questions: what does this package contain, what does it store, and what does it send to whom. Most privacy findings and many severe findings come from this pass alone, and app-store privacy declarations have made it a compliance exercise too.

**What to build.** A complete static and storage assessment of one application — a deliberately vulnerable training app, or your own app built badly on purpose from a documented specification.

**Acceptance criteria**
- Full package map (manifest or `Info.plist`, entitlements, permissions, components, native libraries, resources, build configuration) with the security-relevant entries explained.
- Static analysis run and fully triaged: every finding classified true, false or needs-dynamic-confirmation, with the MASVS requirement for each.
- Storage inventory from a real user journey: every file, database, preference, cache, log, backup and clipboard interaction, with what it contains.
- At least six findings with MASVS requirement, CWE, evidence from your own device, impact stated in terms of a realistic threat (lost device, shared device, malicious app on the same device, backup extraction) and the fix.
- SDK inventory with destinations and a comparison against the privacy declaration, and the consent gaps named.
- One feature rebuilt with correct key storage and biometric-gated cryptography, with a test proving the key cannot be used without the authentication.
- A release-hardening checklist applied to the build, with before and after evidence.

**Stretch goals.** Repeat on the other platform (if you did Android, do iOS) and report which findings are platform-specific; add the static analysis to CI with a severity gate; produce a one-page privacy summary a product manager could publish.

**What it proves to an employer.** You can review a mobile build the way a product security team does, and you can tell a privacy finding from a security finding.

### P2 · API authorisation and abuse-flow assessment (L3, ~15 hours)

**Real-world inspiration.** The most expensive API breaches are not exotic: a server that does not check whether this user owns this object, or a business flow with no limits. This project is the test that finds both, and it is the work most API assessments are bought for.

**What to build.** A full authorisation and abuse-flow assessment of one API — OWASP crAPI, your own API from an earlier course, or a classmate's API with their written authorisation — plus the engineering that fixes it.

Deliverables:

1. **Surface and inventory:** every endpoint, method, parameter and property, reconciled against the OpenAPI or GraphQL schema, with the drift reported as a finding.
2. **Identity model:** roles, tenants, object types, ownership rules, and the property-level rules, written as a specification before testing.
3. **Authorisation matrix:** roles × endpoints × objects × properties, with expected results recorded first, executed in full, including nested objects, bulk endpoints, exports, search, and asynchronous or background paths.
4. **Abuse flows:** five valuable flows analysed (signup, discount or coupon, refund, booking or inventory, one-time passcode or notification), each with the abuse case, the measured current behaviour and the control design.
5. **Resource consumption:** quota, rate, payload size, pagination and complexity limits tested against your own service, with the cost of abuse estimated.
6. **Fixes:** authorisation moved to the data layer or a central policy layer, property-level filtering, quotas and idempotency, with the findings' structural causes removed rather than patched endpoint by endpoint.
7. **Regression suite:** an automated authorisation test suite in CI that fails if any identity can reach an object it should not, plus a specification-driven suite from the schema.
8. **Report:** findings with API Top 10 category, CWE, CVSS v4.0 vectors with environmental context, evidence, and both the local and structural fix.

**Acceptance criteria**
- At least ten findings, including at least three object- or property-level authorisation failures and two abuse-flow findings.
- The matrix is complete and auditable: every cell has an expected and an actual result, and no cell is untested without a documented reason.
- At least one undocumented or deprecated endpoint found and assessed, or evidence that the inventory is genuinely complete.
- The regression suite demonstrably fails on the original code and passes after the fix, running in CI in under five minutes.
- Resource-consumption controls demonstrated under load against your own service, with before and after numbers.
- Structural fixes: at least three findings closed by a change that prevents the whole class, with the reasoning.
- No test touched any system outside the authorised target; the activity log proves it.

**Stretch goals.** Add a multi-tenant dimension and prove tenant isolation at the data layer (for example with row-level security); add an authorisation policy engine and migrate three endpoints to it; measure how many of your findings a specification-driven fuzzer finds without your identity model, and explain the difference.

**What it proves to an employer.** You can find and close the category that causes the most API breaches, and leave behind tests that keep it closed.

### P3 · Full MASVS and API Top 10 assessment with fixes (L4, portfolio-grade, ~30 hours)

**Real-world inspiration.** A real mobile product engagement covers the app, its backend and the identity layer between them, and ends with fixes merged and a retest. This is the deliverable that gets a product security offer.

**What to build.** An end-to-end assessment of a mobile application and its API. The recommended target is a classmate's deliberately flawed app and backend (mutual written authorisation, swap targets), because it gives you a client who argues; alternatively a deliberately vulnerable training app with a backend you can run locally.

Deliverables:

1. **Engagement pack:** authorisation from the owners of both the app and the backend, scope annex (packages, versions, endpoints, environments, accounts), rules of engagement including the pinned-build clause and device rules, activity log.
2. **Plan:** MASVS profile and MASTG test catalogue for the client; API Top 10 and ASVS-derived test plan for the backend; the coverage committed to and the exclusions.
3. **Execution:** static review; local storage and key management; transport and pinning; platform component exposure (exported components, links, WebViews, providers); device-signal dependence; API authorisation matrix; business-flow abuse; identity and token lifecycle; GraphQL/gRPC/webhook surfaces where present; inventory drift.
4. **Findings:** at least 15, each with the MASVS requirement or API Top 10 category, CWE, CVSS v4.0 vector with environmental metrics, evidence from your own device or accounts, correct client/server ownership, and both local and structural fixes.
5. **Privacy annex:** data inventory, third-party destinations, consent and store-declaration gaps, DPDP Act duties, retention and deletion.
6. **Fixes:** at least six delivered as pull requests (server-side wherever the control can live there), each with a regression test; at least two of them structural class fixes.
7. **Hardening guide:** a short document the owner's developers can follow for the next release, with the platform-specific settings and the server-side rules.
8. **Debrief and retest:** present to the owner, defend two severities under challenge (including at least one where the "attacker" is the device owner and the correct answer may be "not a finding"), then retest and issue a closure report.
9. **Portfolio version:** sanitised public write-up, reviewed for dual-use content and for the owner's confidentiality.

**Acceptance criteria**
- MASVS coverage of at least 80% of applicable tests for the chosen profile, with every exclusion justified; API plan coverage stated likewise.
- Every finding reproducible by the owner from the report; evidence only from your own device and accounts.
- Ownership is correct throughout: no finding asks the client to fix on the device what must be fixed on the server, and the report explains why for each.
- At least three findings that neither the static analyser nor the specification-driven suite reported.
- Six fixes merged or formally accepted; two structural; all with regression tests passing in CI.
- Privacy annex matches the measured data flows, not the documentation.
- Two severities defended live, with at least one correctly argued down to informational where the threat model does not support it.
- Retest closes at least 70% of findings with evidence; every open finding explained with its compensating control.
- Dual-use review passed on the public version; no instrumentation, bypass or tooling detail that functions as attack instructions.

**Stretch goals.** Add an in-app AI feature to the target and assess it (keys on device, prompt and data egress, injected content from the API), feeding into [OFF403](../OFF403_ai_and_llm_red_teaming/README.md); run the assessment against two app versions and report the regression rate; build a reusable mobile assessment harness (device setup, proxy, static pipeline, authorisation matrix generator) and publish it.

**What it proves to an employer.** You can own the security of a mobile product end to end — client, API and identity — and deliver fixes that land in the right place.

## Feeds into

- [OFF404 Vulnerability Research, Secure Code Review and Responsible Disclosure](../OFF404_vulnerability_research_secure_code_review/README.md): the static review and code-level reasoning deepen into real vulnerability research and disclosure.
- [OFF403 AI and LLM Red Teaming](../OFF403_ai_and_llm_red_teaming/README.md): the in-app AI threat model and the API trust-boundary work carry directly into agent and LLM application security.
- [OFF305 Reporting, Remediation and Bug Bounty Practice](../../year_3/OFF305_reporting_remediation_and_bug_bounty_practice/README.md): mobile and API findings are among the most commonly submitted bug bounty categories, and the ownership reasoning here prevents the most common rejections.
- [SAR402 Identity Architecture at Scale](../../../security_architecture/year_4/SAR402_identity_architecture_at_scale/README.md): the token, session and federation work designed properly from the start.
- [QAE305 Mobile and Cross-Browser Testing](../../../software_quality_test_engineering/year_3/QAE305_mobile_and_cross_browser_testing/README.md): the functional testing counterpart on the same platforms.
- [IND401 Industry Co-op Studio](../../../../05_shared_years_3_to_5/IND401_industry_co_op_studio/README.md): product security teams give co-op students exactly this work.

_Last reviewed: 2026-10_
