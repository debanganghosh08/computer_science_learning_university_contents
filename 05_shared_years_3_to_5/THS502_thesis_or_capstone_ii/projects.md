# THS502 · Labs and projects

This is the second half of the [THS501](../THS501_thesis_or_capstone_i/README.md) project. You start with a plan approved at the THS501 week-15 review, a repository that runs end to end, a harness that produces your headline number, and a 12–18 page report in the final document's structure. The three projects here are the finished document, the public release, and the handover — plus the technical result that all three rest on.

**The five rules that decide whether this semester ends well:**

1. **Week 8 is the freeze.** No new experiments, no new features, no new scope afterwards. Analysis, writing, release and defence only. The one exception — an experiment that would change your conclusion — needs written approval from your mentor.
2. **Week 12 the draft goes out.** To an external reader who is not your mentor and not on your THS501 panel. Recruit them by week 10.
3. **Write in the right order.** Method and results first, then background, then discussion, then the introduction, then the abstract. The introduction is always wrong until the results exist.
4. **Every figure comes from a committed script and committed raw data.** From the first figure, not from the last revision.
5. **Every reference has been opened.** A fabricated reference in a thesis is an integrity problem, not a typo, and generated bibliographies produce them by default.

**Keep the THS501 habits:** one demonstrable thing a week, a weekly update to your mentor even when there is nothing to report, a decision record the week you decide, the two-week stuck rule, and a backup in three places.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Re-plan from the pilot | List every proposal assumption the pilot falsified; re-scope backwards from week 13 and the week-8 freeze; update the risk register; order every long-lead item | The falsified-assumption list, the dated plan to the end with the dropped scope named, the updated register, and proof that compute, data access or user recruitment was requested in week 1 | 5 h |
| 2 · Attack the top risk | Time-boxed assault on the biggest remaining risk at full scale | A report saying whether the risk is retired, reduced or escalated, and what it changes in the plan | 6 h |
| 3 · Baselines at equal budget / security review | Research: run every baseline under a stated equal budget. Industry: authentication, authorisation, secrets, dependency and supply-chain checks against OWASP ASVS | The baseline table with budgets, or the security review with findings and fixes | 8 h |
| 4 · Ablations / real users | Research: remove one component at a time, including the ablation that threatens your explanation. Industry: onboard and support real users; compare what they say with what the logs show | The ablation table with interpretation, or usage data for at least ten real users plus the say-versus-log comparison | 8 h |
| 5 · Uncertainty / SLO instrumentation | Research: intervals over seeds and splits, corrections where many comparisons are made. Industry: SLI, SLO, error budget, dashboards for up/fast/correct/cost, alerts, runbooks | Every headline comparison with an interval and named correction, or the SLO definition with its query plus the dashboard and runbooks | 6 h |
| 6 · Robustness / load | Research: distribution shift, noise, scale, out-of-domain input; a randomly sampled qualitative failure set. Industry: a load test at 10× current traffic and a rehearsed rollback | The failure analysis with a reproducible minimal example, or the load-test report and rollback rehearsal | 6 h |
| 7 · Cost and efficiency | Measure training and inference cost, memory, latency and energy (research) or monthly cost, cost per user and what breaks at 10× (industry) | A cost table beside the quality table, with the method and the assumptions | 4 h |
| 8 · Freeze and lockdown | Sign off what is in and what is out; export raw results; tag, checksum and archive a snapshot; freeze the environment | The signed freeze list, the backlog classified into allowed and not allowed, and a tagged checksummed snapshot that still regenerates the numbers | 3 h |
| 9 · Results chapters | Write the results: one claim per section, figure before paragraph, uncertainty always | The results chapters, each section opening with the claim it establishes | 10 h |
| 10 · Figures and artefact packaging | Regenerate every figure by one script; begin packaging the artefact | The figure script, all figures regenerated, and the artefact's one-command reproduction working locally | 6 h |
| 11 · Artefact release | Pinned environment, committed raw results, checksummed data scripts, licences, `CITATION.cff`, archived DOI, ACM-badge self-assessment | The public artefact, the DOI, the self-assessment, and a stranger's successful reproduction of the headline number | 7 h |
| 12 · Revision and reference verification | Two complete revision passes, one dedicated solely to claims that outrun evidence; verify every reference | The revision log, the claims-pass diff, and a peer's random spot-check of ten references (all ten correct) | 7 h |
| 13 · External review response and hostile rehearsal | Respond point by point to the external reader; rehearse the defence against your panel's hardest questions | The response document (changed / declined with reason / could not do in time), the revised draft, and the rehearsal notes | 6 h |
| 14 · Handover pack and maintenance statement | Make the work pickup-able by a stranger; decide honestly whether it will be maintained | The handover pack, the maintenance statement in the README, the next-questions note, and the six evidence formats | 5 h |

## Projects

### P1 · The thesis or capstone report (L5, ~55 hours, final due week 13)

**Real-world inspiration.** This is the document a graduate admissions committee reads, the document an external reader cross-examines, and the document that makes your mentor's reference letter specific rather than warm. In industry the same artefact is the technical report that justifies a large decision — and the ones that persuade are the ones whose limitations section was written before anyone asked for it.

**What to build.** A thesis of 40–60 pages (research route) or a capstone report of 35–50 pages (industry route), in the structure agreed in week 1, which a stranger can read without you in the room.

Research structure: abstract, introduction with a contribution list, background, method, evaluation design, results, discussion, limitations, conclusion, appendices.
Industry structure: abstract, problem and users, prior art, requirements, design and architecture, implementation, evaluation, operations, security and privacy, limitations, what's next, appendices.

**Acceptance criteria**
- A one-sentence contribution a non-specialist understands and a specialist does not dispute, with a contribution list in the introduction.
- Written in the order method → results → background → discussion → introduction → abstract, with the dates logged.
- Every results section opens with the claim it establishes; every headline claim reports uncertainty; every multi-comparison table names its correction.
- Every figure is regenerated by one committed script from committed raw data, defines what its error bars mean, carries a caption that stands alone, and is readable in greyscale.
- At least four genuine limitations, with threats to validity classified (internal, external, construct, conclusion) and a peer briefed to add the ones you missed — and their additions incorporated.
- An authorship and contribution statement, an acknowledgements section crediting mentor, reviewers, users, contributors and anyone whose data or code you used, and an AI-assistance disclosure.
- A reference list every entry of which you have opened; a peer spot-checks ten at random and all ten are correct in title, authors, year and venue, and say what you claim.
- Two complete revision passes logged, one of which exists only to find sentences that claim more than the evidence supports.
- An appendix containing the running log of every fabricated citation and plausible-but-wrong explanation an AI tool produced during the arc, and how you caught each one.
- A full draft sent to the external reader in week 12, and a point-by-point response document saying what you changed, what you declined and why, and what you could not do in the time.

**Stretch goals.** Write a 1,500-word public version of the document for people who will never read 50 pages; have a second external reader from a different specialism.

**What it proves to an employer.** You can produce a long, honest, self-contained technical document that survives a reader who is trying to find its weakness — and you found most of those weaknesses first.

### P2 · The public release (L5, ~30 hours, due week 11)

**Real-world inspiration.** The infrastructure for releasing this work properly is public and institutional: arXiv and OpenReview for preprints and open review; workshop, findings and student tracks as realistic first venues; the ML Reproducibility Challenge's annual cycle; ACM's artifact badging with its defined terms; the Journal of Open Source Software, which treats well-documented research software as a citable publication; Zenodo for DOIs and the Citation File Format for citation metadata; the Contributor Covenant and the Developer Certificate of Origin for governance; semantic versioning for releases.

**What to build.** A release that someone who will never contact you can use, plus the artefact that lets them check it.

**Research route:** a preprint posted (choosing a licence deliberately, and dealing with arXiv's endorsement requirement for new submitters in some categories) and one real submission made — a workshop, a findings or student track, a journal, or a reproducibility track.

**Industry route:** a public open-source release or a launched product: README, quickstart, architecture notes, runbook, licence, `CONTRIBUTING`, a code of conduct, issue templates, a DCO or CLA decision, semantic versioning, a tagged release — plus a published launch write-up with the real numbers.

**Either route:** the artefact.

**Acceptance criteria**
- One documented command reproduces the headline result in a pinned environment; raw results are committed; data is fetched by checksummed scripts with every licence named; nothing you lack the right to redistribute is in the repository.
- A stranger — someone who has never seen the project — reproduces the headline number unaided; you record where they got stuck and fix it.
- `CITATION.cff` present, an archived DOI exists, and the document cites it.
- An ACM-badge self-assessment naming which badges the artefact could honestly claim today and what is missing for the next one.
- A publication-clearance note covering five things: employer or client confidentiality, personal data, licence constraints, security material you will not publish in weaponised form, and anything else you decided not to publish — plus the redaction that lets the rest stand on its own.
- Research route: the preprint is live and one submission is made, with the venue choice justified in writing.
- Industry route: the repository has all nine governance artefacts listed above and a tagged release; the launch write-up is published somewhere your field actually reads, and the first wave of questions is answered.
- A 1,000–1,500 word write-up with real numbers, published, for readers who will not read the full document.
- Remaining non-determinism is measured and stated, not hidden behind a seed.

**Stretch goals.** Submit to the ML Reproducibility Challenge or a JOSS-style software venue; get a first external contributor or first paying user; present at a meetup, a maintainers' call or your major's frontier seminar.

**What it proves to an employer.** You ship work other people can use and check, under a real licence, with real documentation, and you can tell the difference between "it works on my machine" and "it is released".

### P3 · Handover, afterlife and the evidence set (L5, portfolio-grade, ~15 hours, due week 14; defended week 15)

**Real-world inspiration.** Work that dies when its author leaves teaches nobody anything, and software presented as maintained that is quietly abandoned costs its users more than software honestly archived. The engineers people want back are the ones who leave things pickup-able.

**What to build.** Three things, plus the defence they support.

1. **The handover pack.** Documentation, runbooks or reproduction instructions, open issues filed with enough context for a stranger, access transferred, a named next owner where one exists, and an honest maintenance statement in the README: archived, handed over, or maintained — with what "maintained" means in practice.
2. **The next-questions note.** One page, written while you still have the context: what this project revealed that nobody has answered, what you would do with six more months and a budget, and what your current evidence does not support.
3. **The evidence set.** Six formats of the same work: the two-minute version (no notes), the ten-minute version, the portfolio entry, the resume line, a one-page brief your letter-writer or mentor can use, and a talk you can give again.

Then the **defence**: a 20-minute talk with the limitations slide before the conclusion, and 40 minutes of questions, in front of your panel, the external reader and at least three other people.

**Acceptance criteria**
- A stranger (or a peer who has never seen the project) picks up the handover pack and either reproduces a result or runs the system, without asking you a question.
- The maintenance statement is truthful; if the answer is "archived, not maintained", the README says so plainly so nobody builds on it expecting support.
- At least three open issues filed with context a newcomer could act on, including the ones that reveal your own unfinished work.
- The next-questions note is specific enough that someone could write a proposal from it.
- All six evidence formats exist and have been tested: the two-minute version delivered without notes to someone outside your field who then correctly restates the contribution; the ten-minute version delivered to a peer who asks two follow-ups you answer.
- At the defence: you concede at least one point immediately, defend at least one with evidence rather than volume, and answer at least one question with "I do not know, and here is the experiment that would tell us".
- The defence is recorded, and you write a one-page reflection afterwards naming the question you answered worst and what the honest answer was.
- A rubric self-assessment on all six dimensions of the [shared THS rubric](README.md#the-shared-ths-rubric), submitted before the defence, with the evidence for each score — and your prediction of where the panel will disagree with you.

**Stretch goals.** Hand the project to a real next owner (a maintainer, a junior contributor, a team) who picks it up; turn the next-questions note into a graduate application statement or a founder-track problem for [LCH502](../LCH502_career_launch_and_founder_studio/README.md); keep the talk and give it at three venues.

**What it proves to an employer.** You finish, you leave things better than the day you arrived, you can state what you did and did not establish in under two minutes, and you can be examined on all of it for an hour without needing to be right about everything.

## Feeds into

- [LCH502 Career Launch and Founder Studio](../LCH502_career_launch_and_founder_studio/README.md): taken in the same semester. The thesis and preprint are the core evidence for research-engineer, applied-scientist and graduate applications on the job track; an industry-route capstone with real users, a cost model and a launch write-up is a legitimate founder-track starting point. P3's evidence set is the material LCH502's applications and pitches are built from.
- Graduate study and research roles: the preprint, the archived artefact, the defence and your mentor's letter are what an admissions committee or a research hiring manager actually reads.
- [06_portfolio_resume_github](../../06_career_and_market_readiness/06_portfolio_resume_github/README.md): the finished project becomes the first item in your portfolio, and the one interviewers spend the longest on.
- [CAR401](../CAR401_career_lab_ii_interviews_system_design_and_ai/README.md): the depth-dive round will be about this work; four levels of "why" on your own thesis is the easiest version of that round to prepare for and the hardest to fake.
- The next person: a released artefact, a filed issue list and an honest maintenance statement are what make somebody else's [RES502](../RES502_reading_reproducing_and_extending_papers/README.md) reproduction, or their contribution to your repository, possible at all.

_Last reviewed: 2026-10_
