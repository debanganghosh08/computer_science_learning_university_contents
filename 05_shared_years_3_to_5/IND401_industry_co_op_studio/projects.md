# IND401 · Labs and projects

Everything in this course is assessed against evidence from a real engagement: commit and pull-request links, dashboards, incident channels, mentor confirmations, client sign-offs. Where your employer or client will not let you share an artefact, submit a redacted version plus a mentor's written confirmation that the original exists and matches your description. Never submit production data, credentials, customer names or anything covered by an NDA — see [PRO301](../PRO301_professional_practice_ethics_law_and_responsible/README.md) for how to redact properly.

Your **logbook** is the backbone. Keep it daily: date, what you worked on, decisions and the reason, numbers you measured, people you asked, what you got wrong. Every lab and project below draws on it.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Onboarding audit | Get the system building, tested and deployable on your machine and note every undocumented step | A timed onboarding log (step, minutes, what was missing) plus the documentation pull request you opened to fix the worst gap | 4 h |
| 2 · Trace one request | Follow one real user request or job through every layer with a debugger, logs and traces | An annotated call path with file and line references, and a one-page architecture map corrected by your mentor | 4 h |
| 3 · Risk-per-change notes | Classify every change you ship by blast radius (config, read, write, schema, money, auth) and reversibility | The running table for all your changes, with the risk line you wrote *before* each merge | 2 h |
| 4 · Flagged rollout | Ship one change behind a feature flag, ramp it in stages, watch a metric, then remove the flag | The flag configuration, the ramp timeline, the metric before/during/after, and the commit that deleted the flag | 4 h |
| 5 · Observability walkthrough | Answer the four questions (up, fast, correct, costing) for one service you work on | Screenshots or queries for each question, and a list of what you could not answer and why | 3 h |
| 6 · SLO proposal and alert audit | Propose one SLO with a measurable indicator; audit existing alerts for noise | The SLO document with its query, plus an alert table showing fire counts, actions taken and your delete/retune recommendations with evidence | 4 h |
| 7 · On-call shadowing | Shadow at least two handovers; read every runbook covering your service and test two of them | Notes from both handovers, a list of runbook defects you found, and the runbook fixes you submitted | 3 h |
| 8 · Game day | With your mentor, break one dependency in staging and follow the runbook as written | The scenario, the timeline, where the runbook failed, and the changes you made afterwards | 4 h |
| 9 · Postmortem | Write and present a blameless postmortem for a real incident, escaped bug or near miss | The postmortem (impact, minute-by-minute timeline, three or more contributing factors, owned action items) and the recording or minutes of the review | 5 h |
| 10 · Agent policy and threat model | Establish what AI tooling you may use on this codebase, then threat-model your set-up | The policy summary confirmed by your mentor, a threat model of what your agent can read/write/execute, one mitigation applied, and your "what the agent got wrong" page | 4 h |
| 11 · Decision document | Write a one-page decision document that causes a real decision | The document (context, options, trade-offs, recommendation, the ask) and what was decided | 3 h |
| 12 · Impact measurement | Capture a baseline, make a change, measure again, and report honestly | The queries, the before/after numbers, and a paragraph on confounds and attribution limits | 4 h |

## Projects

### P1 · Onboarded and shipping (L2, ~8 hours, due week 5)

**Real-world inspiration.** Teams judge a new engineer in the first fortnight, and the thing they judge is not cleverness — it is whether you got yourself productive without consuming a senior engineer's whole week. Every onboarding guide from a company that publishes one (Google's engineering practices, CNCF project contributor guides, the onboarding docs of any mature open-source project) is written because the same twenty questions come up every time.

**What to build.** A complete onboarding record for your engagement plus your first shipped change. The record contains: a timed onboarding log, a corrected architecture map, a traced request path, a written summary of the team's house rules (branching, review, testing, release, AI policy, data handling), and the documentation improvement you contributed back.

**Acceptance criteria**
- The system builds, its test suite runs, and you can deploy to a non-production environment from your own machine — or, where that is impossible by policy, the policy is documented and the alternative path is shown.
- One user-facing request or job is traced through every layer, with file and line references, verified by your mentor as correct.
- At least one change is merged **and deployed** within the first 14 days, reviewed and approved by someone who is not a peer student.
- The house-rules summary is confirmed in writing by your mentor, and names the organisation's AI-tool policy explicitly.
- At least one documentation gap you hit is fixed by a merged contribution.
- Five logged questions show what you tried before asking.

**Stretch goals.** Automate the slowest onboarding step for the next person; add a `make bootstrap` or devcontainer that takes a new engineer from clone to green tests in one command.

**What it proves to an employer.** You make yourself useful in week one instead of week five, and you leave the place easier to join than you found it.

### P2 · A production change set, shipped and operated (L3, ~45 hours, due week 12)

**Real-world inspiration.** The work that gets juniors promoted is rarely a new service. It is a sequence of changes to something that already exists and already matters: a slow endpoint, a flaky job, a confusing flow, a cost that keeps rising. Progressive delivery, SLOs and error budgets are the standard tools for doing this safely; Google's SRE books and the DORA research programme describe the versions most teams run.

**What to build.** A coherent body of production work — not a demo. Pick a thread with a measurable outcome (for example: cut p95 latency on one endpoint, eliminate a recurring class of support ticket, make a batch job restartable, reduce the cost of one pipeline, close an accessibility or security gap). Ship it as a series of reviewed changes, operate the result, and prove the outcome with the organisation's own data.

**Acceptance criteria**
- At least five merged changes deployed to production (or to users, for a client or open-source engagement), median pull-request size under 400 changed lines.
- At least one change touches a write path, a schema or money, and ships with: a written risk note before merge, a flag or staged rollout, a metric watched during the ramp, and a rollback plan rehearsed in a non-production environment.
- One irreversible action in your thread (an email sent, a row deleted, a charge made) is identified and handled with a compensating action rather than a rollback, and that design is written down.
- A baseline exists from *before* your first change; the final measurement uses the same query, and the write-up names every confound you know of.
- One SLO you proposed is documented with its measurement query, and either adopted or formally declined with a recorded reason.
- One dashboard answers the four questions for the thing you changed, and one alert is deleted or retuned on evidence.
- Every pull request has an approving review from an engineer in the organisation, and your review log shows at least 15 reviews you gave to others over the term.
- The change set is described in a demo of five minutes or less that a non-engineer stakeholder understands.

**Stretch goals.** Turn one recurring manual task in your thread into automation and measure the toil removed; add a load test that guards your improvement in CI; write the runbook for the failure mode you are now the expert on.

**What it proves to an employer.** You can be trusted with the write path. You change a running system on purpose, with a measurement, a safety net and a plan for the day it goes wrong — which is the whole difference between a contributor and a liability.

### P3 · Impact brief, handover and the capstone shortlist (L3, portfolio-grade, ~20 hours, due week 14)

**Real-world inspiration.** Two documents determine what your 14 weeks were worth to you: the one that tells the organisation how to keep your work alive, and the one that tells future employers what you did. Engineers who write neither have to re-earn their credibility from scratch at the next interview.

**What to build.** Three things, delivered together.

1. **An impact brief** (one page, plus an appendix of queries): context, what you did, three measured outcomes, the trade-offs you accepted, what you would do next. Reviewed by your mentor for factual accuracy before submission.
2. **A handover pack**: runbooks for anything you now own, architecture and decision notes, the honest list of rough edges, triaged follow-up issues in the team's tracker, and a minuted handover session with a named accepting owner.
3. **A capstone shortlist**: three problems you met during the engagement that could become a [THS501](../THS501_thesis_or_capstone_i/README.md)–[THS502](../THS502_thesis_or_capstone_ii/README.md) thesis or capstone, each with the question, why it is unsolved here, what data or access exists, and what the first two weeks of work would be.

**Acceptance criteria**
- Every number in the impact brief is reproducible from a query or script you include, and your mentor has confirmed in writing that the brief does not overstate your role.
- A teammate who did not do the work follows one of your runbooks start to finish and succeeds, and you record where they hesitated.
- The handover session has a named owner who accepted the work, in writing.
- At least three follow-up issues are filed with enough context for a stranger to start, including the ones that reveal your own unfinished work.
- A written sign-off or reference from your mentor, maintainer or client, obtained before the final week, stating hours, scope and quality.
- Three STAR-shaped interview stories are written from the engagement and rehearsed with a peer who is instructed to challenge every number; you record which claim was weakest and strengthen it.
- The capstone shortlist is specific enough that a [THS501](../THS501_thesis_or_capstone_i/README.md) advisor could say yes or no to each item.
- Your portfolio and resume ([06_portfolio_resume_github](../../06_career_and_market_readiness/06_portfolio_resume_github/README.md)) are updated with the engagement, within whatever confidentiality limits apply.

**Stretch goals.** Publish a public write-up of one piece of the work (with permission), with real numbers and a reproducible benchmark; present it at a meetup, a maintainers' call or an internal brown-bag.

**What it proves to an employer.** You finish. You leave systems maintainable by other people, you can state your own contribution precisely without inflating it, and you walk out of an engagement with the next question already identified.

## Feeds into

- [CAR401 Career Lab II](../CAR401_career_lab_ii_interviews_system_design_and_ai/README.md): P2 and P3 supply the production stories, the system-design experience and the measured numbers that the interview loops interrogate.
- [THS501 Thesis or Capstone I](../THS501_thesis_or_capstone_i/README.md): the capstone shortlist in P3 is the normal starting point for the week-6 proposal, and a problem that already matters to a real organisation is the strongest kind.
- [THS502 Thesis or Capstone II](../THS502_thesis_or_capstone_ii/README.md): the operational discipline here (SLOs, rollout, runbooks, postmortems) is what makes a capstone deployment credible rather than a demo.
- [LCH502 Career Launch and Founder Studio](../LCH502_career_launch_and_founder_studio/README.md): your mentor's sign-off and reference feed the job track; a client engagement that keeps paying is a legitimate start to the founder track.
- [RES501](../RES501_research_methods_and_scientific_writing/README.md) and [RES502](../RES502_reading_reproducing_and_extending_papers/README.md): the before/after measurement discipline in Lab 12 is the same experimental thinking, applied to a live system instead of a benchmark.

_Last reviewed: 2026-10_
