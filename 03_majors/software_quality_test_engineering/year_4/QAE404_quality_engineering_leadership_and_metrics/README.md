# QAE404 · Quality Engineering Leadership and Metrics

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 8 | 4 (≈ 120 hours) | L3 → L4 | [QAE304](../../year_3/QAE304_testing_in_ci_cd_and_test_infrastructure/README.md); uses [QAE301](../../year_3/QAE301_testing_foundations_and_test_design_techniques/README.md) (risk, reporting) | [LCH502 Career Launch and Founder Studio](../../../../05_shared_years_3_to_5/LCH502_career_launch_and_founder_studio/README.md); the strategy artefact for [CAR401](../../../../05_shared_years_3_to_5/CAR401_career_lab_ii_interviews_system_design_and_ai/README.md) and the [QAE flagship project](../../../../06_career_and_market_readiness/05_industry_projects/QAE_software_quality_test_engineering.md) |

Part of the [Software Quality and Test Engineering major](../../README.md). Every earlier course in this major produced evidence. This one is about what an organisation does with it: who decides that a release is safe enough, which numbers a leadership team should see, how a quality function is staffed and budgeted, what happens after an incident, and how to say "this should not ship" to someone senior and be listened to. It is a leadership course taught as engineering: every claim needs a measurement, and every metric gets interrogated for how it will be gamed.

## Why this course matters now

The delivery picture changed and quality leadership has to answer for it. DORA's 2025 research found AI adoption positively related to delivery throughput and negatively related to delivery stability, and DORA now tracks five delivery metrics including deployment rework ([DORA](https://dora.dev/guides/dora-metrics/), [2025 report](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report)). Stack Overflow's 2025 survey found 66% of developers frustrated by AI answers that are "almost right, but not quite" ([Stack Overflow](https://survey.stackoverflow.co/2025/ai)). Capgemini's World Quality Report 2025–26 found only 15% of organisations had scaled generative AI in quality assurance despite 43% experimenting, with 58% citing adoption difficulties and 60% struggling with secure, scalable test data; it also ranked generative AI the top skill for quality engineers ([Capgemini](https://www.capgemini.com/insights/research-library/world-quality-report-2025-26/)). At the same time, the role mix is shifting: the US Bureau of Labor Statistics projects quality-assurance analysts and testers at +6% for 2025–35 against +10% for software developers ([BLS](https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm)), and NASSCOM expects Indian tech hiring to move "from volume to skill mix" ([NASSCOM](https://nasscom.in/knowledge-center/publications/technology-sector-india-strategic-review-2026)). Someone in every engineering organisation has to decide what quality means under those conditions, measure it without lying, and spend a budget on it. This course trains that person.

## Learning outcomes

By the end you can:

1. **Write** a quality strategy for a named product and organisation: scope, risks, approach, metrics, owners, 90-day and 12-month plans.
2. **Define** a metric properly — definition, data source, owner, cadence, target and gaming risk — and **refuse** the metrics that cannot be defined that way.
3. **Build** a metric set that connects delivery (DORA), suite health, escaped defects and customer-felt quality, with baselines and honest trends.
4. **Make and defend** a release decision from evidence, and **write** residual risk a product owner can act on.
5. **Run** an incident process that produces changes: blameless postmortems, contributing factors, defect classification, and action items that get done.
6. **Choose** an organisational model for quality (embedded, central platform, hybrid) for a given company stage, and **argue** the trade-offs.
7. **Build** a business case: cost of poor quality, build versus buy, vendor evaluation, cost per test run, headcount versus automation, with numbers a finance team accepts.
8. **Hire, level and grow** quality engineers: work-sample interviews, rubrics, career ladders, and the manual-QA-to-SDET transition.
9. **Influence** without authority: executive communication, negotiating scope and dates, saying no with evidence, and escalating an ethical concern.
10. **Set** policy for AI in the delivery pipeline: what agents may do, what evidence AI features need before release, and which skills the team keeps practising manually.

## Chapters and lessons

### Chapter 1 · What a quality leader actually owns (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Strategy versus plan | A quality strategy (what risks we manage, how, with what evidence) against a test plan (what we will run next sprint); scope boundaries with security, SRE and product | Write the one-page strategy skeleton for your chosen product |
| 1.2 Organisational models | Embedded QE in product teams, a central QE platform team, hybrid, and the "no QA" model; what each optimises and what each loses; how each fails | Match four real company situations to a model and name the failure mode of each |
| 1.3 Accountability | RACI for quality decisions, who signs a release, where the QE lead's authority actually comes from (evidence and trust) | Draw the decision rights for a release at a 40-engineer company |
| 1.4 "Quality is everyone's job" | Why the slogan is true and how it becomes an excuse; what remains irreducibly the quality function's work | Rewrite the slogan as three concrete commitments with owners |

**Check your understanding:** What does a central QE platform team do that an embedded engineer cannot? Why is the release signature the clearest statement of a quality model? Which part of quality work cannot be distributed to feature teams?

### Chapter 2 · Metrics that survive contact with incentives (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Defining a metric | The six fields: definition, data source, owner, cadence, target or direction, gaming risk; why a metric without a source is an opinion | Define 8 metrics in full; reject 2 that cannot be defined |
| 2.2 Goodhart's law in practice | How test-case counts, pass rates, automation percentage and coverage targets get gamed; the SPACE framework's argument for balanced sets | Describe, for each of your 8 metrics, the fastest way a team could game it |
| 2.3 Delivery metrics | DORA's five metrics (change lead time, deployment frequency, change fail rate, failed-deployment recovery time, deployment rework), where the data comes from, and their limits for quality | Compute all five for a public repository or your own pipeline |
| 2.4 Suite and pipeline health | Flaky rate, p95 feedback time, suite duration, diff coverage and diff mutation, quarantine size and age, selection miss rate | Build the suite-health dashboard from [QAE304](../../year_3/QAE304_testing_in_ci_cd_and_test_infrastructure/README.md) data |
| 2.5 Escaped defects | Defect detection percentage, escape rate by severity, time-to-detect, defects per release, defect classification (orthogonal defect classification as a scheme) | Compute the escape rate for a provided release history; name its biggest measurement flaw |

**Check your understanding:** Why is automation percentage a vanity metric? Which DORA metric is most misleading on its own, and why? What is the hardest part of measuring escaped defects honestly?

### Chapter 3 · Quality the customer feels (week 3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 SLOs and error budgets | Service level indicators and objectives, error budgets as a shared decision rule between quality and velocity, burn alerts | Write SLOs and an error-budget policy for three user journeys |
| 3.2 Client-side signals | Crash-free sessions and users, Android vitals (crash and ANR rates against Google Play's published thresholds), web Core Web Vitals field data, app-store ratings and review mining | Build the client-quality view for a real app from public and instrumented data |
| 3.3 Support and voice-of-customer | Ticket taxonomy, defect-origin analysis from tickets, the ratio of user-reported to internally-found defects, the limits of NPS and CSAT | Classify 50 provided tickets; report the internally-found ratio and what it implies |
| 3.4 Cost of poor quality | Rework, support cost, churn, incident cost, opportunity cost; building a defensible estimate with stated assumptions | Estimate the cost of poor quality for one defect class, with every assumption listed |

**Check your understanding:** Why is an error budget a quality metric and a planning tool at once? What does a high user-reported-to-internal defect ratio tell you about your test strategy? Why must a cost-of-poor-quality figure show its assumptions?

### Chapter 4 · The release decision (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Readiness reviews | Entry and exit criteria that mean something, the evidence pack, who attends, how long it takes, what makes it theatre | Run a release readiness review for a provided release; produce the decision record |
| 4.2 Risk at release | Risk registers from [QAE301](../../year_3/QAE301_testing_foundations_and_test_design_techniques/README.md), residual-risk statements, known-issue lists, the difference between "tested" and "safe" | Write the residual-risk statement for a release with two unfixed high-severity issues |
| 4.3 Risk controls instead of delay | Feature flags, staged and canary rollouts with numeric halt criteria, dark launches, kill switches, rollback and its limits (database migrations, mobile stores) | Design the control set that lets a risky feature ship this week |
| 4.4 Saying no | How to block a release with evidence, what to offer instead, escalation paths, documenting the decision and the outcome | Role-play blocking a release against a senior stakeholder; then review the recording |

**Check your understanding:** What makes a readiness review worth the hour? Why is a canary with halt criteria often better than a week of extra testing? What do you do when you are overruled?

### Chapter 5 · Incidents and learning (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Severity and response | Severity definitions, incident command roles, communication during an incident, the quality function's role (evidence, reproduction, regression tests) | Write the severity matrix and the QE responsibilities for each level |
| 5.2 Blameless postmortems | Contributing factors over single root causes, counterfactual thinking as a trap, timelines from evidence, "human error" as an unfinished answer | Write the postmortem for a provided incident |
| 5.3 Action items that happen | Sizing actions, owners and dates, tracking completion rates, resisting the "add more process" reflex, the regression test as the minimum action | Audit 20 provided action items; predict which will not be done, and say why |
| 5.4 Learning across incidents | Classifying defects and incidents to find patterns, trend analysis, reading public postmortems (the CrowdStrike 2024 analysis as a worked case) | Classify 15 incidents; name the two systemic changes the pattern justifies |

**Check your understanding:** Why does "human error" never finish a postmortem? What is the completion rate of action items in the set you audited, and what explains it? Which systemic change would you fund first?

### Chapter 6 · Shift left and shift right (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Prevention economics | Where defects originate versus where they are found, the cost curve, definition of done as the cheapest control | Map origin and detection for 30 past defects; find the biggest gap |
| 6.2 Shift-left practices | Specification review, example mapping, acceptance criteria discipline, test-first culture, code review standards for tests, pairing | Run an example-mapping session on a real story; report what it changed |
| 6.3 Shift-right practices | Synthetic monitoring, canary analysis, feature-flag experiments, chaos and fault injection (see [OPS402](../../../devops_sre_platform_engineering/year_4/OPS402_chaos_engineering_and_resilience/README.md)), observability-driven quality | Add one synthetic journey and one fault-injection experiment; report what each found |
| 6.4 Balancing the two | When testing in production is responsible and when it is negligence; data protection limits; what must never be tested in production | Write the testing-in-production policy, including its prohibitions |

**Check your understanding:** Why is a specification review a quality activity with a better return than a test? Which shift-right practice would you add first to a team with a weak suite? What must never be tested in production, and why?

### Chapter 7 · Money (week 7)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Budgeting a quality function | Headcount, tooling, device clouds, CI compute, eval costs for AI features, training; fixed versus variable costs; cost per pull request and per release | Build the annual QE budget for a 40-engineer organisation |
| 7.2 Build versus buy | What to build (domain fixtures, data services, matrices), what to buy (device clouds, eval platforms, scanners), exit cost and lock-in, open source with maintenance cost | Write the build-versus-buy decision for three capabilities |
| 7.3 Vendor evaluation | Requirements from risk, a time-boxed pilot with a protocol (the method from [QAE401](../QAE401_ai_in_testing_generated_tests_self_healing/README.md)), reference calls, total cost of ownership, contract terms a tester should read | Run a structured evaluation of two tools in one category; write the recommendation |
| 7.4 Outsourcing and services | Services-company engagement models, offshore and managed testing, what transfers badly, quality of a vendor's own evidence, the Indian services market's shift to "quality engineering" | Write the evaluation criteria you would apply to a testing-services proposal |
| 7.5 Making the case | Framing a quality investment in the language of revenue, risk and cost; what a finance partner needs; what a CTO needs | Present a ₹40-lakh investment case in 5 minutes with a one-page appendix |

**Check your understanding:** Which quality capability is almost always cheaper to buy? What is the number a finance partner will ask for first? How do you make a case for work whose payoff is an absence of incidents?

### Chapter 8 · People (weeks 8–9)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Hiring | Role definition, sourcing, work-sample interviews over trivia, structured rubrics, calibration across interviewers, reducing bias, candidate experience; AI use in interviews (some employers ban it, some require it) | Design a complete SDET loop with a work sample and a rubric |
| 8.2 Levelling and ladders | What distinguishes an SDET II from a senior; test architect versus manager tracks; writing level expectations that are observable | Write the level expectations for three levels of your team |
| 8.3 Growing the team you have | The manual-QA-to-SDET transition (the major's fast track), pairing and rotation, learning budgets, measuring capability growth without infantilising people | Write a 6-month development plan for a manual tester who wants to be an SDET |
| 8.4 Difficult conversations | Underperformance, a senior engineer who refuses to write tests, a team that reruns flaky tests instead of fixing them, burnout and on-call fairness | Role-play two of these; write what you would do differently |
| 8.5 Distributed teams | Time zones, handover quality, written culture, inclusion of a team split across sites, keeping decision records | Write the handover protocol for a two-site QE team |

**Check your understanding:** Why does a work sample predict better than a quiz? What observable behaviour separates your senior level from your mid level? What do you do about the engineer who reruns flaky tests?

### Chapter 9 · Influence and communication (weeks 10–11)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Reports leaders read | One page, one message, the three numbers, the trend, the decision requested; what to cut; why dashboards alone fail | Write the monthly quality report for your product |
| 9.2 Talking to each audience | Product (risk to outcomes), engineering (feedback time and flakiness), security and legal (evidence and compliance), executives (money and risk) | Rewrite the same finding four ways; have classmates judge the fit |
| 9.3 Negotiation | Scope, dates and quality as three variables; offering options rather than refusals; pre-agreed quality bars; handling "just ship it" | Negotiate a date with a product role-play using an options-based approach |
| 9.4 Ethics and escalation | When a quality concern becomes an ethical obligation (safety, money, privacy, accessibility law), the escalation ladder, documenting your position, whistle-blowing as a last resort; the professional duties in [PRO301](../../../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/README.md) | Write the memo you would send when told to ship a known data-exposure bug |

**Check your understanding:** What are the three numbers on your one-page report, and why those? What do you offer instead of "no"? At what point does a quality concern stop being a judgement call?

### Chapter 10 · Standards, audits and regulated contexts (week 12)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 The standards you will be asked about | ISO/IEC/IEEE 29119 (test process and documentation) and the criticism of it, ISO/IEC 25010:2023 quality characteristics, test maturity models and their honest value | Map your strategy onto 29119's documentation set; justify what you omit |
| 10.2 Evidence for auditors | Traceability from requirement to test to result, retention, change control, access control, signatures; making audit evidence a by-product of normal work | Produce an audit-evidence pack from your existing pipeline artefacts |
| 10.3 Regulated and safety-critical work | What changes when software is a medical device (IEC 62304) or avionics (DO-178C, including MC/DC coverage): independence, documentation, tool qualification | Compare your current process with what a regulated context would require |
| 10.4 Compliance in India | DPDP Act and Rules for test data, SEBI's accessibility circular for regulated entities, CERT-In reporting, sector rules; making compliance evidence continuous | Write the compliance evidence calendar for an illustrative Indian fintech |

**Check your understanding:** Why do many teams reject 29119 while still needing traceability? What makes audit evidence cheap instead of a project? Which single control changes most in a regulated context?

### Chapter 11 · Quality strategy for AI-era delivery (week 13)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Governing AI-written code and tests | Review requirements, ownership of generated tests, protected test paths, agent permissions, provenance, the policies from [QAE401](../QAE401_ai_in_testing_generated_tests_self_healing/README.md) | Write the organisation's policy for agents in the pipeline |
| 11.2 Release requirements for AI features | What evidence an AI feature needs before shipping (eval suite, judge validation, safety and guardrail results, rollback plan) from [QAE402](../QAE402_testing_ai_systems_evals_and_non_determinism/README.md) | Write the AI-feature release checklist and who signs each item |
| 11.3 Metrics that change | Throughput up and stability down (DORA 2025): what to watch; review-time and rework metrics; eval pass rates as release gates; cost per release including model spend | Extend your metric set for an organisation shipping AI features |
| 11.4 Skills and the team | Planning the skill mix as tasks automate; what stays manual as deliberate practice; retraining paths; hiring for judgement | Write the 12-month capability plan for a 10-person QE team |
| 11.5 Vendor claims | Reading an "AI-powered quality" pitch; demanding a pilot protocol; the 43%-versus-15% gap as your negotiating evidence | Review a real vendor page; list the five questions you would ask before a pilot |

**Check your understanding:** Which metric would first show that AI-assisted delivery is hurting your stability? What evidence would you require before an AI feature ships to all users? Which skills do you keep practising manually, and why?

### Chapter 12 · Write and defend the strategy (week 14)
| Lesson | What you learn | Practice |
|---|---|---|
| 12.1 The document | Structure: context, risks, approach, metrics with baselines, organisation, investment, 90-day plan, 12-month plan, what we will stop doing | Finish P2's strategy document |
| 12.2 The defence | Presenting to a panel playing CTO, product director and finance; handling hostile questions; what to concede | P2 and P3 panel |
| 12.3 The first 90 days | Sequencing: measure, fix the loudest pain, build trust, then change structure; what not to do in month one | Write your 90-day plan with weekly milestones |

**Check your understanding:** What is the one sentence at the top of your strategy? Which commitment in it will be hardest to keep? What will you stop doing to pay for it?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Organisational models and decision rights | Strategy skeleton |
| 2 | 2 | Lab 2 · Define 8 metrics and their gaming risks | Metric definitions (AI off) |
| 3 | 3 | Lab 3 · Customer-felt quality view | **P1 due** |
| 4 | 4 | Lab 4 · Readiness review and residual risk | Decision record |
| 5 | 5 | Lab 5 · Postmortem and action-item audit | — |
| 6 | 6 | Lab 6 · Example mapping and a synthetic journey | Mid-term (AI off) |
| 7 | 7 | Lab 7 · Budget, build-versus-buy, vendor evaluation | Investment case |
| 8 | 8 | Lab 8 · Hiring loop with a work sample and rubric | — |
| 9 | 8 | Lab 9 · Difficult conversations role-play | Development plan |
| 10 | 9 | Lab 10 · One-page report and four audiences | **P2 draft** |
| 11 | 9 | Negotiation and escalation role-play | Ethics memo |
| 12 | 10 | Audit-evidence pack | — |
| 13 | 11 | AI policy and AI-feature release checklist | Policy set |
| 14 | 12 | P2 and P3 panels | **P2 and P3 due** |
| 15 | Review | Leadership simulation day | Final exam (AI off): strategy and release decision from evidence |

## Working with AI in this course

- **Use AI for:** drafting and restructuring documents you have already thought through; summarising incident timelines from logs and chat transcripts; clustering support tickets for a taxonomy; building dashboard queries; generating interview work-sample scenarios; rehearsing a difficult conversation as a role-play partner.
- **Do without AI (drills):** the metric definitions and their gaming analysis; the release decision and the residual-risk statement; the postmortem's contributing-factor analysis; the investment case's assumptions; the ethics memo; the mid-term and final. These are judgement artefacts that you will be asked to defend as your own in a real room.
- **Verify AI output by:** checking every number against its stated source; rejecting any metric you cannot define in the six fields; reading every citation in a document before you send it; testing a drafted policy against three real scenarios; having a classmate play the sceptical executive before the real one does.
- **Where AI still fails here (show it):** your course log should record what happened when you tried it. Common and instructive failures: generated "industry benchmark" numbers with no source or with a misattributed one; metric sets that look balanced but are all gameable in the same direction; postmortems that name a single root cause and a person; strategies full of initiatives with no owner, no baseline and nothing stopped to pay for them; confident regulatory claims that do not match the actual text of the rule. Each entry needs the prompt, the output and what was wrong with it.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (10) | 20% |
| P1 · Metric set with baselines | 15% |
| P2 · Quality strategy and defence | 30% |
| P3 · Leadership simulation (incident, release, negotiation) | 20% |
| Mid-term (AI off) | 5% |
| Final exam (AI off) | 10% |

**Mastery gate.** You pass when you can: (1) defend a quality strategy for a 40-engineer product to a panel playing CTO, product director and finance: metrics with real baselines, an organisational model with trade-offs stated, an investment case with assumptions, a 90-day plan, and at least one thing the organisation will stop doing; (2) with AI off, make a release decision in 45 minutes from a provided evidence pack and write the residual-risk statement, and defend it when the panel pushes back; (3) run a blameless postmortem on a provided incident that produces contributing factors, three actions with owners and dates, and a regression test — with no person named as a cause; (4) present a one-page monthly quality report that a sceptical executive accepts as honest, and say for each metric how it could be gamed.

## Industry reality

The titles are QA Manager, Test Architect, QE Lead, Head of Quality Engineering, and increasingly Director of Developer Productivity where test infrastructure sits (see the [market page](../../../../06_career_and_market_readiness/01_market_map/roles/QAE_software_quality_test_engineering.md)). Two structural facts shape the work in India. First, the services market sells testing as "quality engineering": Coforge acquired the Hyderabad testing specialist Cigniti in stages and announced closure of the acquisition on 30 April 2026 ([Coforge](https://news.coforge.com/newsroom/press-release/coforge-successfully-closes-cigniti-acquisition)), so a large share of quality leadership roles are in a client-delivery context with its own metrics and contracts. Second, product companies increasingly fold quality leadership into platform or developer-productivity organisations, where the currency is feedback time, flaky rate and delivery stability rather than test-case counts. The public material a leader is expected to know: DORA's metrics guide and annual report, the SPACE framework, Google's testing culture chapters in *Software Engineering at Google*, the World Quality Report for industry context, and public incident analyses such as CrowdStrike's 2024 root-cause report.

**Interview questions from this course**

1. *You join a 40-engineer company with no quality function. What do you do in 90 days?* Strong answer: measure first (escape rate, feedback time, flaky rate, incident history), fix the loudest pain to earn trust, set a small metric set with baselines, agree the release decision rights, then change structure; names what will not be attempted in month one.
2. *Which three metrics would you show the CEO?* Strong answer: one customer-felt measure (crash-free sessions, SLO attainment, user-reported defect ratio), one delivery measure (change fail rate or recovery time), one risk measure (escaped high-severity defects or error-budget burn); each with a baseline, a trend and its gaming risk; explicitly rejects pass rates and test counts.
3. *A director tells you to ship despite a known data-exposure bug.* Strong answer: state the risk and the legal exposure in writing, offer controls (flag off, canary, partial rollout, hotfix plan), escalate through the documented ladder, record the decision and who made it, and treat privacy and safety as a line that does not move.
4. *Your flaky rate is 4% and nobody cares. How do you change that?* Strong answer: make the cost visible in hours and failed deploys, stop silent retries, quarantine with owners and deadlines, fix central infrastructure causes yourself, set a team budget with visible reporting, and bring a before/after number to leadership.
5. *How does your strategy change when half the code is AI-assisted?* Strong answer: watch stability metrics and rework; strengthen review, gates and diff-level mutation; protect test files from agents; add eval requirements for AI features; keep manual design drills to preserve judgement; cites DORA's throughput-versus-stability finding rather than opinion.

## Resources (free first)

- **Delivery and productivity:** [DORA metrics guide](https://dora.dev/guides/dora-metrics/) and [DORA research](https://dora.dev/research/) ; [Forsgren et al., "The SPACE of Developer Productivity" (ACM Queue, 2021)](https://queue.acm.org/detail.cfm?id=3454124) ; [Google Cloud, 2025 DORA report announcement](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report).
- **Quality culture and testing at scale:** *Software Engineering at Google*, chapters 11–14 and 23 — https://abseil.io/resources/swe-book/ ; [Google Testing Blog](https://testing.googleblog.com/).
- **Reliability and release safety:** [Google SRE book](https://sre.google/sre-book/table-of-contents/) (SLOs, error budgets, postmortem culture) and [The SRE Workbook](https://sre.google/workbook/table-of-contents/) ; [OpenFeature](https://openfeature.dev/) for feature-flag standards.
- **Incidents:** [Etsy's debriefing facilitation guide](https://extfiles.etsy.com/DebriefingFacilitationGuide.pdf) ; [CrowdStrike Channel File 291 root-cause analysis (2024)](https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf) ; the [learning-from-incidents](https://www.learningfromincidents.io/) community writing.
- **Standards:** [ISO/IEC 25010:2023 catalogue page](https://www.iso.org/standard/78176.html) ; ISO/IEC/IEEE 29119 (search its parts on [iso.org](https://www.iso.org/)) ; [ISTQB free syllabi](https://istqb.org/certifications/) including test management ; DO-178C and MC/DC background in free NASA and FAA technical reports (search [NTRS](https://ntrs.nasa.gov/)) ; IEC 62304 (medical device software lifecycle), catalogue page on iso.org.
- **Industry context:** [Capgemini World Quality Report 2025–26](https://www.capgemini.com/insights/research-library/world-quality-report-2025-26/) ; [BLS Occupational Outlook for QA analysts and testers](https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm) ; [NASSCOM Strategic Review 2026](https://nasscom.in/knowledge-center/publications/technology-sector-india-strategic-review-2026) ; [Stack Overflow Developer Survey 2025 (AI section)](https://survey.stackoverflow.co/2025/ai).
- **Management craft:** [Will Larson, *An Elegant Puzzle* and *Staff Engineer* material on his site](https://lethain.com/) (free essays) ; [Camille Fournier's writing on engineering management](https://skamille.medium.com/) ; [Julia Evans's debugging and communication zines](https://jvns.ca/) (free posts) for how to explain technical risk simply.
- **Paid, optional:** Forsgren, Humble and Kim, *Accelerate* ; Fournier, *The Manager's Path* ; Larson, *An Elegant Puzzle*.

## Sources

All checked October 2026.

- DORA, "DORA's software delivery performance metrics" (five metrics; updated 5 Jan 2026) — https://dora.dev/guides/dora-metrics/ ; Google Cloud, "Announcing the 2025 DORA report" (24 Sep 2025; AI adoption, throughput and stability) — https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report
- Forsgren, Storey, Maddila, Zimmermann, Houck and Butler, "The SPACE of Developer Productivity" (ACM Queue, 2021) — https://queue.acm.org/detail.cfm?id=3454124
- Capgemini, World Quality Report 2025–26 (43% experimenting, 15% scaled, 58% adoption challenges, 60% test-data difficulty, generative AI the top-ranked skill at 63%) — https://www.capgemini.com/insights/research-library/world-quality-report-2025-26/
- Stack Overflow Developer Survey 2025, AI section (66% frustrated by "almost right" AI answers) — https://survey.stackoverflow.co/2025/ai
- US BLS, Occupational Outlook Handbook: Software Developers, Quality Assurance Analysts, and Testers (2025–35 projections) — https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm
- NASSCOM, Technology Sector in India: Strategic Review 2026 — https://nasscom.in/knowledge-center/publications/technology-sector-india-strategic-review-2026
- Coforge, "Coforge successfully closes Cigniti acquisition" (30 Apr 2026) — https://news.coforge.com/newsroom/press-release/coforge-successfully-closes-cigniti-acquisition
- CrowdStrike, Channel File 291 Incident Root Cause Analysis (6 Aug 2024) — https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf
- Google, Site Reliability Engineering book and workbook (SLOs, error budgets, postmortems) — https://sre.google/sre-book/table-of-contents/ , https://sre.google/workbook/table-of-contents/
- Android vitals and Google Play's bad-behaviour thresholds — https://developer.android.com/topic/performance/vitals
- Deque, summary of SEBI's accessibility circular (2025) — https://www.deque.com/blog/sebi-sets-a-new-standard-for-digital-accessibility-in-finance-in-india/ ; PIB, DPDP Rules notified (14 Nov 2025) — https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014

Cited by name without a URL because the documents are paywalled or no single stable link could be confirmed: ISO/IEC/IEEE 29119 parts (test processes, documentation, techniques); IEC 62304 (medical device software lifecycle processes); RTCA DO-178C (software considerations in airborne systems), whose MC/DC requirement is covered in [QAE301](../../year_3/QAE301_testing_foundations_and_test_design_techniques/README.md); and Chillarege et al., "Orthogonal Defect Classification" (IEEE Transactions on Software Engineering, 1992).

_Last reviewed: 2026-10_
