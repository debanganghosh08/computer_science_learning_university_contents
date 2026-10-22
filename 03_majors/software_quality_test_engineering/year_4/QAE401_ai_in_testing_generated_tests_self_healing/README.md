# QAE401 · AI in Testing: Generated Tests, Self-Healing and Test Agents

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 7 | 4 (≈ 120 hours) | L3 → L4 | [QAE301](../../year_3/QAE301_testing_foundations_and_test_design_techniques/README.md); uses [QAE302](../../year_3/QAE302_test_automation_engineering_ui_and_api/README.md) and [QAE304](../../year_3/QAE304_testing_in_ci_cd_and_test_infrastructure/README.md) | [QAE501](../../year_5/QAE501_frontier_seminar_property_based_testing_fuzzing/README.md); pairs with [QAE402](../QAE402_testing_ai_systems_evals_and_non_determinism/README.md) |

Part of the [Software Quality and Test Engineering major](../../README.md). QAE301 taught you to design tests and QAE302 to automate them; both ended with a chapter on AI tools. This course is that chapter turned into a semester, from the other side: you are no longer a user of these tools, you are the engineer who decides whether they earn their place, builds the filters that make their output safe, measures them against a baseline, and owns the consequences when a generated test passes on a broken build.

## Why this course matters now

The tools are real products, not demos. Playwright has shipped planner, generator and healer test agents since 1.56 and bundles an MCP server since 1.62, so a coding agent can open a browser, explore a flow and write the test ([release notes](https://playwright.dev/docs/release-notes)). Meta published industrial results with filters attached: TestGen-LLM kept only generated tests that built, passed repeatedly and added coverage, and on Instagram Reels and Stories 75% of generated test cases built, 57% passed reliably, 25% increased coverage, and engineers accepted 73% of its recommendations ([Alshahwan et al., FSE 2024](https://arxiv.org/abs/2402.09171)); its successor ACH generates mutants first and then tests that catch them, with 73% of 571 privacy-hardening tests accepted ([Foster et al., 2025](https://arxiv.org/abs/2501.12862)). Google's OSS-Fuzz used LLM-written fuzz targets to add more than 370,000 lines of coverage across 272 C/C++ projects and found 26 new vulnerabilities, including CVE-2024-9143 in OpenSSL ([Google, Nov 2024](https://security.googleblog.com/2024/11/leveling-up-fuzzing-finding-more.html)). Adoption, though, is shallow: Capgemini's World Quality Report 2025–26 found 43% of organisations experimenting with generative AI in quality assurance but only 15% having scaled it enterprise-wide, with 58% reporting adoption challenges ([Capgemini](https://www.capgemini.com/insights/research-library/world-quality-report-2025-26/)). The gap between those two sets of facts is this course. The published successes all share one property: a filter or an oracle that is not the model. The failures share the opposite.

## Learning outcomes

By the end you can:

1. **Map** the AI-in-testing landscape by what each tool category actually automates, and **state** the oracle each one relies on.
2. **Explain** how LLM test generation works end to end — context assembly, prompting, tool loops, agent harnesses, sampling — and **predict** its failure modes from its design.
3. **Build** a filter pipeline for generated tests (compiles, passes repeatedly, adds coverage, kills mutants, has real assertions, is not a duplicate) and **measure** how many candidates survive each stage.
4. **Evaluate** a generated suite against a technique-derived baseline using mutation score, fault detection on a bug corpus, assertion quality, flake rate and review cost, with confidence intervals.
5. **Measure** a self-healing tool's precision and recall on a labelled set of breakages that includes real regressions, and **define** the governance rules it must obey.
6. **Compare** automatic exploration (crawlers, Monkey-style tools, LLM-guided explorers) with human exploratory sessions on equal budgets.
7. **Evaluate** ML and LLM pipeline tools — failure triage, flaky classification, test selection, fix agents — by precision, recall and the cost of each error type.
8. **Threat-model** an AI testing set-up: agent permissions, protected test paths, prompt injection through repository content, secrets and personal data in test fixtures, licence provenance, vendor lock-in.
9. **Build** a small test agent of your own with a budget, tools and a filter pipeline, and **report** its measured value honestly, including when the answer is "not worth it".
10. **Write** the policy your team will follow for accepting, owning and retiring AI-generated tests.

## Chapters and lessons

### Chapter 1 · The landscape and the evaluation mindset (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Categories, not products | Generation (unit, API, UI, fuzz targets), repair and healing, autonomous exploration, triage and clustering, test selection and prioritisation, data synthesis, visual comparison, eval tooling for AI features | Place 15 named tools in the categories; for each, write the oracle it uses |
| 1.2 Why "it wrote 300 tests" is not a result | Output volume versus information; the three judgements AI cannot make for you (risk, coverage of what matters, the oracle) | Rewrite three vendor claims as measurable hypotheses |
| 1.3 How to evaluate a tool | Baseline first, fixed budget, a bug corpus, pre-registered metrics, cost per accepted artefact, review time, maintenance tail | Write the evaluation protocol you will reuse all semester |
| 1.4 Published evidence, read properly | TestGen-LLM and ACH (filters and acceptance rates), OSS-Fuzz-Gen (coverage and real CVEs), the World Quality Report's adoption numbers; what each study's setting was | Summarise three papers into "claim, setting, filter, result, limit" |

**Check your understanding:** Why does every industrial success in this area have a filter that is not the model? Which metric would you refuse to report alone, and why? What is the cheapest honest baseline for a generation tool?

### Chapter 2 · How generation actually works (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Context assembly | What the tool sends: source under test, neighbouring tests, the spec, traces, DOM snapshots, failure logs; context limits and retrieval; `AGENTS.md`-style repository instructions | Instrument a generation run; log every byte of context sent |
| 2.2 Prompting and sampling | Instruction patterns, few-shot examples from your own suite, temperature and sampling effects, repeated sampling for diversity, determinism (and why there is none) | Generate the same test 10 times; measure the variation in locators and assertions |
| 2.3 Agent loops and tools | The read–plan–edit–run loop; tool access through MCP; Playwright's planner, generator and healer; permissions and sandboxes; cost and latency per accepted test | Run one agent with and without the ability to execute the suite; compare output quality |
| 2.4 Why the design predicts the failures | Code-derived tests inherit the code's bugs; spec ambiguity propagates; no risk model; reward for "green" | Predict 5 failure modes from the design, then confirm or refute each in Lab 2 |

**Check your understanding:** Why does giving an agent the ability to run tests change what it produces? Why is an assertion derived from current behaviour a hazard? What does caching do to your cost estimate?

### Chapter 3 · Filters: the part that makes it usable (week 3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Assured improvement | TestGen-LLM's rule: keep only tests that build, pass repeatedly and add coverage; "never make the suite worse" as a design principle | Implement the three filters as a CLI stage over generated candidates |
| 3.2 Mutation-guided generation | ACH's approach: generate faults first, then tests that catch them; why this fixes the oracle problem partly | Generate mutants for one module, then generate and filter tests that kill them |
| 3.3 Semantic filters | Vacuous and assertion-free tests, tautologies, duplicates by AST and by behaviour, tests that only check the mock, snapshot abuse | Add detectors for each; report the rejection rate per detector on 200 candidates |
| 3.4 The survival funnel | Measuring candidates in versus accepted out, stage by stage; cost per accepted test; what the funnel tells you about the tool | Publish your funnel chart for one generator and one model |

**Check your understanding:** Why is "adds coverage" a weak filter on its own? Why does mutation-guided generation reduce the oracle problem rather than remove it? What does a 5% survival rate tell you about the tool, and what about your filters?

### Chapter 4 · Measuring a generated suite (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Fault detection on a corpus | Real-bug corpora (Defects4J for Java, BugsInPy for Python) and your own bug zoo from past issues; detection rate as the primary metric | Run both suites against 30 real bugs; report detection with a confidence interval |
| 4.2 Mutation as adequacy | Mutation score on changed code, surviving-mutant analysis, equivalent mutants; diff mutation in CI (from QAE304) | Compare mutation scores of generated and technique-derived suites on the same module |
| 4.3 Qualities a score hides | Assertion strength, readability, naming, diagnosability on failure, data isolation, flake rate over 200 runs, maintenance after a refactor | Score 30 tests of each kind on a rubric; refactor the code and count the tests that break wrongly |
| 4.4 Statistics for tool comparison | Paired comparisons on the same targets, bootstrap confidence intervals, effect size, how many bugs you need to detect a difference | Run the power calculation before your P2 experiment; state the smallest difference you can detect |

**Check your understanding:** Why is a paired design right for comparing two suites? Why can a suite with a higher mutation score still be worse to own? What does a wide confidence interval mean for your recommendation?

### Chapter 5 · Unit and API test generation in practice (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Unit test generation | Generating from code versus from the specification; coverage-directed prompting; private state and dependency injection; language differences | Generate tests for one module from code and from the spec; count bugs confirmed versus caught |
| 5.2 Property and invariant generation | Asking for properties instead of examples; generating Hypothesis or jqwik properties; checking that each property actually constrains behaviour | Generate 10 properties; delete the ones no mutant can violate |
| 5.3 API test generation | OpenAPI-driven generation, Schemathesis as a non-AI baseline, LLM generation of business-rule tests, auth and multi-step flows | Compare Schemathesis and an LLM on the same API; report unique finds for each |
| 5.4 Fuzz targets | Writing harnesses with AI (the OSS-Fuzz-Gen pattern), build errors as the main obstacle, coverage as the acceptance signal | Generate and fix one fuzz harness for a C or Rust library; report coverage gained |

**Check your understanding:** Why does generating from the specification find different bugs from generating from code? Why is a property that nothing can violate worse than no property? What does a non-AI baseline like Schemathesis protect you from concluding?

### Chapter 6 · UI generation and browser agents (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Planner, generator, healer | What each Playwright agent does; exploring an app to produce a plan; turning a plan into test files; running the suite to repair it | Generate 15 tests for your target app with planner and generator; review each |
| 6.2 Natural language to deterministic test | Steps described in prose, executed by an agent, then *compiled* into a deterministic test; why you should not ship the agent as the runner | Convert 5 agent-executed flows into deterministic tests; compare run time and stability |
| 6.3 Review checklist for generated UI tests | Locator quality (roles over CSS chains, no invented test IDs), real assertions on state and data, no sleeps, data isolation, traceability to a risk | Review 15 generated tests against the checklist; reject or fix each with a written reason |
| 6.4 The broken-build test | Any generated test that passes against a deliberately broken build is worthless; automating this gate | Run every generated test against 5 broken builds; delete the ones that stay green |

**Check your understanding:** Why is an agent a bad test runner even when it is a good test author? Which checklist item is violated most often, in your data? Why does the broken-build gate belong in CI rather than in review?

### Chapter 7 · Self-healing, measured (week 7)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 How healing works | Multiple locator candidates, DOM and attribute similarity scoring, ML ranking, history of past elements; open-source Healenium and commercial healers | Build a two-strategy healer yourself; see what it gets right |
| 7.2 The dangerous case | Healing a locator versus altering an assertion; a "fixed" test that now passes a real regression; silent diffs in CI | Construct the scenario where healing hides a regression; demonstrate it |
| 7.3 Measuring a healer | A labelled set of 50 breakages: cosmetic rename, structural refactor, genuine regression, removed feature; precision, recall, false-heal rate per class | Run a healer on the labelled set; publish the confusion matrix |
| 7.4 Governance | Heals proposed as pull requests, never auto-merged; assertion files protected; audit log; expiry of heals; ownership | Write and implement the healing policy for your repository |

**Check your understanding:** Why must a false-heal rate be reported per breakage class? What is the correct default when a healer is uncertain? Why does a heal belong in version control history?

### Chapter 8 · Autonomous exploration (week 8)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Pre-LLM crawlers | Android Monkey, Firebase Robo tests, crawler-based web exploration (the Crawljax line of work); state abstraction and the explosion problem | Run two crawlers for one hour each; deduplicate findings by signature |
| 8.2 LLM-guided exploration | Using a model to choose actions and recognise anomalies; cost per hour; getting stuck and repeating | Run an LLM-guided explorer on the same app and budget; compare |
| 8.3 The oracle question | What exploration can check without a human: crashes, errors in the console or logs, HTTP 5xx, accessibility violations, visual anomalies, invariant checks you supply | Add two app invariants as oracles; re-run and count new real finds |
| 8.4 Versus a human | Three 60-minute charter-driven sessions (QAE301 Chapter 9) on the same app; unique finds per approach; what each is good for | Report the comparison with equal budgets and an honest conclusion |

**Check your understanding:** Why does exploration find crashes but rarely business-logic bugs? What single addition most improves an explorer's value? When is exploration cheaper than writing tests?

### Chapter 9 · ML and LLMs in the pipeline (weeks 9–10)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Failure triage | LLM summaries of logs and traces, clustering by error signature, owner routing; evaluating against a labelled set (precision, recall, routing accuracy) | Evaluate a triage prompt on 50 labelled failures; compare with a regex-and-history baseline |
| 9.2 Flaky classification | Classifying a failure as flaky, product bug or infrastructure; asymmetric cost of each error; history-based scores as the baseline | Build both classifiers; report the confusion matrix and the cost of each error type |
| 9.3 Learned test selection | Features and labels from CI history, training, drift, offline evaluation on replayed commits, missed-failure rate; Meta's predictive selection as the reference point | Train a simple selector; measure selection rate and missed failures on 200 historical commits |
| 9.4 Fix agents | Agents that repair red builds; protected test paths; budget caps; human approval; measuring accepted versus reverted fixes | Run a fix agent on 5 planted failures with tests write-protected; log every attempt to edit a test |
| 9.5 Review assistants | AI first-pass review of test changes; what it catches (sleeps, weak assertions, missing cleanup) and what it misses | Run a review assistant on 20 test pull requests; compare with your own findings |

**Check your understanding:** Which triage error costs your team more, false "flaky" or false "product bug"? Why does learned selection need a nightly full run forever? What stops a fix agent from making the suite pass by weakening it?

### Chapter 10 · Risk, governance and economics (week 11)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Threat model | What the agent can read, write and execute; prompt injection through issues, fixtures, HTML or test data; exfiltration of secrets; supply-chain risk from suggested packages (package hallucination, USENIX Security 2025) | Threat-model your P3 set-up; apply at least four mitigations |
| 10.2 Data protection | Personal data in test fixtures and screenshots sent to third-party services; synthetic data as the default; DPDP Rules 2025 exposure; retention and logging settings | Write the data policy for sending test artefacts to an AI service |
| 10.3 Provenance and ownership | Licence questions for generated code, attribution, who owns a generated test, retirement of tests nobody understands | Add ownership and provenance metadata to every generated test in your repository |
| 10.4 Economics | Cost per accepted test, review minutes per accepted test, maintenance tail, licence costs, lock-in and exit cost; the honest ROI statement | Build the cost model for your P2 results, including review time |
| 10.5 Skill atrophy | What happens to a team that stops designing tests by hand; AI-off drills as a deliberate policy; what the AI Index 2026 reports about learning penalties | Draft the team's practice policy, including what stays manual |

**Check your understanding:** Why is a test fixture a prompt-injection surface? Which cost in your model is most often forgotten? What capability would you refuse to delegate even if it worked?

### Chapter 11 · Build your own test agent (weeks 12–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Design | Scope one job (generate unit tests for changed files, propose heals, triage failures); define the tools, the budget and the stop conditions | Write the design document and the acceptance criteria before any code |
| 11.2 Implementation | Tool interfaces (read files, run tests, run mutation, open a pull request), sandboxing, protected paths, logging every action and cost | Build it; keep a full action log |
| 11.3 The evaluation harness | Your Chapter 3 filters and Chapter 4 metrics wired in as an automatic gate; baseline comparison; repeated runs | Run on 20 changed-file scenarios; publish the funnel and the metrics |
| 11.4 Reporting | A one-page result for a decision-maker: what it does, what it costs, what it is not allowed to do, what you recommend | Present P3 to a panel; be prepared for "we should not adopt this" as a valid conclusion |

**Check your understanding:** Why does the agent need a stop condition more than it needs a better prompt? What does your funnel say about where to invest next? What would make you shut your own agent down?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Landscape map and evaluation protocol | Protocol (AI off) |
| 2 | 2 | Lab 2 · Instrument a generation run | — |
| 3 | 3 | Lab 3 · Build the filter pipeline | **P1 due** |
| 4 | 4 | Lab 4 · Bug corpus and mutation comparison | Power calculation |
| 5 | 5 | Lab 5 · Unit, property and API generation | — |
| 6 | 6 | Lab 6 · UI generation and the broken-build gate | Review log |
| 7 | 7 | Lab 7 · Healer confusion matrix | Mid-term (AI off) |
| 8 | 8 | Lab 8 · Exploration versus human sessions | — |
| 9 | 9 | Lab 9 · Triage and flaky classification | **P2 due** |
| 10 | 9 | Lab 10 · Learned selection and fix agent | — |
| 11 | 10 | Threat model and cost model | Policy draft |
| 12 | 11 | P3 build | Design document |
| 13 | 11 | P3 evaluation harness | — |
| 14 | 11 | P3 | **P3 due** |
| 15 | Review | P3 panel | Final exam (AI off): review generated tests, design an evaluation |

## Working with AI in this course

- **Use AI for:** everything the course studies — that is the point — plus the ordinary uses (boilerplate for harnesses, parsing result files, drafting dashboards, summarising long logs). Tools to know: Playwright test agents and MCP server, Claude Code, OpenAI Codex, GitHub Copilot (including code review and coding agent), Cursor, Healenium, and the vendor products your employer may already own.
- **Do without AI (drills):** the evaluation protocol and the metric definitions; the baseline suites you compare against (hand-designed from QAE301 techniques); every labelled set you build (breakage classes, failure labels); the threat model; the review of generated tests before any assistant reviews them; the mid-term and the final. You cannot audit a tool whose job you could not do.
- **Verify AI output by:** the filter pipeline from Chapter 3 running automatically; the broken-build gate on every generated test; mutation and bug-corpus detection rather than coverage; 200-run flake checks before merge; diffing every agent change for edits under test directories; checking that every suggested dependency exists and is the package intended.
- **Where AI still fails here (show it):** this is the course's main deliverable, not an aside. Your logs must report measured rates for: generated tests that pass on broken builds, tests that assert current (buggy) behaviour, vacuous and duplicate tests, invented locators and test IDs, false heals on real regressions, product bugs classified as flaky, fix-agent attempts to weaken or skip tests, fabricated API or tool options, and hallucinated package names. Each rate needs a denominator. Published anchors for comparison: 75% built, 57% passed reliably and 25% added coverage in TestGen-LLM's evaluation; 73% acceptance for ACH's filtered privacy tests; 43% experimenting versus 15% scaled in the World Quality Report.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (10) | 20% |
| P1, P2, P3 | 10%, 20%, 25% |
| Mid-term (AI off): review a generated suite, find what it misses | 5% |
| Final exam (AI off) + P3 panel | 20% |

**Mastery gate.** You pass when you can: (1) given an unfamiliar repository and one AI generation tool, deliver in two days a filtered suite where every accepted test fails on at least one broken build, with a measured mutation score and a survival funnel; (2) with AI off, review 20 generated tests in 60 minutes and correctly identify at least 80% of the planted problems, including every test that asserts buggy current behaviour; (3) produce an evaluation report on one AI testing tool that a sceptical engineering manager accepts: baseline, budget, metrics with confidence intervals, failure classification, cost per accepted artefact, and a recommendation you would defend if it is "no".

## Industry reality

Three kinds of employer hire for this. Product companies with large suites want engineers who can adopt generation and selection without raising escape rates — the Meta and Google publications exist because those teams needed internal evidence. Services companies and consultancies sell "AI-enabled quality engineering" and need people who can make the claim true on a client's codebase. Tool vendors need engineers who can build and evaluate the products themselves. The hiring signal is a public repository with a measurement: a funnel, a confusion matrix, a baseline comparison. ISTQB's newer syllabi (CT-AI for testing AI-based systems, and CT-GenAI, Testing with Generative AI, approved in July 2025 with a minor update in 2026) are free to download and useful as reading lists, though their hiring value is unproven (see the [major's certification table](../../README.md)).

**Interview questions from this course**

1. *An AI tool generated 300 tests with 92% line coverage. Are we done?* Strong answer: coverage is not adequacy; check mutation score and detection on real past bugs; look for assertion-free, vacuous and duplicate tests; check whether tests were derived from code (shared blind spots); run them against broken builds; measure flake rate and review cost; then decide.
2. *Design the evaluation that decides whether we buy a self-healing tool.* Strong answer: a labelled breakage set including real regressions, confusion matrix with per-class false-heal rate, governance requirement that heals arrive as reviewable pull requests and never touch assertions, cost per avoided maintenance hour, and a trial on a real suite with the escape rate watched.
3. *Where would you let an agent act without human approval?* Strong answer: nowhere that changes assertions or test selection for a release; acceptable for proposing drafts, clustering failures, generating data and opening pull requests; with budgets, protected paths, audit logs and measured accept/revert rates.
4. *How do you keep generated tests from freezing a bug in place?* Strong answer: generate from the specification, not only the code; mutation-guided generation; broken-build gates; review against risks; characterisation tests labelled as such and separated from behaviour specifications.
5. *Your pipeline now runs an AI triage bot. How do you know it helps?* Strong answer: a labelled failure set, precision and recall against a history-based baseline, routing accuracy, measured time-to-first-correct-owner before and after, the asymmetric cost of misclassification, and a kill switch.

## Resources (free first)

- **Primary research:** [TestGen-LLM (arXiv 2402.09171, FSE 2024)](https://arxiv.org/abs/2402.09171) ; [ACH, mutation-guided generation at Meta (arXiv 2501.12862)](https://arxiv.org/abs/2501.12862) ; [Google, "Leveling Up Fuzzing: Finding more vulnerabilities with AI"](https://security.googleblog.com/2024/11/leveling-up-fuzzing-finding-more.html) and [OSS-Fuzz-Gen](https://github.com/google/oss-fuzz-gen) ; [Machalica et al., Predictive Test Selection (arXiv 1810.05286)](https://arxiv.org/abs/1810.05286) ; [Petrović et al., Practical Mutation Testing at Scale (arXiv 2102.11378)](https://arxiv.org/abs/2102.11378) ; [Spracklen et al., package hallucinations (USENIX Security 2025)](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen).
- **Bug corpora and benchmarks:** [Defects4J](https://github.com/rjust/defects4j) ; [BugsInPy](https://github.com/soarsmu/BugsInPy) ; [OSS-Fuzz](https://google.github.io/oss-fuzz/).
- **Tools:** [Playwright test agents](https://playwright.dev/docs/test-agents) and [MCP server](https://playwright.dev/docs/mcp) ; [Healenium](https://github.com/healenium/healenium) ; [mutmut](https://mutmut.readthedocs.io/), [PIT](https://pitest.org/), [Stryker](https://stryker-mutator.io/) ; [Hypothesis](https://hypothesis.readthedocs.io/) ; [Schemathesis](https://schemathesis.readthedocs.io/) ; [Firebase Test Lab Robo tests](https://firebase.google.com/docs/test-lab/android/robo-ux-test) ; [Model Context Protocol](https://modelcontextprotocol.io/) ; [AGENTS.md](https://agents.md/).
- **Industry reports and syllabi:** [Capgemini World Quality Report 2025–26](https://www.capgemini.com/insights/research-library/world-quality-report-2025-26/) ; [DORA 2025](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report) ; [ISTQB certifications and free syllabi](https://istqb.org/certifications/) ; [Stanford HAI AI Index 2026](https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf).
- **Statistics:** Efron and Hastie, *Computer Age Statistical Inference* (Cambridge, 2016; a free PDF is published on the authors' Stanford pages) for bootstrap and resampling; [FND116 Probability and Statistics I](../../../../01_year_1_foundations/semester_2/FND116_probability_and_statistics_i/README.md) for the basics you will need again.
- **Paid, optional:** vendor trials (mabl, Testim, Applitools, Katalon) are worth a free pilot only if you run the evaluation protocol from Chapter 1 on them.

## Sources

All checked October 2026.

- Alshahwan et al., "Automated Unit Test Improvement using Large Language Models at Meta" (arXiv 2402.09171; FSE 2024) — https://arxiv.org/abs/2402.09171
- Foster et al., "Mutation-Guided LLM-based Test Generation at Meta" (arXiv 2501.12862, Jan 2025) — https://arxiv.org/abs/2501.12862
- Google Open Source Security Team, "Leveling Up Fuzzing: Finding more vulnerabilities with AI" (20 Nov 2024; 370,000+ lines of coverage, 272 projects, 26 vulnerabilities, CVE-2024-9143) — https://security.googleblog.com/2024/11/leveling-up-fuzzing-finding-more.html
- Capgemini, World Quality Report 2025–26 (43% experimenting, 15% scaled, 58% adoption challenges) — https://www.capgemini.com/insights/research-library/world-quality-report-2025-26/
- Playwright release notes (test agents since 1.56; bundled MCP server since 1.62) — https://playwright.dev/docs/release-notes
- Machalica, Samylkin, Porth and Chandra, "Predictive Test Selection" (arXiv 1810.05286) — https://arxiv.org/abs/1810.05286
- Spracklen et al., "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs" (USENIX Security 2025) — https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen
- Google Cloud, "Announcing the 2025 DORA report" (24 Sep 2025) — https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report
- ISTQB certifications page, including CT-AI and CT-GenAI (free syllabi) — https://istqb.org/certifications/
- PIB, DPDP Rules notified (14 Nov 2025) — https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014
- Stanford HAI, AI Index 2026 (learning penalties when leaning on AI while learning) — https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf

Cited by title, authors and year without a URL because the exact stable link could not be confirmed at the time of writing: Mündler et al., "SWT-Bench: Testing and Validating Real-World Bug-Fixes with Code Agents" (2024); Mesbah et al., "Crawling Ajax-based Web Applications through Dynamic Analysis of User Interface State Changes" (Crawljax, ACM TWEB 2012).

_Last reviewed: 2026-10_
