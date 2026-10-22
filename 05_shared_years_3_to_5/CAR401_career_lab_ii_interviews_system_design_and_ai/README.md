# CAR401 · Career Lab II: Interviews, System Design and AI-Driven Assessments

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 8 | 4 (≈ 120 hours) | L3 → L4 | [CAR301](../CAR301_career_lab_i_dsa_mastery_portfolio_and_open/README.md) | [THS501](../THS501_thesis_or_capstone_i/README.md), [LCH502](../LCH502_career_launch_and_founder_studio/README.md) |

**How this differs from [CAR301](../CAR301_career_lab_i_dsa_mastery_portfolio_and_open/README.md).** Career Lab I built the raw material: the 16-week DSA track solved under the clock, a merged open-source contribution, three portfolio repositories, two published posts. It made you *worth hiring*. This course does not repeat any of it. Career Lab II is about the conversations where that material is tested by a stranger with 45 minutes and a rubric: system design, low-level design, your major's deep-dive round, AI-conducted and AI-proctored assessments, behavioural and hiring-manager rounds, take-homes, and the offer conversation. Algorithms appear here only as **maintenance** — a small weekly set to keep the CAR301 skill warm — not as new teaching. If you have not finished CAR301's gate, do that first; the system-design round punishes people who are still fighting their own code.

The other half of this course is a pipeline. You will run a real application process with real numbers: targets, applications, referrals, screens, onsites, offers, and the conversion rate at every step. By week 14 you either have offers or you have data telling you exactly which stage is leaking.

## Why this course matters now

Technical hiring in 2026 is a stack of rounds that each measure a different thing, and the rounds have changed faster than most candidates' preparation. Entry-level demand is weak — Brynjolfsson, Chandar and Chen's November 2025 payroll analysis put employment of 22–25-year-old software developers roughly 20% below its late-2022 peak while older cohorts grew — so loops are longer, bars are higher and the system-design and "show me production judgement" rounds now appear for roles where they never used to. At the same time, assessment itself is being automated: companies run AI-proctored online assessments, AI-conducted first-round interviews that transcribe and score you, and "AI-allowed" coding rounds where the interesting question is not whether you can produce code but whether you can spot what the model got wrong. These tools sit under real law — Illinois' Artificial Intelligence Video Interview Act has required notice, explanation and consent since 2020; New York City's Local Law 144 has required bias audits and candidate notice for automated employment decision tools since enforcement began in July 2023; the EU AI Act treats recruitment and employment-decision systems as high-risk — and you should know your rights in the process you are being put through. What has not changed is the underlying question in every round: can you solve an unfamiliar problem, design a system under constraints, explain a trade-off honestly, and be trusted with production. This course trains those four answers until they are reliable under pressure.

## Learning outcomes

By the end you can:

1. **Map** the full interview loop for your two target roles, round by round, and state what each round measures and how it is scored.
2. **Estimate** capacity, storage, bandwidth and cost from first principles in under five minutes, with latency numbers you know by heart.
3. **Design** a large system in 45 minutes end to end: requirements and scope, API, data model, storage choice, scaling plan, failure modes, and a stated trade-off you would revisit.
4. **Design** at the low level: a clean object or module model, an API contract with error taxonomy and idempotency, and a concurrency plan, with tests sketched.
5. **Hold** your major's deep-dive round (security review, model evaluation design, data-pipeline design, debugging a production incident live, or whatever your role's specialty round is).
6. **Perform** in AI-mediated assessments: AI-conducted interviews, AI-proctored tests, and AI-allowed coding rounds where you must find and fix the model's error and explain your verification.
7. **Answer** behavioural and hiring-manager questions with structured, specific, numerically honest stories drawn from [IND401](../IND401_industry_co_op_studio/README.md) and CAR301 work.
8. **Run** an application pipeline with measured conversion at every stage, and **diagnose** which stage is failing from the data.
9. **Negotiate** an offer: compare total compensation including equity honestly, ask for more without threatening, and decide between offers against written criteria.
10. **Interview others**, score with a rubric, and use what you learn as an interviewer to fix your own performance as a candidate.

## Chapters and lessons

### Chapter 1 · The loop you are actually facing (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Role-specific loops | Loop shapes for SDE, backend, frontend, data, ML, platform, security, QA and forward-deployed roles; who the interviewers are; what each round scores (see [04_ai_driven_interviews](../../06_career_and_market_readiness/04_ai_driven_interviews/README.md) and the [market map](../../06_career_and_market_readiness/01_market_map/README.md)) | Write out both target loops, round by round, with the rubric you expect |
| 1.2 Levels and expectations | What distinguishes intern, new-grad, L3/SDE-1 and L4/SDE-2 answers to the *same* question: scope, autonomy, trade-off awareness | Rewrite one answer at two levels and name the difference |
| 1.3 Baseline mocks | Three recorded mocks in week 1: one coding, one system design, one behavioural; scored against published rubrics ([rubrics.md](../../06_career_and_market_readiness/04_ai_driven_interviews/rubrics.md)) | Scores and recordings; these are your week-1 numbers |
| 1.4 The pipeline ledger | One sheet: company, role, source (referral, application, recruiter), stage, date, outcome, reason | The ledger you will keep all term |
| 1.5 What CAR301 already gave you | Auditing your existing evidence against the loop: which round does each portfolio item, PR and post actually serve? | A mapping table; anything that serves no round gets dropped or improved |

**Check your understanding:** Which round of your target loop has the widest gap between your week-1 score and the bar? Why does the same question get different follow-ups at SDE-1 and SDE-2? Which piece of your CAR301 portfolio is no longer worth mentioning, and why?

### Chapter 2 · Estimation and the numbers you must know (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Latency and throughput by heart | Memory, SSD, network and cross-region latencies; what a single machine can do; the orders of magnitude between them | Reproduce the latency table from memory; check against the interactive reference |
| 2.2 Back-of-envelope method | Users → requests per second → read/write ratio → storage per year → bandwidth → machine count, with assumptions stated aloud ([estimation.md](../../06_career_and_market_readiness/03_system_design/estimation.md)) | Ten estimates in 50 minutes, each under five minutes |
| 2.3 Cost as a design constraint | Cost per million requests, per TB stored per month, egress, managed-service premiums; the cheapest design that meets the SLO | Cost two designs for the same requirement and justify the choice |
| 2.4 Tail latency | Why p99 is not "a bit worse than average"; queueing, fan-out amplification, hedged requests (Dean and Barroso, "The Tail at Scale") | Compute the p99 of a 20-way fan-out from per-call distributions |

**Check your understanding:** Why does a 1% slow dependency make a 100-way fan-out almost always slow? Your estimate is off by 10×: does it matter, and when does it? What does stating an assumption aloud buy you in a design interview?

### Chapter 3 · System design I: the building blocks (weeks 2–4)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 The toolbox | Load balancers, caches, CDNs, queues and streams, object stores, relational and document and wide-column stores, search indexes, blob+metadata split ([building_blocks.md](../../06_career_and_market_readiness/03_system_design/building_blocks.md)) | A one-line "when I reach for this, and when I don't" card per block |
| 3.2 Data modelling and storage choice | Access patterns first; normalisation vs denormalisation; indexes and their cost; partitioning and hot keys; when a single PostgreSQL is the right answer | Choose storage for five scenarios and defend each in two sentences |
| 3.3 Consistency, replication and consensus | Single-leader, multi-leader, leaderless; read-your-writes and monotonic reads; quorums; Raft and Paxos at the level an interview needs; CAP stated correctly and PACELC | Explain what breaks for a user under each replication model |
| 3.4 Asynchrony and correctness | Idempotency keys, exactly-once as a fiction, at-least-once plus dedup, outbox pattern, sagas, backpressure, dead-letter queues | Design the payment-confirmation path so a duplicate webhook cannot double-charge |
| 3.5 Reliability patterns | Timeouts, retries with jitter, circuit breakers, bulkheads, load shedding, graceful degradation (the AWS Builders' Library articles) | Add failure handling to a design and say what the user sees in each failure |

**Check your understanding:** Why is "we'll use Kafka" not an answer? What user-visible bug does read-your-writes consistency prevent? Why do naive retries make an overloaded system worse, and what fixes it?

### Chapter 4 · System design II: full designs under the clock (weeks 4–6)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 The 45-minute script | Clarify and scope (5) → API and data model (8) → high-level design (12) → deep dive on one component the interviewer picks (12) → bottlenecks, failures, trade-offs (8) | Run the script on three classics; time each phase |
| 4.2 The canonical set | URL shortener, news feed, chat, rate limiter, notification system, ride matching, metrics store, object storage, search autocomplete, payment ledger ([case_studies](../../06_career_and_market_readiness/03_system_design/case_studies/)) | One full design per 45-minute block, four per week |
| 4.3 Designs with an AI component | A retrieval-augmented assistant, a recommendation service, a moderation pipeline: embedding stores, model serving, batching, caching, latency and cost budgets, evaluation and rollback of a model | Two designs from this family, costed |
| 4.4 Learning from real systems | Published designs worth internalising: Dynamo, Bigtable, Spanner, Kafka, Raft, Facebook's memcache paper; how to borrow a pattern without name-dropping | Read one paper and reduce it to one page of patterns you can use |
| 4.5 The failure modes of candidates | Jumping to components before scope; silence; refusing to commit to a choice; over-engineering; ignoring cost; not answering the question asked | Watch two of your own recordings and name your top two failure modes |

**Check your understanding:** What are you supposed to do in the first five minutes, and what happens if you skip it? When is it right to say "a single database is enough here"? Your interviewer asks you to go deeper on the component you understand least: what do you say?

### Chapter 5 · Low-level design and code-quality rounds (weeks 6–7)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Object and module design under 45 minutes | Finding the entities and the invariants; interfaces over inheritance; making illegal states unrepresentable; the state machine behind the feature ([lld](../../06_career_and_market_readiness/03_system_design/lld/)) | Design a parking lot, an elevator bank, a splitwise ledger and a rate limiter |
| 5.2 API design round | Resource modelling, versioning, pagination, idempotency, error taxonomy, authentication, rate limits; OpenAPI as the artefact | Design and lint one API for a feature you shipped in IND401 |
| 5.3 Concurrency round | Locks, lock-free structures, actor and queue models, deadlock, the ABA problem, async I/O; what to say when asked "is this thread-safe?" | Make a shared counter, cache and job runner correct, and prove it with a stress test |
| 5.4 Debugging live | Being handed a failing system and asked to diagnose it with the interviewer watching: hypotheses, cheapest discriminating test, narrowing | Three timed live-debugging drills on planted bugs you have never seen |
| 5.5 Code review round | Reviewing a diff aloud: correctness, design, tests, security, readability, and what you would *not* block on | Review two diffs aloud under time, including one AI-written |

**Check your understanding:** What is the difference between a class diagram and a design? Why is an error taxonomy part of your API's contract? In a live-debugging round, what is the first measurement you take and why?

### Chapter 6 · Your major's deep-dive round (weeks 7–8)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 What the specialty round tests | Depth that a generalist cannot fake: your major's question banks in [04_ai_driven_interviews/question_banks](../../06_career_and_market_readiness/04_ai_driven_interviews/question_banks/) | Identify your round's format and three published question banks for it |
| 6.2 The role-specific formats | ML: design an evaluation and a training pipeline, diagnose a metric regression. Data: model a warehouse, debug a broken pipeline, write hard SQL. Security: threat-model a feature, review code for a class of flaw, triage a finding. Frontend: build a component live, performance budget, accessibility. Platform/SRE: design an incident response, read a dashboard, cut an alert. QA: design a test strategy and an eval for a non-deterministic system | Two timed drills in your own format each week |
| 6.3 Reading your field's bar | Published engineering blogs and papers from your target companies; what their own engineers consider table stakes | A one-page list of the 15 things an interviewer in your field assumes you know |
| 6.4 The depth question | The interviewer picks something from your resume and goes four levels deep; which three topics can you survive that on? | Pick three; have a peer drill you to failure on each, then close the gaps |

**Check your understanding:** Which three topics can you survive four levels of "why" on? What does your field's deep-dive round reward that the generic coding round does not? Where did a peer's drilling expose a claim on your resume you cannot support?

### Chapter 7 · AI-driven and AI-allowed assessments (weeks 8–9)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 The formats in use | AI-proctored online assessments; asynchronous recorded video interviews scored automatically; conversational AI interviewers that transcribe and rate; AI-assisted live rounds with a human interviewer watching your process | Run one of each with the method in [how_to_run_a_mock_with_any_llm.md](../../06_career_and_market_readiness/04_ai_driven_interviews/how_to_run_a_mock_with_any_llm.md) |
| 7.2 Performing for a transcript | Structure a machine can follow: stating the question back, numbering your points, naming your assumptions, saying the trade-off out loud, summarising at the end | Three recorded answers; read your own transcript and cut the noise |
| 7.3 AI-allowed rounds | What is actually being graded: your prompt, your verification, whether you caught the bug, whether you can explain code you did not write; never pasting code you have not read | Three rounds where the model's output contains a planted defect; you must find it and say how |
| 7.4 Integrity and the cheating question | Why covert AI use is a disqualifier and increasingly detectable; what disclosure looks like when tools are permitted; keeping your own skills real because round two is live | Write your own rules for what you will and will not do in each round type |
| 7.5 Your rights in an automated process | Illinois' AI Video Interview Act (notice, explanation, consent, deletion on request); NYC Local Law 144 (bias audit and candidate notice for automated employment decision tools); the EU AI Act's high-risk classification for employment systems; asking for accommodations and for a human review | Draft the two emails you would send: one asking how you are assessed, one requesting an accommodation |

**Check your understanding:** In an AI-allowed round, what is the interviewer actually scoring? Why does a well-structured spoken answer score better with an automated grader *and* with a human? What can you ask an employer about an automated assessment, and under which rule?

### Chapter 8 · Behavioural and hiring-manager rounds (weeks 9–10)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Structured behavioural interviewing | Why structured, rubric-scored interviews beat unstructured chats; how competency rubrics are written; what "specific" means to a grader ([behavioral_and_hiring_manager.md](../../06_career_and_market_readiness/04_ai_driven_interviews/behavioral_and_hiring_manager.md)) | Score three recorded answers (yours and a peer's) on a competency rubric |
| 8.2 Your story bank | Eight stories from IND401 and CAR301 covering conflict, failure, ownership, ambiguity, influence without authority, a hard trade-off, learning fast, and a time you were wrong | The eight stories, each with real numbers and a 90-second version |
| 8.3 Company-specific frames | Amazon's publicly published Leadership Principles as a worked example of a competency frame; adapting a story to a frame without inventing anything | Map four of your stories to a published frame |
| 8.4 The hiring-manager round | What the manager is buying: risk reduction. Scope, autonomy, how you handle being wrong, what you want next, and your questions for them | A mock with someone who manages engineers, if possible |
| 8.5 Red flags you emit without noticing | Blaming teammates, vagueness, no numbers, taking credit for team work, no curiosity about the role, badmouthing a former employer | Have a peer watch for all six in two mocks and report |

**Check your understanding:** Why does "we improved performance a lot" score below "p95 fell from 820 ms to 240 ms, measured on the same query"? What is the hiring manager's real worry about a new graduate? Which of the six red flags did a peer see in your mocks?

### Chapter 9 · Take-homes, work samples and pair rounds (weeks 10–11)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 The take-home done right | Reading the rubric in the prompt; scope control; tests and a README that make review easy; a short "what I would do with more time" note | One timed take-home in four hours, reviewed by a peer as if hiring |
| 9.2 Unreasonable take-homes | Spotting unpaid production work, unbounded scope and exploitative tasks; how to decline or renegotiate politely | A written policy for what you will accept, with the message you would send |
| 9.3 Pair-programming rounds | Thinking aloud with someone typing with you; accepting hints; disagreeing well; keeping the test suite green as you go | Two pair rounds with peers, swapping roles |
| 9.4 The "bring your own project" round | Presenting your own work to engineers who will attack the design; knowing your own numbers and limits | Present an IND401 or CAR301 project to two peers briefed to challenge it |

**Check your understanding:** What do reviewers of take-homes complain about most, and how does your submission avoid it? When is declining a take-home the right move? What question about your own project could you not answer last time?

### Chapter 10 · The pipeline: getting the interviews (weeks 1–14, continuous)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Targeting | A list of 40–60 real targets built from your field, not a job-board firehose; company research that produces a specific reason you fit ([search_strategy.md](../../06_career_and_market_readiness/07_job_search_offers_negotiation/search_strategy.md)) | The target list with a reason-to-fit line each |
| 10.2 Resume and profile for this loop | One page, outcome-first bullets with numbers, tailored to the role family; the ATS reality; your [portfolio](../../06_career_and_market_readiness/06_portfolio_resume_github/README.md) as the proof layer | A resume reviewed by two working engineers, iterated twice |
| 10.3 Referrals and warm paths | Moderately weak ties beat close friends for job mobility (Rajkumar et al., *Science*, 2022); asking for a referral in a way that is easy to say yes to | Twelve referral requests sent, with replies logged |
| 10.4 Conversion as a funnel | Applications → screen → technical → onsite → offer; measuring each rate; the stage with the worst rate is your actual problem ([applications_pipeline.md](../../06_career_and_market_readiness/07_job_search_offers_negotiation/applications_pipeline.md)) | Weekly funnel numbers and one experiment per fortnight |
| 10.5 Rejection, silence and setbacks | Asking for feedback, re-applying windows, keeping a cadence when nothing lands, protecting your own morale ([layoffs_and_setbacks.md](../../06_career_and_market_readiness/07_job_search_offers_negotiation/layoffs_and_setbacks.md)) | A written plan for the week when four rejections arrive |

**Check your understanding:** Which stage of your funnel has the worst conversion, and what experiment addresses it? Why does a referral change your screen rate more than a better resume? What is your plan for a month with no offers?

### Chapter 11 · Offers, negotiation and the decision (weeks 12–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Reading an offer | Base, bonus, equity (RSUs vs options vs ESOPs), vesting and cliffs, strike price and the realistic value of private equity, notice period, bond clauses, location and remote terms | Build a total-compensation model for one real or sample offer over four years |
| 11.2 Benchmarking | Levels.fyi, AmbitionBox and Glassdoor ranges and their biases; asking peers; what "market rate" means for your level and city ([offers_and_negotiation.md](../../06_career_and_market_readiness/07_job_search_offers_negotiation/offers_and_negotiation.md)) | A defensible range for your level with the sources you used |
| 11.3 Negotiating | Negotiating on scope and growth as well as money; never bluffing a competing offer; the two or three sentences that do the work; when to stop | Two negotiation role-plays, recorded, with a peer playing recruiter |
| 11.4 Choosing | Written criteria agreed *before* offers arrive: team, manager, learning rate, product, compensation, stability, location; deciding against your own criteria rather than against prestige | Your decision criteria, weighted, written before any offer |
| 11.5 Saying yes and saying no | Accepting cleanly; declining without burning the relationship; reneging and its real costs; the 30/60/90-day plan that starts on day one ([first_90_days.md](../../06_career_and_market_readiness/07_job_search_offers_negotiation/first_90_days.md)) | Draft all three messages: accept, decline, and ask for time |

**Check your understanding:** What is a private company's equity grant actually worth, and what would you need to know to say? Why is bluffing a competing offer a bad trade even when it works? Which of your written criteria would you break for 30% more money — and should you?

## Weekly rhythm

Two mocks a week minimum, both recorded and scored; one given and one received. Algorithm practice is maintenance only: three problems a week, timed, AI off, logged in your CAR301 ledger.

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Baseline mocks (coding, design, behavioural) | Loop maps, pipeline ledger, baseline scores |
| 2 | 2–3 | Lab 2 · Estimation gauntlet | Resume reviewed once; target list |
| 3 | 3 | Lab 3 · Building-blocks cards and storage choices | 10 referral requests sent |
| 4 | 3–4 | Lab 4 · Two full system designs, recorded | — |
| 5 | 4 | Lab 5 · Two more designs, one with an AI component | **P1 due** (design portfolio, part 1) |
| 6 | 4–5 | Lab 6 · Low-level design and API round | Funnel numbers 1 |
| 7 | 5 | Lab 7 · Concurrency and live debugging | Mid-term mock loop (3 rounds, AI off) |
| 8 | 6 | Lab 8 · Your major's deep-dive drills | **P1 complete** |
| 9 | 7 | Lab 9 · AI-conducted, AI-proctored and AI-allowed rounds | Funnel numbers 2 + one experiment |
| 10 | 8 | Lab 10 · Story bank and rubric scoring | Story bank (8 stories) |
| 11 | 9 | Lab 11 · Timed take-home and pair rounds | **P2 due** (full mock loop, as candidate and interviewer) |
| 12 | 10–11 | Lab 12 · Offer modelling and negotiation role-play | Decision criteria written |
| 13 | 11 | Simulation day: a complete five-round loop in one day | Simulation-day report |
| 14 | 11 | Negotiation and decision; pipeline retrospective | **P3 due** (pipeline report + negotiation plan) |
| 15 | Review | Final examination: a full loop with external interviewers | Final loop scores, AI off |

## Working with AI in this course

- **Use AI for:** running unlimited mock interviews when no human is free (see [how_to_run_a_mock_with_any_llm.md](../../06_career_and_market_readiness/04_ai_driven_interviews/how_to_run_a_mock_with_any_llm.md)); generating follow-up questions on a design you just defended; critiquing your transcript for vagueness and filler; producing variants of a question you keep failing; drafting the *structure* of a resume bullet that you then fill with your own measured numbers; role-playing a recruiter in negotiation practice.
- **Do without AI (drills):** every scored mock in the gate; the mid-term loop; the simulation day; the final loop; all estimation from memory; the live-debugging drills; and every word of your own stories. An interviewer's follow-up question is the test, and no tool is in the room for it.
- **Verify AI output by:** checking any technical claim a mock interviewer makes against primary documentation or a paper before you internalise it (models confidently invent system properties, consistency guarantees and API behaviour); re-deriving every estimate yourself; never using a generated number in a resume bullet or a story; and having at least one human score each mock type, because an LLM grader is systematically more generous than a real interviewer.
- **Where AI still fails here:** generated mock interviews do not push back the way a bored senior engineer at hour six does, do not notice that you dodged the question, and reward fluent, well-structured wrongness. Models also hallucinate the very details design rounds probe — which database gives which guarantee, what a service's real limits are. And the Stack Overflow 2025 developer survey found 66% of developers frustrated by AI answers that are "almost right, but not quite": in an interview, "almost right" is a fail. Use AI for volume, humans for calibration, and keep a page of every mock-interviewer claim you later found to be false.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs and weekly maintenance set (ledger) | 15% |
| P1 · System and low-level design portfolio | 20% |
| P2 · Full mock loop, as candidate and as interviewer | 20% |
| Simulation day (week 13) | 10% |
| P3 · Pipeline report and negotiation plan | 15% |
| Final loop with external interviewers (AI off) | 20% |

**Mastery gate.** You pass when you can show all five:

1. **Design, under the clock.** Three 45-minute system designs, recorded, on questions you had not seen, each scored at or above the hiring bar by two different interviewers (at least one a working engineer who is not a classmate) — including scope clarification, an API, a data model, a scaling plan, named failure modes and one trade-off you volunteered and defended.
2. **Depth in your field.** One deep-dive round in your major's format passed at the bar, plus survival of four levels of "why" on three topics from your own resume, drilled by someone trying to break you.
3. **A complete loop.** A five-round mock loop in one day (coding, system design, low-level or specialty, behavioural, hiring-manager), AI off, scored on published rubrics with at least a hire recommendation overall — plus three loops you *ran* as the interviewer, with written, rubric-scored feedback the candidate found useful.
4. **AI-mediated rounds.** One AI-conducted interview and one AI-allowed coding round completed, with written evidence that you found and corrected the model's defect, explained how you verified the result, and disclosed your tool use as the round required.
5. **A real pipeline with real numbers.** At least 40 targeted applications with at least 12 referral requests, the funnel measured at every stage, two documented experiments on the weakest stage with before/after rates, at least four live technical interviews with real employers, and a written negotiation plan plus a weighted decision framework prepared before any offer arrives. Offers are the aim, but the gate is the measured process, which is the part you control.

Self-learners meet this gate using peers from open-source communities, FOSS United and IndiaFOSS meetups, interview-practice communities and alumni networks for the human scoring; external interviewers can be working engineers you met through CAR301 contributions or your IND401 engagement. Three of the five items need another person; plan that from week 1.

## Industry reality

The loop taught here is the loop in use. Online assessments with AI proctoring are a standard first screen in India and globally; interviewing-as-a-service firms conduct technical screens on behalf of employers; asynchronous recorded and conversational AI interviews are widespread in high-volume hiring; and system-design rounds now appear in loops for mid-level and even new-grad roles at companies that did not use them five years ago. The source material for design rounds is public: the AWS Builders' Library documents the operational patterns Amazon's own engineers use, Google's *Site Reliability Engineering* books define SLOs and error budgets, and the classic papers (Dynamo, Bigtable, Spanner, Kafka, Raft, Facebook's memcache paper) are the origin of most interview "expected answers". Automated hiring tools are also now regulated: Illinois since 2020, New York City since 2023, and the EU AI Act's high-risk rules for employment systems phasing in — you are allowed to ask how you are being assessed.

**Interview questions from this course**

1. *Design a system that sends 10 million notifications a day across push, SMS and email.* Strong answer: clarify scope and SLOs first; API and data model; a queue with per-channel workers and rate limits per provider; idempotency so a retry cannot double-send; template and preference storage; dead-letter handling and observability; cost per million by channel; and the trade-off you chose on ordering or deduplication.
2. *How would you keep a payment confirmation correct when the provider's webhook can arrive twice, late, or never?* Strong answer: idempotency keys, an outbox or inbox table, at-least-once delivery with dedup, reconciliation against the provider, a timeout path that neither charges nor silently drops, and an audit log.
3. *Here is a service whose p99 latency doubled last Tuesday. Find out why.* Strong answer: define the symptom precisely, check what changed (deploys, config, traffic, dependencies), look at per-endpoint and per-dependency breakdowns, consider queueing and GC and connection-pool saturation, form the cheapest discriminating test for each hypothesis, and say what you would roll back first.
4. *Tell me about a time you were wrong about something technical.* Strong answer: a real decision, the evidence that changed your mind, what it cost, how you told people, and the practice you changed — with no blame redirected.
5. *An AI tool wrote most of this function. Walk me through it and tell me what is wrong.* Strong answer: read it line by line aloud, identify the actual defect (off-by-one, missing error path, wrong complexity, insecure default, non-existent API), state how you would verify (test it, run it, check the docs), and be explicit about what you would not merge.

## Resources (free first)

- **In this repository:** [03_system_design](../../06_career_and_market_readiness/03_system_design/README.md) (building blocks, estimation, case studies, low-level design) ; [04_ai_driven_interviews](../../06_career_and_market_readiness/04_ai_driven_interviews/README.md) (question banks, rubrics, simulation days, running a mock with any LLM) ; [07_job_search_offers_negotiation](../../06_career_and_market_readiness/07_job_search_offers_negotiation/README.md) ; [01_market_map](../../06_career_and_market_readiness/01_market_map/README.md)
- **System design:** The System Design Primer — https://github.com/donnemartin/system-design-primer ; AWS Builders' Library — https://aws.amazon.com/builders-library/ ; *Site Reliability Engineering* (free) — https://sre.google/sre-book/table-of-contents/ ; "Latency Numbers Every Programmer Should Know", interactive version — https://colin-scott.github.io/personal_website/research/interactive_latency.html ; Martin Kleppmann's lecture notes and talks — https://martin.kleppmann.com/
- **Papers behind the expected answers:** DeCandia et al., "Dynamo: Amazon's Highly Available Key-value Store" (SOSP 2007) ; Chang et al., "Bigtable" (OSDI 2006) ; Corbett et al., "Spanner" (OSDI 2012) ; Ongaro and Ousterhout, "In Search of an Understandable Consensus Algorithm" (USENIX ATC 2014) — https://raft.github.io/raft.pdf ; Nishtala et al., "Scaling Memcache at Facebook" (NSDI 2013) ; Dean and Barroso, "The Tail at Scale" (*Communications of the ACM*, 2013) — https://dl.acm.org/doi/10.1145/2408776.2408794
- **Interview practice:** Tech Interview Handbook — https://www.techinterviewhandbook.org/ ; interviewing.io's blog and recorded interviews — https://interviewing.io/blog ; Pramp-style peer mocks through your own community; your CAR301 ledger for the maintenance set
- **Behavioural:** Amazon's publicly published Leadership Principles, as a worked example of a competency frame (search for "Amazon Leadership Principles" on amazon.jobs)
- **Compensation:** Levels.fyi — https://www.levels.fyi/ ; AmbitionBox — https://www.ambitionbox.com/ ; Glassdoor — https://www.glassdoor.co.in/ (treat all three as noisy, self-reported ranges)
- **Your rights in automated hiring:** Illinois Artificial Intelligence Video Interview Act (820 ILCS 42, in force 1 Jan 2020) ; NYC Department of Consumer and Worker Protection, Automated Employment Decision Tools (Local Law 144 of 2021) — https://www.nyc.gov/site/dca/about/automated-employment-decision-tools.page ; European Commission, AI Act regulatory framework — https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
- **Paid, optional:** Martin Kleppmann, *Designing Data-Intensive Applications*; Alex Xu, *System Design Interview* (volumes 1–2); Laszlo Bock, *Work Rules!* (for why structured interviews exist); Chris Voss, *Never Split the Difference* (negotiation).

## Sources

- Brynjolfsson, Chandar and Chen, "Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence" (Stanford Digital Economy Lab, Nov 2025) — https://digitaleconomy.stanford.edu/app/uploads/2025/12/CanariesintheCoalMine_Nov25.pdf (checked 2026-10)
- Stack Overflow Developer Survey 2025, AI section (66% frustrated by answers that are "almost right, but not quite") — https://survey.stackoverflow.co/2025/ai (checked 2026-10)
- Google Cloud, "Announcing the 2025 DORA report" (24 Sep 2025) — https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report (checked 2026-10)
- Illinois Artificial Intelligence Video Interview Act, 820 ILCS 42 (effective 1 January 2020); the statute text is published in the Illinois Compiled Statutes on ilga.gov (cited by title; confirm the current section numbering before quoting it)
- New York City Local Law 144 of 2021, Automated Employment Decision Tools; enforcement by the Department of Consumer and Worker Protection began 5 July 2023 — https://www.nyc.gov/site/dca/about/automated-employment-decision-tools.page (checked 2026-10)
- European Commission, "Regulatory framework for AI" (employment and worker-management systems are classified high-risk under Annex III) — https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai (checked 2026-10)
- Rajkumar et al., "A causal test of the strength of weak ties", *Science* 377 (2022) — https://www.science.org/doi/10.1126/science.abl4476 (checked 2026-10)
- Dean and Barroso, "The Tail at Scale", *Communications of the ACM* 56(2), 2013 — https://dl.acm.org/doi/10.1145/2408776.2408794 (checked 2026-10)
- Ongaro and Ousterhout, "In Search of an Understandable Consensus Algorithm" (USENIX ATC 2014) — https://raft.github.io/raft.pdf (checked 2026-10)
- GitHub Octoverse 2025 (28 Oct 2025, updated 28 Feb 2026) — https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/ (checked 2026-10)

_Last reviewed: 2026-10_
