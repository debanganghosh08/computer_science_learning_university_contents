# QAE305 · Mobile and Cross-Browser Testing

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 3 · 6 | 4 (≈ 120 hours) | L2 → L3 | [CS205](../../../../02_year_2_core_computer_science/semester_3/CS205_software_engineering_i_design_testing/README.md); take after or with [QAE302](../QAE302_test_automation_engineering_ui_and_api/README.md) | [QAE401](../../year_4/QAE401_ai_in_testing_generated_tests_self_healing/README.md), [QAE403](../../year_4/QAE403_security_and_accessibility_testing/README.md); supplies the device and browser matrix for the [QAE flagship project](../../../../06_career_and_market_readiness/05_industry_projects/QAE_software_quality_test_engineering.md) |

Part of the [Software Quality and Test Engineering major](../../README.md). QAE302 built a suite that is green on your machine in one browser. This course is about everywhere else: three browser engines, a decade of Android versions, phones with 2 GB of RAM, trains going through tunnels, and a WebView that updates independently of the app around it. It is the course that stops "works on my laptop" from being a release criterion.

## Why this course matters now

India is an Android-first, low-end-first, bad-network-first market: Android held 93.89% of India's mobile operating-system share in September 2026 ([StatCounter](https://gs.statcounter.com/os-market-share/mobile/india)), and the phones in that share include large numbers of entry-level devices. A feature that is smooth on a flagship can be unusable on a 2 GB device on a congested cell. The platform rules also changed recently: under the EU's Digital Markets Act, Apple began permitting alternative browser engines on iOS in the European Union with iOS 17.4 in March 2024, so "iOS means WebKit" is no longer universally true, while outside the EU it still largely is. Tooling has improved in the same period: Playwright runs projects against Chromium, Firefox and WebKit builds and ships device descriptors; Selenium is moving to the W3C WebDriver BiDi protocol; Appium 2 separates drivers from the core; Firebase Test Lab and Gradle managed devices put real and virtual Android devices into a pipeline; BrowserStack (founded in Mumbai in 2011) advertises 3,500+ real devices and browsers ([BrowserStack](https://www.browserstack.com/company)). What no tool decides for you is which 12 devices and 6 browser configurations you can afford to test, which risks each one covers, and what you are choosing not to know.

## Learning outcomes

By the end you can:

1. **Build** a device, operating-system and browser matrix from real usage data and risk, and **justify** every row and every omission.
2. **Explain** how Blink, Gecko and WebKit differ in the ways that break tests, and **use** Baseline, caniuse and web-platform-tests to decide whether a feature is safe.
3. **Run** one Playwright or Selenium suite across three engines and on a real-device cloud, and **separate** genuine cross-engine defects from test fragility.
4. **Write** Android instrumented tests (Espresso, UI Automator, Compose test) and iOS UI tests (XCUITest), and **choose** between unit, Robolectric-style, instrumented and end-to-end layers.
5. **Automate** cross-platform mobile flows with Appium 2 (or Maestro/Detox) and **diagnose** the flakiness that mobile adds.
6. **Test** under hostile conditions: throttled and lossy networks, offline, low memory, low battery, denied permissions, interruptions, locale and time-zone changes.
7. **Measure** mobile quality in the field: crash-free rate, ANR rate, cold-start time, frame timing, and app size, and **connect** each to a test that would have caught the regression.
8. **Run** device-farm pipelines in CI with sharding, artefacts (video, logs, traces) and a cost budget.
9. **Evaluate** AI exploration and visual-AI tools on mobile and across browsers, by measuring what they find and what they miss.

## Chapters and lessons

### Chapter 1 · Fragmentation, measured (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 What varies | Browser engines (Blink, Gecko, WebKit), browser versions and update cadence, Android API levels and OEM layers, iOS versions, screen sizes and densities, input methods, system fonts, RAM and CPU classes | Build the variation list for one real app; count the theoretical combinations |
| 1.2 From usage data to a matrix | StatCounter and Chrome UX Report (CrUX) for the web, Play Console and app analytics for mobile, market context (Android share in India); coverage targets like "95% of sessions" | Derive a 12-device, 6-browser matrix from provided analytics; state the session coverage it reaches |
| 1.3 Risk, not vanity | Combinatorial reduction with pairwise constraints (from [QAE301](../QAE301_testing_foundations_and_test_design_techniques/README.md) Chapter 6); which rows are must-haves (payment, login, accessibility) | Reduce 240 combinations to 20 rows with PICT and explain every constraint |
| 1.4 The platform rules that change | WebKit-only policy on iOS and the EU exception since iOS 17.4; Android WebView updating through the Play Store independently of the OS; browser support windows | For 3 risks, name the platform rule that creates them |

**Check your understanding:** Why is "latest Chrome on a MacBook" the least informative row in a matrix? What does 95% session coverage not tell you about the other 5%? Why does Android WebView need its own row even when the OS version is fixed?

### Chapter 2 · Web compatibility: knowing what is safe (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Feature support as data | caniuse, MDN compatibility tables, Baseline (newly available, widely available), web-platform-tests and wpt.fyi, the annual Interop effort | For 10 features your app uses, record Baseline status and the oldest engine that supports them |
| 2.2 Defensive coding, defensively tested | Feature detection versus user-agent sniffing, progressive enhancement, polyfills and their cost, graceful degradation | Find a UA-sniffing bug by spoofing; replace it with feature detection and re-test |
| 2.3 Engine differences that bite | Date and number formatting and locales, scrolling and overscroll, focus behaviour, input types and virtual keyboards, autoplay and media policies, storage quotas and cookie policies, iframe and popup rules | Reproduce 5 provided cross-engine defects and classify each as spec, engine or app bug |
| 2.4 Reporting a browser bug | Minimal reproduction, a live test case, which tracker to use (Chromium, Mozilla, WebKit), existing-issue search, wpt tests as evidence | File one well-formed reproduction (publicly, on your own test case) |

**Check your understanding:** Why does Baseline answer a different question from caniuse? When is a polyfill worse than removing the feature? What does a minimal reproduction have to exclude?

### Chapter 3 · Running one suite everywhere (week 3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Engines under automation | Playwright projects for Chromium, Firefox and WebKit; device descriptors and emulated viewports; the honest limit: Playwright's WebKit build is not Safari on an iPhone | Run your QAE302 suite on three engines; triage every new failure |
| 3.2 Real Safari and real Edge | `safaridriver` on macOS, Safari Technology Preview, iOS Safari through a real device or cloud, Edge's Chromium base and its differences | Run the same 10 tests in Playwright WebKit and real Safari; list the differences |
| 3.3 Grids and clouds | Selenium Grid, WebDriver BiDi, device clouds (BrowserStack, Sauce Labs, LambdaTest), self-hosted farms (Device Farmer / STF); session limits, queueing, artefacts | Run a sharded suite on a cloud free tier; collect video and logs for one failure |
| 3.4 Emulation versus reality | What viewport emulation and user-agent overrides do *not* reproduce: touch behaviour, real GPUs, system fonts, memory pressure, real network stacks | Find one defect that emulation misses and one it reproduces faithfully |

**Check your understanding:** Why can a WebKit-based test pass while real iOS Safari fails? What does a device cloud give you that an emulator cannot? When is emulation the right default?

### Chapter 4 · Visual and layout testing across platforms (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Why baselines differ | Font rendering and hinting, subpixel antialiasing, device pixel ratio, scrollbar widths, platform form controls | Capture the same page on three platforms; explain each pixel difference |
| 4.2 Making visual tests useful | Per-platform baselines, thresholds and masking, screenshot stability (animations, carousels, dates), component-level versus page-level checks | Add visual checks to 5 pages; 20 runs with zero false failures per platform |
| 4.3 Layout under stress | Responsive breakpoints, long translated strings (German, Tamil), right-to-left layout (Urdu, Arabic), Indic script line breaking and font fallback, text zoom and 400% reflow (a WCAG 2.2 requirement) | Break 3 screens with pseudo-localisation and RTL; file the bugs |
| 4.4 Themes and preferences | Dark mode, reduced motion, forced colours and high contrast, large system fonts | Test the preference matrix on two screens; find the one that ignores a preference |

**Check your understanding:** Why is one shared screenshot baseline across operating systems a false economy? Which layout bugs does pseudo-localisation find that real translation testing finds later and more expensively? Why does a reduced-motion preference matter to a tester?

### Chapter 5 · What kind of app is it? (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Native, web, hybrid, cross-platform | Android and iOS native, mobile web, PWAs, WebView-based hybrid (Capacitor, Cordova), React Native and Flutter; how each is driven by automation | Identify the architecture of 5 apps from public evidence; say how you would automate each |
| 5.2 WebViews | Android System WebView and its independent updates, WKWebView, in-app browsers; bridges between web and native, and the bugs that live on the bridge | Test one flow inside a WebView and in the system browser; compare behaviour |
| 5.3 PWAs | Install prompts, service workers and cache invalidation, offline behaviour, push support differences across platforms | Test a service-worker update path: stale cache, forced refresh, offline start |
| 5.4 Cross-platform test hooks | Accessibility identifiers and test IDs in Compose, SwiftUI, React Native and Flutter; making an app testable without changing behaviour | Add stable identifiers to a provided app; show the locator improvement |

**Check your understanding:** Why does a hybrid app need both web and native test strategies? What breaks when a service worker serves a stale shell? Why are accessibility identifiers the preferred locator on mobile?

### Chapter 6 · Android testing (weeks 6–7)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 The Android test layers | Local JVM unit tests, Robolectric-style tests on the JVM, instrumented tests on a device, end-to-end tests; speed and fidelity trade-offs | Place 20 provided test cases at the right layer and justify each |
| 6.2 Espresso and UI Automator | Espresso's synchronisation with the UI thread, view matchers and actions, idling resources; UI Automator for cross-app and system UI | Write 15 Espresso tests for a provided app, including one that needs an idling resource |
| 6.3 Compose testing | Semantics tree, `onNodeWithTag`, `waitUntil`, synchronisation differences from the View system | Port 5 View-based tests to Compose; compare locator stability |
| 6.4 Devices, emulators and the toolchain | `adb`, logcat, Gradle managed devices, emulator snapshots, API-level matrices, Firebase Test Lab and Robo tests, Play Console pre-launch reports | Run a matrix across 4 API levels in CI; collect logcat for failures |
| 6.5 Android quality signals in the field | Android vitals: user-perceived crash rate and ANR rate with Google Play's published bad-behaviour thresholds; cold, warm and hot start; frame timing and jank; Macrobenchmark | Instrument start-up and jank with Macrobenchmark; set a budget and break it on purpose |

**Check your understanding:** Why does Espresso rarely need explicit sleeps while Appium often does? Which Android test layer would you grow first on a team with no tests? Why is ANR rate a separate metric from crash rate?

### Chapter 7 · iOS testing (week 8)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 XCTest and XCUITest | Unit, performance and UI test targets; accessibility identifiers; `XCUIElement` queries and waits; test plans and parallel destinations | Write 10 XCUITest cases for a provided app (or a classmate's) on a simulator |
| 7.2 Simulators versus devices | What the simulator does not reproduce (camera, biometrics, real memory limits, thermal state, real Safari); provisioning and signing as test friction | List 6 defects a simulator cannot find; design the device plan for them |
| 7.3 System interactions | Permission dialogs, biometric prompts, deep links and universal links, share sheets, push notifications, background refresh | Test a permission-denied path and a cold-start deep link |
| 7.4 Distribution and feedback | TestFlight builds and tester feedback, staged release, crash reports and symbolication, App Store review as a release constraint | Write the beta-test plan and the crash-triage flow for one release |

**Check your understanding:** Why is a denied permission a first-class test case rather than an edge case? What does symbolication change about a crash report? Which iOS tests must run on hardware?

### Chapter 8 · Appium and cross-platform automation (week 9)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Appium 2 architecture | W3C WebDriver protocol, drivers (UiAutomator2, XCUITest, Espresso) and plugins, capabilities, Appium Inspector | Drive the same flow on Android and iOS from one test file |
| 8.2 Locators that survive | Accessibility id first, platform-specific strategies, why XPath on a mobile hierarchy is slow and brittle | Replace 15 XPath locators; measure step time before and after |
| 8.3 Mobile flakiness | App state between tests, install and launch timing, animations, keyboard appearance, device heat and throttling, cloud session instability | Classify 10 flaky mobile failures by cause; fix 5 and prove 100 clean runs |
| 8.4 Lighter alternatives | Maestro and Detox: declarative flows, built-in synchronisation, what you give up compared with Appium's breadth | Rewrite 5 Appium tests in Maestro or Detox; compare authoring and run time |

**Check your understanding:** Why is one test file for both platforms often a false saving? What is the first thing to check when a mobile test passes locally and fails in a cloud session? When would you choose Appium over a platform-native framework?

### Chapter 9 · Hostile conditions (weeks 10–11)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Networks | Throttling profiles (slow 3G, congested 4G), high latency, packet loss, captive portals, IPv6-only, DNS failures, mid-request loss and resume | Run the checkout flow under 5 network profiles; find the state that corrupts |
| 9.2 Offline and sync | Offline-first behaviour, queued writes, conflict resolution, duplicate submissions on reconnect, idempotency (from QAE302) | Submit twice across a network drop; prove exactly one record is created |
| 9.3 Constrained devices | Low-RAM devices and Android (Go edition) behaviour, process death and state restoration, background limits, battery saver, storage full, thermal throttling | Kill and restore the app mid-flow; find the lost state |
| 9.4 Interruptions and system events | Incoming calls, notifications, split screen and rotation, app switching, locale and time-zone change, system font scaling, dark-mode toggles mid-session | Run the interruption matrix on 3 flows; report the defects |
| 9.5 Permissions and privacy paths | Denied, revoked and "ask every time" permissions; data-safety declarations and privacy manifests as test inputs; what a feature must do when it is refused | Test every permission path for one feature; check the declaration matches behaviour |

**Check your understanding:** Why is process death the most under-tested Android condition? What does a "duplicate order after reconnect" bug tell you about the client and the server? Why is a denied permission a design question before it is a test case?

### Chapter 10 · Mobile release risk (week 12)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 You cannot hotfix a phone | Store review delays, users on old versions for months, forced-upgrade and feature-flag strategies, minimum supported version policy | Write the version-support and forced-upgrade policy for an illustrative app |
| 10.2 Upgrade testing | Database and preference migrations across versions, data left by old builds, upgrade-path matrices | Test a 3-version upgrade path with real old builds; find the migration bug |
| 10.3 Staged rollout as a test | Percentage rollouts, halt criteria from crash and ANR rates, in-app update prompts, rollback limits on mobile | Define halt criteria and the dashboard you would watch for 48 hours |
| 10.4 Platform-specific flows | Deep links and app links verification, push notification delivery, OTP autofill and SMS retrieval, in-app payments and UPI intent hand-offs (illustrative), back-navigation behaviour | Test a deep link cold, warm and when logged out; test one payment hand-off with a test account |

**Check your understanding:** Why is a mobile release riskier than a web release even with the same test suite? What must an upgrade test use that a fresh-install test does not? Which two numbers would stop your rollout?

### Chapter 11 · CI, cost and the device lab (week 13)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Pipelines for devices | Which layers run per commit (unit, Robolectric-style, 1 emulator smoke) and which nightly (full matrix, real devices); build artefacts and signing in CI | Design and implement the per-commit and nightly split (with [QAE304](../QAE304_testing_in_ci_cd_and_test_infrastructure/README.md)) |
| 11.2 Sharding and allocation | Sharding across devices and emulators, device allocation and queue time, retries that hide real instability | Shard a matrix run to under 15 minutes wall clock; report queue time separately |
| 11.3 Artefacts and triage | Video, logcat or device logs, traces, screenshots per step; triage routing by owner | Make every failure produce a reproducible artefact bundle |
| 11.4 Cost | Cloud device minutes, emulator compute, self-hosted farm maintenance; cost per run and per release | Produce the monthly cost model for your matrix and a cheaper variant with the risk it adds |

**Check your understanding:** Why is nightly the right place for the full matrix? Why count queue time as part of feedback time? Which row of your matrix has the worst cost-to-information ratio?

### Chapter 12 · AI on this problem (week 14)
| Lesson | What you learn | Practice |
|---|---|---|
| 12.1 Automatic exploration | Android Monkey, Firebase Robo tests and Robo scripts, crawler-based exploration; LLM-guided exploration and its cost; what oracles exploration can use (crashes, ANRs, console errors, accessibility violations) | Run Monkey and Robo on a provided app for one hour each; compare crashes found with a human exploratory session |
| 12.2 Visual AI | Machine-assisted visual diffing to suppress rendering noise (for example Applitools); what it reduces and what it hides | Compare a visual-AI tool with your Chapter 4 baselines on 20 planted layout defects |
| 12.3 Generation and healing on mobile | Playwright agents for the web side, codegen and record tools, self-healing locators (deeper in [QAE401](../../year_4/QAE401_ai_in_testing_generated_tests_self_healing/README.md)); why mobile hierarchies make healing riskier | Generate 10 web tests and 5 mobile flows with AI tools; review and score each against your checklist |
| 12.4 What stays human | Matrix choice, risk ordering, field-data interpretation, device purchasing decisions, oracle design | Write your team's rules for using these tools on the matrix |

**Check your understanding:** Why does automatic exploration find crashes but rarely logic bugs? Which defects does visual AI suppress that you wanted to see? What would convince you to let a healer edit a mobile locator?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Build the matrix from data | Matrix document |
| 2 | 2 | Lab 2 · Compatibility audit and a filed reproduction | — |
| 3 | 3 | Lab 3 · One suite, three engines, one cloud | **P1 due** |
| 4 | 4 | Lab 4 · Visual baselines, RTL and pseudo-localisation | — |
| 5 | 5 | App architectures and WebView flows | — |
| 6 | 6 | Lab 5 · Espresso and Compose tests | — |
| 7 | 6 | Lab 6 · Device matrix in CI with logcat | Mid-term (AI off) |
| 8 | 7 | Lab 7 · XCUITest and the device plan | — |
| 9 | 8 | Lab 8 · Appium across two platforms | **P2 due** |
| 10 | 9 | Lab 9 · Networks, offline and duplicate submits | — |
| 11 | 9 | Lab 10 · Process death, interruptions, permissions | — |
| 12 | 10 | Upgrade-path and rollout drill | Rollout policy |
| 13 | 11 | Device-lab pipeline and cost model | Cost model |
| 14 | 12 | AI exploration and visual AI measurement | **P3 due** |
| 15 | Review | P3 panel | Final exam (AI off): matrix design and defect triage |

## Working with AI in this course

- **Use AI for:** summarising compatibility tables and release notes into a candidate matrix that you then verify against caniuse and Baseline; drafting Appium, Espresso or XCUITest boilerplate; writing network-profile and device-capability configuration; generating pseudo-localised and RTL test data; explaining an unfamiliar logcat or crash trace; first-pass triage clustering of device-farm failures.
- **Do without AI (drills):** the matrix derivation and its risk justification; every cross-engine defect triage (you must read the trace and the spec yourself); the process-death and interruption test design; reading Android vitals and deciding whether to halt a rollout; the mid-term and the final.
- **Verify AI output by:** checking every claimed feature-support fact against caniuse, MDN or Baseline with a date; running generated tests on a deliberately broken build so they must fail; confirming that generated capabilities and device names exist in the tool and cloud versions you actually run; rejecting any generated locator that is an XPath chain; re-running new mobile tests 100 times before merge.
- **Where AI still fails here (show it):** your logs must record measured examples: invented device names and capabilities, support claims that were true two versions ago, emulator-only assumptions presented as device behaviour, suggestions to add sleeps for animation timing, and exploration tools that report hundreds of "issues" with no oracle behind them. Compare automatic exploration against one human session on the same app and report both counts and the unique finds of each.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (10) | 20% |
| P1, P2, P3 | 10%, 20%, 25% |
| Mid-term (AI off): matrix and compatibility reasoning | 5% |
| Final exam (AI off) + P3 panel | 20% |

**Mastery gate.** You pass when you can: (1) given an unfamiliar web and mobile product plus its analytics, deliver in one working day a justified device and browser matrix with its session coverage, and a cross-engine suite that runs green on three engines and on one real-device cloud with no flaky result over 100 runs; (2) with AI off, reproduce and triage 5 provided failures across engines and devices, correctly separating app defects from engine differences and test fragility, within 90 minutes; (3) file three reproducible mobile or cross-browser bug reports that a maintainer can act on without asking you a question, one of them found only under a hostile condition (network, process death, permission denial or upgrade path).

## Industry reality

Mobile and cross-browser work is where most consumer-facing quality engineering happens, and in India the Android-heavy, low-end-heavy user base makes it a specialism with real leverage (see the [market page](../../../../06_career_and_market_readiness/01_market_map/roles/QAE_software_quality_test_engineering.md)). Public practice and products to study: BrowserStack, built in India from 2011 and now advertising 3,500+ real devices and browsers; Google Play's published Android vitals thresholds, which make crash and ANR rates a contractual-feeling quality bar for every Android app; Firebase Test Lab's Robo tests as a shipped automatic-exploration product; the web-platform-tests project and the annual Interop effort, where browser vendors publish their own compatibility scores; and the open-source Appium, Playwright, Espresso and Detox projects with public issue trackers.

**Interview questions from this course**

1. *You have ₹50,000 a year and 12 devices' worth of cloud time. How do you choose the matrix?* Strong answer: usage analytics for session coverage, risk for must-have rows (payments, login, accessibility), pairwise reduction with constraints, a cheap emulator layer per commit plus a nightly real-device layer, an explicit statement of what is not covered, and a review cadence as usage shifts.
2. *A test passes in Playwright's WebKit and fails on a real iPhone. What now?* Strong answer: understand that the WebKit build is not Safari on iOS; reproduce on a real device or cloud session; collect the artefacts; isolate whether it is engine version, OS integration, touch behaviour, memory or network; file a minimal reproduction; adjust the matrix so the gap is covered.
3. *How do you test an app that must work offline?* Strong answer: queued writes and sync, conflict resolution, duplicate submission on reconnect with idempotency checks at the server, process death during a queued write, storage limits, stale cache and forced refresh, and clock changes.
4. *What is an ANR, and how would you stop one reaching users?* Strong answer: a blocked main thread for too long; main-thread work audits, strict-mode and lint checks, instrumented start-up and jank benchmarks with budgets in CI, pre-launch reports, staged rollout with halt criteria on the ANR rate, and field monitoring.
5. *Automatic exploration found 300 issues overnight. What do you do?* Strong answer: ask what the oracle was; deduplicate by signature; keep crashes, ANRs, console errors and accessibility violations; discard the rest; compare against a human exploratory session; convert the real finds into deterministic regression tests.

## Resources (free first)

- **Web compatibility:** [MDN](https://developer.mozilla.org/) ; [caniuse](https://caniuse.com/) ; [Baseline](https://web.dev/baseline) ; [web-platform-tests](https://web-platform-tests.org/) and [wpt.fyi](https://wpt.fyi/) ; [Chrome UX Report](https://developer.chrome.com/docs/crux) ; [StatCounter](https://gs.statcounter.com/) ; [WCAG 2.2](https://www.w3.org/TR/WCAG22/) for reflow and text-spacing requirements.
- **Cross-browser automation:** [Playwright](https://playwright.dev/) ([emulation](https://playwright.dev/docs/emulation), [projects](https://playwright.dev/docs/test-projects), [visual comparisons](https://playwright.dev/docs/test-snapshots)) ; [Selenium](https://www.selenium.dev/documentation/) and [WebDriver BiDi](https://www.w3.org/TR/webdriver-bidi/) ; [BrowserStack docs](https://www.browserstack.com/docs) ; [Device Farmer (STF)](https://github.com/DeviceFarmer/stf).
- **Android:** [Testing fundamentals](https://developer.android.com/training/testing) ; [Espresso](https://developer.android.com/training/testing/espresso) ; [UI Automator](https://developer.android.com/training/testing/other-components/ui-automator) ; [Compose testing](https://developer.android.com/develop/ui/compose/testing) ; [Robolectric](https://robolectric.org/) ; [Gradle managed devices](https://developer.android.com/studio/test/gradle-managed-devices) ; [Firebase Test Lab](https://firebase.google.com/docs/test-lab) ; [Android vitals](https://developer.android.com/topic/performance/vitals) ; [Macrobenchmark](https://developer.android.com/topic/performance/benchmarking/macrobenchmark-overview) ; [Android (Go edition)](https://www.android.com/versions/go-edition/).
- **iOS:** [XCTest](https://developer.apple.com/documentation/xctest) ; [Testing in Xcode](https://developer.apple.com/documentation/xcode/testing) ; [TestFlight](https://developer.apple.com/testflight/).
- **Cross-platform mobile:** [Appium](https://appium.io/docs/en/latest/) and [Appium Inspector](https://github.com/appium/appium-inspector) ; [Maestro](https://github.com/mobile-dev-inc/Maestro) ; [Detox](https://wix.github.io/Detox/).
- **Practice targets:** any open-source Android app with tests (for example [Now in Android](https://github.com/android/nowinandroid)) ; [RealWorld](https://docs.realworld.show/) for the web side ; a PWA you build in [FND114](../../../../01_year_1_foundations/semester_2/FND114_web_foundations_http_html_css_and_javascript/README.md).
- **Paid, optional:** device-cloud paid tiers once your matrix outgrows free minutes; a single cheap low-end Android device bought second-hand is often better value than any of them.

## Sources

All checked October 2026.

- StatCounter, mobile operating-system market share, India, Sep 2026 (Android 93.89%) — https://gs.statcounter.com/os-market-share/mobile/india
- BrowserStack company page (3,500+ real devices and browsers; 50,000+ customers) — https://www.browserstack.com/company
- Android vitals, including Google Play's bad-behaviour thresholds for user-perceived crash rate and ANR rate (check the page for current values) — https://developer.android.com/topic/performance/vitals
- Firebase Test Lab, Robo test documentation — https://firebase.google.com/docs/test-lab/android/robo-ux-test
- Playwright documentation on browser builds, emulation and snapshots — https://playwright.dev/docs/browsers , https://playwright.dev/docs/emulation , https://playwright.dev/docs/test-snapshots
- W3C, WebDriver BiDi, Working Draft — https://www.w3.org/TR/webdriver-bidi/
- Baseline (web feature availability) — https://web.dev/baseline ; web-platform-tests dashboard — https://wpt.fyi/
- WCAG 2.2 (reflow at 400% zoom, text spacing) — https://www.w3.org/TR/WCAG22/
- Appium 2 documentation (drivers, plugins, W3C protocol) — https://appium.io/docs/en/latest/

Cited without a URL because the exact stable link could not be confirmed at the time of writing: Apple's permitting of alternative browser engines in the European Union with iOS 17.4 (March 2024) under the EU Digital Markets Act — check Apple's current developer documentation on alternative browser engines for the policy as it stands; and Google Play Console's pre-launch report documentation.

_Last reviewed: 2026-10_
