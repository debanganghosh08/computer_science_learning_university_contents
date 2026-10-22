# CAR401 · Labs and projects

Every submission here is a recording, a scored rubric, a design document or a row of real pipeline data. Record every mock (audio at minimum, screen share where a design or editor is involved) with the other person's consent, and keep the scored rubric beside it — the improvement between week 1 and week 15 is the point of the course, and you cannot show it without the week-1 recording.

Three rules run through all of it:

- **Two scorers, one human.** Any mock that counts toward the gate is scored by at least two people on the published rubrics in [rubrics.md](../../06_career_and_market_readiness/04_ai_driven_interviews/rubrics.md), and at least one is a working engineer who is not a classmate.
- **Algorithms are maintenance, not coursework.** Three timed problems a week, AI off, logged in your [CAR301](../CAR301_career_lab_i_dsa_mastery_portfolio_and_open/README.md) ledger. The teaching happened there; here you only keep it alive.
- **Numbers or nothing.** Every claim in a story, resume bullet or design justification traces to something you measured, usually during [IND401](../IND401_industry_co_op_studio/README.md).

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Baseline mocks | Three recorded mocks in week 1 (coding, system design, behavioural), scored cold | Recordings, rubric scores, and a one-page honest diagnosis of your weakest round | 4 h |
| 2 · Estimation gauntlet | Ten back-of-envelope estimates in 50 minutes, assumptions spoken aloud | The ten estimates with working, plus the latency table reproduced from memory and corrected | 2 h |
| 3 · Building-blocks cards and storage choices | One card per building block ("when I reach for this, and when I don't"); storage choices for five scenarios | The card deck and five two-sentence justifications reviewed by a peer | 3 h |
| 4 · Two full system designs | Two 45-minute designs on unseen questions, timed by phase | Recordings, whiteboard artefacts, phase timings, and your interviewer's rubric scores | 4 h |
| 5 · Designs with an AI component | A retrieval-augmented assistant and a recommendation or moderation service, with latency and cost budgets | Both designs plus a cost model per million requests and the model-rollback plan | 4 h |
| 6 · Low-level design and API round | Design one object model and one API contract under time; lint the API | The class/state model, the OpenAPI spec with error taxonomy and idempotency, and the lint output | 4 h |
| 7 · Concurrency and live debugging | Make a shared cache correct under stress; diagnose three planted bugs you have never seen, aloud | The stress-test results, and for each bug: your hypotheses, the discriminating test, the time to find it | 4 h |
| 8 · Your major's deep-dive drills | Two timed drills in your role's specialty format, from the [question banks](../../06_career_and_market_readiness/04_ai_driven_interviews/question_banks/) | Recordings and scores, plus the 15-item "assumed knowledge" list for your field | 4 h |
| 9 · AI-mediated rounds | One AI-conducted interview, one AI-proctored assessment, one AI-allowed coding round with a planted defect | Transcripts, your own critique of the transcript, and a written account of the defect you found and how you verified it | 4 h |
| 10 · Story bank and rubric scoring | Build eight behavioural stories; score your own and a peer's answers on a competency rubric | The eight stories (90-second and 3-minute versions, numbers included) and two scored rubrics with comments | 4 h |
| 11 · Timed take-home and pair rounds | One four-hour take-home reviewed by a peer acting as hiring manager; two pair-programming rounds with roles swapped | The submission, the peer's review against the prompt's rubric, and both pair recordings | 6 h |
| 12 · Offer modelling and negotiation role-play | Model one offer's four-year value; run two recorded negotiations | The compensation model (base, bonus, equity, vesting, assumptions), the recordings, and what you would say differently | 3 h |

## Projects

### P1 · Design portfolio (L3, ~20 hours, due weeks 5 and 8)

**Real-world inspiration.** Design rounds are graded on a transcript of your reasoning, not on a diagram. The published sources interviewers draw from are open: the AWS Builders' Library, Google's *Site Reliability Engineering* books, and the classic papers (Dynamo, Bigtable, Spanner, Raft, Kafka, Facebook's memcache paper). Candidates who have written designs down read very differently from candidates who have only read them.

**What to build.** A repository of **eight written designs plus six recorded design interviews**. Each written design is 2–4 pages: requirements and explicit non-goals, capacity and cost estimate with assumptions, API sketch, data model, component diagram, the one component you went deep on, failure modes with what the user sees in each, and a trade-off section naming the alternative you rejected and the signal that would make you change your mind. At least two designs must include a machine-learning or LLM component with its own latency, cost, evaluation and rollback plan. One design must be of a system you actually worked on in IND401, written as an outsider would design it, with a section comparing your design to what really exists and why reality differs.

**Acceptance criteria**
- Eight written designs covering at least six distinct problem families (storage, feed/ranking, messaging, metering/rate limiting, payments/ledger, search, notification, ML serving).
- Six recorded 45-minute interviews on questions you had not seen, with phase timings showing you never spent over seven minutes before stating scope.
- At least four of the six scored at or above the hiring bar on the rubric by two scorers, one a working engineer who is not a classmate.
- Every design has a cost estimate per million requests (or per day) and names the dominant cost.
- Every design has an explicit non-goals list, and at least one design concludes that a single relational database is sufficient, with the reasoning.
- The IND401 comparison design identifies at least three ways the real system differs from the "clean" design and explains each (legacy, compliance, cost, team structure, time).
- A self-review names your two most frequent interview failure modes, with the recording timestamps that show them, and the later recordings that show them reduced.

**Stretch goals.** Reproduce one classic paper's core measurement or mechanism in code (a quorum read path, a log-structured store, a token-bucket limiter) and link it from the relevant design; write one design as a public post.

**What it proves to an employer.** You reason about systems in writing, with numbers and named trade-offs, and you know the difference between a textbook design and a system that has to survive a real organisation.

### P2 · The full loop, both sides of the table (L3, ~25 hours, due week 11)

**Real-world inspiration.** The fastest way to understand what interviewers reward is to be one. Companies that run structured interviews train their interviewers on rubrics for exactly this reason: a scorer who has to justify a rating in writing notices different things from a candidate guessing at what is wanted.

**What to build.** Two things, interleaved.

1. **As the candidate:** a complete five-round loop in a single day — coding, system design, low-level or specialty, behavioural, hiring-manager — with different interviewers, AI off, recorded and scored. This is the week-13 simulation day format, rehearsed at least once before it.
2. **As the interviewer:** three full interviews you run for peers, in three different round types, each with a prepared question, a scoring rubric filled in during the interview, and written feedback delivered within 24 hours.

**Acceptance criteria**
- All five candidate rounds in one calendar day with at most 30 minutes' break between them, so fatigue is part of the test.
- An overall hire recommendation from the panel, with at least one strong-performance round, and no round scored below the bar twice across your rehearsal and real loop.
- Each of your three interviews as interviewer includes: a question with a defined "what a strong answer covers", a hint ladder you prepared in advance, a rubric completed during the session, and feedback the candidate confirms in writing was specific and useful.
- A comparison document: three things you now do differently as a candidate because of what you saw as an interviewer, with the evidence.
- At least one of your candidate rounds is conducted by someone from outside your study group (an IND401 mentor, an open-source maintainer, an engineer from a meetup, an alumnus).
- One round is deliberately run as an AI-allowed coding round with a planted model defect; your transcript shows you found it and stated your verification method.

**Stretch goals.** Run a calibration session where three interviewers score the same recording independently and reconcile the differences; write up the disagreement, because that is what a real hiring debrief feels like.

**What it proves to an employer.** You can perform across a whole loop under fatigue, and you understand hiring well enough to be useful on an interview panel in your first year — which is how juniors get visible fast.

### P3 · Pipeline report and launch plan (L3, portfolio-grade, ~20 hours, due week 14)

**Real-world inspiration.** Job searching is a funnel, and treating it as one is the difference between "I applied to 200 places and heard nothing" and "my screen-to-technical rate is 18%, which is the problem, and here is what I changed". The weak-ties result (Rajkumar et al., *Science*, 2022) is why referral experiments belong in the plan.

**What to build.** A report and a plan you will actually execute in [LCH502](../LCH502_career_launch_and_founder_studio/README.md).

The **report** covers the whole term: target list and why those targets, resume versions and what changed between them, applications and referrals sent, conversion at every stage, two experiments on the weakest stage with before/after rates, every interview you had with the round types and outcomes, and feedback received (including the rejections you asked about).

The **plan** covers the next 90 days: the weekly cadence you will hold, the next 20 targets, the remaining gaps in your evidence, your weighted decision criteria written *before* offers arrive, your benchmarked compensation range with sources, and the exact sentences you will use in a negotiation.

**Acceptance criteria**
- At least 40 targeted applications (not mass-applied), each with a recorded reason-to-fit, and at least 12 referral requests with replies logged.
- Conversion computed at every stage with the raw counts shown, not just percentages.
- Two documented experiments on the weakest stage (for example: resume rewrite, referral-first sourcing, a different role family, a portfolio project swapped onto page one), each with the before and after rates and an honest note on sample size.
- At least four live technical interviews with real employers, with your own debrief written within 24 hours of each.
- A four-year total-compensation model for one real or representative offer, with equity treated honestly (vesting, cliff, and what a private company's grant may be worth).
- Weighted decision criteria written and dated before your first offer, plus a note on which criterion you would be most tempted to abandon and what you will do about that temptation.
- Two negotiation role-plays recorded, with the scripts you would actually use for: asking for more, asking for time, and declining without damage.
- Nothing in the report or resume that you cannot defend; a peer reviews both specifically for claims that would not survive a follow-up question.

**Stretch goals.** Publish a sanitised version of the funnel analysis (no company names) as a post — this kind of honest, numeric account of a job search is rare and gets read; run the same funnel analysis for a peer and compare where your bottlenecks differ.

**What it proves to an employer.** You treat your own career as an engineering problem: instrumented, measured, and fixed at the actual bottleneck rather than the one that feels worst.

## Feeds into

- [LCH502 Career Launch and Founder Studio](../LCH502_career_launch_and_founder_studio/README.md): P3's 90-day plan is the input to the job track, and its negotiation and decision work is executed there for real.
- [THS501 Thesis or Capstone I](../THS501_thesis_or_capstone_i/README.md) and [THS502](../THS502_thesis_or_capstone_ii/README.md): the design discipline in P1 (non-goals, cost models, failure modes, named trade-offs) is exactly what a capstone design chapter and a thesis evaluation plan require.
- [SWE401 Large-Scale System Design](../../03_majors/software_engineering/year_4/SWE401_large_scale_system_design/README.md) and your major's Year 4 advanced courses: P1's written designs are the practice those courses assume.
- [06_portfolio_resume_github](../../06_career_and_market_readiness/06_portfolio_resume_github/README.md): the resume and portfolio versions produced here replace whatever CAR301 left you with.
- [07_job_search_offers_negotiation](../../06_career_and_market_readiness/07_job_search_offers_negotiation/README.md): the reference material behind Chapters 10 and 11, used on a schedule here instead of read once.

_Last reviewed: 2026-10_
