# Review checklist: the marking scheme for a design answer

| What this is | Scope | Pass mark | Read with |
|---|---|---|---|
| The rubric for every design you produce in this folder: 50 tickable items across 8 dimensions, with weak / solid / strong bands, plus add-ons for senior level, LLD and ML/AI rounds | Self-marking a recording · peer-marking a live mock · critiquing an AI-generated design | **80% of applicable items** is the section's mastery gate | [Section overview](README.md) · [building_blocks.md](building_blocks.md) · [estimation.md](estimation.md) · [lld/](lld/README.md) · [interview rubrics](../04_ai_driven_interviews/rubrics.md#7-system-design) |

A design round has no right answer, which is why people practise it badly: without a marking scheme, every attempt feels fine and nothing improves. This page is the scheme. It does not score whether your design matches the [case study](README.md#3-the-16-case-studies) — several good answers exist for every prompt — it scores whether you did the **work** a design round measures: scoped the problem, used numbers, chose stores from access patterns, went deep somewhere hard, said what breaks, named what you traded, and stayed understandable for 45 minutes.

Three ways to use it, all in the [10-week plan](README.md#4-a-10-week-study-plan):

1. **Self-marking.** Record the session (audio is enough if you photograph the board). Mark it the next day, not immediately: a one-day gap makes you read your own diagram the way a stranger would. Marking your own fresh answer inflates every band.
2. **Peer-marking.** Your peer marks live while interviewing. Section 8 is their script.
3. **Critique mode.** Ask an assistant to design one of the 16 systems, then mark its answer against this sheet. Models write fluent designs with unsupported numbers, unjustified boxes and no failure modes, so this is both fast practice and the exact skill AI-enabled rounds test ([overview §1.5](README.md#15-how-ai-tools-change-design-interviews-and-design-work)).

---

## 1. How to score

**Per item.** Each numbered item gets one of:

| Mark | Meaning | Points |
|---|---|---|
| ✓ | Done, without being prompted | 1 |
| ~ | Done only after the interviewer asked, or done vaguely | 0.5 |
| ✗ | Not done | 0 |
| n/a | The prompt genuinely does not involve this | removed from the denominator |

**Be strict with `n/a`.** It is the one mark that can flatter you. "No security concerns in a URL shortener" is wrong (see [case study 01](case_studies/01_url_shortener.md) §6.4); "no money-correctness concerns in an autocomplete service" is fair. If you mark more than five items `n/a`, write one line each justifying them.

**Score** = points ÷ applicable items, as a percentage. The bands:

| Score | Reading |
|---|---|
| **Below 55%** | Weak. Something structural is missing — usually requirements or numbers. Do not practise more prompts yet; redo the drills named in section 7 |
| **55–79%** | Solid. The framework is there and the depth is not. Typical of a first month of practice, and typical of a "lean no hire" for mid-level |
| **80–92%** | Strong. This is the section's gate and roughly the mid-level bar on a real prompt |
| **Above 92%** | Either senior-level work or a generous marker. Have a peer mark the same recording and compare; if you differ by more than 10 points, section 8.4 |

**Level matters more than the total.** The same answer can be strong for a new graduate and weak for a senior candidate. Score the items honestly, then read the result against the level table in [overview §1.2](README.md#12-by-level) and the level bars in [rubrics §7](../04_ai_driven_interviews/rubrics.md#7-system-design). Dimensions 9 and 10 (security, cost and operability) are **expected** at senior level and above; below that, score them and keep them out of the denominator if the prompt did not raise them.

**Mapping to the interview rubrics.** This page is the detailed version of [rubrics.md §7](../04_ai_driven_interviews/rubrics.md#7-system-design), which is what you use to score a whole mock loop. Each dimension below names its rubric sub-dimension, so a score here converts into a 1–4 for a loop debrief: below 55% ≈ 1, 55–79% ≈ 2, 80–92% ≈ 3, above 92% ≈ 4, at the level you are targeting.

---

## 2. Dimension 1 · Requirements and scoping (6 items)

*Rubric 7.1. The five minutes that decide the other forty.*

| # | Item |
|---|---|
| 1.1 | Asked who the users are and what the top three actions are, before drawing anything |
| 1.2 | Wrote **3–5 functional requirements** as a numbered list, not prose |
| 1.3 | Wrote **non-functional targets with numbers**: availability, p99 latency for the critical path, durability, freshness |
| 1.4 | Stated the consistency requirement **per operation**, not per system ("the booking confirm is strongly consistent; the seats-left counter may be stale by 2 s") |
| 1.5 | Wrote explicit **non-goals** |
| 1.6 | Named any hard external constraint: regulation, data residency, a partner's SLA, a mobile-network reality, "this must never happen" (double charge, double booking, lost message) |

| Weak | Solid | Strong |
|---|---|---|
| Starts drawing boxes within a minute; requirements are a paraphrase of the prompt; "it should be scalable and highly available" | Functional and non-functional requirements written down with numbers; one or two clarifying questions asked; non-goals stated | Requirements are chosen, not collected: says which requirement makes this problem hard and designs for it; finds the constraint the prompt did not state (residency, a regulator's turnaround time, a festival peak) and treats it as a requirement |

**The common failure.** Accepting the prompt's framing. "Design a chat app" has a completely different answer for 50-person work groups than for 500-million-user consumer messaging, and the candidate is supposed to ask which.

---

## 3. Dimension 2 · Estimation (6 items)

*Rubric 7.2. Method in [estimation.md](estimation.md).*

| # | Item |
|---|---|
| 2.1 | Stated the assumptions (users, actions per user per day, read/write ratio) **before** computing anything, and wrote them down |
| 2.2 | Computed **average and peak QPS** separately, with a stated peak factor and a reason for it (match end, 10:00 ticket opening, festival sale) |
| 2.3 | Computed **storage per year**, including index and replication overhead |
| 2.4 | Computed the quantity that actually drives a decision here: hot-set / cache size, bandwidth, connection count, concurrency, GPU memory or token cost |
| 2.5 | Rounded aggressively and said so (two significant figures, powers of ten); no false precision |
| 2.6 | **Used a number to make a decision** and said which: "15 GB fits one cache node, so no cache sharding in v1"; "3 TB rules out a single primary by year three" |

| Weak | Solid | Strong |
|---|---|---|
| No numbers, or numbers computed and then never mentioned again; precise-looking figures with no assumptions behind them | Correct order of magnitude for QPS and storage; assumptions visible; arithmetic rounded | Picks the one or two quantities that decide the architecture and computes only those; sanity-checks against a known reference ("that is more write traffic than all of UPI, so my assumption is wrong"); states the error bar |

**The bar for "right".** Within one order of magnitude of a defensible reference. Interviewers are not checking arithmetic; they are checking that the design is a consequence of the numbers. An answer with no numbers cannot be, which is why 2.6 is the item that separates bands.

---

## 4. Dimension 3 · API and data model (7 items)

*Rubric 7.3.*

| # | Item |
|---|---|
| 3.1 | Defined 3–6 endpoints, RPCs or events with request and response shapes |
| 3.2 | Marked which calls are **idempotent** and how (idempotency key, conditional write, natural unique key), for every operation with a side effect |
| 3.3 | Said what the **client sees on timeout** and who retries (and with what backoff) |
| 3.4 | Chose sync or async per call, with a reason |
| 3.5 | Listed entities with their **keys**, including the partition key, and said why that key |
| 3.6 | Wrote the **access-pattern table**: query → key → store, including the hottest query and any query that needs a transaction |
| 3.7 | Chose each store from its access pattern, and named what it is **bad** at ("this is a point-lookup store; the analytics query cannot run here, which is why there is an OLAP copy") |

| Weak | Solid | Strong |
|---|---|---|
| "We'll store it in a database"; no keys; a REST surface that ignores retries; pagination and idempotency never mentioned | Clear endpoints with idempotency where money or messages are involved; entities, keys and partition key chosen for the access patterns | Access-pattern table drives every store choice; says which query would force a different schema later and what the migration is; knows what the chosen store cannot do and where that work goes instead |

**Partition key is the highest-value item on this page.** Almost every scaling problem in a design interview is a partition-key problem: hot keys, cross-partition transactions, unbounded fan-out. If you can only prepare one thing well, prepare the sentence "I partition by X, which gives me Y and costs me Z."

---

## 5. Dimension 4 · High-level design (7 items)

*Rubric 7.4 and 7.5.*

| # | Item |
|---|---|
| 4.1 | One diagram: clients, edge, services, stores, queues — drawn in a readable order, not added to randomly |
| 4.2 | **Traced one write** end to end, naming each hop |
| 4.3 | **Traced one read** end to end, naming each hop and its share of the latency budget |
| 4.4 | Every component justified by an access pattern or a failure it handles (the "every box earns its place" rule) |
| 4.5 | The latency-critical path is identified, and everything that can be off it is off it (analytics, notifications, indexing, fan-out) |
| 4.6 | Caching, replication, partitioning and indexing are each introduced with a reason and a cost, not as defaults |
| 4.7 | Said what the design does **not** need yet, and what would change your mind (the v1 instinct from [overview §2](README.md#2-the-framework)) |

| Weak | Solid | Strong |
|---|---|---|
| Box soup: a load balancer, Kafka, Redis, "microservices", and no traceable request; cannot say what one component is for | A coherent diagram whose read and write paths can be walked; components justified; one scaling mechanism applied deliberately | Simplest design that meets the stated numbers, with the complexity added only where a number demands it; names the component that would be removed first and the one that is load-bearing |

**Watch for the template.** "Load balancer → service → cache → sharded database → queue" is what any assistant produces in two seconds and what every unprepared candidate draws. It scores nothing on its own. Items 4.2–4.4 are deliberately the ones a template cannot pass.

---

## 6. Dimension 5 · Deep dives (6 items)

*Rubric 7.6 in part. The largest block of time in the round (12–15 minutes) and the main level signal.*

| # | Item |
|---|---|
| 5.1 | **Chose** the hard part rather than waiting to be told, and said why it is the hard part |
| 5.2 | Went deep on 1–3 parts, with a mechanism — not a label. "Idempotency" is a label; "a conditional insert on `txn_id` in the partition that owns it, and a repeated debit with a known id is answered as a status query" is a mechanism |
| 5.3 | The deep dive has **numbers** in it (cache hit rate, fan-out size, lock duration, batch size, replication round trip, tokens per request) |
| 5.4 | Handled the **unknown outcome** where one exists: a remote call has three results — success, failure and timeout — and the timeout path is designed, not assumed away ([case study 08 §6.1](case_studies/08_upi_style_payment_switch.md)) |
| 5.5 | Addressed the skew the prompt implies: hot keys, celebrity accounts, a single popular link, one slow bank, one viral stream |
| 5.6 | Considered at least one alternative mechanism for the deep dive and rejected it with a reason |

| Weak | Solid | Strong |
|---|---|---|
| Breadth only; every part at the same shallow level; names technologies instead of mechanisms; "the queue handles that" | One solid deep dive on a genuinely hard part with a concrete mechanism and some numbers | Finds the hard part before the interviewer does, designs it to the level of a state machine or an algorithm, and knows its failure behaviour and cost; a second deep dive ready if asked |

**What counts as a hard part.** Ordering and delivery guarantees · exactly-once effects from at-least-once delivery · hot keys and fan-out · cache invalidation and stampedes · locking inventory without blocking everyone · real-time location and geo-indexing · multi-region writes · the retry/timeout/idempotency triangle · tail latency · permission-aware retrieval · batching and KV cache for [LLM serving](building_blocks.md#17-llm-serving). "Which database" is almost never the hard part.

---

## 7. Dimension 6 · Bottlenecks and failure modes (6 items)

*Rubric 7.6.*

| # | Item |
|---|---|
| 6.1 | Said **what breaks first at 10×** load, and the symptom you would see |
| 6.2 | Walked each major dependency being **slow** (not just down) and the behaviour in each case: timeout, budget, circuit breaker, fail fast with a reason |
| 6.3 | Named the single points of failure that remain, and accepted them explicitly or removed them |
| 6.4 | Handled **retry storms and polling storms**: backoff with jitter, retry budgets, caps, and pushing status instead of being polled ([case study 08 §6.3](case_studies/08_upi_style_payment_switch.md)) |
| 6.5 | Described a **degraded mode** that is better than an error: stale cache served, read-only mode, queued writes, load shedding by request class |
| 6.6 | Covered loss of a zone or region, and said what is lost (in-flight requests, seconds of replication lag) rather than claiming nothing is |

| Weak | Solid | Strong |
|---|---|---|
| Assumes nothing fails; "we'll add retries"; availability given as a number with no mechanism behind it | Names three or four failure modes with mitigations; knows retries need backoff and idempotency | Treats overload as the default failure; distinguishes slow from down; gives a degraded mode per feature; says what data loss is acceptable where, and why the business can live with it |

**The retry trap.** "We retry" is a failure mode, not a mitigation, unless it comes with idempotency, backoff with jitter and a budget. Unbounded client retries have taken down real systems, and interviewers at senior level ask about it directly ([AWS Builders' Library](https://aws.amazon.com/builders-library/), [Google SRE book](https://sre.google/sre-book/table-of-contents/) on handling overload and cascading failures).

---

## 8. Dimension 7 · Trade-offs and evolution (5 items)

*Rubric 7.9.*

| # | Item |
|---|---|
| 7.1 | Stated **2–3 decisions** as chosen / rejected / reason, in that shape |
| 7.2 | Each trade-off names what was **given up**, concretely ("exact click counts", "sub-second freshness", "single-region simplicity") |
| 7.3 | Said when you would decide **differently**, and what signal would trigger that |
| 7.4 | Gave a **v1 → v2 → v3** path, where v1 is something a small team could actually ship |
| 7.5 | Named the metric you would watch to know it is time for the next step |

| Weak | Solid | Strong |
|---|---|---|
| One "right answer"; alternatives never mentioned, or mentioned and dismissed without a reason; the design is only its final form | Two or three real trade-offs with reasons; a sensible v1 and a scaling path | Frames the design as a sequence of reversible decisions; knows which choices are one-way doors (partition key, public API shape, consistency promises to clients) and defends those hardest; says what they would *not* build and why |

**The v1 test.** "What would you ship in six weeks with three engineers?" A candidate who can only describe the thousand-server version is usually reciting. A single Postgres primary plus a cache is the right answer to more prompts than most candidates are willing to say out loud, and saying so with the numbers to back it is a strong signal, not a weak one.

---

## 9. Dimension 8 · Communication and time management (7 items)

*Rubric 7.4 partly, plus [rubrics §5](../04_ai_driven_interviews/rubrics.md#5-communication). This dimension is where self-marking a **recording** beats self-marking from memory, every time.*

| # | Item |
|---|---|
| 8.1 | Said the plan at the start ("requirements, numbers, API and data, then the design, then I will go deep on the matching engine") and kept to it |
| 8.2 | Finished requirements and estimates within the time budget ([overview §2](README.md#2-the-framework): about 9 of 45 minutes), and reached the deep dive with at least 15 minutes left |
| 8.3 | The board stayed readable: labelled boxes, arrows with a direction, numbers written where they were used |
| 8.4 | Thought out loud: stated the option space before choosing, so the choice was visible |
| 8.5 | Took an interruption well: answered the question asked, then returned to the thread instead of restarting |
| 8.6 | Said "I don't know" where true, with what you would measure or read to find out — and did not bluff a number |
| 8.7 | Closed with a 60-second summary: what you built, the main trade-off, what you would do next |

| Weak | Solid | Strong |
|---|---|---|
| Monologue; 25 minutes on requirements and no deep dive; an unreadable board; defensive or silent under a push; invents facts and figures when cornered | Structured, audible reasoning; finishes the framework in time; takes pushback and adjusts | Drives the session and manages its clock; checks in ("is the ingest path the part you want depth on?"); makes the interviewer a collaborator; disagrees with the interviewer politely and with a reason when the interviewer is wrong |

---

## 10. Senior add-on (10 items)

Score these whenever the candidate is targeting senior or above, when the prompt involves personal data or money, or when an interviewer raises them. Rubric 7.7 and 7.8.

**Security, privacy and abuse (5)**

| # | Item |
|---|---|
| 9.1 | Authentication and **authorisation** per operation, including the "can this user read this object" question, not only "is this user logged in" |
| 9.2 | PII named and handled: what is stored, for how long, encrypted where, who can read it, what deletion means |
| 9.3 | Abuse cases designed for: spam, scraping, enumeration of identifiers, fraud, denial of service, and rate limits per principal ([case study 02](case_studies/02_rate_limiter.md)) |
| 9.4 | Untrusted input treated as untrusted at every boundary — including server-side request forgery when fetching user-supplied URLs, and prompt injection for LLM systems |
| 9.5 | Audit logging for anything irreversible or money-related |

**Cost and operability (5)**

| # | Item |
|---|---|
| 10.1 | Named the dominant cost driver (egress, GPU hours, storage tier, cross-region traffic, per-message provider fees) and its rough magnitude per unit of business value |
| 10.2 | Observability specified: the three or four metrics you would alert on, and the SLO they protect |
| 10.3 | Said how it is deployed and rolled back: canary, percentage rollout, automatic rollback trigger |
| 10.4 | Gave a **migration path** from a plausible existing system, not just a greenfield design |
| 10.5 | Named the blast radius of a bad change and how it is limited (cells, shards, per-tenant isolation, feature flags) |

| Weak | Solid | Strong |
|---|---|---|
| "HTTPS everywhere" and nothing else; no cost sense; no answer to "how do you know it is working" | Authorisation per object, rate limits, the main cost driver, a few alerts | Cost per transaction computed and used in a decision; a rollout plan a real on-call engineer would accept; isolation designed so one tenant or one region cannot take the system down |

---

## 11. Add-on sheets for other round types

### 11.1 Low-level design (LLD)

A different sheet, because a parking-lot or seat-locking answer is marked on code, not capacity. 12 items; 80% is the same gate. Use with [lld/](lld/README.md).

| # | Item |
|---|---|
| L1 | Clarified requirements and wrote 3–5 use cases before any class |
| L2 | Listed entities and responsibilities; no god class, no anaemic data holders |
| L3 | Interfaces at the points of variation (pricing strategy, allocation policy, notification channel) |
| L4 | Named the patterns used and why — strategy, state, observer, factory — and did not use one where a function would do |
| L5 | A state machine for anything with states (a booking, a lock, an elevator car), with illegal transitions impossible rather than merely unused |
| L6 | Concurrency addressed: what is shared, what is locked, how long, and what a second concurrent caller sees |
| L7 | Code compiles or runs, with the core method actually implemented rather than sketched |
| L8 | Edge cases handled in code: empty, full, duplicate request, expiry, cancellation |
| L9 | Tests or at least assertions for the central invariant (no seat double-booked; cache never exceeds capacity) |
| L10 | Complexity of the main operations stated |
| L11 | Said how a new requirement would be added, and showed it touching one place |
| L12 | Stayed in time: a working core beats a complete design that does not run |

### 11.2 ML and LLM design

Add these to the main sheet for ML, recommendation, RAG, agent and inference prompts, with [rubrics 7.10–7.16](../04_ai_driven_interviews/rubrics.md#7-system-design) and [MLE302](../../03_majors/machine_learning_engineering/year_3/MLE302_machine_learning_system_design/README.md).

| # | Item |
|---|---|
| M1 | Converted the business goal into a task, one offline metric and one online metric, and said how they could disagree |
| M2 | Data and labels: sources, label quality, leakage, freshness, feedback loops, privacy |
| M3 | Started from the simplest baseline (rules, retrieval only, a small model) and justified any complexity by expected gain |
| M4 | Serving path with a latency and cost budget per request: batch vs online, caching, token or GPU cost |
| M5 | Evaluation designed before launch: a golden set with slices, regression tests on prompt or model changes, and an online test |
| M6 | Monitoring for drift and quality in production, with a retraining or prompt-update process |
| M7 | For LLM systems: permission-aware retrieval, tool permissions scoped, human approval for irreversible actions, prompt injection treated as untrusted input ([case studies 14](case_studies/14_rag_enterprise_assistant.md), [15](case_studies/15_ai_agent_platform.md)) |

### 11.3 Critique mode (marking someone else's or an AI's design)

Score the **design**, then score your critique. A good critique names, for each problem, the item it fails and the fix:

| # | Item |
|---|---|
| C1 | Every number in the design checked: present, derived from stated assumptions, and actually used |
| C2 | Every box challenged: which access pattern or failure does it serve? Mark the ones with no answer |
| C3 | Every guarantee challenged: "exactly once", "strongly consistent", "99.99%" — what mechanism delivers it, and what does it cost |
| C4 | Missing failure modes listed, especially the timeout path and overload |
| C5 | Missing trade-offs listed: what alternative was never considered |
| C6 | Any invented fact flagged — a company's internal architecture, a precise benchmark, a quoted limit — and checked against a primary source or marked unverifiable |

Item C6 matters because generated designs state fabricated specifics confidently. The same rule applies to a model acting as your interviewer ([mock kit](../04_ai_driven_interviews/how_to_run_a_mock_with_any_llm.md)): check every figure it offers against the sources on these pages.

---

## 12. The 25 most common design-interview mistakes

Collected from the failure patterns the case studies in this folder call out and the courses they link. The number in brackets is the item each mistake costs you.

1. Drawing boxes before writing requirements [1.2].
2. Accepting the prompt's scale instead of asking for it [1.1].
3. "Highly available and scalable" as a non-functional requirement, with no number [1.3].
4. One consistency answer for the whole system [1.4].
5. No non-goals, so the round runs out of time on a side feature [1.5].
6. Estimates computed and then never used [2.6].
7. False precision: "47,312 QPS" from invented assumptions [2.5].
8. Average QPS only, no peak, in a system whose whole problem is the peak [2.2].
9. An API with no idempotency on an operation that moves money or sends messages [3.2].
10. No partition key, or a partition key that guarantees hot shards (today's date, a celebrity id, a single tenant) [3.5].
11. Choosing a database by fashion rather than by access pattern [3.7].
12. Box soup: components that serve no named access pattern or failure [4.4].
13. Never tracing a single request through the diagram [4.2, 4.3].
14. Analytics, fan-out or notifications left on the critical path [4.5].
15. Adding a cache without saying what invalidates it, or what happens when it is cold or down [4.6].
16. Breadth with no depth: ten components at one sentence each [5.1].
17. Naming technologies instead of mechanisms ("Kafka handles ordering") [5.2].
18. Treating a timeout as a failure, so a retry double-charges or double-books [5.4].
19. Claiming "exactly once" without idempotent effects [5.4].
20. Ignoring skew: the celebrity account, the viral link, the one slow dependency [5.5].
21. Assuming dependencies are either up or down, never slow [6.2].
22. Retries with no backoff, jitter or budget — a retry storm designed in [6.4].
23. No degraded mode: every failure becomes an error page [6.5].
24. No trade-offs, or trade-offs with no cost named [7.1, 7.2].
25. Only the final architecture, no v1 — "design for ten million users" when the company has ten thousand [7.4].

Two more that are not about the design at all and still end rounds: spending 20 of 45 minutes on requirements [8.2], and bluffing a number when "I don't know, here is how I would find out" was available [8.6].

---

## 13. Score sheet

Copy this into your notes, or give it to your peer or an LLM grader with the relevant sections of this page.

```markdown
## Design review score sheet
Prompt: <system>            Level targeted: <new grad | SDE-2 | senior | staff>
Date: <yyyy-mm-dd>          Time taken: <min>        Mode: <solo | peer | critique>
Marked by: <self | peer | LLM>     Marked from: <recording | live | transcript>

| Dimension | Items | ✓ | ~ | ✗ | n/a | Points | Band |
|---|---|---|---|---|---|---|---|
| 1 Requirements and scoping | 6 | | | | | | |
| 2 Estimation | 6 | | | | | | |
| 3 API and data model | 7 | | | | | | |
| 4 High-level design | 7 | | | | | | |
| 5 Deep dives | 6 | | | | | | |
| 6 Bottlenecks and failure modes | 6 | | | | | | |
| 7 Trade-offs and evolution | 5 | | | | | | |
| 8 Communication and time | 7 | | | | | | |
| 9 Security, privacy, abuse (senior) | 5 | | | | | | |
| 10 Cost and operability (senior) | 5 | | | | | | |
| Add-on: LLD / ML / critique | 12 / 7 / 6 | | | | | | |

Applicable items: ___   Points: ___   Score: ___%   (gate: 80%)
Rubric equivalent (rubrics.md 7, at target level): ___ / 4

Evidence for the three lowest items (quote or timestamp):
1.
2.
3.

The three fixes, each with its drill and a date:
1.
2.
3.
```

**What to do with the result** — the fixes, not the score:

| Lowest dimension | The drill |
|---|---|
| 1 Requirements | Ten prompts, requirements only, 5 minutes each, no design. Compare with the case studies' section 1 |
| 2 Estimation | The six worked examples in [estimation.md](estimation.md), then 10 drills at 3 minutes each; recite the latency table in [building_blocks.md](building_blocks.md) |
| 3 API and data model | Write the access-pattern table alone for five case studies, then compare with their section 4 |
| 4 High-level design | Redraw one case study's diagram from memory and trace one read and one write out loud |
| 5 Deep dives | Pick one hard part per case study and write it to the depth of its section 6; build one of them with a load test ([overview §5](README.md#5-how-to-practise)) |
| 6 Failures | For three case studies, write the failure table before reading theirs; read the [AWS Builders' Library](https://aws.amazon.com/builders-library/) articles on timeouts and load shedding |
| 7 Trade-offs | For five designs, write the chosen / rejected / why table only |
| 8 Communication | Record a 10-minute summary of a design you already know and watch it back at 1.5× |

Re-mark the same prompt two weeks later and compare dimension scores, not totals. A total that rises while dimension 5 stays flat means you are getting better at the framework and no better at engineering, which is exactly the plateau the [overview §1.5](README.md#15-how-ai-tools-change-design-interviews-and-design-work) warns about.

---

## 14. For a peer interviewer

### 14.1 Your job is to interrupt

Run 45 minutes. Keep the prompt one sentence ("design a food-delivery order-tracking system") and make the candidate ask for the rest. Mark the sheet live — ticks only, with a timestamp for anything you want to quote.

Ask these at the right moments, and stop asking once an item is earned:

| Minute | Ask |
|---|---|
| 2 | "What are the non-functional requirements? Give me a number." |
| 6 | "What is your peak QPS, and why that peak factor?" |
| 12 | "What is the partition key? What happens to the hottest key?" |
| 20 | "Walk me through one write, hop by hop." |
| 25 | "The cache is down. What does the user see?" |
| 30 | "That call timed out. You don't know whether it succeeded. Now what?" |
| 35 | "Ten times the traffic. What breaks first?" |
| 40 | "What did you give up here, and when would you choose differently?" |
| 43 | "What would you ship in six weeks with three engineers?" |

### 14.2 What not to do

- **Do not design.** If you supply the mechanism, the item is ✗, not ~. Say "that is one option; what are the others?" instead.
- **Do not reward fluency.** Confident wrong numbers and named technologies both read as competence. Mark 2.6, 4.4 and 5.2 strictly; they are where fluency is exposed.
- **Do not chase your own favourite design.** The sheet marks the work, not agreement with you. A design unlike the case study that passes the items is a pass.
- **Do push once, then move on.** One follow-up per weakness. Three is interrogation and the rest of the sheet goes unmarked.

### 14.3 The debrief, in five minutes

Score, then the three lowest items with evidence, then the three drills and dates. Finally, the level call using [overview §1.2](README.md#12-by-level): which level does this answer meet? That sentence is more useful to your peer than the percentage.

### 14.4 Calibrating a marker (human or LLM)

1. Give the marker this page, not "score my design out of 10".
2. Demand evidence per item: a quote, a timestamp, or a point on the board.
3. Mark one deliberately weak answer and one strong one first. If both land in the same band, the marker is not discriminating and its scores are noise.
4. Two markers should agree within 10 points; where they differ by more, re-read that dimension's items together — usually one of you is marking the design's quality rather than the work done.
5. Watch for verbosity bias, in yourself and in a model: a longer answer is not a better one. Ask whether the score would change if the answer were half as long with the same content.

---

## Sources and related pages

- The framework, the time budgets and the level expectations this sheet marks against: [section overview](README.md), and each case study's section 10 ("What interviewers look for").
- Loop-level scoring, the 1–4 scale and the round-outcome rule: [rubrics.md](../04_ai_driven_interviews/rubrics.md), especially [§7 System design](../04_ai_driven_interviews/rubrics.md#7-system-design). Running a mock with a model: [the mock kit](../04_ai_driven_interviews/how_to_run_a_mock_with_any_llm.md).
- Mechanisms the items refer to: [building_blocks.md](building_blocks.md) · [estimation.md](estimation.md) · [lld/](lld/README.md) · the 16 [case studies](README.md#3-the-16-case-studies). Coding rounds have their own marking method in [DSA for hiring](../02_dsa_for_hiring/README.md).
- External references for the failure-handling items: AWS Builders' Library (timeouts, retries, load shedding, cells) — https://aws.amazon.com/builders-library/ · Google SRE book, "Handling Overload" and "Addressing Cascading Failures" — https://sre.google/sre-book/table-of-contents/ · Stripe, "Designing robust and predictable APIs with idempotency" — https://stripe.com/blog/idempotency
- The item list, weights and bands on this page are editorial judgement (**analysis**) built from the framework and case studies in this folder. No company's internal design rubric is reproduced here; employers write their own and they differ.

_Last reviewed: 2026-10_
