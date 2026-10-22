# OV10 · FinTech Systems Engineering

| Composed of | Overlap courses | When | Typical entry majors | Market pages |
|---|---|---|---|---|
| [BE401](../../03_majors/backend_engineering/year_4/BE401_payments_grade_systems_transactions_idempotency/README.md) · [SEC305](../../03_majors/cybersecurity_defense/year_3/SEC305_governance_risk_and_compliance/README.md) · [DEN303](../../03_majors/data_engineering/year_3/DEN303_streaming_systems_kafka_and_flink/README.md) | [OV10A](OV10A_payment_systems_engineering_upi_cards/README.md) · [OV10B](OV10B_fraud_detection_and_risk_systems/README.md) | Year 4 (semesters 7–8) | Backend Engineering, Cybersecurity Defense, Data Engineering, Software Engineering | [BE](../../06_career_and_market_readiness/01_market_map/roles/BE_backend_engineering.md) · [SEC](../../06_career_and_market_readiness/01_market_map/roles/SEC_cybersecurity_defense.md) · [DEN](../../06_career_and_market_readiness/01_market_map/roles/DEN_data_engineering.md) |

## The job this overlap maps to

A **fintech systems engineer** is responsible for other people's money while it is in motion. The job has two halves, and this overlap is built around exactly those two halves.

The first is **correctness**: a payment either happened once or did not happen, and at the end of the day the books must balance against every counterparty — the card network, the bank, the aggregator, the merchant, the tax authority. That means a double-entry ledger whose balances can be rebuilt from entries alone, state machines for the card and UPI lifecycles in which every transition is idempotent, exactly-once *effects* on top of at-least-once delivery, and a reconciliation pipeline that finds breaks before an auditor does.

The second is **risk**: in tens of milliseconds, on incomplete data, deciding whether this particular movement of money should be allowed. A wrong "no" loses a good customer; a wrong "yes" loses money and may breach a regulation. That means streaming features computed on event time without leakage, a governed rules engine, models trained under extreme class imbalance and delayed labels, graph signals for mule and collusion networks, manual-review queues with appeal paths, and AML and sanctions controls that an examiner can inspect.

Common titles: Payments Engineer, Payment Platform Engineer, Backend Engineer (Payments / Ledger), Risk Platform Engineer, Fraud Detection Engineer, Financial Crime Engineer, Decision Platform Engineer. In Indian banks, aggregators and fintechs these sit inside payments, risk or financial-crime organisations; in global platforms they are usually one "money" group.

## Why this overlap exists

The job sits between three fields, and each one alone leaves a gap that costs money or a licence:

- A **backend engineer** can build a reliable service but has usually never had to prove that a system did not create or destroy value, and has never read a scheme specification or a regulator's direction.
- A **governance, risk and compliance specialist** knows what the regulator asks for but cannot build a decision engine, a key-management design or an audit trail that generates its own evidence.
- A **data engineer** can build a streaming pipeline but may not know that a feature computed with a late-arriving event is a leak that silently inflates every model metric, nor that a risk decision on the critical path of a payment is held to the payment service's reliability standard.

The public record makes the shape of the work unusually concrete, because in payments almost everything is documented. NPCI publishes UPI circulars, procedural guidelines and monthly product statistics. The Reserve Bank of India publishes the Payment Aggregator and Payment Gateway guidelines, the *Master Direction on Digital Payment Security Controls* (February 2021), the KYC Master Direction and the card-on-file tokenisation circulars that every Indian checkout is built around. EMVCo publishes the 3-D Secure specifications; the PCI Security Standards Council publishes PCI DSS v4.0.1 and its audit requirements; Swift documents the ISO 20022 migration, with MT coexistence for cross-border payments ending in November 2025. On the risk side the duties are equally dated and specific: the UK Payment Systems Regulator's authorised push payment reimbursement requirement took effect on 7 October 2024; the EU AI Act (Regulation (EU) 2024/1689) classifies creditworthiness assessment as high-risk in Annex III; the US Federal Reserve's SR 11-7 has defined model risk management expectations since 2011; FATF's recommendations set the AML baseline most national regimes implement.

**Analysis.** Teams in this area are small relative to the money they move, so the premium is not on volume of code but on engineers who can read a specification, hold an invariant in their head, and produce evidence an examiner accepts. The two questions asked in nearly every payments interview — "how do you make this idempotent?" and "how do you know the books are right?" — are the whole overlap in two sentences.

## Before you start

Catalog prerequisites for both overlap courses ([catalog.json](../../catalog.json)): **[BE304](../../03_majors/backend_engineering/year_3/BE304_asynchronous_systems_queues_streams_and_event/README.md)** Asynchronous Systems, **[SEC305](../../03_majors/cybersecurity_defense/year_3/SEC305_governance_risk_and_compliance/README.md)** Governance, Risk and Compliance, and **[DEN303](../../03_majors/data_engineering/year_3/DEN303_streaming_systems_kafka_and_flink/README.md)** Streaming Systems. **[BE401](../../03_majors/backend_engineering/year_4/BE401_payments_grade_systems_transactions_idempotency/README.md)** Payments-Grade Systems is a **corequisite for both**: take it in semester 7.

If you come from backend engineering, take SEC305 and DEN303 as electives in Year 3 — compliance vocabulary and stream semantics are not things you can pick up during an engagement. If you come from a security or data major, take [BE303](../../03_majors/backend_engineering/year_3/BE303_data_modeling_and_storage_for_backends_postgres/README.md) and BE304 as electives: you cannot design a ledger without transactions, isolation levels and migrations. [PRO301](../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/README.md) in Year 3 supplies the contract and data-protection literacy both courses assume, and [BE305](../../03_majors/backend_engineering/year_3/BE305_authentication_authorization_and_backend/README.md) is strongly recommended before OV10A Chapter 9 (keys, scope and PCI DSS).

## How to sequence the courses

| Semester | From your major | Composing and recommended courses | Overlap course |
|---|---|---|---|
| 5 (Y3) | Major core | **BE304**; **SEC305** and **DEN303** (take whichever sit outside your major as electives) | — |
| 6 (Y3) | Major core | BE303 and BE305 recommended; [DEN304 Orchestration and Pipelines](../../03_majors/data_engineering/year_3/DEN304_orchestration_and_pipelines_airflow_and_dagster/README.md) if you will own reconciliation jobs | — |
| 7 (Y4) | Major advanced | **BE401** (corequisite) | **OV10A** Payment Systems Engineering: UPI, Cards and Ledgers |
| 8 (Y4) | Major advanced | BE401 continues; [MLE302 Machine Learning System Design](../../03_majors/machine_learning_engineering/year_3/MLE302_machine_learning_system_design/README.md) or [DSC302 Applied Machine Learning](../../03_majors/data_science/year_3/DSC302_applied_machine_learning_for_data_scientists/README.md) recommended for the modelling chapters | **OV10B** Fraud Detection and Risk Systems |
| 9–10 (Y5) | Thesis or capstone | — | The capstone below, as a [THS501](../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md)/[THS502](../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md) topic, or inside [IND401](../../05_shared_years_3_to_5/IND401_industry_co_op_studio/README.md) |

How the pieces divide the work, so nothing is taught twice:

- **BE401** teaches the primitives at service level: transactions, idempotency keys, outbox and saga patterns, reconciliation as a technique.
- **SEC305** teaches control frameworks, risk registers, audit evidence and how a regulator reads a system.
- **DEN303** teaches event time, windows, watermarks and exactly-once processing in a stream engine.
- **OV10A** connects all three to the real rails: a double-entry ledger, the card and UPI lifecycles, ISO 8583 and ISO 20022 messages, settlement and reconciliation over scheme and bank files, payouts, fees, FX, PCI DSS scope reduction, and operating money in flight.
- **OV10B** decides which movements are allowed: real-time decisioning under a latency budget, leak-free streaming features, governed rules, models under imbalance and label delay, graph signals, review queues and appeals, AML and sanctions as engineering, and model governance an examiner can audit.

**Take A before B.** OV10B assumes OV10A's ledger, payment lifecycle and dispute flows exist and does not re-teach them.

## The two overlap courses

| Course | Semester | What you can do at the end |
|---|---|---|
| [OV10A · Payment Systems Engineering: UPI, Cards and Ledgers](OV10A_payment_systems_engineering_upi_cards/README.md) | 7 | Model money as a double-entry ledger whose balances rebuild from entries alone; design idempotent card and UPI lifecycle state machines; parse and generate ISO 8583 and ISO 20022; build a UPI-style collect-and-pay integration against a sandbox with mandates, webhooks and deemed-approved handling; reduce PCI DSS scope with tokenisation and hosted fields; run settlement and reconciliation that closes a day's books with an auditable trail; operate payments with SLOs, decline monitoring and stuck-payment sweepers ([labs and projects](OV10A_payment_systems_engineering_upi_cards/projects.md)) |
| [OV10B · Fraud Detection and Risk Systems](OV10B_fraud_detection_and_risk_systems/README.md) | 8 | Map the fraud and financial-crime landscape for a product and name the control for each threat; build a real-time decisioning service with a stated latency budget and safe degradation; compute streaming features with provable absence of leakage; govern rules with versioning, shadow mode and expiry; train and evaluate models under extreme imbalance and label delay with a cost-based loss; detect mule networks with graph features; operate thresholds, step-up authentication, review queues and appeals; run AML and sanctions screening and the audit pack a regulator asks for ([labs and projects](OV10B_fraud_detection_and_risk_systems/projects.md)) |

## Capstone: a payment platform whose books balance and whose risk decisions you can defend

**Brief.** Build a small but complete money platform for an *illustrative* Indian merchant-services company: a ledger, a card and a UPI-style payment path against provider sandboxes only, a settlement and reconciliation pipeline, a real-time risk decision service in front of both, a review and appeal workflow, and the evidence pack an examiner would ask for. No real card data, no real customer data, no production rails: sandbox credentials and synthetic or published datasets only.

**Acceptance criteria (all measurable).**

1. **Ledger integrity.** Every balance in the system is reconstructable from immutable entries alone; a property test over at least 10,000 generated transactions shows no transaction that leaves the ledger unbalanced and no entry mutated after write. Minor units and currencies are handled without floating point.
2. **Idempotency, proved.** For every money-moving endpoint, a test harness replays each request duplicated and concurrently (at least 1,000 racing pairs) and shows exactly one effect, with the same response returned to the duplicate. Crash-injection at ten points of the lifecycle leaves no payment in an unrecoverable state.
3. **Lifecycles.** Card (authorise, capture, void, refund, chargeback, representment) and UPI-style (collect, pay, mandate, dispute) state machines are implemented as explicit transitions, with illegal transitions rejected and tested, and timeouts and deemed-approved handling covered.
4. **Messages.** A parser and generator for a documented subset of ISO 8583 and of ISO 20022 (`pain.001` and `pacs.008`), with a round-trip test and a written note on what each field commits the sender to.
5. **Reconciliation.** A day's processor report and bank statement are reconciled automatically. With twenty injected breaks of at least five kinds (missing, duplicate, amount mismatch, timing, fee difference), the pipeline finds 100% of them, classifies each, and produces the correcting entries plus an auditable close-of-day report.
6. **Risk decisions.** The decision service meets a declared p99 latency budget (state it, measure it, defend it) and degrades safely when a feature store or model is slow or down. Feature values are reproducible by replay at decision time; a leakage test reconstructs the exact feature vector available then, and no feature fails it.
7. **Measured risk performance.** On a labelled dataset (for example the published credit-card fraud handbook data or a documented synthetic generator), report recall at a fixed false-positive rate, precision at your chosen operating point, PR-AUC and calibration, each with intervals, plus the cost-matrix reasoning behind the threshold and the estimated harm to legitimate customers.
8. **Rules governance.** At least ten rules with owners, versions, shadow-mode results, backtests and expiry dates; a demonstration that a new rule ran in shadow before it affected a decision, and a kill switch that disables it within one minute.
9. **Financial-crime controls.** Sanctions screening with fuzzy matching and a measured false-match rate on a published test list, at least three transaction-monitoring scenarios, and a case workflow from alert to escalation with timestamps.
10. **Governance and evidence.** Model documentation in the spirit of SR 11-7 (purpose, data, limitations, monitoring, challenger), drift monitoring, a fairness test across at least two dimensions, per-decision explanations a reviewer can read, and five examiner questions answered from generated artefacts in under 30 minutes.
11. **Customer fairness.** A working appeal path with a recorded outcome, a declined-decision explanation written for a customer, and a measured false-positive cost expressed in customers affected per day.
12. **Operations.** SLOs for the payment and decision paths, dashboards for decline rates and stuck payments, a sweeper for payments stuck over a threshold, and two drills: one "money stuck in flight" incident and one fraud campaign, each with a timeline and a written review.

**What it proves.** You can be trusted with money: the books balance and you can prove it, the decisions are fast, governed and explainable, and the evidence exists before anyone asks for it.

## Roles it leads to

| Role | What people in it do | Typical first step after this overlap |
|---|---|---|
| Payments / ledger engineer | Build and operate the ledger, payment lifecycle, rails integrations and reconciliation | Backend role in a payments, aggregator or banking-technology team; OV10A P3 is the portfolio piece |
| Payment platform engineer | Own the shared money platform other product teams build on: idempotency, settlement, fees, payouts | Mid-level backend role in a platform group, usually after BE401 and OV10A |
| Fraud detection / risk platform engineer | Decisioning services, streaming features, rules engines, model deployment and monitoring | OV10B P3 plus a backend or data major |
| Financial crime engineer (AML, KYC, sanctions) | Screening, monitoring scenarios, alert triage tooling, regulatory reporting pipelines | OV10B plus SEC305; strong route for students with a GRC interest |
| Decision scientist / fraud analytics | Model development under imbalance and delay, threshold economics, portfolio measurement | OV10B plus [DSC302](../../03_majors/data_science/year_3/DSC302_applied_machine_learning_for_data_scientists/README.md) or [MLE302](../../03_majors/machine_learning_engineering/year_3/MLE302_machine_learning_system_design/README.md) |
| Security and risk engineering in banks and fintechs | PCI DSS scope, key management, RBI security controls, audit evidence | OV10A Chapter 9 plus SEC305; see the [SEC major](../../03_majors/cybersecurity_defense/README.md) |
| Research or frontier work | Durable execution and exactly-once effects for money, graph methods for financial crime, real-time data systems | [BE501](../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md), [DEN501](../../03_majors/data_engineering/year_5/DEN501_frontier_seminar_real_time_ai_data_systems/README.md) and a thesis |

Interview loops for these roles combine a ledger or idempotency design question, a reconciliation scenario, a feature-leakage or threshold question, and a regulatory judgement question; see the [BE](../../06_career_and_market_readiness/01_market_map/roles/BE_backend_engineering.md) and [SEC](../../06_career_and_market_readiness/01_market_map/roles/SEC_cybersecurity_defense.md) market pages and practise full loops in [CAR401](../../05_shared_years_3_to_5/CAR401_career_lab_ii_interviews_system_design_and_ai/README.md).

## Sources

All checked October 2026.

- NPCI, UPI product statistics — https://www.npci.org.in/what-we-do/upi/product-statistics
- Reserve Bank of India, "Guidelines on Regulation of Payment Aggregators and Payment Gateways" (17 Mar 2020) and card-on-file tokenisation circulars (mandatory from 1 Oct 2022); RBI notifications index — https://www.rbi.org.in/Scripts/NotificationUser.aspx
- Reserve Bank of India, *Master Direction on Digital Payment Security Controls* (18 Feb 2021) and *Master Direction on Know Your Customer* (2016, as amended); Master Directions index — https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx
- PCI Security Standards Council, PCI DSS v4.0.1 (Jun 2024; future-dated requirements effective 31 Mar 2025) — https://www.pcisecuritystandards.org/document_library/
- EMVCo, 3-D Secure specifications — https://www.emvco.com/specifications/
- Swift, ISO 20022 for payments (end of MT coexistence for cross-border payments, November 2025) — https://www.swift.com/standards/iso-20022
- UK Payment Systems Regulator, authorised push payment fraud reimbursement requirement (effective 7 Oct 2024) — https://www.psr.org.uk/our-work/app-fraud/
- Regulation (EU) 2024/1689 (AI Act), Annex III high-risk classification — https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- Board of Governors of the Federal Reserve System, SR 11-7, *Guidance on Model Risk Management* (4 Apr 2011) — https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm
- FATF, *International Standards on Combating Money Laundering and the Financing of Terrorism and Proliferation* (2012, as amended) — https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Fatf-recommendations.html
- Le Borgne, Siblini, Lebichot and Bontempi, *Reproducible Machine Learning for Credit Card Fraud Detection — Practical Handbook*, Université Libre de Bruxelles — https://fraud-detection-handbook.github.io/fraud-detection-handbook/
- Ministry of Electronics and IT, Digital Personal Data Protection Act 2023 and DPDP Rules 2025 — https://www.meity.gov.in/data-protection-framework
- Course prerequisites, corequisites and paths: [`catalog.json`](../../catalog.json)

_Last reviewed: 2026-10_
