# RES501 · Labs and projects

The work in this course compounds: the question you choose in week 1 becomes the literature review in week 3, the preregistered design in week 5, the experiment in weeks 8–10, the paper in week 11 and the archived artefact in week 14. Choose a question you can afford — a laptop, free-tier or Colab/Kaggle compute, and public data are enough for a good short paper, and a question that needs a cluster you do not have is not feasible, however interesting it is.

**Use your own ground.** The strongest RES501 questions come from somewhere you already have access and intuition: a problem you met in [IND401](../IND401_industry_co_op_studio/README.md), a repository you contributed to in [CAR301](../CAR301_career_lab_i_dsa_mastery_portfolio_and_open/README.md), or your major's frontier seminar reading list. If you are taking [RES502](../RES502_reading_reproducing_and_extending_papers/README.md) in the same semester, make your RES501 question adjacent to the paper you are reproducing there — the two courses then feed each other instead of competing, and the extension experiment RES502 requires can become the experiment you report here.

**One rule above all others:** every reference you cite, you have opened. No exceptions, ever.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Contribution taxonomy and three-pass reading | Classify ten recent papers in your field by contribution type; read ten at all three speeds | The classification table with reasons, and a log showing what each reading pass changed in your understanding | 4 h |
| 2 · Snowballing | Grow 3 seed papers into a screened corpus of 40 by backward and forward snowballing | The search protocol (queries, sources, dates, counts), the snowball rounds, and the stopping criterion you applied | 4 h |
| 3 · Screening and extraction | Apply written inclusion/exclusion criteria; extract problem, method, data, baselines, metric, claim and limitation for all 40 | The criteria (written *before* screening), the extraction table, and a PRISMA-style flow count | 5 h |
| 4 · Design table | Name every variable in your experiment as fixed or varied, with the confound each control addresses, plus an ablation plan | The design table and an ablation plan that could falsify your own explanation | 4 h |
| 5 · Power, seeds and variance | Measure run-to-run variance on your pipeline; estimate how many runs you need to detect your expected effect | Variance measurements across at least 10 seeds, the sample-size argument, and what you will do if the effect is smaller than expected | 4 h |
| 6 · Statistics clinic | For six scenarios, choose the test or interval, justify it from a named source, and compute it | Six worked answers with citations to the ASA statement, Demšar, Dror et al. or an equivalent | 4 h |
| 7 · Statistical audit | Audit three published result tables in your field for single-run comparisons, best-of-N reporting, test-set tuning, leakage and uncorrected multiple comparisons | A written audit of each, naming what you found and what the authors would need to add | 4 h |
| 8 · Baseline tuning and leakage audit | Reproduce a published baseline number under its own configuration; audit your pipeline for leakage | The baseline result next to the published one with the gap explained, and a leakage audit covering splitting, preprocessing, duplicates, temporal order and group structure | 6 h |
| 9 · Distributions and budgets | Replace every single-number result with a distribution; report compute and hyperparameter-search cost | Distribution tables (median, interquartile range, bootstrap interval), and a budget table in GPU/CPU hours and currency | 3 h |
| 10 · Writing clinic | Draft the contribution list, abstract, introduction and method; have a peer restate your contribution and your method from the text alone | The draft, the peer's restatement, and the revisions their misreadings forced | 5 h |
| 11 · Figures rebuilt from raw data | Regenerate every figure and table by script from raw results; make them colour-blind safe and self-captioned | The figure script, the figures, and one published figure you redrew honestly with an explanation | 4 h |
| 12 · Reviewing | Write two full reviews of peers' papers on a real venue's review form | Both reviews (summary, strengths, specific weaknesses, questions, recommendation, what would change your score) and the authors' written confirmation that they were useful | 5 h |
| 13 · Rebuttal and ethics | Respond point by point to the reviews of your own paper; write your authorship, data-handling and AI-disclosure statements | The rebuttal (conceding at least one point, defending at least one with evidence), the revised paper, and the three statements | 4 h |
| 14 · Artefact packaging | Make one command regenerate every number and figure; archive with a DOI; complete a reproducibility checklist | The repository, the DOI, the completed checklist with every failing item either fixed or honestly declared | 5 h |

## Projects

### P1 · Literature review and research question (L2, ~15 hours, due week 3)

**Real-world inspiration.** The reviews that get read are the ones that organise a field into ideas and name what nobody has done yet. Critical reviews of this kind have changed whole subfields: the RecSys 2019 reproducibility analysis of neural recommenders, the ECCV 2020 metric-learning reality check, and the 2023 *Patterns* survey of leakage across 294 papers all began as someone reading a body of work carefully and refusing to take the headline numbers at face value.

**What to build.** A 2,500-word literature review of a narrow area plus the research question it produces.

The review is organised by **idea**, never by paper: each section is a problem, an approach family or a disagreement in the field, and the papers appear inside it. It contains at least one comparison table (method, data, baseline, metric, reported gain, what was *not* controlled) and ends with a gap statement: what is not known, why it matters, and what kind of experiment would settle it.

Alongside it: your research question, hypothesis, falsifying outcome, and feasibility budget (hours, compute, data access, licences, cost, fallback question).

**Acceptance criteria**
- A documented, repeatable search: queries, sources, dates, result counts, inclusion and exclusion criteria written before screening, and a PRISMA-style flow count.
- A screened corpus of at least 40 papers with the extraction table completed, and at least 15 read in full (the reading log shows which).
- Every single reference has been opened; a peer spot-checks five at random and confirms title, authors, year and venue, and that the paper says what you claim.
- The review is organised by idea, with at least one comparison table, and positions at least three papers against each other rather than summarising them in sequence.
- A gap statement specific enough that a reader could design the experiment from it.
- The research question has a stated hypothesis, a stated outcome that would refute it, and a feasibility budget with a named fallback.
- A volunteer mentor, advisor or two peers confirm in writing that the question is answerable with your resources in the time available.

**Stretch goals.** Publish the review as a public post or a technical report; contribute your extraction table as an open dataset others can extend; register the review protocol before you start screening.

**What it proves to an employer.** You can be handed an unfamiliar field and come back in two weeks with a map, a judgement about what is actually known, and a specific next experiment — which is what "senior" means when a team hits a problem nobody on it has solved.

### P2 · A short paper through peer review (L3, ~35 hours, due week 11, revised by week 13)

**Real-world inspiration.** A 6–8 page paper reporting one honest experiment is the unit of currency in research, and the mock review round is the part that teaches most. OpenReview's public threads for accepted and rejected papers show exactly how reviewers argue, and the NeurIPS 2014 consistency experiment (revisited by Cortes and Lawrence in 2021) shows how much reviewer disagreement is normal — which is why learning to read reviews without despair is a skill.

**What to build.** A short paper in a real venue template (ACM, IEEE or a NeurIPS/ACL-style template) reporting your own experiment, taken through a full mock review cycle: submission, two reviews by peers, rebuttal, revision.

The paper reports a **result, not a demo**. A negative or null result is fully acceptable and often better — "this widely assumed technique does not help on this class of problem, and here is the evidence" is a real contribution, and preregistration in week 5 is what makes it publishable rather than a failure.

**Acceptance criteria**
- The experiment follows the design preregistered in week 5; any deviation is declared, with the reason and the date.
- Baselines are tuned under the same budget as your method, and the budget for both is reported in the paper.
- No bare means: every comparison reports an effect size with units and a confidence interval (bootstrap is fine), computed over at least five runs with different seeds or splits.
- Where more than one comparison is made, a correction is applied and named, and the paper says what survives it.
- A leakage audit section covering splitting, preprocessing, duplicates, temporal order and group structure.
- Compute and hyperparameter-search budget reported, in hours and in money.
- At least four genuine limitations, and threats to validity classified (internal, external, construct, conclusion).
- Every figure is regenerated by script from raw results, has a caption that stands alone, defines what any error bar means, and is readable in greyscale.
- A fully verified reference list: a peer checks five entries at random and all five are correct.
- Two complete peer reviews received and a point-by-point rebuttal written that concedes at least one point and defends at least one with evidence; the revised paper shows what changed.
- The abstract claims no more than the results support; a peer briefed to hunt for overclaiming signs off.

**Stretch goals.** Submit the paper to a real workshop, findings track or student track, or post it as a preprint with a deliberately chosen licence; write the one-page "what I would do with a GPU cluster" section as a THS501 proposal seed.

**What it proves to an employer.** You can design a measurement whose answer means something, report it in a form other people can check, and take criticism from strangers without either collapsing or digging in. Teams making expensive technical decisions need exactly one person who can do this.

### P3 · The reproducible artefact and the talk (L3, portfolio-grade, ~20 hours, due week 14)

**Real-world inspiration.** ACM runs artifact review and badging across its conferences (available, functional, reusable; results reproduced or replicated); NeurIPS, ICLR and ACL run paper checklists; the ML Reproducibility Challenge runs an annual cycle on TMLR papers, presenting at NeurIPS. A paper whose numbers cannot be regenerated is, increasingly, treated as an unfinished paper — and in industry, an analysis nobody can rerun is an analysis nobody will act on.

**What to build.** Two artefacts and one performance.

1. **The repository.** One documented command regenerates every number and every figure in your paper from raw data: pinned environment (lockfile, container or Nix), fixed seeds with the non-determinism that remains declared honestly, raw results committed, analysis separate from experiment code, exact runtimes and hardware stated, a licence for code and data, a `CITATION.cff`, and an archived release with a DOI.
2. **The documentation.** A README a stranger can follow; a datasheet for any dataset you collected or assembled (Gebru et al.); a model card where a model is the output (Mitchell et al.); and a completed reproducibility checklist with every failing item either fixed or declared.
3. **The talk.** Twelve minutes plus questions, delivered live to at least four people including one who is not in your cohort, followed by a defence of your weakest claim.

**Acceptance criteria**
- A person who has never seen the repository clones it and reproduces at least the headline table on their own machine; you record where they got stuck and fix it.
- Every number in the paper traces to a script and a committed raw-results file; nothing is typed in by hand.
- Remaining non-determinism is measured and stated (for example "GPU reduction order causes ±0.2 points on this metric") rather than hidden behind a seed.
- The repository has a licence appropriate to any data and dependencies it uses, and any data you may not redistribute is replaced by a documented download script.
- An archived DOI exists and the paper cites it.
- The ACM badge self-assessment names which badges your artefact could honestly claim today and what is missing for the next one.
- The talk's slides state the limitation before the conclusion, and your answers to at least three questions are recorded, including one where you say you do not know.

**Stretch goals.** Volunteer your artefact for a real artifact-evaluation track or the ML Reproducibility Challenge; reproduce a peer's artefact and file the issues you hit; give the talk again at a meetup or a reading group.

**What it proves to an employer.** You produce work other people can build on without asking you questions, and you can stand in front of a room, state what you found, state what you did not establish, and answer "how do you know?" without flinching.

## Feeds into

- [RES502 Reading, Reproducing and Extending Papers](../RES502_reading_reproducing_and_extending_papers/README.md): the reading protocol, statistics and leakage checks here are the tools RES502 points at somebody else's paper; the artefact standard in P3 is the standard RES502 holds a reproduction to.
- [THS501 Thesis or Capstone I](../THS501_thesis_or_capstone_i/README.md): P1's question and feasibility budget and the week-5 preregistration are the raw material for the THS501 proposal, which is due in THS501 week 6. Hand them over as soon as they exist.
- [THS502 Thesis or Capstone II](../THS502_thesis_or_capstone_ii/README.md): the paper structure, the figure discipline, the limitations section and the artefact packaging are precisely what the thesis and the public release are graded on.
- Your major's frontier seminar (for example [MLE501](../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md), [CSG501](../../03_majors/computer_science_general/year_5/CSG501_frontier_seminar_ai_for_mathematics_science/README.md)): the seminar supplies the papers and the open problems; this course supplies the method for attacking them.
- [LCH502 Career Launch and Founder Studio](../LCH502_career_launch_and_founder_studio/README.md): a published paper, a DOI-archived artefact and a talk are strong evidence for research-engineer and applied-scientist roles, and for graduate applications.

_Last reviewed: 2026-10_
