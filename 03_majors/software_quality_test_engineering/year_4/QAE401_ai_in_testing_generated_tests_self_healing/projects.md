# QAE401 · Labs and projects

Every number in this course has a denominator. Each lab and project reports: the tool and its exact version, the model name and version string with the date, the sampling parameters, the budget (wall-clock, tokens, rupees), the number of attempts, and the baseline it is compared against. Baselines are hand-designed suites built with [QAE301](../../year_3/QAE301_testing_foundations_and_test_design_techniques/README.md) techniques, written before you run any tool. A result without a baseline is not a result. Any personal data in fixtures or screenshots is synthetic before anything is sent to a third-party service.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Landscape and protocol | Map 15 named tools to categories and oracles; write the evaluation protocol you will reuse all semester; convert three vendor claims into testable hypotheses | The map, the protocol (AI off), the three hypotheses with the measurement each needs | 4 h |
| 2 · Instrument a generation run | Log every byte of context a generation tool sends; generate the same test 10 times and measure variation; run one agent with and without test-execution ability | Context log, variation analysis, side-by-side output comparison, 5 predicted failure modes confirmed or refuted | 5 h |
| 3 · Filter pipeline | Implement filters: compiles, passes repeatedly (10 runs), adds coverage, kills at least one mutant, has non-vacuous assertions, is not a duplicate by AST or behaviour | The pipeline as a CLI stage, the rejection rate per filter over 200 candidates, and the survival funnel chart | 6 h |
| 4 · Bug corpus and mutation | Run a generated suite and your baseline against 30 real bugs (Defects4J, BugsInPy or your own zoo); compare mutation scores on the same modules; run the power calculation | Detection rates with confidence intervals, mutation comparison, and the smallest difference your sample can detect | 6 h |
| 5 · Unit, property and API generation | Generate unit tests from code and from the spec; generate 10 properties and delete the ones no mutant violates; compare Schemathesis against LLM-generated API tests | Both unit suites with bug counts, the surviving properties, and the unique-finds table for the API comparison | 6 h |
| 6 · UI generation and the broken-build gate | Generate 15 UI tests with planner and generator; review each against the checklist; run all of them against 5 deliberately broken builds | Review log with a reason per test, the broken-build results, and the list of tests you deleted | 6 h |
| 7 · Healer confusion matrix | Label 50 breakages (cosmetic rename, structural refactor, genuine regression, removed feature); run a healer; publish precision, recall and per-class false-heal rate | The labelled set, the confusion matrix, one demonstrated case where healing hid a regression, and your healing policy | 6 h |
| 8 · Exploration versus human | Run two automatic explorers and one LLM-guided explorer for one hour each; run three 60-minute human charter sessions on the same app; deduplicate by signature | Counts (raw, deduplicated, real), unique finds per approach, the oracle each used, and an honest conclusion | 6 h |
| 9 · Triage and flaky classification | Evaluate an LLM triage prompt on 50 labelled failures against a regex-and-history baseline; build both flaky classifiers | Precision, recall and routing accuracy for each; confusion matrices; the cost of each error type for your team | 5 h |
| 10 · Learned selection and fix agent | Train a simple test selector on CI history and replay 200 commits; run a fix agent on 5 planted failures with test files write-protected | Selection rate and missed-failure rate, the agent's full action log, and every attempt it made to touch a test | 6 h |

## Projects

### P1 · A filter pipeline that never makes the suite worse (L1, ~6 hours)

**Real-world inspiration.** TestGen-LLM shipped at Meta because of its rule, not its model: keep only generated tests that build, pass repeatedly and increase coverage. The published numbers (75% built, 57% passed reliably, 25% increased coverage, 73% of recommendations accepted) are the output of the filters, not of raw generation.

**What to build.** A reusable pipeline, in a repository of your own, that takes generated test candidates and emits only tests that are safe to merge. Stages: build or import, repeat-run stability, coverage delta, mutation kill, assertion-quality checks (non-vacuous, no assertion-free tests, no snapshot-only tests), duplicate detection, and a traceability field linking each test to a risk or requirement.

**Acceptance criteria**
- The pipeline runs as a single command and as a CI job, and produces a machine-readable report plus the funnel chart.
- Run over at least 200 generated candidates for one real module, with the survival count at every stage and the reason for every rejection.
- Every accepted test fails on at least one deliberately broken build; this check is part of the pipeline, not a manual step.
- Duplicate detection catches both syntactic (AST) and behavioural duplicates; you show one example of each.
- A short README explains how to point the pipeline at a new repository in under 15 minutes.

**Stretch goals.** Add mutation-guided generation (generate mutants, then ask for tests that kill them) and compare its survival rate with unguided generation; add a diff-mutation mode that only mutates changed lines, as in [QAE304](../../year_3/QAE304_testing_in_ci_cd_and_test_infrastructure/README.md).

**What it proves to an employer.** You can make generated tests safe to adopt, which is the blocker in every real adoption story.

### P2 · A tool evaluation a sceptical manager accepts (L2, ~15 hours)

**Real-world inspiration.** The World Quality Report's gap between 43% experimenting and 15% scaled is made of failed evaluations: pilots that measured output volume instead of information, with no baseline and no cost accounting.

**What to build.** Choose one AI testing tool or tool category (generation, healing, exploration, triage, selection, visual AI) and evaluate it properly on a real codebase, against a hand-designed baseline, with a pre-registered protocol you wrote in Lab 1.

**Acceptance criteria**
- A pre-registered protocol committed *before* the experiment: hypotheses, metrics, budget, sample size, the power calculation, and what result would make you recommend against adoption.
- A hand-designed baseline suite or process, built from QAE301 techniques by you, without AI.
- Primary metric is information, not volume: fault detection on a real-bug corpus, or precision and recall on a labelled set, or unique real defects per hour, depending on the category.
- Confidence intervals on every comparison, and a paired design where the targets allow it.
- Full cost accounting: tool or token cost, compute, and human review minutes per accepted artefact.
- A failure classification with rates and denominators (tests that pass on broken builds, assertions on buggy current behaviour, invented locators, false heals, misclassifications — whichever apply to your category).
- A two-page recommendation written for an engineering manager: adopt, adopt with conditions, pilot again, or do not adopt. The grade does not depend on which.
- A threats-to-validity section: one codebase, one tester, model version drift during the study, learning effects, selection of targets.

**Stretch goals.** Repeat the headline comparison on a second codebase to test generalisation; re-run after a model version change and report the drift; publish the protocol and data so a classmate can re-analyse it.

**What it proves to an employer.** You can tell the difference between a tool that helps and a tool that produces output, with numbers a manager can defend to their own leadership.

### P3 · Your own test agent, with its own evidence (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** The systems that worked in industry were narrow: improve existing unit tests, write fuzz harnesses, generate tests that kill specific mutants. The ones that disappointed tried to be a general "AI tester".

**What to build.** A test agent of your own, scoped to one job, with its filters, budget, governance and evaluation harness. Pick one:

- **Generator:** for every changed file in a pull request, propose tests that pass the P1 pipeline and kill at least one new mutant on the changed lines.
- **Harness writer:** for a C, C++ or Rust library, propose fuzz harnesses, fix build failures automatically, and accept only harnesses that increase coverage (the OSS-Fuzz-Gen pattern).
- **Healer with governance:** on a locator breakage, propose a heal as a pull request with evidence, never touching assertions, with a measured false-heal rate from Lab 7's labelled set.
- **Triage agent:** cluster CI failures, attach the trace and the probable owner, and classify flaky versus product versus infrastructure, evaluated against a labelled set.
- **Explorer:** explore an app with supplied invariants as oracles and emit deterministic regression tests for every confirmed find.

**Acceptance criteria**
- A design document written before implementation: scope, tools, stop conditions, budget caps, protected paths, failure handling, and the acceptance criteria you will be judged against.
- Sandboxing and governance implemented: least-privilege tool access, test directories write-protected, every action and its cost logged, nothing auto-merged, a human-approval step.
- A threat model with at least four mitigations applied, covering prompt injection through repository content or test data, secret exposure, suggested-dependency risk, and data protection for anything sent to a third-party service.
- An evaluation harness that runs the agent over at least 20 realistic scenarios automatically, with the P1 filters and the P2 metrics wired in, repeated at least 3 times to show variance.
- Results: the survival funnel, the primary metric against the baseline with confidence intervals, cost per accepted artefact, review minutes per accepted artefact, and the full failure classification.
- A one-page decision memo and a 10-minute panel presentation. "Do not adopt this, including mine" is a valid and fully-credited conclusion when the evidence supports it.
- A policy document: who owns generated tests, how they are reviewed, how they are retired, what the agent may never do, and which drills the team keeps doing without AI.

**Stretch goals.** Run the agent on a real open-source project and get one generated test or fuzz harness merged upstream (with maintainers' consent and the generation disclosed); publish your labelled breakage or failure set so others can reuse it; add a second model and compare cost and quality at equal budgets.

**What it proves to an employer.** You can build an AI tool for testing, govern it, and judge it with the honesty that makes adoption decisions safe. This is the artefact that distinguishes a quality engineer from a tool user in an AI-era interview loop.

## Feeds into

- [QAE402 Testing AI Systems: Evals and Non-Determinism](../QAE402_testing_ai_systems_evals_and_non_determinism/README.md): taken in the same semester; the labelled sets, statistics and judge-agreement methods are shared, and QAE402 turns them on the product's own AI features.
- [QAE501 Frontier Seminar: Property-Based Testing, Fuzzing and Verification at Scale](../../year_5/QAE501_frontier_seminar_property_based_testing_fuzzing/README.md): P3's harness writer and the OSS-Fuzz evidence lead directly into fuzzing research and the Klees et al. evaluation standards.
- [QAE404 Quality Engineering Leadership and Metrics](../QAE404_quality_engineering_leadership_and_metrics/README.md): P2's recommendation is the build-versus-buy memo a QE lead has to write, and your cost model becomes part of the budget there.
- [QAE304 Testing in CI/CD and Test Infrastructure](../../year_3/QAE304_testing_in_ci_cd_and_test_infrastructure/README.md): the selection, triage and fix-agent work extends its Chapters 5 and 11.
- The [QAE flagship industry project](../../../../06_career_and_market_readiness/05_industry_projects/QAE_software_quality_test_engineering.md): P1's pipeline guards every generated test in the flagship suite.

_Last reviewed: 2026-10_
