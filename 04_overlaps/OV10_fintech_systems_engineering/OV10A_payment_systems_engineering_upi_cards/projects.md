# OV10A · Labs and projects

All work uses sandbox and test credentials only. Never use a real card number, a real VPA belonging to someone else, or a live merchant account. Never move real money for a lab. Payment-system work is regulated: in India, operating a payment aggregator requires RBI authorisation, so your projects are simulations and sandbox integrations, never services offered to real merchants or users.

Every lab ships code in a repository, a test suite (property-based tests where the README asks for invariants), and a short write-up with measured numbers. Every financial lab also ships **control totals**: the number of transactions, the sum of debits, the sum of credits, and a statement that they balance.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Double entry and money types | Record 20 business events as balanced entries by hand; implement an amount type with ISO 4217 exponents, including a three-decimal currency; compare rounding modes | Hand-worked ledger, amount library with tests, chart of accounts for a marketplace | 4 h |
| 2 · Ledger schema and hot accounts | Append-only entries, transactions, accounts; the four invariants as constraints or failing tests; reproduce and then fix a lost-update bug on the platform's own account under concurrency | Schema, invariant tests, stress-test results (throughput, p99 latency, contention before and after the fix) | 6 h |
| 3 · Idempotency and the state machine | Idempotent `POST /payments` with key scoping, request fingerprinting and stored responses; the full card state machine with illegal transitions rejected; a stuck-payment sweeper | API, concurrency test showing one charge from 50 simultaneous identical requests, state-machine tests, sweeper proof for success/failure/unknown outcomes | 6 h |
| 4 · ISO 8583 subset | Parser and generator for a documented subset (MTI, bitmaps, a dozen data elements, field 39); round-trip a provided sample set; fuzz the parser | Library, round-trip tests, fuzzing report with the crashes found and fixed | 5 h |
| 5 · UPI sandbox integration | A checkout against a PSP sandbox supporting intent links, dynamic QR and collect requests, plus a mandate (AutoPay) flow; handle every documented failure case | Working integration, failure-case matrix (code → meaning → customer message → ledger effect), webhook verification tests | 7 h |
| 6 · ISO 20022 and statement matching | Generate a `pain.001`; ingest a `camt.053`; match credits to invoices with virtual account identifiers; make ingestion safe against duplicate and out-of-order files | Generator, ingester, match-rate figure with the unmatched tail listed and explained | 5 h |
| 7 · Three-way reconciliation | Reconcile your ledger against a processor report and a bank statement; ten injected breaks of different classes; fee and FX posting with rounding residue accounted | Matching engine, break register with causes and corrective entries, proof that rounding residue is posted and not lost | 7 h |
| 8 · Payouts and split settlement | Beneficiary validation, batch and instant payouts, retries, failed-payout re-credit; split settlement for a three-sided marketplace with platform fees | Pipeline, balance report per party, chargeback clawback demonstration | 5 h |
| 9 · Keys, scope and webhook security | Mock key ceremony with dual control and split knowledge; PCI scope diagrams for two architectures; webhook signature verification including replay and tamper cases | Ceremony record, two scope diagrams with audit-burden comparison, security tests | 5 h |
| 10 · Outage failover and a money incident | Simulate a PSP outage and route around it; then run an injected double-charge incident end to end | Routing design with measured failover time and success-rate impact, incident timeline, corrective entries, customer remediation note | 5 h |
| 11 · AI-generated transformations under test | Have an assistant write a reconciliation query, a message mapper and an idempotency layer; test all three against labelled data and concurrency | Failure log with at least six classified, reproducible defects, the fixes, and the review checklist you now use | 4 h |

## Projects

### P1 · A ledger you would trust with money (L1, ~6 hours)

**Real-world inspiration.** Every payment company eventually builds or buys a ledger, and the ones that go wrong go wrong the same ways: mutable balances, floating-point amounts, and no way to answer "what was this balance last March". TigerBeetle and Formance exist because these mistakes are common enough to productise the fix.

**What to build.** A double-entry ledger service with an HTTP API: create accounts, post balanced transactions, place and release holds, read balances and statements, and query a historical balance at any timestamp.

**Acceptance criteria**

- Entries are append-only; there is no code path that updates or deletes an entry, and a test proves an attempted update fails.
- Every transaction balances to zero per currency; a test suite including property-based tests generates random transaction sets and asserts the invariant after each.
- Amounts are integers in minor units with the currency's ISO 4217 exponent; a three-decimal currency and a zero-decimal currency are both covered by tests.
- Balances are derived; the materialised balance is reconstructable from entries, and a test rebuilds every balance from scratch and compares.
- A historical balance query for any past timestamp returns the same value as a full replay to that point.
- Holds expire; an expired hold cannot be captured, and available balance equals posted minus active holds at all times.
- Under 50 concurrent writers against one hot account, no balance is lost; the test reports throughput and p99 latency and the contention strategy is explained.

**Stretch goals.** Add a hash chain over entries and verify it. Shard the hot account and measure the throughput gain and the complexity cost.

**What it proves to an employer.** You understand the one component that must never be wrong, and you test it the way money code has to be tested.

### P2 · End-to-end payment flow with reconciliation (L2, ~15 hours)

**Real-world inspiration.** The gap between "payment successful" on screen and money in a merchant's bank account is where most fintech incidents live. RBI's Payment Aggregator guidelines (17 March 2020) require settlement discipline and nodal/escrow handling, and every aggregator runs a daily three-way reconciliation to prove it.

**What to build.** A payment service covering one card flow (sandbox) and one UPI flow (sandbox) from checkout to settled funds, posting into your P1 ledger, with a daily reconciliation and close.

**Acceptance criteria**

- Both flows support the full lifecycle: authorise/collect, capture, refund (full and partial), and a dispute path; each transition posts entries and is idempotent.
- All three outcomes of a timeout (succeeded, failed, unknown) are handled; the sweeper resolves unknowns from a status query or reconciliation and never double-charges; a test drives all three.
- Webhooks are signature-verified with replay protection; duplicate and out-of-order webhook delivery is safe, proven by test.
- A simulated processor report and bank statement are reconciled daily with a match rate ≥ 99% on clean days; all unmatched items appear in a break register with class, age and owner.
- Fees, taxes and (for at least one payment) FX are posted; the day's control report shows gross volume, fees, net settlement and the rounding residue account.
- Close of day produces a one-page control report; a non-empty suspense account blocks sign-off and is listed with reasons.
- A restated correction to a closed period is possible and leaves an audit trail; no closed-period entry is edited.

**Stretch goals.** Add a second PSP and smart routing with a measured failover. Add a `camt.053` ingestion path so reconciliation runs against a real statement format.

**What it proves to an employer.** You can connect a real rail to a correct ledger and prove at the end of the day that nothing is missing. This is the core job.

### P3 · Payments platform for a marketplace (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** Marketplaces are the hardest common case: the platform collects from buyers, owes sellers, charges commission, handles refunds that cross both sides, and must keep its own money separate from customer money. Indian aggregators do this under RBI's escrow/nodal rules and T+1 settlement expectations; the design is public in the Payment Aggregator guidelines and in PSP documentation.

**Scenario (illustrative).** A services marketplace with 500 sellers, buyers paying by card and UPI, platform commission, GST on commission, instant and batch payouts, a rolling reserve for new sellers, refunds, chargebacks and one cross-currency seller.

**What to build.**

1. The ledger from P1, extended with a full chart of accounts separating buyer liability, seller payable, platform revenue, tax payable, escrow asset, scheme receivable, suspense and rounding-residue accounts.
2. Payment ingress for card and UPI, with mandates for subscription sellers.
3. Split settlement, fee and tax computation, and a payout engine with beneficiary validation, retries, failure re-credit and a rolling reserve.
4. A three-way reconciliation and daily close with break management and ageing.
5. Operations: an SLO dashboard (authorisation rate by instrument, decline mix, latency per hop, settlement lag, break ageing, funds at risk), alerting, and runbooks.
6. A compliance and security pack: PCI scope diagram and justification, key-management design, access control and segregation of duties, data-retention note under the DPDP framework, and the control evidence mapping from [SEC305](../../../03_majors/cybersecurity_defense/year_3/SEC305_governance_risk_and_compliance/README.md).
7. A load test and an online ledger migration.

**Acceptance criteria**

- **Correctness:** a 30-day simulated run of at least 100,000 payments with refunds, chargebacks, failed payouts and one FX seller ends with every account reconciled, suspense empty, and control totals balancing; the test harness seeds randomness and is repeatable.
- **Idempotency:** a chaos mode that duplicates 5% of requests, replays 5% of webhooks and kills workers mid-saga produces no duplicate charge, no duplicate payout and no unbalanced transaction.
- **Performance:** a stated throughput target (for example 500 payments per second posted) is met with p99 ledger-write latency under a stated budget, measured not estimated.
- **Money separation:** at any instant the system answers "how much of the escrow balance is seller money, platform revenue and tax payable", and the answer matches the ledger.
- **Payout safety:** no payout exceeds the seller's cleared balance minus reserve; a chargeback after payout produces a clawback or negative balance handled by a documented policy.
- **Reconciliation:** ten injected break classes are each detected automatically, classified, and closed with correct entries; the break register shows ageing and owner.
- **Operations:** the dashboard and alerts exist and are demonstrated by a simulated PSP outage, with routing failover measured; two runbooks are rehearsed.
- **Migration:** a schema change is applied online with control totals proving no balance moved.
- **Compliance:** scope and key-management designs are written, every control claim points to evidence, and every regulatory citation names the circular, its date and the clause.

**Stretch goals.** Add an operations assistant that can read the ledger and propose corrective entries but cannot post them, with an approval gate, an amount limit, a full audit trail and injection tests using merchant-supplied text fields. Publish the repository (sandbox keys removed) with the architecture and reconciliation design as the README.

**What it proves to an employer.** You can build and operate the money layer of a platform, keep the books provably correct under failure, and explain it to a security reviewer and an auditor. Together with P3 from [OV10B](../OV10B_fraud_detection_and_risk_systems/projects.md) it is a complete fintech portfolio.

## Feeds into

- [OV10B Fraud Detection and Risk Systems](../OV10B_fraud_detection_and_risk_systems/README.md): the payment events, ledger and dispute flows built here are the data and the control points that OV10B's risk decisioning plugs into. OV10B's P3 runs against this platform.
- [BE401 Payments-Grade Systems](../../../03_majors/backend_engineering/year_4/BE401_payments_grade_systems_transactions_idempotency/README.md): the co-requisite's patterns are exercised at full scale here; bring your P2 back as a case study.
- [BE501 Frontier Seminar: Durable Execution, Serverless and Edge Backends](../../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md): the payout saga and stuck-payment sweeper are durable-execution problems worth a seminar paper.
- [DEN303 Streaming Systems](../../../03_majors/data_engineering/year_3/DEN303_streaming_systems_kafka_and_flink/README.md) and [DEN501](../../../03_majors/data_engineering/year_5/DEN501_frontier_seminar_real_time_ai_data_systems/README.md): reconciliation at scale and streaming settlement are natural extensions.
- [THS501 Thesis or Capstone I](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md): ledger verification, automated break classification, and formal models of payment state machines are thesis-sized questions.

_Last reviewed: 2026-10_
