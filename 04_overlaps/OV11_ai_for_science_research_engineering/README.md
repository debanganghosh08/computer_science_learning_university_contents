# OV11 · AI for Science and Research Engineering

| Composed of | Overlap courses | When | Typical entry majors | Market pages |
|---|---|---|---|---|
| [DLR304](../../03_majors/deep_learning/year_3/DLR304_training_deep_networks_optimization/README.md) · [DSC301](../../03_majors/data_science/year_3/DSC301_statistical_inference_and_modeling/README.md) · [MLE501](../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md) | [OV11A](OV11A_scientific_machine_learning_and_ai_for_discovery/README.md) · [OV11B](OV11B_research_software_engineering/README.md) | Year 4 (semesters 7–8) | Deep Learning, Data Science, Machine Learning Engineering, Computer Science (Theory, Systems and Research) | [DLR](../../06_career_and_market_readiness/01_market_map/roles/DLR_deep_learning.md) · [DSC](../../06_career_and_market_readiness/01_market_map/roles/DSC_data_science.md) · [MLE](../../06_career_and_market_readiness/01_market_map/roles/MLE_machine_learning_engineering.md) |

## The job this overlap maps to

A **research engineer for science** builds the model that produces a scientific claim, and then builds the software that lets someone else believe it. Those are two different jobs that the same person increasingly has to do, which is why this overlap exists.

The first half is **scientific machine learning**: choosing the right formulation for a problem (surrogate, emulator, inverse problem, generative design, symbolic discovery), putting known structure into the model instead of hoping the data supplies it (conservation laws, symmetries and equivariance, boundary conditions, dimensional analysis), quantifying uncertainty so the prediction can be acted on, designing splits that resist leakage, and running the discovery loop — active learning or Bayesian optimisation over experiments — with an honest baseline to compare against.

The second half is **research software engineering**: taking the code that produced the result and making it installable, tested, numerically understood, deterministic to a stated level, reproducible from one command, scalable on a cluster, versioned alongside its data, citable with a DOI, and maintainable by someone who is not you.

Common titles: Research Software Engineer (RSE), Research Engineer, Research ML Engineer, Scientific Machine Learning Engineer, Computational Scientist, ML Engineer in drug discovery / materials / weather / energy, Research Infrastructure Engineer. The RSE title now has its own professional associations (the Society of Research Software Engineering in the UK, US-RSE, de-RSE in Germany), which is a useful signal that this is a career path and not a stage of a PhD.

## Why this overlap exists

The two halves fail separately, and both failures are documented.

- A **deep learning specialist** can train anything but may not know that the split is leaking, that the baseline is missing, or that a mean absolute error is not how the domain judges a model. Kapoor and Narayanan's survey of leakage in machine-learning-based science (*Patterns*, 2023) found this failure across many fields: results that did not survive a corrected evaluation.
- A **data scientist or statistician** knows about estimation, design and uncertainty but may lack the engineering to train a structured model at scale or to make a GPU pipeline repeatable.
- Both of them tend to leave behind a **script, not software**. The practice literature has said what to do about it for a decade (Wilson et al., "Best Practices for Scientific Computing", 2014, and "Good Enough Practices", 2017), journals and conferences now badge artefacts (ACM Artifact Review and Badging), software is expected to be citable (software citation principles, 2016; Citation File Format), and data is expected to be FAIR (Wilkinson et al., 2016). The gap between that expectation and ordinary research code is where RSE jobs come from.

The upside is equally documented, which is why the funding exists: AlphaFold (Jumper et al., *Nature*, 2021) and AlphaFold 3 (Abramson et al., *Nature*, 2024), recognised by the 2024 Nobel Prize in Chemistry; GraphCast for medium-range weather forecasting (Lam et al., *Science*, 2023), with ECMWF putting its own machine-learning forecast system, AIFS Single v1, into operations in February 2025; GNoME for materials discovery (Merchant et al., *Nature*, 2023). Each is a learned model used as an instrument, inside a pipeline someone has to maintain.

**Analysis.** The scarce person in this field is not the one who can train a network or the one who can package software — it is the one who can do both and therefore be trusted about what a result shows. Public job descriptions for research engineers ask for exactly that pairing, and the reproducibility literature is the reason.

## Before you start

Catalog prerequisites for both overlap courses ([catalog.json](../../catalog.json)): **[DLR304](../../03_majors/deep_learning/year_3/DLR304_training_deep_networks_optimization/README.md)** Training Deep Networks and **[DSC301](../../03_majors/data_science/year_3/DSC301_statistical_inference_and_modeling/README.md)** Statistical Inference and Modeling. [MLE501](../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md) is the third composing course and is taken in Year 5, after the overlap.

If you come from deep learning, take DSC301 in Year 3 as a priority elective: the hardest parts of OV11A — uncertainty, experimental design, telling a real effect from a benchmark artefact — are DSC301 applied with more compute. If you come from data science, take [DLR301](../../03_majors/deep_learning/year_3/DLR301_neural_networks_from_scratch_autograd/README.md) and DLR304, because OV11A adds structure to networks you must already know how to train. Everyone should have [CS205 Software Engineering I](../../02_year_2_core_computer_science/semester_3/CS205_software_engineering_i_design_testing/README.md) before OV11B — it is strongly recommended and the course assumes testing and version control as habits, not topics. [FND116 Probability and Statistics I](../../01_year_1_foundations/semester_2/FND116_probability_and_statistics_i/README.md) and [CS206 Mathematics for Machine Learning](../../02_year_2_core_computer_science/semester_3/CS206_mathematics_for_machine_learning/README.md) are the mathematical floor.

## How to sequence the courses

| Semester | From your major | Composing and recommended courses | Overlap course |
|---|---|---|---|
| 5 (Y3) | Major core | **DLR301** and **DSC301** (take whichever is outside your major as an elective); CS205 if not already taken | — |
| 6 (Y3) | Major core | **DLR304**; [DSC304 Experimental Design and Causal Inference](../../03_majors/data_science/year_3/DSC304_experimental_design_and_causal_inference/README.md) recommended; [DLR305 Generative Models](../../03_majors/deep_learning/year_3/DLR305_generative_models_vaes_gans_and_diffusion/README.md) if you will do generative design | — |
| 7 (Y4) | Major advanced | — | **OV11A** Scientific Machine Learning and AI for Discovery |
| 8 (Y4) | Major advanced | [MLE404 Efficient Inference](../../03_majors/machine_learning_engineering/year_4/MLE404_efficient_inference_quantization_distillation/README.md) or [MLE402 Distributed Training](../../03_majors/machine_learning_engineering/year_4/MLE402_distributed_training_and_large_scale_ml/README.md) recommended if your workloads are large | **OV11B** Research Software Engineering |
| 9–10 (Y5) | [MLE501](../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md), [DLR501](../../03_majors/deep_learning/year_5/DLR501_frontier_seminar_interpretability_reasoning/README.md) or [DSC501](../../03_majors/data_science/year_5/DSC501_frontier_seminar_bayesian_methods_causal_ml/README.md); [RES501](../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md) and [RES502](../../05_shared_years_3_to_5/RES502_reading_reproducing_and_extending_papers/README.md) | — | The capstone below, as a [THS501](../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md)/[THS502](../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md) topic |

How the pieces divide the work, so nothing is taught twice:

- **DLR304** owns optimisation, normalisation, schedules and the craft of making a network train.
- **DSC301** owns estimation, hypothesis testing, intervals, experimental design and Bayesian basics.
- **MLE501** (Year 5) owns research engineering at the frontier: reading, reproducing and extending current papers.
- **OV11A** owns the science: formulation, structure in the model, uncertainty, leakage-resistant evaluation, discovery loops, interpretation, and writing a result a journal would accept.
- **OV11B** owns the software: packaging, environments, numerical and stochastic testing, determinism and provenance, workflows, data and model versioning, profiling and scaling on a cluster, release with a DOI, and review.

**Take A before B.** OV11A deliberately leaves the engineering debt it creates for OV11B to pay, and OV11B's projects are written to be applied to the code you already have.

## The two overlap courses

| Course | Semester | What you can do at the end |
|---|---|---|
| [OV11A · Scientific Machine Learning and AI for Discovery](OV11A_scientific_machine_learning_and_ai_for_discovery/README.md) | 7 | Classify a scientific problem into the right formulation and justify it; encode conservation laws, symmetries and boundary conditions and measure what the structure buys; implement physics-informed networks and neural operators and compare them with a classical solver; build an equivariant molecular or interatomic model and evaluate it the way the domain does; quantify uncertainty with ensembles, Bayesian approximations and conformal prediction and demonstrate calibration under shift; design splits that resist leakage and detect leakage in someone else's pipeline; run an active-learning loop and report discovery rate against real baselines; extract interpretable relationships and state honestly what they establish ([labs and projects](OV11A_scientific_machine_learning_and_ai_for_discovery/projects.md)) |
| [OV11B · Research Software Engineering](OV11B_research_software_engineering/README.md) | 8 | Diagnose a research codebase and produce a costed remediation plan; restructure scripts into an installable package with a stable interface; specify an environment that rebuilds years later; test numerical code with tolerances you can derive and stochastic code with statistical tests; control and document nondeterminism; build a reproducible pipeline with provenance and restartability; version data and models with checksums; profile, optimise and run strong- and weak-scaling studies on a scheduler such as Slurm; release software a stranger can use, with documentation, licence, `CITATION.cff` and a DOI; review research artefacts as a reviewer would ([labs and projects](OV11B_research_software_engineering/projects.md)) |

## Capstone: a scientific result another group can reproduce

**Brief.** Produce one defended scientific result with a learned model, and ship the research software that supports it. Pick a domain with open data — molecular properties, materials, a PDE system, weather reanalysis, astronomy, genomics or an open dataset from a local research group — and state the scientific question in one sentence before you touch a model. The deliverable is two things that must both hold: a claim with honest uncertainty, and an artefact a stranger can install and run.

**Acceptance criteria (all measurable).**

1. **A stated claim.** One sentence naming the quantity, the population, the effect size and the uncertainty. Written before the experiments, kept under version control, and either confirmed or reported as a negative result.
2. **Formulation and baselines.** The formulation is justified in writing against at least two alternatives. Three baselines are reported: a domain heuristic or classical method, a plain network of comparable size, and the published state of the art if one exists for the dataset.
3. **Structure, measured.** At least one piece of known structure (symmetry or equivariance, a conservation law, a boundary condition, a dimensional constraint) is added, and its effect is reported as an ablation with intervals on accuracy, data efficiency and compute cost. "The structure did not help" is an acceptable, publishable result if measured.
4. **Leakage-resistant evaluation.** The split is scaffold, time, group or cluster based, justified in writing, with a documented leakage audit (duplicate and near-duplicate detection, unit and provenance checks) and the count of records it removed. A random split is reported alongside only to show the size of the inflation it would have caused.
5. **Calibrated uncertainty.** Prediction intervals from at least two methods (for example a deep ensemble and conformal prediction), with coverage measured on held-out data **and** on a deliberately shifted subset, and the coverage gap reported rather than hidden.
6. **Statistical honesty.** Every comparison carries a confidence interval, seeds are varied (at least five runs where compute allows) and reported as a distribution, the number of comparisons made is stated, and any multiple-comparison correction is named.
7. **Discovery loop or domain evaluation.** Either an active-learning / Bayesian-optimisation loop reporting discovery rate against random and heuristic baselines over a fixed budget, or an evaluation protocol agreed in writing with a domain reader as being how the field actually judges such a model.
8. **Installable software.** `pip install .` (or the ecosystem equivalent) works in a clean container; a documented command reproduces the headline number; a lockfile and a container recipe pin the environment, with a written fallback if a pin stops resolving.
9. **Tests that mean something.** Unit tests with tolerances derived from an error analysis you can defend; at least three property-based tests of invariants (conservation, symmetry, permutation or unit invariance); regression tests on reference outputs; and a statistical test for stochastic output that distinguishes a real regression from seed variation. Coverage of the numerical core is reported.
10. **Determinism, stated not assumed.** Every source of nondeterminism is listed (seeds, library flags, reduction order, GPU kernels, data loading) with the guarantee level the project promises, and a test demonstrates that level holds twice on the same hardware.
11. **Reproducible pipeline and provenance.** A workflow manager runs raw data → result from one command, with caching, restartability and recorded provenance for every artefact; data and model versions carry checksums and a retention plan.
12. **Scaling study.** A profile identifying the real bottleneck before and after optimisation, with the speed-up measured, plus a strong- and weak-scaling study on at least four worker counts, interpreted correctly (including where it stops scaling and why).
13. **Release and citation.** Documentation with runnable examples, a licence, a versioning policy, a changelog, `CITATION.cff`, a Zenodo DOI, and a contribution and governance note.
14. **Independent reproduction.** A classmate who has not worked on the project installs it, runs it and reproduces the headline number from the documentation alone, within three hours, and files at least three review comments in the style of a Journal of Open Source Software review. Their report is part of the deliverable.
15. **Honest write-up.** A short paper-style document: claim, method, uncertainty, baselines, ablations, negative results, threats to validity, and one paragraph stating precisely what the result does and does not establish — written to be acceptable to a domain scientist.

**What it proves.** You can produce a scientific claim and the evidence an outsider needs to believe it. That is the whole value of a research engineer, and it is also the shape of a thesis.

## Roles it leads to

| Role | What people in it do | Typical first step after this overlap |
|---|---|---|
| Research Software Engineer | Build, test, scale, document and maintain the software a research group depends on | OV11B P3 plus the capstone's independent reproduction report; RSE groups in universities, national labs and institutes |
| Research engineer / research ML engineer | Build and train models for a research agenda; own experiments and infrastructure | OV11A P3 plus [MLE501](../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md) |
| Scientific ML engineer (industry R&D) | Surrogates, emulators and design loops in drug discovery, materials, chemicals, energy, semiconductors or weather | OV11A plus a domain project; industrial laboratories hire for exactly the model-plus-trust pairing |
| Computational scientist | Numerical methods, solvers and HPC workloads, now with learned components | OV11B Chapter 8 plus a scaling study on a real cluster |
| Research infrastructure / HPC engineer | Clusters, schedulers, storage, reproducible environments for many groups | OV11B plus [OPS302 Linux Systems Administration](../../03_majors/devops_sre_platform_engineering/year_3/OPS302_linux_systems_administration_in_depth/README.md) |
| Data steward / reproducibility engineer | FAIR data, provenance, artefact review, open-science infrastructure | OV11B Chapters 7 and 9 plus [DEN404 Data Governance](../../03_majors/data_engineering/year_4/DEN404_data_governance_lineage_and_privacy_engineering/README.md) as an elective |
| PhD or research-track route | Publish, reproduce and extend; eventually lead a research agenda | [RES501](../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md), [RES502](../../05_shared_years_3_to_5/RES502_reading_reproducing_and_extending_papers/README.md), [THS501](../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) → [THS502](../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md) |

Interview loops for these roles usually include a paper critique ("what is this paper's strongest claim, and what experiment would most threaten it?"), a code-review exercise on scientific code, a numerical debugging question, and a discussion of a project you reproduced; see the [DLR](../../06_career_and_market_readiness/01_market_map/roles/DLR_deep_learning.md), [DSC](../../06_career_and_market_readiness/01_market_map/roles/DSC_data_science.md) and [MLE](../../06_career_and_market_readiness/01_market_map/roles/MLE_machine_learning_engineering.md) market pages, and prepare with [CAR401](../../05_shared_years_3_to_5/CAR401_career_lab_ii_interviews_system_design_and_ai/README.md).

## Sources

All checked October 2026.

- Jumper et al., "Highly accurate protein structure prediction with AlphaFold", *Nature* 596 (2021) — https://doi.org/10.1038/s41586-021-03819-2 ; Abramson et al., "Accurate structure prediction of biomolecular interactions with AlphaFold 3", *Nature* 630 (2024) — https://doi.org/10.1038/s41586-024-07487-w ; The Nobel Prize in Chemistry 2024 — https://www.nobelprize.org/prizes/chemistry/2024/summary/
- Lam et al., "Learning skillful medium-range global weather forecasting", *Science* 382 (2023) — https://doi.org/10.1126/science.adi2336 ; ECMWF, launch of AIFS Single v1 (Feb 2025) — https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwf-launches-aifs-single-v1-its-first-operational-machine
- Merchant et al., "Scaling deep learning for materials discovery", *Nature* 624 (2023) — https://doi.org/10.1038/s41586-023-06735-9
- Kapoor and Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science", *Patterns* 4 (2023) — https://doi.org/10.1016/j.patter.2023.100804
- Wilson et al., "Best Practices for Scientific Computing", *PLOS Biology* 12 (2014) — https://doi.org/10.1371/journal.pbio.1001745 ; "Good Enough Practices in Scientific Computing", *PLOS Computational Biology* 13 (2017) — https://doi.org/10.1371/journal.pcbi.1005510
- Wilkinson et al., "The FAIR Guiding Principles for scientific data management and stewardship", *Scientific Data* 3 (2016) — https://doi.org/10.1038/sdata.2016.18 ; Smith, Katz and Niemeyer, "Software citation principles", *PeerJ Computer Science* 2 (2016) — https://doi.org/10.7717/peerj-cs.86 ; Citation File Format — https://citation-file-format.github.io/
- ACM, Artifact Review and Badging version 1.1 — https://www.acm.org/publications/policies/artifact-review-and-badging-current ; Journal of Open Source Software review criteria — https://joss.readthedocs.io/en/latest/review_criteria.html ; The Turing Way — https://book.the-turing-way.org/
- Research Software Engineering associations: Society of Research Software Engineering (UK) — https://society-rse.org/ ; US-RSE — https://us-rse.org/ ; de-RSE (Germany) — https://de-rse.org/
- Angelopoulos and Bates, "A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification" (2021) — https://arxiv.org/abs/2107.07511
- Course prerequisites and paths: [`catalog.json`](../../catalog.json)

_Last reviewed: 2026-10_
