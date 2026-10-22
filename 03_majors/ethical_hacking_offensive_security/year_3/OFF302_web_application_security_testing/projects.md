# OFF302 · Labs and projects

**Targets.** Every lab and project in this course runs against one of: a deliberately vulnerable application you installed on your own machine (OWASP Juice Shop, OWASP WebGoat), the PortSwigger Web Security Academy labs under their terms, a public CTF, an application you wrote yourself, or a licensed platform inside its published scope. Before the first lab you file the scope annex from [OFF301](../OFF301_ethics_law_rules_of_engagement_and_methodology/README.md) listing those targets, and you configure your proxy's scope so out-of-scope hosts cannot be touched by accident. Submissions that contain evidence from any other system fail the course.

**What a submission looks like.** A finding is not a screenshot. It is: the requirement it violates (ASVS), the weakness (CWE), the trust boundary that failed, the least intrusive reproduction, the impact in the application's own terms, a CVSS v4.0 vector, the minimal fix, and a regression test.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Lab build and standards mapping | Install two training applications in an isolated network; map OWASP Top 10 → ASVS requirements → WSTG tests → CWE | Isolation evidence, scope annex, the mapping table (at least 40 rows) | 4 h |
| 2 · Surface, roles and dependencies | Produce a full surface inventory (routes, parameters, methods, content types), a role matrix and a dependency inventory checked against OSV | Inventory, role matrix, dependency report with three real advisories read | 4 h |
| 3 · Authorisation matrix | Build and execute a role × endpoint × object matrix on a training app with four roles, expected results recorded before testing | The matrix with results, every deviation written up as a finding | 5 h |
| 4 · Tenant isolation and the structural fix | Test cross-tenant access on a two-tenant app, then refactor one handler so cross-tenant access is impossible by construction | Findings, the refactor diff, a test proving the new invariant | 5 h |
| 5 · Authentication and session review | Review credentials, session lifecycle, tokens, reset and MFA against NIST SP 800-63B and current practice; implement two fixes | Review table with gap per requirement, two fixes with tests | 5 h |
| 6 · Interpreter boundaries | Identify interpreter boundaries in a provided codebase; replace unsafe data access with parameterised queries and safe APIs; add least-privilege database roles and anomaly detection | Before/after diff, tests, the three-layer defence note | 5 h |
| 7 · Output encoding, CSP and CORS | Fix a template broken across three output contexts; deploy a nonce-based CSP with no inline script; audit and repair a CORS and a CSRF configuration | Diffs, the CSP header, violation reports from a day of use, CORS/CSRF audit | 5 h |
| 8 · Server-side trust failures | Harden a URL-fetching feature, an upload feature and an XML parser; document the controls and what each one stops | Three hardened features with tests, a configuration-review checklist run on a training app | 5 h |
| 9 · Logic flaws and races | Model a checkout flow as a state machine, test every illegal transition, then make a stock-limited endpoint safe under 50 concurrent requests | State machine, logic findings, concurrency test output before and after the fix | 5 h |
| 10 · Toolchain and honest triage | Configure a proxy with strict scope, run a template scanner and a DAST pass (authenticated and unauthenticated), add SAST/SCA/secret gates to a pipeline, then triage 30 raw findings | Tool configuration, coverage comparison (tool vs manual), triaged list with false-positive rate | 5 h |
| 11 · Fixes, regression tests and ASVS report | Turn your findings into developer-ready tickets with patches and CI regression tests; produce the ASVS coverage report | Tickets, merged tests, coverage report with "not tested" justified | 4 h |
| 12 · AI-assisted testing, measured | Use an assistant for abuse-case derivation, code review, test drafting and remediation text on an app you have fully tested; then measure it | Task-by-task usefulness scores, an error table (invented finding, wrong severity, functionality-breaking fix, out-of-scope suggestion), and one demonstration of an assistant influenced by content in a page it read | 4 h |

## Projects

### P1 · Authorisation and logic assessment (L1, ~6 hours)

**Real-world inspiration.** Broken access control is the most common serious finding in real web assessments, and it is the category automated tools are worst at. Teams buy manual testing mainly for this.

**What to build.** A focused assessment of one deliberately vulnerable training application, limited to access control and business logic. No injection, no scripting — this project is about the two categories that need a human.

**Acceptance criteria**
- A complete authorisation matrix (at least four roles, two tenants or accounts per role, every endpoint, at least one object per endpoint) with expected and actual results.
- At least four access-control findings and two logic findings, each with ASVS requirement, CWE, minimal reproduction and CVSS v4.0 vector.
- A state machine of one multi-step flow with every illegal transition tested and the result recorded.
- For each finding, both the local fix and the structural change that would prevent the whole class.
- A one-page note on what a scanner found in the same application, and why the overlap is small.
- Every request logged, with proof that nothing outside scope was touched.

**Stretch goals.** Implement the structural fix (a centralised policy layer) in the training application's source and re-run the matrix; write a Semgrep rule that flags handlers missing an authorisation call.

**What it proves to an employer.** You can do the part of web testing that cannot be bought as a tool licence.

### P2 · Break it yourself, then fix it (L2, ~15 hours)

**Real-world inspiration.** The fastest way to understand a weakness class without ever writing an attack against someone else's system is to build the weakness into your own application, watch it fail, and then engineer it out. This is also how product security teams build training environments and regression suites.

**What to build.** A small but real web application of your own — a campus event booking service, a library lending system, a small marketplace — in two branches.

**Branch `insecure`:** the same application with at least eight deliberately planted weaknesses, each from a different OWASP Top 10 category, each documented in `WEAKNESSES.md` with the requirement it violates, the trust boundary it crosses and the CWE. Plant them as a teaching artefact: readable code, no obfuscation, no payload library, nothing that could be pointed at another system.

**Branch `secure`:** the engineered version. Centralised authorisation with deny by default and tenant-scoped queries; parameterised data access; contextual output encoding with a nonce-based CSP and no inline script; session rotation and correct cookie attributes; validated and schema-checked input; safe upload and URL-fetch handling with allow-lists; idempotency keys and atomic operations on limited resources; security headers; secrets from the environment; structured security logging.

Plus: a test suite where every planted weakness has a failing test on `insecure` and a passing test on `secure`, and a CI pipeline running the suite, SAST, dependency scanning and secret scanning.

**Acceptance criteria**
- Eight planted weaknesses in eight distinct Top 10 categories, each with a documented requirement, boundary and CWE.
- Eight regression tests that fail on `insecure` and pass on `secure`, running in CI in under five minutes.
- The `secure` branch passes ASVS Level 1 verification in full and names which Level 2 requirements it meets.
- A threat model (data flow diagram, trust boundaries, abuse cases) written before the code, and a note on which planted weaknesses the model predicted.
- A written walkthrough of each fix aimed at a developer with no security background, with the structural reason it works.
- A dual-use review: a classmate confirms the repository contains no reusable attack tooling and nothing that could be aimed at a third party.
- `docker compose up` runs either branch; the README explains how to switch and how to run the tests.

**Stretch goals.** Add a second structural layer (a policy engine, or row-level security in PostgreSQL) and show it catching a deliberately reintroduced bug; add a DAST stage in CI against the running `insecure` branch and compare its findings with your test suite; write the detection rules a SOC would need for each weakness.

**What it proves to an employer.** You understand weaknesses deeply enough to engineer them out, and you leave behind tests that keep them out — which is what an application security engineer is paid for.

### P3 · Full assessment with retest (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** A complete client engagement: scope, plan, test, report, debrief, retest. This is the deliverable a consultancy judges a candidate on, and a sanitised version of it is the strongest artefact in a web security portfolio.

**What to build.** A full WSTG-based, ASVS-verified assessment of one substantial legal target — a deliberately vulnerable application with real depth (Juice Shop at full scope, or a classmate's P2 `insecure` branch with their written permission, which is the recommended option because it gives you a real client to argue with).

Deliverables:

1. **Engagement pack:** scope annex, rules of engagement, authorisation (your classmate signs it), test accounts and data, activity log.
2. **Plan:** chosen ASVS level with justification, the derived WSTG test catalogue, the coverage you commit to and the exclusions.
3. **Execution:** the full catalogue executed, with per-test results (pass, fail, not applicable, not tested) and evidence.
4. **Report:** executive summary a non-technical reader can act on, methodology section, findings ordered by business risk with CWE, ASVS requirement, CVSS v4.0 vector, EPSS/KEV context where a known vulnerability is involved, non-destructive evidence, root cause, minimal fix and structural fix, plus systemic observations and a "what we did not test" section with residual risk.
5. **Developer hand-off:** each finding as a ticket; at least five fixes submitted as pull requests to the target's repository (your own fork for third-party targets, the classmate's repository with permission for the recommended option).
6. **Debrief:** a 20-minute presentation to the "client" with a severity challenge you have to defend.
7. **Retest:** after the client fixes, retest each finding and issue a closure report with re-ratings, partial fixes and compensating controls.
8. **Portfolio version:** a sanitised public write-up with no client data, reviewed for dual-use content.

**Acceptance criteria**
- WSTG coverage of at least 80% of applicable tests, with every "not tested" justified.
- At least twelve findings across at least six categories, including at least one access-control, one logic and one configuration finding, and at least two findings no tool in the toolchain reported.
- Every finding reproducible by the client from the report alone, with the least intrusive evidence that still proves impact.
- CVSS v4.0 vectors with environmental metrics set from the client's stated context, and at least one rating defended under challenge in the debrief.
- Five fixes merged or formally accepted by the client, each with a regression test.
- Retest report closes at least 70% of findings with evidence and explains every finding that remains open.
- The activity log accounts for every request to the target and shows no out-of-scope activity.
- A dual-use review passes on the public version.

**Stretch goals.** Run the engagement as a pair with a classmate and swap roles for the retest, measuring how much two testers' findings differ; add an AI-assisted arm (a documented agent pass) and report precision, recall and cost against your manual results; produce a one-page security requirements document the client can give their next developer.

**What it proves to an employer.** You can be handed a client, a scope and two weeks, and come back with a report the client acts on, fixes that land, and a retest that closes the loop.

## Feeds into

- [OFF305 Reporting, Remediation and Bug Bounty Practice](../OFF305_reporting_remediation_and_bug_bounty_practice/README.md): the P3 report is rewritten there to a professional standard and used as the basis for severity and disclosure work.
- [OFF402 Mobile and API Security Testing](../../year_4/OFF402_mobile_and_api_security_testing/README.md): the authorisation matrix and token work extend to APIs and mobile clients.
- [OFF404 Vulnerability Research, Secure Code Review and Responsible Disclosure](../../year_4/OFF404_vulnerability_research_secure_code_review/README.md): P2's weakness planting becomes real code review and fuzzing of upstream code.
- [OFF304 Cloud and Container Security Testing](../OFF304_cloud_and_container_security_testing/README.md): the server-side trust failures in Chapter 7 are revisited where the metadata service and egress controls live.
- [SAR305 Secure SDLC and DevSecOps Architecture](../../../security_architecture/year_3/SAR305_secure_sdlc_and_devsecops_architecture/README.md) and [QAE403 Security and Accessibility Testing](../../../software_quality_test_engineering/year_4/QAE403_security_and_accessibility_testing/README.md): the pipeline gates and regression tests from Labs 10 and 11 in an engineering organisation's context.

_Last reviewed: 2026-10_
