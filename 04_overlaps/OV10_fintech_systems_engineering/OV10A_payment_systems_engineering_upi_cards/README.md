# OV10A · Payment Systems Engineering: UPI, Cards and Ledgers

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 7 | 4 (≈ 120 hours) | L3 → L4 | [BE304](../../../03_majors/backend_engineering/year_3/BE304_asynchronous_systems_queues_streams_and_event/README.md), [SEC305](../../../03_majors/cybersecurity_defense/year_3/SEC305_governance_risk_and_compliance/README.md), [DEN303](../../../03_majors/data_engineering/year_3/DEN303_streaming_systems_kafka_and_flink/README.md); corequisite [BE401](../../../03_majors/backend_engineering/year_4/BE401_payments_grade_systems_transactions_idempotency/README.md) | [OV10B](../OV10B_fraud_detection_and_risk_systems/README.md), [BE501](../../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md), [THS501](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) |

The first of the two courses in the **[OV10 FinTech Systems Engineering](../README.md)** overlap, built on [BE401](../../../03_majors/backend_engineering/year_4/BE401_payments_grade_systems_transactions_idempotency/README.md) × [SEC305](../../../03_majors/cybersecurity_defense/year_3/SEC305_governance_risk_and_compliance/README.md) × [DEN303](../../../03_majors/data_engineering/year_3/DEN303_streaming_systems_kafka_and_flink/README.md). OV10A builds the money-movement machine: the ledger, the rails, the lifecycle of a payment and the reconciliation that proves the books are right. [OV10B](../OV10B_fraud_detection_and_risk_systems/README.md) then decides, in milliseconds and with incomplete information, which of those payments should be allowed to happen at all. Take A before B.

**What it assumes from each parent major**

- From **[backend engineering](../../../03_majors/backend_engineering/README.md)**: [BE304](../../../03_majors/backend_engineering/year_3/BE304_asynchronous_systems_queues_streams_and_event/README.md) for queues, streams, exactly-once illusions and event-driven design, and [BE401](../../../03_majors/backend_engineering/year_4/BE401_payments_grade_systems_transactions_idempotency/README.md) as a co-requisite for transactions, idempotency keys and reconciliation patterns at the service level. BE401 teaches the primitives; OV10A connects them to real rails, scheme rules and a general ledger.
- From **[cybersecurity and defence](../../../03_majors/cybersecurity_defense/README.md)**: [SEC305](../../../03_majors/cybersecurity_defense/year_3/SEC305_governance_risk_and_compliance/README.md) for control frameworks, audit evidence, risk registers and how a regulator reads a system. You will apply that directly to PCI DSS scope, key management and RBI directions rather than learning compliance vocabulary from scratch.
- From **[data engineering](../../../03_majors/data_engineering/README.md)**: [DEN303](../../../03_majors/data_engineering/year_3/DEN303_streaming_systems_kafka_and_flink/README.md) for Kafka and Flink, event-time semantics, watermarks and stateful processing — the machinery behind settlement files, reconciliation jobs and the real-time feature pipelines OV10B depends on.

## Why this course matters now

Payments is the part of software where a bug is money. India runs one of the largest real-time retail payment systems in the world through UPI, and NPCI publishes its volumes monthly ([NPCI UPI product statistics](https://www.npci.org.in/what-we-do/upi/product-statistics)); instant rails have become the default elsewhere too, with Pix launched by Banco Central do Brasil in November 2020 ([BCB](https://www.bcb.gov.br/en/financialstability/pix_en)), FedNow live in the United States since July 2023 ([Federal Reserve](https://www.frbservices.org/financial-services/fednow)), and the EU Instant Payments Regulation (EU) 2024/886 forcing ten-second credit transfers across the euro area ([EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/886/oj)). The messaging layer is changing underneath: SWIFT's coexistence period for MT cross-border payment messages ended in November 2025, leaving ISO 20022 as the format banks must speak ([Swift](https://www.swift.com/standards/iso-20022)). Card rules tightened in parallel: PCI DSS v4.0.1 was published in June 2024 and its future-dated requirements became effective on 31 March 2025 ([PCI SSC](https://www.pcisecuritystandards.org/document_library/)), and in India card-on-file tokenisation became mandatory from 1 October 2022 (Reserve Bank of India, card-on-file tokenisation circulars, 2021-22; see the [RBI notifications index](https://www.rbi.org.in/Scripts/NotificationUser.aspx)).

AI tools are genuinely useful here: they draft ISO 8583 and ISO 20022 parsers, generate reconciliation SQL, explain a scheme's decline codes, and write the first version of a webhook handler. What they do not do is own the money. Deciding what the ledger's invariants are, what happens to a payment that was captured but never settled, whether a retry is safe, which rupee belongs to which merchant after a partial refund and a chargeback, and how to explain a two-paisa break to an auditor — those decisions are made by engineers who understand both the accounting and the distributed system, and they are the reason payment engineers are paid what they are.

## Learning outcomes

By the end you can:

1. **Model** money as a double-entry ledger with immutable entries, balanced transactions, currencies and minor units, and **prove** balances are reconstructable from entries alone.
2. **Design** state machines for the card lifecycle (authorise, capture, void, refund, chargeback, representment) and the UPI lifecycle (collect, pay, mandate, dispute), with every transition idempotent.
3. **Implement** idempotency, exactly-once effects over at-least-once delivery, and compensating actions, and **explain** why distributed transactions are the wrong tool.
4. **Parse and generate** ISO 8583 and ISO 20022 messages, and **explain** what each field commits the sender to.
5. **Build** a UPI-style collect-and-pay integration against a sandbox, including mandates, webhooks, deemed-approved handling and timeouts.
6. **Reduce** PCI DSS scope with network tokens, hosted fields and point-to-point encryption, and **document** the resulting scope and key-management design.
7. **Run** a settlement and reconciliation pipeline over scheme and bank files, **detect** breaks automatically, and **close** a day's books with an auditable trail.
8. **Design** payouts, fees, taxes, FX and merchant balances so that the platform's own books balance against every counterparty.
9. **Operate** payments: SLOs, decline-rate monitoring, stuck-payment sweepers, dual-write avoidance, and incident response for money in flight.
10. **Verify** AI-generated parsers, reconciliation logic and compliance claims against specifications and against the ledger's invariants.

## Chapters and lessons

### Chapter 1 · Money as data (week 1)

| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Double entry, for engineers | Accounts, debits and credits, a transaction as a set of balanced entries, the accounting equation; why entries are append-only and balances are derived | Record 20 everyday business events as balanced entries by hand |
| 1.2 Representing amounts | Minor units and integer arithmetic, ISO 4217 currency codes and exponents, zero-decimal and three-decimal currencies, rounding rules, why floating point is banned | Write an amount type with tests including a 3-decimal currency and a half-up versus banker's rounding comparison |
| 1.3 Chart of accounts for a platform | Asset, liability, income and expense accounts for a payment platform: customer balances, merchant payables, scheme receivables, fees, taxes, suspense and clearing accounts | Design a chart of accounts for a marketplace with payouts and refunds |
| 1.4 Invariants | Every transaction sums to zero per currency; no entry is ever updated or deleted; balances equal the sum of entries; suspense accounts must empty | Implement the four invariants as database constraints or tests that fail loudly |

**Check your understanding:** Why does a refund create new entries instead of reversing old ones? What does a non-empty suspense account at close of day mean? Why is a `balance` column an optimisation and not the truth?

### Chapter 2 · The ledger as a system (week 2)

| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Schema and storage | Entries, transactions, accounts, metadata; append-only tables, partitioning by time, hot-balance caching, materialised balances with versioning | Build the schema; measure insert throughput and balance-read latency |
| 2.2 Concurrency on hot accounts | Row-level contention on a platform's own accounts, serialisation anomalies, pessimistic versus optimistic approaches, batching, sharding a hot account into sub-accounts | Reproduce a lost-update bug under concurrency, then fix it and prove it with a stress test |
| 2.3 Holds, authorisations and available balance | Pending versus posted, holds that expire, available = posted − holds, over-release bugs | Implement holds with expiry; show that an expired hold cannot be captured |
| 2.4 Purpose-built ledgers | What TigerBeetle, Formance and bank core ledgers optimise for; event sourcing versus a relational ledger; when "just use Postgres" is right | Load the same workload into your ledger and one purpose-built engine; compare throughput and operational cost |
| 2.5 Auditability | Immutable entries with a hash chain or append-only log, who-changed-what, retention, time travel ("what was this balance on 31 March?") | Answer a historical balance query from entries only, with no mutable state |

**Check your understanding:** Why is a hot platform account the hardest row in the database? Which anomaly does `SERIALIZABLE` prevent that `REPEATABLE READ` does not, in your engine? How would you prove to an auditor that no entry was edited?

### Chapter 3 · Idempotency and the lifecycle of a payment (week 3)

| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Why not distributed transactions | Pat Helland, *Life beyond Distributed Transactions*; two-phase commit across a bank you do not control; activities and entities instead | Rewrite a 2PC design as an activity-based one and list what it gives up |
| 3.2 Idempotency done properly | Idempotency keys, request fingerprinting, storing the response, concurrent duplicate handling, key scope and expiry; Helland's *Idempotence Is Not a Medical Condition*; how Stripe's API specifies it | Implement an idempotent `POST /payments` that survives duplicate and concurrent retries |
| 3.3 State machines | Allowed transitions for authorise → capture → settle → refund → chargeback → representment; terminal states; "unknown" as a first-class state | Encode the machine with illegal transitions rejected by tests |
| 3.4 Sagas and compensation | Garcia-Molina and Salem's sagas, compensating entries, why you reverse with new entries, orchestration versus choreography; durable execution engines as a modern answer | Implement a payout saga with a compensating path and kill the worker mid-saga |
| 3.5 The unknown outcome | Timeouts where the upstream may or may not have moved money; status queries, reconciliation as the source of truth, deemed-approved rules; never double-charging a customer to resolve ambiguity | Build the stuck-payment sweeper and prove it resolves all three outcomes correctly |

**Check your understanding:** Why is "retry until success" dangerous even with an idempotency key, if the key is scoped wrongly? What is the correct customer-facing status while an outcome is unknown? Which state in your machine is allowed to be re-entered, and why?

### Chapter 4 · Card rails (week 4)

| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Who is who | Cardholder, merchant, acquirer, scheme, issuer, payment facilitator, orchestrator, gateway; the four-party model and where fees come from (interchange, scheme fee, acquirer margin, MDR) | Draw the money and message flow for one ₹1,000 card payment including every fee |
| 4.2 ISO 8583 | Message types, bitmaps, data elements, field 39 response codes, MACs; why a 1980s format is still the authorisation language | Write a parser and generator for a documented subset; round-trip a sample set |
| 4.3 Authorisation and capture | Pre-authorisation, incremental auth, partial capture, voids, auth expiry, stand-in processing, soft versus hard declines and retry etiquette | Model a hotel-style auth-then-capture flow with incremental authorisations |
| 4.4 EMV, PIN and 3-D Secure | EMVCo books in outline; ISO 9564 PIN blocks and HSM-held keys; 3-D Secure 2.x, risk-based authentication, liability shift; India's additional-factor requirement | Integrate a 3DS2 sandbox; record the authentication result and liability outcome |
| 4.5 Tokenisation | PAN, network tokens (scheme token services), acquirer tokens, card-on-file tokenisation under RBI's mandate; token lifecycle and updater services | Replace stored PANs with network tokens in a test integration and show scope reduction |

**Check your understanding:** Who bears the loss on a fraudulent 3DS-authenticated transaction, and why does that change merchant behaviour? Why does a partial capture leave money that must be explicitly released? What breaks when a network token's underlying card is reissued?

### Chapter 5 · UPI and India's rails (weeks 5–6)

| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 The architecture | NPCI as the switch, PSPs, sponsor banks, remitter and beneficiary banks, VPA resolution, the Unified Payments Interface as an immediate-debit, immediate-credit system | Draw the UPI message flow for a pay and a collect, naming every party |
| 5.2 Integration surface | Collect requests, intent and QR (UPI deep links, static and dynamic QR), mandates and UPI AutoPay, UPI 123PAY, RuPay credit card and credit line on UPI, UPI Lite and delegation; webhooks and callbacks | Build a checkout against a PSP sandbox supporting intent, QR and collect |
| 5.3 Failure semantics | Timeouts, deemed-approved transactions, reversal flows, technical declines (TD) versus business declines (BD), transaction reference uniqueness, the chargeback and dispute workflow via the dispute management system | Script every failure case against the sandbox; document the correct customer message for each |
| 5.4 The other rails | IMPS, NEFT and RTGS (both operating 24×7) and their cut-offs and limits; NACH mandates; BBPS; Aadhaar Enabled Payment System; e-RUPI; cross-border UPI linkages | Choose the right rail for six business scenarios and defend each choice on cost, speed and finality |
| 5.5 Regulation you build against | RBI Payment Aggregator and Payment Gateway guidelines (17 Mar 2020), the nodal/escrow account model, settlement cycles (T+1), KYC obligations, RBI's Master Direction on Digital Payment Security Controls (Feb 2021), DPDP Act 2023 and the DPDP Rules 2025 for customer data | Write the compliance note for a merchant-facing aggregator feature, citing the specific circular text |

**Check your understanding:** Why can a UPI payment be "successful" for the payer and unknown to the merchant, and what resolves it? Which rail would you choose for a ₹5 crore B2B payment that must be final today? What does an escrow account requirement change about your ledger design?

### Chapter 6 · ISO 20022 and bank integration (week 7)

| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 The standard | Message families (pain, pacs, camt), structured remittance data, the end-to-end identifier, why richer data helps reconciliation and sanctions screening | Generate a `pain.001` and read a `camt.053` statement |
| 6.2 Migration reality | The end of MT coexistence for cross-border payments in November 2025, truncation problems, data loss between formats, mapping tables | Map five MT fields to ISO 20022 and document what cannot be preserved |
| 6.3 Statements and virtual accounts | `camt.052/053/054`, virtual account numbers for payer identification, matching inbound credits to invoices | Match a statement file to an invoice set; report the unmatched tail |
| 6.4 Connectivity and files | SFTP file drops, host-to-host, bank APIs, batch windows, duplicate file delivery, out-of-order files, idempotent ingestion | Build a file ingester that is safe against duplicate and out-of-order delivery |

**Check your understanding:** Why does the end-to-end identifier matter more than the amount for reconciliation? What do you do when the bank sends yesterday's file twice? Which ISO 20022 field would you insist your bank populates, and why?

### Chapter 7 · Settlement, fees and reconciliation (weeks 8–9)

| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Settlement versus authorisation | Why the money arrives days after the "success" screen; net settlement, scheme settlement reports, funding accounts, T+n cycles | Build the settlement model for the card and UPI flows you integrated |
| 7.2 Three-way reconciliation | Your ledger versus the processor's report versus the bank statement; matching keys, tolerance, timing differences, duplicate and missing records | Implement automated matching; report match rate and the unmatched tail |
| 7.3 Breaks | A taxonomy of breaks (timing, amount, duplicate, missing, FX, fee), investigation workflow, suspense accounting while a break is open, ageing reports | Investigate ten injected breaks; close each with entries and a written cause |
| 7.4 Fees and taxes | Interchange, scheme fees, MDR, platform commission, GST on fees, tax withholding, fee accrual versus collection, rounding across thousands of line items | Compute and post fees for a day's volume; prove the rounding residue is accounted, not lost |
| 7.5 FX and multi-currency | Quote, spread, rate expiry, settlement currency versus presentment currency, revaluation, realised and unrealised gains | Post a cross-currency payment with a spread and show both legs balance |
| 7.6 Closing the day | Cut-offs, freeze, control totals, exception list, sign-off, restating a closed period | Run a daily close with a one-page control report |

**Check your understanding:** Why can your ledger be right and still disagree with the processor's report? What is the correct accounting treatment for a break you cannot explain by close of day? Where does the rounding residue of 50,000 fee calculations go?

### Chapter 8 · Payouts, balances and platform money (week 10)

| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Merchant and user balances | Liability accounts, holds and reserves, rolling reserves for risky merchants, negative balances, clawback after a chargeback | Model a merchant balance with a rolling reserve and a chargeback clawback |
| 8.2 Payouts | Batch versus instant payouts, beneficiary validation (penny drops, account name matching), failed payouts and re-credit, payout rails and their cut-offs | Build a payout pipeline with validation, retries and a failure re-credit path |
| 8.3 Marketplaces and split settlement | Split payments, escrow models, who is the merchant of record, refunds across split parties, platform fees | Design split settlement for a three-sided marketplace and prove the books balance |
| 8.4 Subscriptions and mandates | Card-on-file recurring, UPI AutoPay and NACH mandates, pre-debit notification requirements, dunning and retry schedules, involuntary churn | Implement a mandate lifecycle with pre-debit notice and a retry ladder |

**Check your understanding:** Why does a rolling reserve exist, and whose money is it? What does "merchant of record" change about refunds and tax? Why is a failed payout harder to handle than a failed charge?

### Chapter 9 · Security, keys and scope (week 11)

| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 PCI DSS as an engineering constraint | The cardholder data environment, what touching a PAN costs, SAQ types, scope reduction with hosted fields, iframes and P2PE, v4.0.1's future-dated requirements effective 31 Mar 2025 | Draw the CDE boundary for two architectures and compare audit burden |
| 9.2 Key management | HSMs, key hierarchies, zone master keys, ANSI X9.24 / TR-31 key blocks, PIN block formats (ISO 9564), key ceremonies, dual control and split knowledge | Perform a mock key ceremony with dual control and write the ceremony record |
| 9.3 Secrets and signatures in integrations | Webhook signature verification with replay protection, mutual TLS to banks, certificate rotation without downtime, API key scoping | Verify a signed webhook correctly, including a replayed and a tampered sample |
| 9.4 Abuse at the protocol level | Card testing and enumeration against your endpoints, refund abuse, auth-reversal abuse, rate limiting and velocity controls as engineering (deep treatment in [OV10B](../OV10B_fraud_detection_and_risk_systems/README.md)) | Add velocity limits to your payment endpoint and measure the false-block rate |
| 9.5 Audit evidence | Mapping controls to SEC305's frameworks, log retention, access reviews, change management for money-moving code, segregation of duties | Produce the evidence pack for three controls on your own system |

**Check your understanding:** Which single architectural choice most reduces PCI scope, and what does it cost in checkout conversion? Why is dual control required for key ceremonies? What makes a webhook endpoint replay-safe?

### Chapter 10 · Operating a payment system (week 12)

| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 What to watch | Authorisation rate by issuer, bank and instrument; decline-code mix; latency per hop; settlement lag; break ageing; funds-at-risk; the dashboards an operations team actually uses | Build the payments SLO dashboard with four indicators and alert thresholds |
| 10.2 Degradation | Rail outages, issuer downtime, failover between PSPs, smart routing, queueing payments versus failing fast, honest customer messaging | Simulate a PSP outage; implement and measure a routing failover |
| 10.3 Money incidents | Double-charge, missing credit, wrong-amount capture, duplicate payout; triage, customer remediation, ledger correction with reversing entries, regulatory reporting duties | Run a double-charge incident end to end, including the corrective entries |
| 10.4 Changing money-moving code | Shadow runs, dual-write avoidance, migrating a ledger without downtime, backfills with control totals, feature flags for financial logic | Migrate a ledger schema online and prove balances unchanged with control totals |

**Check your understanding:** Why is a high authorisation rate not always good? What is the first question in a missing-credit incident? Why is a dual write between a ledger and a cache a correctness bug and not a performance one?

### Chapter 11 · AI in payment engineering (weeks 13–14)

| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Where it helps | Drafting ISO 8583 and ISO 20022 parsers, reconciliation SQL, decline-code explanations, test-data generators, integration scaffolding, documentation of scheme rules | Have an assistant generate a reconciliation query; test it against a labelled break set |
| 11.2 Verification discipline | Property-based tests on ledger invariants, differential testing against a reference implementation, replaying real (de-identified) traffic, control totals on every generated transformation | Reject or accept five AI-written transformations with evidence |
| 11.3 Where it fails | Confident wrong field numbers and scheme rules, rounding and currency-exponent errors, idempotency that works for duplicates but not for concurrency, compliance claims citing superseded circulars | Build the course's failure log with at least six classified, reproducible examples |
| 11.4 Agents and money | Read-only analysis versus actions that move money; approval gates, amount limits, blast radius, audit trails, prompt injection through merchant-supplied descriptions and webhook payloads | Design the permission model for an operations assistant that may propose but not post entries |

**Check your understanding:** What is the minimum test that must pass before any generated ledger code is merged? Why is a merchant description field an injection channel? Which payment action should never be behind an autonomous agent, and what is your argument?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Double entry by hand and an amount type | Chart of accounts |
| 2 | 2 | Lab 2 · Ledger schema, invariants, hot-account stress test | Concurrency report |
| 3 | 3 | Lab 3 · Idempotency and the payment state machine | **P1 due** |
| 4 | 4 | Lab 4 · ISO 8583 subset and card lifecycle | Parser test suite |
| 5 | 5 | Lab 5 · UPI sandbox integration | Intent, QR and collect flows working |
| 6 | 5 | Lab 5 (cont.) · Failure semantics and disputes | Failure-case matrix |
| 7 | 6 | Lab 6 · ISO 20022 generation and statement matching | Match-rate report |
| 8 | 7 | Lab 7 · Three-way reconciliation | **P2 due** |
| 9 | 7 | Lab 7 (cont.) · Breaks and fees | Mid-term (AI off): ledger and reconciliation reasoning |
| 10 | 8 | Lab 8 · Payouts and split settlement | Marketplace books balanced |
| 11 | 9 | Lab 9 · Key ceremony, webhook security, PCI scope | Scope and evidence pack |
| 12 | 10 | Lab 10 · Outage failover and a money incident | Incident write-up |
| 13 | 11 | Lab 11 · AI-generated transformations under test | Failure log |
| 14 | — | Integration week | **P3 due** |
| 15 | Review | Live close-the-books exercise and oral defence of P3 | Final exam |

## Working with AI in this course

- **Use AI for:** parser and mapper scaffolding for documented message formats; reconciliation and reporting SQL; generating edge-case test data (odd currencies, partial captures, duplicate files); explaining a decline code or a scheme rule you then verify in the primary document; drafting runbooks and incident timelines.
- **Do without AI (drills):** double-entry modelling and chart-of-accounts design; reasoning about concurrency on a hot account; designing the idempotency key scope; deciding the accounting treatment of an unexplained break; the mid-term and the final close-the-books exercise are AI-off.
- **Verify AI output by:** property-based tests asserting the four ledger invariants on every path; control totals before and after any generated transformation; differential testing against a reference parser or a recorded production sample; checking every cited circular, scheme rule or standard clause in the primary source and recording the version and date you read.
- **Where AI still fails here:** keep your own evidence log. Expect currency-exponent and rounding mistakes, idempotency implementations that are duplicate-safe but not concurrency-safe, reconciliation logic that silently drops the unmatched tail, state machines that permit refund-after-chargeback, and confident citations to RBI or scheme rules that have been superseded. None of these are caught by reading the code; they are caught by tests and by the books not balancing.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (11, with measured results) | 25% |
| Projects P1–P3 | 35% |
| Mid-term (AI off) | 10% |
| Final: live close-the-books exercise (AI off) + oral defence of P3 | 30% |

**Mastery gate.** You pass when you can, with AI tools off: (1) design a ledger for a described product and defend its invariants, hot-account strategy and audit trail under questioning; (2) given a day of transactions, a processor report and a bank statement with ten injected breaks, find all ten, classify them and post correct entries within 90 minutes; (3) given a payment API, make a duplicated and concurrently retried request provably safe; (4) explain the full path of one ₹1,000 card payment and one ₹1,000 UPI payment, including every fee and every account the money touches.

## Industry reality

Payment engineering is a named specialisation at banks, aggregators and platforms, and the public record is unusually rich because the rails are documented. NPCI publishes UPI circulars, procedural guidelines and monthly statistics; RBI publishes the Payment Aggregator guidelines, the Digital Payment Security Controls directions and the card tokenisation circulars that every Indian checkout is built around; EMVCo and the PCI Security Standards Council publish the card specifications and audit requirements; Swift documents the ISO 20022 migration. Teams are small relative to the money they move, so the premium is on engineers who can read a specification and hold an invariant in their head. The two questions asked in every interview — "how do you make this idempotent" and "how do you know the books are right" — come straight out of this course.

**Interview questions from this course**

1. *Design a ledger for a wallet product.* Strong answer: append-only entries, balanced transactions per currency, integer minor units, a chart of accounts separating customer liability from platform assets, derived balances with a materialised cache that is reconstructable, holds with expiry, hot-account contention strategy, and an audit story for historical balances.
2. *A customer was charged twice. Walk me through it.* Strong answer: identify both payments and their idempotency keys and request fingerprints, determine whether the duplicate came from a client retry, a webhook replay or a gateway retry, check the authorisation and settlement records, refund with new reversing entries rather than editing history, fix the key scope or the retry policy, and reconcile so the fix shows up in the next close.
3. *Why not use a distributed transaction between your service and the bank?* Strong answer: you do not control the bank's resource manager, holding locks across a network partition is unacceptable, and finality is asynchronous anyway; names activity-based design, idempotency keys, sagas with compensating entries, status queries and reconciliation as the real source of truth.
4. *Your reconciliation shows a two-paisa difference. What do you do?* Strong answer: treat it as a break with a class and an owner rather than a rounding annoyance, park it in suspense, find the rule difference (fee rounding, FX spread, tolerance in a scheme report), fix the rule not the number, and show the control total that makes the break visible next time.
5. *What changes in your design when the regulator requires an escrow account and T+1 settlement?* Strong answer: platform funds and customer funds become separate asset accounts with their own reconciliation; payouts are constrained by cleared balances; the ledger must answer "whose money is this" at any instant; monitoring gains funds-at-risk and settlement-lag indicators.

## Resources (free first)

- **Rails and standards:** NPCI UPI circulars and product documentation — https://www.npci.org.in/what-we-do/upi/circular ; RBI payment system circulars and Master Directions — https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx ; ISO 20022 message catalogue — https://www.iso20022.org/iso-20022-message-definitions ; Swift ISO 20022 programme — https://www.swift.com/standards/iso-20022 ; EMVCo specifications — https://www.emvco.com/specifications/ ; PCI SSC document library (DSS v4.0.1) — https://www.pcisecuritystandards.org/document_library/
- **Engineering writing:** Pat Helland, "Life beyond Distributed Transactions: An Apostate's Opinion" (CIDR 2007; ACM Queue 2016) — https://queue.acm.org/detail.cfm?id=3025012 ; Pat Helland, "Idempotence Is Not a Medical Condition" (ACM Queue, 2012) — https://queue.acm.org/detail.cfm?id=2187821 ; Hector Garcia-Molina and Kenneth Salem, "Sagas" (ACM SIGMOD 1987); Martin Kleppmann, *Designing Data-Intensive Applications* (O'Reilly, 2017); Jim Gray and Andreas Reuter, *Transaction Processing: Concepts and Techniques* (Morgan Kaufmann, 1992)
- **APIs to read as documentation:** Stripe idempotent requests — https://docs.stripe.com/api/idempotent_requests ; Razorpay payments and UPI docs — https://razorpay.com/docs/ ; Adyen payment lifecycle docs — https://docs.adyen.com/
- **Open-source ledgers and tools:** TigerBeetle — https://docs.tigerbeetle.com/ ; Formance Ledger — https://github.com/formancehq/ledger ; Apache Fineract (core banking) — https://fineract.apache.org/ ; `jpos` for ISO 8583 — https://github.com/jpos/jPOS
- **Practice:** PSP sandboxes (Razorpay, Cashfree, Stripe test mode) for integration labs; publicly documented sample ISO 20022 messages from ISO 20022 and from bank developer portals.
- **Paid, optional:** scheme rulebooks and ISO standard texts behind paywalls; not required for any lab. Where a rule matters, the free circular or developer documentation states it.

## Sources

All checked October 2026.

- NPCI, UPI product statistics (monthly volumes) — https://www.npci.org.in/what-we-do/upi/product-statistics
- Reserve Bank of India, "Guidelines on Regulation of Payment Aggregators and Payment Gateways" (17 Mar 2020); searchable in the RBI notifications index — https://www.rbi.org.in/Scripts/NotificationUser.aspx
- Reserve Bank of India, card-on-file tokenisation (CoFT) circulars (2021-22), mandatory from 1 Oct 2022; searchable in the RBI notifications index — https://www.rbi.org.in/Scripts/NotificationUser.aspx
- Reserve Bank of India, *Master Direction on Digital Payment Security Controls* (18 Feb 2021); listed in the RBI Master Directions index — https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx
- PCI Security Standards Council, PCI DSS v4.0.1 (Jun 2024; future-dated requirements effective 31 Mar 2025) — https://www.pcisecuritystandards.org/document_library/
- Swift, ISO 20022 for payments; end of MT coexistence for cross-border payments, November 2025 — https://www.swift.com/standards/iso-20022
- Banco Central do Brasil, Pix (launched Nov 2020) — https://www.bcb.gov.br/en/financialstability/pix_en
- Federal Reserve Financial Services, FedNow Service (live Jul 2023) — https://www.frbservices.org/financial-services/fednow
- Regulation (EU) 2024/886 on instant credit transfers — https://eur-lex.europa.eu/eli/reg/2024/886/oj
- EMVCo, 3-D Secure specifications — https://www.emvco.com/specifications/
- Ministry of Electronics and IT, Digital Personal Data Protection Act 2023 and DPDP Rules 2025 — https://www.meity.gov.in/data-protection-framework

_Last reviewed: 2026-10_
