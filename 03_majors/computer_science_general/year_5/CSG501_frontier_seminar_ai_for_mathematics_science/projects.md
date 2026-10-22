# CSG501 · Labs and projects

Everything in this seminar lives in one public repository per student: the research notebook (dated, including negative results), every lab, the artifacts for P1–P3, and a `make reproduce` target that regenerates every number in your paper. Environments are pinned (lockfile plus container image), seeds are fixed and recorded, hardware and wall-clock cost are logged for every run, and any API-model run records the model name, version string, date, parameters and cost. Proof artifacts build from a clean checkout and CI fails on `sorry`, `admit` or an unexpected axiom. Referee reports and problem selection are written without AI.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Generate-score-keep | Build a FunSearch-style loop (model proposes programs, an exact scorer ranks them, a population keeps the best) on a small combinatorial or heuristic problem; compare against a classical baseline (random search, simulated annealing, SAT/SMT or integer programming) | Code, the scorer, 20 runs with seeds, a table of best-found scores for your loop and the baseline with confidence intervals, and the token and rupee cost per run | 8 h |
| 2 · Formalization and search time | Formalize three mathematical statements in Lean 4 using Mathlib; log the time spent searching for lemmas versus writing proofs | The Lean files, a time log per statement, and the three Mathlib lemmas that were hardest to find and why | 6 h |
| 3 · Prover audit | Run an available machine prover or assistant on 30 provided lemmas, 5 of which are subtly mis-stated; audit every claimed success | Audit table (statement fidelity, axioms, banned tactics, changed definitions), success rate before and after audit, and the mis-statements you caught | 6 h |
| 4 · Verified reproduction of a construction | Reproduce one published discovered artifact (a small matrix-multiplication scheme, a sorting network, a construction from a search paper) and verify it exactly rather than statistically | The artifact, an exact checker you wrote first, and the verification output | 6 h |
| 5 · Surrogate versus numerical baseline | On a provided dataset, compare a learned surrogate with a numerical method: accuracy, error growth over the horizon, and cost | Plots with error bars, a table of error at three horizons, and one paragraph on when the surrogate is the right tool | 6 h |
| 6 · Evaluation design | Recompute one published result with error bars; run a power analysis; run one contamination check on a public benchmark and inspect 30 of its items | The recomputation, the smallest difference your budget can detect, the contamination method with its limits, and an item-level problem list | 7 h |
| 7 · Cross-reproduction | Hand your P2 artifact to a classmate and reproduce theirs, each working only from the repository | Both reproduction reports: what ran, what did not, every deviation from the reported number, and the fixes you made to your own artifact afterwards | 5 h |

Three **referee reports** (weeks 1, 5 and 10) are submitted separately: a calibration report on a paper whose public reviews exist, then two on papers assigned in the seminar. Each is at most two pages: claim, evidence, method, what is missing, the one experiment that would settle it, and a recommendation.

## Projects

### P1 · Audited formalization and prover study (L4, ~10 hours)

**Real-world inspiration.** Every published AI-proving result rests on a checker and on human statement review. The AlphaProof work checked proofs in Lean; the Aristotle result required its problem statements to be formalized by hand. The retracted Erdős #333 "solution" shows what happens when nobody checks the literature, and the 8.6% semantic-correctness rate for TLA+ specifications written from prose shows what happens when nobody checks the statement.

**What to build.** Pick a small, coherent set of 12–20 statements in one area (a textbook chapter from CSG301's probability toolkit, a set of lemmas you need for your thesis, or a group of statements from a public conjecture repository). Formalize every statement yourself, in Lean 4, without AI. Then run every prover and assistant you have access to on the formal statements, and audit every claimed proof.

**Acceptance criteria**
- All statements are formalized and compile; each has an English statement beside it, and a classmate signs off that the two agree.
- Every claimed machine proof is audited: axioms printed, `sorry` and `native_decide` checked for, definitions compared against yours, and the result classified (correct, mis-stated, weakened, incomplete, timeout).
- Success rates are reported per tool with the number of attempts and the search budget, not as a single headline number.
- At least one statement is deliberately mis-stated by a classmate in your set; your audit must catch it, and the report says whether it did on the first pass.
- The repository builds from scratch in CI with pinned toolchain versions.

**Stretch goals.** Contribute one statement or proof upstream (Mathlib, Formal Conjectures, or another public development) through its review process; measure how much a retrieval tool improves lemma search time against your Lab 2 baseline.

**What it proves.** You can turn mathematics into something a machine can check, and you can audit machine output rather than trusting it. This is the core skill of formalization and verification work.

### P2 · Reproduction with a runnable artifact (L5, ~25 hours)

**Real-world inspiration.** Reproduction is the unglamorous activity that decides what a field actually knows. ACM's artifact badges exist because papers alone were not enough, and a careful public reproduction is often a stronger job-market signal than a weak original paper (see §7 of the [major learning path](../../README.md)).

**What to build.** Choose one published result in this area and reproduce its headline claim within your compute budget. Good candidates: a search-with-verifier result on a small problem instance; a prover's reported rate on a public benchmark subset; a learned-heuristic improvement in a compiler or solver; a surrogate model's reported error on a public dataset. Agree the target claim and the budget with the instructor in week 7.

**Acceptance criteria**
- The claim being reproduced is quoted verbatim from the paper, with the exact table or figure it comes from.
- Your number is reported with error bars across at least 5 seeds (or the paper's protocol if it specifies more), alongside the paper's number and the difference.
- Every deviation from the paper's setup is listed (model version, hardware, data subset, hyperparameters, budget) with its expected direction of effect.
- The artifact reproduces your headline number with one command, and a classmate reproduces it unaided in Lab 7; their report is included.
- Total cost (compute hours, API spend) is reported.
- If the result does not reproduce, that is an acceptable and fully-credited outcome *when* the investigation is thorough: you must show what you tried, contact the authors with a minimal reproduction, and state what evidence would change your conclusion.

**Stretch goals.** Reproduce a second, independent claim from the same paper; publish the artifact with a DOI (Zenodo or similar) and open an issue or pull request on the original repository with your findings.

**What it proves.** You can establish, rather than assume, what is true in a fast-moving field, and you can produce an artifact other people can run.

### P3 · Extension paper, artifact and talk (L5, portfolio-grade, ~45 hours)

**Real-world inspiration.** This is the shape of a workshop submission, and it is the shape of the first chapter of a thesis. Several of the results read in this seminar began as an extension of someone else's experiment by one careful step.

**What to build.** Extend your P2 result by one honest step and write it up as a short paper (4–8 pages in a real venue's template) with an artifact and a 12-minute talk. The extension must be a question the original paper leaves open, not a cosmetic variation. Examples of acceptable shapes:

- **New domain:** apply the method to a problem it was not tested on, with a classical baseline, and report where it fails.
- **Ablation:** isolate which component carries the result (the model, the scorer, the expert hint, the search budget) with a controlled comparison.
- **Stronger checking:** replace a statistical check with an exact one, or add machine-checked verification of the artifacts the method produces.
- **Better evaluation:** build a leakage-controlled held-out set, re-evaluate the published method on it, and report *pass^k* as well as *pass@k*.
- **A bound or a construction:** prove something small about the method, or improve a construction and verify it exactly.

**Acceptance criteria**
- One clear claim stated in the abstract and supported by the experiments; a contribution list a reviewer can check off.
- Every number has error bars and a stated number of runs; no figure shows a cherry-picked run; the analysis plan was written before the final experiments and is in the repository history.
- A threats-to-validity section naming at least three real threats, including the ones that weaken your own conclusion.
- Related work cites primary sources you have read, with the priority question addressed explicitly: has this been done before, and how did you check?
- A disclosure statement written to a real venue's policy, listing where AI tools were used.
- The artifact runs from a clean clone; `make reproduce` regenerates every number and figure in the paper.
- Two referee reports from classmates and your written response; the mock programme committee's decision recorded, with your revision.
- A 12-minute talk delivered to the panel with questions.

**Stretch goals.** Submit to a real workshop (many ICML, NeurIPS, ICSE, POPL and CAV workshops take short papers, and several run artifact evaluation); report a bug or a documentation error you found in a public research codebase; carry this work forward as the opening chapter of [THS501](../../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md).

**What it proves to an employer or a lab.** A reproduced-and-extended result with a working artifact and a clear paper is the single strongest artefact a graduating student can show a research lab or a PhD committee. It demonstrates the three things they cannot teach quickly: you can read the literature, you can measure honestly, and you can finish.

## Feeds into

- [THS501 Thesis or Capstone I](../../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) and [THS502 Thesis or Capstone II](../../../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md): P3 is designed to become the thesis's first chapter and its artifact.
- [RES501 Research Methods and Scientific Writing](../../../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md) and [RES502 Reading, Reproducing and Extending Papers](../../../../05_shared_years_3_to_5/RES502_reading_reproducing_and_extending_papers/README.md): taken in the same semester; the referee reports and reproduction protocol are shared work.
- The [CSG flagship industry project](../../../../06_career_and_market_readiness/05_industry_projects/CSG_computer_science_general.md): P2 and P3 supply its measurement and write-up discipline.
- Overlap OV11 (AI for Science and Research Engineering), if you take it: `04_overlaps/OV11_ai_for_science_research_engineering/` holds OV11A Scientific Machine Learning and OV11B Research Software Engineering, which go deeper into surrogates and research codebases.
- [CSG401](../../year_4/CSG401_formal_methods_and_program_verification/README.md) and [CSG404](../../year_4/CSG404_programming_language_theory_and_type_systems/README.md): the proof-auditing habits from P1 come from there and should go back into any verification work you do afterwards.

_Last reviewed: 2026-10_
