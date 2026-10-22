# FDE · Forward Deployed Engineering: interview question bank

| Role and market | Levels | Practise with | Score with |
|---|---|---|---|
| [FDE role page](../../01_market_map/roles/FDE_forward_deployed_engineering.md) · [Forward Deployed Engineering major](../../../03_majors/forward_deployed_engineering/README.md) | NG → Mid → Sr | [Day 6 simulation](../simulation_days.md#6-day-6-ai-engineer-or-forward-deployed-engineer-mid-level) · [Mock kit 4.3](../how_to_run_a_mock_with_any_llm.md#43-system-design-60-minutes) · [Mock kit 4.12](../how_to_run_a_mock_with_any_llm.md#412-hiring-manager-45-minutes) | [Rubrics](../rubrics.md), especially sections 5, 7, 8 and 11 |

Forward deployed engineering interviews test a combination most loops do not: can you build, and can you be the only engineer in a room full of a customer's people. Expect a coding or integration exercise, a decomposition round where a vague business goal has to become a problem worth solving, a role-play with a sceptical customer, and a design round full of constraints you cannot change (legacy systems, single sign-on, data residency, no production access). Titles vary — forward deployed engineer, deployment strategist, solutions architect, implementation engineer, applied AI architect — and so do the loops; the [role page](../../01_market_map/roles/FDE_forward_deployed_engineering.md) maps them.

Loops here are **not standardised**. What employers state publicly: OpenAI says skills assessments "may include: pair coding interviews, take-home projects, technical tests", that rules on AI tool use vary by interview, and that final rounds typically take four to six hours with four to six interviewers ([OpenAI interview guide](https://openai.com/interview-guide/)); Anthropic's guidance says live interviews are without AI assistance unless stated otherwise ([Anthropic](https://www.anthropic.com/candidate-ai-guidance)).

## 1. The typical loop

| Round | Duration | What it tests | AI policy you may meet | Mock brief |
|---|---|---|---|---|
| Recruiter and motivation screen | 30 min | Why this role rather than product engineering; travel, ambiguity, customer exposure | AI-off | Kit 4.12 |
| Coding | 45–60 min | Practical coding: parsing, API clients, data wrangling; DSA at some employers | AI-off at some, AI-on at others — ask | Kit 4.1 or 4.2 |
| Decomposition or case | 45–60 min | A vague goal; you ask questions, define the problem, propose data, a plan and success metrics | AI-off | Day 6, 09:30 brief |
| Integration or build exercise | 2–8 hours, or a take-home | Connect to an unfamiliar API or dataset and produce something working under time pressure | Often AI-allowed with a live defence | Kit 4.2 |
| Customer role-play | 30–45 min | An interviewer plays a sceptical customer, an IT security lead or an executive | AI-off | Kit 4.12 |
| System design under constraints | 60 min | Legacy systems, SSO, data residency, on-premises or restricted networks, evals | AI-off | Kit 4.3 |
| Written communication | 30 min or asynchronous | A design note, a status update, an executive summary | Varies; disclose if allowed | Kit 4.12 with a writing QUESTION |
| Behavioural | 45 min | Ownership, ambiguity, a deployment that went wrong | AI-off | Kit 4.11 |

**Level differences.** NG: build fast, ask good questions, write clearly, and show you can be put in front of a customer with supervision. Mid: own a deployment end to end — discovery, integration, evaluation, security review, measured outcome. Sr: own a portfolio, design solution architectures and business cases, operate in restricted environments, and turn repeated field work into product.

## 2. How to use this bank

Answer aloud with a timer, then open the guide. Two habits matter more here than elsewhere: **ask before you answer** (half of these questions are under-specified on purpose, exactly as the real rounds are), and **say the number** (what you would measure, against what baseline). Run any question as a mock by adding `QUESTION: <text>` to brief 4.12 for role-plays or 4.3 for design, and use the [Day 6 simulation](../simulation_days.md#6-day-6-ai-engineer-or-forward-deployed-engineer-mid-level) for a full day. Tags show the lowest level at which a question is common.

## 3. Questions

### The role

**Q1 · NG · What does a forward deployed engineer do that a product engineer does not? When is the model wrong for a company?**

<details><summary>Answer guide</summary>

- **Testing:** whether you understand the job you are applying for.
- **Strong answer:** the product engineer builds one capability for many customers; the forward deployed engineer builds many capabilities for one customer, inside that customer's systems, data and rules, and carries the business outcome rather than a component — Palantir, which built the model, describes exactly that contrast between its "Devs" and "Deltas" ([Palantir, Apr 2019](https://blog.palantir.com/dev-versus-delta-demystifying-engineering-roles-at-palantir-ad44c2a6e87)). The work is discovery, integration, deployment inside security and compliance constraints, adoption, and feeding patterns back to product. It is the wrong model when the product already fits without configuration, when the contract value cannot support an engineer's time, or when the company has no mechanism to turn field work into product and simply accumulates bespoke code it must maintain forever. a16z's case for the model is explicitly about trading gross margin for a position inside the customer's workflow ([a16z, Jun 2025](https://a16z.com/services-led-growth/)), so the honest answer includes the cost.
- **Common mistakes:** describing it as consulting or pre-sales; no view on when it is wrong.
- **Follow-ups:** how would you decide, after six months, that a deployment should be handed to a partner?
</details>

**Q2 · Mid · A hospital group's chief operating officer says: "Reduce our discharge delays." You have 20 minutes with her. What do you do with them?**

<details><summary>Answer guide</summary>

- **Testing:** the decomposition round, the signature interview of this role.
- **Strong answer:** do not propose a solution. Turn the goal into a measurable problem: what counts as a delay and how it is measured today; the current distribution (median and tail, by ward and day of week), because the tail is usually the money; what the delay costs (bed-days, cancelled admissions, overtime); which steps sit between the clinical decision and the bed being free (medication, transport, a letter, a signature, cleaning) and which is the actual constraint; who owns each step and whether they agree there is a problem; what data exists per step and whether it has timestamps; what has been tried and why it failed. Then name a hypothesis testable in weeks — for example that 60% of delays come from two steps, so the first deliverable is the measurement that proves or kills it — and what you need (access, a data extract, three interviews, one named owner). Close by agreeing the success metric and who will believe it. Say which answers would make you walk away: no measurement, no owner, no access.
- **Common mistakes:** proposing an AI assistant in minute three; asking only about data and not about people and process.
- **Follow-ups:** she says the problem is "staff don't follow the process". How do you test that?
</details>

**Q3 · Mid · A customer asks for "an AI agent for our support team". What do you ask before agreeing?**

<details><summary>Answer guide</summary>

- **Testing:** translating a solution request back into a problem.
- **Strong answer:** what is the pain in numbers — ticket volume, handling time, backlog, repeat contacts, satisfaction, cost per ticket — and which part this would fix. Then the specifics that decide feasibility: what share of tickets are answerable from documented knowledge versus needing a system action or a judgement call; whether that knowledge is written down and current; where it lives and what its permissions are; which systems the agent must read or change and whether it would be allowed to; what happens when it is wrong and who is accountable for an answer given to a customer; languages; latency; and what the support agents themselves think, since they will be the users. Then constraints: data residency, retention, whether customer data may leave the estate, approval from security and legal. Propose the smaller first version that proves value — drafting replies for a human to send, measured by acceptance rate and edit distance — and define the eval set before building anything.
- **Common mistakes:** agreeing and scoping a build; promising autonomy in phase one.
- **Follow-ups:** they insist on full automation at launch. What do you do?
</details>

**Q4 · Mid · Write the scope of a six-week pilot that the customer will sign and you can deliver.**

<details><summary>Answer guide</summary>

- **Testing:** scoping, which prevents most deployment failures.
- **Strong answer:** one business outcome stated as a measurable claim with a baseline ("reduce median time to first response for billing tickets from 4 h 10 m to under 1 hour for the 200-ticket pilot cohort"); the in-scope slice named narrowly (one team, one ticket type, one data source, one language) and an explicit out-of-scope list, the half people forget; the success criterion agreed in advance with whoever will judge it, including what result means "stop"; the access, data and people you need, with dates, since access is the usual cause of slippage; deliverables (a working tool in their environment, an eval report, a handover note); risks with owners; and the decision at the end — expand, iterate or stop — with the date it is taken. Add the two sentences that protect everyone: who is accountable on their side, and what the pilot deliberately does not prove.
- **Common mistakes:** scope defined by features rather than outcome; a success criterion invented after the results arrive.
- **Follow-ups:** in week four they ask for a second use case. What is your answer?
</details>

### Integration engineering

**Q5 · NG · Integrate with an unfamiliar REST API that has pagination, rate limits and flaky uptime. What does production-quality mean here?**

<details><summary>Answer guide</summary>

- **Testing:** the bread-and-butter coding round for this role.
- **Strong answer:** read the documentation for pagination style (cursors are the only kind safe against concurrent inserts), rate limits and their headers, error semantics, and whether an incremental or change-feed endpoint exists, which decides the whole design. Then build: explicit timeouts on every call; retries with exponential backoff and jitter, only on idempotent requests, honouring `Retry-After`; respect the documented rate limit rather than discovering it; pagination driven by the API's own next-cursor; an incremental sync keyed on a persisted watermark, with a scheduled full reconciliation because incremental syncs drift; idempotent writes into your store (upsert on a natural key, or an idempotency key outbound, as payment APIs require — see [Stripe](https://docs.stripe.com/api/idempotent_requests)); structured logging with a correlation identifier and counters for records read, written, skipped and failed; secrets from a store; and a dead-letter path so one bad record cannot stop the run. What makes it *customer-ready*: the run is resumable, it says clearly what it did, and someone other than you can operate it.
- **Common mistakes:** fetching page one and declaring success; retrying non-idempotent writes; discovering the rate limit in production.
- **Follow-ups:** the API has no incremental endpoint and 8 million records. What do you do?
</details>

**Q6 · Mid · The customer's only interfaces are a nightly SFTP drop of CSV files and a twenty-year-old Oracle database you may read but not change. Design the integration.**

<details><summary>Answer guide</summary>

- **Testing:** working with what exists, which is most of this job.
- **Strong answer:** treat both as contracts you do not control. For the file drop: land files immutably first (raw zone, original filename, checksum, received timestamp) and never parse in place; validate before processing (expected file present, row count in range, schema and header match, encoding, delimiter and quoting, date formats); process idempotently keyed on file identity plus row key so a re-delivered file cannot double-count; alert on *absence*, since a file that never arrives is the failure mode that goes unnoticed for a week; quarantine rejected rows with a report someone owns. For the database: read-only credentials and queries that cannot hurt the transactional workload (a replica or a maintenance window, a bounded plan, batched key ranges rather than one enormous scan, a statement timeout), with an incremental watermark on a column you have verified actually updates. Then write down the data contract with their team — fields, meanings, nullability, timezone, who to call when it changes — and add schema-drift detection that fails loudly rather than silently mapping a shifted column. If the extracts contain personal data, the DPDP Rules notified in November 2025 make copying real data into test environments a legal question ([PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014)).
- **Common mistakes:** parsing in place and losing the original; no alert for a missing file; a full table scan on their production database.
- **Follow-ups:** the "amount" column is sometimes `1,234.50` and sometimes `1234.5`. What is your policy?
</details>

**Q7 · Mid · The customer requires single sign-on and their own group-based access control. What do you need from them, and what usually breaks?**

<details><summary>Answer guide</summary>

- **Testing:** enterprise identity, which appears in almost every deployment.
- **Strong answer:** establish the protocol — OpenID Connect where possible, SAML 2.0 where their standards require it — and gather the concrete items: metadata or discovery endpoint, the claim carrying a stable user identifier (not the email address, which changes), the claim or group mapping carrying entitlements, certificate rotation arrangements, and whether provisioning and deprovisioning is SCIM or just-in-time on first login. What breaks in practice: group claims overflowing a token size limit so the provider sends a reference instead; nested groups your mapping does not resolve; clock skew and certificate expiry; the identity provider team being a separate organisation with a six-week queue, which is a schedule risk to raise in week one rather than week five; deprovisioning nobody tested, leaving departed staff with access; and service accounts for your integrations, which must not use a human's credentials. Design the authorisation model as yours, mapped from their groups, so their directory changes need no code change, and test with accounts from several groups including one with no entitlement.
- **Common mistakes:** using email as the primary key; assuming the identity provider team is available when you are.
- **Follow-ups:** they will give you only an employee identifier, no group claims. What now?
</details>

**Q8 · Mid · Customer records exist in three systems with no shared identifier. Resolve them.**

<details><summary>Answer guide</summary>

- **Testing:** entity resolution, the unglamorous core of most deployments.
- **Strong answer:** define the entity and the decision it supports first, because the acceptable error rate differs between a marketing list and a payout file. Then normalise aggressively (case, whitespace, punctuation, phone and address formats, transliteration for names, which matters in India where one name has many spellings); block candidates to make comparison tractable (same phone prefix, postcode, name token) instead of comparing everything to everything; score pairs on multiple fields with a method you can explain, and choose two thresholds — auto-merge above, auto-reject below, human review between — then build the review queue, because that middle band is the real deliverable and needs an owner on the customer side. Keep it honest and reversible: retain every source record and identifier, make the merge a separate layer rather than overwriting sources, keep a canonical identifier stable across re-runs, and log the evidence per merge so a disputed one can be unwound. Measure on a labelled sample their experts build: precision and recall, with the cost of a false merge stated — merging two real customers can expose one person's data to another, which is a privacy incident, not a data-quality issue.
- **Common mistakes:** one similarity threshold and no review queue; destructive merges with no audit trail.
- **Follow-ups:** their team insists two records are the same and your rules disagree. How do you resolve it?
</details>

**Q9 · Mid · When is a canonical data model (an ontology) worth building, and when is it over-engineering?**

<details><summary>Answer guide</summary>

- **Testing:** architectural restraint, which separates mid from senior here.
- **Strong answer:** it is worth it when several use cases and several source systems must agree on the meaning of the same entities, when the customer's own teams disagree about definitions (what counts as an "active account" is a political question before a technical one), or when access control and lineage must be expressed over shared concepts. It is over-engineering with one use case and two sources: a direct, well-tested pipeline ships in days while the modelling exercise consumes the pilot. The practical answer is incremental — model only the entities and relationships the current use cases need, write definitions down with the business owner who signs them, version them, and keep each source's mapping explicit and tested. Name the failure mode you are avoiding: a six-month modelling project producing a beautiful diagram, no working tool and no measured outcome, by which time the sponsor has left (Q19).
- **Common mistakes:** modelling the whole enterprise before delivering anything; or hard-coding three meanings of "customer" into three features.
- **Follow-ups:** two departments define revenue differently and both are right. What goes in the model?
</details>

### Deploying AI in the enterprise

**Q10 · Mid · Build an evaluation set on the customer's own data in one week, with their experts.**

<details><summary>Answer guide</summary>

- **Testing:** the skill employers in this field say they measure deployments by.
- **Strong answer:** sample real cases rather than inventing them: pull from the actual queue, stratified by category, language, difficulty and the segments the business cares about, including the hard and unanswerable ones, because those decide whether the system is safe. Write a pass criterion per item *with* their expert, not after the fact — required facts, required citation, required refusal — and document disagreements between their own experts, because that disagreement rate is the ceiling on any automated grader. Start small and real: 20–50 tasks drawn from real failures, growing from there ([Anthropic, Jan 2026](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)). Use code-based checks where the answer is checkable, a rubric-based grader where it is not, and a human-reviewed sample always; report by slice, never as one number; keep a held-out set. Then the parts specific to a customer environment: who owns the set after you leave, how new production failures get added, where it is stored given data-handling rules, and how it gates changes. Say plainly that the eval set is the deliverable the customer keeps even if the product changes.
- **Common mistakes:** synthetic questions written by the model being tested; one accuracy number; no owner after handover.
- **Follow-ups:** their experts agree with each other only 70% of the time. What do you do with that?
</details>

**Q11 · Mid · The pilot works beautifully on 50 documents and fails on their real 400,000. What changed?**

<details><summary>Answer guide</summary>

- **Testing:** knowing why demos do not become deployments.
- **Strong answer:** almost everything curated out of the sample. Data reality: scans and photographs of documents, mixed languages and scripts, duplicate and superseded versions of the same policy, documents with no metadata, documents nobody may see. Retrieval reality: top results dominated by near-duplicates, the right passage on page 180 of a document whose structure your chunking destroyed, and recall that was trivially perfect on 50 documents now the binding constraint. Permission reality: 50 documents belonged to one team, so access control never mattered; now the correct answer depends on who is asking and must be enforced in the retrieval query. Operational reality: ingestion time, cost per request, index freshness when documents change daily, and the first week's bill. Diagnose with a measurement rather than a guess: build the eval set over the full corpus (Q10), then attribute failures to retrieval or generation by checking whether the correct passage was retrieved at all. Usually deduplication, metadata and permissions beat any model change.
- **Common mistakes:** changing the prompt to fix a retrieval problem; concluding the model is not good enough.
- **Follow-ups:** 12% of documents are scans with no text layer. What do you propose?
</details>

**Q12 · Mid · The customer's security team sends a 300-question questionnaire and wants a penetration test report. How do you handle it?**

<details><summary>Answer guide</summary>

- **Testing:** the security-review stage, which stops more deployments than engineering does.
- **Strong answer:** treat it as a project with a plan. Get it early — ask about security review requirements during scoping, because a six-week review discovered in week five is a missed go-live. Find out who the reviewer is and what they actually need, usually a small number of real concerns (where data goes, who can see it, how access is granted and revoked, what happens in an incident, what logging exists, subprocessors and residency) inside a standard template such as a CAIQ or SIG. Reuse: maintain a trust pack — architecture and data-flow diagram, data-classification table, certifications your company holds, subprocessor list, retention and deletion policy, a recent independent test summary, and the previous 20 questionnaires' answers — so you answer in days. Never guess or overstate: a wrong "yes" surfaces later and costs the relationship, so mark unknowns and route them to the owners. Where you cannot meet a control, propose a compensating one and let their risk owner accept it in writing — their process, not your decision. Then feed recurring blockers back to product: the same three questions block every enterprise deal.
- **Common mistakes:** answering 300 questions personally from memory; promising a control you cannot evidence.
- **Follow-ups:** they require that no customer data leaves their tenancy, and your product calls a hosted model. Options?
</details>

**Q13 · Mid · The deployment must run in a data-residency-restricted or air-gapped environment. What changes?**

<details><summary>Answer guide</summary>

- **Testing:** architecture under constraints you cannot negotiate.
- **Strong answer:** everything that assumed an internet connection. Dependencies must be vendored and mirrored (packages, container images, model weights, licence servers) with a documented, auditable process for bringing updates in; telemetry cannot leave, so logs and metrics are collected locally and exported as a reviewed artefact if at all; secrets and certificates are issued inside the environment; identity uses what they run; and your debugging is limited to what their staff can send you (Q14). Updates become scheduled, batched releases with an offline rollback, not continuous deployment. Model choice narrows: a hosted API may be impossible, so you must know what runs locally, at what hardware cost, and how its quality compares on the customer's own eval set (Q10). Build time multiplies, so put it in the plan and the price. Add governance: residency rules and, in India, the DPDP Rules and sector regulators such as RBI, whose FREE-AI report recommends board-approved AI policies at regulated entities — plus a written description of what the system sends anywhere at all, the first thing their reviewer asks for.
- **Common mistakes:** assuming a hosted model and discovering the restriction at go-live; no offline update path.
- **Follow-ups:** their environment has no GPUs. What do you propose?
</details>

### Operating in someone else's environment

**Q14 · Mid · The customer will not give you production access. How do you debug a failing deployment?**

<details><summary>Answer guide</summary>

- **Testing:** the defining constraint of forward deployed work.
- **Strong answer:** accept the constraint and engineer around it. Build the system so it explains itself: structured logs with correlation identifiers, a health and self-test endpoint, a diagnostic-bundle command their operator can run that collects versions, redacted configuration, recent errors and timings into one file, and error messages that name the failing dependency rather than printing a stack trace. Then work through their hands deliberately: a written, numbered procedure with exact commands and what to send back, so one round trip gets the data instead of five. Reproduce locally against a synthetic dataset matching the shape of their data (volume, cardinality, encodings, odd characters) without taking their data, which is also the compliant route. Ask for scoped, temporary, supervised access for a defined task through their own access process rather than a standing account you will not get. Record the environment differences you find (versions, proxy, certificate store, locale, timezone), because that list is where the bug usually lives. And raise it as a risk at scoping, with the cost: without access, each diagnosis round trip costs a day.
- **Common mistakes:** asking repeatedly for access instead of designing for its absence; guessing from a screenshot.
- **Follow-ups:** the only person with access is on leave for a week. What do you do?
</details>

**Q15 · Mid · At 02:00 the customer's operations team reports the integration has stopped. You have no dashboards. First hour.**

<details><summary>Answer guide</summary>

- **Testing:** incident handling where you are a guest.
- **Strong answer:** establish impact and communications before diagnosis: what stopped, since when, who is affected, whether a manual fallback exists, and who on their side owns the decision. Send a short acknowledgement with what you know, what you are doing and when you will next update, then keep that cadence — in a customer environment communication *is* the service. Diagnose from the outside in with what you have: is their source system up, is your component running, did anything change (their change log, a certificate expiry, a credential rotation, a filling disk, a firewall rule), and what does the diagnostic bundle (Q14) show. Mitigate before root-causing: restart, re-run from the last watermark, process the backlog, or switch to the manual path — making sure the re-run is idempotent so you do not double-post their data. Then follow up in daylight with a written incident note: timeline, cause, impact, fix, and what you changed so the next occurrence is caught by monitoring rather than their night shift. What you must not do: make an undocumented change in their production environment, or touch anything outside your scope.
- **Common mistakes:** silent debugging for an hour; a fix nobody recorded; a re-run that duplicates records.
- **Follow-ups:** the cause was a change their team made without telling you. How do you handle that conversation?
</details>

**Q16 · Mid · Design the observability you are actually allowed to have in a customer environment.**

<details><summary>Answer guide</summary>

- **Testing:** pragmatic operability under data-handling rules.
- **Strong answer:** start from what may leave: usually aggregate metrics and sanitised events, sometimes nothing. So design two layers — a local layer with full detail (logs, traces, retention the customer sets, no payload content unless approved) and an export layer with counts, latencies, error rates and versions carrying no customer or personal data, enabled with their written agreement. Make the content rules explicit in code rather than policy: a logging helper that will not emit payload fields, identifiers hashed with a per-tenant key, and a test that fails if a forbidden field appears in a log line. Instrument what answers the questions you will be asked: records in and out per run, watermark position, queue depth and age, dependency latency and failures, version and configuration hash, and a synthetic end-to-end check that proves the whole path works — which is what tells you something stopped before their operations team does. Give their team the dashboard too, because they are the people on site, and agree the escalation path and the data you may request during an incident *before* the incident.
- **Common mistakes:** logging whole request payloads "for debugging"; telemetry enabled without asking.
- **Follow-ups:** they allow no export at all. What do you lose, and how do you compensate?
</details>

### Value, pricing and adoption

**Q17 · Mid · "What will this save us?" Build the business case honestly.**

<details><summary>Answer guide</summary>

- **Testing:** value measurement, where this role is most often judged.
- **Strong answer:** build it from their numbers, with them, not from a vendor template. Define the mechanism first: which activity changes, for how many people, how often, and what one unit costs today (loaded cost per hour, or the revenue or penalty attached). Establish the baseline *before* deploying — measured, not remembered, because "it takes about an hour" is usually wrong in both directions. Model conservatively with a range and assumptions stated separately so they can be challenged: adoption below 100%, time saved per task rather than per role, and costs on both sides (licences, model and infrastructure cost per request, integration work, their people's time, change management, maintenance). Distinguish hard savings from capacity freed, which is only a saving if the organisation does something with it — say so, because overstating it is how these claims lose credibility. Then propose verification after go-live: the metric, the owner, the method, the review date, and a pre-agreed comparison (cohort, or before-and-after with a control for seasonality). Finish with the sentence senior interviewers listen for: what result would mean this was not worth doing.
- **Common mistakes:** one optimistic number per row; counting the same saving twice; no baseline.
- **Follow-ups:** the measured saving is a third of the projection. What is your conversation with the sponsor?
</details>

**Q18 · Mid · The customer wants a fixed price for a project whose requirements are genuinely unclear. How do you respond?**

<details><summary>Answer guide</summary>

- **Testing:** commercial judgement, expected in senior forward deployed roles.
- **Strong answer:** do not price the unknown. Split the engagement: a short fixed-price discovery and feasibility phase with concrete deliverables (a measured baseline, a data assessment, a working thin slice on their data, an eval set, a scoped plan with a price), and a decision gate at the end — a fixed cost for the risky part for them, and the information needed to price the rest for you. If a fixed price for the whole thing is non-negotiable, price the scope you can define precisely, write the exclusions and assumptions explicitly (data quality, access dates, their people's availability, environments provided), and attach a change mechanism rather than a blanket contingency. Name the failure modes you are avoiding: a fixed price on a vague scope ends in either a loss or a fight about what was promised, and both cost the relationship. Involve commercial and legal rather than committing alone; knowing when to escalate is part of the answer.
- **Common mistakes:** quoting a number in the room to seem decisive; endless time-and-materials with no decision gate.
- **Follow-ups:** halfway through you realise the scope was underestimated by 50%. What do you do?
</details>

**Q19 · Mid · Your executive sponsor leaves the company mid-deployment. What do you do?**

<details><summary>Answer guide</summary>

- **Testing:** awareness that deployments fail for organisational reasons.
- **Strong answer:** act in the first week, because the window closes fast. Write down the current state so a new stakeholder can read it in five minutes: the original business case, what has been delivered, what it has measured, what is left, what decisions are pending. Map the remaining stakeholders, find who inherits the mandate and the budget, and meet them early with that document and an explicit question: is this still a priority, on the same terms? Protect the deployment meanwhile by making its value visible to the people who use it daily — users and middle managers outlast executives, and measured outcomes with named beneficiaries are the strongest argument. Reduce dependence on one person by getting a second sponsor and an operational owner on their side. And be willing to accept a smaller or paused engagement honestly rather than burning goodwill on work nobody now wants; say that you would tell your own management early.
- **Common mistakes:** continuing as if nothing happened; relying on one relationship from the start.
- **Follow-ups:** the new owner wants to cancel. What is your pitch, in two minutes?
</details>

**Q20 · Mid · The tool works, the evals are good, and nobody uses it. Diagnose and fix.**

<details><summary>Answer guide</summary>

- **Testing:** adoption as an engineering problem, not a training problem.
- **Strong answer:** go and watch. Adoption failures are almost always one of: it is not where the work happens (a separate portal instead of the tool they live in, so the fix is an integration, not a reminder email); it is slower than the old way for the common case; it is not trusted, usually after a visible early failure with no way to check the answer, so add citations, confidence, an easy correction path and a visible escalation to a human; it threatens them (performance measurement, or fear of replacement, which needs their manager's honesty rather than your demo); access friction stops them before they start; or it solves a problem their management has and they do not. Then instrument it: usage by individual and team, drop-off points, tasks attempted and abandoned, feedback attached to specific outputs. Fix the top cause, measure again, and recruit the people who do use it to teach the rest. Say the uncomfortable possibility too: sometimes the honest conclusion is that the problem was not worth solving, and the right move is to report that rather than drive adoption of something useless.
- **Common mistakes:** more training sessions; a dashboard of sessions as proof of value.
- **Follow-ups:** one team uses it heavily and four ignore it. What does that tell you?
</details>

### Communication and role-play

**Q21 · Mid · Role-play: a sceptical IT lead says, "We tried an AI tool last year, it made things up, and we are not doing that again."**

<details><summary>Answer guide</summary>

- **Testing:** handling objections with substance rather than reassurance.
- **Strong answer:** take the objection seriously and get specific: what did it get wrong, in what task, how was it discovered, what did it cost? That turns a mood into a requirement. Agree with the premise rather than arguing — models do produce confidently wrong output, and anyone who says otherwise should not be trusted — then describe the architecture that bounds it: answers restricted to approved sources with citations the user can open, retrieval that respects existing permissions, refusal and hand-off when confidence is low, no autonomous actions in phase one, and an evaluation set built from their own hard cases with results reported by category, including the failures. Offer to be measured rather than believed: propose the pilot with a pre-agreed threshold, their expert as judge, and a published result either way. Then ask what evidence would convince *them*, and write it down as the acceptance criterion. Close by naming what you will not promise, which is what earns the rest.
- **Common mistakes:** "our model is much better now"; a demo instead of an answer.
- **Follow-ups:** they ask who is accountable if it gives a customer wrong information. What do you say?
</details>

**Q22 · Mid · Write the one-page status update after a bad week: the data was worse than expected and you are two weeks behind.**

<details><summary>Answer guide</summary>

- **Testing:** written communication, which several employers assess as its own round.
- **Strong answer:** lead with the headline and the ask, not the narrative: the go-live date moves from the 14th to the 28th, and here is what we need to hold that. Then what changed and why in one short paragraph with the evidence (the measured share of records missing the key field, not "data quality issues"); the impact on the outcome and the plan, with the specific decision or help you need, from whom, by when; what is unchanged; what is at risk next. Keep it factual: no blame, no passive voice hiding who does what, no jargon your sponsor cannot read aloud, and the same structure every week so it can be scanned. Send it before they ask — early bad news is a credibility deposit, late bad news is a withdrawal. Offer detail as an appendix or a call rather than filling the page.
- **Common mistakes:** burying the delay in paragraph four; a wall of technical detail; no explicit ask.
- **Follow-ups:** your own management asks you to soften it. What do you do?
</details>

**Q23 · Mid · Design a demo so that one failure does not end the meeting.**

<details><summary>Answer guide</summary>

- **Testing:** field communication craft.
- **Strong answer:** build the demo around the customer's own case and language, with the shortest path to the moment that matters, and rehearse the narration so it works even if the screen does not. Reduce the failure surface: local or pinned data rather than a live dependency you do not control, a warm cache, a tested network path, no login you have not already completed, and a recorded fallback of the same flow. Decide in advance what you will say when something breaks — show the failure, explain what it means, and move on rather than debugging in front of them, because handling a failure calmly often builds more trust than a flawless run. Include a deliberate hard case and a deliberate refusal, so they see the limits from you rather than discovering them later. Leave time for questions; a demo that fills the hour is a presentation. Close with what happens next and who owns it.
- **Common mistakes:** a live end-to-end demo against their production systems; hiding the limits.
- **Follow-ups:** mid-demo someone asks for a feature that does not exist. What do you say?
</details>

**Q24 · Sr · You have built essentially the same thing for three customers. Productise it or not?**

<details><summary>Answer guide</summary>

- **Testing:** the senior half of this role — turning field work into product.
- **Strong answer:** separate the pattern from the particulars. Write down, for each of the three, what was genuinely identical (the data model, the workflow, the integration shape, the evaluation harness) and what was customer-specific (field names, approval chains, regulatory wording); if the identical part is the majority of the effort, there is a product. Then test demand beyond your three: would the next ten customers want it, and would they pay for the general version or only their variant? Judge the cost honestly — a productised component must be documented, supported, versioned and migrated, a different commitment from code maintained for one account, and the wrong answer creates a half-product nobody owns. Middle paths: an internal library or template that speeds future deployments without being a supported product; a reference implementation plus a pattern document; or handing the specification to the product team with the evidence. The deliverable is the artefact: a written pattern with the three cases, the variability points, the measured effort saved, and a recommendation.
- **Common mistakes:** productising the first thing that repeats; or hoarding deployment code so every customer stays bespoke.
- **Follow-ups:** the product team disagrees with your recommendation. What do you do?
</details>

### AI-era review

**Q25 · Mid · Review this AI-generated integration, written to "sync tickets from the customer's helpdesk into our database".**

```python
def sync_tickets(api_key):
    r = requests.get(f"{BASE}/tickets?page=1", headers={"Authorization": api_key})
    tickets = r.json()["data"]
    for t in tickets:
        db.execute(f"INSERT INTO tickets VALUES ('{t['id']}', '{t['subject']}')")
    return len(tickets)
```

<details><summary>Answer guide</summary>

- **Testing:** catching what generated integration code gets wrong — how the AI-on round in this loop is scored.
- **Strong answer:** (1) it fetches page one only, so a customer with 40,000 tickets silently syncs 50 — and the return value reports that as the total, which is worse than failing. (2) No status check: an error page or rate-limit response becomes a `KeyError` or an empty success. (3) No timeout, so one hung request stalls the job; no retry with backoff and no handling of 429 or `Retry-After`. (4) String-interpolated SQL is an injection path and breaks on any subject containing an apostrophe — use parameterised queries. (5) `INSERT` with no conflict handling means a re-run duplicates every row; it should upsert on the ticket identifier, in a transaction, in batches. (6) No incremental watermark, so every run re-syncs the pages it does fetch. (7) `Authorization` is sent without a scheme, and the key is a plain argument that will land in a stack trace or a log; it belongs in a secret store. (8) No logging, counters or correlation identifier, so in a customer environment you cannot answer "what did last night's run do?" (Q16). (9) Ticket subjects are customer content and often personal data, so copying them needs a retention, access and residency answer. Rewrite: cursor pagination to exhaustion, `raise_for_status` with typed error handling, timeouts, bounded retries with jitter, parameterised batched upserts in a transaction, a persisted watermark, secrets from the environment's store, structured logs with counts, a dead-letter table, and a test against a recorded fixture including an error response and a quoted subject.
- **Common mistakes:** fixing the SQL injection and missing the pagination — the bug that silently loses the customer's data.
- **Follow-ups:** the customer asks you to prove last night's sync was complete. What would you need to have built?
</details>

### Judgement and behavioural

**Q26 · Mid · The customer asks you to do something you think is a bad idea, or outside what was agreed. How do you respond?**

<details><summary>Answer guide</summary>

- **Testing:** boundaries, which this role needs more than most.
- **Strong answer:** separate the three cases. A *bad idea within scope*: say so once, clearly, with the reason and the evidence, propose the alternative, and if they still want it, do it their way and record the decision and the risk — it is their business. *Outside scope*: say what it costs in time or in the agreed outcome and route it through the change mechanism rather than absorbing it quietly, because silent scope growth is how deployments miss dates. *Not acceptable at all* — copying production personal data into an unapproved environment, bypassing their access controls, giving an agent write access to a financial system without approval, or misrepresenting results — is a no, said politely and immediately, with the reason and an escalation to your own management and their relevant owner. The habit that makes this survivable: write things down as you go, so a disagreement is about a record rather than a memory.
- **Common mistakes:** agreeing to everything to stay liked; refusing on principle with no path offered.
- **Follow-ups:** they escalate to your manager, saying you are being obstructive. What then?
</details>

**Q27 · Mid · Tell me about a deployment or project that failed.**

<details><summary>Answer guide</summary>

- **Testing:** ownership and the ability to name causes outside the code.
- **Strong answer:** the context and the goal; the signals you saw and when, including the ones you noticed late; what you did about them; the outcome in plain terms; and the real cause, which in this work is usually organisational — the wrong problem, no measured baseline, a sponsor who could not clear the path, access that never arrived, a user group never consulted, or a success criterion nobody agreed. Then what you changed in how you work: a discovery question you now always ask, a baseline you insist on before building, an access checklist in week one, a second sponsor. The strongest versions name your own contribution honestly and separate it from what you could not control.
- **Common mistakes:** a story where the customer was simply difficult; a "failure" that was really a success.
- **Follow-ups:** what would you have needed to know in week one to prevent it?
</details>

**Q28 · NG · Why this role rather than a product engineering role?**

<details><summary>Answer guide</summary>

- **Testing:** genuine fit, asked in nearly every loop because the cost of a bad fit is high.
- **Strong answer:** be concrete and honest about what you want and what you are accepting. Attractions that hold up: owning an outcome rather than a component, seeing a tool used the following week, learning an industry's vocabulary quickly, working across the whole stack from discovery to production. Costs you accept: interruptions and context switching, travel or customer-site time, other people's legacy systems, less time in one deep codebase, and the need to be good at writing and talking to non-engineers. Back it with evidence: a project where you talked to users and changed the plan, an integration against a system you did not control, a demo you gave, a time you measured whether your work helped. Then name what would make you unhappy, because interviewers trust a candidate who knows the trade-off; the [FDE major](../../../03_majors/forward_deployed_engineering/README.md) says plainly that it is a poor fit for people who want long uninterrupted stretches on one codebase.
- **Common mistakes:** "I like talking to people"; a reason that is really about avoiding algorithm interviews.
- **Follow-ups:** what fraction of your week would you want to be writing code?
</details>

## Sources

Checked October 2026.

- Palantir, *Dev versus Delta: Demystifying engineering roles at Palantir* (8 Apr 2019) https://blog.palantir.com/dev-versus-delta-demystifying-engineering-roles-at-palantir-ad44c2a6e87 ; *A Day in the Life of a Palantir Deployment Strategist* (8 Mar 2022) https://blog.palantir.com/a-day-in-the-life-of-a-palantir-deployment-strategist-951cb59a5a96
- OpenAI, *Interview guide* (assessment formats, final-round length, AI-tool rules vary by interview) https://openai.com/interview-guide/ ; Anthropic, *Guidance on candidates' AI usage* https://www.anthropic.com/candidate-ai-guidance
- a16z (Joe Schmidt), *Trading Margin for Moat: Why the Forward Deployed Engineer Is the Hottest Job in Startups* (4 Jun 2025) https://a16z.com/services-led-growth/
- Anthropic, *Demystifying evals for AI agents* (9 Jan 2026) https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- OWASP, *Top 10 for LLM Applications* (prompt injection, excessive agency, improper output handling) https://genai.owasp.org/llm-top-10/
- Deployment-gap and market context: Stanford HAI, *AI Index 2026* https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf ; NASSCOM, *Strategic Review 2026* (outcome-based delivery constructs) https://nasscom.in/knowledge-center/publications/technology-sector-india-strategic-review-2026
- India regulation: DPDP Rules notified 14 Nov 2025 https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014 ; RBI, *FREE-AI Committee report* (13 Aug 2025) https://rbidocs.rbi.org.in/rdocs/PublicationReport/Pdfs/FREEAIR130820250A24FF2D4578453F824C72ED9F5D5851.PDF
- Integration and security-review references: Stripe, *Idempotent requests* https://docs.stripe.com/api/idempotent_requests ; Cloud Security Alliance, *Cloud Controls Matrix and CAIQ* https://cloudsecurityalliance.org/research/cloud-controls-matrix ; OpenID Connect Core https://openid.net/specs/openid-connect-core-1_0.html ; SCIM 2.0 ([RFC 7644](https://www.rfc-editor.org/rfc/rfc7644.html)).
- Loop structure and role definitions: [FDE role page](../../01_market_map/roles/FDE_forward_deployed_engineering.md) and [Forward Deployed Engineering major, section 8](../../../03_majors/forward_deployed_engineering/README.md#8-the-interview-loop); company AI policies: [section README](../README.md#6-company-policies-allowed-required-or-banned).

_Last reviewed: 2026-10_
