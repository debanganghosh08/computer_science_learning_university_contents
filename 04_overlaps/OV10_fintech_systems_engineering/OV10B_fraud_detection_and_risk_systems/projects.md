# OV10B · Labs and projects

All work uses public datasets, synthetic generators and your own sandbox. Never score, profile or block a real person's transactions outside a system you are authorised to operate. Never upload a real customer dataset to a third-party service. Fraud work touches people's access to their own money: every lab that produces a decision must also produce the reason code and the appeal path.

Every lab ships code, tests, and a write-up with measured numbers — latency where it is a service, and precision, recall at a fixed false-positive rate, calibration and per-segment results where it is a model. "It improved" is not a result; the number and the operating point are.

**Data for the course.** The IEEE-CIS Fraud Detection dataset and the ULB credit-card dataset cover the tabular modelling labs. The ULB group's free handbook, *Reproducible Machine Learning for Credit Card Fraud Detection*, provides a transaction simulator that you extend into the event stream used in Labs 3, 6, 10 and 11. Graph labs use a synthetic mule-network generator you write in Lab 6 against a documented ground truth, so precision and recall are measurable.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Taxonomy, liability and honest metrics | Build the fraud-type → loser → signal → control table; assign liability for six scenarios; compute fraud rate by volume and value, basis points, chargeback ratio, prevented loss and false-positive cost on the sample portfolio | Taxonomy table, liability analysis, metric sheet with definitions, decision-rights policy (what a blocked customer is told and how they appeal) | 4 h |
| 2 · Decision service and latency budget | A decisioning service with a 50 ms p99 budget: feature retrieval, scoring, policy, decision log; timeouts, per-decision-point fail-open/fail-closed, degraded mode | Service, load-test results (p50/p99 under load), degradation design with the risk accepted at each decision point, action matrix | 5 h |
| 3 · Streaming features | 20 velocity and aggregation features in Flink over the simulated stream, keyed on card, account, device, IP and beneficiary; event-time windows with watermarks; out-of-order replay | Feature jobs, event-time tests, a table of how each feature changes under out-of-order delivery | 7 h |
| 4 · Leakage and parity | Introduce a leaking feature deliberately; show offline lift then collapse under point-in-time replay; serve all features online and offline from one definition and prove parity | Leakage write-up with both numbers, as-of join implementation, parity report on 10,000 rows (max absolute difference must be zero) | 5 h |
| 5 · Rules engine | Versioned rules with owners, tests, expiry and shadow mode; a decision log that can explain any past decision; backtest a candidate set; audit a provided legacy rule set | Engine, backtest report (prevented loss, decline volume, stated assumptions), legacy audit with retire/fix/keep and reasons for every rule | 6 h |
| 6 · Graphs and rings | Entity resolution into a graph; five graph features; community detection; a synthetic mule-network generator with ground truth; serve a two-hop beneficiary feature inside the latency budget | Generator, detection results (precision and recall against ground truth), lift from graph features at equal alert volume, serving latency measurement | 6 h |
| 7 · Models, calibration, thresholds | Three imbalance strategies compared after recalibration; gradient-boosted model versus the Lab 5 rules at equal alert volume; threshold chosen from a cost matrix; per-segment report | Notebooks and training code, PR curves, calibration plot, cost curve with the chosen operating point, worst-segment analysis | 7 h |
| 8 · Label maturity | Label pipeline with maturity windows; show a model looking better than it is when evaluated too early; design the holdout that keeps labels honest and cost it | Pipeline, two evaluations of the same model (immature versus matured labels), holdout design with its expected loss | 4 h |
| 9 · Case tool, queues and appeals | Case model with reason codes, evidence and timeline; four-eyes on high-value cases; alert budget and prioritisation by expected loss; a false-positive drill with a classmate as the customer | Case tool, queue sizing calculation, appeal journey with measured resolution time, representment pack for two disputes | 5 h |
| 10 · Screening and transaction monitoring | Name screening with fuzzy matching and transliteration, measured against a labelled list; one monitoring scenario tuned with above- and below-the-line testing | Screening results (precision and recall), scenario tuning document, note on which signals may and may not be shared between fraud and AML teams | 5 h |
| 11 · Governance and monitoring | Model card, validation plan, challenger model; drift and null-rate monitoring with an injected broken feature; reason codes for 100 declines; disparate-impact test | Model card, monitoring alerts with the injection evidence, reason-code sample judged by a classmate, fairness test and mitigation decision, audit pack index | 6 h |
| 12 · Adversarial drills and AI evaluation | Detect a simulated probing campaign and report detection delay; evaluate an AI case-summary tool on 20 cases for invented facts and omissions; design the fraud assistant's permissions | Detection-delay measurement, summary scoring sheet, permission and audit model with injection test results using customer-supplied text fields | 5 h |

## Projects

### P1 · Real-time decisioning service with honest features (L1, ~6 hours)

**Real-world inspiration.** Every instant-payment system puts a risk decision on the critical path: the money leaves in seconds, so the control must run before it does. The engineering constraint — tens of milliseconds, with graceful behaviour when a dependency is slow — is the same whether the rail is UPI, Pix or FedNow.

**What to build.** A decisioning service that takes a payment event, retrieves streaming features, applies rules and a scored model, and returns a decision with reason codes and a decision log entry.

**Acceptance criteria**

- p99 end-to-end latency under 50 ms at a stated request rate, measured under load, with the breakdown per stage reported.
- All features come from one definition used for both online serving and offline training; a parity test over at least 10,000 rows shows zero difference.
- Point-in-time correctness is proven: for 100 randomly chosen historical decisions, replaying history reproduces exactly the feature values the service used.
- Out-of-order events are handled by event-time windows with watermarks; the test shows which features change under a 30-second delay and by how much.
- Every decision returns a reason code and is written to a decision log that can explain any past decision, including the rule and model versions used.
- Degraded mode is implemented and tested: feature-store timeout, model-server failure and third-party signal timeout each have a defined behaviour, and the risk accepted is written down.

**Stretch goals.** Add a second model served as a shadow and compare decisions without affecting customers. Add a cache with a measured staleness budget and show its effect on p99 and on decision quality.

**What it proves to an employer.** You can put a model on the critical path of money without breaking latency, correctness or explainability.

### P2 · Fraud detection system with measured trade-offs (L2, ~15 hours)

**Real-world inspiration.** The ULB group's published work with a European card processor describes the real setting: a few basis points of fraud, labels arriving weeks later, an alert budget set by how many analysts exist, and drift that makes last quarter's model stale. The IEEE-CIS competition data gives you a public approximation of the same problem.

**What to build.** A complete detection system over the simulated stream: rules, a model, graph features, thresholds chosen from a cost function, an alert queue, and the evaluation harness that makes every claim checkable.

**Acceptance criteria**

- The rule set and the model are both evaluated at equal alert volume; the report states precision, recall at a fixed false-positive rate, PR-AUC and calibration error for each, with confidence intervals.
- A cost matrix (fraud loss, false-positive cost including the customer-harm term you defined in Lab 1) drives the threshold; the cost curve and the chosen point are shown, and a one-line business justification is given.
- Graph features add measurable lift at equal alert volume, or the report explains why they do not on this data.
- Label maturity is respected: no headline number is computed on labels younger than the stated window; the immature-label version of the same number is shown alongside, as a caution.
- Per-segment results are reported for at least four segments; the worst segment is explained and either mitigated or accepted in writing.
- The alert queue is sized to a stated analyst capacity; a sampling plan estimates what the system misses below the threshold, with the estimate's uncertainty.
- A holdout slice is defined and its cost estimated, with the argument for keeping it.
- An injected concept drift (a changed attack pattern in the last two weeks of the stream) is detected by monitoring within a stated number of days.

**Stretch goals.** Add a sequence model over per-account transaction history and compare it to the tabular model at equal latency. Add an alert-clustering step and measure analyst time saved on 100 alerts.

**What it proves to an employer.** You can build a fraud system and defend every number in it, including the ones that are inconvenient.

### P3 · Risk platform for the OV10A payments platform (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** The regulatory frame is public and specific: the UK PSR's reimbursement requirement (7 October 2024) made scam interruption a board-level priority; the EU AI Act places high-risk credit decisions under documentation and human-oversight duties; RBI's digital-payment security and KYC Master Directions are what Indian systems are examined against; SR 11-7 is the canonical model-risk-management standard that validation teams work from. Running a real risk platform means satisfying all of this while still approving good payments.

**Scenario (illustrative).** The marketplace payments platform you built in [OV10A P3](../OV10A_payment_systems_engineering_upi_cards/projects.md) now has 500 sellers, buyers paying by card and UPI, instant payouts, and three live problems: card testing against the checkout endpoint, a mule ring collecting scam proceeds through new seller accounts, and refund abuse by a small set of buyers.

**What to build.**

1. A risk platform integrated at every decision point of the OV10A platform: signup, login, payment authorisation, beneficiary addition, payout and refund, with the action matrix (allow, step up, hold, limit, delay, deny) wired to real flows.
2. Streaming feature pipeline and feature store, serving online and training offline from one definition.
3. Rules engine plus model plus graph scoring, with shadow mode and versioned deployment.
4. Scam interruption at the moment of payment for high-risk beneficiary and behaviour patterns, with measured abandonment cost.
5. AML and sanctions controls: onboarding risk decision, name screening, one tuned transaction-monitoring scenario, and a case escalation path with tipping-off rules respected.
6. Case management with reason codes, four-eyes review, an appeals workflow with a service level, and a quality-assurance sample of analyst decisions.
7. Governance: model cards, validation plan, challenger model, drift and data-quality monitoring, disparate-impact testing, override logging and an audit pack.
8. The attack response: detect each of the three live problems, ship a scoped control, and report the exposed volume and the false-positive cost of each control.

**Acceptance criteria**

- **Latency and reliability:** p99 under the stated budget at every decision point; a dependency failure drill shows defined degraded behaviour and no unhandled decline storm.
- **Effectiveness:** over a 30-day simulated run, the three attack campaigns are each detected, with detection delay, prevented loss and false positives reported per campaign; the card-testing campaign is stopped without raising the overall decline rate by more than a stated amount.
- **Honesty:** every headline number has a stated operating point, a confidence interval, and a label-maturity note; a holdout exists and its cost is reported.
- **Customer harm:** false positives are counted, sampled and reviewed; the appeals drill shows median resolution within the stated service level; at least one control is loosened as a result and the trade-off is documented.
- **Explainability:** any decision in the last 90 days can be explained from the decision log with the rule and model versions, feature values and reason codes; 20 explanations are judged useful by a classmate playing the customer.
- **Financial crime:** screening precision and recall are measured against a labelled list; the monitoring scenario's tuning has above- and below-the-line evidence; the escalation path is rehearsed once.
- **Governance:** the audit pack contains inventory, lineage, change log, approvals, backtests, monitoring evidence and override records; a classmate playing an examiner finds no missing artefact from the checklist.
- **Fairness:** a disparate-impact test is run on the attributes available, proxies are identified, and the mitigation decision (including "accepted, with reason") is written down.
- **AI in the loop:** the fraud assistant can propose rules and summarise cases but cannot deploy or decline; its actions are audited; injection tests using seller names and payment notes are documented with results.

**Stretch goals.** Add a consortium-style shared signal between two classmates' platforms, with a written note on what the law would and would not allow. Run a red-team exercise where a classmate probes your thresholds and report what they learned about your system.

**What it proves to an employer.** You can own the risk layer of a payments business end to end — real-time engineering, modelling under delay and imbalance, financial-crime controls, governance, and the customer consequences of all of it. With [OV10A P3](../OV10A_payment_systems_engineering_upi_cards/projects.md) this is a two-project portfolio that covers most of what a fintech interview loop asks.

## Feeds into

- [OV10A Payment Systems Engineering](../OV10A_payment_systems_engineering_upi_cards/README.md): P3 runs against the OV10A platform; the two projects are designed to be presented together.
- [BE501 Frontier Seminar: Durable Execution, Serverless and Edge Backends](../../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md): the appeal and case workflows are long-running, human-in-the-loop processes worth modelling properly.
- [SEC501 Frontier Seminar: Threat Intelligence and Security Research](../../../03_majors/cybersecurity_defense/year_5/SEC501_frontier_seminar_threat_intelligence/README.md): probing detection, mule-network analysis and scam-campaign tracking are intelligence problems.
- [DEN501 Frontier Seminar: Real-Time AI Data Systems and Query Engine Internals](../../../03_majors/data_engineering/year_5/DEN501_frontier_seminar_real_time_ai_data_systems/README.md): point-in-time correctness and low-latency feature serving at scale are open systems problems.
- [THS501 Thesis or Capstone I](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) and [THS502](../../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md): evaluation under delayed and biased labels, graph-based mule detection, and measuring customer harm from risk controls are all thesis-sized questions.

_Last reviewed: 2026-10_
