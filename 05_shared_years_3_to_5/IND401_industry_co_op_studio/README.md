# IND401 · Industry Co-op Studio

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 7 | 4 (≈ 120 hours) | L3 → L4 | [CS205](../../02_year_2_core_computer_science/semester_3/CS205_software_engineering_i_design_testing/README.md) | [CAR401](../CAR401_career_lab_ii_interviews_system_design_and_ai/README.md), [THS501](../THS501_thesis_or_capstone_i/README.md), [LCH502](../LCH502_career_launch_and_founder_studio/README.md) |

This is the course where the syllabus stops and somebody else's deadline starts. For 14 weeks you work inside a real engineering organisation on code that real people depend on, under a mentor who did not choose you as a student and will not grade you kindly. The "studio" is the structure around that work: a weekly cadence, a logbook, two demo days, an on-call shift, a postmortem and a sign-off.

You do not need an employer to take this course. There are three routes and all three carry the same gate:

- **Route A · Placement.** A paid internship, co-op, apprenticeship or part-time engineering job, 14 weeks at 18–20 hours a week or 7 weeks full time.
- **Route B · Open-source team.** You join a maintained open-source project as a recurring contributor with a named mentor, ideally through a funded programme (Google Summer of Code, LFX Mentorship, Outreachy) but a maintainer who agrees to a weekly 30-minute call is enough. Digital public goods (DIGIT, OpenMRS, Bahmni) and CNCF projects run issue triage, releases and on-call rotations you can genuinely join.
- **Route C · Paid client engagement.** Two or three real paying clients — a local business, an NGO, a research lab, a startup that needs a feature — with a written scope, a contract, invoices and a sign-off. Minimum: one engagement that goes to production and is used by someone who is not you.

Route B and C are not consolation prizes. They are harder in one way (you have to find the work and define it yourself) and easier in another (nobody can put you on a toy ticket for three months).

## Why this course matters now

The entry-level market is where AI tools bite hardest, and the thing they do not substitute for is the judgement you only build by working on a system that is already running. Brynjolfsson, Chandar and Chen's November 2025 analysis of US payroll data found employment of software developers aged 22–25 roughly 20% below its late-2022 peak while employment of older developers kept growing; their reading is that AI substitutes most for codified, textbook knowledge and least for tacit knowledge built by doing the job. Google's 2025 DORA report, surveying technology professionals, found 90% using AI at work and higher adoption going with higher delivery throughput but *lower* delivery stability — meaning the scarce skill is no longer producing changes but absorbing them safely. That skill is operational: deployment, flags, rollbacks, alerts, on-call, incident response, stakeholder communication. None of it fits in a lab exercise, because a lab exercise has no users to wake up at 03:00 and no product manager whose quarter depends on you. This course is the only place in the degree where you work with those constraints on, and the evidence it produces — shipped changes, an on-call log, a postmortem, a client sign-off, a reference — is the evidence that interviewers in [CAR401](../CAR401_career_lab_ii_interviews_system_design_and_ai/README.md) will dig into hardest.

## Learning outcomes

By the end you can:

1. **Secure** an engineering engagement (placement, mentored open-source role or paid client project) with a written scope, a mentor and a success definition agreed in writing.
2. **Onboard** into an unfamiliar production system in under two weeks: build it, run its tests, trace one user request end to end, and ship a reviewed change.
3. **Work** a professional cadence — planning, standups, small pull requests, code review given and received, demos — and keep a logbook that supports every claim you later make about the work.
4. **Ship** changes to production safely using feature flags, staged rollout, metrics and a rehearsed rollback, and **explain** the risk of each change before you merge it.
5. **Operate** what you ship: read dashboards and logs, define or refine an SLO, cut alert noise, and take a supervised on-call shift.
6. **Respond** to an incident with a declared severity, an incident commander, a timeline, mitigation before diagnosis, and a blameless postmortem whose action items are assigned and closed.
7. **Communicate** with non-engineers: written status updates, an estimate stated as a range, escalation before a deadline is missed, and a recorded decision.
8. **Use** AI coding agents inside somebody else's repository within their policy, their licence constraints and their review bar, and **justify** every line you put your name on.
9. **Measure and present** your own impact in terms the organisation uses (latency, cost, error rate, tickets closed, revenue protected), with the data to back it.
10. **Hand over** work so the team keeps it running without you: documentation, runbooks, open follow-ups, and a sign-off from your mentor.

## Chapters and lessons

### Chapter 1 · Securing the engagement (weeks −4 to 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Choosing a route | Placement, mentored open source, or paid clients; what each proves and what each costs you in time | Write a one-page plan for your primary and fallback route with dates |
| 1.2 Finding placements | Where openings actually appear (company careers pages, startup job boards, university placement cells, alumni, maintainers' calls); applying against a target list rather than a volume blast | A list of 30 targets with the specific team and why you fit, plus 10 applications sent |
| 1.3 Mentored open source as a placement | Funded programmes (GSoC, LFX Mentorship, Outreachy, GirlScript Summer of Code) and unfunded equivalents; how to ask a maintainer for a recurring role, not a one-off patch | A proposal or role request sent to a project where you already have a merged PR |
| 1.4 Paid client engagements | Finding first clients (local businesses, NGOs, research labs, your own network); scoping a deliverable, not an hourly promise; written scope, milestones, acceptance, invoices — see [freelancing and consulting](../../06_career_and_market_readiness/08_solo_founder_and_freelance/freelancing_and_consulting.md) | A one-page scope document and a simple contract for one engagement |
| 1.5 The engagement contract | Whatever the route: hours, deliverables, mentor, review cadence, what "done" means, confidentiality, who owns the code, and your right to describe the work publicly | A signed or email-confirmed agreement covering all seven points |

**Check your understanding:** What is the difference between a scope your client agreed to and an expectation they are carrying? Why does asking a maintainer for a recurring role work better than asking for "a good first issue"? What, exactly, will you be allowed to show a future interviewer, and who confirmed that?

### Chapter 2 · Onboarding in two weeks (weeks 1–2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Day-one checklist | Access, environment, the build, the test suite green, the deploy pipeline, the dashboards, the on-call rota, the glossary of internal names | Everything green and a note of every step that was undocumented |
| 2.2 Reading a production system | Entry points, service boundaries, the data model, the queues, the external dependencies; `ARCHITECTURE.md`-style maps; tracing one real request through every layer | A one-page architecture map you show your mentor and correct |
| 2.3 Learning the team's rules | Branching model, review expectations, test requirements, release process, definition of done, AI-tool policy, security and data-handling rules | A written summary of the house rules, confirmed by your mentor |
| 2.4 The first change | Picking a small, genuinely useful first ticket; shipping it through the real pipeline; measuring how long each step took | A merged, deployed change in week 1 or 2, with the elapsed time per stage |
| 2.5 Asking well | The 30-minute rule; a question that contains what you tried, what you expected, what happened; writing down answers so the next person does not ask again | Five logged questions and the documentation you improved from the answers |

**Check your understanding:** Why does fixing the onboarding documentation count as real work? What does tracing one request teach you that reading the architecture diagram does not? Your first ticket took four days of calendar time and two hours of coding: where did the rest go, and is that a problem?

### Chapter 3 · The studio rhythm (weeks 2–14, continuous)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Planning and commitment | Sprint or Kanban flow, work-in-progress limits, breaking a ticket into reviewable pieces, saying what you will finish this week | A weekly commitment and, on Friday, the honest variance |
| 3.2 Standups and written updates | Status that is useful to others: what changed, what is blocked, what decision you need, by when | Daily or thrice-weekly written updates in the team's channel |
| 3.3 Review, both directions | Small PRs with context in the description; replying to review within one working day; reviewing others' code in a codebase you are new to | At least 15 reviews given over the term, logged |
| 3.4 The logbook | A dated engineering journal: what you did, decisions and why, numbers measured, people consulted, what you got wrong | The logbook, kept daily, as the evidence base for every assessment in this course |
| 3.5 Demo days | Showing working software to people who did not watch you build it; the 5-minute structure (problem, before, after, numbers, what's next) | Two demos: mid-term (week 7) and final (week 14) |

**Check your understanding:** Why is a written update better than a verbal standup for a part-time co-op? What makes a pull-request description worth more than the diff? What does your logbook contain that your commit history never will?

### Chapter 4 · Shipping to production safely (weeks 3–7)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Risk per change | Classifying a change by blast radius: config, read path, write path, schema, money, auth; reversible vs irreversible | A risk note on every change you ship, in one line |
| 4.2 Progressive delivery | Feature flags, dark launches, percentage rollouts, canary analysis, kill switches, and why a flag is also debt | Ship one change behind a flag, ramp it, then remove the flag |
| 4.3 Database changes | Expand–migrate–contract, backfills in batches, dual writes, online schema change tools, forward-only migrations | Plan and execute (or shadow) one schema change with a written rollback |
| 4.4 Rollback as a first-class plan | Rehearsing the undo before shipping the do; what cannot be rolled back (sent emails, charged cards, deleted rows) and how you compensate instead | A rollback plan for your highest-risk change, tested in staging |
| 4.5 Change review and approval | Who needs to know, change freezes, release windows, the audit trail; CAB-style approval in regulated teams | Write the change record for one release |

**Check your understanding:** Which of your changes this term could not have been rolled back, and what did you do instead? Why is a long-lived feature flag dangerous? What makes a schema migration safe to deploy while the old code is still running?

### Chapter 5 · Operating what you ship (weeks 5–10)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 The four questions | Is it up, is it fast, is it correct, what is it costing? Metrics, logs, traces and the difference between them | Find or build one dashboard that answers all four for your service |
| 5.2 SLIs, SLOs and error budgets | Choosing an indicator users feel, setting a target you can defend, spending the error budget deliberately (Google SRE, chapters on SLOs) | Propose one SLO for a service you touched, with the measurement query |
| 5.3 Alerts that deserve to wake someone | Symptom-based alerting, paging on SLO burn rate, ticket vs page, deleting alerts that nobody has acted on | Audit your team's alerts; propose deletions or threshold changes with data |
| 5.4 Cost and capacity | Unit economics of your feature (cost per request, per user, per GB), load testing, headroom, the cheapest 20% saving available | A costed estimate for your feature and one saving you implemented or proposed |
| 5.5 Toil | Naming the manual work you repeat; automating one piece of it; the limits of automation when the process is wrong | One task you did three times, now scripted or eliminated |

**Check your understanding:** Why is 99.9% availability a product decision, not an engineering one? Your dashboard looks healthy and a user says the app is broken: what is your dashboard missing? Which alert in your team is pure noise, and what evidence proves it?

### Chapter 6 · On-call, incidents and postmortems (weeks 7–12)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Shadowing on-call | Rotation design, handover, escalation paths, the runbook, the severity scale; being the person who notices | Shadow at least two handovers and read every runbook for your service |
| 6.2 Incident response roles | Incident commander, communications lead, operations lead; one channel, one timeline; mitigate first, diagnose second (PagerDuty's open incident-response documentation) | Take the scribe role in one real or simulated incident |
| 6.3 Your own on-call shift | A supervised shift with a named backup; what you may and may not do alone; the handover note you leave | One shift of at least 8 hours (or a full simulated game-day if policy forbids a real shift) |
| 6.4 Blameless postmortems | Timeline, impact in user terms, contributing factors instead of a single root cause, counterfactuals banned, action items with owners and dates (Google SRE, "Postmortem Culture") | Write one postmortem for a real incident, bug escape or near miss and present it |
| 6.5 Game days and chaos drills | Deliberately breaking a dependency in staging; testing the runbook, not the engineer; what a drill reveals that a review does not | Run one game day with your mentor: kill a dependency and follow the runbook |

**Check your understanding:** Why does an incident commander who is also debugging make the incident longer? Why is "the engineer should have been more careful" never a finished contributing factor? What did your game day find that nobody predicted?

### Chapter 7 · Working with people who are not engineers (weeks 4–13)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Stakeholders and their stakes | Product, design, support, sales, finance, legal, operations: what each one is measured on and what they need from you | Map your engagement's stakeholders and what each needs from your work |
| 7.2 Estimates and escalation | Ranges, not points; re-forecasting from data; escalating the moment the range stops containing the deadline | Give one estimate as a range; escalate one slip at least a week early |
| 7.3 Writing for decisions | A one-page decision document: context, options, trade-offs, recommendation, what you need from the reader | One decision document that got a real decision made |
| 7.4 Support, bugs and user empathy | Reading real support tickets; reproducing a user's problem from a vague report; closing the loop with the reporter | Take two support escalations end to end |
| 7.5 Feedback and your mentor | Asking for specific feedback, hearing it without arguing, acting on it visibly; the mid-term review | Mid-term feedback conversation, written up with the three things you will change |

**Check your understanding:** Why does a point estimate cost your manager more than a wide range? What does a support ticket tell you that the bug tracker does not? What was the most uncomfortable piece of feedback you received, and what changed because of it?

### Chapter 8 · Agents in somebody else's repository (weeks 3–13)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Policy first | Finding the organisation's rules on AI tools, data and code provenance before you install anything; open-source projects' AI-contribution policies; client confidentiality and what may not be pasted into any tool | A written summary of the policy that applies to you, confirmed by your mentor |
| 8.2 Context engineering on a big repo | `AGENTS.md`/`CLAUDE.md` files, scoping an agent to one package, giving it the test command, protecting test files; what breaks at 500,000 lines | Set up agent context for one subsystem; compare results with and without it |
| 8.3 Reviewing your own agent output | Reading the whole diff; checking every new dependency exists and is the intended package; insecure defaults; duplicated logic the agent did not know existed | A review checklist you actually used, plus what it caught |
| 8.4 Prompt injection and secret hygiene | Untrusted content reaching an agent (issues, tickets, logs, scraped pages); least-privilege tool access; never giving an agent production credentials | A short threat model of your agent set-up, with one mitigation applied |
| 8.5 Honest attribution | Disclosing AI assistance where the project or client requires it; never claiming machine output as unaided work; licence provenance | Your disclosure practice, written down, and your mentor's agreement to it |

**Check your understanding:** What is the first thing you must find out before using an agent on client code? What can an agent not know about a large codebase that a two-year teammate does? Who is accountable for a defect in agent-written code you merged?

### Chapter 9 · Measuring and presenting your impact (weeks 10–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Outcome, not activity | Translating "I closed 23 tickets" into latency, error rate, cost, revenue protected, hours of toil removed, users unblocked | Pick three outcomes you can measure with the team's own data |
| 9.2 Before and after | Getting a baseline *before* you change anything; attribution honesty when several things changed at once | A before/after measurement for at least one change, with the query shown |
| 9.3 The impact brief | One page: context, what you did, the numbers, the trade-offs, what you would do next | The brief, reviewed by your mentor for accuracy |
| 9.4 The interview story | Turning one piece of work into a STAR-shaped story with real numbers you can defend under questioning (feeds [CAR401](../CAR401_career_lab_ii_interviews_system_design_and_ai/README.md)) | Three stories written and rehearsed with a peer who tries to poke holes |
| 9.5 Asking for the reference | What a useful reference says; making it easy for your mentor to write one; LinkedIn recommendations and their limits | A written reference or sign-off, obtained before your last week |

**Check your understanding:** Your p99 latency fell 40% the week you shipped a cache — and the week a traffic spike ended. How do you report that honestly? What claim in your impact brief would collapse under an interviewer's third follow-up question? Why ask for the reference in week 12 rather than week 15?

### Chapter 10 · Handover and closing out (weeks 13–15)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Documentation that survives you | Runbooks, architecture notes, decision records, "why this is weird" comments; the Diátaxis split between tutorial, how-to, reference and explanation | Documentation for everything you own, tested by a teammate following it |
| 10.2 Open loops | Filing the follow-ups you did not get to, with enough context for a stranger; labelling the known rough edges honestly | A triaged list of follow-up issues in the team's tracker |
| 10.3 The handover session | Walking a named owner through your work; transferring access and on-call knowledge | A recorded or minuted handover with an accepting owner |
| 10.4 The exit review | Mentor sign-off against your week-1 success definition; what you learned; what the organisation should change | Signed sign-off plus a short, constructive note to the team |
| 10.5 What this means for Year 5 | Which problem from this engagement is worth a thesis or capstone; what you now know you want to do next | A one-page shortlist of capstone problems, carried into [THS501](../THS501_thesis_or_capstone_i/README.md) |

**Check your understanding:** What is the test of good handover documentation? Which of your open follow-ups would a new engineer be unable to pick up, and why? Which problem you met this term is still bothering you — and is it a capstone?

## Weekly rhythm

Weeks are 18–20 hours: roughly 14 on the engagement itself, 4 on the studio work (logbook, labs, reading, demos). Route A students follow their employer's calendar; the studio deliverables below are what this course grades.

| Week | Chapter | Studio work | Deliverable |
|---|---|---|---|
| −4 to 0 | 1 | Secure the engagement; agreement signed | **Engagement agreement + success definition** |
| 1 | 2 | Lab 1 · Onboarding audit | Environment green, house rules summary |
| 2 | 2–3 | Lab 2 · Trace one request; architecture map | **First change merged and deployed** |
| 3 | 3–4 | Lab 3 · Risk-per-change notes; flag set-up | Logbook review 1 |
| 4 | 4 | Lab 4 · Flagged rollout and flag removal | — |
| 5 | 4–5 | Lab 5 · Observability walkthrough | **P1 due** (onboarding + first shipped change) |
| 6 | 5 | Lab 6 · SLO proposal and alert audit | SLO proposal reviewed |
| 7 | 5–7 | Mid-term demo; mentor feedback conversation | **Mid-term demo + mid-term review** |
| 8 | 6 | Lab 7 · On-call shadowing and runbook read | — |
| 9 | 6 | Lab 8 · Game day with your mentor | Game-day findings |
| 10 | 6, 9 | Your supervised on-call shift; baselines captured | **On-call shift log** |
| 11 | 6 | Lab 9 · Postmortem written and presented | **Postmortem** |
| 12 | 7–8 | Lab 10 · Agent policy and threat model; decision document | **P2 due** (production change set, operated) |
| 13 | 9–10 | Impact measurement; reference requested | Impact brief draft |
| 14 | 10 | Handover; final demo | **P3 due** (impact brief + handover) + **final demo** |
| 15 | Review | Exit review, portfolio update, capstone shortlist | **Mentor sign-off**; oral examination (AI off) |

## Working with AI in this course

- **Use AI for:** a first map of an unfamiliar codebase that you then verify by stepping through it; summarising a long incident channel into a draft timeline; drafting runbooks and documentation from your own notes; generating test data and edge cases; a first-pass review of your own diff before a human sees it; turning your logbook into a draft impact brief. Tools in common use: Claude Code, OpenAI Codex, GitHub Copilot, Cursor, Gemini CLI, plus whatever your organisation has approved.
- **Do without AI (drills):** the architecture map (draw it, then check it against an AI version); your on-call decisions during a live incident; the postmortem's contributing-factor analysis; your estimates; every number in your impact brief; the oral examination in week 15. These are the judgement skills the market is short of, and they only grow under load.
- **Verify AI output by:** running it; reading the entire diff; confirming each new dependency exists, is maintained and is the package you intended; checking that cited internal functions and config keys are real; re-deriving any number yourself from the team's own data; and never pasting generated text into a customer-facing or incident channel unchecked.
- **Where AI still fails here:** nothing in a model's context tells it that the `orders_v2` table is the one nobody may write to on Tuesdays, or which of three similar services actually serves production traffic. Veracode's 2025 study of 80 security-relevant coding tasks across more than 100 models found OWASP Top 10 vulnerabilities introduced in 45% of cases, which is why review is not optional in a repository with real users. Spracklen et al. (USENIX Security 2025) measured code models recommending non-existent packages at least 5.2% of the time for commercial models and 21.7% for open models, so dependency checks belong in your checklist. And DORA 2025's pairing of higher AI adoption with lower delivery *stability* is exactly the failure this course is designed to stop you causing: review, flags, rollbacks and postmortems are the counterweight. Keep a page in your logbook titled "what the agent got wrong and how I caught it"; it is also an excellent interview answer.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Mentor assessment (against the week-1 success definition) | 25% |
| Logbook, labs and weekly updates | 15% |
| P1 · Onboarding and first shipped change | 10% |
| P2 · Production change set, shipped and operated | 20% |
| Postmortem and on-call shift log | 10% |
| P3 · Impact brief, handover and final demo | 15% |
| Oral examination (AI off): your system, your changes, your incident | 5% |

**Mastery gate.** You pass when you can show all five:

1. **You onboarded.** Evidence that within 14 days of starting you built and ran the system, traced one user request through every layer (map included), and merged and deployed a change that a reviewer who is not your friend approved.
2. **You shipped something that matters.** At least five merged changes to a system with real users, including one that touched a write path, a schema or money, shipped with a flag or staged rollout, a stated risk, and a rollback plan you rehearsed. Median pull-request size under 400 changed lines.
3. **You operated it.** One SLO you proposed with its measurement query; one dashboard you built or fixed; one alert you deleted or retuned with evidence; and an on-call shift log (real shift, or a full game day where policy forbids one) showing at least one handover you wrote.
4. **You learned from a failure.** One blameless postmortem of a real incident, escaped bug or near miss, with a user-impact statement, a timeline to the minute, at least three contributing factors, and action items with owners — at least one of which you closed yourself.
5. **Somebody vouches for you.** A written sign-off from your mentor, maintainer or client confirming the hours, the scope and the quality of the work, plus an impact brief whose three headline numbers you can defend in a 20-minute oral examination with AI off.

Route B and C students meet the same gate: a maintainer's or client's sign-off counts exactly as an employer's does, "production" means a release users install or a deployment users hit, and the on-call requirement is met by a release-duty week, an issue-triage rotation or a documented game day on a system you operate for someone else.

## Industry reality

Co-op and internship programmes are a primary hiring funnel: large employers in India and worldwide convert interns at far higher rates than they hire from cold applications, and the conversion decision is made on exactly the evidence this course produces — did you ship, did you need supervision, did people want to work with you. The operational practices taught here are public and standardised: Google's *Site Reliability Engineering* books define SLOs, error budgets, on-call and postmortem culture; PagerDuty publishes its internal incident-response training openly; Atlassian publishes its incident-management handbook; the DORA research programme publishes the delivery metrics most teams now report. Open-source organisations run the same machinery in public — CNCF projects publish release processes and security-response policies, and India's digital public goods (DIGIT, OpenMRS, Bahmni) run real deployments for real institutions, which is why Route B is a genuine substitute rather than a simulation.

**Interview questions from this course**

1. *Walk me through a change you shipped to production and what could have gone wrong.* Strong answer: the user problem, the blast radius, the flag or staged rollout, the metric you watched, the rollback you had ready, what the numbers did afterwards, and one thing you would do differently.
2. *Tell me about an incident you were part of.* Strong answer: how it was detected (alert or user), severity and who was commander, that mitigation came before diagnosis, the timeline, the user impact in plain terms, the contributing factors, and what action item you personally closed.
3. *How do you get productive in a codebase you have never seen?* Strong answer: build and test first, trace one request, read recent PRs and incident notes, draw a map and get it corrected, ship something small in week one, and fix the onboarding docs on the way through.
4. *Your two-week task is now four weeks in. What did you do?* Strong answer: told the stakeholder early with a re-forecast range, cut or resequenced scope with them, named the unknown that caused the miss, and wrote it down so the next estimate is better.
5. *Where did an AI tool mislead you, and how did you catch it?* Strong answer: a specific case — a hallucinated config key, a non-existent package, a plausible fix for the wrong cause — the check that caught it (tests, running it, reading the diff, verifying the dependency), and the habit you adopted afterwards.

## Resources (free first)

- **Operations:** *Site Reliability Engineering* (free online) — https://sre.google/sre-book/table-of-contents/ ; *The Site Reliability Workbook* (free online) — https://sre.google/workbook/table-of-contents/ ; PagerDuty Incident Response documentation — https://response.pagerduty.com/ ; Atlassian Incident Management Handbook — https://www.atlassian.com/incident-management/handbook ; DORA — https://dora.dev/
- **Delivery practice:** Google engineering practices (code review) — https://google.github.io/eng-practices/ ; Martin Fowler on feature toggles — https://martinfowler.com/articles/feature-toggles.html ; *Software Engineering at Google* (free online) — https://abseil.io/resources/swe-book ; the AWS Builders' Library (operational patterns, written by engineers who run them) — https://aws.amazon.com/builders-library/
- **Documentation:** Diátaxis — https://diataxis.fr/ ; Google Technical Writing courses — https://developers.google.com/tech-writing
- **Open-source route:** Open Source Guides — https://opensource.guide/ ; GSoC — https://summerofcode.withgoogle.com/ ; LFX Mentorship — https://mentorship.lfx.linuxfoundation.org/ ; Outreachy — https://www.outreachy.org/ ; CNCF projects — https://www.cncf.io/projects/ ; Digital Public Goods registry — https://digitalpublicgoods.net/registry ; FOSS United — https://fossunited.org/
- **Client route:** [08_solo_founder_and_freelance](../../06_career_and_market_readiness/08_solo_founder_and_freelance/README.md) in this repository, especially [freelancing and consulting](../../06_career_and_market_readiness/08_solo_founder_and_freelance/freelancing_and_consulting.md) ; legal and privacy duties in [PRO301](../PRO301_professional_practice_ethics_law_and_responsible/README.md)
- **Career evidence:** [06_portfolio_resume_github](../../06_career_and_market_readiness/06_portfolio_resume_github/README.md) ; [04_ai_driven_interviews](../../06_career_and_market_readiness/04_ai_driven_interviews/README.md)
- **Writing about engineering work:** Will Larson's essays on engineering practice — https://lethain.com/ ; Julia Evans's blog, as a model of clear technical explanation — https://jvns.ca/
- **Paid, optional:** Nicole Forsgren, Jez Humble and Gene Kim, *Accelerate*; Will Larson, *An Elegant Puzzle*; Camille Fournier, *The Manager's Path* (useful even as an individual contributor, for understanding what your mentor is optimising).

## Sources

- Brynjolfsson, Chandar and Chen, "Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence" (Stanford Digital Economy Lab, Nov 2025) — https://digitaleconomy.stanford.edu/app/uploads/2025/12/CanariesintheCoalMine_Nov25.pdf (checked 2026-10)
- Google Cloud, "Announcing the 2025 DORA report" (24 Sep 2025) — https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report ; DORA 2025 report — https://dora.dev/research/2025/dora-report/ (checked 2026-10)
- Beyer, Jones, Petoff and Murphy (eds.), *Site Reliability Engineering*, O'Reilly 2016, chapters "Service Level Objectives", "Being On-Call", "Managing Incidents" and "Postmortem Culture: Learning from Failure" — https://sre.google/sre-book/table-of-contents/ (checked 2026-10)
- PagerDuty, Incident Response documentation (open source) — https://response.pagerduty.com/ (checked 2026-10)
- Veracode, "AI-Generated Code Poses Major Security Risks in Nearly Half of All Development Tasks" (press release on the 2025 GenAI Code Security Report, 30 Jul 2025) — https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/ (checked 2026-10)
- Spracklen et al., "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs", USENIX Security 2025 — https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen (checked 2026-10)
- GitHub Octoverse 2025 (28 Oct 2025, updated 28 Feb 2026) — https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/ (checked 2026-10)
- Google Summer of Code FAQ and timeline — https://developers.google.com/open-source/gsoc/faq , https://developers.google.com/open-source/gsoc/timeline ; LFX Mentorship — https://mentorship.lfx.linuxfoundation.org/ ; Outreachy internship terms — https://www.outreachy.org/docs/internship/ (checked 2026-10)
- OWASP Top 10 — https://owasp.org/Top10/ (checked 2026-10)
- AGENTS.md convention — https://agents.md/ ; Linux Foundation, "Linux Foundation Announces the Formation of the Agentic AI Foundation" (9 Dec 2025) — https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation (checked 2026-10)

_Last reviewed: 2026-10_
