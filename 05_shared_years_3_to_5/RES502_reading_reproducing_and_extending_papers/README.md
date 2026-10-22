# RES502 · Reading, Reproducing and Extending Papers

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 5 · 9 | 4 (≈ 120 hours) | L3 → L5 | none; corequisite [RES501](../RES501_research_methods_and_scientific_writing/README.md) | [THS501](../THS501_thesis_or_capstone_i/README.md), [THS502](../THS502_thesis_or_capstone_ii/README.md) |

[RES501](../RES501_research_methods_and_scientific_writing/README.md) teaches you to produce a result. This course teaches you to **check somebody else's** — the harder and rarer skill, and the one that turns a reader of papers into someone the field trusts. You will take one published paper, reproduce its central claim from the paper and whatever artefacts exist, document exactly where you succeeded and where you could not, and then run one extension experiment that the original authors did not: a new dataset, a removed component, a stressed assumption, a cheaper implementation, a failure mode nobody reported.

The two courses interlock. RES501 is front-loaded; this one starts its paper selection in week 2 and its reproduction in week 4, so RES501's statistics, leakage and reporting material arrives just before you need it. If you take RES501 in an earlier semester, start RES502's reproduction in week 1.

**No institution is required.** Everything here runs on arXiv and OpenReview, public code repositories, public datasets, and free or cheap compute (Google Colab, Kaggle notebooks, a single rented GPU hour at a time, or a CPU-only reproduction of a smaller paper). Where a paper needs compute you cannot afford, the course teaches the legitimate scientific answer — reproduce at reduced scale, state the scale honestly, and report what the reduction can and cannot tell you. That is a real reproducibility report, not a compromised one, and venues publish them.

## Why this course matters now

Published results fail to hold up often enough that checking is a skill with a market. Ferrari Dacrema, Cremonesi and Jannach (RecSys 2019) attempted 18 neural recommendation papers from top venues, could reproduce only 7, and found most of those beaten by properly tuned non-neural baselines. Musgrave, Belongie and Lim (ECCV 2020) re-evaluated a decade of deep metric learning under a fair protocol and found the claimed progress largely absent. Henderson et al. (AAAI 2018) showed deep reinforcement-learning conclusions reversing with the random seed. Kapoor and Narayanan (*Patterns*, 2023) found data leakage across 294 papers in 17 scientific fields. Raff's independent reproduction study, presented at NeurIPS 2019, attempted 255 papers over eight years and reproduced roughly two-thirds. Meanwhile the thing you are most likely to be asked at work is exactly this: *a paper or a vendor says this technique works — does it work for us?* Answering that requires reading code critically, rebuilding an environment from incomplete instructions, spotting the undocumented trick that produces the headline number, and separating "the method does not work" from "I did not run it correctly". It is also the fastest honest route into research: a well-executed reproducibility report is publishable (ReScience C and the ML Reproducibility Challenge exist for exactly this), it earns you a relationship with the original authors, and the extension experiment it suggests is frequently somebody's first real paper — or their [THS501](../THS501_thesis_or_capstone_i/README.md) thesis.

## Learning outcomes

By the end you can:

1. **Read** a research paper at four depths — triage, structure, method, and line-by-line against its code — and state precisely what it claims and what it only implies.
2. **Select** a paper worth reproducing using explicit criteria: claim clarity, artefact availability, compute feasibility, data accessibility, and how much the result matters if it is wrong.
3. **Extract** a claim into a falsifiable reproduction target: the exact number, the exact table or figure, the exact conditions, and the tolerance you will accept.
4. **Rebuild** an experimental environment from incomplete instructions: dependency archaeology, data acquisition and licence checks, seed and determinism handling, and hardware differences.
5. **Reproduce** a result at the highest tier your resources allow, and **distinguish** the tiers correctly (rerun the authors' code, reimplement from the paper, replicate on new data).
6. **Diagnose** a failed reproduction systematically: your error, their undocumented choice, an environment difference, genuine irreproducibility, or an error in the paper — and know which evidence separates these.
7. **Detect** the common ways a result is inflated: untuned baselines, test-set tuning, leakage, selective reporting, benchmark contamination, incomparable budgets, cherry-picked examples.
8. **Design and run** one extension experiment that produces new knowledge about the method: an ablation, a new domain, a stressed assumption, a cost or latency measurement, or a documented failure mode.
9. **Write** a reproducibility report that is useful and fair — specific, reproducible itself, generous about uncertainty, and free of accusation where error is the likelier explanation.
10. **Engage** with the original authors and the community professionally: a clear issue, a useful question, a correction offered without hostility, and an artefact others can reuse.

## Chapters and lessons

### Chapter 1 · Why reproduction is the core skill (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Three words, carefully | Repeat (same team, same setup), reproduce (different team, same artefacts), replicate (different team, new artefacts and data); the ACM badging definitions and why the distinction decides what your report can claim | Classify ten published "reproduction" efforts by which word actually applies |
| 1.2 What the studies found | The RecSys 2019, ECCV 2020, AAAI 2018 and *Patterns* 2023 analyses; Raff's 255-paper study; Gundersen and Kjensmo's survey of AI reproducibility | Read one of these in full and list the failure modes it names |
| 1.3 Reproducibility is not a moral test | Most irreproducibility is omission under deadline, not fraud; why your report must be written for authors who want to be helped | Rewrite three accusatory sentences as fair ones |
| 1.4 Venues for this work | ReScience C; the ML Reproducibility Challenge (2026 edition presenting at NeurIPS 2026 in Sydney, 6–13 December); artifact-evaluation tracks; reproducibility sections in journals | Identify where your own report could be submitted |
| 1.5 The industry version | "Will this paper help our product?" as the same task with a deadline; vendor benchmark claims; model-release evaluations | Write the one-page brief your manager would want on a paper you read |

**Check your understanding:** Which of repeat, reproduce and replicate is the strongest evidence, and why? Why is an unfair report worse than no report? What makes a reproduction worth doing even when it succeeds?

### Chapter 2 · Reading deeply (weeks 1–2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Four depths | Triage (5 min), structure (30 min), method (2 h, equations and algorithm reconstructed), code-aligned (the paper and the repository read side by side) | Take one paper through all four depths and log what each changed |
| 2.2 Claim extraction | Separating the headline claim from the supporting claims and the speculation; finding the sentence that the whole paper rests on | A claim table: claim, evidence offered, where in the paper, how strong |
| 2.3 Reading the experiments section adversarially | What was held fixed, what budget each method got, which numbers are missing, what the appendix hides, which baseline is suspiciously weak | Twenty adversarial questions on one experiments section |
| 2.4 Paper versus code | Finding where the implementation differs from the described method; undocumented tricks (warmups, clipping, extra losses, data filtering, post-processing) | Diff the method as described against the method as implemented; list every difference |
| 2.5 Reading maths you do not know yet | Chasing one unfamiliar symbol to its source; reconstructing a derivation by example with small numbers; when to accept a lemma and move on | Reconstruct one derivation numerically and verify it |
| 2.6 Reading in a group | A reading group that works: one presenter, pre-read, questions written before the meeting, a decision at the end | Run two reading-group sessions with three or more peers |

**Check your understanding:** What is your paper's one load-bearing sentence? Which difference between the paper and the code would change the result most? What did your adversarial questions reveal that two readings had not?

### Chapter 3 · Choosing a paper worth reproducing (weeks 2–3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Selection criteria | A specific numeric claim; influence (citations, use in products, downstream dependence); artefact availability; data accessible and licensed; compute within your budget; something at stake if it is wrong | Score eight candidate papers on all six criteria |
| 3.2 Where to look | arXiv listings in your field; OpenReview (reviews often name the weakest claim for you); your major's frontier seminar list; TMLR; recent papers your [IND401](../IND401_industry_co_op_studio/README.md) team or your open-source project actually relies on | A shortlist of eight with the review threads read |
| 3.3 Compute honesty | Estimating the paper's compute cost from what it reports; choosing a scale you can afford; what a reduced-scale reproduction can and cannot conclude | A compute and cost estimate for your top three, with your affordable scale stated |
| 3.4 Scoping to 10 weeks | Reproducing one table, not the paper; picking the claim whose failure would matter most; writing the stop condition before you start | A scope document: the one claim, the one table, the tolerance, the stop date |
| 3.5 Contacting the authors | When and how to email; what to ask (a config, a seed, a preprocessing detail); what not to ask; how to behave if they do not reply | A first email drafted and sent, and a plan for silence |

**Check your understanding:** Why is "the paper has no code" a reason to choose it *and* a reason to avoid it? What is at stake if your chosen claim is wrong? What is your stop condition, and will you honour it?

### Chapter 4 · Rebuilding the environment (weeks 3–4)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Dependency archaeology | Resolving a four-year-old requirements file; pinning from a lockfile or a container; finding the actual library versions from the paper's date; using `pip`/`conda`/`uv` or Docker to freeze what works | A working environment, captured as a lockfile and a container |
| 4.2 Data acquisition and licences | Finding the exact dataset version and split; checksums; licence and terms-of-use checks before you redistribute anything; what to do when the data is gone | The dataset obtained, checksummed and licence-checked, with a download script |
| 4.3 Determinism | Seeds for every source of randomness; library-level determinism flags; non-determinism that remains (GPU reduction order, thread scheduling, data loader ordering) and how to measure its size | Measure your pipeline's run-to-run spread over at least ten seeds |
| 4.4 Hardware differences | Why a different GPU, precision mode or batch size changes results; mixed precision; CPU-only reproduction of small papers | Run the same configuration in two precisions or on two devices and quantify the difference |
| 4.5 Smoke tests first | A one-minute, one-batch, one-step run before any full run; asserting shapes and loss ranges; catching a wrong preprocessing step in minutes rather than days | A smoke-test script that fails loudly on four kinds of mistake |
| 4.6 Logging and cost control | Experiment tracking (MLflow, Weights & Biases, or a CSV done properly); checkpointing; spot-instance interruption; a budget alarm | A tracked experiment log and a spend cap you set before the first long run |

**Check your understanding:** What is your pipeline's irreducible run-to-run spread, and how does it compare with the paper's claimed improvement? Which four mistakes does your smoke test catch? What will you do if the dataset version used in the paper is no longer available?

### Chapter 5 · The reproduction (weeks 4–8)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Tiers of reproduction | Tier 1 rerun the authors' code as released; Tier 2 reimplement from the paper alone and compare; Tier 3 replicate on data the authors never used; stating your tier honestly | Declare and justify your tier; attempt at least Tier 1 and Tier 2 on one component |
| 5.2 Reproducing the baseline first | The baseline is the part most often wrong; matching its published number before you touch the proposed method | The baseline number reproduced within tolerance, or the gap documented |
| 5.3 Then the headline number | Running the proposed method; comparing with intervals rather than point values; deciding in advance what counts as "reproduced" | Your number next to theirs, with intervals and your tolerance applied |
| 5.4 Reimplementation from the paper | Writing the method from the text alone, then diffing against the authors' code; every difference you find is a reproducibility finding | A reimplementation and a difference list, each item classified as omission, ambiguity or error |
| 5.5 Keeping a lab notebook | Every run: date, commit, config, command, hardware, result, and what you concluded; why a notebook beats memory by week 6 | The notebook, with every reported number traceable to an entry |
| 5.6 Partial success is a result | Reporting "two of the three claims reproduced"; the value of a precise, bounded negative finding | Write your interim finding in one paragraph, as it would appear in the report |

**Check your understanding:** What tolerance did you set in advance, and did you move it? Why reproduce the baseline before the method? What is the difference between an omission and an error in the paper, and which did you find?

### Chapter 6 · When it does not reproduce (weeks 6–9)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 The five explanations | Your mistake; an undocumented choice of theirs; an environment or hardware difference; genuine variance; an error in the paper. The order you should suspect them in | For your gap, list all five with the evidence for and against each |
| 6.2 Bisecting the gap | Narrowing by component: data, preprocessing, model, training loop, evaluation, metric computation. Swapping their component into yours one at a time | Locate the gap to a single component with a documented bisection |
| 6.3 Evaluation bugs | Metric implementations that differ; different splits; different averaging (micro vs macro); different tokenisation or post-processing; off-by-one in ranking metrics | Recompute the metric two ways and quantify the difference |
| 6.4 The inflation checklist | Untuned or stale baselines; tuning on the test set; leakage (temporal, group, duplicate, preprocessing); best-of-N reporting; incomparable compute budgets; benchmark contamination from pretraining data | Run the whole checklist against your paper and report the findings |
| 6.5 Writing a gap fairly | Stating what you did, what you got, what you tried, what you could not rule out; offering the authors the chance to correct you before you publish | Draft the gap section and send the relevant part to the authors |
| 6.6 Variance, not failure | Deciding whether a 0.4-point gap is a finding or noise; using the variance you measured in Chapter 4 | A statistical statement about your gap, with the test or interval named |

**Check your understanding:** Which of the five explanations do you now believe, and what single experiment would distinguish it from the next most likely? Why is "I could not rule this out" a stronger sentence than "they were wrong"? Is your gap larger than your measured seed variance?

### Chapter 7 · Benchmarks, baselines and contamination (weeks 7–9)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 What a benchmark measures | Construct validity: the gap between the benchmark and the thing you care about; saturation; leaderboard overfitting | For your paper's benchmark, write what it does and does not measure |
| 7.2 Strong baselines | Finding the best published configuration; tuning the baseline under the same budget; classical methods that still win (tuned gradient boosting, BM25, nearest neighbours, a well-indexed SQL query) | Add one strong classical baseline the paper omitted |
| 7.3 Contamination | Test data present in pretraining corpora; near-duplicate detection; why "it scores well on this public benchmark" means less each year (Dodge et al.'s documentation of large webtext corpora) | Search your benchmark's test items for near-duplicates in any public corpus you can access |
| 7.4 Dataset documentation | Reading or writing a datasheet (Gebru et al.); provenance, collection process, known biases, intended use | Write the missing datasheet section for your paper's dataset |
| 7.5 Cost and latency as results | Measuring inference cost, training cost, memory and latency alongside quality; the quality-per-rupee frontier | Add a cost-per-unit-of-quality comparison the paper does not have |

**Check your understanding:** What would a user notice that your benchmark cannot see? Which omitted baseline worries you most? How would you check for contamination if the pretraining corpus is not public?

### Chapter 8 · The extension experiment (weeks 9–12)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Choosing an extension | Six families: a new ablation, a new domain or dataset, a stressed assumption (distribution shift, scale, noise, adversarial input), an efficiency rewrite, a fairness or robustness audit, a negative-space test (where does it break?) | Propose three extensions and pick one with a feasibility argument |
| 8.2 Designing it properly | Applying [RES501](../RES501_research_methods_and_scientific_writing/README.md)'s design discipline: hypothesis, variables, controls, sample size from your measured variance, pre-committed analysis | A one-page preregistered design for your extension |
| 8.3 Stress tests and failure hunting | Finding the input distribution where the method degrades; scaling down as well as up; the smallest dataset where the claim still holds | Locate and document one real failure mode with a reproducible example |
| 8.4 Efficiency extensions | Reimplementing for 10× less compute or memory; quantisation, caching, batching, a better algorithm; reporting the quality cost honestly | Measure your efficiency variant's quality-cost trade-off |
| 8.5 Interpreting your own extension | What your result licenses you to say; refusing to generalise beyond your conditions; naming what would change your conclusion | Write the conclusion paragraph and have a peer attack its scope |

**Check your understanding:** What does your extension tell the field that the original paper did not? What is the strongest objection to your conclusion, and is it fatal? Where, specifically, does the method break?

### Chapter 9 · Reproducing outside machine learning (weeks 5–13, parallel track)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Systems and performance papers | Benchmark harnesses, noisy neighbours, warm-up and steady state, machine-level variance, correct use of means (harmonic vs arithmetic for rates), reporting hardware exactly | If your field is systems: reproduce one throughput or latency figure and report machine variance |
| 9.2 Databases and distributed systems | Workload generators, consistency and fault-injection tests, correctness under partition, Jepsen-style testing as reproduction | Reproduce one correctness or performance claim about a storage system |
| 9.3 Security papers | Reproducing a defence, a detection rate or a measurement study rather than an exploit; staying inside the law and inside deliberately vulnerable environments; never reproducing an attack against a system you do not own (see [PRO301](../PRO301_professional_practice_ethics_law_and_responsible/README.md)) | Reproduce a defensive or measurement result in a legal lab environment |
| 9.4 Programming languages and verification | Rebuilding a compiler or prover artefact; checking that proofs type-check; benchmark suites and their biases | Build and check one PL or verification artefact from an artifact-evaluation track |
| 9.5 Empirical software engineering and HCI | Reproducing an analysis from released data; re-running statistics; the limits of reproducing a study involving people; preregistration in this setting | Re-run the published analysis script for one empirical software-engineering paper |

**Check your understanding:** Why does machine-level variance matter as much as seed variance in a systems paper? What may you legally and ethically reproduce from a security paper, and what may you not? What can you reproduce about a human study, and what can only be replicated?

### Chapter 10 · The report, and giving it back (weeks 11–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Report structure | Scope and claims targeted; methodology including your tier; results versus the paper's; what reproduced, what did not, what was unverifiable; the extension; conclusions; communication with the authors; your own artefact | Draft the full report against a ReScience C or MLRC-style template |
| 10.2 Reporting fairly | Separating "not reproduced" from "irreproducible"; crediting good artefacts explicitly; listing what the authors did well; keeping the tone one you would accept about your own work | A peer reads your report for fairness and flags every unfair sentence |
| 10.3 Your report must itself reproduce | One command regenerates every table and figure in the report; pinned environment; raw logs committed; a DOI | `make all` reproduces your own report's numbers |
| 10.4 Contributing back | A clear GitHub issue or pull request fixing what you found; a documentation patch; an email with your results before publication; how to handle disagreement | At least one contribution back to the authors or their repository |
| 10.5 Submitting and presenting | Submitting to a reproducibility venue or posting a preprint; a 12-minute talk; answering "did you just do it wrong?" without defensiveness | The talk, delivered, with that question asked and answered |

**Check your understanding:** Which sentence in your report would you most resent if it were written about your work? Can a stranger regenerate your report's Table 1? What did the authors say when you sent them your results?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1–2 | Lab 1 · Four-depth read; claim table | Reading group formed |
| 2 | 2–3 | Lab 2 · Adversarial experiments-section review | Shortlist of 8 candidate papers, scored |
| 3 | 3 | Lab 3 · Compute estimate and scope document | **P1 due** (paper chosen, claim scoped, authors contacted) |
| 4 | 4 | Lab 4 · Environment, data, smoke test | Environment reproduces the authors' demo or smallest example |
| 5 | 4–5, 9 | Lab 5 · Seed and precision variance measurement | Variance report |
| 6 | 5 | Lab 6 · Baseline reproduction | **Baseline reproduced or gap documented** |
| 7 | 5, 7 | Lab 7 · Headline number; inflation checklist | Headline result v1 |
| 8 | 5–6 | Lab 8 · Reimplementation from the paper; difference list | **P2 draft due** (reproduction results) |
| 9 | 6 | Lab 9 · Gap bisection and evaluation-bug hunt | Gap located to a component |
| 10 | 8 | Lab 10 · Extension preregistered and started | Extension design signed off |
| 11 | 8 | Lab 11 · Extension runs and failure hunt | Extension results v1 |
| 12 | 8, 10 | Lab 12 · Cost and robustness measurements | **P2 due** (full reproducibility report) |
| 13 | 10 | Lab 13 · Fairness review; contribution back to authors | Issue or pull request submitted; authors contacted with results |
| 14 | 10 | Lab 14 · Artefact packaging and DOI | **P3 due** (packaged artefact + talk) |
| 15 | Review | Reproducibility symposium: talks and cross-examination | Final examination (AI off): diagnose a planted failed reproduction |

## Working with AI in this course

- **Use AI for:** explaining an unfamiliar method or derivation step after you have attempted it; translating a paper's notation into code shapes you can check; dependency archaeology ("what version of this library had this API?" — then verify in the changelog); writing boilerplate for configs, download scripts and plotting; summarising a long issue thread; drafting a polite email to authors; finding candidate papers you then evaluate yourself.
- **Do without AI (drills):** the four-depth read of your chosen paper; the claim table; the reimplementation from the paper alone (the entire point of Tier 2 is that *you* had to infer the omissions, and an agent that has memorised the authors' repository destroys the measurement — so do Tier 2 with no AI assistance and say so in the report); the gap diagnosis; the extension's design; and the fairness pass over your own report.
- **Verify AI output by:** running every suggested command; checking every API, flag and config key against the real documentation and the real repository; re-deriving every number; and treating any statement about what a paper says as a hypothesis until you have read that sentence in the paper yourself.
- **Where AI still fails here:** models confidently describe papers they have partly memorised and partly confused with neighbouring work — attributing a result to the wrong paper, inventing an ablation that does not exist, or reporting a number from a later version. They hallucinate library APIs and config options, which costs hours in dependency archaeology. They cannot tell you whether a baseline was tuned fairly, because that is a fact about human effort. And they will cheerfully explain *why* a gap exists without any of the evidence that would distinguish the five explanations in Chapter 6 — a fluent story is the enemy of a diagnosis. Keep a page in your notebook of every confident false claim a model made about your paper or your stack; it belongs in the report's appendix, and it is a genuinely interesting finding in its own right.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs, reading group and lab notebook | 15% |
| P1 · Paper selection, claim scoping and reading dossier | 15% |
| P2 · Reproducibility report (draft week 8, final week 12) | 35% |
| Extension experiment (assessed inside P2) | included above |
| Contribution back to the authors or their artefact | 10% |
| P3 · Packaged artefact and the talk | 15% |
| Final examination (AI off): diagnose a planted failed reproduction | 10% |

**Mastery gate.** You pass when you can show all five:

1. **You read it properly.** A reading dossier for your chosen paper: a claim table separating the headline claim, the supporting claims and the speculation; twenty adversarial questions about the experiments section; and a documented list of every difference between the method as written and the method as implemented.
2. **You reproduced, or you proved you could not.** The paper's central numeric claim attempted at your declared tier, with the baseline attempted first, a tolerance set in advance, intervals rather than point values, and the result stated plainly: reproduced, partially reproduced, or not reproduced with the gap located to a single component and all five explanations evaluated against evidence.
3. **You checked for inflation.** The full checklist applied and reported: baseline strength and tuning budget, test-set tuning, leakage (temporal, group, duplicate, preprocessing), selective reporting, benchmark contamination, and comparability of compute budgets — including at least one strong baseline or one cost measurement the paper omitted.
4. **You extended it.** One preregistered extension experiment the authors did not run, producing a finding you can state in one sentence: a located failure mode, a result on a new domain, an ablation that isolates the source of the gain, or an efficiency variant with its measured quality cost.
5. **You gave it back, reproducibly.** A report whose own numbers regenerate from one documented command in a pinned environment, archived with a DOI; a fairness pass by a peer with every unfair sentence fixed; at least one concrete contribution to the authors or their repository (an issue, a pull request, a documentation fix, or your results sent to them before publication); and a 12-minute talk where you answer "how do we know you did not just do it wrong?" with evidence.

Self-learners meet this gate without change. The reading group is three or more peers from an open-source community, a Discord, or a meetup; OpenReview's public reviews substitute for a seminar's discussion; and reduced-scale reproduction is a legitimate, publishable method as long as the scale is stated. The only non-negotiable social element is the peer fairness pass in item 5 and the talk — find at least four people.

## Industry reality

This is a job, not only a course. Applied research teams, model-evaluation teams and platform teams all run reproductions before adopting a technique, and the person who can say "I rebuilt their setup, here is where it holds and here is where it does not" ends the argument. The institutional machinery is public: ACM operates artifact review and badging with defined terms (available, functional, reusable; results reproduced or replicated) across its conferences; NeurIPS, ICLR and ACL run paper checklists and reproducibility programmes; ReScience C publishes reproduction reports as first-class papers; the ML Reproducibility Challenge runs an annual cycle on TMLR papers, with the 2026 edition presenting at NeurIPS 2026 in Sydney (6–13 December). The failure literature is public too, and it is what makes this skill valuable rather than pedantic: recommender results that did not survive tuned baselines, metric-learning progress that vanished under a fair protocol, reinforcement-learning conclusions that moved with the seed, and leakage across hundreds of papers in seventeen fields. In product work the same scepticism applies to vendor benchmarks, model release notes and internal A/B results.

**Interview questions from this course**

1. *We want to adopt the technique from this paper. How do you evaluate it in two weeks?* Strong answer: extract the exact claim and conditions; check artefact availability and licences; reproduce the baseline first; run at a scale you can afford and say what that scale can conclude; measure variance before believing any gap; check leakage and contamination against our own data; and report cost and latency alongside quality.
2. *You cannot reproduce a published number. What do you do next?* Strong answer: suspect your own setup first; bisect by component; recompute the metric independently; compare against measured seed variance; swap their component into yours one at a time; contact the authors with specifics; and report honestly what you could not rule out.
3. *How do you know a benchmark result is not contaminated?* Strong answer: near-duplicate search between test items and any accessible training corpus; held-out data you created after the model's cutoff; private evaluation sets; canary strings; and, where the corpus is closed, treating the number as an upper bound and designing a fresh test.
4. *What makes a baseline fair?* Strong answer: the strongest published configuration, tuned under the same budget as the new method, on the same data and splits, with the budget reported for both — and including the classical method that often still wins.
5. *Tell me about a time you found an error in someone else's work.* Strong answer: what the claim was, how you found the discrepancy, how you ruled out your own mistake, how you told them, and how you behaved when they pushed back — the professional handling matters more than the finding.

## Resources (free first)

- **Reproducibility venues and standards:** ReScience C — https://rescience.github.io/ ; ACM Artifact Review and Badging — https://www.acm.org/publications/policies/artifact-review-and-badging-current ; NeurIPS blog on the ML Reproducibility Challenge — https://blog.neurips.cc/ ; Pineau et al., "Improving Reproducibility in Machine Learning Research (A Report from the NeurIPS 2019 Reproducibility Program)", *Journal of Machine Learning Research* 22, 2021 (open access at jmlr.org)
- **The failure literature:** Ferrari Dacrema, Cremonesi and Jannach, "Are We Really Making Much Progress?" (RecSys 2019) — https://arxiv.org/abs/1907.06902 ; Musgrave, Belongie and Lim, "A Metric Learning Reality Check" (ECCV 2020) — https://arxiv.org/abs/2003.08505 ; Henderson et al., "Deep Reinforcement Learning that Matters" (AAAI 2018) — https://arxiv.org/abs/1709.06560 ; Kapoor and Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science", *Patterns* 4(9), 2023 ; Gundersen and Kjensmo, "State of the Art: Reproducibility in Artificial Intelligence" (AAAI 2018) ; Raff, "A Step Toward Quantifying Independently Reproducible Machine Learning Research" (NeurIPS 2019) ; Belz, Agarwal, Shimorina and Reiter, "A Systematic Review of Reproducibility Research in Natural Language Processing" (EACL 2021) ; Lin, "The Neural Hype and Comparisons Against Weak Baselines", *SIGIR Forum* 52(2), 2019
- **Papers and reviews:** arXiv — https://arxiv.org/ ; OpenReview — https://openreview.net/ ; Transactions on Machine Learning Research — https://jmlr.org/tmlr/ ; Semantic Scholar — https://www.semanticscholar.org/ ; DBLP — https://dblp.org/
- **Reproducible tooling:** PyTorch reproducibility notes — https://pytorch.org/docs/stable/notes/randomness.html ; Docker — https://docs.docker.com/ ; `uv` — https://docs.astral.sh/uv/ ; conda — https://docs.conda.io/ ; DVC — https://dvc.org/doc ; MLflow — https://mlflow.org/docs/latest/index.html ; Hydra — https://hydra.cc/ ; Zenodo (DOIs) — https://zenodo.org/ ; Citation File Format — https://citation-file-format.github.io/
- **Free compute:** Google Colab — https://colab.research.google.com/ ; Kaggle Notebooks — https://www.kaggle.com/docs/notebooks ; your institution's or employer's spare capacity, asked for politely
- **Documentation standards:** Gebru et al., "Datasheets for Datasets" — https://arxiv.org/abs/1803.09010 ; Mitchell et al., "Model Cards for Model Reporting" — https://arxiv.org/abs/1810.03993
- **Code reading:** `git log -S`, `git blame`, language servers and GitHub code search — https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax ; nanoGPT, as an example of a readable reimplementation of a well-known method — https://github.com/karpathy/nanoGPT
- **Paid, optional:** none required. If you must rent compute, rent by the hour with a spend cap, and reproduce at reduced scale first.

## Sources

- Ferrari Dacrema, Cremonesi and Jannach, "Are We Really Making Much Progress? A Worrying Analysis of Recent Neural Recommendation Approaches" (RecSys 2019): 7 of 18 papers reproducible, most beaten by tuned simple baselines — https://arxiv.org/abs/1907.06902 (checked 2026-10)
- Musgrave, Belongie and Lim, "A Metric Learning Reality Check" (ECCV 2020) — https://arxiv.org/abs/2003.08505 (checked 2026-10)
- Henderson, Islam, Bachman, Pineau, Precup and Meger, "Deep Reinforcement Learning that Matters" (AAAI 2018) — https://arxiv.org/abs/1709.06560 (checked 2026-10)
- Kapoor and Narayanan, "Leakage and the reproducibility crisis in machine-learning-based science", *Patterns* 4(9), 2023: leakage identified in 294 papers across 17 fields (open access in *Patterns*; cited by title) (checked 2026-10)
- Raff, "A Step Toward Quantifying Independently Reproducible Machine Learning Research" (NeurIPS 2019): 255 papers attempted, roughly two-thirds reproduced (cited by title; the paper is open access via the NeurIPS proceedings) (checked 2026-10)
- Gundersen and Kjensmo, "State of the Art: Reproducibility in Artificial Intelligence" (AAAI 2018) (cited by title) (checked 2026-10)
- ACM, "Artifact Review and Badging — Current" (definitions of repeatability, reproducibility and replicability, and the badge criteria) — https://www.acm.org/publications/policies/artifact-review-and-badging-current (checked 2026-10)
- NeurIPS blog, "MLRC 2026: Reproducibility as an Official Track at NeurIPS" (4 May 2026): TMLR papers submitted 20 June 2025 – 30 September 2026, presented at NeurIPS 2026 in Sydney, 6–13 December — https://blog.neurips.cc/2026/05/04/mlrc-2026-reproducibility-as-an-official-track-at-neurips/ (checked 2026-10)
- ReScience C, a journal of reproducible science — https://rescience.github.io/ (checked 2026-10)
- Dodge, Sap, Marasović, Agnew, Ilharco, Groeneveld, Mitchell and Gardner, "Documenting Large Webtext Corpora: A Case Study on the Colossal Clean Crawled Corpus" (EMNLP 2021), on benchmark contamination in pretraining data (cited by title; open access in the ACL Anthology) (checked 2026-10)
- Gebru et al., "Datasheets for Datasets", *Communications of the ACM* 64(12), 2021 — https://arxiv.org/abs/1803.09010 (checked 2026-10)
- PyTorch, "Reproducibility" (sources of non-determinism and the flags that control them) — https://pytorch.org/docs/stable/notes/randomness.html (checked 2026-10)

_Last reviewed: 2026-10_
