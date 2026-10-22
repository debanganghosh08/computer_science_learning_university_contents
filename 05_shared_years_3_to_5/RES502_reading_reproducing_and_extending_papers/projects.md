# RES502 · Labs and projects

This course has one spine: **one paper, reproduced and extended, reported honestly**. The labs are the steps along it, and the three projects are its milestones — selection and reading (week 3), the report (week 12), the packaged artefact and talk (week 14).

Four standing rules:

- **Set the tolerance before you run anything.** Write down the number you are targeting, the table or figure it comes from, and the gap you will accept as "reproduced". Changing it afterwards is the first thing a reader will suspect, so if you do change it, say when and why.
- **Suspect yourself first.** Every gap gets your own setup examined before the authors' competence. Most irreproducibility is omission under deadline, not fraud.
- **Measure variance before believing any difference.** Chapter 4's seed and precision sweep comes before Chapter 5's comparison, every time.
- **The lab notebook is mandatory.** Date, commit, config, exact command, hardware, result, conclusion — for every run. By week 8 nobody remembers what run 41 was, and a number you cannot trace is a number you cannot report.

**Pick a paper you can afford.** A CPU-only reproduction of a small, well-specified paper beats a half-finished attempt at a frontier model. Reduced-scale reproduction is a legitimate method; state the scale and what it can conclude.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Four-depth read and claim table | Read one paper at triage, structure, method and code-aligned depth | The claim table (headline claim, supporting claims, speculation; evidence offered; strength) and a log of what each pass changed | 5 h |
| 2 · Adversarial experiments review | Interrogate an experiments section as a hostile reviewer | Twenty questions with the answer the paper gives, or "not stated"; a ranked list of the three that matter most | 3 h |
| 3 · Compute estimate and scope | Estimate the paper's compute cost and choose your affordable scale and scope | The cost estimate with assumptions, your declared scale and tier, the one claim you are targeting, the tolerance, and the stop date | 3 h |
| 4 · Environment, data, smoke test | Rebuild the environment, acquire and checksum the data, write a smoke test | Lockfile and container, download script with checksums and licence note, and a smoke test that fails loudly on four named mistakes | 7 h |
| 5 · Variance measurement | Measure run-to-run spread across seeds, and across two precisions or devices | Spread over at least 10 seeds (median, interquartile range, bootstrap interval) and the precision/device comparison, next to the paper's claimed improvement | 4 h |
| 6 · Baseline reproduction | Reproduce the paper's baseline number before touching the proposed method | Your baseline result next to the published one, within tolerance or with the gap documented and bisected | 6 h |
| 7 · Headline number and inflation checklist | Run the proposed method; apply the full inflation checklist | The comparison with intervals, and the checklist filled in: baseline strength and budget, test-set tuning, leakage (temporal, group, duplicate, preprocessing), selective reporting, contamination, budget comparability | 6 h |
| 8 · Reimplementation from the paper | Implement the method from the paper text alone (no AI, no peeking at their code), then diff | Your implementation, the difference list, and each difference classified as omission, ambiguity or error | 8 h |
| 9 · Gap bisection and evaluation-bug hunt | Locate any gap to a single component; recompute the metric independently | The bisection log, the independent metric implementation and the difference it made, and the five explanations weighed against evidence | 5 h |
| 10 · Extension preregistered | Design one extension experiment properly before running it | A one-page preregistration: hypothesis, variables, controls, sample size from your measured variance, pre-committed analysis, and the outcome that would refute it | 3 h |
| 11 · Extension runs and failure hunt | Run the extension; find and document one real failure mode | Results with intervals, and a reproducible minimal example of the failure mode | 7 h |
| 12 · Cost and robustness measurements | Add the cost, latency or robustness measurement the paper lacks | A quality-per-unit-cost comparison, or a robustness curve under the shift you chose, with the method stated | 4 h |
| 13 · Fairness review and contribution back | Have a peer flag every unfair sentence; contribute your findings to the authors | The flagged draft and your revisions, plus the issue, pull request or email you sent and any reply | 4 h |
| 14 · Artefact packaging and DOI | Make your own report reproduce from one command; archive it | The repository, the one-command regeneration, the DOI, and a completed reproducibility checklist | 5 h |

## Projects

### P1 · Paper selection and reading dossier (L3, ~15 hours, due week 3)

**Real-world inspiration.** Choosing the right paper is most of the work. The published reproducibility analyses that mattered — the RecSys 2019 study of neural recommenders, the ECCV 2020 metric-learning check — all began with somebody choosing papers whose claims were specific, influential and checkable. The industry version is identical: a team asks whether a technique is worth adopting, and the first deliverable is a brief saying exactly what is claimed and what would have to be true.

**What to build.** A selection record and a reading dossier.

The **selection record** scores eight candidate papers on six criteria — claim specificity, influence, artefact availability, data accessibility and licensing, compute feasibility at a scale you can afford, and what is at stake if the claim is wrong — then argues for your choice and names your second choice in case the first proves impossible by week 5.

The **reading dossier** for your chosen paper contains: the claim table; the twenty adversarial questions with the paper's answers or "not stated"; a reconstruction of the method as an algorithm you could implement; a paper-versus-code difference list if code exists; a compute and cost estimate; your declared tier and scale; the one claim you are targeting with its exact table or figure reference and your pre-set tolerance; and your stop condition.

**Acceptance criteria**
- Eight candidates scored on all six criteria with the evidence for each score (citation counts, repository state, dataset licence, reported compute).
- The OpenReview or published review thread read for every shortlisted paper that has one, with the reviewers' strongest criticism noted.
- A claim table that separates the headline claim from supporting claims and from speculation, each with the evidence the paper offers and your judgement of its strength.
- Twenty adversarial questions, with at least five answered "not stated in the paper or appendix".
- The method reconstructed as pseudocode or an algorithm box precise enough to implement, with every ambiguity marked.
- A compute and cost estimate in hours and in money, and a declared affordable scale with a written statement of what that scale can and cannot conclude.
- The target claim, its exact location in the paper, the tolerance, and the stop date, all written and dated before week 4.
- A first email sent to the authors asking specific, answerable questions (a config, a seed, a preprocessing detail), plus your plan for no reply.
- A fallback paper chosen.

**Stretch goals.** Publish the reading dossier as a public paper-review post; recruit one of the shortlisted papers' authors as a volunteer mentor for the term.

**What it proves to an employer.** You can be handed a paper and come back with a precise statement of what it claims, what it leaves unsaid, what it would cost to check, and whether it is worth checking — before spending a rupee of compute.

### P2 · The reproducibility report (L4, ~55 hours, draft week 8, final week 12)

**Real-world inspiration.** ReScience C publishes reproduction reports as first-class papers; the ML Reproducibility Challenge runs an annual cycle on TMLR papers and presents at NeurIPS; ACM's artifact badging gives the vocabulary (available, functional, reusable; results reproduced or replicated). A good report is read by the original authors, cited by people deciding whether to build on the method, and is often the most useful document about a paper after the paper itself.

**What to build.** A complete reproducibility report, in a ReScience C or MLRC-style structure: scope and claims targeted; methodology including your tier, scale, environment and hardware; results against the paper's; a clear verdict per claim; the extension experiment; conclusions; a record of communication with the authors; and your own artefact.

The extension is not optional and not cosmetic. Pick one of six families — a new ablation that isolates the source of the gain, a new domain or dataset, a stressed assumption (distribution shift, scale, noise, adversarial input), an efficiency rewrite, a fairness or robustness audit, or a negative-space test that finds where the method breaks — and run it as a preregistered experiment.

**Acceptance criteria**
- The baseline is attempted *before* the proposed method, and its result is reported next to the published number whether or not it matches.
- The central claim is attempted at your declared tier, with Tier 2 (reimplementation from the paper text alone, with no AI assistance and without reading the authors' code) attempted for at least one component, and the difference list reported.
- Every comparison reports intervals, not point values, over at least five runs; the pre-set tolerance is applied as written, and any change to it is dated and explained.
- A verdict per targeted claim: reproduced, partially reproduced, not reproduced, or unverifiable — with the reason, and never a stronger word than the evidence supports.
- Any gap is located to a single component by documented bisection, with all five explanations (your error, their undocumented choice, environment difference, variance, paper error) weighed against evidence, and the ones you could not rule out named as such.
- The metric is recomputed independently of the authors' code and any difference quantified.
- The inflation checklist is reported in full, including at least one strong baseline or one cost measurement the paper omitted.
- The extension is preregistered before it runs, reports a finding statable in one sentence, and includes a reproducible minimal example of any failure mode claimed.
- A fairness pass by a peer, with every sentence they flagged as unfair either revised or justified in writing, and a section crediting explicitly what the authors did well.
- Your results are sent to the authors before publication, and their reply (or the fact of silence) is recorded in the report.
- Every number in the report traces to a lab-notebook entry and a committed raw-results file.

**Stretch goals.** Submit to ReScience C, the ML Reproducibility Challenge or a workshop reproducibility track; turn the extension into the [THS501](../THS501_thesis_or_capstone_i/README.md) proposal; reproduce a peer's report and compare findings.

**What it proves to an employer.** You can tell the difference between a technique that works and a technique that was reported to work, you can locate the discrepancy rather than shrug at it, and you can say "not reproduced" in public without being unfair or wrong. Very few engineers can do all three.

### P3 · The packaged artefact and the talk (L4, portfolio-grade, ~20 hours, due week 14)

**Real-world inspiration.** A reproduction that is itself irreproducible helps nobody, and the irony is noticed. ACM's badge criteria and the reproducibility checklists used by NeurIPS, ICLR and ACL define the standard: pinned environment, documented commands, raw results, and an archived, citable release.

**What to build.** Three things.

1. **The artefact.** A repository where one documented command regenerates every table and figure in your report from raw results: pinned environment (lockfile plus container), fixed seeds with the remaining non-determinism measured and declared, exact hardware and runtimes stated, data download scripts with checksums and licence notes (never redistributed data you may not redistribute), your Tier 2 reimplementation kept separate from the authors' code, raw logs committed, a licence, a `CITATION.cff`, and an archived release with a DOI.
2. **The contribution back.** At least one concrete thing returned to the community: an issue describing a reproducibility problem precisely, a pull request fixing a documentation gap or a bug, a configuration file the authors were missing, or your reimplementation offered as a reference — plus the thread showing how you handled agreement or disagreement.
3. **The talk.** Twelve minutes plus questions, to at least four people including one outside your cohort, stating the verdict, the gap, the extension and the limits of your own work. You must be asked, and must answer with evidence, "how do we know you did not just do it wrong?"

**Acceptance criteria**
- A person who has never seen the repository reproduces at least one table of your report on their own machine; you record where they got stuck and fix it.
- Remaining non-determinism is quantified and stated, not hidden behind a seed.
- No data or model weights you lack the right to redistribute are in the repository; everything restricted is fetched by script with the licence named.
- An archived DOI exists and the report cites it; the repository cites the original paper and its artefact correctly.
- A completed reproducibility checklist with every failing item either fixed or honestly declared, and an ACM badge self-assessment naming which badges your artefact could claim today.
- The contribution back is acknowledged, merged, replied to, or demonstrably delivered, with the thread included.
- The talk's slides state the limitations before the conclusion; three recorded questions and answers, including at least one where you say you do not know and name the experiment that would settle it.
- An appendix listing every confident false claim an AI tool made about the paper or the stack during the term, and how you caught each one.

**Stretch goals.** Volunteer as a reviewer for a reproducibility track or an artifact-evaluation committee; give the talk at a meetup, a reading group or your major's frontier seminar; maintain the reimplementation as a small open-source reference others can use.

**What it proves to an employer.** You produce checkable work about other people's checkable work, you leave the field better than you found it, and you can present a negative or partial result in public with your reasoning exposed — which is the behaviour that makes a technical opinion worth asking for.

## Feeds into

- [THS501 Thesis or Capstone I](../THS501_thesis_or_capstone_i/README.md): the extension experiment in P2 is the single most common source of a viable thesis question, and your artefact is already the walking skeleton THS501 asks for. Hand the extension's open questions over at the week-6 proposal.
- [THS502 Thesis or Capstone II](../THS502_thesis_or_capstone_ii/README.md): the artefact standard, the DOI, the fairness discipline and the public-release practice here are what THS502's release and defence are graded against.
- [RES501 Research Methods and Scientific Writing](../RES501_research_methods_and_scientific_writing/README.md): the corequisite. Its statistics, leakage and reporting material arrives exactly when Chapters 5–7 need it; its paper is where you practise being the author whose work somebody else will check.
- Your major's frontier seminar (for example [MLE501](../../03_majors/machine_learning_engineering/year_5/MLE501_frontier_seminar_ml_research_engineering/README.md)): the seminar supplies candidate papers and the audience for your talk.
- [IND401 Industry Co-op Studio](../IND401_industry_co_op_studio/README.md) and [LCH502](../LCH502_career_launch_and_founder_studio/README.md): the "should we adopt this?" brief in Chapter 1 is a deliverable real teams pay for, and a published reproduction report is unusually strong evidence for research-engineer and applied-scientist roles.

_Last reviewed: 2026-10_
