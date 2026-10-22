# OV11A · Scientific Machine Learning and AI for Discovery

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 7 | 4 (≈ 120 hours) | L3 → L4 | [DLR304](../../../03_majors/deep_learning/year_3/DLR304_training_deep_networks_optimization/README.md), [DSC301](../../../03_majors/data_science/year_3/DSC301_statistical_inference_and_modeling/README.md) | [OV11B](../OV11B_research_software_engineering/README.md), [MLE501](../../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md), [DLR501](../../../03_majors/deep_learning/year_5/DLR501_frontier_seminar_interpretability_reasoning/README.md), [DSC501](../../../03_majors/data_science/year_5/DSC501_frontier_seminar_bayesian_methods_causal_ml/README.md), [RES501](../../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md), [THS501](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) |

The first of the two courses in the **[OV11 AI for Science and Research Engineering](../README.md)** overlap, built on [DLR304](../../../03_majors/deep_learning/year_3/DLR304_training_deep_networks_optimization/README.md) × [DSC301](../../../03_majors/data_science/year_3/DSC301_statistical_inference_and_modeling/README.md) × [MLE501](../../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md). OV11A is about the science: what it means to use a learned model as an instrument of discovery, where physical structure belongs in the model rather than in the data, and how to tell a real scientific result from a leaked benchmark. [OV11B](../OV11B_research_software_engineering/README.md) is about making that work survive — reproducible, scalable, citable software that another group can run. Take A before B; OV11A deliberately leaves the engineering debt it creates for OV11B to pay.

**What it assumes from each parent major**

- From **[deep learning](../../../03_majors/deep_learning/README.md)**: [DLR304](../../../03_majors/deep_learning/year_3/DLR304_training_deep_networks_optimization/README.md) for optimisation, normalisation, initialisation, learning-rate schedules and the practical craft of making a network train. This course adds physical and geometric structure to networks you already know how to train; it does not re-teach backpropagation or transformer internals.
- From **[data science](../../../03_majors/data_science/README.md)**: [DSC301](../../../03_majors/data_science/year_3/DSC301_statistical_inference_and_modeling/README.md) for estimation, hypothesis testing, confidence intervals, experimental design and Bayesian basics. Scientific machine learning is statistics with a neural network inside, and the hardest parts of this course — uncertainty, design of experiments, distinguishing a real effect from a benchmark artefact — are DSC301 applied with more compute.
- **Helpful but not required:** an undergraduate course in physics, chemistry or biology. The labs name the domain assumptions they use and point to the free primer for each, so a student with neither can complete them; a student with one domain should choose it for the projects.

## Why this course matters now

A learned model is now part of the standard toolkit of several sciences, and the record is specific rather than speculative. AlphaFold2 changed protein structure prediction in 2021 ([Jumper et al., *Nature*](https://www.nature.com/articles/s41586-021-03819-2)), and AlphaFold3 extended the approach to complexes with nucleic acids and ligands in 2024 ([Abramson et al., *Nature*](https://www.nature.com/articles/s41586-024-07487-w)); the 2024 Nobel Prize in Chemistry went in part to this line of work ([Nobel Prize](https://www.nobelprize.org/prizes/chemistry/2024/summary/)). In weather, GraphCast produced medium-range forecasts competitive with the leading physical model ([Lam et al., *Science*, 2023](https://www.science.org/doi/10.1126/science.adi2336)), and ECMWF put its own machine-learning forecasting system into operations in February 2025 ([ECMWF](https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwf-launches-aifs-single-v1-its-first-operational-machine)). In materials, a 2023 *Nature* paper from Google DeepMind reported a large expansion of known stable inorganic crystal candidates by scaling a learned screening pipeline ([Merchant et al.](https://www.nature.com/articles/s41586-023-06735-9)) — and the follow-up debate about how many of those candidates are genuinely new is itself part of the curriculum.

The same period produced a warning. Kapoor and Narayanan surveyed machine-learning-based science across 17 fields and found data leakage in 294 papers from 17 fields, producing results that did not hold up ([Kapoor and Narayanan, *Patterns*, 2023](https://www.cell.com/patterns/fulltext/S2666-3899(23)00159-9)). So the skill this course teaches is double: build models that respect the physics and the statistics of a problem, and be the person in the room who can tell whether a striking result is real. Tools will write your training loop; nothing will tell you that your test set shares a protein family with your training set, or that your "discovery" is inside the convex hull of a dataset's known compounds.

## Learning outcomes

By the end you can:

1. **Classify** a scientific problem into the right machine-learning formulation — surrogate, emulator, inverse problem, generative design, or symbolic discovery — and **justify** the choice against the data and the compute available.
2. **Encode** known structure into a model: conservation laws, symmetries and equivariance, boundary conditions, dimensional analysis, and **measure** what the structure buys over a plain network.
3. **Implement** physics-informed neural networks and neural operators for a PDE problem, and **compare** both against a classical numerical solver on accuracy, speed and failure modes.
4. **Build** an interatomic or molecular-property model with equivariant message passing and **evaluate** it the way the domain does, not only by mean absolute error.
5. **Quantify** uncertainty with ensembles, Bayesian approximations and conformal prediction, and **demonstrate** calibration on held-out and shifted data.
6. **Design** a splitting and evaluation protocol that resists leakage — scaffold, time, group and cluster splits — and **detect** leakage in someone else's published pipeline.
7. **Run** an active-learning or Bayesian-optimisation loop over simulated experiments and **report** the discovery rate against a random and a domain-heuristic baseline.
8. **Extract** interpretable relationships with symbolic regression and sparse methods, and **state honestly** what a fitted expression does and does not establish.
9. **Use** foundation models for science (protein, molecular, weather and literature models) through their published interfaces, with their documented limits stated.
10. **Write** a result the way a journal expects: claim, method, uncertainty, baselines, ablations, negative results, and the reason a reader should believe it.

## Chapters and lessons

### Chapter 1 · What "AI for science" actually means (week 1)

| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Five problem shapes | Surrogate/emulator (replace an expensive simulation), inverse problem (infer parameters from observations), generative design (propose candidates), symbolic discovery (find the law), and classification/segmentation of scientific data | Classify ten published papers into the five shapes; name the input, output and the expensive thing being replaced |
| 1.2 Case studies read properly | AlphaFold2 and AlphaFold3; GraphCast and ECMWF's operational AIFS; GNoME and the debate over novelty of its candidates; Open Catalyst for surfaces and adsorption | For two cases, write what the model replaced, what evaluation convinced the field, and what the authors said it cannot do |
| 1.3 The failure that defines the field | Kapoor and Narayanan's leakage survey (294 papers, 17 fields); the eight leakage types they catalogue; why leakage is a scientific error, not a coding slip | Find leakage in a provided notebook; quantify the inflated metric |
| 1.4 Where the compute and data actually are | Public datasets (QM9, MD17, Materials Project, PDB, ERA5, Open Catalyst), free compute (Colab, Kaggle, institutional HPC, national facilities), and the cost of the ones that are not free | Write the resource plan for your project: data, compute hours, storage, and the free path |

**Check your understanding:** Why is "surrogate" a different engineering problem from "generative design", even with the same data? What evidence convinced structural biologists about AlphaFold2 that a lower RMSD alone would not have? Which leakage type is most likely in your chosen domain, and how will you rule it out?

### Chapter 2 · Structure beats scale, sometimes (week 2)

| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Inductive bias, concretely | What a convolution assumes, what a graph network assumes, what a transformer assumes; matching the assumption to the physics | For three datasets, predict which architecture wins and why; then test it |
| 2.2 Symmetry and equivariance | Translation, rotation and permutation invariance and equivariance; group representations in outline; why forces must be equivariant when energies are invariant | Show numerically that a plain MLP breaks rotation invariance and an equivariant model does not |
| 2.3 Conservation and constraints | Hard constraints by construction versus soft penalties in the loss; mass, energy and charge conservation; monotonicity and positivity | Implement the same constraint both ways; compare violation magnitude and accuracy |
| 2.4 Units and scaling | Dimensional analysis, non-dimensionalisation, per-atom and per-volume normalisation, why unit errors look like model errors | Non-dimensionalise a provided problem; show the effect on training stability |
| 2.5 Data efficiency | Learning curves with and without structure; how much data a symmetry is worth | Plot learning curves for both models; state the data-equivalent value of the symmetry |

**Check your understanding:** When is a soft penalty acceptable and when is it scientifically unusable? Why does an invariant energy model need equivariant internals to give correct forces? What does a flat learning curve tell you about your inductive bias?

### Chapter 3 · Surrogates and emulators (week 3)

| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 The economics | Simulation cost versus training cost versus inference cost; how many evaluations make a surrogate worth building; amortisation | Compute the break-even point for a provided simulator |
| 3.2 Classical surrogates first | Gaussian processes, polynomial chaos, reduced-order models; why a GP is often the right answer with 200 points | Fit a GP and a neural surrogate on the same 200 points; compare error and uncertainty quality |
| 3.3 Design of computer experiments | Latin hypercube and Sobol sampling, space-filling designs, sampling where the surrogate is uncertain | Build a 200-point design; compare against a uniform grid at equal budget |
| 3.4 Out-of-distribution behaviour | What surrogates do outside their training envelope; detecting extrapolation; refusing to answer | Detect extrapolation on your surrogate and report the false-confidence rate before and after |
| 3.5 Error that matters | Error in the quantity of interest, not just pointwise error; error propagation through a downstream calculation | Propagate surrogate error into a downstream decision and report the decision-level error |

**Check your understanding:** Why can a surrogate with 1% pointwise error be useless for a design decision? What does a GP give you that an ensemble of networks approximates at higher cost? How do you know you are extrapolating?

### Chapter 4 · Differential equations and neural operators (weeks 4–5)

| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 The classical baseline you must beat | Finite difference, finite element and spectral methods in outline; convergence order, stability, and why a 40-year-old solver is a strong opponent | Solve a 1D PDE with a classical method; record accuracy versus wall time as the baseline curve |
| 4.2 Physics-informed neural networks | Raissi, Perdikaris and Karniadakis (*JCP*, 2019); the residual loss, boundary and initial conditions, collocation points; known pathologies (stiff gradients, loss balancing, failure on sharp fronts) | Reproduce a PINN for Burgers' equation; find and document where it fails |
| 4.3 Neural operators | Learning mappings between function spaces; DeepONet (Lu et al., *Nature Machine Intelligence*, 2021); the Fourier Neural Operator (Li et al., ICLR 2021); resolution invariance and what it really means | Train an FNO on a parametric PDE family; test at a resolution not seen in training |
| 4.4 Honest comparison | Comparing a learned solver with a classical one: accuracy at matched compute, speed including training, generalisation across parameters and geometries; the published critiques of over-optimistic speedup claims | Produce the accuracy-versus-cost plot for classical, PINN and FNO on one problem family |
| 4.5 Inverse problems and assimilation | Inferring coefficients and sources from sparse observations; regularisation and identifiability; data assimilation as the weather community's version of this | Recover a diffusion coefficient from noisy sparse data; report the identifiability limit |
| 4.6 Differentiable simulation | Simulators written in JAX or PyTorch; gradients through a solver; hybrid models with a learned closure inside a physical solver | Add a learned closure term to a simple solver; show stability over long rollouts or explain the divergence |

**Check your understanding:** Why is a PINN often slower than a classical solver for a single solve, and when does that stop mattering? What exactly is resolution-invariant about a neural operator? Why do learned closures tend to be unstable over long rollouts?

### Chapter 5 · Molecules, materials and geometric deep learning (weeks 6–7)

| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Representations | SMILES and molecular graphs, 3D point clouds, crystal graphs with periodic boundary conditions, descriptors versus learned features | Featurise the same molecule set four ways; compare a baseline model on each |
| 5.2 Message passing and equivariance | SchNet and continuous-filter convolutions; equivariant architectures (NequIP, Batzner et al., *Nature Communications*, 2022; MACE, Batatia et al., NeurIPS 2022); `e3nn` as the toolkit | Train an equivariant interatomic potential on MD17; report energy and force errors |
| 5.3 Evaluation the domain accepts | Energy and force MAE are not enough: run molecular dynamics with your potential and check physical observables, stability over nanoseconds, and conservation | Run MD with your potential; report energy drift and whether the structure survives |
| 5.4 Properties and screening | QM9 and Materials Project tasks, scaffold splits, applicability domain, formation energy and stability (energy above the convex hull), the novelty question raised about large screening claims | Screen a candidate set; report how many "new" candidates are genuinely outside the known hull |
| 5.5 Generative design | Diffusion and flow models over 3D structures in outline, validity and uniqueness metrics, synthesisability as the real constraint | Generate 1,000 candidates; report validity, uniqueness, novelty and how many a chemist would call plausible |
| 5.6 Biology and sequences | Protein language models and structure predictors through their public interfaces; what a predicted structure's confidence score does and does not mean; PDB splits by sequence identity | Predict three structures with a public tool; interpret the confidence output correctly |

**Check your understanding:** Why does a potential with excellent force MAE still blow up in a long MD run? What does "novel" mean operationally for a generated crystal, and who decides? Why is a random split on a molecular dataset almost always wrong?

### Chapter 6 · Uncertainty (week 8)

| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Two kinds | Aleatoric versus epistemic uncertainty; which one more data fixes | Decompose the uncertainty in your Chapter 3 surrogate |
| 6.2 Practical methods | Deep ensembles (Lakshminarayanan et al., NeurIPS 2017), MC dropout and its limits, last-layer Laplace, Gaussian processes, quantile regression | Compare three methods on calibration and cost on the same task |
| 6.3 Distribution-free guarantees | Conformal prediction: coverage guarantees under exchangeability, split conformal, conformalised quantile regression, and what breaks under shift (Angelopoulos and Bates, *A Gentle Introduction to Conformal Prediction*, 2021) | Produce 90% prediction intervals with measured empirical coverage on in-distribution and shifted test sets |
| 6.4 Calibration | Reliability diagrams, expected calibration error for regression, sharpness versus calibration, recalibration on a held-out set | Recalibrate your model; show the reliability diagram before and after |
| 6.5 Uncertainty that changes a decision | Risk-aware screening, deciding when to run the expensive experiment, reporting intervals in a paper | Rank 100 candidates by expected improvement rather than mean prediction; compare the top-10 sets |

**Check your understanding:** Which of your uncertainty methods still has 90% coverage under a 10% distribution shift? Why is a sharp but miscalibrated interval worse than a wide calibrated one in a screening pipeline? What does "epistemic uncertainty" mean for a model trained on one laboratory's data?

### Chapter 7 · Evaluation, leakage and benchmarks (week 9)

| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Splits that mean something | Random, group, scaffold, time, cluster and leave-one-system-out splits; why the split encodes the scientific claim | Re-evaluate a provided model under four splits; report the spread |
| 7.2 The leakage catalogue | Kapoor and Narayanan's types: no test set, pre-processing on the full data, duplicates, illegitimate features, temporal leakage, non-independence, sampling bias, selection on the outcome | Audit your own pipeline against all eight; write the findings |
| 7.3 Benchmarks and their decay | QM9, MatBench, Open Graph Benchmark, WeatherBench; saturation, overfitting to the leaderboard, contamination of literature-derived test sets by pre-trained models | Choose a benchmark, state its known weaknesses, and add one honest extra evaluation |
| 7.4 Baselines you are not allowed to skip | A domain heuristic, a linear model, a nearest-neighbour lookup, and the classical method; how often these win | Implement all four baselines for your task; report where your model actually helps |
| 7.5 Statistics of comparison | Multiple random seeds, confidence intervals, paired tests, effect size, and the number of comparisons you silently made | Report your main result with intervals over five seeds and a paired comparison against the strongest baseline |

**Check your understanding:** Why does a scaffold split change the claim you are allowed to make? Why is nearest-neighbour lookup the most dangerous baseline for a screening paper? How many seeds do you need before a 0.3% improvement is a result?

### Chapter 8 · Active learning and self-driving experiments (week 10)

| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Bayesian optimisation | Surrogate plus acquisition function (expected improvement, upper confidence bound, Thompson sampling), batch acquisition, cost-aware acquisition | Optimise a provided expensive function; compare to random and grid search at equal budget |
| 8.2 Active learning loops | Pool-based selection, uncertainty and diversity criteria, cold start, the loop's own evaluation (discovery rate per experiment) | Run a 20-round loop on a simulated experiment; plot discovery rate against baselines |
| 8.3 Closed-loop laboratories | Self-driving labs in outline: robotics, scheduling, failed experiments as data, the human in the loop; why reported autonomy is usually partial | Design the loop for your domain and name every human intervention it still needs |
| 8.4 Cost, safety and dead ends | Experiment cost models, safety constraints as hard limits, publishing negative results, stopping rules | Add a cost model and a safety constraint; re-run the loop and report the change |

**Check your understanding:** Why does an acquisition function that maximises information sometimes pick experiments nobody can run? What is the honest baseline for a self-driving-lab claim? When should the loop stop?

### Chapter 9 · Interpretation and discovery (week 11)

| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Symbolic regression | Genetic-programming approaches (PySR), AI Feynman (Udrescu and Tegmark, *Science Advances*, 2020), complexity-accuracy Pareto fronts, and the risk of fitting noise with a pretty formula | Recover three known physical relations from noisy data; then try one unknown and state what you have and have not shown |
| 9.2 Sparse and interpretable models | Sparse regression for dynamics discovery, feature selection with stability selection, monotone and additive models | Fit a sparse dynamics model; compare its extrapolation to the neural model's |
| 9.3 Attribution and its limits | Saliency and attribution methods on scientific inputs, sanity checks for attributions, why an attribution is a hypothesis and not a mechanism | Produce attributions, run a sanity check, and design the experiment that would test the hypothesis |
| 9.4 Correlation, cause and the experiment | Where causal inference enters (confounded observational science), what a learned model can suggest and only an intervention can establish; the hand-off to [DSC501](../../../03_majors/data_science/year_5/DSC501_frontier_seminar_bayesian_methods_causal_ml/README.md) | Take one model finding and write the intervention that would confirm it |

**Check your understanding:** Why is a short symbolic expression evidence of nothing on its own? What is a sanity check for an attribution method, and why is it necessary? What is the minimum evidence for a causal claim in your domain?

### Chapter 10 · Foundation models and literature at scale (week 12)

| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Pre-trained scientific models | Protein, molecular, weather and general-purpose models; using published checkpoints and APIs; licences and usage terms; fine-tuning versus prompting versus feature extraction | Use one pre-trained model as a feature extractor; compare against training from scratch at your data size |
| 10.2 Language models over the literature | Retrieval over papers, extraction of structured data from tables and text, building a dataset from the literature, and the error rate of every step | Extract a 200-row dataset from papers; hand-verify a random 30 and report extraction accuracy |
| 10.3 Contamination and circularity | A model trained on the literature evaluated on the literature; benchmark contamination; the circularity of literature-mined labels | Design the contamination check for your extracted dataset |
| 10.4 AI as a reasoning aid | Where assistants help: deriving, checking algebra, proposing baselines and ablations, criticising your own design; where they confidently invent a citation or a mechanism | Have an assistant criticise your project design; log which criticisms were right, wrong and useful |

**Check your understanding:** Why can a pre-trained model's excellent benchmark score be meaningless for your dataset? What does literature-mined data systematically under-report? Which part of your extraction pipeline has the highest error rate, and how do you know?

### Chapter 11 · Writing the result (weeks 13–14)

| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 The claim | Stating exactly what is new, for whom, and under what conditions; what a title promises; the difference between "predicts well" and "discovers" | Write three candidate claims for your project and pick the defensible one |
| 11.2 Methods a reader can re-run | Data provenance and splits, hyperparameters and search budget, compute and wall time, seeds, code and data availability (the full treatment is [OV11B](../OV11B_research_software_engineering/README.md)) | Write the methods section against a checklist a reviewer could tick |
| 11.3 Figures that are honest | Error bars that say what they are, log axes labelled, baselines on the same plot, no cherry-picked example without the distribution | Produce the three figures of your paper and have a classmate attack them |
| 11.4 Ablations and negative results | What each component is worth, which ideas failed and why that is useful, reporting the experiment that did not work | Write the ablation table and the negative-results paragraph |
| 11.5 Review and ethics | Peer-review expectations, dual-use review in chemistry and biology, data licensing, authorship and contribution statements; the hand-off to [RES501](../../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md) | Review a classmate's write-up against a journal's reporting checklist |

**Check your understanding:** What is the weakest sentence in your abstract, and why is it there? Which ablation would a sceptical reviewer ask for first? What in your project needs a dual-use thought before you publish?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Problem shapes, case reading, leakage hunt | Resource plan and the leakage finding |
| 2 | 2 | Lab 2 · Symmetry, constraints and learning curves | Data-equivalent value of a symmetry |
| 3 | 3 | Lab 3 · Surrogate with design of experiments | **P1 due** |
| 4 | 4 | Lab 4 · Classical solver baseline and a PINN | Accuracy-versus-cost baseline curve |
| 5 | 4 | Lab 4 (cont.) · Neural operator and inverse problem | Comparison plot with all three methods |
| 6 | 5 | Lab 5 · Equivariant potential on MD17 | Force and energy errors |
| 7 | 5 | Lab 5 (cont.) · MD stability and screening | Energy-drift report |
| 8 | 6 | Lab 6 · Uncertainty and conformal intervals | Coverage under shift |
| 9 | 7 | Lab 7 · Splits, leakage audit, baselines | **P2 due** · Mid-term (AI off): evaluation design |
| 10 | 8 | Lab 8 · Active learning loop | Discovery rate versus baselines |
| 11 | 9 | Lab 9 · Symbolic regression and attribution sanity checks | Pareto front and the honest claim |
| 12 | 10 | Lab 10 · Pre-trained models and literature extraction | Extraction accuracy on 30 hand-checked rows |
| 13 | 11 | Writing workshop I | Draft paper |
| 14 | 11 | Writing workshop II and peer review | **P3 due** |
| 15 | Review | Oral defence of P3 under reviewer questioning | Final exam |

## Working with AI in this course

- **Use AI for:** scaffolding training and evaluation code; explaining an unfamiliar derivation or a domain term; proposing baselines and ablations you then implement; finding relevant literature to read (and then reading it); drafting figure code; criticising your experimental design before you spend compute.
- **Do without AI (drills):** designing the data split for your scientific claim; deciding which structure to build into the model; reading a paper's evaluation section and deciding whether to believe it; the mid-term and the oral defence are AI-off.
- **Verify AI output by:** checking every citation exists, says what is claimed and is the right version; re-deriving any mathematics in a generated explanation; running the classical baseline before believing any speedup; auditing generated pipelines against all eight leakage types; recomputing reported metrics from raw predictions yourself.
- **Where AI still fails here:** keep a log with reproducible examples. Expected failures: invented or mis-attributed citations and equation numbers; pre-processing applied before the split in generated pipelines; evaluation code that silently uses a random split on grouped data; confident claims about a domain convention that the domain does not hold; and "explanations" of a model's attributions that assert a mechanism no experiment has tested.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (10, with measured results) | 25% |
| Projects P1–P3 | 35% |
| Mid-term (AI off): evaluation and leakage design | 10% |
| Final: oral defence of P3 under reviewer questioning (AI off) | 30% |

**Mastery gate.** You pass when you can, with AI tools off: (1) given a scientific problem description and a dataset, choose the formulation, the split and the baselines, and defend all three; (2) given a published machine-learning-for-science paper, identify its strongest claim, the evidence for it, and the single experiment that would most threaten it; (3) produce calibrated prediction intervals with measured coverage on a shifted test set; (4) take a model result and state precisely what it establishes, in one paragraph a domain scientist would accept.

## Industry reality

This work is done in three places, and all three hire. National and academic research groups run it as science, increasingly with a research-software-engineer or research-ML-engineer job title attached. Industrial laboratories do it in drug discovery, materials, chemicals, energy, semiconductors and weather, where the model sits inside a design loop with a budget. Model developers build the general-purpose scientific models others use; ECMWF putting a machine-learning forecast system into operations in February 2025 is the clearest public example of this work crossing from paper to production system. The common requirement across all three is the one this course trains: someone who can both build the model and be trusted about what it shows. Public hiring pages for these roles ask for exactly that pairing, and the Kapoor and Narayanan survey is the reason.

**Interview questions from this course**

1. *How would you split this dataset, and what claim does your split let you make?* Strong answer: identifies the grouping structure (scaffold, protein family, time, laboratory, geography), chooses the split that matches the intended use, states the claim the split supports, and names what a random split would have inflated.
2. *Your learned solver is 1,000× faster than the finite-element code. Convince me.* Strong answer: includes training cost and data-generation cost in the comparison, matches accuracy rather than wall time alone, tests generalisation across parameters and geometries outside training, reports where it fails, and distinguishes amortised from single-solve economics.
3. *Why build equivariance into the model instead of augmenting the data?* Strong answer: exact versus approximate invariance, data efficiency measured on learning curves, correctness of derived quantities such as forces, and the cost in implementation complexity and speed; mentions when augmentation is in fact the pragmatic answer.
4. *Your model proposes 10,000 new candidate materials. What do I actually have?* Strong answer: separates validity, uniqueness, novelty relative to known databases, stability by a defined criterion, synthesisability, and experimental confirmation; names the convex-hull and duplicate checks, and the public debate about novelty claims in large screening studies.
5. *Give me 90% prediction intervals I can trust.* Strong answer: split conformal prediction with its exchangeability assumption stated, measured empirical coverage on held-out and shifted data, the recalibration step, and an honest statement that coverage guarantees weaken under distribution shift.

## Resources (free first)

- **Papers (the course's core reading):** Raissi, Perdikaris and Karniadakis, "Physics-informed neural networks", *Journal of Computational Physics* (2019) — https://doi.org/10.1016/j.jcp.2018.10.045 ; Lu, Jin, Pang, Zhang and Karniadakis, "Learning nonlinear operators via DeepONet", *Nature Machine Intelligence* (2021) — https://doi.org/10.1038/s42256-021-00302-5 ; Li et al., "Fourier Neural Operator for Parametric Partial Differential Equations", ICLR (2021) — https://arxiv.org/abs/2010.08895 ; Chen, Rubanova, Bettencourt and Duvenaud, "Neural Ordinary Differential Equations", NeurIPS (2018) — https://arxiv.org/abs/1806.07366 ; Jumper et al., "Highly accurate protein structure prediction with AlphaFold", *Nature* (2021) — https://doi.org/10.1038/s41586-021-03819-2 ; Abramson et al., "Accurate structure prediction of biomolecular interactions with AlphaFold 3", *Nature* (2024) — https://doi.org/10.1038/s41586-024-07487-w ; Lam et al., "Learning skillful medium-range global weather forecasting", *Science* (2023) — https://doi.org/10.1126/science.adi2336 ; Merchant et al., "Scaling deep learning for materials discovery", *Nature* (2023) — https://doi.org/10.1038/s41586-023-06735-9 ; Batzner et al., "E(3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials", *Nature Communications* (2022) — https://doi.org/10.1038/s41467-022-29939-5 ; Kapoor and Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science", *Patterns* (2023) — https://doi.org/10.1016/j.patter.2023.100804 ; Udrescu and Tegmark, "AI Feynman: A physics-inspired method for symbolic regression", *Science Advances* (2020) — https://doi.org/10.1126/sciadv.aay2631 ; Lakshminarayanan, Pritzel and Blundell, "Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles", NeurIPS (2017) — https://arxiv.org/abs/1612.01474 ; Angelopoulos and Bates, "A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification" (2021) — https://arxiv.org/abs/2107.07511
- **Courses and books (free):** Bronstein, Bruna, Cohen and Veličković, *Geometric Deep Learning: Grids, Groups, Graphs, Geodesics, and Gauges* (2021) — https://geometricdeeplearning.com/ ; MIT OpenCourseWare 18.085/18.335 for numerical methods — https://ocw.mit.edu/ ; Deisenroth, Faisal and Ong, *Mathematics for Machine Learning* (free PDF) — https://mml-book.github.io/ ; Rasmussen and Williams, *Gaussian Processes for Machine Learning* (free PDF) — https://gaussianprocess.org/gpml/
- **Software:** JAX — https://docs.jax.dev/ ; PyTorch — https://docs.pytorch.org/ ; `e3nn` — https://docs.e3nn.org/ ; DeepXDE — https://deepxde.readthedocs.io/ ; `neuraloperator` — https://neuraloperator.github.io/ ; PySR — https://astroautomata.com/PySR/ ; ASE — https://wiki.fysik.dtu.dk/ase/ ; OpenMM — https://openmm.org/ ; scikit-learn and GPyTorch; MACE — https://mace-docs.readthedocs.io/
- **Data:** QM9 and MD17 via MoleculeNet and `sGDML`; Materials Project — https://next-gen.materialsproject.org/ ; Protein Data Bank — https://www.rcsb.org/ ; ERA5 reanalysis via the Copernicus Climate Data Store — https://cds.climate.copernicus.eu/ ; Open Catalyst Project — https://opencatalystproject.org/ ; WeatherBench 2 — https://sites.research.google/weatherbench/
- **Paid, optional:** commercial quantum-chemistry and molecular-dynamics licences, and GPU rental beyond free tiers. Every lab is sized for a free Colab or Kaggle GPU session, or a CPU with patience.

## Sources

All checked October 2026.

- Jumper et al., "Highly accurate protein structure prediction with AlphaFold", *Nature* 596 (2021) — https://doi.org/10.1038/s41586-021-03819-2
- Abramson et al., "Accurate structure prediction of biomolecular interactions with AlphaFold 3", *Nature* 630 (2024) — https://doi.org/10.1038/s41586-024-07487-w
- The Nobel Prize in Chemistry 2024 — https://www.nobelprize.org/prizes/chemistry/2024/summary/
- Lam et al., "Learning skillful medium-range global weather forecasting", *Science* 382 (2023) — https://doi.org/10.1126/science.adi2336
- ECMWF, launch of AIFS Single v1 as an operational machine-learning forecasting system (Feb 2025) — https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwf-launches-aifs-single-v1-its-first-operational-machine
- Merchant et al., "Scaling deep learning for materials discovery", *Nature* 624 (2023) — https://doi.org/10.1038/s41586-023-06735-9
- Kapoor and Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science", *Patterns* 4 (2023) — https://doi.org/10.1016/j.patter.2023.100804
- Raissi, Perdikaris and Karniadakis, "Physics-informed neural networks", *Journal of Computational Physics* 378 (2019) — https://doi.org/10.1016/j.jcp.2018.10.045
- Li et al., "Fourier Neural Operator for Parametric Partial Differential Equations", ICLR 2021 — https://arxiv.org/abs/2010.08895
- Batzner et al., "E(3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials", *Nature Communications* 13 (2022) — https://doi.org/10.1038/s41467-022-29939-5
- Angelopoulos and Bates, "A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification" (2021) — https://arxiv.org/abs/2107.07511

_Last reviewed: 2026-10_
