# QAE501 · Labs and projects

One public repository per student holds the research notebook (dated, including every negative result), all labs, the artifacts for P1–P3, and a `make reproduce` target that regenerates every number in your paper. Environments are pinned (lockfile plus container), seeds and corpora are archived, and every campaign records: target and version, tool and version, harness, seed set, sanitizers, budget in CPU-hours, trial count, hardware, and cost. Comparisons use identical budgets, identical seeds and at least 10 trials unless you justify fewer in advance. Per-trial data is published, not just the summary. Referee reports, experiment protocols and statistics are written without AI.

**Targets and conduct.** Fuzz and property-test only: your own code, open-source projects (whose maintainers welcome bug reports — check the security policy first), or deliberately vulnerable practice targets run locally. Never run a campaign against a service you do not own, and never against production infrastructure of any kind. Findings follow the project's security policy and coordinated disclosure, with no public reproducer for a security bug before a fix is available. The rules are those of [QAE403](../../year_4/QAE403_security_and_accessibility_testing/README.md) and [PRO301](../../../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/README.md).

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Generators, shrinking and property kinds | Build a minimal property-testing library; write one property of each Hughes category for one module; shrink three failures by hand and compare with a library | The library, the five properties with the planted bugs each catches, and the shrinking comparison | 6 h |
| 2 · Stateful model test with faults | A stateful property test for a cache or key-value store against a model; add three fault classes to the generator | The test, the model, the faults, and the bug each fault class newly exposed | 6 h |
| 3 · Differential and metamorphic oracles | Differential-test two implementations of one standard; write 5 metamorphic relations for a system with no specification and measure each against planted faults | Both oracle sets, the findings, and the relations you discarded with reasons | 6 h |
| 4 · Harness, seeds and sanitizers | Build a fuzz harness for a C or Rust library; measure three seed sets; run with and without sanitizers | Harness, coverage curves per seed set with trial spread, and the findings-versus-throughput comparison | 7 h |
| 5 · Two schedules, ten trials | Compare two fuzzing schedules or two fuzzers on one target with identical budgets and seeds, 10 trials each; triage 50 crashes into unique bugs | Per-trial data, coverage-over-time with confidence bands, the statistical comparison, and your deduplication method with its justification | 7 h |
| 6 · Property-oracle fuzzing in a safe language | Fuzz a Go or Rust library where memory safety is given, using a round-trip or invariant oracle instead of a crash oracle | The harness, the oracle, the findings, and what the crash-only version missed | 5 h |
| 7 · Generated harnesses | Use a model to write and repair fuzz harnesses for 5 libraries; accept only harnesses that increase coverage | Build-success and coverage-success rates with denominators, plus the harnesses that compiled but fuzzed nothing | 6 h |
| 8 · Reference model and conformance | Build a reference model for one component and conformance-test the implementation against it under injected faults | The model, the conformance harness, and the divergences found | 6 h |
| 9 · Bounded proof in CI | Write a bounded proof (Kani, CBMC or Verus) for one function and run it in CI; state exactly what is proved and for which inputs | The proof, the pipeline job with its runtime, and the written scope of the guarantee | 5 h |
| 10 · Cross-reproduction | Hand your P2 artifact to a classmate and reproduce theirs from the repository alone | Both reproduction reports with every deviation from the reported numbers, and the artifact fixes you made afterwards | 5 h |

Three **referee reports** (weeks 1, 6 and 10): a calibration report on a paper with public reviews, then two on seminar papers. Two pages each: claim, evidence, method, what is missing, the one experiment that would settle it, recommendation. Each must score the paper against the Klees et al. criteria where they apply.

## Projects

### P1 · Property and oracle study (L4, ~10 hours)

**Real-world inspiration.** The reason property-based testing fails in practice is almost never the library: it is a generator that never reaches the interesting state, or a property too weak to be violated. Meta's ACH work inverted the problem by generating faults first and then tests that catch them, and the same discipline makes a property suite honest.

**What to build.** For one non-trivial component (a parser, a scheduler, a rate limiter, a ledger, a cache, a data structure with invariants), build a property suite and prove its strength against faults.

**Acceptance criteria**
- At least 10 properties covering all of Hughes's categories (invariants, postconditions, metamorphic relations, inductive properties, model-based equivalence), each with one sentence on what class of bug it is meant to catch.
- A fault corpus of at least 20 mutants or hand-planted bugs; every property that no fault can violate is deleted or strengthened, and the deletions are reported.
- Generator analysis: a measurement of the state space reached (coverage of the component, distribution of generated structures, the states never reached) and at least one generator improvement driven by that measurement.
- A comparison of plain random generation with coverage-guided or swarm-style generation on the same properties, over at least 10 trials each.
- Shrinking quality: for three failures, the shrunk counterexample and a note on whether it is minimal and still valid.
- A model-based test for the component as a whole, with the model in the repository.

**Stretch goals.** Upstream one property or a Hypothesis strategy to a public project; add a stateful test with injected faults and report what it found that the stateless properties did not.

**What it proves.** You can write specifications strong enough to catch faults, and you can prove they are strong rather than assert it.

### P2 · A reproduced evaluation (L5, ~25 hours)

**Real-world inspiration.** Klees et al. examined published fuzzing evaluations and found the comparisons often unreproducible: single trials, crash counts standing in for bugs, unequal budgets, arbitrary seeds, no statistics. Reproducing one comparison properly is the fastest way to learn why those details decide the answer — and it is a genuinely useful contribution.

**What to build.** Reproduce one published comparison in this area within your compute budget, to the field's evaluation standards. Candidates: two fuzzers or two schedules on a FuzzBench or Magma target; a coverage-guided versus plain property-testing result; an AI-assisted harness-generation result; a SQLancer oracle's bug-finding rate on one engine version; a seed-selection effect.

**Acceptance criteria**
- A protocol committed before any runs: hypotheses, metric (bugs found on a real-bug benchmark preferred over crash counts), budget in CPU-hours, trial count, seeds, hardware, statistical test, and what result would count as a failed reproduction.
- The claim being reproduced is quoted verbatim with its table or figure.
- At least 10 trials per arm (or a justified smaller number with the loss of power stated), identical budgets and seeds across arms, warm-up and environment controlled.
- Results with confidence intervals or a non-parametric test as appropriate, per-trial data published, coverage-over-time plots with bands rather than single runs.
- Every deviation from the original setup listed with its expected direction of effect (version, hardware, target, budget, benchmark).
- Total cost reported in CPU-hours and rupees, including any model spend.
- A failed reproduction is a fully-credited outcome when the investigation is thorough: show what you tried, contact the authors with a minimal description, and state what evidence would change your conclusion.
- Your artifact reproduces your headline number with one command, and a classmate does so unaided in Lab 10.

**Stretch goals.** Add a third arm the original did not include (a classical baseline, or a different seed policy) and report it as a separate finding; publish the artifact with a DOI and open an issue on the original repository with your results.

**What it proves.** You can establish what is true in a field where published comparisons are often wrong, and you can run an experiment that survives review.

### P3 · Extension paper, artifact and talk — or a reported bug (L5, portfolio-grade, ~45 hours)

Two tracks. Both are accepted; choose in week 9 with the instructor.

**Track A — extension paper.** Extend your P2 result by one honest step and write it up as a short paper (4–8 pages in a real venue's template) with an artifact and a 12-minute talk. Acceptable shapes: a new oracle added to an existing technique and measured; a technique applied to a target class it has not been tried on, with a classical baseline; an ablation isolating which component carries a published result; a better evaluation (a leakage-controlled benchmark, a fairer seed policy) that changes a published conclusion; a small theoretical result about a schedule or a generator.

**Track B — found and reported bugs.** Run a sustained campaign against real open-source software and report what you find. This track is judged on method and disclosure quality, not on luck: a thorough campaign that finds nothing, documented properly, passes. A single accepted bug with a minimised reproducer, a regression test and an upstreamed harness is a strong result.

**Acceptance criteria (both tracks)**
- A written claim or campaign goal agreed in week 9, with the method and budget planned in advance.
- Method quality: harnesses or properties with real oracles, seeds and corpora archived, sanitizers where applicable, trials and budgets recorded, triage with minimisation and a stated deduplication method.
- Track A: one clear claim with a contribution list; every number with intervals and trial counts; a threats-to-validity section naming at least three real threats including those that weaken your conclusion; related work from primary sources you have read; the artifact reproducing every number with one command.
- Track B: a campaign log (targets, versions, budgets, coverage reached), every finding minimised and triaged, impact assessed, each report filed through the project's correct channel with the response recorded, coordinated disclosure respected for anything security-relevant, and a regression test or harness offered upstream. Also required: a written analysis of *why* the bugs were reachable by your method and not by the project's existing tests.
- An AI-assistance log: every harness, property or paragraph a model contributed, how you audited it, and the measured success rate (including harnesses that compiled but fuzzed nothing).
- Two referee reports from classmates and your written response; the mock programme committee's decision and your revision.
- A 12-minute talk with questions from the panel.

**Stretch goals.** Submit to a real workshop or an artifact track; get a harness merged into OSS-Fuzz or a project's own fuzzing setup; request a CVE where the project agrees one is warranted; carry the work into [THS501](../../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) as its first chapter.

**What it proves to an employer or a lab.** Track A is a research artefact: you can reproduce, extend and write. Track B is the most legible evidence in this entire major: a bug in real software, found by a method you can explain, reported in a way that made a maintainer's life easier. Either one answers the question every interview in this field is really asking — can you find what the tests missed, and can you prove it?

## Feeds into

- [THS501 Thesis or Capstone I](../../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) and [THS502 Thesis or Capstone II](../../../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md): P3 is designed to become the thesis's opening chapter and its artifact.
- [RES501 Research Methods and Scientific Writing](../../../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md) and [RES502 Reading, Reproducing and Extending Papers](../../../../05_shared_years_3_to_5/RES502_reading_reproducing_and_extending_papers/README.md): taken in the same semester; the referee reports, protocols and reproduction discipline are shared work.
- [CSG401 Formal Methods and Program Verification](../../../computer_science_general/year_4/CSG401_formal_methods_and_program_verification/README.md) and [CSG404 Programming Language Theory and Type Systems](../../../computer_science_general/year_4/CSG404_programming_language_theory_and_type_systems/README.md): Chapters 8 and 9's specifications and bounded proofs continue there, and their `must_accept`/`must_reject` corpora are the same idea from the language side.
- [QAE401](../../year_4/QAE401_ai_in_testing_generated_tests_self_healing/README.md): the filter-pipeline and measurement discipline is what makes Lab 7's generated harnesses usable.
- [LCH502 Career Launch and Founder Studio](../../../../05_shared_years_3_to_5/LCH502_career_launch_and_founder_studio/README.md): a testing-tools product or a specialist assurance consultancy usually starts from exactly this skill set.
- The [QAE flagship industry project](../../../../06_career_and_market_readiness/05_industry_projects/QAE_software_quality_test_engineering.md): the bugs you file upstream here are its most convincing evidence.

_Last reviewed: 2026-10_
