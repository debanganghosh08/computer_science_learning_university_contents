# THS502 · Thesis or Capstone II

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 5 · 10 | 4 (≈ 120 hours) | L4 → L5 | [THS501](../THS501_thesis_or_capstone_i/README.md) | [LCH502](../LCH502_career_launch_and_founder_studio/README.md); your first role, your own company, or graduate study |

This is the second half of **one** project. [THS501](../THS501_thesis_or_capstone_i/README.md) chose the problem, defended a proposal, built a walking skeleton and an evaluation harness, and produced a pilot. THS502 does the work at full scale, writes it up as a thesis or capstone report, releases it in public, and defends it. Same problem, same six-dimension [rubric](#the-shared-ths-rubric), higher bar.

Nothing restarts. You arrive in week 1 with an approved plan from the THS501 week-15 review, a repository that already runs end to end, a harness that already produces your headline number, and a 12–18 page report in the final document's structure. The first lab of this semester is not "set up the project" — it is to re-plan from what the pilot actually taught you, which is usually different from what the proposal assumed.

**The deliverables are distinct from THS501's.** THS501 produced a *plan, a skeleton and a pilot*. THS502 produces a *result, a document and a release*:

| | THS501 delivered | THS502 delivers |
|---|---|---|
| Research route | Proposal, experimental pipeline, harness, pilot at reduced scale | The full study at the planned scale with ablations; a 40–60 page thesis; a preprint and a workshop, findings-track or journal submission; an archived, DOI'd artefact |
| Industry route | Proposal, deployed walking skeleton, test/SLO harness, pilot with one or a few users | A production-grade system in real use with operational evidence; a 35–50 page capstone report; a public open-source release or launch, with a write-up |
| Both | A go/no-go decision and a plan | A defence in front of an external reader, and a handover that lets the work outlive you |

**Two hard dates** structure the semester. **Week 8 is the freeze:** no new experiments, no new features, no new scope after it. Everything from week 8 onward is finishing — analysis, writing, release, defence. People who ignore this date produce a brilliant unfinished project, which is worth far less than a modest finished one. **Week 13 is the external review:** a reader who is not your mentor and not on your THS501 panel reads the full draft and sends written comments you must address before the defence.

**Self-learners finish this course on the same terms.** The external reader is a working engineer or researcher you recruit (a maintainer, a paper's author, your [IND401](../IND401_industry_co_op_studio/README.md) mentor); the defence is a public video call with your panel, the external reader and at least three other people; the "university repository" is arXiv, OpenReview, Zenodo and a public Git host. Submitting to a real workshop or releasing real software is, if anything, a higher bar than an internal viva.

## Why this course matters now

Finishing is the scarce skill. A large body of half-done work is common; a finished, measured, documented, publicly defended artefact is rare, and it is the one thing on a CV that cannot be produced by a weekend of prompting. The market reinforces this: Brynjolfsson, Chandar and Chen's November 2025 payroll analysis found employment of 22–25-year-old software developers roughly 20% below its late-2022 peak while older cohorts grew, and read the pattern as AI substituting for codified knowledge rather than for judgement built by doing real work. The judgements this semester demands are exactly the uncodified ones: deciding in week 7 which of three promising directions to abandon so that one can be finished; recognising that your result is negative and that reporting it honestly is the contribution; cutting a feature you love because the SLO matters more; standing in front of an external reader who has read every page and answering "how do you know?". Generative tools will write much of your code, draft much of your prose and find much of your related work, and this course assumes you use them. They will not make any of those four calls, and the defence is an hour in which what is in your head is the only thing being examined.

## Learning outcomes

By the end you can:

1. **Re-plan** a large project from evidence: fold the pilot's findings into a revised scope, cut what cannot be finished, and commit to a dated, achievable end state.
2. **Execute** sustained technical work alone for twelve weeks, with milestones met or deliberately re-cut, and a weekly record of what happened.
3. **Deliver** a full result: for the research route, a study at the planned scale with ablations, uncertainty and honest limits; for the industry route, a system in real use meeting a stated SLO, with operational and security evidence.
4. **Recognise and report** a negative or partial result as a contribution, with the evidence that distinguishes it from an unfinished one.
5. **Freeze scope** on a date and finish, distinguishing work that improves the result from work that merely postpones the ending.
6. **Write** a thesis or capstone report that a stranger can read without you in the room: claim, background, method or design, evidence, limitations, conclusion, appendix, and a reference list every entry of which you have opened.
7. **Release** the work in public: a preprint and a venue submission, or maintained open-source software and a launch write-up — licensed, documented, archived with a DOI, and usable by someone who will never contact you.
8. **Take** a full external review and address every substantive comment, conceding what is wrong and defending what is right with evidence.
9. **Defend** the work in a live examination: a 20-minute talk, 40 minutes of questions, and an honest account of what you did not establish.
10. **Hand over** the work so it survives: documentation, runbooks or reproduction instructions, open issues, a maintenance decision, and the next question stated.

## The shared THS rubric

The same six dimensions as [THS501](../THS501_thesis_or_capstone_i/README.md#the-shared-ths-rubric), scored now on finished work rather than on a pilot. Reproduced here so you can grade yourself without switching pages.

| Dimension | 1 · Inadequate | 3 · Competent | 5 · Distinguished |
|---|---|---|---|
| **D1 Problem and contribution** | Topic, not a question; no statement of what is new or what is at stake | A clear question or product thesis; honest about what is new and what is borrowed | A problem others will care about, positioned exactly against prior work and real alternatives; the contribution is stated in one sentence and is true |
| **D2 Rigour of method or engineering** | Ad hoc; no controls, no tests, no architecture | Sound design with named controls, tuned baselines, tests at the right layers, recorded decisions | Design anticipates the objections; ablations isolate causes; architecture, failure handling and operations are deliberate and justified |
| **D3 Evidence and evaluation** | Anecdote, a demo, or one run | A harness that produces the headline number reproducibly; uncertainty reported; limitations named | Evaluation could falsify the claim; variance, cost and failure modes measured; the author found the weakness before the panel did |
| **D4 Execution and project management** | Drifted; no milestones; discovered blockers too late | Milestones mostly met; risks tracked; scope changed deliberately and recorded | Re-planned early on evidence; buffers used as designed; the hardest risk was attacked first |
| **D5 Communication** | Unreadable or unstructured; figures misleading; cannot answer questions | Clear structure, honest figures, a talk that lands, questions answered | A reader understands the contribution in two minutes; every figure earns its place; defence concedes what is weak and defends what is strong, with evidence |
| **D6 Reproducibility and release** | Nobody else could run or extend it | One documented command reproduces the headline result; licensed; documented | Archived with a DOI or released as maintained software; a stranger builds on it without asking you; documentation, datasheet or runbook included |

**THS502 passes at 3 or above on all six dimensions, with at least two at 4 or above.** D2 and D5 may have been developing at the THS501 pilot stage; they are examined fully here. A negative result scores on D3 exactly as a positive one does — what is graded is whether the evidence could have gone the other way and whether you read it honestly.

## Chapters and lessons

### Chapter 1 · Re-planning from the pilot (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 What the pilot actually taught you | Separating what you learned about the problem from what you learned about your own speed; the proposal's assumptions that turned out false | A written list of every proposal assumption the pilot falsified |
| 1.2 Re-scoping to a finishable end state | Working backwards from the week-13 draft deadline and the week-8 freeze; choosing the target version and formally dropping the stretch version | A dated plan to the end, with the dropped scope listed explicitly |
| 1.3 The revised risk register | Which THS501 risks are retired, which materialised, and what is new now that the work is at full scale (compute cost, data volume, real users, your own stamina) | The updated register, with the top risk scheduled for week 2 |
| 1.4 Resource commitments | Buying compute, getting data access, recruiting users or participants, and the lead time each needs — ordered now, not in week 6 | Every long-lead item requested in week 1 |
| 1.5 The writing schedule | Reverse-planning the document: which chapter is drafted in which week, with the results chapter last and the introduction rewritten after it | The chapter-by-week schedule, agreed with your mentor |

**Check your understanding:** Which assumption in your proposal was wrong, and what does that change? What have you formally dropped? What is the longest lead time in your plan, and did you start it this week?

### Chapter 2 · The weekly machine (weeks 1–13, continuous)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Cadence over motivation | A fixed weekly block you do not negotiate with; a visible board; one demonstrable thing per week | Thirteen weekly updates with one demonstrable thing each |
| 2.2 The two-week stuck rule | Escalating to your mentor, a forum, a maintainer or the authors of a paper after two weeks without progress, rather than after six | Every stuck period over two weeks, logged with what you escalated and to whom |
| 2.3 Experiment and change discipline | Research route: one question per run, config committed, result logged, conclusion written the same day. Industry route: small changes, reviewed, flagged, measured, with a rollback plan | A complete experiment log or change log with no untraceable entries |
| 2.4 Energy and failure | Working alone for twelve weeks: sleep, exercise, the exam-week collision, the week nothing works; building a plan for the bad fortnight before it arrives | A written plan for the bad fortnight, and a note of what you used it for |
| 2.5 Decision records as you go | Continuing THS501's practice: a record the week you decide, never reconstructed | At least eight new decision records this semester |

**Check your understanding:** What is this week's demonstrable thing? Where are you currently stuck, and for how long? Which decision from three weeks ago can you no longer reconstruct?

### Chapter 3 · Research route: the full study (weeks 2–10)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Scaling the pilot | Moving from 1% to the planned scale: cost control, checkpointing, interruption handling, run queues, and the sanity checks that catch a wasted week of compute | The full-scale run completed, with cost and wall-clock recorded |
| 3.2 Baselines at full scale | Giving every baseline the same budget and the same data; reproducing published numbers where they exist; adding the strong classical baseline people forget | Every baseline run under a stated, equal budget |
| 3.3 Ablations that explain | Removing one component at a time to locate the source of the effect; the ablation that could falsify your own explanation | A complete ablation table, including the one that threatened your story |
| 3.4 Uncertainty and multiple comparisons | Intervals over seeds and splits; corrections where many comparisons are made; reporting distributions rather than best runs (using [RES501](../RES501_research_methods_and_scientific_writing/README.md)'s material) | Every headline comparison with an interval and, where needed, a named correction |
| 3.5 Robustness and failure analysis | Distribution shift, noise, scale, adversarial or out-of-domain input; a randomly sampled qualitative failure set; where your method breaks | A documented failure analysis with a reproducible minimal example |
| 3.6 Cost, energy and efficiency as results | Reporting training and inference cost, memory, latency and energy alongside quality; the quality-per-rupee frontier | A cost table beside your quality table |

**Check your understanding:** Which ablation most threatened your explanation, and what did it show? Is your headline improvement larger than your measured variance? Where, precisely, does your method break?

### Chapter 4 · Industry route: production-grade delivery (weeks 2–10)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 From skeleton to system | Filling in the layers the skeleton stubbed; the features that serve the thesis and the ones that merely feel productive | The target feature set delivered, with the dropped list published |
| 4.2 Real users | Recruiting them, onboarding them, supporting them, listening to them; the difference between what users say and what the logs show | At least ten real users (or a smaller number using it for real work), with usage data |
| 4.3 Operations | SLIs, an SLO and an error budget; dashboards for up, fast, correct and cost; alerts that deserve attention; a runbook per failure mode; a rehearsed rollback (Google's SRE books) | One SLO met over at least four weeks, with the evidence |
| 4.4 Security and privacy review | OWASP ASVS-guided review; authentication and authorisation tested; secrets management; dependency and supply-chain checks; data minimisation and retention under the plan cleared in THS501 | A completed security review with every high-severity finding fixed |
| 4.5 Accessibility and quality | WCAG 2.2 conformance for anything with a user interface; automated plus manual checks; keyboard and screen-reader paths | An accessibility audit with the failures fixed or documented |
| 4.6 Cost and sustainability | Monthly running cost, cost per user, what breaks at 10× traffic, and what it would take to keep running after you graduate | A cost model and a written load-test result at 10× current traffic |

**Check your understanding:** What did the logs show that your users did not say? Did you meet your SLO for four weeks, and what did you learn in the week you nearly did not? What does your system cost per month, and who pays after you leave?

### Chapter 5 · Negative results and scope changes (weeks 5–10)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Negative is not failed | The three conditions that make a negative result publishable: a sound design, adequate power or coverage, and a faithful implementation of the thing that did not work | If your result is negative, write the three conditions and your evidence for each |
| 5.2 Distinguishing the four cases | Approach wrong / implementation wrong / measurement wrong / underpowered, and the experiment that separates the leading two | A written diagnosis with the separating experiment run |
| 5.3 Reframing | Turning a failed hypothesis into a reproducibility finding, a negative benchmark, a cost analysis or a careful survey — without pretending that was the plan | The reframed contribution statement, dated, with the panel informed |
| 5.4 Cutting scope late | What to cut when week 8 arrives and you are behind: breadth before depth, features before evidence, stretch before target, polish before correctness | The cut list with the reason for each item |
| 5.5 Telling people early | Informing your mentor, panel and (industry route) users as soon as the trajectory changes; why early bad news is cheap and late bad news is expensive | The message you sent, and when |

**Check your understanding:** If your result is negative, which of the four cases is it, and what experiment proved that? What did you cut, and what did cutting it cost? When did you tell your mentor the trajectory had changed?

### Chapter 6 · The week-8 freeze (week 8)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Why freeze | Finishing is a separate activity from building, and it takes longer than anyone estimates; the last experiment always suggests another | A signed-off freeze: the list of what is in and what is out |
| 6.2 What is still allowed | Analysis of data already collected; bug fixes that affect correctness; writing; figures; packaging; release work; reruns for reproducibility | Classify your remaining backlog into allowed and not allowed |
| 6.3 The exception process | The one case where a post-freeze experiment is justified (it would change the conclusion), and the written approval it needs | If you use the exception, the written justification and your mentor's approval |
| 6.4 Results lockdown | Exporting raw results, tagging the repository, checksumming data, freezing the environment so week-13 numbers still regenerate | A tagged, checksummed, archived snapshot at the freeze |

**Check your understanding:** What did you want to add after week 8, and why did you not? Can you regenerate your week-8 numbers today from the frozen snapshot? What is in your "not allowed" list that you are still tempted by?

### Chapter 7 · Writing the thesis or capstone report (weeks 5–13)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Structure | Research: abstract, introduction with a contribution list, background, method, evaluation design, results, discussion, limitations, conclusion, appendices. Industry: abstract, problem and users, prior art, requirements, design and architecture, implementation, evaluation, operations, security and privacy, limitations, what's next | The full outline, chapter by chapter, with target lengths |
| 7.2 The order to write in | Method and results first, then background, then discussion, then the introduction, then the abstract last; why the introduction is always wrong until the results exist | Write in that order and log the dates |
| 7.3 Results chapters that convince | One claim per section; the figure before the paragraph; uncertainty always; the comparison the reader is thinking of, pre-empted | Each results section opens with the claim it establishes |
| 7.4 Limitations as strength | Four or more genuine limits; threats to validity classified (internal, external, construct, conclusion); what you did not show, said plainly | The limitations chapter, read by a peer briefed to add the ones you missed |
| 7.5 Figures, tables and the abstract | Every figure script-generated from committed data; error bars defined; greyscale-readable; the four-move abstract with a number in it | All figures regenerated by one script; five candidate abstracts tested on peers |
| 7.6 References and integrity | Every entry opened and verified; the authorship and contribution statement; the AI-assistance disclosure; no claim beyond the evidence | A peer spot-checks ten references at random; all ten correct |
| 7.7 Revision | Cutting 25%; reading aloud; the one-sentence-per-section test; a full pass for claims that outrun evidence | Two complete revision passes, logged |

**Check your understanding:** What is your thesis's single central claim, in one sentence? Which limitation did your peer add that you had not seen? Which sentence in your draft claims more than your results support?

### Chapter 8 · The public release (weeks 10–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Research route: preprint and submission | Preparing an arXiv preprint (including the endorsement requirement for new submitters in some categories), choosing a licence, versioning; choosing a realistic venue — a workshop, a findings or student track, a journal, or a reproducibility track; the ML Reproducibility Challenge cycle | The preprint posted and one real submission made |
| 8.2 Industry route: open-source release or launch | A release that someone can actually use: README, quickstart, architecture notes, runbook, licence, `CONTRIBUTING`, a code of conduct, issue templates, DCO or CLA choice, semantic versioning, a tagged release | The repository released publicly and a launch write-up published |
| 8.3 The artefact, either route | One documented command reproduces the headline result; pinned environment; raw results committed; data scripts with checksums and licences; `CITATION.cff`; an archived DOI (Zenodo); an ACM-badge self-assessment | A stranger reproduces your headline number unaided |
| 8.4 Research software as a publication | The Journal of Open Source Software and similar venues treat well-documented research software as a citable contribution; what their review asks for | If applicable, a JOSS-style submission checklist completed |
| 8.5 Telling people | A 1,000–1,500 word write-up with the real numbers; posting where your field actually reads (your major's community, a workshop, Show HN, a meetup, FOSS United); answering the first wave of questions | The write-up published and the first questions answered |
| 8.6 What you may not publish | Confidential material from an employer or client; personal data; anything your licence audit forbids; weaponised security detail; and the redaction that lets you publish the rest | A publication-clearance note covering all five |

**Check your understanding:** Can a stranger reproduce your headline number from your public artefact, and how do you know? Which licence constrained what you released? What did you have to redact, and does the released version still stand on its own?

### Chapter 9 · External review and the defence (weeks 12–15)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Recruiting the external reader | Someone who is not your mentor and not on your THS501 panel, and who knows the area: a maintainer, a paper's author, your co-op mentor, a researcher you reproduced | External reader confirmed by week 10 and sent the draft in week 12 |
| 9.2 Addressing the review | A point-by-point response: what you changed, what you declined and why, what you could not do in the time | The response document and the revised draft |
| 9.3 The defence talk | Twenty minutes: problem, contribution, method, evidence, limitations, conclusion. The limitation slide comes before the conclusion, always | The talk, rehearsed at least twice with questions |
| 9.4 Forty minutes of questions | Answering "how do you know?", "what if your baseline was undertuned?", "why should anyone care?", "what would you do differently?"; saying "I do not know, and here is the experiment that would tell us" | A hostile rehearsal with your panel's hardest questions |
| 9.5 The viva as a conversation | Conceding what is wrong immediately; defending what is right with evidence, not volume; the difference between a correction and a collapse | The defence, recorded, with at least one concession and one evidenced defence |

**Check your understanding:** What was the external reader's hardest comment, and did you change the work or justify it? What is the question you most hope not to be asked, and what is your honest answer to it? Which part of your work would you concede immediately?

### Chapter 10 · Afterlife (weeks 14–15)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Maintenance decision | Archive, hand over, or maintain: deciding honestly and saying so in the README, so nobody depends on software you will abandon | A maintenance statement in the repository |
| 10.2 Handover | Documentation, runbooks or reproduction instructions, open issues with context, access transferred, a named next owner where one exists | A handover pack a stranger could pick up |
| 10.3 The next question | Every finished project reveals the next one; writing it down while you still have the context | A one-page "next questions" note |
| 10.4 Turning it into evidence | The two-minute version, the ten-minute version, the portfolio entry, the resume line, the letter-writer's brief, the talk you can give again | All six prepared, feeding [LCH502](../LCH502_career_launch_and_founder_studio/README.md) |
| 10.5 Credit | Acknowledging your mentor, reviewers, users, contributors and anyone whose data or code you used; correct citation of everything you built on | The acknowledgements section, written generously and accurately |

**Check your understanding:** Will this software be maintained, and does the README say so truthfully? What is the next question, and would you want to work on it? Can you give the two-minute version without notes?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Re-plan from the pilot | **Revised scope, plan, risk register; long-lead items ordered** |
| 2 | 2–4 | Lab 2 · Full-scale run or full-system build begins | Top risk attacked |
| 3 | 3–4 | Lab 3 · Baselines at equal budget / security review started | Baselines or auth and secrets complete |
| 4 | 3–4 | Lab 4 · Ablations / real-user onboarding | First full-scale result, or first ten users |
| 5 | 3–5, 7 | Lab 5 · Uncertainty and corrections / SLO instrumented | **Method and background chapters drafted** |
| 6 | 3–4 | Lab 6 · Robustness and failure analysis / load test at 10× | Failure analysis or load-test report |
| 7 | 3–5 | Lab 7 · Cost and efficiency measurements | Cost table; trajectory call made and communicated |
| 8 | 6 | Lab 8 · Freeze and results lockdown | **FREEZE: scope signed off; tagged, checksummed snapshot** |
| 9 | 7 | Lab 9 · Results chapters | Results chapters drafted |
| 10 | 7–8 | Lab 10 · Figures regenerated; artefact packaging begins | External reader confirmed; **discussion and limitations drafted** |
| 11 | 8 | Lab 11 · Artefact: one-command reproduction, DOI, licences | **P2 due: public release (preprint + submission, or open-source release)** |
| 12 | 7, 9 | Lab 12 · Revision passes; reference verification | **Full draft sent to the external reader** |
| 13 | 9 | Lab 13 · Response to external review; hostile rehearsal | **P1 due: thesis or capstone report, final** |
| 14 | 9–10 | Lab 14 · Handover pack and maintenance statement | **P3 due: handover, write-up, evidence set** |
| 15 | 9–10 | The defence | **Defence (20-min talk + 40 min questions); rubric scored on all six dimensions** |

## Working with AI in this course

- **Use AI for:** implementation inside a design you decided (data pipelines, API handlers, infrastructure code, plotting, test scaffolding); analysis scripts you then verify; summarising a long thread or a long log; finding related work you check paper by paper; drafting documentation and runbooks from your own notes; critiquing the clarity and structure of your own prose; translating your writing if English is not your first language; playing a hostile examiner in defence rehearsals.
- **Do without AI (drills):** the re-plan and the trajectory call in week 7; the week-8 freeze decision; the interpretation of your results, including the four-way diagnosis if the result is negative; the limitations chapter; your response to the external reader; and the defence. Six judgements, and they are the six the rubric's top band describes.
- **Verify AI output by:** running everything and reading the whole diff; confirming every dependency exists, is maintained and is the package you meant; opening every citation and checking title, authors, year, venue and that it says what was claimed (a fabricated reference in a thesis bibliography is a serious integrity problem, not a typo); re-deriving every number from committed raw results; and running a dedicated revision pass whose only job is to find sentences that claim more than your evidence supports — generated prose produces those by default.
- **Where AI still fails here:** it cannot make the week-7 call about which promising direction to abandon, because that depends on your remaining hours and your own speed. It will write a confident causal story for a result that is within your measured variance. It cannot tell you whether a baseline was undertuned, because that is a fact about effort. It fabricates citations in exactly the format a bibliography needs. And in week 15 an external reader who has read all 50 pages will ask why your ablation table does not support your abstract — a question that only a person who did the work can answer. Keep the running log you started in THS501 of every fabricated citation and every plausible-but-wrong explanation you caught; it belongs in the appendix, and "here is how I verified what the tools told me" is a strong paragraph in a defence.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| P1 · Thesis or capstone report (final, week 13) | 30% |
| Technical result: the full study, or the system in real use (weeks 1–8) | 25% |
| P2 · Public release and artefact (week 11) | 15% |
| P3 · Handover, write-up and evidence set (week 14) | 5% |
| Execution record: weekly updates, experiment or change log, decision records, freeze discipline | 10% |
| Defence (week 15) | 15% |

**Mastery gate.** You pass when you can show all six:

1. **The work is finished at the agreed scope.** The target version delivered, the dropped scope listed explicitly, and milestones either met or re-cut in writing with the evidence and the date. Research route: the full-scale study with every baseline run under a stated equal budget and a complete ablation table, including the ablation that threatened your own explanation. Industry route: a system in real use by at least ten real users (or fewer doing real work), meeting one stated SLO for at least four weeks, with a completed security review whose high-severity findings are fixed, an accessibility audit, and a load test at 10× current traffic.
2. **The evidence could have gone the other way.** Headline claims reported with uncertainty (intervals over seeds and splits, or the honest equivalent for a single deployment), corrections applied and named where many comparisons are made, variance compared against the claimed effect, a documented failure analysis with a reproducible minimal example, and a cost table beside the quality table. A negative result passes this item exactly as a positive one does, provided the design was sound, the coverage adequate, and the implementation faithful — with the four-way diagnosis (approach / implementation / measurement / underpowered) and the separating experiment run.
3. **The document stands alone.** A thesis of 40–60 pages (research route) or a capstone report of 35–50 pages (industry route) that a stranger can read without you: one-sentence contribution, contribution list in the introduction, every figure regenerated by a committed script with its error bars defined and readable in greyscale, at least four genuine limitations with threats to validity classified, an authorship and contribution statement, an AI-assistance disclosure, and a reference list of which a peer spot-checks ten entries at random and finds all ten correct.
4. **It is released in public.** Research route: a preprint posted and one real submission made to a workshop, findings or student track, journal or reproducibility track. Industry route: a public open-source release with README, quickstart, architecture notes, runbook, licence, `CONTRIBUTING`, code of conduct, issue templates, semantic versioning and a tagged release — or a launched product with a published write-up. Either route: an artefact where one documented command reproduces the headline result in a pinned environment, raw results committed, data fetched by checksummed scripts with licences named, a `CITATION.cff`, an archived DOI, an ACM-badge self-assessment, and a publication-clearance note covering confidentiality, personal data, licences, and anything you decided not to publish.
5. **It survived an external reader and a defence.** A full draft read in week 12 by someone who is not your mentor and not on your THS501 panel, with a point-by-point response saying what you changed and what you declined and why; then a live defence — 20-minute talk with the limitations slide before the conclusion, 40 minutes of questions — in which you concede at least one point immediately and defend at least one with evidence, and answer at least one question with "I do not know, and here is the experiment that would tell us".
6. **It outlives you.** A handover pack (documentation, runbooks or reproduction instructions, open issues with context, access transferred, a named next owner where one exists), an honest maintenance statement in the README, a one-page next-questions note, and the six evidence formats — two-minute version, ten-minute version, portfolio entry, resume line, letter-writer's brief, and a repeatable talk — ready for [LCH502](../LCH502_career_launch_and_founder_studio/README.md).

Scored on the [shared rubric](#the-shared-ths-rubric): **3 or above on all six dimensions, with at least two at 4 or above.**

## Industry reality

What you walk out with is the artefact people actually examine. Research labs and graduate admissions committees read the thesis and the preprint, and the letter your mentor writes is specific in proportion to how well you ran this semester. Engineering interviewers spend more time on a finished, operated, measured capstone than on anything else in a junior portfolio, because it is the only item that shows sustained ownership. Investors and first customers treat a launched industry-route capstone with real users and a cost model as a working prototype with evidence, which is what [LCH502](../LCH502_career_launch_and_founder_studio/README.md)'s founder track builds on. The release machinery is all public and all institutional: arXiv and OpenReview for preprints and open review; workshop, findings and student tracks as realistic first venues; the ML Reproducibility Challenge, whose 2026 edition presents at NeurIPS 2026 in Sydney (6–13 December); ACM's artifact review and badging, with its defined terms; the Journal of Open Source Software, which treats well-documented research software as a citable publication; Zenodo for DOIs and the Citation File Format for citation metadata; the Contributor Covenant and the Developer Certificate of Origin for open-source governance; semantic versioning for releases. On the operations side, Google's SRE books define the SLO and error-budget practice, WCAG 2.2 is the accessibility standard, and the OWASP Application Security Verification Standard is the checklist a security review is run against.

**Interview questions from this course**

1. *What is your thesis's contribution, in one sentence?* Strong answer: one sentence, no jargon, true, and immediately followed by what it does *not* claim.
2. *What is the strongest argument against your result?* Strong answer: names the real objection (an undertuned baseline, a benchmark that does not match the deployment, a sample too small, a confound), says what evidence you have against it, and says plainly where that evidence runs out.
3. *You had twelve weeks. What did you cut, and when?* Strong answer: a week-8 freeze honoured, specific scope dropped with the reason, breadth cut before depth and features before evidence, and the conversation you had with your mentor and your users about it.
4. *Your result was negative. Why is that worth reading?* Strong answer: the design was sound, the coverage adequate and the implementation faithful; here is the diagnosis distinguishing the four cases; here is what the field should now stop assuming; here is the experiment that would overturn my conclusion.
5. *Could I reproduce this tomorrow?* Strong answer: yes — one command, pinned environment, committed raw results, data fetched by script, DOI'd archive, and a stranger has already done it; here is where they got stuck and what I fixed.

## Resources (free first)

- **Writing the long document:** Justin Zobel, *Writing for Computer Science* (3rd edition, Springer, 2014) ; Umberto Eco, *How to Write a Thesis* (MIT Press, 2015 English translation) ; the structure, statistics and figure material in [RES501](../RES501_research_methods_and_scientific_writing/README.md) ; Google Technical Writing courses — https://developers.google.com/tech-writing ; Overleaf — https://www.overleaf.com/
- **Publishing and release:** arXiv — https://arxiv.org/ and its endorsement policy — https://arxiv.org/help/endorsement ; OpenReview — https://openreview.net/ ; Transactions on Machine Learning Research — https://jmlr.org/tmlr/ ; Journal of Open Source Software — https://joss.theoj.org/ ; Zenodo — https://zenodo.org/ ; Citation File Format — https://citation-file-format.github.io/ ; ACM Artifact Review and Badging — https://www.acm.org/publications/policies/artifact-review-and-badging-current ; Semantic Versioning — https://semver.org/ ; Choose a License — https://choosealicense.com/ ; SPDX licence list — https://spdx.org/licenses/
- **Open-source governance:** Open Source Guides — https://opensource.guide/ ; Contributor Covenant — https://www.contributor-covenant.org/ ; Developer Certificate of Origin — https://developercertificate.org/ ; OpenSSF Scorecard — https://scorecard.dev/
- **Operations and quality (industry route):** *Site Reliability Engineering* (free) — https://sre.google/sre-book/table-of-contents/ ; *The Site Reliability Workbook* (free) — https://sre.google/workbook/table-of-contents/ ; AWS Builders' Library — https://aws.amazon.com/builders-library/ ; OWASP Application Security Verification Standard — https://owasp.org/www-project-application-security-verification-standard/ ; OWASP Top 10 — https://owasp.org/Top10/ ; WCAG 2.2 — https://www.w3.org/TR/WCAG22/ ; Diátaxis — https://diataxis.fr/
- **Reproducibility practice:** the standards and failure literature in [RES502](../RES502_reading_reproducing_and_extending_papers/README.md) ; ReScience C — https://rescience.github.io/ ; PyTorch reproducibility notes — https://pytorch.org/docs/stable/notes/randomness.html
- **Finishing:** Ryan Singer, *Shape Up* (free online), on fixed time and variable scope — https://basecamp.com/shapeup ; Richard Hamming, "You and Your Research" (1986) — https://www.cs.virginia.edu/~robins/YouAndYourResearch.html
- **Paid, optional:** none required.

## Sources

- Brynjolfsson, Chandar and Chen, "Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence" (Stanford Digital Economy Lab, Nov 2025) — https://digitaleconomy.stanford.edu/app/uploads/2025/12/CanariesintheCoalMine_Nov25.pdf (checked 2026-10)
- ACM, "Artifact Review and Badging — Current" (definitions of repeatability, reproducibility and replicability, and the badge criteria) — https://www.acm.org/publications/policies/artifact-review-and-badging-current (checked 2026-10)
- NeurIPS blog, "MLRC 2026: Reproducibility as an Official Track at NeurIPS" (4 May 2026): TMLR papers submitted 20 June 2025 – 30 September 2026, presented at NeurIPS 2026 in Sydney, 6–13 December — https://blog.neurips.cc/2026/05/04/mlrc-2026-reproducibility-as-an-official-track-at-neurips/ (checked 2026-10)
- Journal of Open Source Software, author and review guidelines — https://joss.theoj.org/about (checked 2026-10)
- arXiv endorsement policy for new submitters — https://arxiv.org/help/endorsement (checked 2026-10)
- Beyer, Jones, Petoff and Murphy (eds.), *Site Reliability Engineering*, O'Reilly 2016, chapters on service level objectives and postmortem culture — https://sre.google/sre-book/table-of-contents/ (checked 2026-10)
- W3C, "Web Content Accessibility Guidelines (WCAG) 2.2" (W3C Recommendation, 5 October 2023) — https://www.w3.org/TR/WCAG22/ (checked 2026-10)
- OWASP Application Security Verification Standard — https://owasp.org/www-project-application-security-verification-standard/ ; OWASP Top 10 — https://owasp.org/Top10/ (checked 2026-10)
- Ryan Singer, *Shape Up* (Basecamp, free online) — https://basecamp.com/shapeup (checked 2026-10)
- Contributor Covenant — https://www.contributor-covenant.org/ ; Developer Certificate of Origin — https://developercertificate.org/ ; Semantic Versioning 2.0.0 — https://semver.org/ (checked 2026-10)

_Last reviewed: 2026-10_
