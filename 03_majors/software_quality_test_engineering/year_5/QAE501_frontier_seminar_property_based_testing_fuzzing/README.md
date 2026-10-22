# QAE501 · Frontier Seminar: Property-Based Testing, Fuzzing and Verification at Scale

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 5 · 9 | 4 (≈ 120 hours) | L4 → L5 | [QAE401](../../year_4/QAE401_ai_in_testing_generated_tests_self_healing/README.md), [QAE403](../../year_4/QAE403_security_and_accessibility_testing/README.md); [CSG401](../../../computer_science_general/year_4/CSG401_formal_methods_and_program_verification/README.md) is strongly recommended | [THS501](../../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) → [THS502](../../../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md); taken with [RES501](../../../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md) and [RES502](../../../../05_shared_years_3_to_5/RES502_reading_reproducing_and_extending_papers/README.md) |

Part of the [Software Quality and Test Engineering major](../../README.md) and its final course. Everything before this was about writing the tests a team needs. This seminar is about the techniques that find the bugs nobody thought to write a test for: properties checked on generated inputs, fuzzers that mutate their way into unexpected states, deterministic simulation of whole distributed systems, and lightweight formal methods. It is a reading-and-measuring course: every week you read primary sources, present one, referee another, and run experiments to the evaluation standards the field had to learn the hard way.

## Why this course matters now

These techniques are where the serious bugs are now found. Google's OSS-Fuzz has run continuous fuzzing on open-source projects for years, and its AI-written fuzz targets added more than 370,000 lines of coverage across 272 C/C++ projects and found 26 new vulnerabilities, including CVE-2024-9143 in OpenSSL ([Google, Nov 2024](https://security.googleblog.com/2024/11/leveling-up-fuzzing-finding-more.html)). Amazon describes lightweight formal methods, deterministic simulation, property-based testing and model checking as ordinary engineering practice, not research ([Brooker and Desai, CACM, Jun 2025](https://cacm.acm.org/practice/systems-correctness-practices-at-amazon-web-services/)), and published how a key-value storage node in S3 was validated this way ([Bornholt et al., SOSP 2021](https://www.amazon.science/publications/using-lightweight-formal-methods-to-validate-a-key-value-storage-node-in-amazon-s3)). Jepsen's public reports have found correctness violations in production databases for over a decade by generating operation histories and checking them against consistency models. Meta's ACH generates faults first and then tests that catch them ([Foster et al., 2025](https://arxiv.org/abs/2501.12862)). And the field learned to measure itself: Klees et al.'s evaluation of fuzzing papers (CCS 2018) showed how often published comparisons were not reproducible — wrong statistics, too few trials, unfair seeds and budgets — and its checklist is now the minimum standard for any claim you make here, including yours.

## Learning outcomes

By the end you can:

1. **Read, present and referee** primary research in software testing, separating the claim from the evidence and the method from the framing.
2. **Design** property-based tests with good generators, shrinking and models, and **explain** why a property failed to find a known bug.
3. **Build** stateful and model-based property tests, including consistency checking of operation histories.
4. **Build** differential and metamorphic oracles for systems with no specification, including compilers and database engines.
5. **Run** coverage-guided fuzzing properly: harnesses, seeds, corpora, sanitizers, schedules, structure-aware generation, and triage with deduplication and minimisation.
6. **Evaluate** a fuzzer or a testing technique to published standards: multiple trials, statistical comparison, identical budgets and seeds, real-bug benchmarks rather than crash counts.
7. **Apply** lightweight formal methods and deterministic simulation to a real system, and **explain** what each guarantees.
8. **Reproduce** a published result in this area and **extend** it by one honest step, with a runnable artifact.
9. **Disclose** responsibly: report a real bug or vulnerability you find through the right channel, with the right timing.
10. **Write** a workshop-quality short paper and a talk, and **upstream** your work where a project accepts it.

## Chapters and lessons

Fourteen weeks. Each week has a **primary reading**, a **presenter** and a **referee** (both rotating), and a **lab** that produces measurements.

### Chapter 1 · How this field measures itself (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Reading testing research | Three-pass reading; the artifact and the evaluation section first; distinguishing a technique from its implementation | Three-pass read of the assigned paper; the seminar's summary template |
| 1.2 The Klees checklist | What went wrong in published fuzzing evaluations: single trials, crash counts as a proxy for bugs, unfair seeds, unequal budgets, no statistics; the recommended protocol | Audit three papers against the checklist; score each |
| 1.3 Benchmarks | Real-bug benchmarks (Magma, Defects4J, OSS-Fuzz historical bugs) versus synthetic ones; FuzzBench as shared infrastructure; benchmark overfitting | Pick your benchmark for the semester and justify it |
| 1.4 Reproducibility and ethics | Pinned environments, seeds, hardware and cost disclosure, artifact badges; the ethics of running fuzzers on other people's software and of disclosing what you find | Set up the artifact template and read the disclosure policy you will follow |

**Check your understanding:** (1) Why is "found 1,000 crashes" not a result? (2) How many trials does a comparison need, and how would you justify the number? (3) What makes a real-bug benchmark better evidence and also easier to overfit?

### Chapter 2 · Property-based testing, properly (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Origins and core idea | QuickCheck (Claessen and Hughes, ICFP 2000): properties plus generators; the shift from examples to specifications | Reimplement a minimal property-testing library with random generation |
| 2.2 Generators | Distributions that reach interesting states, size control, composition, generating valid structured data, bias and blind spots | Write a generator for a non-trivial domain type; measure the state space it reaches |
| 2.3 Shrinking | Type-based versus integrated shrinking (Hypothesis, Hedgehog), shrinking with invariants, why a bad shrink hides the bug | Shrink three failures by hand, then compare with the library's output |
| 2.4 Choosing properties | Hughes's "How to specify it!" categories: invariants, postconditions, metamorphic relations, inductive properties, model-based equivalence | Write one property of each kind for one module; measure which find a planted bug |
| 2.5 Coverage-guided property testing | Using coverage feedback to steer generation (Lampropoulos et al., OOPSLA 2019); swarm testing (Groce et al., ISSTA 2012) and feature omission | Compare plain and coverage-guided generation on the same property |

**Check your understanding:** (1) Why is the generator, not the property, usually the reason a bug is missed? (2) What does integrated shrinking preserve that type-based shrinking cannot? (3) Why does randomly omitting features (swarm testing) find more bugs?

### Chapter 3 · Stateful and model-based testing (week 3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Command sequences | Stateful property testing: commands, preconditions, a model, postconditions; Hypothesis's rule-based state machines and the Erlang QuickCheck line of work | Build a stateful test for a cache or key-value store against a model |
| 3.2 Concurrency | Interleavings, linearizability as a correctness condition, race detection, PULSE-style scheduling (Claessen et al., ICFP 2009) | Find a race in a provided concurrent structure with a scheduled stateful test |
| 3.3 Checking histories | Jepsen's approach: generate operations, record a history, check it against a consistency model; Elle's inference of isolation anomalies from observations (Kingsbury and Alvaro, VLDB 2020) | Run a Jepsen-style history check against a database in containers with injected faults |
| 3.4 Faults as inputs | Partitions, clock skew, process pauses, disk errors; fault injection as part of the generator rather than a separate activity | Add three fault classes to your generator; report what each newly exposes |

**Check your understanding:** (1) Why is a model the cheapest oracle for a stateful system? (2) What does a linearizability violation tell you that a failed assertion does not? (3) Why should faults be generated rather than scripted?

### Chapter 4 · Differential and metamorphic testing at scale (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Differential oracles | Two implementations of one specification; independence assumptions; Csmith's random C programs that found hundreds of compiler bugs (PLDI 2011) | Differential-test two implementations of one standard (parsers, regex engines, date libraries) |
| 4.2 Equivalence modulo inputs | Le et al. (PLDI 2014): mutate unexecuted code to produce programs that must behave identically; why this works without a reference implementation | Implement a small EMI-style mutation for one language and run it |
| 4.3 Database engines | SQLancer's oracles — pivoted query synthesis, query partitioning, non-optimising reference engines — and the hundreds of bugs they found in widely used engines | Run SQLancer against two engines; triage and minimise every finding |
| 4.4 Metamorphic relations | Choosing relations with real discriminating power, relation composition, applying them to search, machine learning and generative systems (the method behind [QAE402](../../year_4/QAE402_testing_ai_systems_evals_and_non_determinism/README.md)'s relations) | Write 5 relations for a system with no specification; measure each on planted faults |

**Check your understanding:** (1) When are two implementations not independent enough for a differential oracle? (2) Why does query partitioning not need a second database? (3) Which of your metamorphic relations caught nothing, and why keep or drop it?

### Chapter 5 · Coverage-guided fuzzing (weeks 5–6)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Mechanics | Instrumentation and coverage feedback, the mutation loop, corpus management, AFL++ and libFuzzer, in-process versus fork mode, persistent mode and throughput | Build a harness for a C or Rust library; reach a stated coverage target |
| 5.2 Seeds and corpora | Seed selection and its outsized effect, corpus minimisation, dictionaries, structure-aware mutation (protobuf, grammar-based), the empty-seed debate | Measure the same fuzzer with three seed sets; report the spread |
| 5.3 Sanitizers as oracles | AddressSanitizer, UndefinedBehaviorSanitizer, ThreadSanitizer, MemorySanitizer, leak detection; what each turns from silent corruption into a crash; the performance cost | Fuzz with and without sanitizers; compare findings and throughput |
| 5.4 Scheduling and energy | Coverage-based greybox fuzzing as a Markov chain (AFLFast, CCS 2016), power schedules, seed prioritisation, plateaus | Compare two schedules on one target over equal budgets, 10 trials each |
| 5.5 Triage | Deduplication (and why stack-hash deduplication over-counts), minimisation, reproducers, crash-to-bug mapping, filing a report a maintainer can act on | Triage 50 crashes into unique bugs; justify your deduplication method |

**Check your understanding:** (1) Why can two fuzzers with identical coverage find different bugs? (2) Why are sanitizers part of the oracle rather than an optimisation? (3) Why is crash count a biased estimator of bug count?

### Chapter 6 · Fuzzing beyond memory safety (week 7)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Managed and safe languages | Go's native fuzzing, `cargo-fuzz` and `arbitrary` in Rust, Jazzer for the JVM, Atheris for Python; what the oracle becomes when memory safety is given | Fuzz a Go or Rust library with a property, not just a panic check, as the oracle |
| 6.2 Logic bugs | Differential and metamorphic oracles inside the fuzzing loop, invariant checking, assertion-rich builds, round-trip properties (parse–serialise–parse) | Add a round-trip and an invariant oracle to one harness; report new finds |
| 6.3 Stateful and protocol fuzzing | AFLNet-style state-aware protocol fuzzing, message grammars, session replay, kernel and syscall fuzzing with syzkaller and the syzbot pipeline | Fuzz one protocol implementation statefully; or triage three syzbot reports |
| 6.4 Engines and compilers | JavaScript engine fuzzing with semantics-aware generation (Fuzzilli), JIT differential testing, compiler fuzzing as a differential problem (with [CSG302](../../../computer_science_general/year_3/CSG302_compiler_construction/README.md)) | Run a generative engine fuzzer briefly; explain how it stays semantically valid |
| 6.5 Symbolic help | Concolic execution and whitebox fuzzing (SAGE, CACM 2012), hybrid fuzzing (Driller, NDSS 2016), constraint-solving cost, where symbolic execution still pays | Use a concolic tool to pass one hard branch your fuzzer could not |

**Check your understanding:** (1) In a memory-safe language, what is your fuzzer's oracle? (2) Why does protocol fuzzing need state awareness? (3) When is symbolic execution worth its cost compared with more fuzzing time?

### Chapter 7 · AI in this field, measured (week 8)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Generated harnesses | The OSS-Fuzz-Gen pattern: models write fuzz targets, build errors are repaired automatically, coverage is the acceptance signal; the published results and CVE-2024-9143 | Generate and repair harnesses for 5 libraries; report build and coverage success rates |
| 7.2 Model-driven generation | Fuzz4All (ICSE 2024) for universal fuzzing; TitanFuzz-style zero-shot fuzzing of deep-learning libraries (ISSTA 2023); LLM-guided protocol fuzzing (NDSS 2024) | Reproduce one of these on a small target within your budget |
| 7.3 Agents that hunt bugs | Google's Big Sleep agent and its reported discovery of a real SQLite vulnerability (November 2024); what the agent contributed and what the harness did | Read the primary account; list exactly which steps were automated |
| 7.4 Evaluating the claims | Applying the Klees checklist to AI-fuzzing papers; cost per bug including model spend; contamination when the target's bugs are public | Re-evaluate one claim from 7.2 under the checklist; report what changes |

**Check your understanding:** (1) Why is coverage the right acceptance signal for a generated harness? (2) What contamination risk applies when fuzzing a library whose historical bugs are in the training data? (3) What would a fair comparison between an AI-assisted and a classical fuzzer look like?

### Chapter 8 · Lightweight formal methods in industry (week 9)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 The AWS practice | TLA+ and P for designs, Dafny and SMT-based policy analysis for code and configuration, property-based testing and simulation for implementations (CACM, Jun 2025) | Read the paper; map each technique onto a system you have tested |
| 8.2 Validating a storage node | How S3's key-value node was validated: reference models, conformance checking, fault injection, continuous execution in CI (SOSP 2021) | Build a reference model for one component and conformance-test it |
| 8.3 Deterministic simulation testing | FoundationDB's simulation approach, TigerBeetle's deterministic testing, commercial autonomous-testing platforms; single-threaded determinism, time control, fault injection, replayable seeds | Make one small service deterministically simulatable; replay a failing seed |
| 8.4 Specifications as test generators | Model-based test generation from a formal model, trace validation of logs against a specification, refinement as a testing relation (with [CSG401](../../../computer_science_general/year_4/CSG401_formal_methods_and_program_verification/README.md)) | Generate tests from a small TLA+ or P model; validate real logs against it |

**Check your understanding:** (1) Why does determinism matter more than speed for a simulator? (2) What does conformance checking against a reference model give you that assertions do not? (3) How do you keep a model honest as the implementation changes?

### Chapter 9 · Verification at scale, from a tester's seat (week 10)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Bounded verification as testing | Bounded model checking (CBMC), Kani harnesses for Rust, exhaustive small-scope testing, the small-scope hypothesis | Prove a property for all inputs up to a bound; state exactly what you proved |
| 9.2 Proof in a pipeline | Proofs and bounded proofs in CI, the Rust standard-library verification challenge, cost and maintenance of proof artefacts | Add a bounded proof to a CI pipeline; measure its runtime |
| 9.3 Where proof beats testing and where it does not | Specification cost, the trusted computing base, what a passing proof does not cover; choosing a technique by risk | Write the technique-selection memo for three components of one system |
| 9.4 Combining the ladder | Property tests to find the specification, fuzzing for the unexpected, bounded proof for the core, monitoring for everything else | Design the combined assurance plan for your project target |

**Check your understanding:** (1) What does a bounded proof say about inputs beyond the bound? (2) Which component of your target deserves a proof, and why that one? (3) Why is the specification, not the proof, the expensive part?

### Chapter 10 · Running the experiments (week 11)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Experiment design | Trials, budgets, identical seeds and hardware, warm-up, variance across runs, confidence intervals, non-parametric tests for bug counts, pre-registering the analysis | Write your P2 protocol and commit it before running anything |
| 10.2 Compute on a budget | Running meaningful fuzzing campaigns on free or cheap compute; CPU-hours as the unit; what you can and cannot conclude from 24 CPU-hours | Replan your experiment for one-tenth of the compute; state what you lose |
| 10.3 Honest reporting | Bugs over crashes, per-trial data published, negative results reported, cost disclosed, threats to validity | Publish your raw per-trial data alongside the summary |
| 10.4 Artifacts | Containerised reproduction, seeds and corpora archived, one-command replication, artifact-evaluation checklists | Hand your artifact to a classmate who must reproduce your headline number | 

**Check your understanding:** (1) Why are bug counts usually analysed with non-parametric tests? (2) What conclusion is honest from a short campaign on one target? (3) What is in your artifact that the paper cannot contain?

### Chapter 11 · Disclosure and upstreaming (week 12)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Responsible disclosure | Coordinated disclosure timelines, where to report (project security policy, OSS-Fuzz, distribution security teams, CERT-In for Indian exposure), CVE requests, what not to publish and when | Write the disclosure plan for your most serious finding |
| 11.2 Reports maintainers act on | Minimised reproducer, environment, sanitizer output, impact assessment, no weaponised payload, suggested fix and a regression test | File one real report upstream (where the project accepts reports) |
| 11.3 Contributing back | Upstreaming harnesses to OSS-Fuzz, properties to a project's test suite, oracles to SQLancer-like tools, Hypothesis strategies | Open one pull request to a public project with your test artefact |
| 11.4 The community | ICSE, FSE, ISSTA, ASE for testing research; USENIX Security, NDSS, CCS for fuzzing and security; artifact tracks and workshops that accept student work | Pick your target venue and read its artifact and submission requirements |

**Check your understanding:** (1) Why does a minimised reproducer matter more than a long explanation? (2) What is the difference between a bug report and an advisory? (3) What does upstreaming a harness buy a project forever?

### Chapter 12 · Paper, artifact, talk (weeks 13–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 12.1 Structure | Claim, contributions, method, evaluation, threats to validity, related work, limitations; the abstract written last (with [RES501](../../../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md)) | Draft the paper in the venue's template |
| 12.2 Figures | Coverage-over-time with confidence bands, bugs-found tables with per-trial data, no single-run curves | Rebuild your main figure three ways; justify the one you keep |
| 12.3 Internal review | A mock programme committee; responding to referee reports without defensiveness | Referee two classmates' papers; respond to the reports on yours |
| 12.4 The talk | A 12-minute talk, one-slide claim, the hostile question | Present to the panel |

**Check your understanding:** (1) What is your paper's single claim? (2) Which threat to validity would a referee raise first? (3) What would you cut to save a page?

## Weekly rhythm

| Week | Chapter | Seminar | Lab / deliverable |
|---|---|---|---|
| 1 | 1 | Klees et al. and evaluation standards | Referee report 0 (calibration, AI off) |
| 2 | 2 | QuickCheck and modern property testing | Lab 1 · Generators, shrinking, property kinds |
| 3 | 3 | Stateful testing and Elle | Lab 2 · Stateful model test with faults; **P1 due** |
| 4 | 4 | Csmith, EMI and SQLancer | Lab 3 · Differential and metamorphic oracles |
| 5 | 5 | AFL++ and libFuzzer mechanics | Lab 4 · Harness, seeds, sanitizers |
| 6 | 5 | Schedules, plateaus, triage | Lab 5 · Two schedules, 10 trials each; referee report 1 |
| 7 | 6 | Fuzzing in safe languages; syzkaller | Lab 6 · Property-oracle fuzzing in Go or Rust |
| 8 | 7 | AI-assisted fuzzing claims | Lab 7 · Generated harnesses; claim re-evaluation |
| 9 | 8 | AWS practices and S3 validation | Lab 8 · Reference model and conformance test; **P2 protocol** |
| 10 | 9 | Bounded proofs in a pipeline | Lab 9 · Bounded proof in CI; referee report 2 |
| 11 | 10 | Experiment craft | Lab 10 · Cross-reproduction with a classmate; **P2 due** |
| 12 | 11 | Disclosure and upstreaming | Upstream report or pull request filed |
| 13 | 12 | Mock programme committee | Paper draft circulated |
| 14 | 12 | Talks | **P3 due** (paper + artifact + talk) |
| 15 | Review | Oral examination | Final oral (AI off): technique selection and evaluation critique |

## Working with AI in this course

- **Use AI for:** writing and repairing fuzz harnesses (that is itself a studied technique here); generating candidate properties and generators that you then measure; explaining a sanitizer report or an unfamiliar crash; plotting and LaTeX; translating a harness between languages; triaging a large crash set into clusters you verify.
- **Do without AI (drills):** every referee report; the experiment protocol and the statistics; the deduplication and triage judgement; the choice of properties and oracles for your own target; the disclosure decisions; the final oral. A result you cannot defend line by line is not yours.
- **Verify AI output by:** checking that every generated harness actually exercises the API it claims (coverage, not compilation, is the evidence); running every property against planted faults to prove it constrains behaviour; verifying each citation exists and says what you claim; re-running every number from raw per-trial data; having a classmate reproduce your headline result from the artifact alone.
- **Where AI still fails here (show it):** your notebook must report measured rates. Expected, and worth confirming yourself: harnesses that compile but fuzz nothing (no reachable API surface, inputs discarded); properties that no mutant can violate; "fixed" harnesses that disable the sanitizer or catch the exception the fuzzer was meant to find; invented library APIs; crash triage that merges distinct bugs or splits one bug into dozens; and confident citations to papers that do not exist. Published anchors for comparison: the OSS-Fuzz-Gen results (coverage added, 26 vulnerabilities, CVE-2024-9143) show what filtered generation achieves, and the Klees checklist shows how easily an unfiltered comparison misleads.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Seminar participation, presentations and research notebook | 15% |
| Referee reports (3, AI off) | 15% |
| Labs (10) | 15% |
| P1 · Property and oracle study | 10% |
| P2 · Fuzzing or PBT evaluation, reproduced | 20% |
| P3 · Extension paper, artifact and talk | 25% |

**Mastery gate.** You pass when you can: (1) find and responsibly report a real bug in an open-source project with a property test, a differential oracle or a fuzzer, with a minimised reproducer a maintainer accepts; **or** reproduce a published result in this area within its stated error and extend it in a workshop-quality short paper; (2) run and defend an evaluation that satisfies the Klees et al. criteria — multiple trials, identical budgets and seeds, statistical comparison, real-bug benchmark, per-trial data published; (3) with AI off, given an unfamiliar system and its risks, write the technique-selection memo (property tests, fuzzing, simulation, bounded proof, monitoring) with the reasoning for each component in 60 minutes; (4) referee an unseen paper in this area in 90 minutes with a report that names the one experiment that would settle its claim.

## Industry reality

The people paid for this work are in security and platform teams at cloud providers and large product companies, in database and infrastructure companies (where Jepsen-style testing and deterministic simulation are competitive features), in language and compiler teams, in chip and firmware verification, at specialist testing-tool companies, and in research labs. The public evidence of competence is unusually clear in this field: a merged OSS-Fuzz harness, a bug credited in a project's changelog, a CVE you reported, a Hypothesis strategy upstreamed, a reproduction of a published comparison. In India the demand concentrates in global capability centres of cloud and security vendors, in product companies with serious infrastructure, and in graduate research groups; an open record of found-and-reported bugs travels across all of them. The major's own flagship and this seminar's P3 are designed to be that record.

**Interview questions from this course**

1. *When would you reach for property-based testing instead of example tests?* Strong answer: when the input space is large and a property is cheaper to state than the cases; for round trips, invariants, model equivalence and metamorphic relations; notes that generators and shrinking are the real work, and that a property nothing can violate is worthless.
2. *How would you fuzz this library?* Strong answer: identify the input surface, write a harness with a meaningful oracle (sanitizers plus invariants or a differential reference), seed from real inputs, add a dictionary or a structured generator, run with sanitizers, measure coverage over time across trials, triage with minimisation, and upstream the harness.
3. *A vendor says their fuzzer is 3× better. How do you check?* Strong answer: equal budgets, identical seeds and hardware, many trials, a real-bug benchmark rather than crash counts, statistical comparison with intervals, published per-trial data; cites the Klees criteria.
4. *How would you test a distributed key-value store?* Strong answer: stateful property tests against a model, history checking against a consistency model with injected faults (partitions, pauses, clock skew), deterministic simulation with replayable seeds, lightweight formal specification of the design, and production monitoring; names what each layer can and cannot catch.
5. *You found a memory-corruption bug in a popular library. What now?* Strong answer: minimise the reproducer, assess impact, follow the project's security policy with coordinated disclosure, avoid publishing a weaponised reproducer, request a CVE where appropriate, offer a regression test and a harness, and respect the agreed timeline.

## Resources (free first)

- **Evaluation standards:** Klees, Ruef, Cooper, Wei and Hicks, "Evaluating Fuzz Testing" (CCS 2018) — https://arxiv.org/abs/1808.09700 ; [FuzzBench](https://google.github.io/fuzzbench/) ; [Magma benchmark](https://hexhive.epfl.ch/magma/) ; [Defects4J](https://github.com/rjust/defects4j).
- **Property-based testing:** [Hypothesis](https://hypothesis.readthedocs.io/) (including [stateful testing](https://hypothesis.readthedocs.io/en/latest/stateful.html)) ; [QuickCheck (Haskell)](https://hackage.haskell.org/package/QuickCheck) ; [jqwik](https://jqwik.net/) ; [fast-check](https://fast-check.dev/) ; [proptest](https://proptest-rs.github.io/proptest/) ; John Hughes, "How to specify it! A guide to writing properties of pure functions" (2019) ; Claessen and Hughes, "QuickCheck" (ICFP 2000) ; Lampropoulos, Hicks and Pierce, "Coverage Guided, Property Based Testing" (OOPSLA 2019) ; Groce et al., "Swarm Testing" (ISSTA 2012).
- **Fuzzing:** Zeller, Gopinath, Böhme, Fraser and Holler, [*The Fuzzing Book*](https://www.fuzzingbook.org/) (free) ; [AFL++](https://aflplus.plus/) ; [libFuzzer](https://llvm.org/docs/LibFuzzer.html) ; [honggfuzz](https://github.com/google/honggfuzz) ; [OSS-Fuzz](https://google.github.io/oss-fuzz/) and [OSS-Fuzz-Gen](https://github.com/google/oss-fuzz-gen) ; [syzkaller](https://github.com/google/syzkaller) and [syzbot](https://syzkaller.appspot.com/) ; [Fuzzilli](https://github.com/googleprojectzero/fuzzilli) ; [Go fuzzing](https://go.dev/doc/fuzz/) ; [cargo-fuzz](https://rust-fuzz.github.io/book/) ; [Jazzer](https://github.com/CodeIntelligenceTesting/jazzer) ; [Atheris](https://github.com/google/atheris) ; [Clang sanitizers](https://clang.llvm.org/docs/index.html).
- **Differential and database testing:** [SQLancer](https://github.com/sqlancer/sqlancer) ; [Csmith](https://github.com/csmith-project/csmith) and [its PLDI 2011 paper](https://users.cs.utah.edu/~regehr/papers/pldi11-preprint.pdf) ; [C-Reduce](https://github.com/csmith-project/creduce) ; Le, Afshari and Su, "Compiler validation via equivalence modulo inputs" (PLDI 2014).
- **Consistency and distributed testing:** [Jepsen](https://jepsen.io/analyses) reports ; [Elle](https://github.com/jepsen-io/elle) and Kingsbury and Alvaro, "Elle: Inferring Isolation Anomalies from Experimental Observations" (VLDB 2020) — https://arxiv.org/abs/2003.10554 ; [FoundationDB testing documentation](https://apple.github.io/foundationdb/testing.html) ; [TigerBeetle's deterministic testing writing](https://docs.tigerbeetle.com/).
- **Lightweight formal methods:** [Brooker and Desai, "Systems Correctness Practices at Amazon Web Services" (CACM, Jun 2025)](https://cacm.acm.org/practice/systems-correctness-practices-at-amazon-web-services/) ; [Bornholt et al., "Using lightweight formal methods to validate a key-value storage node in Amazon S3" (SOSP 2021)](https://www.amazon.science/publications/using-lightweight-formal-methods-to-validate-a-key-value-storage-node-in-amazon-s3) ; [Kani](https://model-checking.github.io/kani/) ; [Verus](https://verus-lang.github.io/verus/guide/) ; [CBMC](https://www.cprover.org/cbmc/) ; [verify-rust-std](https://github.com/model-checking/verify-rust-std) ; [TLA+](https://lamport.azurewebsites.net/tla/tla.html) and [P](https://p-org.github.io/P/).
- **AI-assisted fuzzing:** [Google, "Leveling Up Fuzzing"](https://security.googleblog.com/2024/11/leveling-up-fuzzing-finding-more.html) ; Xia et al., "Fuzz4All: Universal Fuzzing with Large Language Models" (ICSE 2024) ; Deng et al., "Large Language Models are Zero-Shot Fuzzers" (ISSTA 2023) ; Meng et al., "Large Language Model guided Protocol Fuzzing" (NDSS 2024).
- **Paid, optional:** Andreas Zeller, *Why Programs Fail* ; Ammann and Offutt, *Introduction to Software Testing*.

## Sources

All checked October 2026.

- Klees, Ruef, Cooper, Wei and Hicks, "Evaluating Fuzz Testing" (CCS 2018) — https://arxiv.org/abs/1808.09700
- Google Open Source Security Team, "Leveling Up Fuzzing: Finding more vulnerabilities with AI" (20 Nov 2024; 370,000+ lines of coverage across 272 projects, 26 vulnerabilities, CVE-2024-9143) — https://security.googleblog.com/2024/11/leveling-up-fuzzing-finding-more.html
- Brooker and Desai, "Systems Correctness Practices at Amazon Web Services" (CACM, Jun 2025) — https://cacm.acm.org/practice/systems-correctness-practices-at-amazon-web-services/
- Bornholt et al., "Using lightweight formal methods to validate a key-value storage node in Amazon S3" (SOSP 2021) — https://www.amazon.science/publications/using-lightweight-formal-methods-to-validate-a-key-value-storage-node-in-amazon-s3
- Kingsbury and Alvaro, "Elle: Inferring Isolation Anomalies from Experimental Observations" (VLDB 2020) — https://arxiv.org/abs/2003.10554 ; Jepsen analyses — https://jepsen.io/analyses
- Yang, Chen, Eide and Regehr, "Finding and Understanding Bugs in C Compilers" (Csmith, PLDI 2011) — https://users.cs.utah.edu/~regehr/papers/pldi11-preprint.pdf
- Foster et al., "Mutation-Guided LLM-based Test Generation at Meta" (ACH, arXiv 2501.12862) — https://arxiv.org/abs/2501.12862
- Zeller, Gopinath, Böhme, Fraser and Holler, *The Fuzzing Book* — https://www.fuzzingbook.org/
- OSS-Fuzz — https://google.github.io/oss-fuzz/ ; OSS-Fuzz-Gen — https://github.com/google/oss-fuzz-gen ; FuzzBench — https://google.github.io/fuzzbench/
- SQLancer — https://github.com/sqlancer/sqlancer ; syzkaller — https://github.com/google/syzkaller
- AWS verify-rust-std challenge — https://github.com/model-checking/verify-rust-std

Cited by title, authors and venue without a URL because the exact stable link could not be confirmed at the time of writing: Claessen and Hughes, "QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs" (ICFP 2000); Claessen et al., "Finding Race Conditions in Erlang with QuickCheck and PULSE" (ICFP 2009); Hughes, "How to specify it!" (2019); Lampropoulos, Hicks and Pierce, "Coverage Guided, Property Based Testing" (OOPSLA 2019); Groce et al., "Swarm Testing" (ISSTA 2012); Le, Afshari and Su, "Compiler validation via equivalence modulo inputs" (PLDI 2014); Rigger and Su's three SQLancer oracle papers (pivoted query synthesis, query partitioning, and non-optimizing reference engine construction, 2020); Böhme, Pham and Roychoudhury, "Coverage-based Greybox Fuzzing as Markov Chain" (AFLFast, CCS 2016); Pham, Böhme and Roychoudhury, "AFLNet" (ICST 2020); Godefroid, Levin and Molnar, "SAGE: Whitebox Fuzzing for Security Testing" (CACM 2012); Stephens et al., "Driller" (NDSS 2016); Fioraldi et al., "AFL++" (WOOT 2020); Hazimeh, Herrera and Payer, "Magma" (SIGMETRICS 2020); Xia et al., "Fuzz4All" (ICSE 2024); Deng et al., "Large Language Models are Zero-Shot Fuzzers" (ISSTA 2023); Meng et al., "Large Language Model guided Protocol Fuzzing" (NDSS 2024); and Google Project Zero's account of the Big Sleep agent finding an SQLite vulnerability (November 2024).

_Last reviewed: 2026-10_
