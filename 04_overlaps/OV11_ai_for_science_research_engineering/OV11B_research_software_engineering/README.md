# OV11B · Research Software Engineering

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 8 | 4 (≈ 120 hours) | L3 → L4 | [DLR304](../../../03_majors/deep_learning/year_3/DLR304_training_deep_networks_optimization/README.md), [DSC301](../../../03_majors/data_science/year_3/DSC301_statistical_inference_and_modeling/README.md); strongly recommended [OV11A](../OV11A_scientific_machine_learning_and_ai_for_discovery/README.md) and [CS205](../../../02_year_2_core_computer_science/semester_3/CS205_software_engineering_i_design_testing/README.md) | [MLE501](../../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md), [RES501](../../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md), [RES502](../../../05_shared_years_3_to_5/RES502_reading_reproducing_and_extending_papers/README.md), [THS501](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) |

The second of the two courses in the **[OV11 AI for Science and Research Engineering](../README.md)** overlap, built on [DLR304](../../../03_majors/deep_learning/year_3/DLR304_training_deep_networks_optimization/README.md) × [DSC301](../../../03_majors/data_science/year_3/DSC301_statistical_inference_and_modeling/README.md) × [MLE501](../../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md). [OV11A](../OV11A_scientific_machine_learning_and_ai_for_discovery/README.md) produced a defended scientific result and a first honest reproducibility bundle. OV11B turns that bundle into research software: installable, tested, numerically understood, scalable on a cluster, versioned with its data, citable with a DOI, and maintainable by someone who is not you. Take A before B — OV11B's projects are written to be applied to the code you already have.

**What it assumes from each parent major**

- From **[deep learning](../../../03_majors/deep_learning/README.md)**: [DLR304](../../../03_majors/deep_learning/year_3/DLR304_training_deep_networks_optimization/README.md) for training dynamics, mixed precision, and the practical behaviour of GPU workloads. This course asks you to make those runs deterministic enough to trust, cheap enough to repeat, and distributed when they must be.
- From **[data science](../../../03_majors/data_science/README.md)**: [DSC301](../../../03_majors/data_science/year_3/DSC301_statistical_inference_and_modeling/README.md) for the statistics that decide whether a difference between two runs is real. "Is this a regression or is it the seed?" is a hypothesis test, and the course treats numerical regression testing as a statistical problem.
- From the **core**: [CS205](../../../02_year_2_core_computer_science/semester_3/CS205_software_engineering_i_design_testing/README.md) for design, testing and collaboration. OV11B does not re-teach version control, code review or unit testing; it applies them to a setting with floating-point output, 400 GB inputs, a shared cluster and a paper deadline.
- From **OV11A**: a scientific project with code, data and a claim. Students arriving without OV11A may bring any research codebase they have permission to work on, including an open-source scientific package.

## Why this course matters now

Research software is the instrument most modern science is done with, and it is usually written by people who were never taught to write it. The consequences are documented: Kapoor and Narayanan traced a reproducibility crisis across 17 fields to pipeline errors that better engineering practice would have caught ([*Patterns*, 2023](https://doi.org/10.1016/j.patter.2023.100804)); the FAIR principles were published in 2016 because research data was routinely unfindable and unreusable ([Wilkinson et al., *Scientific Data*](https://doi.org/10.1038/sdata.2016.18)); software citation principles were published in 2016 because the software behind results was not being credited or even recorded ([Smith, Katz and Niemeyer, *PeerJ Computer Science*](https://doi.org/10.7717/peerj-cs.86)). The profession responded by creating a job title: research software engineer, now with national associations in the UK, the United States, Germany, the Netherlands and elsewhere, and with permanent posts at universities, national laboratories and institutes. Major conferences now badge artefacts for availability and reproducibility under the ACM's badging scheme ([ACM](https://www.acm.org/publications/policies/artifact-review-and-badging-current)), and funders increasingly require a data and software management plan.

AI changes the surface of this work substantially. Assistants are good at exactly the things research code lacks — docstrings, type hints, tests for pure functions, packaging files, CI configuration, refactors of a 2,000-line script into modules — and they are fast enough to make "we never had time" an obsolete excuse. They are also enthusiastic about changing numerics while tidying code, which in research software is the difference between a refactor and a retraction. The engineer's job becomes: accept the speed, and build the harness that proves the numbers did not move.

## Learning outcomes

By the end you can:

1. **Diagnose** a research codebase against a published practice checklist and **produce** a prioritised remediation plan with effort estimates.
2. **Restructure** a script-based project into an installable, importable package with a stable public interface and a command-line entry point.
3. **Specify** an environment that rebuilds years later: pinned dependencies, lockfiles, containers, and a documented fallback when a pin no longer resolves.
4. **Test** numerical code: unit tests with tolerances justified by error analysis, property-based tests, regression tests on reference outputs, and statistical tests for stochastic output.
5. **Control** nondeterminism: seeds, library determinism flags, parallel reduction order, GPU kernel variation, and a written statement of the reproducibility level the project guarantees.
6. **Build** a reproducible pipeline with a workflow manager, caching, provenance and restartability, and **re-run** it end to end from one command.
7. **Version** data and models alongside code, with checksums, provenance and a retention plan.
8. **Profile and scale** a workload: find the real bottleneck, optimise it with measurement, run a strong- and weak-scaling study, and use a scheduler such as Slurm correctly and considerately.
9. **Release** software a stranger can use: documentation with runnable examples, licence, versioning policy, changelog, `CITATION.cff`, a Zenodo DOI, and a contribution and governance note.
10. **Review** research code and artefacts as a reviewer would, and **use** AI assistance with a numerical safety net that catches silent changes.

## Chapters and lessons

### Chapter 1 · The state of research code (week 1)

| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Why it looks like this | Incentives: papers not packages, one-person projects, short contracts, unknown lifespan, data that arrives late; which habits are rational responses and which are just costly | Write the honest history of your own OV11A codebase: what you did under time pressure and why |
| 1.2 The practice literature | Wilson et al., "Best Practices for Scientific Computing" (*PLOS Biology*, 2014) and "Good Enough Practices in Scientific Computing" (*PLOS Computational Biology*, 2017); The Turing Way; the minimum that is actually achievable in a research group | Score your project against the "good enough" checklist; list every failing item |
| 1.3 What reproducibility means | Re-run (same code, same data, same person), replicate (same method, new implementation), and everything between; the ACM badging vocabulary; choosing the level you will guarantee | Write your project's reproducibility statement: what you promise and what you do not |
| 1.4 The RSE role | Research software engineering as a profession: national associations, career tracks, how RSEs are funded and credited; what a group expects in the first month | Read one RSE job advertisement and map it to this syllabus |

**Check your understanding:** Which of your shortcuts would cost you most if a reviewer asked for the code tomorrow? Why is "replicate" sometimes a stronger claim than "re-run"? What does an RSE do that a postdoc with good habits does not?

### Chapter 2 · Project structure and packaging (week 2)

| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Layout | `src/` layout, separating library from scripts from notebooks from configuration; where data, outputs and figures live; what belongs in version control and what does not | Restructure your project; make the import work from a clean checkout |
| 2.2 Packaging | `pyproject.toml`, build backends, entry points, extras, optional heavy dependencies, versioning with `setuptools-scm` or an equivalent; compiled extensions in outline | Publish an installable package to TestPyPI; install it in a fresh environment and run the entry point |
| 2.3 Configuration | Configuration as data (YAML or TOML), hierarchical overrides, the experiment-config file as part of the result record; why command-line flags scattered in notebooks lose results | Convert every hard-coded path and hyperparameter into configuration; record the config with each run |
| 2.4 Notebooks, honestly | Where notebooks belong (exploration, figures, teaching) and where they do not (pipelines, library code); `jupytext` or a paired script, clearing outputs, testing notebooks in CI with `nbval` | Convert one pipeline notebook to a module plus a thin notebook; put the notebook in CI |
| 2.5 Interfaces | Designing the public API a collaborator will call; keeping it small; deprecation policy; `__all__` and documented stability | Write the public API for your package in 10 functions or fewer and justify each |

**Check your understanding:** Why does the `src/` layout catch a class of bug that a flat layout hides? What belongs in the configuration file rather than the code, and what is the test? Which of your notebook cells is really library code?

### Chapter 3 · Environments that survive (week 3)

| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Pinning | Abstract dependencies versus concrete locks; `pip` with a lockfile, `uv`, `conda`/`mamba`, `pixi`; transitive pins; platform-specific wheels and CUDA builds | Produce a lockfile; rebuild from it on a different machine and diff the resolved versions |
| 3.2 Containers | Docker and Apptainer/Singularity for HPC (where you have no root); image layers, size, build reproducibility, base-image drift; mounting data rather than baking it in | Build a container and run your pipeline inside it on a machine you did not build it on |
| 3.3 Decay | What breaks after two years: yanked packages, dropped Python versions, CUDA and driver mismatches, vanished URLs; the archival strategy (vendored wheels, a container in a registry with a DOI) | Write the five-year plan for rebuilding your environment, with the fallback at each step |
| 3.4 Hardware variation | CPU instruction sets, GPU architectures, BLAS implementations, and how each changes your numbers; recording the hardware with the result | Run one benchmark across two environments; report the numerical difference |

**Check your understanding:** Why is a container not sufficient for reproducibility on its own? What is the first thing to fail when you rebuild a 2023 environment today? Which of your results would change on a different BLAS?

### Chapter 4 · Testing numerical and stochastic code (weeks 4–5)

| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Floating point, usable knowledge | Machine epsilon, catastrophic cancellation, summation order, `float32` versus `float64` in a pipeline, mixed precision, and how to choose a tolerance instead of guessing one | Find a cancellation bug in provided code; derive the tolerance your test should use |
| 4.2 What to test in science code | Analytic solutions and limits, conservation and invariants, symmetry and equivariance checks, convergence order under refinement, dimensional consistency, known reference values from the literature | Write one test of each kind for your package |
| 4.3 Property-based testing | `hypothesis` for numerical code: invariants, round trips, metamorphic relations ("doubling the input doubles the output"), shrinking a failing case | Add property tests; report at least one real bug they found |
| 4.4 Regression and golden outputs | Reference outputs with tolerances, approval-style tests for figures and tables, when to update a golden file and how to record why | Build the regression suite over your OV11A results |
| 4.5 Stochastic output | Seeds are not enough: testing distributions, tolerance from repeated runs, statistical tests for "did this change matter", and the multiple-comparison trap in CI | Build a statistical regression test that can distinguish a real change from seed noise with a stated power |
| 4.6 Coverage and CI for research code | What coverage means here, slow-test tiers, GPU tests you cannot run in CI, nightly jobs, caching datasets in CI | Set up CI with a fast tier on every push and a slow tier nightly |

**Check your understanding:** Why is a fixed-seed equality test both the most common and the weakest regression test in research code? How do you choose a tolerance from first principles instead of from the failure message? What test would have caught your worst OV11A bug?

### Chapter 5 · Determinism and provenance (week 6)

| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Sources of nondeterminism | Seeds in several libraries, data-loader worker order, atomic additions and reduction order on GPU, non-deterministic kernels, thread counts, hash seeds, timestamps | Enumerate every source in your pipeline; eliminate or document each |
| 5.2 Determinism flags and their cost | Library determinism settings and their speed penalty; deciding whether bitwise determinism is worth it; stating the level you guarantee | Measure the throughput cost of full determinism in your training run |
| 5.3 Provenance records | Recording code version (including dirty state), config, data checksums, environment, hardware, random seeds and run duration for every result; W3C PROV and RO-Crate as standards; the run manifest | Make every output file traceable to a run manifest; test it by auditing a figure back to its inputs |
| 5.4 Experiment tracking | Lightweight (a run directory plus a manifest) versus tracking servers (MLflow, Weights & Biases, Aim); keeping results after the service or grant ends | Set up tracking that still works offline and after export |

**Check your understanding:** Which nondeterminism in your pipeline is worth paying to remove, and which should just be documented? What does "dirty working tree" mean for a published figure? Could you prove tomorrow which commit produced Figure 3?

### Chapter 6 · Pipelines and workflows (week 7)

| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Why a workflow manager | Dependency graphs, caching and resumption, partial re-runs, parallelism, and the end of "run these seven scripts in order" | Convert your pipeline to Snakemake or Nextflow; make it resume after a kill |
| 6.2 The options | Snakemake, Nextflow, Make, Dask, Parsl, and cloud or cluster back ends; choosing by the shape of your work rather than by fashion | Justify your choice in one page against two alternatives |
| 6.3 Data flow at scale | Chunking, streaming, columnar formats (Parquet, Zarr, HDF5), lazy evaluation, memory limits, scratch space and quota | Reprocess a dataset larger than your RAM; report peak memory and wall time |
| 6.4 Idempotence and restartability | Atomic output writes, partial-output cleanup, checkpointing long runs, safe re-runs after a node failure | Kill your pipeline at five random points; show it always resumes to the same result |

**Check your understanding:** What does caching buy you on the day before a deadline? Why are atomic writes essential on a shared cluster? Which stage of your pipeline cannot be restarted, and what would that cost?

### Chapter 7 · Data and model management (week 8)

| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Versioning data | Checksums and content addressing, DVC and `git-annex`, Git LFS and its limits, immutable raw data with derived layers | Version your dataset; prove a changed input invalidates exactly the right outputs |
| 7.2 Formats and metadata | Choosing a format for the access pattern; schemas and units in metadata; the Croissant metadata format for ML datasets; README files that answer a stranger's questions | Write the dataset card for your data, including provenance, licence and known issues |
| 7.3 FAIR in practice | Findable, Accessible, Interoperable, Reusable (Wilkinson et al., 2016); persistent identifiers, repositories (Zenodo, Figshare, Dryad, domain repositories), embargoes and sensitive data | Deposit a dataset (or a documented sample) and record the DOI |
| 7.4 Model artefacts | Model cards, checkpoint provenance, licence inheritance from training data and base models, size and retention | Write the model card and the retention plan |
| 7.5 Ethics and restrictions | Human-subject and clinical data, consent, de-identification limits, controlled-access repositories, dual-use review in biology and chemistry, export control in outline | Classify your data and state the handling rules it requires |

**Check your understanding:** Why is a checksum more useful than a filename in a methods section? What makes data "interoperable" in a way a stranger benefits from? What would you refuse to deposit publicly, and where would it go instead?

### Chapter 8 · Performance and scale (weeks 9–10)

| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Measure first | Profiling with `cProfile`, `py-spy`, line profilers, `nvidia-nsight` and `torch.profiler`; flame graphs; the rule that the bottleneck is never where you guessed | Profile your pipeline; report the top three costs and how much each could save |
| 8.2 Single-node speed | Vectorisation, avoiding copies, memory layout and cache behaviour, `numba` and Cython, `multiprocessing` versus threads, GPU kernels through array libraries | Make one stage 10× faster with measurement at each step; show the numbers are unchanged |
| 8.3 Clusters and schedulers | Slurm: partitions, `sbatch` and job arrays, resource requests, fair share, why over-requesting hurts everyone; module systems and site policies | Run a 100-task job array; report queue time, run time and efficiency |
| 8.4 Distributed work | Data versus model parallelism in outline, `torch.distributed`, MPI concepts, Dask and Parsl for task parallelism; communication as the usual limit | Scale one workload to four processes or GPUs; report the speedup and where it stops |
| 8.5 Scaling studies | Strong and weak scaling, Amdahl's law, efficiency plots, and reporting scaling honestly in a paper | Produce a strong- and a weak-scaling plot with efficiency annotated |
| 8.6 Cost and carbon | GPU-hours as a budget, cost per result, energy estimates and their uncertainty, choosing the cheaper experiment | Report the GPU-hours and estimated cost of your OV11A project and where you would cut it |

**Check your understanding:** Why does over-requesting memory on a shared cluster slow down your own work? What efficiency would make you stop adding processes? Which of your experiments gave the least information per GPU-hour?

### Chapter 9 · Documentation, release and citation (week 11)

| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Documentation that is used | The four kinds (tutorial, how-to, reference, explanation); runnable examples tested in CI with `doctest` or Sphinx `doctest`; API docs from docstrings with Sphinx or MkDocs | Publish documentation with at least one tutorial that CI runs |
| 9.2 Licensing | Permissive versus copyleft, licence compatibility with dependencies, data licences, institutional policy, why "no licence" means "nobody may use it" | Choose and apply a licence; check compatibility with every dependency |
| 9.3 Versioning and releases | Semantic versioning for research software, changelogs, deprecation windows, tagged releases, archiving a release to Zenodo for a DOI | Cut a tagged release with a changelog and mint a DOI |
| 9.4 Citation | Software citation principles (Smith, Katz and Niemeyer, 2016); `CITATION.cff`; citing software in a paper; a software paper in JOSS or a software metapaper | Add `CITATION.cff` and write the citation sentence for your methods section |
| 9.5 Community | `CONTRIBUTING.md`, code of conduct, issue and PR templates, governance for a project with two maintainers, succession when you graduate | Write the contribution and succession plan |

**Check your understanding:** Why does an untested example in the README become wrong within months? What does a DOI for software give a reader that a GitHub link does not? Who maintains your project after you leave, and have you asked them?

### Chapter 10 · Review and collaboration (week 12)

| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Reviewing research code | What to look for: the split, the tolerances, the seeds, the hard-coded paths, the silently dropped rows; reviewing a notebook; reviewing someone's numerics without being the domain expert | Review a classmate's package against a written checklist and file issues |
| 10.2 Artefact evaluation | ACM artefact badging; what evaluators actually run; the single-command rule; common reasons artefacts fail | Prepare your artefact for evaluation; have a classmate play the evaluator cold |
| 10.3 Working in a research group | Code review with people who did not ask for it, incremental improvement without a rewrite, teaching through pull requests, the politics of touching someone's script | Improve a classmate's project with a PR that changes no numbers, and get it merged |
| 10.4 Open-source contribution | Finding an issue in a scientific package, the contribution etiquette, tests required, review latency | Open one real pull request or well-researched issue upstream (documentation counts) |

**Check your understanding:** What is the first file you open when reviewing an unfamiliar scientific repository? Why do most artefacts fail on the environment rather than the science? How do you improve code someone is emotionally attached to?

### Chapter 11 · AI assistance with a safety net (weeks 13–14)

| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 What it does well here | Docstrings and type hints, tests for pure functions, packaging and CI configuration, mechanical refactors, converting a script to a module, explaining unfamiliar scientific code, drafting documentation | Have an assistant add tests and docstrings to a module; measure coverage gained and errors introduced |
| 11.2 The numerical safety net | Before accepting any AI refactor: a regression suite over reference outputs with justified tolerances, a statistical test for stochastic paths, and a diff of the result files — not only the code | Build the net, then run three AI refactors through it and report what it caught |
| 11.3 Characteristic failures | Changed summation order and dtype, swapped array axes, off-by-one in slicing, "simplified" numerics, removed guard clauses, invented API functions and plausible-but-wrong citations in generated documentation | Keep the course failure log with at least eight classified, reproducible examples |
| 11.4 Agents in a research workflow | Read-only analysis versus writing to a shared filesystem or submitting cluster jobs; quotas, approval gates, audit trails, and why an agent must never touch raw data | Design the permission model for an assistant that may propose PRs and run the fast test tier only |
| 11.5 Honesty in authorship | Disclosing tool use where a venue requires it, what remains your responsibility, and why generated text is still yours to verify | Write the tool-use statement your target venue would require |

**Check your understanding:** What is the minimum harness that makes an AI refactor of numerical code safe to merge? Which AI failure in your log would not have been caught by code review? What should an agent never be allowed to write to?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Codebase audit against the practice checklists | Prioritised remediation plan |
| 2 | 2 | Lab 2 · Restructure and package | Installable package on TestPyPI |
| 3 | 3 | Lab 3 · Lockfile, container, five-year plan | Rebuild on a second machine |
| 4 | 4 | Lab 4 · Numerical and property tests | **P1 due** |
| 5 | 4 | Lab 4 (cont.) · Regression and statistical tests | CI with fast and nightly tiers |
| 6 | 5 | Lab 5 · Determinism and provenance manifests | Figure-to-inputs audit |
| 7 | 6 | Lab 6 · Workflow manager and restartability | Pipeline resuming after five kills |
| 8 | 7 | Lab 7 · Data versioning and a DOI deposit | **P2 due** |
| 9 | 8 | Lab 8 · Profiling and a 10× stage | Mid-term (AI off): numerics, tolerances, determinism |
| 10 | 8 | Lab 9 · Cluster job arrays and a scaling study | Scaling and efficiency plots |
| 11 | 9 | Lab 10 · Documentation, licence, release, citation | Tagged release with DOI and `CITATION.cff` |
| 12 | 10 | Lab 11 · Peer review and artefact evaluation | Merged no-numbers-changed PR |
| 13 | 11 | Lab 12 · AI refactors through the safety net | Failure log |
| 14 | — | Integration week | **P3 due** |
| 15 | Review | Cold-start reproduction exam and oral defence of P3 | Final exam |

## Working with AI in this course

- **Use AI for:** docstrings, type hints and tests for pure functions; `pyproject.toml`, CI workflows and container files; mechanical refactors and script-to-module conversion; drafting tutorials, dataset cards and contribution guides; explaining unfamiliar scientific code you then verify.
- **Do without AI (drills):** deriving a tolerance from an error analysis; enumerating nondeterminism in a pipeline; reading a profile and deciding what to optimise; designing a statistical regression test; the mid-term and the cold-start reproduction exam are AI-off.
- **Verify AI output by:** running the regression suite over reference outputs and diffing result files, not only reviewing the diff of the code; running the statistical regression test for stochastic paths; checking that every generated API call exists in the installed version; confirming that every citation in generated documentation is real and says what is claimed.
- **Where AI still fails here:** the failure log in Lab 12 is the deliverable, with reproducible examples. The recurring ones are silent numerical changes during tidy-ups (dtype, summation order, axis order, slice bounds), removal of guard clauses that existed for a reason, confident use of functions that do not exist in your pinned version, environment files that resolve today and not next year, and documentation that cites papers that do not exist. The course's whole answer is the same: make the check automatic and cheap, then use the speed.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (12, with measured results) | 25% |
| Projects P1–P3 | 30% |
| Mid-term (AI off) | 10% |
| Peer review and artefact evaluation of a classmate's project | 5% |
| Final: cold-start reproduction exam (AI off) + oral defence of P3 | 30% |

**Mastery gate.** You pass when you can, with AI tools off: (1) take an unfamiliar research repository and get its headline result reproduced, or produce a precise diagnosis of why it cannot be, in three hours; (2) given a numerical function, write tests whose tolerances you can derive and defend; (3) state every source of nondeterminism in your own pipeline and the guarantee level you promise; (4) run a strong-scaling study on a cluster and interpret it correctly; (5) hand your project to a classmate who installs it, runs it and reproduces the headline number from the documentation alone.

## Industry reality

Research software engineering is a named career with permanent posts. Universities and institutes run central RSE groups; national laboratories and facilities employ them for simulation, instrument and data-pipeline software; eScience and digital-research centres fund them directly; and industrial research teams in pharmaceuticals, energy, semiconductors, climate and finance hire the same profile under titles such as research engineer, scientific software engineer or research ML engineer. The qualification is visible work: a package people install, tests that catch real regressions, a pipeline a stranger can run, a DOI, merged contributions to a scientific package. Venues reinforce it — ACM's artefact review and badging, the Journal of Open Source Software for software papers, and the reproducibility tracks at major machine-learning conferences. The hiring question is rarely about algorithms; it is "show me software someone else uses", and this course exists to make sure you can.

**Interview questions from this course**

1. *A collaborator cannot reproduce your figure. Where do you start?* Strong answer: the run manifest for that figure — code commit and dirty state, config, data checksums, environment lockfile, hardware, seeds; then bisect between their environment and yours; names the likely culprits (unpinned transitive dependency, different BLAS or CUDA, data version, nondeterministic kernel) and the order to test them.
2. *How do you test code whose output is floating point?* Strong answer: tolerances derived from error analysis rather than from the failure message, analytic and limit cases, invariants and conservation checks, convergence order under refinement, property-based tests, and regression tests against reference outputs with a documented update process.
3. *Your training run is not bitwise reproducible. Is that acceptable?* Strong answer: it depends on the guarantee you publish; enumerates the sources, distinguishes bitwise from statistical reproducibility, measures the throughput cost of determinism, and defines a statistical regression test with stated power for the paths left nondeterministic.
4. *You profiled and the bottleneck is I/O, not the model. What now?* Strong answer: measure before changing anything; chunking and columnar or chunked formats, prefetching and overlap, local scratch, fewer and larger reads, caching derived data, and only then compute optimisation — with the numbers unchanged and proven by the regression suite.
5. *Why does your package have a DOI and a `CITATION.cff`?* Strong answer: software citation principles and credit, a stable archived version a paper can point to, and the practical reproducibility benefit of citing an exact archived release rather than a moving branch.

## Resources (free first)

- **Practice guides:** Wilson et al., "Best Practices for Scientific Computing", *PLOS Biology* (2014) — https://doi.org/10.1371/journal.pbio.1001745 ; Wilson et al., "Good Enough Practices in Scientific Computing", *PLOS Computational Biology* (2017) — https://doi.org/10.1371/journal.pcbi.1005510 ; The Turing Way — https://book.the-turing-way.org/ ; Software Carpentry and Data Carpentry lessons — https://software-carpentry.org/lessons/
- **Standards and principles:** Wilkinson et al., "The FAIR Guiding Principles for scientific data management and stewardship", *Scientific Data* (2016) — https://doi.org/10.1038/sdata.2016.18 ; Smith, Katz and Niemeyer, "Software citation principles", *PeerJ Computer Science* (2016) — https://doi.org/10.7717/peerj-cs.86 ; Citation File Format — https://citation-file-format.github.io/ ; ACM artefact review and badging — https://www.acm.org/publications/policies/artifact-review-and-badging-current ; RO-Crate — https://www.researchobject.org/ro-crate/ ; W3C PROV — https://www.w3.org/TR/prov-overview/
- **Tooling:** `pytest` — https://docs.pytest.org/ ; `hypothesis` — https://hypothesis.readthedocs.io/ ; Snakemake — https://snakemake.readthedocs.io/ ; Nextflow — https://www.nextflow.io/docs/latest/ ; Dask — https://docs.dask.org/ ; Parsl — https://parsl.readthedocs.io/ ; DVC — https://dvc.org/doc ; Apptainer — https://apptainer.org/docs/ ; `uv` — https://docs.astral.sh/uv/ ; `pixi` — https://pixi.sh/ ; Sphinx — https://www.sphinx-doc.org/ ; MkDocs — https://www.mkdocs.org/ ; Slurm — https://slurm.schedmd.com/documentation.html ; `py-spy` — https://github.com/benfred/py-spy ; Zenodo — https://zenodo.org/
- **Reading on reproducibility failure:** Kapoor and Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science", *Patterns* (2023) — https://doi.org/10.1016/j.patter.2023.100804 ; the Journal of Open Source Software review criteria — https://joss.readthedocs.io/en/latest/review_criteria.html
- **Compute:** free tiers (Colab, Kaggle), institutional clusters, and national research computing allocations where available; Labs 8 and 9 can be completed on a local machine with a reduced problem size if no cluster is available, with the scaling study run across processes rather than nodes.
- **Paid, optional:** hosted experiment-tracking and CI minutes beyond free tiers; cloud GPU rental. Not required for any lab.

## Sources

All checked October 2026.

- Wilkinson et al., "The FAIR Guiding Principles for scientific data management and stewardship", *Scientific Data* 3 (2016) — https://doi.org/10.1038/sdata.2016.18
- Smith, Katz and Niemeyer, "Software citation principles", *PeerJ Computer Science* 2 (2016) — https://doi.org/10.7717/peerj-cs.86
- Wilson et al., "Best Practices for Scientific Computing", *PLOS Biology* 12 (2014) — https://doi.org/10.1371/journal.pbio.1001745
- Wilson et al., "Good Enough Practices in Scientific Computing", *PLOS Computational Biology* 13 (2017) — https://doi.org/10.1371/journal.pcbi.1005510
- Kapoor and Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science", *Patterns* 4 (2023) — https://doi.org/10.1016/j.patter.2023.100804
- ACM, Artifact Review and Badging version 1.1 — https://www.acm.org/publications/policies/artifact-review-and-badging-current
- The Turing Way Community, *The Turing Way: A handbook for reproducible, ethical and collaborative research* — https://book.the-turing-way.org/
- Citation File Format specification — https://citation-file-format.github.io/
- Journal of Open Source Software, review criteria — https://joss.readthedocs.io/en/latest/review_criteria.html
- Research Software Engineering associations: Society of Research Software Engineering (UK) — https://society-rse.org/ ; US-RSE — https://us-rse.org/ ; de-RSE (Germany) — https://de-rse.org/

_Last reviewed: 2026-10_
