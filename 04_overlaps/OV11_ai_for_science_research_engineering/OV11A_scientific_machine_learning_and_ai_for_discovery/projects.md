# OV11A · Labs and projects

Every lab is sized for a free GPU session (Colab or Kaggle) or a CPU with patience; where a lab can exceed that, the write-up says which part to shrink. Every lab ships code, a fixed seed, the exact data split, and a write-up that reports numbers with uncertainty. **A result without a baseline and an interval is not a result in this course.**

**Choose a domain in week 1** and keep it for all three projects: molecules and materials, fluids and continuum physics, biology and sequences, or earth and climate. Each domain has a free dataset and a free classical baseline, listed per lab. The projects are graded on scientific honesty as heavily as on accuracy: an honest negative result scores better than an unverified improvement.

**Data integrity rule.** For every dataset you use, write down its licence, its provenance, and the grouping structure (scaffold, family, time, site, system) before you split it. The split is decided before the first model is trained, and it is recorded in the repository.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Problem shapes, cases and a leakage hunt | Classify ten papers into the five problem shapes; write two case analyses (what was replaced, what evidence convinced the field, stated limits); find and quantify the leakage in a provided notebook | Classification table, two one-page case notes, leakage report with the inflated metric and the corrected one, and your project resource plan | 5 h |
| 2 · Structure versus scale | Show numerically that a plain MLP breaks a symmetry your domain has and an equivariant or constrained model does not; implement one constraint as a hard construction and as a soft penalty; plot learning curves for both | Code, violation-magnitude comparison, learning curves, and the data-equivalent value of the symmetry in samples | 6 h |
| 3 · Surrogate with a proper design | Latin hypercube or Sobol design of 200 points over a provided simulator; a Gaussian process and a neural surrogate on the same points; extrapolation detection; error propagated into a downstream decision | Design code, both surrogates with calibrated uncertainty, break-even calculation against direct simulation, decision-level error | 6 h |
| 4 · Classical baseline and a PINN | Solve a 1D or 2D PDE with a classical method and record the accuracy-versus-wall-time curve; reproduce a PINN for the same problem; find and document a regime where the PINN fails | Baseline curve, PINN implementation, failure analysis with the diagnostic that revealed it | 7 h |
| 5 · Neural operator and an inverse problem | Train a neural operator on a parametric PDE family; test at an unseen resolution and unseen parameters; recover a coefficient from sparse noisy observations and find the identifiability limit | Operator model, generalisation table, inverse-problem result with the identifiability analysis, and the three-method comparison plot | 7 h |
| 6 · Equivariant potential and MD stability | Train an equivariant interatomic potential on MD17 (or the domain equivalent); report energy and force errors; then run molecular dynamics and measure energy drift and structural stability | Training code, error table, MD trajectory analysis with drift plot, and the explanation of any blow-up | 7 h |
| 7 · Uncertainty and conformal coverage | Compare deep ensembles, a Bayesian approximation and quantile regression on calibration and cost; produce 90% split-conformal intervals; measure empirical coverage in distribution and under a defined shift | Comparison table, reliability diagrams before and after recalibration, coverage numbers for both test sets | 5 h |
| 8 · Splits, leakage audit and baselines | Re-evaluate one model under four split strategies; audit your own pipeline against all eight leakage types; implement the four mandatory baselines (domain heuristic, linear, nearest neighbour, classical method) | Split-spread table, leakage audit with findings and fixes, baseline comparison showing where your model actually helps | 6 h |
| 9 · Active learning loop | A 20-round Bayesian-optimisation or active-learning loop on a simulated experiment, against random and domain-heuristic baselines at equal budget; add a cost model and a safety constraint and re-run | Loop code, discovery-rate plot with all baselines, and the before/after comparison with cost and safety constraints | 6 h |
| 10 · Symbolic regression and attribution | Recover three known relations from noisy data with symbolic regression and report the complexity-accuracy Pareto front; run an attribution method with a sanity check; design the intervention that would test one finding | Pareto fronts, the honest statement of what the recovered expression shows, sanity-check result, and the proposed experiment | 5 h |
| 11 · Pre-trained models and literature extraction | Use a published checkpoint as a feature extractor and compare against training from scratch at your data size; extract a 200-row dataset from papers and hand-verify a random 30; design the contamination check | Comparison at matched data size, extraction accuracy with the error taxonomy, contamination-check design | 5 h |

## Projects

### P1 · A surrogate you can defend (L1, ~6 hours)

**Real-world inspiration.** Surrogates are the most common and least glamorous use of machine learning in science: a learned stand-in for an expensive simulation, inside a design loop with a fixed budget. They fail in two predictable ways — they are confidently wrong outside their training envelope, and their pointwise error does not map onto the quantity someone actually decides with.

**What to build.** A surrogate for a provided (or domain-chosen) expensive simulator, with a designed training set, calibrated uncertainty, extrapolation detection and an error budget expressed in the quantity of interest.

**Acceptance criteria**

- The training set comes from a space-filling design, not a grid or a convenience sample, and the design code is in the repository.
- A Gaussian process and a neural surrogate are both fitted and compared on accuracy, uncertainty quality and total cost (including data generation).
- 90% prediction intervals have measured empirical coverage between 85% and 95% on a held-out set, and the coverage under a defined shift is reported even if it is poor.
- An extrapolation detector flags inputs outside the training envelope; the false-confidence rate before and after is reported.
- The break-even analysis shows how many simulator calls make the surrogate worth building, with the arithmetic shown.
- Error is propagated into one downstream decision and reported as decision-level error, not only pointwise error.
- Five seeds; every headline number has a confidence interval.

**Stretch goals.** Add a multi-fidelity surrogate using a cheap approximate simulator and report the cost saving. Add an active-learning round and show the accuracy gain per new simulator call.

**What it proves to an employer.** You can replace an expensive computation responsibly, and you know when your replacement should refuse to answer.

### P2 · A scientific machine-learning study that survives review (L2, ~15 hours)

**Real-world inspiration.** Kapoor and Narayanan found leakage in 294 papers across 17 fields, and the pattern was almost always the same: a split that did not match the claim. The studies that hold up are the ones where the split, the baselines and the uncertainty were decided before the model was trained.

**What to build.** A complete study in your chosen domain: one scientific question, one model with the right structure built in, the mandatory baselines, a split that matches the claim, uncertainty, ablations, and a written result.

**Acceptance criteria**

- The question is stated in one sentence, and the claim it would support is stated in one more, before any results.
- The split is grouped correctly for the domain (scaffold, family, time, site or system); the same model under a random split is also reported, and the gap is discussed.
- All four mandatory baselines are implemented; the report states explicitly where the model beats them and where it does not.
- At least one structural choice (symmetry, conservation, constraint, representation) is ablated, with the measured value of that structure.
- Uncertainty is reported with measured coverage; the model's behaviour outside the training distribution is characterised.
- Five seeds minimum, confidence intervals on every headline number, and a paired comparison against the strongest baseline.
- A leakage audit against all eight types, with each marked checked and how.
- A negative-results section lists at least two things that did not work and what they ruled out.
- Compute and wall time are reported; the whole study is re-runnable from one command on free hardware, or the expensive part is clearly separated with its cached output.

**Stretch goals.** Pre-register your evaluation protocol with a classmate before running the final experiments and report any deviation. Add a second dataset from a different source and report cross-dataset generalisation.

**What it proves to an employer.** You can do the science, not only the modelling, and a reviewer cannot take your result apart.

### P3 · A discovery loop with an honest claim (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** The discovery claims that stick are the ones where the loop is measured against a real alternative and the novelty is defined operationally: AlphaFold2's acceptance rested on blind assessment, ECMWF's operational machine-learning forecasts rest on the same scoring used for the physical model, and the debate over large materials-screening claims is entirely about what "new and stable" means. Your project is graded by the same standard.

**Scenario.** Choose one:

1. **Materials or molecules.** Screen a candidate space for a target property with an active-learning loop, and define novelty and stability operationally against a public database.
2. **Fluids or continuum physics.** Build a hybrid solver — classical scheme with a learned closure — and evaluate long rollouts, stability and generalisation against the pure classical solver.
3. **Biology.** Predict a property across a grouped dataset with a sequence-identity-aware split, and propose the wet-lab experiment that would test the top prediction.
4. **Earth and climate.** Build an emulator or forecast model on public reanalysis data and score it against a physical baseline with the domain's own metrics at the domain's own lead times.

**What to build.**

1. The model, with structure justified and ablated.
2. A closed loop: surrogate or model, acquisition, simulated or dataset-based "experiment", and at least 20 rounds, with cost and safety constraints.
3. Uncertainty throughout, with coverage measured in distribution and under shift, and the loop's decisions driven by it.
4. An evaluation protocol fixed in advance and recorded, including splits, baselines, metrics and the stopping rule.
5. An interpretation step: a symbolic or sparse model, or an attribution analysis with sanity checks, plus the intervention that would test the finding.
6. A paper-format write-up (6–10 pages): claim, data and provenance, method, baselines, results with uncertainty, ablations, negative results, limitations, dual-use note where relevant, and a data-and-code availability statement.
7. A reproducibility bundle: fixed seeds, environment specification, one command for the full pipeline, cached intermediate artefacts, and the exact split files. (Full research-software practice is [OV11B](../OV11B_research_software_engineering/README.md); here you build the first honest version.)

**Acceptance criteria**

- **Loop performance:** discovery rate (or skill) beats random selection and a domain heuristic at equal budget, with intervals over at least five repeated runs; if it does not, the analysis explains why and that counts as a pass.
- **Novelty defined:** for a screening project, "new" is defined operationally (distance to known entries, duplicate check, stability criterion) and the count of genuinely new candidates is reported alongside the raw count.
- **Stability:** for a solver project, long-rollout stability is reported with the divergence time distribution, not a single lucky trajectory.
- **Honest comparison:** the classical or physical baseline is run by you, at matched accuracy, with training and data-generation cost included.
- **Uncertainty:** 90% intervals with measured coverage; the shifted-set coverage is reported; the loop's acquisition uses the uncertainty and the report shows what random-selection-with-the-same-model would have achieved.
- **Leakage:** a written audit against all eight types, plus a contamination check if any part of the data came from the literature or from a pre-trained model.
- **Reproducibility:** a classmate reproduces the headline number from your repository on free hardware, and signs a one-line statement of what they ran and what they got.
- **Interpretation honesty:** the write-up distinguishes what the model predicts, what it suggests, and what only an experiment could establish; no mechanism is asserted without the experiment that would test it.
- **Limits:** the limitations section names at least three specific conditions under which the result would not hold.

**Stretch goals.** Submit the write-up to a workshop with an open call, or publish a preprint with the repository linked. Extend the loop to a second property and report the multi-objective trade-off front. Run a blind test where a classmate holds out a slice of the data you never see.

**What it proves to an employer or a research group.** You can take a scientific question from formulation to a defended claim with a reproducible pipeline — the exact profile of a research machine-learning engineer or a PhD applicant with a strong record.

## Feeds into

- [OV11B Research Software Engineering](../OV11B_research_software_engineering/README.md): P3's reproducibility bundle is the starting artefact for OV11B, which turns it into installable, tested, citable, scalable research software with a DOI.
- [MLE501 Frontier Seminar: ML Research Engineering and Reproducing Papers](../../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md): your leakage audits and reproduction attempts are directly the seminar's material.
- [DLR501 Frontier Seminar: Interpretability, Reasoning Models and Scaling](../../../03_majors/deep_learning/year_5/DLR501_frontier_seminar_interpretability_reasoning/README.md): equivariance, inductive bias and the interpretation chapter continue there.
- [DSC501 Frontier Seminar: Bayesian Methods, Causal ML and AI-Assisted Science](../../../03_majors/data_science/year_5/DSC501_frontier_seminar_bayesian_methods_causal_ml/README.md): uncertainty, experimental design and the causal hand-off from Chapter 9 continue there.
- [RES501 Research Methods and Scientific Writing](../../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md) and [RES502](../../../05_shared_years_3_to_5/RES502_reading_reproducing_and_extending_papers/README.md): P3's write-up is the draft those courses sharpen into a submittable paper.
- [THS501 Thesis or Capstone I](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) and [THS502](../../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md): P3 is deliberately thesis-shaped and is the most common seed for a Year 5 thesis in this overlap.

_Last reviewed: 2026-10_
