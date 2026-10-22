# QAE404 · Labs and projects

This course has two kinds of deliverable: documents a real organisation could use, and decisions you defend out loud. Pick one target in week 1 and keep it: either a real open-source project with a public issue tracker, release history and CI (the preferred choice, because its data is real), or your own employer's product if you have one and can share only what their rules allow. Every metric in every deliverable carries its six fields — definition, data source, owner, cadence, target or direction, gaming risk — and every number carries its source and date. Panels are run by classmates playing named roles with a written brief, and the sessions are recorded so you can review your own performance.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Models and decision rights | Match four company situations to an organisational model and name each one's failure mode; draw the release decision rights for a 40-engineer company | The matching with reasons, the RACI, and the three concrete commitments that replace "quality is everyone's job" | 4 h |
| 2 · Metric definitions | Define 8 metrics in full; reject 2 that cannot be defined; describe the fastest way to game each of the 8 | The metric catalogue (AI off) and the gaming analysis | 5 h |
| 3 · Customer-felt quality | Build the client-quality view for a real app from public and instrumented data; classify 50 support tickets into a taxonomy; compute the user-reported-to-internally-found ratio | The view, the taxonomy, the ratio with its measurement caveats, and what it implies about the test strategy | 5 h |
| 4 · Readiness review | Run a release readiness review on a provided release pack; produce the decision record and the residual-risk statement with two unfixed high-severity issues | Decision record, residual-risk statement, and the control set that would let the risky feature ship anyway | 5 h |
| 5 · Postmortem and action audit | Write a blameless postmortem for a provided incident; audit 20 provided action items and predict which will not be completed | The postmortem (AI off), the audit with predictions and reasons, and the two systemic changes you would fund | 5 h |
| 6 · Example mapping and shift-right | Run an example-mapping session on a real story with two classmates; add one synthetic monitoring journey and one fault-injection experiment | Session output and what it changed about the story, plus what each shift-right experiment found | 5 h |
| 7 · Money | Build an annual QE budget for a 40-engineer organisation; write three build-versus-buy decisions; run a structured evaluation of two tools in one category | Budget with fixed and variable costs, the decisions, and the tool recommendation with its pilot protocol | 6 h |
| 8 · Hiring loop | Design a complete SDET interview loop: role definition, work sample with a rubric, structured questions, calibration process, candidate experience | The loop, the work sample, the rubric, and a sample scored against it | 5 h |
| 9 · Difficult conversations | Role-play two scenarios (the senior engineer who will not write tests; the team that reruns flaky tests) and review the recordings | Your preparation notes, the recordings' key moments, and what you would do differently | 4 h |
| 10 · Reporting to four audiences | Write the monthly one-page quality report; then rewrite one finding for product, engineering, security and legal, and executives | The report and the four versions, with classmates' judgements on fit | 4 h |

## Projects

### P1 · A metric set with real baselines (L2, ~12 hours)

**Real-world inspiration.** Most quality dashboards measure activity (tests written, cases executed, pass rate) because that data is easy to get. The metrics that change decisions — escape rate by severity, p95 feedback time, change fail rate, flaky rate, crash-free sessions, error-budget burn — need plumbing and definitions, and they expose uncomfortable truths. DORA publishes its five delivery metrics precisely so teams stop inventing their own.

**What to build.** A working metric set for your target, computed from real data, with baselines, trends and the honest caveats.

**Acceptance criteria**
- At least 10 metrics across four groups: delivery (DORA's five, or the subset the data supports), suite and pipeline health, escaped defects and incidents, customer-felt quality.
- Every metric has its six fields filled in, plus the known flaws in its data source.
- Baselines computed from at least 3 months of real history (repository, CI, issue tracker, store reviews or crash data), with the extraction code in the repository so a reader can rerun it.
- Trends shown with enough history to distinguish a change from noise; any claim of improvement states the variation first.
- A rejected-metrics appendix: at least 4 metrics you deliberately do not use, with the reason (ungameable definition impossible, no reliable source, or perverse incentive).
- A one-page version of the set for an executive audience, and the full version for the engineering audience.

**Stretch goals.** Add a cost-of-poor-quality estimate for one defect class, with every assumption listed and a sensitivity range; automate the whole set as a scheduled job that publishes to a dashboard.

**What it proves to an employer.** You can build the instrumentation a quality function runs on, and you know which numbers to refuse.

### P2 · Quality strategy, written and defended (L3, portfolio-grade, ~20 hours)

**Real-world inspiration.** This is the document a new QE lead is asked for in their first month and the artefact most interview loops for lead roles probe hardest. The World Quality Report's gap between experimentation and scaled adoption is largely a strategy gap: initiatives without owners, baselines or anything stopped to pay for them.

**What to build.** A quality strategy of 6–10 pages for your target product and a named organisational context (size, stage, regulatory exposure, delivery cadence), plus the 90-day plan and the panel defence.

**Required contents**
- Context and constraints, stated plainly: what the product is, who uses it, what failure costs, what the team is good and bad at today.
- The top risks, ordered, with the evidence for the ordering (from P1's data and the incident history).
- The approach: what is tested where, what is prevented rather than tested, what is gated in the pipeline, what is caught in production, and what is deliberately accepted.
- The metric set from P1, with baselines and 12-month targets or directions, and the gaming risk for each.
- Organisation: the model chosen (embedded, central platform, hybrid), the roles, the decision rights for releases, and the trade-offs you are accepting.
- Investment: headcount, tooling, device and CI cost, AI-feature evaluation cost, training, with totals and a cheaper alternative.
- AI policy: what agents may do in the pipeline, how AI-written code and tests are reviewed and owned, what evidence an AI feature needs before release, and which skills stay manual.
- A 90-day plan with weekly milestones and a 12-month plan with quarterly outcomes.
- **What we will stop doing**, with the capacity it frees. A strategy with no subtraction is rejected.

**Acceptance criteria**
- Every claim is sourced: internal data from P1, or an external source with a date.
- No initiative without an owner, a baseline and a success measure.
- The document survives a 30-minute panel of classmates playing CTO, product director and finance, including at least one hostile line of questioning ("why should I fund this instead of two more developers?"); your written response to the panel's objections is included.
- A reviewer who does not know the product can read it in 20 minutes and say what will change.

**Stretch goals.** Write the regulated-context variant: what would change if the product were a medical device or an SEBI-regulated financial platform, including the audit-evidence calendar; send the strategy to a practising QE lead for comment and include their feedback with your response.

**What it proves to an employer.** You can think like the person who owns quality for an organisation, with numbers, trade-offs and the discipline to say what you will not do. This is the artefact that moves a candidate from senior SDET to lead.

### P3 · Leadership simulation (L3, ~15 hours including the live day)

**Real-world inspiration.** Leadership is tested in rooms, not documents. The simulation day compresses the three situations that define the job: an incident, a release decision under pressure, and a negotiation where quality is the variable someone wants to trade.

**What to build.** Preparation materials and performance across three live scenarios, run in week 14 and the review week with classmates and the instructor playing roles from written briefs.

1. **The incident.** You are handed a live incident in progress (a staged scenario with logs, dashboards, chat transcript and a product owner asking for updates). You run the quality side: establish facts, communicate status, decide on rollback, and then run the blameless postmortem with contributing factors, actions with owners and dates, and the regression test. Deliverable: the incident timeline, the status updates you actually sent, and the postmortem.
2. **The release decision.** You receive an evidence pack 45 minutes before the session: eval and test results, open high-severity issues, a flaky suite, a performance regression and a partial accessibility audit. You must decide (ship, ship behind a flag, canary only, hold), state the residual risk, and defend it against a panel that wants to ship. Deliverable: the decision record and the residual-risk statement, written during the 45 minutes with AI off.
3. **The negotiation and the escalation.** A product director wants a date you cannot meet safely, and then instructs you to ship a known data-exposure bug. You negotiate with options, and when the instruction is repeated you escalate in writing. Deliverable: the options you offered and the escalation memo.

**Acceptance criteria**
- All three sessions completed live, recorded, and reviewed by you in writing afterwards (what worked, what you would change).
- No person is named as a cause anywhere in the postmortem; contributing factors are systemic and evidenced.
- The release decision is defensible from the evidence pack alone and is explicitly reversible: the control set, the monitoring and the rollback trigger are named in numbers.
- The negotiation offers at least three real options with their consequences, rather than a refusal or a capitulation.
- The escalation memo states the risk, the legal exposure, the alternatives offered, the decision you were given, and who now owns it — in language that would survive being forwarded.
- A peer assessment from the panel on clarity, evidence use and composure, with your response.

**Stretch goals.** Run the same release decision twice, once with a 10-minute time limit, and compare what you missed; facilitate a classmate's incident session as the incident commander and write what facilitating taught you.

**What it proves to an employer.** You can be the person in the room when it matters: calm, evidence-led, able to say no with options, and able to run a learning process that does not punish anyone. Behavioural rounds for lead roles are built from exactly these three stories.

## Feeds into

- [LCH502 Career Launch and Founder Studio](../../../../05_shared_years_3_to_5/LCH502_career_launch_and_founder_studio/README.md): P2's strategy and investment case are the basis for a quality-engineering consultancy or a testing-product business case.
- [CAR401 Career Lab II](../../../../05_shared_years_3_to_5/CAR401_career_lab_ii_interviews_system_design_and_ai/README.md): P3's three scenarios are the behavioural and judgement rounds of a QE lead loop, and P1's metric set answers "which three metrics would you show the CEO?".
- [QAE401](../QAE401_ai_in_testing_generated_tests_self_healing/README.md) and [QAE402](../QAE402_testing_ai_systems_evals_and_non_determinism/README.md): their tool evaluations and AI-feature quality reports become the evidence behind P2's AI policy.
- [QAE403 Security and Accessibility Testing](../QAE403_security_and_accessibility_testing/README.md): its audit programme is a funded initiative in P2's plan, with the compliance calendar from Chapter 10.
- [QAE304 Testing in CI/CD and Test Infrastructure](../../year_3/QAE304_testing_in_ci_cd_and_test_infrastructure/README.md): the suite-health half of P1's metric set comes straight from its pipeline data.
- The [QAE flagship industry project](../../../../06_career_and_market_readiness/05_industry_projects/QAE_software_quality_test_engineering.md): P1 and P2 are its metrics and strategy components, and the parts a maintainer or an interviewer reads first.

_Last reviewed: 2026-10_
