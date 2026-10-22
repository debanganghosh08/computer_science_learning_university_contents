# RES501 · Research Methods and Scientific Writing

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 5 · 9 | 4 (≈ 120 hours) | L3 → L4 | none (Year 2 statistics and any Year 3–4 major course are assumed) | [RES502](../RES502_reading_reproducing_and_extending_papers/README.md), [THS501](../THS501_thesis_or_capstone_i/README.md), [THS502](../THS502_thesis_or_capstone_ii/README.md) |

This course is taken by every major, not only by people heading for a PhD. The reason is practical: an engineer in 2026 is asked almost weekly to judge whether a claim is real. A vendor says their model is 40% better. A paper says a technique works. Your own A/B test says the new checkout converts 1.8% higher. In every case the question is the same — *what would make this true, and does the evidence support it?* Learning to answer that is learning research methods, whether or not you ever publish.

RES501 is **front-loaded on purpose**. Semester 9 also contains [RES502](../RES502_reading_reproducing_and_extending_papers/README.md) and [THS501](../THS501_thesis_or_capstone_i/README.md), both of which depend on it. Weeks 1–5 here (research questions, literature search, experimental design) produce the material for the THS501 proposal that is due in THS501 week 6, and RES502's reproduction work begins once you have chosen a paper in week 3. If you can take RES501 a semester early as an elective, do — it makes Semester 9 much lighter.

**You do not need a university to take this course.** The substitutes are named throughout: arXiv and OpenReview instead of a paywalled library, OpenReview's public review threads instead of sitting on a programme committee, a reading group of three or four peers instead of a lab, and a volunteer mentor (a maintainer, an author whose work you reproduced, or a working engineer several levels above you) instead of a supervisor. The deliverables and the gate are identical either way.

## Why this course matters now

Three things make this urgent. First, the volume: arXiv's computer science sections receive tens of thousands of new submissions a year, far more than anyone can read, so the ability to triage, judge and discard papers quickly is now a core engineering skill rather than an academic one. Second, the reliability problem is documented and specific. Published analyses have repeatedly found that headline improvements vanish under careful comparison: Ferrari Dacrema, Cremonesi and Jannach (RecSys 2019) could reproduce only 7 of 18 neural recommendation papers and found most of those beaten by properly tuned simple baselines; Musgrave, Belongie and Lim (ECCV 2020) found a decade of claimed metric-learning progress largely disappeared under a fair protocol; Henderson et al. (AAAI 2018) showed deep reinforcement-learning results swinging wildly on random seeds alone; and Kapoor and Narayanan (*Patterns*, 2023) catalogued data leakage across 294 papers in 17 scientific fields. Third, generative models have made it trivially easy to produce text that reads like a paper and contains no verified work. The scarce ability is not writing — it is designing an experiment whose result means something, reporting it so that others can check it, and recognising when somebody else has not. This course trains that, and the artefacts it produces (a literature review, a preregistered design, a short paper that survives mock peer review) are the entry ticket to research roles, to graduate study and to any job where you are the person who decides whether a benchmark number is believable.

## Learning outcomes

By the end you can:

1. **Classify** a contribution honestly: new method, new result, new analysis, new artefact, new survey, replication — and state which one your work is.
2. **Search** the literature systematically (keyword plus forward and backward snowballing), build a screened corpus, and **write** a literature review that organises ideas rather than listing papers.
3. **Turn** a vague topic into a research question that is specific, answerable with the resources you have, and falsifiable, with a stated hypothesis and a pre-committed analysis.
4. **Design** an experiment with named independent and dependent variables, controls, baselines, ablations, a sample size justified by a power or variance argument, and a plan for what each possible outcome would mean.
5. **Choose and apply** the right statistics: effect sizes and confidence intervals before p-values, paired and non-parametric tests, bootstrap and permutation methods, corrections for multiple comparisons, and variance across seeds and splits.
6. **Measure** fairly: tuned baselines, identical budgets, held-out data kept held out, leakage checks, and reporting distributions instead of single best runs.
7. **Write** a paper that a reviewer can evaluate: title, abstract, introduction with a stated contribution list, related work that positions rather than name-drops, method, experiments, limitations, conclusion, appendix.
8. **Make** figures and tables that are honest and readable: axes from zero where it matters, error bars whose meaning is defined, no cherry-picked examples, accessible colour.
9. **Review** a paper the way a good reviewer does — summary, strengths, concrete weaknesses, questions, a recommendation you can defend — and **respond** to reviews of your own work.
10. **Act** with research integrity: authorship and credit, conflicts of interest, preregistration, data and participant ethics, correct disclosure of generative-AI use, and the difference between a mistake and misconduct.
11. **Package** your own work for others: code, data, environment, seeds, scripts and a README that reproduces every number in your paper.

## Chapters and lessons

### Chapter 1 · What research is and what counts as a contribution (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Kinds of contribution | New method, new empirical result, new analysis or critique, new artefact or dataset, new survey, replication; why "we applied X to Y" is usually not enough | Classify ten recent papers in your field by contribution type |
| 1.2 Research vs engineering | Both build things; research answers a question and publishes the answer with its uncertainty; engineering ships value | Write one research question and one engineering goal from the same project idea |
| 1.3 Anatomy of a paper | What each section promises the reader; what a reviewer looks for in each; why the abstract and figures do most of the work | Reduce three papers to one page each: question, method, evidence, limitation |
| 1.4 Venues and norms | Conferences vs journals in computing; arXiv preprints; OpenReview and open review culture; workshops as the right first target; ACL Rolling Review-style models | Identify three realistic venues for a paper you could write this year |
| 1.5 Troubling trends | Explanation vs speculation, failure to identify the source of gains, mathiness, misuse of language (Lipton and Steinhardt, 2018) | Find one example of each trend in real papers and write why it misleads |

**Check your understanding:** Which contribution type is your intended Year 5 work, and what evidence would make it one? Why is a workshop paper often a better first target than a top-tier conference? What does "we don't know which part caused the improvement" mean for a paper's value?

### Chapter 2 · Finding and reading the literature (weeks 1–3)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Search that is repeatable | Query construction, Google Scholar vs Semantic Scholar vs DBLP vs arXiv listings; recording your queries and dates so the search can be redone | A documented search protocol with queries, sources, dates and counts |
| 2.2 Snowballing | Backward (references) and forward (citations) snowballing; Wohlin's guidelines; stopping criteria; Connected Papers-style citation graphs | Grow a seed set of 3 papers into a screened corpus of 40 |
| 2.3 Screening and extraction | Inclusion and exclusion criteria written before screening; a data-extraction table (problem, method, data, baselines, metric, claim, limitation) | The extraction table for your 40, with 15 read in full |
| 2.4 Reading at three speeds | Triage in 5 minutes (title, abstract, figures, conclusion), 30-minute pass (method and experiments), deep pass (equations, appendix, code); the three-pass method | Log all three speeds on ten papers; note what each pass changed |
| 2.5 Writing the review | Organising by idea, not by paper; tables that compare; naming the gap your work fills; reference management with Zotero or BibTeX | A 2,500-word literature review with a comparison table and a stated gap |
| 2.6 Surveys done properly | PRISMA-style reporting of what you searched and screened; Kitchenham's guidelines for systematic reviews in software engineering | A PRISMA-style flow count for your own corpus |

**Check your understanding:** Why must your search queries and dates be written down? What is the difference between a related-work section that positions your work and one that lists papers? Your corpus has 40 papers and no gap is visible: what does that tell you?

### Chapter 3 · From topic to research question (weeks 2–3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Narrowing | Topic → problem → question → hypothesis → testable prediction; the FINER-style check (feasible, interesting, novel, ethical, relevant) adapted for computing | Narrow one topic through all five stages in writing |
| 3.2 Feasibility honesty | Compute, data access, time, licences, people; the question you can actually answer in 24 weeks with a laptop and free-tier GPUs | A feasibility budget: hours, compute, data, cost, and your fallback question |
| 3.3 Falsifiability | What result would make you abandon the hypothesis; pre-committing to that before you run anything | For your question, write the outcome that would refute it |
| 3.4 Baselines define novelty | The strongest existing method is your real competitor, and it must be tuned as carefully as yours | Name your baseline, its best published configuration, and your tuning budget |
| 3.5 Preregistration | Writing the design and analysis before the data; registered reports; what you are allowed to change later and how you declare it | A preregistration document, timestamped (for example, on the Open Science Framework) |

**Check your understanding:** What result would refute your hypothesis, and are you willing to publish it? Why does an untuned baseline make your contribution unmeasurable? What exactly does preregistration stop you from doing?

### Chapter 4 · Experimental design (weeks 4–5)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Variables and controls | Independent, dependent and confounding variables; holding everything else fixed; the one-thing-at-a-time rule and when to break it | A design table for your experiment: every variable, fixed or varied, and why |
| 4.2 Randomisation and blocking | Random assignment, paired designs, blocking on a nuisance variable, counterbalancing order effects | Redesign a naive comparison as a paired design and say what it buys |
| 4.3 Ablations | Removing one component at a time to locate the source of a gain; why a paper without ablations rarely explains anything | An ablation plan that could falsify your explanation of your own result |
| 4.4 Sample size and variance | Power analysis in principle; variance across seeds, splits and data orderings (Bouthillier et al., MLSys 2021); how many runs you actually need | Estimate the number of runs needed to detect your expected effect |
| 4.5 Human-subject and survey designs | When your question involves people: informed consent, anonymisation, question wording, pilot runs, ethics review and its self-learner equivalent | A consent form and pilot questionnaire if your work involves people; otherwise critique one published survey instrument |
| 4.6 A/B tests are experiments | Online controlled experiments: randomisation unit, metrics and guardrails, novelty effects, peeking, sequential testing | Design an A/B test for a feature from [IND401](../IND401_industry_co_op_studio/README.md) with its stopping rule |

**Check your understanding:** Which confound in your design worries you most, and how are you controlling it? Why does checking an A/B test every day until it is significant invalidate the result? What would an ablation have to show for your explanation to be wrong?

### Chapter 5 · The statistics you will actually use (weeks 5–7)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Describe before you test | Distributions, medians and spread, plotting raw data before any summary; why the mean of five runs hides most of the story | Plot the raw results of one experiment; report median and interquartile range |
| 5.2 Uncertainty first | Confidence intervals, standard error vs standard deviation, bootstrap intervals (Efron's bootstrap), when to use which | Compute bootstrap 95% intervals for one metric; interpret the width |
| 5.3 Effect size | Difference in means with units, relative improvement, Cohen's d, practical vs statistical significance | Report your effect with and without units; say which matters to a user |
| 5.4 Tests, chosen correctly | Paired t-test and its assumptions; Wilcoxon signed-rank and Mann–Whitney; permutation and bootstrap tests; what a p-value does and does not mean (the ASA statement, 2016) | Choose and justify a test for three scenarios; run a permutation test by hand once |
| 5.5 Multiple comparisons | Why 20 comparisons produce a "significant" result by chance; Bonferroni, Holm, Benjamini–Hochberg; garden-of-forking-paths and researcher degrees of freedom (Simmons, Nelson and Simonsohn, 2011) | Recompute a multi-metric table with a correction applied; see what survives |
| 5.6 Comparing many systems on many datasets | Demšar's framework (Friedman test, post-hoc comparisons, critical-difference diagrams) for classifier comparison; Dror et al.'s guide for NLP | Produce a correct comparison of 4 methods over 10 datasets |
| 5.7 Common statistical errors in computing papers | Single-run comparisons, best-of-N reporting, test-set tuning, leakage, p-hacking, HARKing, base-rate neglect | Audit three published result tables for these errors and write what you found |

**Check your understanding:** What does a p-value of 0.03 actually tell you? Your method wins on 6 of 10 datasets: is that progress? Why is "we report the best of 50 runs" worse than reporting the median of 5?

### Chapter 6 · Measurement, baselines and benchmarks (weeks 6–8)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Metrics and what they hide | Accuracy under class imbalance; precision, recall, F1, AUROC vs average precision; calibration; latency percentiles; cost per unit of quality | For your task, pick a primary metric and two guardrails, with reasons |
| 6.2 Baselines done honestly | Tuning the baseline under the same budget as your method; "weak baselines" as the field's most common failure (Lin, SIGIR Forum 2019) | Tune a strong baseline to its published number before measuring yourself |
| 6.3 Benchmarks and their limits | Construct validity, saturation, overfitting to leaderboards, dataset documentation (Gebru et al., "Datasheets for Datasets"); contamination of benchmarks by training data | Write the datasheet section for whatever data you use |
| 6.4 Leakage | Train/test contamination, temporal leakage, duplicate records, preprocessing before splitting, group leakage; Kapoor and Narayanan's taxonomy | Run a leakage audit on your own pipeline and report it |
| 6.5 Reporting budgets | Compute, hyperparameter search cost and energy as part of the result (Dodge et al., "Show Your Work"; Schwartz et al., "Green AI") | Report your experiment's total compute and search budget |
| 6.6 Reporting distributions | Mean and variance across seeds and splits; expected best-validation performance as a function of budget; why one number is never a result | Replace a single-number table with a distribution table and compare the story |

**Check your understanding:** Why does a leaderboard number become less meaningful over time? What is the fairest way to compare a method that needs 100 hyperparameter trials with one that needs 5? Which kind of leakage is easiest to introduce without noticing in your own project?

### Chapter 7 · Scientific writing: structure and sentences (weeks 8–10)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 The paper as an argument | One central claim; every section serving it; the contribution list in the introduction; Mensh and Kording's "Ten Simple Rules for Structuring Papers" | Write the contribution list first, then the outline that supports it |
| 7.2 Title and abstract | What a title must contain; the four-move abstract (context, gap, what we did, what we found with a number) | Write five titles and three abstracts for your work; test them on peers |
| 7.3 Introduction and related work | The funnel from problem to contribution; positioning against the closest work without dismissing it; honest novelty claims | Draft the introduction; have a peer state your contribution back to you |
| 7.4 Method and experiments | Writing a method someone can implement; reporting experiments so they can be rerun; hyperparameters and seeds in the paper or appendix | Draft both sections; a peer attempts to restate your method from the text alone |
| 7.5 Limitations and conclusion | Naming the limits before a reviewer does; threats to validity (internal, external, construct, conclusion); what you did *not* show | A limitations section with at least four genuine limits |
| 7.6 Sentences and clarity | Short sentences, active voice where it helps, defining terms once, cutting hedges and filler; Zobel's *Writing for Computer Science* as the manual | Cut one of your own pages by 25% without losing content |
| 7.7 Tools | LaTeX and Overleaf, BibTeX hygiene, templates (ACM, IEEE, NeurIPS), version control for papers, reproducible number inclusion | Compile your paper in a real venue template with correct references |

**Check your understanding:** What is your paper's single central claim, in one sentence? Why does a limitations section help you with reviewers rather than hurt you? Which hedge words in your draft are hiding a result you are unsure about?

### Chapter 8 · Figures, tables and honest reporting (weeks 9–10)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Figures that carry the argument | One message per figure; the figure a reader remembers; captions that stand alone | Design the one figure that would make a reader understand your result |
| 8.2 Honest axes and error bars | Truncated axes and when they mislead; defining what the error bars mean (standard deviation, standard error, confidence interval); log scales | Redraw one misleading published figure honestly and explain the difference |
| 8.3 Tables | What belongs in a table rather than a figure; bolding the best result responsibly; significance markers; unit and precision discipline | Rebuild a result table with intervals instead of bare means |
| 8.4 Accessibility and reproducibility of figures | Colour-blind safe palettes, labels over colour alone, vector output, scripts that regenerate every figure from raw data | Every figure in your paper regenerated by one script from raw results |
| 8.5 Qualitative examples | Showing failure cases alongside successes; sampling examples at random rather than choosing them | Include a randomly sampled failure set in your paper |

**Check your understanding:** What do your error bars mean, exactly? Why is a hand-picked qualitative example close to worthless as evidence? What would a colour-blind reader lose from your current figures?

### Chapter 9 · Peer review, venues and publishing (weeks 11–12)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 How review works | Programme committees, area chairs, meta-reviews, rebuttals, desk rejects; single- vs double-blind; the inconsistency measured by the NeurIPS 2014 experiment and its 2021 revisit | Read a full OpenReview thread for an accepted and a rejected paper |
| 9.2 Writing a review | Summary, strengths, weaknesses with specifics, questions, clarity on what would change your score; reviewing as a service, not a performance | Write two full reviews of peers' papers using a real venue's form |
| 9.3 Receiving reviews | Reading past the tone; separating "I disagree" from "I did not explain this"; the rebuttal that changes a score; when to withdraw | Respond to the reviews you receive with a point-by-point rebuttal |
| 9.4 Choosing a venue | Workshops, findings tracks, journals, reproducibility tracks; the ML Reproducibility Challenge; predatory venues and how to spot them | A ranked venue plan with deadlines for your own paper |
| 9.5 Preprints and open access | arXiv (including the endorsement requirement for new authors in some categories), licences, versioning, when a preprint helps and when it pre-empts you; the San Francisco Declaration on Research Assessment on judging work rather than venue | Prepare a preprint-ready version with a licence chosen deliberately |
| 9.6 Talks and posters | The 12-minute talk structure, the one-slide version, poster design, handling hostile questions | Give a 12-minute talk on your paper and take questions |

**Check your understanding:** What makes a review useful to an author rather than just negative? What should you do with a reviewer's complaint that is factually wrong? Why does choosing a workshop over a top conference sometimes get your work read by more of the right people?

### Chapter 10 · Integrity, ethics and generative AI in research (weeks 12–13)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Authorship and credit | ICMJE-style authorship criteria adapted to computing, contributor roles, ordering conventions, acknowledging people who are not authors, gift and ghost authorship | Write the author contribution statement for your paper |
| 10.2 Misconduct and error | Fabrication, falsification, plagiarism (including self-plagiarism and salami slicing); image and data manipulation; corrections and retractions; COPE guidance | Distinguish five scenarios as error, questionable practice or misconduct, with reasons |
| 10.3 Data, participants and consent | Personal data in research under India's DPDP Act and the GDPR; scraped data and terms of service; anonymisation and re-identification risk; dual-use concerns (see [PRO301](../PRO301_professional_practice_ethics_law_and_responsible/README.md)) | A data-handling plan for your project, with lawful basis and retention |
| 10.4 Conflicts and reviewing ethics | Declaring conflicts, confidentiality of submissions, never using a submission's ideas, why uploading a confidential manuscript to an external service breaks confidentiality | Write your own reviewing conduct rules |
| 10.5 Generative AI in the research loop | What venues currently require: disclosure of LLM assistance, a prohibition on LLMs as authors, and the author's full responsibility for every claim; why models fabricate citations; why a model may not be given a confidential submission to review | A disclosure statement for your paper and your written rules for tool use |
| 10.6 Honest claims | Overclaiming in abstracts, "state of the art" without a fair comparison, press-release inflation, promising generality you did not test | Rewrite one overclaiming abstract (yours or a published one) honestly |

**Check your understanding:** Which of your collaborators meets authorship criteria, and which belong in the acknowledgements? Why is pasting a manuscript you are reviewing into an external AI service a breach of confidentiality? What is the single strongest claim your evidence actually supports?

### Chapter 11 · Packaging your own work (weeks 13–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Reproducible by construction | Pinned environments, fixed seeds, one command per experiment, raw results committed, every number in the paper traceable to a script | `make all` regenerates every number and figure in your paper |
| 11.2 Code, data and model documentation | README with exact commands and runtimes, datasheets for data, model cards for models (Mitchell et al., FAT* 2019), licences for code and data | Datasheet and model card (where applicable) for your artefact |
| 11.3 Archiving and citation | DOIs through Zenodo, `CITATION.cff`, semantic versioning of an artefact, what belongs in the repository and what does not | Archive your artefact with a DOI and a citation file |
| 11.4 Artifact evaluation | ACM's artifact review and badging terms (available, functional, reusable; results reproduced or replicated) and what each badge requires | Self-assess your artefact against each badge's criteria |
| 11.5 The checklist habit | NeurIPS-style paper checklists and the ML reproducibility checklist (Pineau et al., JMLR 2021) as a pre-submission discipline | Complete a reproducibility checklist for your paper and fix what fails |

**Check your understanding:** Can a stranger reproduce Table 1 of your paper from your repository, and how do you know? What does a datasheet tell a future user that your README does not? Which ACM badge could your artefact honestly claim today?

## Weekly rhythm

Front-loaded deliberately: the research question, literature and design are finished by week 6 so they can feed [THS501](../THS501_thesis_or_capstone_i/README.md) and [RES502](../RES502_reading_reproducing_and_extending_papers/README.md).

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1–2 | Lab 1 · Contribution taxonomy and three-pass reading | Search protocol; topic chosen |
| 2 | 2–3 | Lab 2 · Snowballing to a 40-paper corpus | Extraction table; question draft v1 |
| 3 | 2–3 | Lab 3 · Screening and the literature review | **P1 due** (literature review + question) |
| 4 | 4 | Lab 4 · Design table, controls and ablation plan | Design v1 |
| 5 | 4–5 | Lab 5 · Power, seeds and variance estimate | **Preregistration submitted and timestamped** |
| 6 | 5 | Lab 6 · Statistics clinic (tests, intervals, corrections) | Design signed off; THS501 proposal material handed over |
| 7 | 5–6 | Lab 7 · Statistical audit of three published tables | — |
| 8 | 6 | Lab 8 · Baseline tuning and leakage audit | Baseline reproduced; **experiments begin** |
| 9 | 6–7 | Lab 9 · Distribution reporting and budget reporting | Results v1 |
| 10 | 7 | Lab 10 · Writing clinic: contribution list, abstract, method | Full draft v1 |
| 11 | 8 | Lab 11 · Figure and table rebuild from raw data | **P2 due** (short paper, submitted to mock review) |
| 12 | 9 | Lab 12 · Reviewing: two full reviews written | Reviews delivered; reviews received |
| 13 | 9–10 | Lab 13 · Rebuttal and revision; ethics and disclosure | Rebuttal + revised paper |
| 14 | 11 | Lab 14 · Artefact packaging, DOI, checklist | **P3 due** (reproducible artefact + 12-minute talk) |
| 15 | Review | Mini-conference: talks, posters, meta-review panel | Final examination (AI off): design critique and statistics |

## Working with AI in this course

- **Use AI for:** finding related work you then verify paper by paper; explaining an unfamiliar method or proof step; summarising a long paper after you have read its abstract, figures and conclusion yourself; suggesting threats to validity you may have missed; critiquing the clarity of *your own* sentences; generating analysis-script boilerplate; translating your writing when English is not your first language.
- **Do without AI (drills):** choosing your research question; the design table and ablation plan; every statistical decision and its justification; reading the 15 papers you read in full; your limitations section; your reviews of peers' papers; and the final examination. These are the judgement this course exists to build.
- **Verify AI output by:** opening every cited paper and confirming the title, authors, year, venue and that it says what the model claimed; re-deriving every number; running every script; checking any statistical recommendation against a named source (the ASA statement, Demšar, Dror et al.) rather than against fluency; and never letting a generated sentence make a claim your results do not support.
- **Where AI still fails here:** language models fabricate citations — plausible titles attached to real author names, or real titles attached to the wrong venue and year — which is fatal in a reference list, so every entry must be opened and checked. They also produce statistically confident nonsense: recommending an unpaired test for paired data, ignoring multiple comparisons, or treating a single-seed difference as a result. They cannot tell you whether your baseline was tuned fairly, because that depends on effort you did or did not spend. And they will happily write a convincing abstract for a result you do not have, which is the single fastest way to end a research career. Venues now require disclosure of LLM assistance and hold the human authors fully responsible for every claim and every citation; this course applies the same rule. Keep a log of every fabricated citation and bad statistical suggestion you catch — it is also the best possible preparation for reviewing.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs and the reading log | 15% |
| P1 · Literature review and research question | 15% |
| Preregistered design (week 5) | 10% |
| P2 · Short paper through mock peer review | 25% |
| Reviews you wrote, and your rebuttal | 10% |
| P3 · Reproducible artefact and the talk | 15% |
| Final examination (AI off): critique a flawed design, fix a statistics table | 10% |

**Mastery gate.** You pass when you can show all five:

1. **A question and its literature.** A research question with a stated hypothesis, a falsifying outcome, and a feasibility budget you can defend; backed by a documented, repeatable search, a screened corpus of at least 40 papers with 15 read in full, and a literature review that names a specific gap.
2. **A design that survives scrutiny.** A preregistered design, timestamped before data collection, with variables, controls, tuned baselines, an ablation plan, and a sample-size argument based on observed variance — which two reviewers (one of them not a classmate) agree would answer the question.
3. **A paper.** A 6–8 page paper in a real venue template reporting your own experiment, with effect sizes and confidence intervals (not bare means), corrections where multiple comparisons occur, a compute and search budget, at least four genuine limitations, and a correct, fully verified reference list.
4. **Review, both directions.** Two complete reviews of peers' papers that the authors confirm were specific and useful, plus a point-by-point rebuttal to the reviews of your own paper in which you concede at least one point and defend at least one with evidence.
5. **A reproducible artefact.** A repository where one documented command regenerates every number and figure in your paper from raw data, with pinned environment, fixed seeds, committed raw results, a licence, a `CITATION.cff`, an archived DOI, and a completed reproducibility checklist — plus a 12-minute talk you deliver and defend under questions.

Self-learners: the two reviewers in item 2 and the mock review round in item 4 come from your reading group, a volunteer mentor, or an open peer-review community; OpenReview's public threads are the model to imitate. Item 5 needs no institution at all. If no human reviewer is available for item 4, the gate is not met by an AI review — find two people, including one working engineer or researcher; the course's whole point is that judgement is social.

## Industry reality

Research methods are now a routine engineering requirement. Anyone running online controlled experiments at a product company is doing applied statistics with the same failure modes (peeking, multiple comparisons, novelty effects) this course covers. Anyone evaluating a model or a vendor claim is doing measurement design: choosing metrics, tuning baselines fairly, checking for contamination. Anyone writing a technical report, an RFC or a design document for a decision is doing scientific writing — claim, evidence, limitation. The reproducibility machinery is public and institutional: ACM operates artifact review and badging across its conferences; NeurIPS, ICLR and ACL run paper checklists and reproducibility tracks; the ML Reproducibility Challenge runs an annual cycle on TMLR papers, with the 2026 edition presenting at NeurIPS 2026 in Sydney (6–13 December). The documented failures are equally public — neural recommendation results that did not survive tuned baselines (RecSys 2019), metric-learning progress that evaporated under a fair protocol (ECCV 2020), reinforcement-learning results that moved with the random seed (AAAI 2018), and leakage across 294 papers in 17 fields (*Patterns*, 2023) — which is why the skills here are valued and why people who have them get to make decisions.

**Interview questions from this course**

1. *A vendor claims their model is 40% better than ours on our task. What do you ask for?* Strong answer: the evaluation data and whether it could be in their training set, the baseline configuration and tuning budget, the metric definition, variance across runs, confidence intervals, whether the test set stayed held out, and a rerun on data you control.
2. *You ran an A/B test and the new variant is up 1.8%, p = 0.04. Do you ship it?* Strong answer: check the randomisation unit and sample ratio, whether you peeked, how many metrics were tested and whether a correction applies, the confidence interval (does it include a value you would not bother shipping for?), guardrail metrics, novelty and seasonality effects, and the cost of being wrong.
3. *How would you design an experiment to show your new caching layer helps?* Strong answer: named metrics with guardrails, a paired or blocked design against the current system, identical load and data, several runs with reported variance, an ablation that isolates the cache from other changes, and a stated outcome that would make you abandon it.
4. *What is wrong with reporting the best of 50 runs?* Strong answer: it reports an order statistic, not performance; it conflates method quality with search budget; the comparison is unfair unless the baseline got the same budget; report distributions and budgets instead.
5. *You find a bug that changes a number in a paper you already published. What now?* Strong answer: quantify the effect, tell your co-authors, correct the record (an updated preprint version, a correction, or a retraction if the conclusion falls), and say so publicly — the integrity cost of hiding it is far higher than the embarrassment.

## Resources (free first)

- **Writing:** Justin Zobel, *Writing for Computer Science* (3rd edition, Springer, 2014) ; Mensh and Kording, "Ten simple rules for structuring papers", *PLOS Computational Biology* 13(9), 2017 (open access; search the title on the PLOS site) ; Simon Peyton Jones, "How to write a great research paper" (talk and slides, published by Microsoft Research) ; Google Technical Writing courses — https://developers.google.com/tech-writing
- **Method and critique:** Lipton and Steinhardt, "Troubling Trends in Machine Learning Scholarship" (arXiv 1807.03341, 2018) — https://arxiv.org/abs/1807.03341 ; Ioannidis, "Why Most Published Research Findings Are False", *PLoS Medicine* 2(8), 2005 — https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.0020124 ; Simmons, Nelson and Simonsohn, "False-Positive Psychology", *Psychological Science* 22(11), 2011
- **Statistics:** Wasserstein and Lazar, "The ASA's Statement on p-Values: Context, Process, and Purpose", *The American Statistician* 70(2), 2016 — https://www.tandfonline.com/doi/full/10.1080/00031305.2016.1154108 ; Amrhein, Greenland and McShane, "Scientists rise up against statistical significance", *Nature* 567, 2019 — https://www.nature.com/articles/d41586-019-00857-9 ; Demšar, "Statistical Comparisons of Classifiers over Multiple Data Sets", *JMLR* 7, 2006 — https://www.jmlr.org/papers/v7/demsar06a.html ; Dror, Baumer, Shlomov and Reichart, "The Hitchhiker's Guide to Testing Statistical Significance in Natural Language Processing" (ACL 2018; open access in the ACL Anthology) ; Bouthillier et al., "Accounting for Variance in Machine Learning Benchmarks" (MLSys 2021) — https://arxiv.org/abs/2103.03098
- **Measurement and reporting:** Dodge, Gururangan, Card, Schwartz and Smith, "Show Your Work: Improved Reporting of Experimental Results" (EMNLP 2019; open access in the ACL Anthology) ; Henderson et al., "Deep Reinforcement Learning that Matters" (AAAI 2018) — https://arxiv.org/abs/1709.06560 ; Lin, "The Neural Hype and Comparisons Against Weak Baselines", *SIGIR Forum* 52(2), 2019 ; Kapoor and Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science", *Patterns* 4(9), 2023 (open access in *Patterns*) ; Schwartz, Dodge, Smith and Etzioni, "Green AI", *Communications of the ACM* 63(12), 2020
- **Documentation and reproducibility:** Gebru et al., "Datasheets for Datasets", *Communications of the ACM* 64(12), 2021 — https://arxiv.org/abs/1803.09010 ; Mitchell et al., "Model Cards for Model Reporting" (FAT* 2019) — https://arxiv.org/abs/1810.03993 ; Pineau et al., "Improving Reproducibility in Machine Learning Research (A Report from the NeurIPS 2019 Reproducibility Program)", *Journal of Machine Learning Research* 22, 2021 (open access at jmlr.org) ; ACM Artifact Review and Badging — https://www.acm.org/publications/policies/artifact-review-and-badging-current ; Citation File Format — https://citation-file-format.github.io/ ; Zenodo — https://zenodo.org/
- **Systematic review:** PRISMA 2020 statement — https://www.prisma-statement.org/ ; Wohlin, "Guidelines for snowballing in systematic literature studies" (EASE 2014) ; Kitchenham and Charters, "Guidelines for performing Systematic Literature Reviews in Software Engineering" (EBSE technical report, 2007)
- **Finding and managing papers:** arXiv — https://arxiv.org/ ; OpenReview — https://openreview.net/ ; Semantic Scholar — https://www.semanticscholar.org/ ; DBLP — https://dblp.org/ ; Connected Papers — https://www.connectedpapers.com/ ; Zotero — https://www.zotero.org/ ; Overleaf — https://www.overleaf.com/
- **Integrity:** COPE (Committee on Publication Ethics) guidance — https://publicationethics.org/guidance ; San Francisco Declaration on Research Assessment — https://sfdora.org/ ; Open Science Framework (preregistration) — https://osf.io/
- **Paid, optional:** Wayne Booth, Gregory Colomb and Joseph Williams, *The Craft of Research*; Joseph Williams, *Style: Lessons in Clarity and Grace*; Richard McElreath, *Statistical Rethinking* (lectures and course material are free online).

## Sources

- Ferrari Dacrema, Cremonesi and Jannach, "Are We Really Making Much Progress? A Worrying Analysis of Recent Neural Recommendation Approaches" (RecSys 2019) — https://arxiv.org/abs/1907.06902 (checked 2026-10)
- Musgrave, Belongie and Lim, "A Metric Learning Reality Check" (ECCV 2020) — https://arxiv.org/abs/2003.08505 (checked 2026-10)
- Henderson et al., "Deep Reinforcement Learning that Matters" (AAAI 2018) — https://arxiv.org/abs/1709.06560 (checked 2026-10)
- Kapoor and Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science", *Patterns* 4(9), 2023 (open access in *Patterns*; cited by title because the publisher's article URL changes form — search the title on cell.com/patterns) (checked 2026-10)
- Wasserstein and Lazar, "The ASA's Statement on p-Values: Context, Process, and Purpose", *The American Statistician* 70(2), 2016 — https://www.tandfonline.com/doi/full/10.1080/00031305.2016.1154108 (checked 2026-10)
- Demšar, "Statistical Comparisons of Classifiers over Multiple Data Sets", *Journal of Machine Learning Research* 7, 2006 — https://www.jmlr.org/papers/v7/demsar06a.html (checked 2026-10)
- Bouthillier et al., "Accounting for Variance in Machine Learning Benchmarks" (MLSys 2021) — https://arxiv.org/abs/2103.03098 (checked 2026-10)
- Pineau, Vincent-Lamarre, Sinha, Larivière, Beygelzimer, d'Alché-Buc, Fox and Larochelle, "Improving Reproducibility in Machine Learning Research (A Report from the NeurIPS 2019 Reproducibility Program)", *Journal of Machine Learning Research* 22, 2021 (open access at jmlr.org) (checked 2026-10)
- Cortes and Lawrence, "Inconsistency in Conference Peer Review: Revisiting the 2014 NeurIPS Experiment" (arXiv 2109.09774, 2021) — https://arxiv.org/abs/2109.09774 (checked 2026-10)
- ACM, "Artifact Review and Badging — Current" — https://www.acm.org/publications/policies/artifact-review-and-badging-current (checked 2026-10)
- NeurIPS blog, "MLRC 2026: Reproducibility as an Official Track at NeurIPS" (4 May 2026) — https://blog.neurips.cc/2026/05/04/mlrc-2026-reproducibility-as-an-official-track-at-neurips/ (checked 2026-10)
- arXiv endorsement policy for new submitters — https://arxiv.org/help/endorsement (checked 2026-10)

_Last reviewed: 2026-10_
