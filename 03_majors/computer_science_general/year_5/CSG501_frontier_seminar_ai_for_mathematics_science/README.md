# CSG501 · Frontier Seminar: AI for Mathematics, Science and Theory

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 5 · 9 | 4 (≈ 120 hours) | L4 → L5 | [CSG401](../../year_4/CSG401_formal_methods_and_program_verification/README.md), [CSG403](../../year_4/CSG403_quantum_computing_for_computer_scientists/README.md) | [THS501](../../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) → [THS502](../../../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md); taken with [RES501](../../../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md) and [RES502](../../../../05_shared_years_3_to_5/RES502_reading_reproducing_and_extending_papers/README.md) |

Part of the [Computer Science (Theory, Systems and Research) major](../../README.md). This is the major's final course and its only seminar. There are no lectures to sit through passively: every week you read primary sources, present one, referee another, and run code. The subject is the fastest-moving research area that touches this major — machines that search for mathematical constructions, write machine-checked proofs, discover algorithms, and generate scientific hypotheses — and the discipline the subject demands: reproduce before you believe, check before you publish.

## Why this course matters now

Between 2023 and 2026 this stopped being speculation. FunSearch found larger cap sets than were previously known by searching over programs with an automatic scorer ([*Nature*, Dec 2023](https://www.nature.com/articles/s41586-023-06924-6)). AlphaGeometry solved olympiad geometry by pairing a language model with a symbolic engine ([*Nature*, Jan 2024](https://www.nature.com/articles/s41586-023-06747-5)). AlphaProof reached one point below a gold medal at IMO 2024 with every proof checked in Lean ([*Nature*, 12 Nov 2025](https://www.nature.com/articles/s41586-025-09833-y)), and in July 2025 Gemini Deep Think reached gold-medal standard in natural language while Harmonic's Aristotle produced Lean-verified solutions to five of six problems ([arXiv 2510.01346](https://arxiv.org/abs/2510.01346)). AlphaEvolve found a 48-multiplication algorithm for 4×4 complex matrices ([arXiv 2506.13131](https://arxiv.org/abs/2506.13131)), and a team including Terence Tao applied it to 67 problems, matching most best-known constructions and improving several — best when guided by experts ([arXiv 2511.02864](https://arxiv.org/abs/2511.02864)). Open problems from the Erdős database began to fall, with one claimed solution retracted when a 1977 paper by Erdős himself turned up, and a May 2026 counterexample to the 1946 unit distance conjecture improved by human mathematicians within weeks ([Quanta, 3 Aug 2026](https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/)). At the same time, the hard limits are measured and published: the best of 30 models wrote semantically correct TLA+ specifications 8.6% of the time ([arXiv 2606.05792](https://arxiv.org/abs/2606.05792)), verified-program success collapses from simple functions to real algorithms ([AlgoVeri, arXiv 2602.09464](https://arxiv.org/abs/2602.09464)), and the maintainer of the Erdős problems database said of much AI-generated output: "No human has read it, and no human is going to read it." Exploration has become cheap; checking has not. This seminar trains you to be the person who checks.

## Learning outcomes

By the end you can:

1. **Read** a frontier paper in this area in one sitting at three levels of depth and **state** precisely what it claims, measures and assumes.
2. **Write** a referee report that separates the claim, the evidence, the method and the hype, and **defend** it in discussion.
3. **Reproduce** a published result within its stated error, with pinned environments, fixed seeds and a public artifact.
4. **Build** a search-plus-verifier loop (a generator proposing candidates and an automatic checker scoring them) and **analyse** why it succeeds or fails on your problem.
5. **Formalize** a mathematical statement in Lean 4 and **audit** a machine-produced proof for statement fidelity, hidden axioms and changed definitions.
6. **Design** an evaluation that cannot be gamed: held-out sets, contamination checks, *pass@k* versus *pass^k*, error bars and pre-registered analysis.
7. **Judge** an AI-for-science claim (structure prediction, materials, weather, simulation surrogates) against its own validation protocol.
8. **Explain** the literature-integrity problems this field creates (unread preprints, retractions, benchmark contamination, review overload) and **follow** the disclosure norms of the venues you submit to.
9. **Produce** a workshop-quality short paper that reproduces and extends one published result, with an artifact that someone else can run.

## Chapters and lessons

The semester has 14 weeks. Each week has a **primary reading** (one or two papers), a **presenter** (rotating), a **referee** (a different student each week) and a **lab**: code you run, not slides you watch.

### Chapter 1 · How to run this seminar (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Reading at three depths | Keshav's three-pass method; separating claim, method, evidence and framing; reading the appendix and the artifact first for empirical papers | Three-pass read of one assigned paper; produce the one-page summary template the seminar will use all semester |
| 1.2 Refereeing | What reviewers at ICML, NeurIPS, POPL and *Nature*-family journals actually check; writing a report that is useful rather than hostile; conflict of interest and confidentiality | Write a referee report on a paper whose public reviews exist (OpenReview), then compare with the real ones |
| 1.3 Reproduction standards | ACM's Artifacts Available / Evaluated / Reproduced badges; pinned environments, seeds, hardware disclosure, cost disclosure | Set up the seminar artifact template: lockfiles, container, seed control, a `make reproduce` target |
| 1.4 The research notebook | Dated log of every run, every parameter and every negative result; why negative results are the main output of most weeks | Open your notebook; it is graded at weeks 7 and 14 |

**Check your understanding:** (1) What can you learn from a paper's artifact that the paper never says? (2) Which part of a referee report does an author actually act on? (3) Why is a negative result worth logging in detail?

### Chapter 2 · Search with a verifier: the central pattern (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Generate, score, keep | FunSearch's loop: an LLM proposes programs, an evaluator scores them, a population keeps the best; why the scorer must be exact and cheap | Reimplement a FunSearch-style loop on a small combinatorial problem with a hand-written scorer |
| 2.2 Evolutionary code search | AlphaEvolve's structure; prompt and population design; expert guidance as the main variable in the 67-problem study | Run your loop with and without a human-written hint; measure the difference |
| 2.3 Where it works | Problems with cheap exact scorers (constructions, heuristics, kernels) versus problems whose scorer is the hard part | Classify 10 problems from CSG301 and CSG302 by scorer cost; pick one for Lab 2 |
| 2.4 Honest baselines | Random search, simulated annealing, SAT/SMT, integer programming; the baseline a search paper must beat | Beat or fail to beat a classical baseline on your problem, and report which |

**Check your understanding:** (1) Why is the evaluator, not the model, the limiting component of this pattern? (2) What makes a "new construction" new rather than rediscovered? (3) Which classical method would you try first, and why?

### Chapter 3 · Formal mathematics and proof assistants at scale (weeks 3–4)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Mathlib as infrastructure | How a shared formal library is organised, reviewed and maintained; searching it; type classes and coercions as the real difficulty | Formalize three statements using existing Mathlib lemmas; record search time per statement |
| 3.2 Autoformalization | Prose → formal statement; why the statement is the weak point; back-translation and human review as checks | Formalize 5 textbook lemmas by hand, then compare with an AI's versions and classify every difference |
| 3.3 Machine proving | Tactic prediction with retrieval (LeanDojo), reinforcement learning against a checker (AlphaProof, DeepSeek-Prover), agentic provers (Aristotle); search budgets and cost | Run an available prover on 30 lemmas; audit every claimed success as in CSG401's Lab 10 |
| 3.4 Collaborative formalization | Large distributed Lean projects (for example Terence Tao's Equational Theories Project and the Fermat's Last Theorem formalization effort); DeepMind's Formal Conjectures repository; how tasks are split and reviewed | Contribute one statement or proof to a public repository through its review process |
| 3.5 What a machine proof is worth | The trusted computing base, `#print axioms`, `native_decide`, statement review; why a verified proof of the wrong statement is worthless | Audit a provided proof file with a planted mis-statement and a hidden axiom; report both |

**Check your understanding:** (1) Why does a proof checker make reinforcement learning work here when it fails for prose proofs? (2) What is the human bottleneck in a large formalization project? (3) Why is "it compiles in Lean" not the end of review?

### Chapter 4 · AI on open problems: the record so far (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 The Erdős episode | The #333 retraction (a 1977 solution existed), #728 solved with an AI model and checked in Lean, a reported 9 of 353 problems resolved autonomously, and the unit distance counterexample of May 2026 | Reconstruct the timeline from primary sources; list every point where a human caught an error |
| 4.2 Literature search as the bottleneck | Why "new" results are often rediscoveries; tools and their failure modes; how mathematicians check priority | Take a claimed new result and attempt a priority search; document your method |
| 4.3 Human-machine division of labour | What the published accounts say experts contributed: problem choice, definitions, hints, verification, write-up | Interview protocol: write the 8 questions you would ask an author about their workflow |
| 4.4 Competitions as measurement | IMO, Putnam-style benchmarks, the AI Mathematical Olympiad prize, FrontierMath; what a competition result does and does not predict about research | Argue both sides of "olympiad performance predicts research ability" with evidence |

**Check your understanding:** (1) Why did the #333 retraction happen, and what process would have prevented it? (2) What does an expert-guided result tell you about an unguided system? (3) Which competition result would change your own research plans?

### Chapter 5 · Discovering algorithms and heuristics (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Learned constructions | AlphaTensor's matrix-multiplication algorithms (*Nature*, 2022) and AlphaDev's sorting routines (*Nature*, 2023); what was new and what was engineering | Reproduce one small published construction and verify it exactly, not statistically |
| 5.2 Learned heuristics inside systems | MLGO in LLVM, learned query optimizers and index structures, branching heuristics in solvers; the safety rule: learn the choice, never the rewrite | Replace one heuristic in a solver or compiler pass with a learned one; measure, then show correctness is unaffected |
| 5.3 Algorithm engineering competitions | The PACE challenge and the SAT Competition as honest measurement; reproducible benchmarking rules | Enter a past PACE or SAT instance set; report against the published results |
| 5.4 Verifying discovered artifacts | Exact checking of a discovered algorithm (link to [CSG401](../../year_4/CSG401_formal_methods_and_program_verification/README.md) and [CSG404](../../year_4/CSG404_programming_language_theory_and_type_systems/README.md)); differential testing; proof obligations | Write the checker for your Lab 5 artifact before you run the search |

**Check your understanding:** (1) Why is a discovered algorithm's correctness proof separate from the search that found it? (2) Why is a learned branching heuristic safe where a learned rewrite rule is not? (3) What does "state of the art" require you to measure?

### Chapter 6 · AI for the sciences, judged by a computer scientist (weeks 7–8)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Structure prediction | AlphaFold 2 (*Nature*, 2021) and AlphaFold 3 (*Nature*, 2024); CASP as a blind evaluation; what "accuracy" means per residue and per complex; the 2024 Nobel Prize in Chemistry | Read the CASP evaluation protocol; explain why a blind competition changes the evidence |
| 6.2 Materials and chemistry | Large-scale candidate generation (GNoME, *Nature*, 2023) and the gap between a predicted structure and a synthesised material; independent critiques | Trace one predicted candidate to its experimental status |
| 6.3 Weather and simulation surrogates | GraphCast (*Science*, 2023) and GenCast (*Nature*, 2024); operational verification against physical models; neural PDE surrogates and their error growth | Compare a surrogate's error growth with a numerical baseline on a provided dataset |
| 6.4 Scientific machine learning | Physics-informed and operator-learning methods, conservation laws as constraints, uncertainty quantification (deeper in overlap OV11A) | Add a conservation constraint to a surrogate; measure the change in long-horizon error |
| 6.5 Reading a science claim as an engineer | The validation protocol, the held-out set, the baseline, the cost, the reproduction status | Referee one AI-for-science paper using only its own validation protocol |

**Check your understanding:** (1) Why is a blind competition stronger evidence than a held-out test set the authors chose? (2) What question would you ask before believing a "discovered N new materials" headline? (3) Why do surrogate errors grow, and how should a paper report that?

### Chapter 7 · Evaluation that cannot be gamed (week 9)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Contamination | Training-set leakage, benchmark saturation, canaries, held-out and private sets, time-split evaluation | Test one public benchmark for leakage signals; report the method and the limits of your test |
| 7.2 Construct validity | What a benchmark actually measures; known label errors in popular benchmarks; why a single aggregate number misleads | Inspect 30 items of a benchmark in your area; report item-level problems |
| 7.3 Statistics | *pass@k* versus *pass^k*; variance across seeds and samplers; bootstrap confidence intervals; power analysis before you run; multiple-comparison discipline | Recompute a published result with error bars; state the smallest difference your budget can detect |
| 7.4 Research-ability benchmarks | Agent benchmarks for research and engineering work (for example METR's RE-Bench, and OpenAI's MLE-bench and PaperBench); their cost, ceiling effects and human baselines | Read one such benchmark's design and list three ways a system could score well without the underlying ability |

**Check your understanding:** (1) Why does *pass^k* matter more than *pass@k* for a tool you would deploy? (2) What is the cheapest contamination check you can actually run? (3) Why must a power analysis come before the experiment?

### Chapter 8 · Research integrity in a flooded literature (week 10)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Volume and review | Submission growth, reviewer load, desk rejection and moderation policies (arXiv's 2025 change of practice for review articles and position papers in its CS category); what this does to quality signals | Write the review-triage policy you would adopt as a workshop chair |
| 8.2 Unread output | The "no human has read it" problem; AI-generated papers and proofs; retraction mechanics; how a community self-corrects | Find a retracted or corrected result in your area and reconstruct how the error was caught |
| 8.3 Disclosure norms | Conference policies on LLM use for authors and reviewers; ACM's authorship policy; what must be disclosed, what is forbidden, what is normal | Write the disclosure paragraph for your own seminar paper, to the policy of a real venue |
| 8.4 Plagiarism, priority and credit | Citation ethics, idea provenance, acknowledging an assistant's contribution without crediting it as an author, co-authorship conventions | Audit your paper's related-work section against the primary sources |

**Check your understanding:** (1) Which signal of quality survives when volume grows faster than review capacity? (2) What is the difference between using a model as a tool and listing it as an author? (3) How would you want your own mistake to be corrected?

### Chapter 9 · Running the experiments (week 11)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Reproducible pipelines | Environment pinning, seeds, determinism in GPU kernels, experiment tracking, run metadata, cost logs | Make one of your own experiments bit-reproducible, or document exactly why it cannot be |
| 9.2 Compute on a budget | Free and low-cost options (Kaggle, Colab, university clusters, spot instances, CPU-only designs); scoping an experiment to the compute you have | Rewrite your project plan for one-tenth of the compute; state what you lose |
| 9.3 Using assistants honestly | Where AI helps (plots, boilerplate, literature triage, code translation) and where it quietly ruins a result (silent parameter changes, fabricated citations, leaked test data) | Audit your repository for every AI-touched file and check each one |
| 9.4 Artifact packaging | README, one-command reproduction, data licences, model and dataset cards, archiving with a DOI | Hand your artifact to a classmate who must reproduce the headline number unaided |

**Check your understanding:** (1) What stops a GPU experiment from being bit-reproducible, and does it matter? (2) Which result in your project is most sensitive to a seed? (3) What breaks first when someone else runs your artifact?

### Chapter 10 · Theory of this moment (week 12)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 What is being automated, formally | Search versus verification complexity; why checking is often cheap and finding is not; the P versus NP intuition behind "generate and check" (link to [CSG402](../../year_4/CSG402_complexity_theory_and_theoretical_cryptography/README.md)) | Write the one-page complexity argument for why verifier-guided search works |
| 10.2 Limits that are not going away | Undecidability, independence results, the specification problem (8.6% correct TLA+ from prose), Rice's theorem; the difference between "hard for machines" and "impossible" | For three tasks in your project, state whether the limit is complexity, undecidability or specification |
| 10.3 Quantum and the frontier | What CSG403 established about quantum resource estimates; AI-assisted circuit synthesis and error-correction decoding as current research directions | Read one paper at the quantum–ML boundary and judge its resource claims |
| 10.4 Taste | How researchers choose problems; the role of literature knowledge; why problem selection is the least automated step | Write your own problem-selection criteria, then apply them to five candidate thesis topics |

**Check your understanding:** (1) Why does cheap verification change which problems are worth attacking? (2) Which limit in your field is mathematical and which is merely current? (3) How did you choose your thesis topic, in one defensible paragraph?

### Chapter 11 · The seminar paper (weeks 13–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Structure | Claim, contribution list, method, experiments, threats to validity, related work, limitations; writing the abstract last (with [RES501](../../../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md)) | Draft the paper in the venue's template with page limits enforced |
| 11.2 Figures and numbers | One message per figure, error bars always, tables that support the claim, no cherry-picked runs | Rebuild your worst figure three ways; pick one and justify it |
| 11.3 Internal review | Running a mock programme committee; responding to reviews without defensiveness | Referee two classmates' papers; respond to the two reports on yours |
| 11.4 The talk | A 12-minute conference talk, the one-slide claim, handling the hostile question | Present; be questioned by the panel |

**Check your understanding:** (1) What is your paper's single claim, in one sentence? (2) Which threat to validity would a reviewer raise first? (3) What would you drop if you had two pages fewer?

## Weekly rhythm

| Week | Chapter | Seminar | Lab / deliverable |
|---|---|---|---|
| 1 | 1 | Method, roles, artifact template | Referee report 0 (calibration, AI off) |
| 2 | 2 | FunSearch and AlphaEvolve | Lab 1 · Generate-score-keep loop; baseline comparison |
| 3 | 3 | Mathlib and autoformalization | Lab 2 · Three formalizations with search-time log |
| 4 | 3 | Machine provers and auditing | Lab 3 · 30-lemma prover audit; **P1 due** |
| 5 | 4 | Open problems: the record | Timeline from primary sources; referee report 1 |
| 6 | 5 | Discovered algorithms and heuristics | Lab 4 · Verified reproduction of one construction |
| 7 | 6 | AI for science I | Notebook review 1; **P2 proposal** |
| 8 | 6 | AI for science II | Lab 5 · Surrogate versus numerical baseline |
| 9 | 7 | Evaluation design | Lab 6 · Error bars, contamination check, power analysis |
| 10 | 8 | Integrity and disclosure | Referee report 2; disclosure statement |
| 11 | 9 | Experiment craft | Lab 7 · Cross-reproduction with a classmate; **P2 due** |
| 12 | 10 | Theory of this moment | Problem-selection memo |
| 13 | 11 | Mock programme committee | Paper draft circulated |
| 14 | 11 | Talks | **P3 due** (paper + artifact + talk) |
| 15 | Review | Oral examination | Notebook review 2; final oral (AI off) |

## Working with AI in this course

- **Use AI for:** literature triage (candidate papers, then you read them); explaining an unfamiliar proof step or Lean goal state; tactic and lemma-name suggestions; plotting and LaTeX; translating experiment code between frameworks; drafting the generator inside your search loop; first-pass summaries of long appendices that you then verify against the text.
- **Do without AI (drills):** every referee report; the first formalization of every statement; the problem selection; the statistical analysis plan; the related-work reading (summaries are not reading); the final oral. The seminar certifies your judgement, which is exactly the part that cannot be delegated.
- **Verify AI output by:** checking every citation exists and says what the sentence claims (fabricated references are the most common failure); `#print axioms` and a ban on `sorry` for every proof; re-running every number yourself from the raw logs; diffing any assistant-edited experiment script for silently changed parameters, seeds or data splits; having a classmate reproduce your headline number from your artifact alone.
- **Where AI still fails here (show it):** your notebook must contain measured examples. Expected ones, consistent with the published record: formal proofs of subtly wrong statements; confident claims of novelty for results that already exist (the Erdős #333 pattern); fabricated or mis-attributed citations; specifications that read well and mean something else (8.6% semantic correctness for TLA+ from prose); verified-code success that collapses on real algorithms (AlgoVeri). Report rates, not anecdotes, and say how many attempts each rate is based on.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Seminar participation, presentations and research notebook | 15% |
| Referee reports (3, AI off) | 15% |
| Labs (7) | 15% |
| P1 · Audited formalization and prover study | 10% |
| P2 · Reproduction with an artifact | 20% |
| P3 · Extension paper, artifact and talk | 25% |

**Mastery gate.** You pass when you can: (1) reproduce a published result in this area within its stated error, from an artifact a classmate can run in one command, and state honestly where your reproduction differs; (2) extend that result with a new experiment, bound or construction, written up as a workshop-quality short paper with error bars and a threats-to-validity section a reviewer accepts; (3) with AI off, referee an unseen paper in 90 minutes and produce a report that separates claim from evidence and names the one experiment that would settle the question; and (4) audit a machine-produced proof or specification and find a planted statement error within 20 minutes.

## Industry reality

The people who do this work are research engineers and research scientists at industry labs, PhD students and postdocs, formalization engineers on Lean and Mathlib-adjacent projects, and scientific software engineers in national labs and research institutes. The entry evidence is public: a reproduction with an artifact, a merged contribution to a formal library or a research codebase, a workshop paper. In India the routes are graduate programmes at the IITs, IISc, CMI and TIFR, pre-PhD research positions at industry labs, and research-software roles in scientific computing groups (see §9 of the [major learning path](../../README.md) for the admissions detail and the [CSG market page](../../../../06_career_and_market_readiness/01_market_map/roles/CSG_computer_science_general.md) for pay and hiring signals, including the AI Index 2026 finding that new AI PhDs grew 22% from 2022 to 2024 with the increase going into academia).

**Interview questions from this course**

1. *Pick a recent AI-for-mathematics result and tell me what it actually shows.* Strong answer: states the claim precisely, names the checker (Lean, an exact scorer, a blind competition), separates expert contribution from autonomous performance, and names the next experiment that would strengthen it.
2. *How would you design an evaluation for a system that claims to find new theorems?* Strong answer: private held-out statements, priority search against the literature, machine-checked proofs, *pass^k* reporting, contamination controls, expert review of statements, cost per result, and a classical baseline.
3. *A model gives you a Lean proof of your lemma. What do you do before using it?* Strong answer: review the statement against the English intent, check axioms and `sorry`, confirm no definition changed, rebuild in clean CI, and ask whether the lemma is the one that matters.
4. *Your reproduction gets a number 15% below the paper's. Walk me through it.* Strong answer: check seeds, data splits, versions, hardware, preprocessing and metric definition; quantify run-to-run variance first; contact the authors with a minimal reproduction; report the discrepancy honestly either way.
5. *What is still human in this field, and for how long?* Strong answer: problem and definition selection, specification, literature knowledge, evaluation design and final judgement; answers with evidence (the specification and verified-code numbers, the retraction record) rather than opinion, and says what would change their mind.

## Resources (free first)

- **Reading method and writing:** Keshav, "How to Read a Paper" (free, widely mirrored); [OpenReview](https://openreview.net/) for public reviews to calibrate against; [ACM artifact review and badging policy](https://www.acm.org/publications/policies/artifact-review-and-badging-current).
- **Formal mathematics:** [Lean 4](https://lean-lang.org/) and [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/); [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/); [Mathlib overview](https://leanprover-community.github.io/mathlib-overview.html); the [Lean Zulip](https://leanprover.zulipchat.com/) chat archive (searchable, and the best record of how formalization decisions are made); [Google DeepMind Formal Conjectures](https://github.com/google-deepmind/formal-conjectures); [Rocq](https://rocq-prover.org/).
- **Primary sources, machine proving:** [LeanDojo](https://arxiv.org/abs/2306.15626); [Lean Copilot](https://arxiv.org/abs/2404.12534); [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801); [Aristotle](https://arxiv.org/abs/2510.01346); benchmarks [miniF2F](https://arxiv.org/abs/2109.00110) and [PutnamBench](https://arxiv.org/abs/2407.11214); [vericoding](https://arxiv.org/abs/2509.22908) and [AlgoVeri](https://arxiv.org/abs/2602.09464).
- **Primary sources, discovery:** [FunSearch](https://www.nature.com/articles/s41586-023-06924-6); [AlphaGeometry](https://www.nature.com/articles/s41586-023-06747-5); [AlphaProof](https://www.nature.com/articles/s41586-025-09833-y); [AlphaEvolve](https://arxiv.org/abs/2506.13131) and the [67-problem study](https://arxiv.org/abs/2511.02864).
- **Context and criticism:** [Quanta, "Why the Legendary Erdős Problems Are Falling to AI"](https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/); [Stanford HAI AI Index 2026](https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf); Terence Tao's [blog](https://terrytao.wordpress.com/) for working-mathematician accounts of using these tools.
- **Benchmarks and evaluation:** [Epoch AI's FrontierMath](https://epoch.ai/frontiermath); the [SAT Competition](https://satcompetition.github.io/) and [PACE challenge](https://pacechallenge.org/) for reproducible algorithm benchmarking; [CASP](https://predictioncenter.org/) for blind evaluation in structural biology.
- **Compute:** [Kaggle Notebooks](https://www.kaggle.com/docs/notebooks) and [Google Colab](https://colab.research.google.com/) free tiers; your institution's cluster; design CPU-only experiments where you can.
- **Paid, optional:** no textbook covers this field yet; spend the money on nothing and the time on primary sources.

## Sources

All checked October 2026.

- Romera-Paredes et al., "Mathematical discoveries from program search with large language models" (FunSearch), *Nature* (Dec 2023) — https://www.nature.com/articles/s41586-023-06924-6
- Trinh et al., "Solving olympiad geometry without human demonstrations" (AlphaGeometry), *Nature* (Jan 2024) — https://www.nature.com/articles/s41586-023-06747-5
- Hubert et al., "Olympiad-level formal mathematical reasoning with reinforcement learning" (AlphaProof), *Nature* (12 Nov 2025) — https://www.nature.com/articles/s41586-025-09833-y
- Google DeepMind, Gemini Deep Think at IMO 2025 (Jul 2025) — https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/ ; Harmonic, "Aristotle" (arXiv 2510.01346) — https://arxiv.org/abs/2510.01346
- Novikov et al., "AlphaEvolve" (arXiv 2506.13131) — https://arxiv.org/abs/2506.13131 ; Georgiev, Gómez-Serrano, Tao and Wagner, "Mathematical exploration and discovery at scale" (arXiv 2511.02864) — https://arxiv.org/abs/2511.02864
- Quanta Magazine, "Why the Legendary Erdős Problems Are Falling to AI" (3 Aug 2026) — https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/
- "Can LLMs Write Correct TLA+ Specifications?" (arXiv 2606.05792) — https://arxiv.org/abs/2606.05792 ; Bursuc et al., vericoding (arXiv 2509.22908) — https://arxiv.org/abs/2509.22908 ; AlgoVeri (arXiv 2602.09464) — https://arxiv.org/abs/2602.09464
- Stanford HAI, AI Index 2026 (AI PhD growth; learning penalties) — https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf
- ACM, artifact review and badging policy — https://www.acm.org/publications/policies/artifact-review-and-badging-current

Cited by title, venue and year without a URL because the exact stable link could not be confirmed at the time of writing: Jumper et al., "Highly accurate protein structure prediction with AlphaFold", *Nature* (2021); Abramson et al., AlphaFold 3, *Nature* (2024); Fawzi et al., "Discovering faster matrix multiplication algorithms with reinforcement learning" (AlphaTensor), *Nature* (2022); Mankowitz et al., "Faster sorting algorithms discovered using deep reinforcement learning" (AlphaDev), *Nature* (2023); Merchant et al., "Scaling deep learning for materials discovery" (GNoME), *Nature* (2023); Lam et al., "Learning skillful medium-range global weather forecasting" (GraphCast), *Science* (2023); Price et al., GenCast, *Nature* (2024); METR, "RE-Bench" (2024); OpenAI, "MLE-bench" (2024) and "PaperBench" (2025); arXiv blog, updated practice for review articles and position papers in the CS category (October 2025); Keshav, "How to Read a Paper" (2007); the Nobel Prize in Chemistry 2024 citation.

_Last reviewed: 2026-10_
