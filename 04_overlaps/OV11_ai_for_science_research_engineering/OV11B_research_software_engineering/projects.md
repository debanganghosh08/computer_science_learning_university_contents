# OV11B · Labs and projects

**The subject of this course is your own code.** Bring the project from [OV11A](../OV11A_scientific_machine_learning_and_ai_for_discovery/projects.md), or any research codebase you have permission to work on: a thesis project, a group's analysis pipeline, or an open-source scientific package. Labs and projects are written to apply to whatever you bring, and the grading criteria are measurable on any of them.

Every lab ships a pull request (or a tagged commit) plus a short write-up with before/after numbers. Three numbers recur and must appear whenever they are relevant: **wall time**, **peak memory**, and **the headline scientific result**. The last one must not change unless you intended it to, and when it does change you say why.

**Cluster access.** Labs 8 and 9 assume a Slurm cluster. Without one, run the equivalent across processes on a single machine with a reduced problem size and say so; the scaling study and efficiency analysis are still required.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Codebase audit | Score your project against the "good enough practices" checklist and the ACM badging vocabulary; write the honest history of its shortcuts; produce a prioritised remediation plan with effort estimates | Audit table with every failing item, remediation plan, and your written reproducibility statement (what you promise, what you do not) | 4 h |
| 2 · Restructure and package | Move to a `src/` layout; separate library, scripts, notebooks and configuration; publish an installable package to TestPyPI; define a public API of 10 functions or fewer | Package installed and run from a clean environment, API document with justification per function, one pipeline notebook converted to a module plus a thin notebook | 6 h |
| 3 · Environments that survive | Lockfile plus a container (Docker and, if you have cluster access, Apptainer); rebuild on a second machine and diff resolved versions; write the five-year rebuild plan with fallbacks | Lockfile, container recipe, cross-machine diff, five-year plan, and the measured numerical difference between two environments on one benchmark | 5 h |
| 4 · Numerical and property tests | One test of each kind (analytic solution, invariant/conservation, symmetry, convergence order, literature reference value); property-based tests with `hypothesis`; a derived tolerance for each | Test suite, the error analysis behind each tolerance, and at least one real bug the property tests found | 6 h |
| 5 · Regression, statistics and CI | Reference-output regression suite over your OV11A results; a statistical regression test for stochastic paths with a stated power; CI with a fast tier on push and a slow tier nightly | Regression suite, power calculation, CI configuration and two runs (one passing, one catching an injected change) | 6 h |
| 6 · Determinism and provenance | Enumerate every nondeterminism source and eliminate or document each; measure the throughput cost of full determinism; a run manifest for every output; audit one figure back to its inputs | Nondeterminism table with decisions, cost measurement, manifest format, and the figure audit trail | 5 h |
| 7 · Workflow manager | Convert the pipeline to Snakemake or Nextflow with caching and atomic writes; justify the choice against two alternatives; kill it at five random points and prove identical resumption | Workflow files, justification page, five kill-and-resume logs with identical final checksums | 6 h |
| 8 · Data versioning and deposit | Version the dataset with checksums (DVC or `git-annex`); prove a changed input invalidates exactly the right outputs; write the dataset card; deposit a dataset or documented sample and record the DOI | Versioning setup, invalidation proof, dataset card (provenance, licence, known issues), DOI, data-classification and handling note | 5 h |
| 9 · Profiling and a 10× stage | Profile the pipeline; report the top three costs; make one stage at least 10× faster with a measurement at each step and the scientific result unchanged | Profile output before and after, step-by-step optimisation log with timings, regression-suite pass proving numbers unchanged | 6 h |
| 10 · Cluster and scaling | A 100-task job array on Slurm (or a local process-array equivalent); scale one workload to four processes or GPUs; strong- and weak-scaling study with efficiency annotated | Job scripts, queue/run/efficiency numbers, both scaling plots, and the point at which you would stop adding resources | 6 h |
| 11 · Release, documentation and citation | Documentation with a CI-tested tutorial; licence chosen and dependency compatibility checked; tagged release with a changelog; Zenodo DOI; `CITATION.cff`; contribution and succession plan | Published docs URL, licence audit, release tag, software DOI, `CITATION.cff`, `CONTRIBUTING.md`, succession note | 6 h |
| 12 · Review, artefacts and AI safety net | Review a classmate's package against a checklist and file issues; prepare your artefact for a cold evaluator; run three AI refactors through your regression harness; open one real upstream issue or pull request | Review with filed issues, evaluator's cold-start report on your artefact, AI failure log with at least eight classified reproducible examples, link to the upstream contribution | 7 h |

## Projects

### P1 · Make it testable and trustworthy (L1, ~6 hours)

**Real-world inspiration.** Most research code has no tests, and the tests it does have assert equality against a fixed-seed run — which passes until the library version changes and then tells you nothing useful. The practice literature (Wilson et al., 2014 and 2017) and the leakage findings of Kapoor and Narayanan (2023) point at the same remedy: make the pipeline's claims testable.

**What to build.** A test and determinism layer over your existing project, with the tolerances derived rather than guessed.

**Acceptance criteria**

- The project is installable from a clean checkout with one command, and the test suite runs from one command.
- At least 12 tests covering: an analytic or limit case, an invariant or conservation law, a symmetry, a convergence-order check, a literature reference value, and five property-based tests.
- Every tolerance in the suite has a one- or two-sentence derivation in a comment or a `TOLERANCES.md`; "chosen to make the test pass" fails this criterion.
- A regression suite compares against reference outputs; an injected one-line numerical change (dtype, summation order or axis order) is caught by the suite, demonstrated.
- For any stochastic output, a statistical test distinguishes a real change from seed noise with a stated power and false-positive rate.
- Every nondeterminism source is listed and either removed or documented; the project's reproducibility statement says which level is guaranteed.
- CI runs the fast tier on every push with the configuration in the repository.

**Stretch goals.** Add mutation testing to one module and report the surviving mutants. Add a nightly GPU job if you have access, or document exactly what cannot be tested in CI and how it is tested instead.

**What it proves to an employer.** You can make numerical code safe to change — the single most valuable thing a new engineer can do in a research group.

### P2 · Make it reproducible and scalable (L2, ~15 hours)

**Real-world inspiration.** The single-command rule is what artefact evaluators at ACM-badged venues actually test, and the most common reason artefacts fail is the environment rather than the science. Workflow managers exist because "run these seven scripts in order" does not survive a cluster, a deadline, or a second person.

**What to build.** A reproducible, restartable, measured pipeline: environment, workflow manager, data versioning, provenance, and a performance and scaling study.

**Acceptance criteria**

- One command runs the full pipeline from raw data to final figures and tables; a second command runs a small "smoke" configuration in under ten minutes for reviewers.
- The environment is locked and containerised; a classmate rebuilds it on different hardware and reports the numerical difference, if any, on a defined benchmark.
- The pipeline is cached and restartable: killed at five random points, it resumes and produces outputs with identical checksums.
- Data is versioned with checksums; changing one input invalidates exactly the dependent outputs and nothing else, demonstrated.
- Every output carries a run manifest (commit and dirty state, config, data checksums, environment, hardware, seeds, duration); any figure can be audited back to its inputs in under five minutes.
- One stage is at least 10× faster than at the start, with the optimisation log and a regression-suite pass proving the scientific result unchanged.
- A strong- and a weak-scaling study is reported with efficiency, plus the stated point of diminishing returns; GPU-hours or CPU-hours and estimated cost for the whole project are reported.
- Peak memory for the largest stage is measured and the pipeline runs within a stated memory limit, including at least one dataset larger than RAM processed by chunking or streaming.

**Stretch goals.** Add a second execution back end (local and cluster, or local and cloud) from the same workflow definition. Add a cost-per-result table across your experiments and identify the least informative experiment per unit cost.

**What it proves to an employer.** You can take research code to production-for-science: runnable by strangers, cheap to repeat, and honest about its performance.

### P3 · Release research software someone else uses (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** Research software engineering is hired on evidence of use: a package people install, documentation that works, an archived release with a DOI, merged contributions, and an artefact that passed evaluation. The Journal of Open Source Software's review criteria and ACM's badging requirements are the public standards, and both are checkable before you submit anything.

**What to build.** A public (or institution-internal, if your data requires it) release of your project as research software, plus evidence that a stranger can use it and that you can review others' work.

1. **The package.** Installable from a package index or a tagged repository, with a documented public API, semantic versioning, a changelog and a deprecation policy.
2. **Documentation.** A tutorial that CI runs end to end, at least three how-to pages, API reference generated from docstrings, and an explanation page covering the method and its assumptions.
3. **Reproducibility artefact.** The P2 pipeline packaged for evaluation: one command, a smoke configuration, a container, pinned environment, data access instructions (or a sample dataset), and expected outputs with tolerances.
4. **Citation and archive.** A tagged release archived with a DOI, `CITATION.cff`, and the citation sentence for a methods section.
5. **Data and model artefacts.** A dataset card and a model card where applicable, with licence inheritance, provenance, known issues and a retention plan.
6. **Community and succession.** `CONTRIBUTING.md`, a code of conduct, issue and PR templates, a governance note for a two-maintainer project, and a written succession plan naming what happens when you leave.
7. **Evidence of use and of reviewing.** A cold-start reproduction by a classmate who used only your documentation; your own review of a classmate's project with filed issues; one merged pull request (or a substantive accepted issue) to an external scientific package.
8. **Honesty record.** The AI failure log, the project's tool-use statement for a target venue, and a limitations page naming at least three conditions under which the software should not be used.

**Acceptance criteria**

- A classmate who has never seen the project installs it, runs the tutorial and reproduces the headline number using the documentation alone, and signs a one-paragraph report of what they ran, what they got and where they got stuck. Any step they got stuck on is fixed before submission.
- The artefact passes a cold evaluation against the ACM availability-and-reproducibility criteria, judged by a classmate playing the evaluator with a written checklist.
- The release is tagged, archived with a resolvable DOI, and `CITATION.cff` validates.
- CI is green and includes the tutorial; every documented example runs in CI.
- The licence is applied, and a dependency licence audit shows no incompatibility; data licences are stated.
- The repository contains no secrets, no absolute local paths, and no data that its licence or ethics approval does not permit distributing.
- The regression suite passes and demonstrably catches an injected numerical change; the reproducibility statement matches reality (tested, not asserted).
- The external contribution is linked, with the maintainer's response quoted.
- The limitations page and the AI failure log are present and specific.

**Stretch goals.** Submit a software paper to the Journal of Open Source Software or an equivalent venue and include the reviewer exchange. Add a second maintainer with commit rights and hand over one release to them. Add benchmarks to CI with a performance-regression alert.

**What it proves to an employer or a research group.** You can produce software that outlives the paper, that a group can maintain, and that a reviewer or funder will accept as evidence. This is the portfolio piece for a research software engineer role, and the artefact most PhD supervisors ask for.

## Feeds into

- [MLE501 Frontier Seminar: ML Research Engineering and Reproducing Papers](../../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md): your reproduction practice, regression harness and failure logs are exactly what that seminar works from.
- [RES501 Research Methods and Scientific Writing](../../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md) and [RES502 Reading, Reproducing and Extending Papers](../../../05_shared_years_3_to_5/RES502_reading_reproducing_and_extending_papers/README.md): the artefact, data availability statement and citation work slot straight into those courses; RES502's reproduction attempts use the cold-start method from Lab 12.
- [OV11A Scientific Machine Learning and AI for Discovery](../OV11A_scientific_machine_learning_and_ai_for_discovery/README.md): if you take B first or in parallel, A's P3 becomes the codebase you harden here.
- [THS501 Thesis or Capstone I](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) and [THS502](../../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md): the released package is usually the thesis's software contribution, and the succession plan is what the group actually needs from you.
- [IND401 Industry Co-op Studio](../../../05_shared_years_3_to_5/IND401_industry_co_op_studio/README.md): research groups and laboratories take co-op students on exactly this profile; P3 is the application portfolio.

_Last reviewed: 2026-10_
