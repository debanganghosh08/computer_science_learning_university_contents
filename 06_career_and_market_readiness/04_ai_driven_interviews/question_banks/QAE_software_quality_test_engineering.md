# QAE · Software Quality and Test Engineering: interview question bank

| Role and market | Levels | Practise with | Score with |
|---|---|---|---|
| [QAE role page](../../01_market_map/roles/QAE_software_quality_test_engineering.md) · [Software Quality and Test Engineering major](../../../03_majors/software_quality_test_engineering/README.md) | NG → Mid → Sr | [Mock kit 4.1](../how_to_run_a_mock_with_any_llm.md#41-coding-ai-off-45-minutes) · [Mock kit 4.2](../how_to_run_a_mock_with_any_llm.md#42-ai-assisted-coding-60-minutes) · [Mock kit 4.3](../how_to_run_a_mock_with_any_llm.md#43-system-design-60-minutes) | [Rubrics](../rubrics.md), especially sections 4, 6 and 8 |

Quality engineering interviews test whether you can produce *evidence* that software works, and say how much risk remains when it ships. The strongest signal in the room is almost always the same: asked "how would you test this?", do you give named techniques, a risk order and an oracle — or a list of cases you happened to think of? These are software engineering loops: SDET, automation and AI-evaluation roles expect code at a developer's standard, and the AI-era round ("here are generated tests, what do they miss?") now appears in most of them.

## 1. The typical loop

| Round | Duration | What it tests | AI policy you may meet | Mock brief |
|---|---|---|---|---|
| Testing fundamentals | 45 min | "How would you test this login page, lift, payment API or chatbot?" Named techniques, risk ordering, oracles | AI-off | Kit 4.1 with a test-design QUESTION |
| Coding for automation | 45–60 min | Write tests for an API or a function; a DSA problem at some product companies | AI-off, or AI-on where allowed | Kit 4.1 or 4.2 |
| Framework design | 45–60 min | Layers, test data, selectors, parallel runs, reporting, flakiness policy | AI-off | Kit 4.3, framework framing |
| Debugging | 45 min | A flaky test, a failing pipeline, a p99 regression | AI-off | Kit 4.9 |
| Specialism round | 45–60 min | Performance, mobile and cross-browser, security and accessibility, or AI evaluation, by role | Varies | Kit 4.3 or 4.5 |
| AI-era round (growing) | 30–60 min | Review AI-generated tests and find what they miss; design an eval for an LLM feature | AI-on | Kit 4.2 (review variant) |
| Behavioural | 45 min | A bug you caught late, a release you blocked, a metric you changed | AI-off | Kit 4.11, 4.12 |

**Level differences.** NG: test design with named techniques, clear bug reports, automation code that runs. Mid: framework design, flakiness, performance or mobile depth, and at least one evaluation story; the framework and debugging rounds decide the level. Sr: strategy and risk for a whole product, test infrastructure economics, AI-evaluation design, and metrics a leadership team acts on.

**Certifications** (ISTQB Foundation and its specialist levels, IAAP for accessibility) are filters at services companies and rarely decisive at product companies; the [major's section 7](../../../03_majors/software_quality_test_engineering/README.md#7-certifications-optional-never-required) gives honest notes, and the ISTQB syllabi are free to read as reading lists.

## 2. How to use this bank

Answer aloud with a timer, then open the guide. For every "how would you test X" question, structure the answer the same way: clarify the requirement, state the risks in order, name the techniques, say what the oracle is, and say what you would *not* test and why. Run any question as a mock by adding `QUESTION: <text>` to the matching brief in the [mock kit](../how_to_run_a_mock_with_any_llm.md). Tags show the lowest level at which a question is common.

## 3. Questions

### Test design and oracles

**Q1 · NG · "How would you test this login page?"**

<details><summary>Answer guide</summary>

- **Testing:** whether you have a method or a list; the most-asked question in the field.
- **Strong answer:** ask first — new build or change, who the users are, which authentication methods, is there a rate limit, what is the compliance context — then structure. Functional, by technique: equivalence partitions and boundaries per field (length limits, allowed characters, Unicode, leading and trailing spaces, email forms); a decision table for combinations of valid and invalid username, password, remembered device and second factor; state transitions for locked, expired-password, must-reset and forgotten-password flows. Then the risks that matter more than the happy path: lockout and its reset; session handling (does logout invalidate the token server-side, what happens to other sessions on password change); reset tokens single-use and expiring; error messages that do not reveal whether an account exists; timing and rate limiting; auditing. Then cross-cutting work: accessibility (keyboard only, screen reader, label association, error announcement), browser and device matrix, localisation and input methods, network interruption mid-submit, back-button and double-submit. Name the oracles (requirement, standard, previous release) and say where you would automate versus explore, in risk order.
- **Common mistakes:** a long list of input cases with nothing about sessions, resets or accessibility; no clarifying questions.
- **Follow-ups:** you have 45 minutes and the release is tonight. What do you actually run?
</details>

**Q2 · NG · A field accepts a loan amount from ₹5,000 to ₹10,00,000 in multiples of 1,000. Derive the cases.**

<details><summary>Answer guide</summary>

- **Testing:** the two techniques every interviewer expects by name.
- **Strong answer:** equivalence partitions: below minimum, valid, above maximum; valid multiple, non-multiple; plus the non-numeric classes (empty, letters, symbols, negative, decimal). Boundary values at each edge, stated: 4,999 / 5,000 / 5,001 and 9,99,999 / 10,00,000 / 10,00,001, including the inclusive bounds themselves, where off-by-one bugs live. Then the cases that come from how the value is *represented*, which is what distinguishes a strong answer: formatting with separators (`10,00,000`, `1000000`), decimals, currency symbols, locale-specific grouping (Indian lakh grouping differs from thousands grouping), scientific notation, numbers that overflow the backing type, Unicode digits, whitespace. Check both layers — client-side validation and the API directly, because the API is what a mobile client or an attacker calls. State the oracle (the written rule) and confirm the error message and recovery, not only the rejection.
- **Common mistakes:** testing the range but not the representation; testing only through the UI.
- **Follow-ups:** the API accepts 4,999 while the UI rejects it. Which is the bug?
</details>

**Q3 · Mid · Design the tests for a refund workflow: requested → approved or rejected → processed → settled, with cancel possible before processing.**

<details><summary>Answer guide</summary>

- **Testing:** state-transition and decision-table design on a stateful flow.
- **Strong answer:** draw the state machine, then cover it deliberately: every valid transition once, then pairs of transitions for the paths that matter, and — the part people skip — every *invalid* transition, because the real bugs are approving an already-processed refund, cancelling after settlement, or double-processing on a retry. Add a decision table for the approval rules (amount thresholds, agent role, reason, time since purchase) and derive cases from its distinct rule combinations rather than guessing. Then the systemic risks: idempotency, since a retried request must not refund twice; concurrency, where two agents act at once and the second must fail cleanly; partial failure, where the provider times out and the real state is unknown, needing reconciliation rather than a guess; money arithmetic (currency, rounding, minor units, never floating point); the audit trail; notifications. Say the oracles: the written policy, the ledger balancing, the provider's own record. Automate all transitions including invalid ones at API level, and one path through the UI.
- **Common mistakes:** only the happy path through each state; ignoring retries and concurrency.
- **Follow-ups:** the provider returns a timeout and the refund actually succeeded. How do you test that path?
</details>

**Q4 · Mid · What is a test oracle, and what do you do when you do not have one?**

<details><summary>Answer guide</summary>

- **Testing:** the concept that separates test engineers from test writers, and the reason the role survives AI-generated tests.
- **Strong answer:** an oracle is how you decide whether observed behaviour is correct. Kinds, strongest first: a specification or standard; a reference implementation or the previous version (back-to-back comparison); an invariant or property that must always hold (a ledger that balances, a sort that is a permutation of its input, an encode-decode round trip); a consistency relation between outputs (a total equal to the sum of its parts, the same query through two interfaces); statistical expectations; and human judgement with a written rubric. When no oracle exists you *build* one of the weaker kinds deliberately rather than asserting whatever the code currently returns — a test written from the implementation's current output tests only that nobody changed it. Techniques: property-based testing over generated inputs ([Hypothesis](https://hypothesis.readthedocs.io/)), metamorphic relations (adding an item must not decrease the total), differential testing against another implementation, and rubric-based grading for subjective outputs (Q23). The point to land: when AI writes both the code and the tests, the tests inherit the code's blind spots, so deciding what "correct" means must stay with a person.
- **Common mistakes:** "the expected value is what it returns now"; treating a passing suite as evidence of correctness.
- **Follow-ups:** you are testing a recommendation feed with no right answer. What is your oracle?
</details>

**Q5 · Mid · Three days to test a release with 40 merged changes. Write the strategy.**

<details><summary>Answer guide</summary>

- **Testing:** risk-based prioritisation, the senior half of test design.
- **Strong answer:** do not test evenly. Rank the changes by impact times likelihood: impact from what the code touches (money, authentication, data integrity, anything customer-visible at scale, anything regulated), likelihood from the change's signals (diff size, how new the area is to the author, historical defect density, complexity, whether it has unit tests). Then allocate: deep scripted plus exploratory testing on the top band; automated regression plus a short exploratory session on the middle; automated checks only on the low band, with cosmetic items explicitly deferred. In parallel run the cross-cutting checks that catch integration faults no change owner will catch alone (end-to-end money path, login and session, top three journeys, performance smoke, accessibility on changed screens, dependency and security scans). Charter exploratory sessions with a target and a time limit and record coverage. The deliverable is a written risk statement: what was tested, what was not, the residual risk, and your recommendation — the shipping decision belongs to the release owner. Fix the input for next time: change-level risk data should come from the pipeline, not your memory.
- **Common mistakes:** attempting full regression and running out of time; a sign-off with no statement of what was not covered.
- **Follow-ups:** the highest-risk change is the one the business most wants. What do you say?
</details>

**Q6 · NG · What makes a bug report that actually gets fixed?**

<details><summary>Answer guide</summary>

- **Testing:** the craft skill interviewers can judge instantly.
- **Strong answer:** a title stating the problem, not the screen ("Refund of ₹0 is accepted and settles" beats "Issue in refund page"); exact environment (build or commit, platform, device, browser version, account and role, data used); numbered steps from a known starting state, minimised to the shortest reproduction; expected versus actual with the oracle cited, so it is not an opinion; evidence (screenshot, video, network log, server log excerpt with a correlation identifier, the failing request and response); frequency and conditions (always, 1 in 10, only on a slow network); severity and user impact, separate from priority, which is the team's call; and any workaround. Then what gets it fixed faster: whether it is a regression and the last known good build, and a link to the failing automated test if one exists — a suggested area only with evidence, never a guess dressed as a diagnosis. If it is not reproducible, report it anyway, say so explicitly, and add the logging or telemetry that would catch it next time.
- **Common mistakes:** "doesn't work" with a screenshot; severity inflated to get attention; diagnosing instead of reporting.
- **Follow-ups:** a developer closes it as "works on my machine". What is your next move?
</details>

### Automation engineering

**Q7 · NG · What belongs at each level of the test pyramid, and what is wrong with treating the pyramid as a rule?**

<details><summary>Answer guide</summary>

- **Testing:** whether you reason about cost and confidence or recite a shape.
- **Strong answer:** the real variables are execution cost, failure-diagnosis cost, and the confidence a passing test buys. Unit tests: pure logic, branches, boundaries, error paths — milliseconds, precise diagnosis, no confidence about integration. Integration and component tests: a module with its real dependency (a database in a container, an HTTP layer with a stubbed downstream) — seconds, and where most real defects surface. Contract tests: that two services still agree without deploying both (Q10). End-to-end: a few critical journeys through the real stack — slow and fragile, but the only tests that catch configuration, wiring and environment faults. The criticism of the shape is legitimate: for a system whose complexity lies in integration rather than algorithms, the honest distribution is wider in the middle, and a thousand unit tests over mocks can pass while the product is broken. The useful rule is to push each test to the cheapest level that can actually detect the fault you care about, and keep end-to-end small, stable and about journeys. Add what the pyramid omits: static analysis and types, property-based tests, performance and accessibility checks, and production verification (canaries, synthetic monitoring).
- **Common mistakes:** quoting percentages as a target; mocking the dependency whose behaviour is the thing under test.
- **Follow-ups:** your end-to-end suite is the only thing that catches real bugs. What does that tell you?
</details>

**Q8 · Mid · Design the automation framework for a web and API product with four teams. What are the layers?**

<details><summary>Answer guide</summary>

- **Testing:** the framework-design round, which decides most mid-level offers.
- **Strong answer:** separate concerns and say why each layer exists: a test layer that reads as business intent, with one assertion focus per test and no selectors or HTTP in it; a domain or action layer (page objects, screen flows, API clients) owning selectors and endpoints, so a UI change touches one file; a fixture and data layer that creates what a test needs through APIs or factories and tears it down, so tests are independent and parallel-safe; a configuration layer for environments, credentials from a secret store, and feature flags; and reporting with traces, screenshots and videos on failure, published where developers already look. Then the decisions interviewers probe: selector strategy (user-facing roles, labels and explicit test identifiers, never generated class names or positional XPath); waiting (web-first assertions with retry, never fixed sleeps); isolation (fresh browser context, unique data per test, no shared mutable account); parallelism and sharding; retry policy (at most one retry, recorded as flaky, never used to hide failure); ownership (teams own tests, a platform group owns the framework); and run tiers — a fast smoke set per pull request, the full suite nightly or pre-release. The framework is production code: reviewed, typed, linted and tested.
- **Common mistakes:** a single layer with selectors and sleeps inline; a shared staging account every test mutates.
- **Follow-ups:** two teams want different conventions. How do you decide?
</details>

**Q9 · Mid · You may no longer copy production data into test environments. How do you get realistic test data?**

<details><summary>Answer guide</summary>

- **Testing:** test data as engineering, now with a legal driver.
- **Strong answer:** the constraint is real — India's DPDP Rules notified in November 2025 make copying real personal data into test environments a legal risk ([PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014)), and GDPR says the same. Options in order of preference: create data through the product's own APIs with factories, so each test builds exactly the state it needs (fastest, isolated, parallel-safe, and it exercises the creation path); generate synthetic data preserving the *shape* that matters — distributions, cardinality, relationships, and the long tail of odd names, scripts and formats — rather than uniform fake records; subset and anonymise production data where you genuinely need its messiness, with irreversible transformations applied consistently across tables so referential integrity survives, plus a documented risk assessment, since weak pseudonymisation is still personal data. Keep a small curated set of golden records for known-hard cases, in version control. Then the operational part: seeded repeatable data per run, cleanup, and a retention policy for lower environments. Context: synthetic test data use rose from 14% to 25% between 2024 and 2025, and 60% of organisations reported struggling with secure, scalable test data ([Capgemini](https://www.capgemini.com/insights/research-library/world-quality-report-2025-26/)).
- **Common mistakes:** a shared hand-maintained test database everyone breaks; "anonymising" by replacing names only.
- **Follow-ups:** a defect only reproduces with real production data. What do you do?
</details>

**Q10 · Mid · Why contract testing, and where does it fit against end-to-end tests?**

<details><summary>Answer guide</summary>

- **Testing:** testing distributed systems without a full environment.
- **Strong answer:** it detects an incompatible change between a consumer and a provider without deploying every service together. The consumer declares what it needs (requests it makes, fields it depends on, their types and meanings) as a contract; the provider verifies in its own pipeline that it still satisfies every consumer's contract ([Pact](https://docs.pact.io/) is the common implementation, with a broker holding contracts and gating deploys). The pay-off: the provider learns in seconds, in its own build, that it is about to break a consumer, instead of hours later in a shared environment; and the consumer's tests can run against a stub generated from the verified contract. It does not replace end-to-end tests: contracts verify pairwise message compatibility, not that a journey works, nor configuration, wiring, inter-service authentication, or data flowing through five hops — so keep a few journeys for that. The organisational condition matters and interviewers probe it: this only works if provider teams run the verification and treat a broken contract as a blocker.
- **Common mistakes:** describing a schema check as a contract test; expecting it to replace integration testing.
- **Follow-ups:** a provider needs to make a breaking change. What does the process look like?
</details>

**Q11 · Mid · A test fails about 1 run in 30. Diagnose it, and tell me your flakiness policy.**

<details><summary>Answer guide</summary>

- **Testing:** the debugging round, and the judgement that keeps a suite trustworthy.
- **Strong answer:** diagnose with data, not reruns: collect the history (one test, one shard, one time of day, one browser, since which commit), and capture evidence automatically on failure (trace, video, screenshot, console and network logs, server logs with a correlation identifier) so you are not trying to reproduce. Usual causes in order: waiting on a condition that is not the real one (fixed sleeps, asserting before data arrives); shared mutable state including a shared account or an unreset database; test order and parallelism interactions; time and timezone (midnight, month ends, daylight saving); animation and focus races; genuinely non-deterministic product behaviour such as an unordered API response or an eventual-consistency read, which is a real bug the test is correctly catching; and infrastructure (runner resource exhaustion, a third-party network call). Policy: quarantine fast, within an agreed time, so it stops training the team to ignore red — but with an owner, a ticket and a deadline, and a cap on the quarantine list that forces work; retry at most once and record it as a flake metric, never silently; track flaky rate per suite with a target; delete tests that are neither fixed nor valuable. An unreliable suite is worse than no suite, because the team stops reading it, which is why large engineering organisations treat flakiness as a dedicated problem ([Google Testing Blog](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html)).
- **Common mistakes:** adding `retries: 3` and moving on; adding a longer sleep.
- **Follow-ups:** the flake is caused by eventual consistency in the product. Whose bug is it?
</details>

### Pipelines and test infrastructure

**Q12 · Mid · The suite takes 90 minutes and blocks every merge. Get it to 10 without deleting coverage.**

<details><summary>Answer guide</summary>

- **Testing:** test infrastructure economics.
- **Strong answer:** measure first: per-test duration, the distribution (a few tests usually dominate), setup versus execution time, and queue time, which is often most of the wall clock. Then act by return. Tier the runs: a fast high-value smoke set blocks the merge, the full suite runs post-merge, nightly or pre-release with a clear policy for what a failure triggers. Parallelise and shard across runners with balanced shards based on recorded timings, and make tests independent enough to allow it (Q8). Remove shared-environment waits: run dependencies in containers beside the test, stub third parties, seed data through APIs rather than the UI. Move tests down the levels: a journey covered by twelve end-to-end tests usually needs two, the rest as component or contract tests. Cut setup cost: reuse an authenticated session from stored state instead of logging in through the UI, and cache dependencies and builds. Then, carefully, test selection based on changed code and its dependency graph — powerful, but it can skip the test that would have caught the fault, so keep the full suite on a schedule. Report the result as time-to-feedback and merge throughput, not suite duration.
- **Common mistakes:** disabling slow tests; parallelising tests that share a database row.
- **Follow-ups:** after sharding, two shards fail intermittently and the others never do. What does that suggest?
</details>

**Q13 · Mid · How do you decide what runs on every pull request versus nightly, and what is the risk?**

<details><summary>Answer guide</summary>

- **Testing:** release-risk reasoning applied to the pipeline.
- **Strong answer:** the pull-request set is everything fast and deterministic that detects a fault the author introduced: static analysis and types, unit tests, component and contract tests, a smoke set of critical journeys, a security and dependency check, and accessibility checks on changed pages. Nightly or pre-release: the full end-to-end matrix, cross-browser and real-device runs, performance and soak, long migrations, and anything needing scarce resources. The risk of deferral is specific: a defect merged in the morning is found at night, with ten commits on top of it, so bisecting and reverting is expensive — which is why the deferred set needs an owner, an alert that reaches a person rather than a channel, and an agreed response time. With test selection the risk is sharper: a dependency graph that misses a dynamic or configuration-level link skips exactly the test that mattered, so keep an unselected full run on a schedule, measure escaped defects a skipped test would have caught, and never use selection for release gating. Add the release-side controls that make deferral acceptable: feature flags, canary deployment with automatic rollback, and production synthetic monitoring.
- **Common mistakes:** everything on every pull request, so people bypass the pipeline; nightly failures nobody owns.
- **Follow-ups:** nightly has been red for a week and the team has stopped looking. What do you do on Monday?
</details>

### Performance

**Q14 · Mid · A ticketing site expects a sale opening at 10:00 with most demand in the first three minutes. Design the load test.**

<details><summary>Answer guide</summary>

- **Testing:** workload modelling, which separates performance engineers from script runners.
- **Strong answer:** model the workload before writing a script: the arrival pattern (a spike, modelled as arrivals per second rather than a fixed number of virtual users, because closed-loop user models hide queueing collapse), the mix of operations with realistic ratios (far more browsing and seat-map reads than purchases, plus the retry behaviour of impatient users and the mobile app), think times, cache-hit ratios, payload sizes, and the data distribution — everyone wants the same event, so the test must contend on the same rows, not on 10,000 distinct ones. Define pass criteria before running: p95 and p99 latency per operation, error rate and throughput at those latencies; the meaningful result is the throughput at which latency breaches the objective, not "we handled N users". Then the test design: an environment of known relation to production with production-sized data, because query plans change with data size; ramp to find the knee; spike to the expected peak and beyond; soak for leak detection (Q16); and a test of the failure behaviour, since what users see when capacity is exceeded (a queue, a clear message, or a cascade) is part of the result. Instrument both sides — client-side percentiles from the load tool ([k6](https://grafana.com/docs/k6/latest/), JMeter or Gatling) and server-side metrics, traces and database statistics — so a bottleneck can be attributed. Report the capacity answer the business asked for.
- **Common mistakes:** a fixed number of virtual users with no arrival model; averages instead of percentiles; distinct data per user, so no contention.
- **Follow-ups:** the bottleneck is one database row's lock. How do you demonstrate that, and what do you recommend?
</details>

**Q15 · Mid · p50 is 80 ms, p99 is 4 seconds. What does that mean, and what do you measure next?**

<details><summary>Answer guide</summary>

- **Testing:** reading latency distributions, a standard mid-level question.
- **Strong answer:** the median says the common path is fine; the tail says 1 in 100 requests is terrible, and since a page view makes several requests, far more than 1% of *users* see it. Tail latency usually comes from something occasional rather than something slow on average: queueing at a saturated resource (so look at utilisation and queue depth, not just latency), garbage collection or runtime pauses, a cache-miss path hitting a slow query, lock contention, connection-pool exhaustion, a slow dependency with a retry, an unindexed query that fires only for large accounts, noisy neighbours, network retransmission. Measure next: percentiles per endpoint and per dependency rather than globally; distributed traces for the slow requests specifically, comparing a fast and a slow trace of the same operation; histograms rather than averages, and never an average of percentiles across instances; correlate slow requests with a dimension (account size, region, instance, time, cold start); and check whether the measurement itself excludes queueing before the server (coordinated omission in the load tool, client-side timing). Ask the product question too: what is the objective for this operation, and is the tail a correctness problem — a timeout causing a double submission — rather than only a speed one.
- **Common mistakes:** optimising the average; concluding from one trace; ignoring that the load generator may be the bottleneck.
- **Follow-ups:** the p99 is caused by one customer with 50,000 records. What do you recommend?
</details>

**Q16 · Mid · A 12-hour soak test shows memory growing steadily and throughput declining. Next steps.**

<details><summary>Answer guide</summary>

- **Testing:** diagnosing degradation over time.
- **Strong answer:** confirm it is a leak and not a configured cache filling to its limit or an allocator holding freed memory: run longer, plot against a known ceiling, check whether it plateaus. Then localise: which process, and is it heap, native memory, file descriptors, threads or connections — each has a different cause and instrument. Capture evidence while degraded rather than after a restart: heap snapshots at two points with a comparison of what grew, allocation profiles, descriptor and connection counts, and thread dumps if latency rises with contention. Typical causes: an unbounded collection or cache with no eviction, listeners or subscriptions never removed, connections or statements not closed, a growing queue because consumption lags production (a capacity problem wearing a leak's clothes), log or temporary files, fragmentation. Correlate with the declining throughput: is the slowdown caused by memory pressure (garbage-collection time rising), or are both symptoms of a third thing such as a growing unindexed table. Then make it testable in CI: a shorter soak with a memory-growth assertion, a leak check on the identified path, and production alerting on the same metric, since the real proof is a flat line over a week in production.
- **Common mistakes:** restarting and calling it fixed; concluding "memory leak" without identifying which memory.
- **Follow-ups:** it only leaks when a particular feature flag is on. How does that change your investigation?
</details>

### Mobile and cross-browser

**Q17 · Mid · Choose the device and browser matrix for an India-first consumer Android app. Justify every entry.**

<details><summary>Answer guide</summary>

- **Testing:** evidence-based coverage instead of a device wish list.
- **Strong answer:** build it from data: your own analytics (device model, OS version, screen size, network type, app version), the market (Android held 93.89% of India's mobile OS share in September 2026, [StatCounter](https://gs.statcounter.com/os-market-share/mobile/india)), and risk — a device that is 2% of users but 30% of crashes earns a slot. Pick on axes rather than models: OS versions covering your minimum, the modal version and the newest; a low-end device with little RAM and a weak processor, because that is where jank, out-of-memory kills and slow cold starts appear and where a large share of Indian users are; one or two high-volume mid-range models; a large and a small screen, plus a cutout and a foldable if relevant; and manufacturer skins known to differ in background-process and notification behaviour. For web, cover the three engines (Chromium, Gecko, WebKit) rather than browser brands, plus in-app webviews, which behave differently and are where social-media traffic lands. Then the split: emulators and simulators in CI for breadth, real devices for what emulators cannot tell you — performance, camera, sensors, battery, push notifications, biometrics, interrupted installs, bad networks (Q18) — via a cloud device farm plus a small local rack for debugging. State a review cadence, because the matrix goes stale every quarter, and state what you deliberately do not cover.
- **Common mistakes:** the latest flagship plus an emulator; listing browsers rather than engines; no low-end device.
- **Follow-ups:** your analytics come only from users who could install the app. What is the blind spot?
</details>

**Q18 · Mid · How do you test behaviour on a bad network?**

<details><summary>Answer guide</summary>

- **Testing:** the condition most of a real user base is in.
- **Strong answer:** define the profiles rather than saying "slow 3G": bandwidth, latency, jitter, packet loss, and the two cases scripts usually miss — a connection that is present but non-functional (captive portal, DNS failure, transparent proxy) and a connection that drops mid-request. Apply them reproducibly: network shaping on the device or emulator, a proxy that can delay, throttle, drop or fault specific requests, and airplane-mode toggling for transitions. Test the behaviours that matter, which are design questions as much as test cases: does the app show cached content and a clear state rather than a blank screen; are timeouts set at all and sensible; does a retry use backoff and jitter rather than hammering; are writes idempotent so a retried payment does not double-charge; is there a queued-offline-and-sync path, and does it survive the app being killed; what happens when the connection returns mid-operation; and is the user told the truth about what succeeded. Include payload and image weight on a metered connection, partial rendering, and a cold start on a weak device with a slow network — the realistic first experience. Then verify with real-user monitoring, because your worst synthetic profile is usually optimistic.
- **Common mistakes:** testing only "offline" and "online"; no test for a retried write.
- **Follow-ups:** a user reports being charged twice after a timeout. Which test was missing?
</details>

### Security and accessibility

**Q19 · Mid · Which security testing belongs in a product team's own pipeline, and which does not?**

<details><summary>Answer guide</summary>

- **Testing:** the boundary of a quality engineer's security role, defensively framed.
- **Strong answer:** in the team's pipeline, because it is fast, low-noise and about their own code: dependency and container scanning with a policy (block on known-exploited vulnerabilities, report the rest), blocking secret scanning, static analysis limited to a high-signal rule set, infrastructure-as-code policy checks, and automated tests for the team's *own* security requirements — the most valuable and most neglected item: authorisation tests per endpoint (can role A read role B's object), session invalidation on logout and password change, rate limiting, and input validation at the API, generated from the route table so a new endpoint fails the build until covered. A baseline dynamic scan of the team's own running application in a test environment is reasonable ([OWASP ZAP](https://www.zaproxy.org/)), with findings triaged by someone who understands them. What does not belong to the team: authorised penetration testing, red-team work, and anything touching systems or data outside their scope — specialist, scoped, authorised work (see [OFF](OFF_ethical_hacking_offensive_security.md)); running scanners against third-party systems without written permission is not acceptable. Frame coverage with [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) so "did we test security" becomes a list of verifiable requirements. Be honest about the limit: scanners do not find authorisation and business-logic flaws, which is why the team's own tests matter.
- **Common mistakes:** equating a clean scanner report with security; pointing a scanner at a partner's environment.
- **Follow-ups:** the scanner reports 400 findings. What do you do first?
</details>

**Q20 · Mid · Audit a web application against WCAG 2.2 level AA. Method, tools and limits.**

<details><summary>Answer guide</summary>

- **Testing:** accessibility as a measurable discipline, increasingly required by regulation.
- **Strong answer:** scope first: which pages and flows (critical journeys plus one of each template), the conformance target, and which assistive technologies and browsers you will claim support for ([W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/)). Then combine three methods, because none suffices alone: automated checks in CI on changed pages (axe-core or equivalent), which catch the mechanical subset — missing labels and alternative text, contrast, invalid ARIA, heading order; manual keyboard-only traversal of every flow, which finds focus order, focus visibility, keyboard traps, skip links, dialogue focus management and the 2.2 additions such as dragging alternatives and target size; and screen-reader passes (NVDA or JAWS, VoiceOver, TalkBack) plus zoom to 400%, reflow at narrow widths, and reduced-motion and high-contrast settings. Report per success criterion with evidence and a severity based on user impact rather than tool severity, with a remediation owner and a retest plan. State the limits plainly: automated tools detect a minority of criteria and cannot judge whether alternative text is *meaningful*, so a green scan is not conformance. Add the gates that prevent regression, and note the Indian driver: SEBI's 2025 circular requires accessibility audits of regulated entities' digital platforms and refers to certified auditors ([Deque summary](https://www.deque.com/blog/sebi-sets-a-new-standard-for-digital-accessibility-in-finance-in-india/)).
- **Common mistakes:** running axe and declaring AA conformance; testing with a screen reader you have never learned to use.
- **Follow-ups:** a third-party component fails AA. What are your options?
</details>

### AI in testing

**Q21 · Mid · A tool generates 400 tests for an untested module. How do you decide which to keep?**

<details><summary>Answer guide</summary>

- **Testing:** the central judgement question of this role in 2026.
- **Strong answer:** apply filters rather than opinions, keeping only what passes all of them: it builds; it passes reliably when run repeatedly (a test that passes 9 times in 10 is a liability); it adds coverage not already covered; and — the filter that matters most — it *detects a fault*, established with mutation testing: plant faults and keep the tests that catch them, so you measure fault detection rather than line coverage. This is the published industrial recipe: Meta's TestGen-LLM kept only tests that built, passed repeatedly and increased coverage, reporting that 75% of generated tests built, 57% passed reliably, 25% increased coverage, and engineers accepted 73% of its recommendations ([Alshahwan et al., FSE 2024](https://arxiv.org/abs/2402.09171)); its successor generated mutants first and then tests that catch them, with 73% of 571 privacy-hardening tests accepted ([Foster et al., 2025](https://arxiv.org/abs/2501.12862)). Then human review for what no filter catches: tests asserting current behaviour rather than the requirement (Q4), duplicates with different names, tests coupled to implementation detail so they break on every refactor, and missing cases — generated suites cluster on easy paths and miss the boundary, error and concurrency cases that matter. Finally, own what you keep: it becomes your team's maintenance burden, so "would I write this test" has to be answered yes.
- **Common mistakes:** merging on coverage percentage; keeping tests that pin a bug in place as expected behaviour.
- **Follow-ups:** coverage goes from 20% to 80% and the mutation score barely moves. What is happening?
</details>

**Q22 · Mid · A vendor offers self-healing locators. How would you measure whether they help?**

<details><summary>Answer guide</summary>

- **Testing:** evaluating an AI tool rather than adopting it.
- **Strong answer:** name the benefit and the hazard precisely. The benefit is fewer failures caused by a changed attribute when user-visible behaviour is unchanged. The hazard is a *false heal*: the tool rebinds to a different element, the test passes, and the product is broken — worse than a red build, because it destroys the suite's value as evidence. So measure both: count healing events over a period, have a human classify each as a correct heal (same element, cosmetic change) or a false heal to get a false-heal rate, and separately measure maintenance time saved. Run the experiment properly: a fixed set of tests against a sequence of real product changes, with and without healing, plus injected changes of two kinds — cosmetic attribute changes (should heal) and genuine structural or behavioural changes where the element's meaning differs (must not heal). Require every heal to be reported visibly, as a warning and a pull request against the test code; silent healing is unacceptable at any accuracy. Then the cheaper alternative strong candidates always mention: most locator churn disappears with stable user-facing selectors owned in one layer (Q8), so fix the selectors before buying a tool. Adoption is broad but shallow — 43% of organisations experimenting with generative AI in quality assurance and only 15% having scaled it ([Capgemini](https://www.capgemini.com/insights/research-library/world-quality-report-2025-26/)) — which is an argument for piloting with measurement.
- **Common mistakes:** adopting it to reduce red builds; no false-heal measurement.
- **Follow-ups:** the false-heal rate is 4%. Would you ship it, and what would you need alongside?
</details>

### Testing AI systems

**Q23 · Mid · Design the evaluation suite for an LLM-powered support reply feature. What replaces `assertEquals`?**

<details><summary>Answer guide</summary>

- **Testing:** the fastest-growing specialism in this field.
- **Strong answer:** replace exact-match assertions with layered checks, strongest first. Deterministic code-based checks on every output: schema and format validity, a citation present and resolving to a real document, no personal data leaked, forbidden content absent, length and latency bounds, correct refusal when out of scope. Reference-based checks where ground truth exists: required facts present, and the retrieved passage correct, which lets you attribute failures to retrieval versus generation. Rubric-based grading by a model with binary criteria and a reference answer, plus a human-reviewed sample (Q24), for genuinely subjective parts. Property and metamorphic checks: an irrelevant rephrasing must not change the verdict. Then the dataset design, which is most of the work: real cases sampled by category, language, difficulty and segment, including unanswerable questions and known past failures — 20–50 tasks drawn from real failures as a starting point, grown over time ([Anthropic, Jan 2026](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)) — a written pass criterion per item, a held-out set, and results reported per slice, never as a single number. Then the engineering: evals in CI as a regression gate on prompt, model and data changes, a fast subset per pull request and the full suite before release, prompts and datasets in version control, per-item results stored so you can read the flipped cases, and production monitoring feeding new failures back. The honest caveat: a non-deterministic system needs several samples per item so variance is measured rather than assumed away.
- **Common mistakes:** one accuracy number; synthetic questions written by the model under test; no regression gate, so a prompt change quietly breaks a category.
- **Follow-ups:** the same input gives different outputs at temperature 0. How do you write a regression test?
</details>

**Q24 · Mid · Your model grader reports 92% pass. Do you trust it?**

<details><summary>Answer guide</summary>

- **Testing:** grader calibration — what separates AI-evaluation engineers from prompt tinkerers.
- **Strong answer:** not until it is calibrated against humans. Take a stratified sample, have humans label it with the same rubric, and report agreement with a statistic that accounts for chance (Cohen's kappa), plus the confusion between the two: a grader that is 92% "accurate" but systematically forgives missing citations is useless as a release gate. Measure your humans too — if two qualified reviewers agree only 80% of the time, that is the ceiling for any grader and a signal the rubric is underspecified, so fix the rubric before blaming the model. Design out the documented biases of model judges: position bias in pairwise comparisons (randomise order), verbosity bias, and self-preference for a model's own outputs ([Zheng et al., 2023](https://arxiv.org/abs/2306.05685)) — so prefer a different model as judge, give it the reference answer and the sources, and use specific binary criteria rather than a 1–10 score. Treat the grader as a component with its own tests: a fixed calibration set with known labels it must still pass after any change to it or the underlying model, confidence intervals on the headline number, and a standing human-review sample in production. The gate rule: never gate on an uncalibrated judge, and always read the items that changed verdict rather than the aggregate.
- **Common mistakes:** quoting the grader's number as truth; comparing two prompts with an unpaired test on 200 items and shipping a 3-point difference.
- **Follow-ups:** after a model upgrade the grader's scores jump 5 points and nothing else changed. What do you conclude?
</details>

**Q25 · Mid · An agent completes a task in 3 of 5 attempts. What do you report, and does it depend on the feature?**

<details><summary>Answer guide</summary>

- **Testing:** reporting non-determinism honestly.
- **Strong answer:** distinguish the two measures. pass@k is the probability that at least one of k attempts succeeds, the right measure when a verifier can pick the winner — generated code checked by tests, for example. pass^k is the probability that all k succeed, which measures consistency ([Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)). With a per-attempt rate of 0.6 and independent attempts, pass^3 is about 0.22. Which to report depends on use: a user-facing agent acting once per request, with no verifier and a side effect, must be judged on per-attempt success and consistency, so reporting pass@5 for it is misleading to the point of dishonesty; a code-generation feature with a test suite as verifier can legitimately claim pass@k. Then add what makes either number trustworthy: enough samples per task for a confidence interval, the sample count stated, a per-slice breakdown, and failure modes described rather than only counted (did it fail safely, or take a wrong action). The engineering consequence: if consistency is the requirement and the model cannot provide it, the answer is architectural — a verifier, a constrained workflow instead of an open agent, or human approval before the side effect.
- **Common mistakes:** reporting the best of five runs; no interval and no sample count.
- **Follow-ups:** how many samples per task would you need to detect a 5-point regression?
</details>

### Metrics, review and judgement

**Q26 · Sr · Which metrics would you give leadership to show whether quality is improving?**

<details><summary>Answer guide</summary>

- **Testing:** quality leadership, and resistance to vanity metrics.
- **Strong answer:** a small set that is hard to game and tied to outcomes. Outcome metrics: escaped defects per release (found in production, weighted by severity) and their trend; incidents and customer impact; change failure rate and time to restore service, two of the four delivery metrics in DORA's research and already understood by engineering leaders ([DORA 2025](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report)); and defect escape rate per area, to find where risk concentrates. Capability metrics that predict those: time to feedback (pull-request pipeline duration), flaky rate, mutation score on critical modules rather than line coverage, share of critical journeys covered by automated checks, and for AI features the judge-human agreement and eval pass rate per slice. Report each with a baseline, a target and the decision it supports. Refuse the vanity metrics and say why: test cases written or executed, defect counts without severity, line coverage as a target (it drives tests that assert nothing), tester-to-developer ratio. Add the qualitative evidence leadership actually needs at a release decision: a written risk statement of what was tested, what was not, and the residual risk (Q5). Note the current tension: AI adoption was positively related to delivery throughput and negatively to delivery stability in DORA's 2025 research, which is the case for investing in verification as code volume rises.
- **Common mistakes:** a dashboard of 30 metrics; coverage as the headline; metrics with no decision attached.
- **Follow-ups:** leadership asks for one number. What do you give them, and what do you say alongside it?
</details>

**Q27 · Mid · Review these AI-generated tests.**

```python
def test_checkout():
    page.goto("https://staging.shop.example/cart")
    page.click("#\\:r3\\:")
    page.wait_for_timeout(3000)
    assert "Order" in page.content()

def test_discount():
    assert apply_discount(100, 0.1) == 90
```

<details><summary>Answer guide</summary>

- **Testing:** the AI-era round, scored on how many *classes* of problem you name rather than on rewriting the code.
- **Strong answer:** the end-to-end test: (1) `#:r3:` is a framework-generated identifier that will change on the next build — use a role, label or explicit test identifier owned in one layer. (2) `wait_for_timeout(3000)` is a fixed sleep: flaky when slow, wasteful when fast; use a web-first assertion that retries on the condition that matters. (3) `assert "Order" in page.content()` is close to no assertion: the word appears in navigation, so the test passes on a failed checkout — assert on the confirmation element and the order identifier, and verify the side effect (an order record via the API, the stock decrement). (4) No setup: it depends on something already in a shared staging cart, so it is order-dependent and fights any parallel run; create the cart and account through the API per test and clean up. (5) The environment URL is hard-coded. (6) The name says nothing about expected behaviour. (7) No evidence capture on failure, no tags, no ownership. The unit test: (8) one happy path only — missing boundaries (0%, 100%, above 100%, negative, discount larger than the total), invalid inputs and their error behaviour, and currency rounding rules (half-up versus half-even, minor units) where money bugs live, while relying on binary floating point for a monetary calculation, so it should use a decimal type and assert the rounding policy. (9) It asserts the implementation's current output rather than the documented rule, so if the rule is wrong the test pins the bug in place (Q4). What to do with them: keep neither as written, and apply the filters in Q21 — both fail the fault-detection one.
- **Common mistakes:** fixing the sleep and the selector while missing that the assertion proves nothing; not noticing the floating-point money arithmetic.
- **Follow-ups:** write the property-based test for `apply_discount` and say which invariant it asserts.
</details>

**Q28 · Mid · Tell me about a release you blocked, or a bug that escaped to production.**

<details><summary>Answer guide</summary>

- **Testing:** judgement and ownership; interviewers want to know how you behave when the date is at risk.
- **Strong answer:** for a block: the evidence (what you found, how you knew it was real, the user impact it would have had), how you framed it as risk rather than refusal, who made the decision — because a quality engineer advises and the release owner decides — and what happened. For an escape: how it was found, the impact, how fast it was mitigated, then the honest analysis of the gap (a missing test level, an assumption about data, an environment difference, a risk ranked too low) and what you changed afterwards, whether a test, a monitoring alert, a process step or a product change. Strong answers include the part people leave out: what you deliberately did *not* change, because adding a test for every escape produces an unmaintainable suite. Interviewers are listening for someone comfortable being the person with the inconvenient evidence, who separates their recommendation from the decision.
- **Common mistakes:** a story where you single-handedly stopped a disaster; an escape with no systemic lesson; blaming developers.
- **Follow-ups:** the release shipped over your objection and nothing went wrong. What do you take from that?
</details>

## Sources

Checked October 2026.

- Industrial evidence on generated tests: Alshahwan et al., *Automated Unit Test Improvement using Large Language Models at Meta* (arXiv 2402.09171; FSE 2024) https://arxiv.org/abs/2402.09171 ; Foster et al., *Mutation-Guided LLM-based Test Generation at Meta* (arXiv 2501.12862, 2025) https://arxiv.org/abs/2501.12862 ; Google Open Source Security Team, *Leveling Up Fuzzing: Finding more vulnerabilities with AI* (20 Nov 2024) https://security.googleblog.com/2024/11/leveling-up-fuzzing-finding-more.html
- Tooling documentation: Playwright release notes (test agents since 1.56; bundled MCP server since 1.62) https://playwright.dev/docs/release-notes ; Pact https://docs.pact.io/ ; k6 https://grafana.com/docs/k6/latest/ ; Hypothesis https://hypothesis.readthedocs.io/ ; OSS-Fuzz https://google.github.io/oss-fuzz/ ; OWASP ZAP https://www.zaproxy.org/
- Flakiness and test infrastructure: Google Testing Blog, *Flaky Tests at Google and How We Mitigate Them* (May 2016) https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html
- AI evaluation: Anthropic, *Demystifying evals for AI agents* (9 Jan 2026; capability versus regression evals, pass@k versus pass^k, 20–50 real-failure tasks) https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents ; Zheng et al., *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena* (arXiv 2306.05685, 2023; position, verbosity and self-preference bias) https://arxiv.org/abs/2306.05685
- Industry data: Capgemini, *World Quality Report 2025–26* (43% experimenting with generative AI in quality assurance, 15% scaled; synthetic test data 14% → 25%; 60% struggling with test data) https://www.capgemini.com/insights/research-library/world-quality-report-2025-26/ ; Google Cloud, *Announcing the 2025 DORA report* https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report
- Standards: W3C *Web Content Accessibility Guidelines 2.2* https://www.w3.org/TR/WCAG22/ ; OWASP *Application Security Verification Standard* https://owasp.org/www-project-application-security-verification-standard/ ; ISTQB certifications and free syllabi https://istqb.org/certifications/
- India context: StatCounter, mobile OS market share India (Sep 2026) https://gs.statcounter.com/os-market-share/mobile/india ; DPDP Rules notified 14 Nov 2025 https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014 ; Deque summary of SEBI's accessibility circular (2025) https://www.deque.com/blog/sebi-sets-a-new-standard-for-digital-accessibility-in-finance-in-india/
- Reference reading: Cem Kaner, James Bach and Bret Pettichord, *Lessons Learned in Software Testing* (Wiley, 2001); Lisa Crispin and Janet Gregory, *Agile Testing* (Addison-Wesley, 2009).
- Loop structure: [QAE role page](../../01_market_map/roles/QAE_software_quality_test_engineering.md) and [Software Quality and Test Engineering major, section 8](../../../03_majors/software_quality_test_engineering/README.md#8-the-interview-loop-for-this-role); company AI policies: [section README](../README.md#6-company-policies-allowed-required-or-banned).

_Last reviewed: 2026-10_
