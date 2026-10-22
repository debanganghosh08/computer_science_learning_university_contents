# QAE403 · Labs and projects

**Before anything else.** Every security activity in this course happens against one of: an application you built, an open-source application you run locally, or a target you have written authorization to test with its scope recorded in your repository. Deliberately vulnerable practice applications (OWASP Juice Shop, WebGoat) run on your own machine, never on a shared network. Skills practice happens on legal ranges (PortSwigger Web Security Academy, TryHackMe, Hack The Box, picoCTF) in your own account. No report in this course contains a working payload: findings are written with the mechanism, the evidence and the fix, in the form a developer needs. No real personal data enters a test environment, a screenshot or a prompt.

Accessibility work needs a screen reader. NVDA on Windows is free; VoiceOver and TalkBack are built in. Learning to use one is part of Lab 10, and the time is budgeted.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Authorization, scope and law | Write the authorization and scope document for your project target; a one-page memo on what you may and may not do at work without it; the disclosure plan for a third-party finding | All three documents (AI off), reviewed and signed off by a classmate acting as the asset owner | 4 h |
| 2 · Tool classes and precision | Place 10 vulnerability classes against the tool class that can detect them; run one SAST and one SCA tool over 30 pull requests and measure precision on your codebase | The mapping, the precision measurement with its labelling method, and your recommendation on what should be blocking | 5 h |
| 3 · Threat model and abuse cases | Data-flow diagram, trust boundaries, STRIDE pass, 20 abuse cases, test cases for the top 8 threats with expected safe behaviour | The model, the abuse cases, the test cases, and the five threats you would test first with reasons | 5 h |
| 4 · Authorization matrix | Build and execute a role × endpoint × object matrix including cross-tenant identifiers; automate it at the API layer | The matrix, the automated tests, every cell that should have failed and did not, and the tickets you filed | 6 h |
| 5 · Defence verification | For six inputs, locate the defence in code or configuration and add tests that prove it is active (parameterised queries, context encoding, CSP, parser settings, upload scoping, redirect allowlists); complete a set of Web Security Academy labs | The tests, a defence inventory table, and one paragraph per Academy lab on the defence lesson | 6 h |
| 6 · DAST in CI | ZAP baseline per pull request and full scan nightly against your own app, authenticated, crawl seeded from your test routes; triage 30 alerts | Pipeline configuration, triage table with evidence per alert, suppressions with owners and expiry dates, and each gate shown blocking a bad change | 6 h |
| 7 · Supply chain and secrets | Prioritised dependency plan using severity, reachability, EPSS and known-exploited lists; generate and verify an SBOM; run a secret rotation drill | The plan, the SBOM with the verification result for every dependency, and the rotation drill log with proof the old secret fails | 5 h |
| 8 · WCAG 2.2 audit | Audit your target against the Chapter 8 criterion subset at AA; pass, fail or not-applicable with evidence per criterion | The criterion-by-criterion audit sheet with screenshots or recordings as evidence | 6 h |
| 9 · Automated accessibility in CI | axe checks inside 20 Playwright tests; a "no new violations" gate with a baseline and burn-down; per-component checks in unit tests | The integration, the gate shown blocking a regression, violation density per page, and the burn-down target | 5 h |
| 10 · Keyboard and screen reader | Three core flows with the mouse unplugged; the same flows with NVDA, VoiceOver or TalkBack; the vision and motion checks (400% zoom, text spacing, contrast, reduced motion, forced colours) on five screens | Blocker log per flow, a transcript of what was announced and what was silent, and the checks table with evidence | 7 h |

## Projects

### P1 · Security test plan and authorization matrix (L1, ~6 hours)

**Real-world inspiration.** The two artefacts a security-minded tester produces that always pay off are a threat-model-derived test plan and an executed authorization matrix. Broken authorization is consistently among the most reported application weakness classes, and it is the class scanners cannot find.

**What to build.** For your target application: the authorization and scope document, the threat model, a risk-ordered security test plan derived from it, and an automated authorization matrix running in CI.

**Acceptance criteria**
- Scope and authorization recorded before any testing, with the asset owner's sign-off (a classmate role-plays the owner if the target is your own).
- Threat model with trust boundaries and at least 20 abuse cases, each mapped to a test or explicitly deferred with a reason.
- The authorization matrix covers every role, every state-changing endpoint and at least one cross-tenant or cross-user object identifier per endpoint; it runs in CI and fails on a new unauthorized success.
- At least three genuine findings, each with evidence, impact in business terms, CVSS and a business priority that may differ from the CVSS order, with the difference explained.
- Each finding has a regression test that fails before the fix and passes after.
- No working payload appears anywhere in the deliverables.

**Stretch goals.** Add the matrix to your API contract tests so a new endpoint without authorization coverage fails CI; extend it to a mobile client's API surface.

**What it proves to an employer.** You can find the bug class that automated tools miss and that costs companies the most, and you can do it inside the rules.

### P2 · Security and accessibility gates in a real pipeline (L2, ~15 hours)

**Real-world inspiration.** This is the DevSecOps overlap's day job ([OV03](../../../../04_overlaps/OV03_devsecops/README.md)) and the quality engineer's half of it: gates that catch real problems, that developers do not route around, and whose false-positive rates are known numbers rather than complaints.

**What to build.** Take the pipeline you built in [QAE304](../../year_3/QAE304_testing_in_ci_cd_and_test_infrastructure/README.md) (or build one for your target) and add the full gate set for both halves: SAST, SCA with reachability where available, secret scanning, container and IaC scanning, SBOM generation and verification, DAST baseline per pull request with a nightly full scan, security headers and TLS checks, axe-based accessibility checks with a no-new-violations rule, and component-level accessibility tests in unit tests.

**Acceptance criteria**
- Every gate is classified as blocking or reporting, with the measured false-positive rate on your codebase that justified the choice, over at least 30 pull requests or scan runs.
- Each blocking gate is demonstrated blocking a deliberately bad change, and demonstrated *not* blocking 10 clean changes.
- Override policy implemented: who may override, the required justification, an expiry date, and an audit record; a demonstration of an override and its expiry.
- Total added pipeline time reported, with p95 per gate; the per-pull-request stage stays inside a stated feedback budget.
- A baseline and burn-down plan for the pre-existing accessibility and security backlog, so the gates start green without pretending the backlog is gone.
- A one-page "what these gates do not cover" statement: the vulnerability classes and WCAG criteria no gate in your set can detect.

**Stretch goals.** Add signed provenance (SLSA-style) for build artefacts and verify it in the deploy step; add a weekly dependency-freshness report with an owner; add a focus-indicator visual regression check.

**What it proves to an employer.** You can make security and accessibility continuous instead of annual, and you can be honest about the remaining gap.

### P3 · Full audit and remediation programme (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** SEBI's 2025 circular made accessibility audits a requirement for regulated entities in India, and audit reports are a deliverable with a standard shape. Security assessments have the same shape and the same problem: a report nobody acts on is a cost, not a control. The difference between a junior and a senior engineer here is the remediation plan and the prevention work.

**What to build.** A complete audit of one real application (open-source, or your own, or an authorized target), both halves, plus the programme that fixes it.

1. **Security assessment:** the P1 plan executed in full, plus the P2 gate findings, plus configuration, supply-chain and secret findings. Every finding confirmed with evidence, rated, prioritised and ticketed.
2. **Accessibility audit:** the WCAG 2.2 AA subset audited across at least 10 representative screens or components, including the keyboard-only and screen-reader passes, zoom and reflow, contrast, motion and forms; plus one mobile screen if the product has an app.
3. **An accessibility conformance report** in the standard shape: scope, standard and level claimed, evaluation methods, assistive technologies and versions used, results per success criterion, and known limitations.
4. **A remediation programme:** issues ordered by user impact and risk, design-system fixes that remove whole classes, a 90-day plan with owners, the definition-of-done changes that prevent recurrence, and the acceptance criteria you would add to stories.
5. **A session with a real user** of assistive technology, if you can arrange one ethically (consent, payment or fair exchange, respect, and acting on the findings). If you cannot, say so and run the full keyboard and screen-reader protocol instead; the honesty is graded, the absence is not penalised.

**Acceptance criteria**
- At least 12 genuine findings across the two halves, at least 4 of them impossible to detect with automated tools, each with evidence a developer can act on without asking a question.
- Every security finding has a regression test; every accessibility finding has either a component-level test or a documented reason why it needs manual re-verification.
- The conformance report makes a precise claim with its limitations; no overstated conformance.
- The remediation plan names at least three design-system or platform fixes that each remove a class of issues, with the count of issues each one closes.
- A measurement of your own gates against the audit: how many of your findings would the automated gates have caught? Report the number honestly, including if it is low.
- At least two findings reported upstream (to the open-source project or the asset owner) through the correct channel, with the response if any; security findings follow coordinated disclosure, with no public detail before the fix.
- A 15-minute panel presentation: the three findings that matter, the plan, and the residual risk.

**Stretch goals.** Re-audit after remediation and report the before/after per criterion; publish the accessibility audit (not the security details) as a portfolio artefact; write the training session you would give developers on the top three recurring causes.

**What it proves to an employer.** You can run a real audit programme end to end, in both disciplines, with the legal and ethical discipline that lets a company put you in front of its own systems and its auditors. For accessibility work in Indian finance, where SEBI's circular made audits mandatory, this is directly the deliverable the market pays for.

## Feeds into

- [QAE404 Quality Engineering Leadership and Metrics](../QAE404_quality_engineering_leadership_and_metrics/README.md): P3's programme is a quality-engineering initiative with a budget, owners and metrics, which is exactly what QAE404 asks you to plan and defend.
- [QAE501 Frontier Seminar](../../year_5/QAE501_frontier_seminar_property_based_testing_fuzzing/README.md): fuzzing, sanitizers and lightweight formal methods are the research-grade continuation of the security half.
- [QAE402 Testing AI Systems](../QAE402_testing_ai_systems_evals_and_non_determinism/README.md): prompt injection and guardrail testing for AI features belong under the same authorization rules and the same gate discipline.
- Overlap [OV03 DevSecOps](../../../../04_overlaps/OV03_devsecops/README.md): P2's gate set is its quality-engineering contribution; its courses on supply-chain security and policy as code go deeper.
- [FE303 CSS, Design Systems and Accessibility](../../../frontend_engineering/year_3/FE303_css_design_systems_and_accessibility/README.md) and [FE305 Frontend Testing and Tooling](../../../frontend_engineering/year_3/FE305_frontend_testing_and_tooling/README.md): the design-system fixes in P3's remediation plan are built there.
- The [QAE flagship industry project](../../../../06_career_and_market_readiness/05_industry_projects/QAE_software_quality_test_engineering.md): P2 and P3 together are the flagship's security and accessibility component — P2 the gates in the pipeline, P3 the audit evidence and the remediation programme behind them.

_Last reviewed: 2026-10_
