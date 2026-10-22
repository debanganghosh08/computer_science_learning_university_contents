# THS501 · Thesis or Capstone I

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 5 · 9 | 4 (≈ 120 hours) | L3 → L4 | none; corequisite [RES501](../RES501_research_methods_and_scientific_writing/README.md) | [THS502](../THS502_thesis_or_capstone_ii/README.md) |

THS501 and [THS502](../THS502_thesis_or_capstone_ii/README.md) are **one project across two semesters**, not two courses that happen to share a name. One problem, one body of work, one rubric. This semester you choose the problem, defend a proposal, build the thinnest version of the whole thing that works end to end, build the harness that will measure it, and produce a pilot result good enough to justify a second semester. Next semester you execute at full scale, write it up, release it in public and defend it.

The split is deliberate, and it maps onto the single most common way large solo projects die: people spend a semester preparing and then discover in the last three weeks that the idea does not work, the data does not exist, or the measurement is impossible. THS501 forces that discovery into weeks 6–13, while there is still time to change the question. The **week 13 go/no-go** is real: a project that cannot show a pilot result and a working evaluation harness does not proceed to THS502 unchanged.

**Two routes, one standard.** You choose in week 1 and may switch at the week 6 proposal defence, not after.

| | Research route | Industry route |
|---|---|---|
| THS501 output | A defended proposal, a working experimental pipeline, an evaluation harness, a pilot result on a reduced scale | A defended proposal, a walking skeleton deployed end to end, an evaluation harness (tests, SLOs, user-facing metrics), a pilot with real or realistic users |
| THS502 output | A thesis, a full study, a preprint or workshop submission | A capstone report, a production-grade system in real use, a public release and launch write-up |
| Suits | Research labs, applied science, ML research engineering, graduate study | Senior engineering roles, your own product, a company |

**Self-learners take this course on the same terms.** Everything institutional here has a substitute that is named, not hand-waved: a volunteer mentor instead of a supervisor, a three-person review panel drawn from peers and working engineers instead of a committee, a public proposal defence over a video call instead of a departmental seminar, and arXiv, OpenReview, a conference workshop, or a public open-source release instead of a university repository. What cannot be substituted is other people: three of the gate items below require humans who will read your work and argue with you. Recruit them in week 1.

## Why this course matters now

This is the single artefact that tells an employer, an admissions committee or an investor what you can do when nobody is setting the questions. Everything else in the degree has a syllabus; this does not, and that is the point. The market context makes it sharper. Entry-level hiring has weakened — Brynjolfsson, Chandar and Chen's November 2025 payroll analysis found employment of 22–25-year-old software developers roughly 20% below its late-2022 peak while older cohorts grew — and their reading is that AI substitutes most for codified knowledge and least for judgement built by doing real work. A large, finished, measured, publicly defensible project is precisely codified-knowledge-proof: no model can hand you a problem worth solving, decide what evidence would settle it, notice in week 9 that your evaluation is measuring the wrong thing, or stand in front of three people and defend a conclusion under questioning. Generative tools will accelerate your implementation, your writing and your literature search, and this course assumes you use them; they will not do any of the four things above, which is exactly why this is the work that still differentiates people.

## Learning outcomes

By the end of THS501 you can:

1. **Choose** a problem that is worth two semesters, feasible with the resources you actually have, and specific enough that you can state what "done" means.
2. **Write and defend** a proposal: the question or product thesis, why it matters, what exists already, your approach, your evaluation plan, your risks, your milestones, and your stop conditions.
3. **Survey** the landscape well enough to say honestly what is new in what you are doing — a literature review on the research route, a competitive and prior-art review on the industry route.
4. **Plan** a 24-week solo project with milestones, a risk register, buffers, and a pre-mortem; and **re-plan** when reality disagrees.
5. **Build** a walking skeleton: the thinnest end-to-end version of the whole system or pipeline, working, from input to measured output.
6. **Build** an evaluation harness before you need it: the metrics, the data, the baselines, the tests, the dashboards, and the one command that produces your headline number.
7. **Produce** a pilot result at reduced scale and **interpret** it honestly, including when it says your approach will not work.
8. **Clear** the ethics, legal, data and safety review for your project: lawful basis for any personal data, licences, consent where people are involved, dual-use and safety considerations.
9. **Write** continuously rather than at the end: a living document that becomes the thesis or capstone report.
10. **Assess yourself** against the shared THS rubric and act on a panel's feedback at the week 6 and week 13 reviews.

## The shared THS rubric

This is the rubric for **both** semesters. THS501 scores it on a pilot; [THS502](../THS502_thesis_or_capstone_ii/README.md) scores the same six dimensions on finished work. Keeping one rubric across both semesters is the point: you know in week 1 of THS501 exactly what you will be defending in week 15 of THS502, and the mid-point review tells you which dimension is weakest while you can still fix it.

| Dimension | 1 · Inadequate | 3 · Competent | 5 · Distinguished |
|---|---|---|---|
| **D1 Problem and contribution** | Topic, not a question; no statement of what is new or what is at stake | A clear question or product thesis; honest about what is new and what is borrowed | A problem others will care about, positioned exactly against prior work and real alternatives; the contribution is stated in one sentence and is true |
| **D2 Rigour of method or engineering** | Ad hoc; no controls, no tests, no architecture | Sound design with named controls, tuned baselines, tests at the right layers, recorded decisions | Design anticipates the objections; ablations isolate causes; architecture, failure handling and operations are deliberate and justified |
| **D3 Evidence and evaluation** | Anecdote, a demo, or one run | A harness that produces the headline number reproducibly; uncertainty reported; limitations named | Evaluation could falsify the claim; variance, cost and failure modes measured; the author found the weakness before the panel did |
| **D4 Execution and project management** | Drifted; no milestones; discovered blockers too late | Milestones mostly met; risks tracked; scope changed deliberately and recorded | Re-planned early on evidence; buffers used as designed; the hardest risk was attacked first |
| **D5 Communication** | Unreadable or unstructured; figures misleading; cannot answer questions | Clear structure, honest figures, a talk that lands, questions answered | A reader understands the contribution in two minutes; every figure earns its place; defence concedes what is weak and defends what is strong, with evidence |
| **D6 Reproducibility and release** | Nobody else could run or extend it | One documented command reproduces the headline result; licensed; documented | Archived with a DOI or released as maintained software; a stranger builds on it without asking you; documentation, datasheet or runbook included |

Both semesters report a score per dimension. **THS501 passes at 3 or above on D1, D3, D4 and D6, with no dimension below 2.** D2 and D5 may still be developing at the pilot stage. THS502 passes at 3 or above on all six, with at least two dimensions at 4 or above — [its page](../THS502_thesis_or_capstone_ii/README.md) states the rest.

## Chapters and lessons

### Chapter 1 · Choosing the route and the problem (weeks 1–3)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Research or industry | What each route demands, what each produces, and which one your next five years want; the honest version of "I'll decide later" | Write both versions of your project in one page each and choose |
| 1.2 Where good problems come from | A gap found in [RES502](../RES502_reading_reproducing_and_extending_papers/README.md)'s extension; a problem you met on co-op in [IND401](../IND401_industry_co_op_studio/README.md); an open issue nobody in your open-source project will take; a tool you keep wishing existed; your major's frontier seminar reading list; Hamming's question — what are the important problems in your field? | Generate twelve candidate problems from at least four of these sources |
| 1.3 Filtering | Importance, feasibility with your resources, access to data or users, what is at stake if you are right, and whether you will still care in month five | Score all twelve; shortlist three |
| 1.4 The "already done" check | Searching properly before you fall in love with an idea; prior art, existing products, existing papers; what to do when you find it has been done (narrow, extend, or compare) | For each of the three, find the closest existing work and state your difference |
| 1.5 Scope you can finish | A project sized for 240 hours across two semesters, by one person, with a 30% buffer; cutting ambition without cutting the contribution | Write the minimum, target and stretch version of your chosen project |
| 1.6 Recruiting your people | A mentor or advisor, a three-person review panel, and one peer who will read drafts; what to offer them and how to ask | Mentor and panel confirmed in writing by week 3 |

**Check your understanding:** What is the one sentence that states your contribution, and is it true yet? What is the closest existing work, and why is yours not that? What is the minimum version you would still be proud of?

### Chapter 2 · The proposal and its defence (weeks 3–6)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Proposal structure | Problem and why it matters; question or product thesis; prior work and your position in it; approach; evaluation plan with the metric and the baseline; risks and mitigations; milestones with dates; stop conditions; resources needed | Draft the proposal (8–12 pages) |
| 2.2 The evaluation plan is the hard part | Deciding *before* you build how you will know whether it worked; the number, the comparison, the data, the threshold; what result would make you abandon the approach | Write the evaluation plan first and have your mentor attack it |
| 2.3 Landscape review | Research route: a focused literature review using [RES501](../RES501_research_methods_and_scientific_writing/README.md)'s search protocol. Industry route: prior art, existing products, pricing, why the gap persists, and who the real users are | A 2,000–2,500 word review with a comparison table and a stated gap |
| 2.4 The defence | A 15-minute talk and 20 minutes of questions in front of your panel; answering "why is this interesting?", "how will you know?", "what if it fails?" and "why has nobody done it?" | The defence, week 6, recorded |
| 2.5 Acting on the panel | Taking the conditions attached to approval seriously; switching routes or problems now rather than later | A revised proposal addressing every condition, in writing, within one week |

**Check your understanding:** What result would make you abandon your approach, and have you written it down? Which of the panel's four questions was hardest, and what does that tell you? What condition did the panel attach, and how are you meeting it?

### Chapter 3 · Managing a 24-week solo project (weeks 2–14, continuous)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Milestones, not a schedule | Six to eight milestones across two semesters, each a demonstrable thing rather than a date; buffers at 30%; the cone of uncertainty | The milestone plan, with buffers marked as buffers |
| 3.2 The risk register | Listing what could kill the project (data access, compute, a method that does not work, a dependency that breaks, your own health, a clash with exams), with likelihood, impact, early-warning signal and mitigation; attacking the biggest risk first | A risk register of at least ten entries, reviewed fortnightly |
| 3.3 The pre-mortem | Imagining it is week 15 of THS502 and the project failed: writing the five most likely reasons, then mitigating them now (Klein's project premortem) | A pre-mortem document and the three actions it caused this month |
| 3.4 Working alone without drifting | A fixed weekly block, a visible kanban, a weekly written update to your mentor even when there is nothing to report, the two-week rule for being stuck | Fourteen weekly updates, delivered on time, kept as evidence |
| 3.5 Scope changes done properly | Changing scope on evidence, in writing, with your panel told; the difference between re-planning and quietly giving up | Any scope change recorded with the evidence and the date |
| 3.6 Shaping work | Fixed time, variable scope (as in Basecamp's "Shape Up"); appetite instead of estimate; deciding what to *not* do | Set an appetite for each milestone and hold it |

**Check your understanding:** What is the largest risk on your register, and what are you doing about it this week? What is your early-warning signal that the method will not work? Which milestone are you most likely to miss, and what would you cut?

### Chapter 4 · Mentorship, panels and feedback (weeks 1–15, continuous)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 What a good advisor does, and its substitute | Direction, taste, a reality check, and a network. A volunteer mentor — a maintainer, an author whose paper you reproduced, a working engineer two or three levels above you — can supply all four if you make it easy | A mentor confirmed, with an agreed cadence (fortnightly, 30 minutes) |
| 4.2 Running a useful meeting | An agenda sent in advance, three specific questions, a written summary afterwards, decisions recorded | Agendas and summaries for every meeting, kept as evidence |
| 4.3 Building a panel | Three readers with different angles: one who knows the domain, one who knows the method, one who knows nothing and will ask the obvious question | Panel confirmed by week 3 with each person's angle named |
| 4.4 Taking criticism | Separating "I disagree" from "I did not explain this"; thanking people for the objection that hurt; the feedback you must act on versus the feedback you may decline with reasons | A feedback log: every substantive criticism, your response, what changed |
| 4.5 Peer review inside the cohort | Reading two peers' proposals and giving the review you would want | Two written reviews delivered, and your own received |

**Check your understanding:** What does your mentor get out of this arrangement? Which criticism have you been quietly ignoring, and why? What question did the person who knows nothing about your field ask that you could not answer?

### Chapter 5 · Ethics, law, data and safety review (weeks 3–5)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Personal data | Lawful basis, purpose limitation, minimisation, retention and deletion under India's DPDP Act and the GDPR; what you must not collect; anonymisation and re-identification risk (see [PRO301](../PRO301_professional_practice_ethics_law_and_responsible/README.md)) | A data-handling plan: what you collect, why, where it lives, who can see it, when it is deleted |
| 5.2 People in your project | Informed consent, voluntary participation, what you promise and must then honour, ethics review and its self-learner equivalent (a written protocol reviewed by two independent people) | A consent form and protocol if your work involves users, participants or interviews |
| 5.3 Licences and provenance | Dataset licences, model licences and their use restrictions, scraped data and terms of service, code licence compatibility, attribution obligations (SPDX identifiers) | A licence audit of every dataset, model and dependency you will use |
| 5.4 Safety and dual use | Whether your work could be misused, what you will not build, what you will not publish; security work stays inside legal, authorised environments and never includes weaponised detail | A one-page safety statement, including what you have decided not to do |
| 5.5 Confidentiality | Working on a problem owned by an employer or client: what you may publish, what must be redacted, getting permission in writing before you start | Written permission, or a problem you own outright |

**Check your understanding:** What is your lawful basis for every piece of personal data you touch? Which licence in your stack restricts what you can publish? What have you decided not to build, and why?

### Chapter 6 · The walking skeleton (weeks 6–9)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Thinnest end to end | Cockburn's walking skeleton: a tiny implementation that performs a complete, real journey from input to measured output, with every layer present and nothing optimised | A skeleton that runs end to end on a toy input by week 8 |
| 6.2 Research-route skeleton | Data loading → preprocessing → model or method → evaluation → logged result, on the smallest possible data, with one baseline wired in from day one | The pipeline producing a (bad) number on 1% of the data, by one command |
| 6.3 Industry-route skeleton | One real user journey deployed: client → API → storage → response, on real infrastructure, behind authentication, with logs and one metric | The journey working in a deployed environment, used by one real person |
| 6.4 Hard parts first | Attacking the risky component early — the unproven method, the awkward data source, the integration nobody has done — rather than the comfortable one | The riskiest component spiked and reported on by week 9 |
| 6.5 Infrastructure that will not fight you | Version control, pinned environments, one-command setup, experiment tracking or deployment pipeline, cost caps, backups of data and results | `make setup` and `make run` work on a clean machine |

**Check your understanding:** Does your skeleton touch every layer, or only the easy ones? What was the riskiest component, and what did spiking it tell you? Could you reproduce today's result on a fresh machine tomorrow?

### Chapter 7 · The evaluation harness (weeks 8–11)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 The harness as a deliverable | One command that takes the current state of your work and produces the headline number, reproducibly, with its uncertainty | `make evaluate` produces your headline number and its interval |
| 7.2 Research-route harness | Datasets and splits fixed and checksummed; metrics implemented and unit-tested; at least one tuned baseline; seeds and variance measured; results logged to files you commit | Variance measured over at least ten runs; baseline reproduced |
| 7.3 Industry-route harness | Test pyramid (unit, integration, contract, end-to-end); load test; SLIs and an SLO; the user-facing metric that defines success; a cost model per user or per request | A green suite, a load test result, one SLO with its query, a cost model |
| 7.4 Guardrails and honesty checks | Leakage checks, a held-out set you do not look at, a guardrail metric that catches you winning the wrong way, a randomly sampled qualitative set | A leakage audit and a guardrail metric, both documented |
| 7.5 The threshold | Writing down, before the result, the number that counts as success and the number that triggers a change of plan | A written success threshold, dated, agreed with your mentor |

**Check your understanding:** Can someone else produce your headline number from your repository today? What is your guardrail metric, and what would it catch? What number, exactly, would make you change plan?

### Chapter 8 · The pilot result (weeks 10–13)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Reduced scale, real answer | Running the real thing on a fraction of the data, users or scope; what a reduced-scale result can and cannot tell you; stating that limit clearly | The pilot result with its scale and its limits written down |
| 8.2 Interpreting a weak pilot | Distinguishing "the approach is wrong" from "the implementation is wrong" from "the measurement is wrong" from "too early to tell", and knowing which experiment separates them | A diagnosis with the evidence for each possibility |
| 8.3 When the answer is no | Changing the question, changing the method, or reframing the project as a negative result worth reporting; why this is a normal outcome and not a failure | A written decision, with the panel informed |
| 8.4 Extrapolating responsibly | What the full-scale version will likely cost in time, compute and money; whether THS502 can actually deliver it | A THS502 resource plan with numbers |
| 8.5 Documenting the pilot | A 12–18 page THS501 report that is literally the first draft of the thesis or capstone report, not a separate document | The report, written in the final document's structure |

**Check your understanding:** What does your pilot license you to claim? If the pilot is weak, which of the four explanations do you believe, and what experiment would prove it? Can THS502 afford the full-scale version?

### Chapter 9 · Writing from week 4 (weeks 4–15, continuous)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 The living document | One document from week 4, in the final structure, that grows: introduction, background, method, evaluation, results, limitations. Never "write it at the end" | The living document, with weekly word counts |
| 9.2 Structure for both routes | Research: problem, background, method, experiments, results, limitations, conclusion. Industry: problem, users, prior art, design and architecture, implementation, evaluation, operations, limitations, what's next | The outline, agreed with your mentor in week 5 |
| 9.3 Decisions as you make them | Architecture decision records and research decision notes, written the week you decide, not reconstructed in month five | At least six decision records by week 14 |
| 9.4 Figures from scripts | Every figure generated by a committed script from committed raw data, from the very first figure | A figure script in place by week 10 |
| 9.5 Writing habits | A fixed writing block; drafting badly on purpose; Zobel's rules; cutting 25% in revision | 500 words a week minimum, logged |

**Check your understanding:** How many words of the final document exist today? Which decision from week 6 can you no longer remember the reason for — and what does that tell you about your decision records? Which figure would you show first?

### Chapter 10 · The mid-point review and the go/no-go (weeks 13–15)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Preparing the review | Presenting progress against the proposal honestly: what you planned, what happened, what changed and why | The 20-minute review talk |
| 10.2 The rubric self-assessment | Scoring yourself on all six dimensions of the shared rubric with the evidence for each score, before the panel does | Your self-assessment, submitted before the review |
| 10.3 The go/no-go decision | Three outcomes: proceed; proceed with a changed scope or question; restart with a new problem in THS502 week 1. What evidence supports each | The panel's decision, in writing, with conditions |
| 10.4 The THS502 plan | Milestones, risks, resources and a writing schedule for the second semester, built from what THS501 actually taught you | The THS502 plan, approved | 
| 10.5 Protecting the work | Backups in three places, a tagged release of the pilot, exported raw results, and a written note to yourself about where everything is | A tagged, backed-up release of everything |

**Check your understanding:** On which rubric dimension are you weakest, and what will raise it by one point? If the panel said "change the question", would you be able to? Is every artefact of this semester recoverable if your laptop dies tonight?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Twelve candidate problems from four sources | Route chosen; mentor search begins |
| 2 | 1, 3 | Lab 2 · Filtering and prior-art check on three | Shortlist of three with closest existing work |
| 3 | 1–2, 5 | Lab 3 · Milestone plan and risk register | **Problem chosen; mentor and panel confirmed** |
| 4 | 2, 5, 9 | Lab 4 · Landscape review; data and licence audit | Living document started; ethics/data plan v1 |
| 5 | 2, 5 | Lab 5 · Evaluation plan attacked by your mentor | Proposal draft; **ethics, data and licence review cleared** |
| 6 | 2 | Lab 6 · Pre-mortem | **P1 due: proposal defended** (15-min talk + questions) |
| 7 | 6 | Lab 7 · Repository, environment, one-command setup | Revised proposal addressing panel conditions |
| 8 | 6 | Lab 8 · Walking skeleton end to end | **Skeleton runs end to end** |
| 9 | 6 | Lab 9 · Spike the riskiest component | Risk spike report |
| 10 | 7 | Lab 10 · Metrics, baselines, variance, figure script | Baseline wired in and reproduced |
| 11 | 7 | Lab 11 · Leakage audit and guardrail metric | **P2 due: evaluation harness** |
| 12 | 8 | Lab 12 · Pilot run at reduced scale | Pilot result v1 |
| 13 | 8 | Lab 13 · Pilot diagnosis and extrapolation | Pilot result + THS502 resource plan |
| 14 | 8–9 | Lab 14 · Decision records and report assembly | **P3 due: THS501 report (12–18 pages)** |
| 15 | 10 | Mid-point review | **Rubric self-assessment; go/no-go decision; THS502 plan approved; tagged backup** |

## Working with AI in this course

- **Use AI for:** broadening your candidate-problem list before you filter it yourself; finding related work you then verify paper by paper; explaining an unfamiliar method; scaffolding the skeleton's boilerplate (data loaders, API routes, CI, plotting); writing tests from your own acceptance criteria; drafting runbooks and documentation from your notes; critiquing the clarity of your own prose; rehearsing the defence by asking it to play a hostile panel member.
- **Do without AI (drills):** choosing the problem; the evaluation plan and the success threshold; the risk register and the pre-mortem; the interpretation of your pilot result; your limitations section; and the defence itself. These are the five judgements this course exists to produce, and they are also the five things nobody can verify you can do except by watching you do them.
- **Verify AI output by:** opening every citation and confirming title, authors, year, venue and that it says what was claimed; running every line of generated code and reading the whole diff; confirming every new dependency exists and is the intended package; re-deriving every number; and never letting a generated sentence make a claim your evidence does not support.
- **Where AI still fails here:** it cannot tell you whether a problem is worth two semesters of your life, because that depends on a field's unspoken priorities and on what you want. It will design an evaluation that looks rigorous and measures the wrong thing, because it does not know what your users or reviewers actually care about. It fabricates citations — plausible titles on real authors — which is fatal in a thesis bibliography. It will write a confident narrative explaining your pilot result when the honest answer is "too early to tell", and a fluent explanation is the enemy of a diagnosis. And in week 15 you will be in a room with three people asking "how do you know?", which is a test of what is in your head. Keep a log of every fabricated citation and every plausible-but-wrong explanation you catch; it belongs in the report's appendix and it is a genuinely interesting finding.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| P1 · Proposal and its defence (week 6) | 25% |
| Landscape review and ethics/data/licence clearance | 10% |
| P2 · Walking skeleton and evaluation harness (week 11) | 25% |
| P3 · THS501 report and pilot result (week 14) | 20% |
| Project management: weekly updates, risk register, decision records | 10% |
| Mid-point review and rubric self-assessment (week 15) | 10% |

**Mastery gate.** You pass THS501, and proceed to [THS502](../THS502_thesis_or_capstone_ii/README.md), when you can show all five:

1. **An approved proposal.** A defended proposal (8–12 pages) with the question or product thesis in one sentence, a landscape review naming the closest existing work and your difference from it, an evaluation plan with a metric, a baseline and a written success threshold, a risk register of at least ten entries, milestones with buffers, and stop conditions — approved by a panel of three, with every condition they attached addressed in writing.
2. **Clearance to do the work.** A data-handling plan with a lawful basis for any personal data, consent and protocol documents where people are involved, a licence audit of every dataset, model and dependency, a one-page safety statement including what you have decided not to build, and written permission where the problem belongs to an employer or client.
3. **A walking skeleton.** The thinnest end-to-end version, working: for the research route, one command that goes from raw data to a logged metric with a baseline wired in; for the industry route, one real user journey deployed on real infrastructure behind authentication with logs and a metric. `make setup` and `make run` work on a clean machine, and the riskiest component has been spiked and reported on.
4. **A harness that can falsify you.** One command produces your headline number with its uncertainty, over at least ten runs where variance applies; a tuned baseline is reproduced; a leakage audit and a guardrail metric are documented; and the success threshold was written and dated *before* the pilot.
5. **A pilot and an honest reading of it.** A result at reduced scale with its limits stated, a diagnosis distinguishing approach, implementation, measurement and too-early-to-tell with the evidence for each, a resource plan with numbers for the full-scale version, and a 12–18 page report written in the final document's structure containing at least six decision records and every figure generated by a committed script.

Scored on the shared rubric: **3 or above on D1, D3, D4 and D6, with no dimension below 2.** A weak pilot does not fail the gate — a project that cannot measure itself, cannot say what would change its mind, or has no honest reading of its own evidence does.

## Industry reality

The two-semester project is the artefact people ask about. In research hiring and graduate admissions it is the thing a letter-writer can speak to concretely and the thing an interviewer will drill for twenty minutes. In engineering hiring it is the only item on a junior resume that demonstrates sustained ownership of something nobody specified. In founder terms it is a pre-seed prototype with evidence. The practices it teaches are the practices real teams use for anything large: a written proposal and a review before committing engineers (every serious organisation has some version of a design doc with a review); a walking skeleton before optimisation (Cockburn's term, now standard); an evaluation harness before tuning (every ML team that has been burned once); a risk register and a pre-mortem (standard project practice, and Klein's premortem technique is used widely); milestones with buffers and fixed-time-variable-scope shaping (as Basecamp's "Shape Up" describes); and decision records written when the decision is made. The release side is equally institutional: ACM's artifact badging, the Journal of Open Source Software for research software, arXiv and workshop tracks for preprints, and Zenodo DOIs for citable archives.

**Interview questions from this course**

1. *Tell me about your thesis or capstone in two minutes.* Strong answer: the problem and why it matters, the one-sentence contribution, the evidence, the limitation you would name before anyone asks, and what you would do next — no jargon until the listener asks for it.
2. *How did you decide what to work on?* Strong answer: where the problem came from, the candidates you rejected and why, the prior-art check, the feasibility budget, and the stop condition you wrote down at the start.
3. *How did you know it was working?* Strong answer: the harness, the baseline and how it was tuned, the threshold written before the result, the variance measured, the guardrail metric, and the leakage check — and what the number would have had to be for you to change course.
4. *What went wrong, and when did you find out?* Strong answer: a specific failure, the early-warning signal that caught it (or did not), the re-plan with its date and evidence, and the scope you cut deliberately rather than silently.
5. *What would you do with six more months and a budget?* Strong answer: the next experiment or the next users, with numbers attached — and the acknowledgement of what your current evidence does not yet support.

## Resources (free first)

- **Project craft:** Alistair Cockburn on the walking skeleton, in *Crystal Clear* (2004) and on his site — https://alistaircockburn.com/ ; Ryan Singer, *Shape Up* (free online) — https://basecamp.com/shapeup ; Gary Klein, "Performing a Project Premortem", *Harvard Business Review*, September 2007
- **Research craft:** Richard Hamming, "You and Your Research" (Bell Labs, 1986) — https://www.cs.virginia.edu/~robins/YouAndYourResearch.html ; the method and statistics material in [RES501](../RES501_research_methods_and_scientific_writing/README.md) ; Justin Zobel, *Writing for Computer Science* (3rd edition, Springer, 2014) ; Umberto Eco, *How to Write a Thesis* (MIT Press, 2015 English translation)
- **Engineering craft:** *Software Engineering at Google* (free) — https://abseil.io/resources/swe-book ; *Site Reliability Engineering* (free) — https://sre.google/sre-book/table-of-contents/ ; AWS Builders' Library — https://aws.amazon.com/builders-library/ ; Michael Nygard, "Documenting Architecture Decisions" — https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions ; Diátaxis — https://diataxis.fr/
- **Reproducibility and release:** ACM Artifact Review and Badging — https://www.acm.org/publications/policies/artifact-review-and-badging-current ; Zenodo — https://zenodo.org/ ; Citation File Format — https://citation-file-format.github.io/ ; Choose a License — https://choosealicense.com/ ; SPDX licence list — https://spdx.org/licenses/ ; Semantic Versioning — https://semver.org/
- **Accessibility and compliance for the industry route:** WCAG 2.2 — https://www.w3.org/TR/WCAG22/ ; OWASP Application Security Verification Standard — https://owasp.org/www-project-application-security-verification-standard/ ; the legal and privacy material in [PRO301](../PRO301_professional_practice_ethics_law_and_responsible/README.md)
- **Problem sources:** [RES502](../RES502_reading_reproducing_and_extending_papers/README.md)'s extension experiment ; your [IND401](../IND401_industry_co_op_studio/README.md) capstone shortlist ; your major's frontier seminar ; [05_industry_projects](../../06_career_and_market_readiness/05_industry_projects/README.md) (acceptable as a *starting point* only if your capstone clearly goes beyond it — new users, new scale, or a new question) ; arXiv — https://arxiv.org/ ; OpenReview — https://openreview.net/
- **Paid, optional:** none required.

## Sources

- Brynjolfsson, Chandar and Chen, "Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence" (Stanford Digital Economy Lab, Nov 2025) — https://digitaleconomy.stanford.edu/app/uploads/2025/12/CanariesintheCoalMine_Nov25.pdf (checked 2026-10)
- Alistair Cockburn, *Crystal Clear: A Human-Powered Methodology for Small Teams* (Addison-Wesley, 2004), origin of the "walking skeleton" (cited by title) (checked 2026-10)
- Gary Klein, "Performing a Project Premortem", *Harvard Business Review*, September 2007 (cited by title) (checked 2026-10)
- Ryan Singer, *Shape Up: Stop Running in Circles and Ship Work that Matters* (Basecamp, free online) — https://basecamp.com/shapeup (checked 2026-10)
- Richard Hamming, "You and Your Research" (transcribed Bell Communications Research Colloquium talk, 7 March 1986) — https://www.cs.virginia.edu/~robins/YouAndYourResearch.html (checked 2026-10)
- Beyer, Jones, Petoff and Murphy (eds.), *Site Reliability Engineering*, O'Reilly 2016 (SLOs, error budgets) — https://sre.google/sre-book/table-of-contents/ (checked 2026-10)
- ACM, "Artifact Review and Badging — Current" — https://www.acm.org/publications/policies/artifact-review-and-badging-current (checked 2026-10)
- W3C, "Web Content Accessibility Guidelines (WCAG) 2.2" (W3C Recommendation, 5 October 2023) — https://www.w3.org/TR/WCAG22/ (checked 2026-10)
- NeurIPS blog, "MLRC 2026: Reproducibility as an Official Track at NeurIPS" (4 May 2026) — https://blog.neurips.cc/2026/05/04/mlrc-2026-reproducibility-as-an-official-track-at-neurips/ (checked 2026-10)
- Michael Nygard, "Documenting Architecture Decisions" (15 Nov 2011) — https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions (checked 2026-10)

_Last reviewed: 2026-10_
