# QAE305 · Labs and projects

You need: one real Android device (a cheap, low-end, second-hand phone is the most useful equipment in this course), a free tier on one device cloud, a macOS machine or a classmate's for real Safari and iOS work (a simulator plus a cloud session is an acceptable substitute, and you must say which you used), and your QAE302 suite as the starting point. Every result that depends on a device says which device, which OS version, which browser version and which network profile. Flaky results are reported, never hidden: each lab states runs attempted and runs passed.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Build the matrix from data | Derive a device, OS and browser matrix from provided analytics plus a risk list; reduce combinations with pairwise constraints | The matrix with session coverage, every constraint explained, and a named list of what is deliberately not covered | 4 h |
| 2 · Compatibility audit | For 10 features used by a real app, record Baseline and caniuse status and the oldest supported engine; find one user-agent-sniffing bug and fix it; file one minimal browser reproduction publicly | The feature table with dates, the sniffing fix, the filed reproduction link | 4 h |
| 3 · One suite, three engines, one cloud | Run your QAE302 suite on Chromium, Firefox and WebKit, then on a real-device cloud session; triage every new failure | Run reports, a triage table (app defect / engine difference / test fragility) and the fixes | 5 h |
| 4 · Visual, RTL and pseudo-localisation | Per-platform visual baselines for 5 pages with zero false failures over 20 runs; break 3 screens with pseudo-localisation and RTL | Baselines, the flake evidence, 3 filed layout bugs with screenshots | 5 h |
| 5 · Espresso and Compose | 15 Espresso tests for a provided app including one idling resource; port 5 to Compose semantics | Tests, the idling-resource explanation, locator-stability comparison | 6 h |
| 6 · Android matrix in CI | Run instrumented tests across 4 API levels using Gradle managed devices or a device cloud, in CI, with logcat and video artefacts on failure | Pipeline files, a run under 20 minutes, artefact bundle for one real failure | 5 h |
| 7 · iOS | 10 XCUITest cases including a permission-denied path and a cold-start deep link; a written device plan for what the simulator cannot cover | Tests, the device plan, 6 named simulator blind spots | 5 h |
| 8 · Appium across two platforms | Automate one flow on Android and iOS; replace 15 XPath locators with accessibility ids and measure step time | Tests, before/after timings, a flakiness report over 100 runs | 6 h |
| 9 · Networks, offline and duplicates | Run one transactional flow under 5 network profiles, offline, and across a mid-request drop; prove exactly-once creation | Results per profile, the duplicate-submission evidence, and the bug report if it duplicates | 5 h |
| 10 · Process death, interruptions, permissions | Kill and restore the app mid-flow; run the interruption matrix (call, rotation, split screen, locale, time zone, font scale) on 3 flows; test every permission path for one feature | Defect list with reproductions, and a table of flow × condition results | 6 h |

## Projects

### P1 · Cross-browser compatibility report for a real site (L1, ~6 hours)

**Real-world inspiration.** Browser vendors publish their own compatibility scores through web-platform-tests and the annual Interop effort, precisely because cross-engine differences cost real money. Teams in India also face a long tail of old Android WebViews that never appear in a developer's own usage.

**What to build.** Pick a public, open-source web application (for example the RealWorld reference app, or an open-source product you can run locally) and produce a compatibility report: the matrix and its justification, an automated suite run on three engines, visual baselines per platform, and manual checks on a real device and on real Safari.

**Acceptance criteria**
- Matrix with session coverage derived from data, every row justified by usage or risk, and an explicit "not covered" list.
- The suite runs green on Chromium, Firefox and WebKit, and on one real-device cloud session, with no flaky result over 50 runs per engine.
- At least three genuine cross-engine or real-device differences are found, each with a minimal reproduction, a classification (spec, engine, app) and a recommended fix.
- Every feature-support claim in the report cites caniuse, MDN or Baseline with the date checked.
- One reproduction is filed publicly (to the app's tracker if it is an app bug, or to a browser tracker if it is an engine bug) and linked.

**Stretch goals.** Add an automated check that fails CI when the app starts using a feature below your Baseline threshold; measure the app under 4× CPU throttling and slow 4G and connect the result to [QAE303](../QAE303_performance_and_load_testing/README.md)'s Web Vitals work.

**What it proves to an employer.** You can answer "does it work for our users?" with data rather than with "it works for me".

### P2 · Mobile test suite for a real app, in CI (L2, ~15 hours)

**Real-world inspiration.** Google Play publishes crash-rate and ANR-rate thresholds that affect how an app is treated on the store, and Firebase Test Lab exists because running on one developer's emulator is not evidence. This project is the mobile half of the QAE flagship.

**What to build.** Take an open-source Android app with a real user flow (or build a small one in [MOB301](../../../mobile_engineering/year_3/MOB301_android_with_kotlin_and_jetpack_compose/README.md) if you took it) and deliver a layered mobile test suite running in CI: JVM unit tests, Robolectric-style tests, instrumented Espresso or Compose tests, one end-to-end flow, plus start-up and jank benchmarks with budgets. If you have access to iOS, add a parallel XCUITest layer for the same flow and compare the effort.

**Acceptance criteria**
- Tests are placed at the cheapest layer that can hold them, with a written justification table; the per-commit layer finishes in under 10 minutes.
- Instrumented tests run on at least 4 API levels in CI, sharded, with video and logcat artefacts on failure; queue time is reported separately from run time.
- Zero flaky results over 100 runs of the instrumented layer, or every remaining flake is quarantined with an owner, a cause hypothesis and a date.
- Start-up (cold) and jank budgets are set from a measured baseline, enforced in the pipeline, and shown failing on a deliberately regressed build.
- A field-signal plan: which Android vitals you would watch after release, the halt criteria for a staged rollout, and the test that would have caught each of the last three bugs in the app's own issue tracker.
- A cost model: cloud minutes or emulator compute per run, per day and per release, plus one cheaper variant with the risk it adds stated.

**Stretch goals.** Add a WebView flow and test it both in-app and in the system browser; add an upgrade-path test using two real older builds.

**What it proves to an employer.** You can own the mobile pipeline, not just write mobile tests, and you can argue about its cost.

### P3 · Hostile-conditions and exploration study (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** Most user-visible mobile failures in India are not logic bugs on a flagship phone: they are state lost to process death, duplicate payments after a reconnect, layouts that break in a Tamil or Urdu locale, and features that silently do nothing when a permission is denied. Automatic exploration tools (Monkey, Robo tests, crawlers, LLM-guided explorers) claim to find these cheaply. This project tests both the app and the claim.

**What to build.** Three parts, one report.

1. **A hostile-conditions programme** for one real app: a documented matrix of flows × conditions (networks, offline, process death, low memory, storage full, battery saver, interruptions, rotation and split screen, locale and time zone, font scaling, denied and revoked permissions, upgrade paths), executed, with every defect reproduced and reported.
2. **An exploration experiment:** run Android Monkey, Firebase Robo (or an equivalent crawler) and one LLM-guided or visual-AI tool on the same app for a fixed, equal budget, and run three 60-minute human exploratory sessions in the style of [QAE301](../QAE301_testing_foundations_and_test_design_techniques/README.md) Chapter 9. Count unique real defects per approach, with deduplication by signature and an explicit statement of the oracle each approach used.
3. **Regression conversion:** turn the real finds into deterministic automated tests in your P2 suite, and show them failing on the unfixed build and passing after the fix.

**Acceptance criteria**
- The condition matrix is complete, executed and timestamped; at least 6 genuine defects are found, with at least 2 found only under a hostile condition.
- Every bug report is reproducible by a reader with no questions: device, OS version, build, exact steps, condition applied, expected and actual, evidence (video or log), severity with reasoning, and suggested priority.
- The experiment reports: budget per approach (wall-clock and cost), raw issue counts, deduplicated real-defect counts, unique finds per approach, false-positive rates, and the oracles available to each. Conclusions must follow from the numbers, including "no measurable difference" if that is what you found.
- At least 4 defects are converted into deterministic tests, each proven to fail before the fix.
- At least two defects are filed upstream (where the project accepts reports) and linked, with the maintainers' response if any.
- An honest limitations section: single app, single tester, budget and sample-size effects.

**Stretch goals.** Repeat the experiment on a second app to test whether your conclusion generalises; add a low-RAM device to the matrix and report what only it found; publish the condition matrix as a reusable checklist in your portfolio repository.

**What it proves to an employer.** You can find the failures that actually reach users on the phones they actually own, you can judge tool claims with measurement rather than enthusiasm, and you can turn findings into permanent regression protection. This is exactly the evidence a mobile QA or SDET interview asks for.

## Feeds into

- [QAE401 AI in Testing](../../year_4/QAE401_ai_in_testing_generated_tests_self_healing/README.md): P3's exploration experiment is the measurement method QAE401 applies to every AI test tool.
- [QAE403 Security and Accessibility Testing](../../year_4/QAE403_security_and_accessibility_testing/README.md): the RTL, zoom, font-scaling and preference work in Chapter 4, and the screen-reader testing that follows it on mobile.
- [QAE304 Testing in CI/CD and Test Infrastructure](../QAE304_testing_in_ci_cd_and_test_infrastructure/README.md): P2's device matrix is the most expensive thing in a pipeline, and QAE304's sharding, selection and cost work applies directly.
- [QAE404 Quality Engineering Leadership and Metrics](../../year_4/QAE404_quality_engineering_leadership_and_metrics/README.md): crash-free rate, ANR rate and store ratings become the leadership-facing quality metrics there.
- The [QAE flagship industry project](../../../../06_career_and_market_readiness/05_industry_projects/QAE_software_quality_test_engineering.md): P1 and P2 supply its device and browser coverage.

_Last reviewed: 2026-10_
