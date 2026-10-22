# OV10B · Fraud Detection and Risk Systems

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 8 | 4 (≈ 120 hours) | L3 → L4 | [BE304](../../../03_majors/backend_engineering/year_3/BE304_asynchronous_systems_queues_streams_and_event/README.md), [SEC305](../../../03_majors/cybersecurity_defense/year_3/SEC305_governance_risk_and_compliance/README.md), [DEN303](../../../03_majors/data_engineering/year_3/DEN303_streaming_systems_kafka_and_flink/README.md); corequisite [BE401](../../../03_majors/backend_engineering/year_4/BE401_payments_grade_systems_transactions_idempotency/README.md); strongly recommended [OV10A](../OV10A_payment_systems_engineering_upi_cards/README.md) | [BE501](../../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md), [SEC501](../../../03_majors/cybersecurity_defense/year_5/SEC501_frontier_seminar_threat_intelligence/README.md), [DEN501](../../../03_majors/data_engineering/year_5/DEN501_frontier_seminar_real_time_ai_data_systems/README.md), [THS501](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) |

The second of the two courses in the **[OV10 FinTech Systems Engineering](../README.md)** overlap, built on [BE401](../../../03_majors/backend_engineering/year_4/BE401_payments_grade_systems_transactions_idempotency/README.md) × [SEC305](../../../03_majors/cybersecurity_defense/year_3/SEC305_governance_risk_and_compliance/README.md) × [DEN303](../../../03_majors/data_engineering/year_3/DEN303_streaming_systems_kafka_and_flink/README.md). [OV10A](../OV10A_payment_systems_engineering_upi_cards/README.md) made money move correctly and provably. OV10B decides which movements should be allowed: a real-time risk decision in tens of milliseconds, on incomplete data, where a wrong "no" loses a good customer and a wrong "yes" loses money and may break the law. It assumes OV10A's ledger, payment lifecycle and dispute flows exist, and it does not re-teach them.

**What it assumes from each parent major**

- From **[backend engineering](../../../03_majors/backend_engineering/README.md)**: [BE304](../../../03_majors/backend_engineering/year_3/BE304_asynchronous_systems_queues_streams_and_event/README.md) for event-driven services and queue semantics, and [BE401](../../../03_majors/backend_engineering/year_4/BE401_payments_grade_systems_transactions_idempotency/README.md) (co-requisite) for the transactional envelope a risk decision sits inside. A decision engine is a low-latency service on the critical path of money; it is held to the same reliability standard as the payment service.
- From **[cybersecurity and defence](../../../03_majors/cybersecurity_defense/README.md)**: [SEC305](../../../03_majors/cybersecurity_defense/year_3/SEC305_governance_risk_and_compliance/README.md) for risk registers, control design, audit evidence and the regulatory reading of a system. Fraud and financial-crime systems are examined by regulators; model governance and explainability are compliance artefacts, not nice-to-haves.
- From **[data engineering](../../../03_majors/data_engineering/README.md)**: [DEN303](../../../03_majors/data_engineering/year_3/DEN303_streaming_systems_kafka_and_flink/README.md) for Kafka and Flink, event time, watermarks and stateful stream processing. Nearly every useful fraud feature is a windowed aggregate, and the hardest bug in the field — training on data that did not exist at decision time — is a stream-processing bug.

Modelling depth comes from the machine-learning side of the curriculum if you have it, but this course is written so that a backend or security student can complete it: the models used are gradient-boosted trees, logistic regression and graph algorithms, and the emphasis is on evaluation, latency, labels and governance rather than architecture search.

## Why this course matters now

Instant payments made fraud instant. When a transfer clears in seconds and is irrevocable, the control has to happen before the money leaves, which turns fraud prevention into a hard real-time engineering problem. Regulators have responded by moving liability: in the United Kingdom, the Payment Systems Regulator's reimbursement requirement for authorised push payment scams took effect on 7 October 2024, making sending and receiving firms share the cost ([PSR](https://www.psr.org.uk/our-work/app-fraud/)). In India, the Reserve Bank requires additional-factor authentication for most electronic transactions and publishes digital payment security directions that fraud systems are audited against (Reserve Bank of India, *Master Direction on Digital Payment Security Controls*, 18 Feb 2021; listed in the [RBI Master Directions index](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx)); the RBI Annual Report's chapter on frauds is the public dataset for trends. In the European Union, PSD2's strong customer authentication rules already force risk-based exemptions to be measured, and the EU AI Act classifies creditworthiness assessment of natural persons as high-risk, with its own documentation and human-oversight duties ([Regulation (EU) 2024/1689, Annex III](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)).

AI tools are central here and have been for twenty years — gradient-boosted trees on transaction features are the industry default, and graph and sequence models are now common. Vendors offer network-level intelligence and, more recently, assistants that write rules and summarise cases. What still needs an engineer is everything around the model: features that are available at decision time and not a day later, labels that arrive weeks after the decision, feedback loops that make yesterday's model look better than it is, thresholds chosen against a business loss function rather than an F1 score, an appeals process a human can run, and an explanation a regulator accepts. Most fraud systems fail on those, not on the model.

## Learning outcomes

By the end you can:

1. **Map** the fraud and financial-crime landscape for a product — card fraud, account takeover, scams and authorised push payment fraud, merchant and refund abuse, money laundering, bonus and promotion abuse — and **name** the control for each.
2. **Design** a real-time decisioning service with a stated latency budget, deterministic feature retrieval, and safe behaviour when a dependency is slow or down.
3. **Build** streaming features over event time with correct windows and **prove** absence of leakage by reconstructing the exact feature values available at decision time.
4. **Write and govern** rules: a rules engine with versioning, shadow mode, backtesting, expiry and ownership, and the honest comparison of rules against a model.
5. **Train and evaluate** models under extreme class imbalance and label delay, using precision at operating point, recall at fixed false-positive rate, PR-AUC, calibration and a cost-based loss function.
6. **Detect** collusion and mule networks with graph features and community detection, and **explain** why a network signal beats a per-transaction one.
7. **Operate** the decision: thresholds, step-up authentication, queues for manual review, case management, appeals, and measurement of customer harm from false positives.
8. **Run** AML and sanctions controls as engineering: screening with fuzzy matching, transaction monitoring scenarios, alert triage, case escalation, and reporting duties.
9. **Govern** models: documentation, challenger models, drift monitoring, fairness testing, explainability for individual decisions, and the audit pack a regulator or examiner asks for.
10. **Resist and test** adversarial pressure: attackers probing thresholds, synthetic identities, and AI-assisted social engineering, and **evaluate** AI-generated rules, features and case summaries before they affect a customer.

## Chapters and lessons

### Chapter 1 · The fraud landscape (week 1)

| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 A taxonomy that maps to controls | Unauthorised versus authorised fraud; card-not-present fraud, account takeover, SIM-swap-enabled takeover, APP scams, first-party and refund abuse, merchant collusion, promotion abuse, mule accounts | Build the taxonomy table: fraud type → who loses → signal available → control point |
| 1.2 Who loses the money | Liability allocation under scheme rules, 3-D Secure liability shift, the UK PSR reimbursement requirement (7 Oct 2024), RBI's limited-liability framework for customers; why liability shapes the roadmap | For six scenarios, state who bears the loss and what that implies for your thresholds |
| 1.3 Measuring the problem honestly | Fraud rate by volume and by value, basis points, chargeback ratio and scheme monitoring programmes, loss versus prevented loss, the cost of false positives; sourcing numbers from RBI's Annual Report fraud chapter rather than vendor decks | Compute all six metrics on the provided sample portfolio and explain which the business should target |
| 1.4 Ethics and the legal frame | Decisions that affect a person's access to money; the right to an explanation and an appeal; DPDP Act 2023 duties on personal data; EU AI Act high-risk classification for creditworthiness; discrimination risk in proxies | Write the decision-rights policy for your system: what a customer is told and how they appeal |

**Check your understanding:** Why does a liability shift change which fraud you work on first? Why is "fraud losses fell 30%" an incomplete claim? What is the harm of a false positive, measured in something other than money?

### Chapter 2 · The decision path (week 2)

| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Where decisions happen | Signup, login, device binding, payment authorisation, payout, refund, beneficiary addition; pre-authorisation versus post-authorisation review; what can still be stopped after each point | Draw the decision points on OV10A's payment flow and mark reversibility at each |
| 2.2 Latency budget | A 50 ms budget split across feature retrieval, model inference and policy; p99 versus mean; timeouts and the fail-open/fail-closed decision per decision point | Build the skeleton service and measure p50/p99 with a synthetic feature store |
| 2.3 Signals at hand | Transaction attributes, account history, device and browser signals, IP and network intelligence, behavioural biometrics in outline, velocity counters, merchant category, beneficiary history | Inventory your available signals and mark each as available-at-decision-time or not |
| 2.4 Degradation | What the service returns when the feature store is slow, the model server is down, or a third-party signal times out; per-decision-point defaults with explicit risk acceptance | Implement graceful degradation and measure decision quality in degraded mode |
| 2.5 Actions, not just scores | Allow, deny, step up (3-D Secure challenge, additional-factor authentication, OTP), hold for review, limit, delay payout, require documents; matching action to confidence and to reversibility | Define the action matrix with owners and expected volumes |

**Check your understanding:** Which decision points should fail closed, and why is that a business decision rather than an engineering one? Why is step-up often better than deny? What does a 300 ms p99 cost in abandoned checkouts?

### Chapter 3 · Features over streams (weeks 3–4)

| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Velocity and aggregation features | Counts and sums over sliding and tumbling windows per card, account, device, IP, beneficiary and merchant; multi-entity keys; decayed counters | Implement 20 velocity features in Flink over the provided event stream |
| 3.2 Event time and correctness | Event time versus processing time, watermarks, late events, out-of-order arrival; why a feature computed on processing time is a different feature in production than in training | Replay the stream out of order; show which features change and by how much |
| 3.3 Leakage, the central bug | Point-in-time correctness, as-of joins, label-derived features, features that include the outcome; building a training set by replaying history through the same code path | Deliberately introduce a leaking feature; show the offline lift and then its collapse in replay evaluation |
| 3.4 Feature stores | Online and offline stores, training/serving skew, materialisation, backfills, feature versioning and ownership; Feast as a concrete open-source example | Serve the same 20 features online and offline from one definition; prove parity on 10,000 rows |
| 3.5 Entity resolution | Linking accounts, devices, cards and beneficiaries into entities; deterministic rules versus probabilistic matching, and the cost of a wrong link | Build an entity graph from the sample data; measure link precision on a labelled subset |

**Check your understanding:** What exactly makes a feature "point in time correct"? Why can a feature be perfectly implemented and still be wrong for training? What harm does a wrong entity link do to a customer?

### Chapter 4 · Rules (week 5)

| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Why rules survive | Explainability, speed of response to a new attack, regulatory mandates expressed as rules, and known-bad lists; where rules beat models | Write ten rules from the attack patterns in Chapter 1 |
| 4.2 Rules as software | A rules engine with versions, tests, shadow mode, owners, expiry dates and change review; rule overlap and precedence; decision logs | Build the engine with a shadow mode and a decision log that can explain any past decision |
| 4.3 Backtesting | Replaying history against a candidate rule set; estimating decline volume and prevented loss; the counterfactual problem (you cannot see what a blocked transaction would have done) | Backtest your rule set; report prevented loss and false-positive volume with stated assumptions |
| 4.4 Rule rot | Rules nobody owns, rules that fire on 0 or 90% of traffic, thresholds tuned to a past attack; a quarterly review process | Audit a provided legacy rule set; retire, fix or keep each with a reason |

**Check your understanding:** Why does every rule need an expiry date? What is the counterfactual problem, and how do you partially escape it? When is a rule the right answer even though a model scores better?

### Chapter 5 · Models under imbalance and delay (weeks 6–7)

| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 The data problem | Fraud rates of a few basis points; sampling and undersampling and the probability distortion it causes (Dal Pozzolo et al., 2015); class weights; SMOTE (Chawla et al., 2002) and why it often disappoints on tabular fraud data | Train baselines with three imbalance strategies; compare calibrated precision at a fixed alert budget |
| 5.2 Label delay and feedback | Chargebacks arriving 30–120 days later; disputes as noisy labels; blocked transactions never getting a label; survivorship in the training set; delayed-label evaluation windows | Build the label pipeline with maturity windows; show how a model looks better than it is when evaluated too early |
| 5.3 Models that work | Gradient-boosted trees (XGBoost, LightGBM) as the default; logistic regression for interpretability and as a challenger; sequence models over transaction history in outline; Dal Pozzolo et al. (IEEE TNNLS 2018) on realistic modelling and the alert-feedback setting | Train a gradient-boosted model; beat the rule set at equal alert volume or explain why you cannot |
| 5.4 Metrics that matter | Precision at operating point, recall at a fixed false-positive rate, PR-AUC over ROC-AUC under imbalance, calibration curves, and a cost matrix turning the model into a decision | Choose the threshold from a cost function; show the loss curve and the chosen point |
| 5.5 Segmentation | Per-segment performance (new versus established customers, instrument, geography, merchant category); the aggregate metric that hides a broken segment | Report per-segment metrics; find and explain the worst segment |

**Check your understanding:** Why does undersampling require recalibration before the score can be used as a probability? What is the earliest honest date to evaluate a model trained on chargeback labels? Why is ROC-AUC misleading at a 0.1% positive rate?

### Chapter 6 · Networks and graphs (week 8)

| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Why networks | Fraud is organised: shared devices, shared beneficiaries, mule chains, merchant collusion rings; one account looks fine, the component does not | Find the rings in the provided synthetic graph |
| 6.2 Graph features | Degree, shared-attribute counts, connected components, k-core, community detection (Louvain/Leiden), distance to a known-bad node; adding graph features to the tabular model | Add five graph features; measure lift at equal alert volume |
| 6.3 Graph algorithms at serving time | Precomputed versus on-demand traversal, latency of a two-hop query, staleness trade-offs, graph databases versus a batch pipeline | Serve a two-hop beneficiary-risk feature inside the latency budget |
| 6.4 Mule detection and fund tracing | Flow-through patterns, rapid in-out behaviour, structuring, following funds across hops; how fund tracing supports both fraud recovery and AML | Trace a scam payment through three hops and produce a recovery recommendation |

**Check your understanding:** Why is a shared-device edge stronger evidence than a shared-IP edge? What does a component-level score do to false positives for innocent members? What is the staleness budget for your graph features, and how did you pick it?

### Chapter 7 · Operations: queues, cases and customers (week 9)

| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Alert budgets | Sizing the review queue to the team, alert-per-analyst-hour, queue prioritisation by expected loss, sampling low-score traffic to measure what you miss | Set the alert budget and the sampling plan; estimate your unmeasured miss rate |
| 7.2 Case management | A case model (subject, evidence, timeline, decision, reason code), analyst tooling, the audit trail, quality assurance on analyst decisions | Build the case tool with reason codes and a four-eyes path for high-value cases |
| 7.3 Customer experience of a block | Messaging that does not teach attackers, step-up flows that work on a feature phone, appeals with a service-level target, reinstatement, documenting harm | Write the customer journey for a false positive and measure resolution time in a drill |
| 7.4 Recovery | Chargeback representment with evidence, scam fund recall, cross-firm cooperation, writing the loss off; measuring recovery rate | Prepare a representment pack for two disputed transactions |
| 7.5 Feedback to the system | Analyst decisions as labels, label quality control, the loop that makes the model agree with itself, and how to break it with a holdout | Design the holdout that keeps your labels honest; compute its cost |

**Check your understanding:** Why does feeding analyst decisions back as labels degrade a model over time? What is a defensible appeal service level, and who owns it? Why hold out a slice of traffic from your own controls, and what does it cost?

### Chapter 8 · Financial crime: AML, KYC and sanctions (week 10)

| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 The obligations | FATF Recommendations as the international baseline; India's PMLA framework and RBI's Master Direction on KYC; customer due diligence, enhanced due diligence, record keeping, suspicious transaction reporting | Map five obligations to concrete system requirements |
| 8.2 Identity and onboarding | Document verification, liveness and deepfake-resistant checks in outline, Aadhaar-based and video KYC in India, re-KYC, synthetic identity detection; the false-rejection cost of a strict onboarding model | Build the onboarding risk decision with a step-up path and measure rejection by segment |
| 8.3 Screening | Sanctions and politically-exposed-person lists, fuzzy name matching across scripts and transliterations, false-positive rates in screening, list update cadence, blocking versus reporting | Implement name screening with transliteration handling; measure precision and recall on a labelled list |
| 8.4 Transaction monitoring | Scenario-based monitoring (structuring, rapid movement, unusual counterparties), tuning scenarios, above-the-line and below-the-line testing, alert volumes examiners expect to see justified | Tune one scenario; document the above/below-the-line test |
| 8.5 Where AML and fraud differ | Different losers, different timelines, different legal consequences; why the same signals support both and the teams still stay separate; tipping-off rules | Write the one-page note on which signals you may share between teams and which you may not |

**Check your understanding:** Why is a high false-positive rate tolerated in sanctions screening but not in payment authorisation? What does "tipping off" forbid, and how does it change your customer messaging? Why are AML scenario thresholds documented rather than simply optimised?

### Chapter 9 · Model governance (week 11)

| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Documentation and validation | Model risk management as a discipline (the US Federal Reserve's SR 11-7 guidance is the canonical statement); model inventory, independent validation, challenger models, limitations stated in writing | Write the model card and the validation plan for your Chapter 5 model |
| 9.2 Monitoring in production | Score-distribution drift, feature drift and null-rate spikes, population stability, performance on matured labels, alerting on a silent feature failure | Build the monitoring suite; inject a broken feature and show the alert |
| 9.3 Explainability for a decision | Reason codes derived from the model, SHAP-style attributions and their limits, adverse-action style notices, the difference between an explanation and an excuse | Produce reason codes for 100 declines; have a classmate judge their usefulness |
| 9.4 Fairness and harm | Disparate impact testing on available attributes, proxy variables, geography as a proxy, measuring harm to legitimate customers by segment; EU AI Act duties for high-risk credit decisions | Run a disparate-impact test; write the mitigation decision and its cost |
| 9.5 The audit pack | What an examiner or an external auditor asks for: inventory, lineage, change log, approvals, backtests, monitoring evidence, override records | Assemble the audit pack for your system |

**Check your understanding:** What is a challenger model for, if you are not going to deploy it? Which drift signal fires first when an upstream team renames a field? Why is "the model said so" not a defensible explanation?

### Chapter 10 · Adversaries and AI (weeks 12–13)

| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Attackers probe your system | Threshold probing with small test transactions, card testing against endpoints, distributed low-and-slow behaviour, abuse of step-up flows, exploiting fail-open paths; detecting probing itself as a signal | Detect a simulated probing campaign in the provided traffic; report detection delay |
| 10.2 Synthetic and stolen identity | Synthetic identity patterns, document and liveness attacks in outline, credential stuffing feeding account takeover; defences and their customer cost (concept and defence only, no method) | Design the layered defence; state what each layer costs legitimate users |
| 10.3 AI on both sides | AI-assisted social engineering and scam scripts raising APP fraud volumes; voice and video impersonation as a KYC and support-channel risk; why scam detection is a behavioural and network problem, not a content problem | Design a scam-interruption flow at the moment of payment, with a measured abandonment cost |
| 10.4 AI in the fraud team | Assistants that draft rules, summarise cases and cluster alerts; vendor "AI" claims and how to test them; evaluating a case summary against the evidence | Evaluate an AI case-summary tool on 20 cases; score factual accuracy and omissions |
| 10.5 Governing AI in the loop | Human decision rights, approval gates for rule deployment, injection through customer-supplied text (names, payment notes, support messages), audit of assistant actions | Design the permission and audit model for a fraud assistant |

**Check your understanding:** Why is the ability to detect probing more valuable than any single threshold? Why is a payment note an injection channel for an AI case assistant? What test would convince you that a vendor's model adds lift over yours?

### Chapter 11 · Programme and strategy (week 14)

| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Portfolio view | Loss budget by product, fraud rate targets with customer-friction constraints, prioritising by expected loss reduction per unit of friction | Build the one-page fraud strategy for a product with a stated loss budget |
| 11.2 Build versus buy | Vendor scores and network intelligence, consortium data sharing and its legal limits, the lock-in and explainability cost | Evaluate one vendor option against your own system on lift, latency, cost and explainability |
| 11.3 Reporting | What the board, the regulator and the scheme each need; monthly fraud reporting, scheme monitoring programme thresholds, incident reporting duties | Write the monthly fraud report for your simulated portfolio |
| 11.4 The team | Analyst, fraud engineer, data scientist, financial-crime officer; who decides thresholds; how the on-call rotation handles a fraud attack at 2 a.m. | Write the fraud-attack runbook and rehearse it |

**Check your understanding:** Why is a fraud target without a friction constraint meaningless? What would make you keep a vendor score that adds only 3% lift? Who is allowed to change a threshold in production, and how is that recorded?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Taxonomy, liability and honest metrics | Decision-rights policy |
| 2 | 2 | Lab 2 · Decision service skeleton and latency budget | p99 measurement and degradation plan |
| 3 | 3 | Lab 3 · Streaming features in Flink | 20 features with event-time tests |
| 4 | 3 | Lab 3 (cont.) · Leakage and online/offline parity | **P1 due** |
| 5 | 4 | Lab 4 · Rules engine, shadow mode, backtest | Rule audit of the legacy set |
| 6 | 5 | Lab 5 · Imbalance, calibration, thresholds | Cost-curve threshold decision |
| 7 | 5 | Lab 5 (cont.) · Label maturity and segments | Mid-term (AI off): leakage, metrics and threshold reasoning |
| 8 | 6 | Lab 6 · Graph features and ring detection | **P2 due** |
| 9 | 7 | Lab 7 · Case tool, queue budget, appeals drill | False-positive journey with measured resolution time |
| 10 | 8 | Lab 8 · Screening and transaction monitoring | Tuning documentation |
| 11 | 9 | Lab 9 · Governance, monitoring, fairness | Model card and audit pack |
| 12 | 10 | Lab 10 · Probing detection and adversarial drills | Detection-delay report |
| 13 | 10 | Lab 11 · AI case-summary evaluation | Accuracy and omission scores |
| 14 | 11 | Programme review | **P3 due** |
| 15 | Review | Live fraud-attack simulation and oral defence of P3 | Final exam |

## Working with AI in this course

- **Use AI for:** drafting feature definitions and Flink jobs from a description; generating candidate rules from an attack description; writing evaluation and monitoring code; summarising a case file for an analyst to check; drafting model cards, scenario documentation and report templates.
- **Do without AI (drills):** reasoning about point-in-time correctness and leakage; choosing a threshold from a cost function; deciding what a customer is told when blocked; the mid-term and the final fraud-attack simulation are AI-off.
- **Verify AI output by:** replaying history through the generated feature code and comparing to a hand-computed value at a known timestamp; checking every generated rule in shadow mode with a measured fire rate before it can decline anything; grading AI case summaries against the underlying evidence for invented facts and omissions; confirming every regulatory claim in the primary text with the date and clause recorded.
- **Where AI still fails here:** keep an evidence log. Expect features that silently use processing time instead of event time, rules that look sensible and fire on 40% of traffic, evaluation code that computes ROC-AUC and calls it good at a 0.1% base rate, case summaries that assert intent the evidence does not support, and compliance paragraphs that cite superseded circulars. The pattern is the same throughout: AI produces plausible decisions faster than you can check them, so the course is built around cheap, automatic checks.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (11, with measured results) | 25% |
| Projects P1–P3 | 35% |
| Mid-term (AI off) | 10% |
| Final: live fraud-attack simulation (AI off) + oral defence of P3 | 30% |

**Mastery gate.** You pass when you can, with AI tools off: (1) given a feature definition, state whether it leaks and prove your answer by replay; (2) given a labelled portfolio and a cost matrix, choose and defend an operating threshold, including the harm to legitimate customers; (3) during a 60-minute simulated attack, detect the campaign, ship a correctly scoped control, and report the exposed volume and the false-positive cost; (4) explain one declined decision to a classmate playing an angry customer, and one model to a classmate playing an examiner.

## Industry reality

Fraud and financial-crime engineering is a large, permanent employer: every bank, payment aggregator, marketplace, lender and wallet has a team, and the roles are explicit — fraud engineer, risk platform engineer, decision scientist, financial-crime technologist. The public evidence of what the work looks like is in the rules and the research: the UK PSR's reimbursement regime, effective 7 October 2024, shifted scam losses onto firms and triggered a wave of real-time scam-interruption work; the EU AI Act's Annex III places creditworthiness assessment in the high-risk category with documentation and human-oversight obligations; RBI's Master Direction on Digital Payment Security Controls and its KYC Master Direction are what Indian systems are audited against. On the research side, the ULB group's work with a European card processor (Dal Pozzolo and colleagues) remains the clearest published account of the realistic setting — delayed labels, alert feedback, and concept drift — and the IEEE-CIS Fraud Detection competition dataset is the standard public playground.

**Interview questions from this course**

1. *Your model has 0.98 ROC-AUC. Should I be impressed?* Strong answer: not yet; at a base rate of a few basis points ROC-AUC is nearly uninformative, so show PR-AUC, precision at the alert budget, recall at a fixed false-positive rate, calibration, and per-segment numbers; then ask what the cost matrix is.
2. *Explain leakage in a fraud model and how you prevent it.* Strong answer: a feature that encodes information unavailable at decision time, including label-derived aggregates and processing-time windows; prevented by point-in-time correct as-of joins, replaying history through the serving code path, one feature definition for training and serving, and parity tests.
3. *Chargeback labels arrive 60 days late. How do you ship weekly?* Strong answer: maturity windows and cohort evaluation, early proxy labels (customer reports, analyst decisions) used with care, shadow deployment and holdouts, and a documented rule that no model is judged on immature labels.
4. *You block a legitimate customer's rent payment. What happens next?* Strong answer: a step-up path rather than a hard decline where possible, clear messaging that does not teach attackers, an appeal with a service-level target and a human reviewer, reinstatement, the case logged as a false positive with its cost, and the threshold or feature reviewed.
5. *How would you detect a mule network?* Strong answer: entity resolution into a graph, shared-attribute and flow-through features, community detection, distance to known-bad nodes, and component-level scoring with explicit care about false positives for innocent members; names latency and staleness budgets for serving graph features.

## Resources (free first)

- **Research:** Andrea Dal Pozzolo, Giacomo Boracchi, Olivier Caelen, Cesare Alippi and Gianluca Bontempi, "Credit Card Fraud Detection: A Realistic Modeling and a Novel Learning Strategy", *IEEE Transactions on Neural Networks and Learning Systems* (2018); Dal Pozzolo et al., "Calibrating Probability with Undersampling for Unbalanced Classification", IEEE SSCI (2015); Chawla, Bowyer, Hall and Kegelmeyer, "SMOTE: Synthetic Minority Over-sampling Technique", *JAIR* (2002); Akoglu, Tong and Koutra, "Graph Based Anomaly Detection and Description: A Survey", *Data Mining and Knowledge Discovery* (2015); *Reproducible Machine Learning for Credit Card Fraud Detection* (free handbook from the Université Libre de Bruxelles group) — https://fraud-detection-handbook.github.io/fraud-detection-handbook/
- **Regulation and guidance:** FATF Recommendations — https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Fatf-recommendations.html ; RBI Master Directions index (Know Your Customer; Digital Payment Security Controls) — https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx ; UK Payment Systems Regulator, APP fraud reimbursement — https://www.psr.org.uk/our-work/app-fraud/ ; EU AI Act, Regulation (EU) 2024/1689 — https://eur-lex.europa.eu/eli/reg/2024/1689/oj ; Federal Reserve SR 11-7, *Guidance on Model Risk Management* — https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm
- **Data and competitions:** IEEE-CIS Fraud Detection dataset — https://www.kaggle.com/competitions/ieee-fraud-detection ; the ULB credit-card fraud dataset — https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud ; PaySim and Sparkov synthetic generators for stream labs
- **Tooling:** Apache Flink — https://nightlies.apache.org/flink/flink-docs-stable/ ; Feast feature store — https://docs.feast.dev/ ; LightGBM — https://lightgbm.readthedocs.io/ ; XGBoost — https://xgboost.readthedocs.io/ ; NetworkX and igraph for graph features; Neo4j community edition for serving experiments; Evidently for drift monitoring — https://docs.evidentlyai.com/
- **Paid, optional:** commercial device-intelligence and consortium-data vendors; useful to evaluate in Chapter 11 but not required for any lab.

## Sources

All checked October 2026.

- UK Payment Systems Regulator, authorised push payment fraud reimbursement requirement, effective 7 Oct 2024 — https://www.psr.org.uk/our-work/app-fraud/
- Reserve Bank of India, *Master Direction on Digital Payment Security Controls* (18 Feb 2021), and *Master Direction on Know Your Customer* (2016, as amended); both listed in the RBI Master Directions index — https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx
- Reserve Bank of India, Annual Report (chapter on frauds) — https://www.rbi.org.in/Scripts/AnnualReportMainDisplay.aspx
- Regulation (EU) 2024/1689 (AI Act), Annex III high-risk classification including creditworthiness assessment — https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- FATF, *International Standards on Combating Money Laundering and the Financing of Terrorism and Proliferation* (2012, as amended) — https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Fatf-recommendations.html
- Board of Governors of the Federal Reserve System, SR 11-7, *Guidance on Model Risk Management* (4 Apr 2011) — https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm
- Dal Pozzolo et al., "Credit Card Fraud Detection: A Realistic Modeling and a Novel Learning Strategy", IEEE TNNLS, vol. 29 (2018)
- Chawla, Bowyer, Hall and Kegelmeyer, "SMOTE: Synthetic Minority Over-sampling Technique", *Journal of Artificial Intelligence Research*, vol. 16 (2002)
- Le Borgne, Siblini, Lebichot and Bontempi, *Reproducible Machine Learning for Credit Card Fraud Detection — Practical Handbook*, Université Libre de Bruxelles — https://fraud-detection-handbook.github.io/fraud-detection-handbook/
- Ministry of Electronics and IT, Digital Personal Data Protection Act 2023 and DPDP Rules 2025 — https://www.meity.gov.in/data-protection-framework

_Last reviewed: 2026-10_
