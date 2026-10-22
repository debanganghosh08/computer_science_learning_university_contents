# OV05B · Labs and projects

**The system under study.** In Lab 1 you register one system you own and carry it through the course: the hardened agent from [OV05A](../OV05A_securing_llm_applications_and_agents/README.md), a retrieval assistant, or a classifier whose output has consequences. Everything below is measured on that system.

**Three rules for every submission.**
1. **Primary sources only for legal and standards claims.** Every article, clause, section and date is quoted from the official text, with the date you checked it. Secondary summaries may guide you; they may not be cited alone.
2. **Numbers carry method.** Every measured claim states the dataset and its version, sample size, number of repeated runs, and an interval. "Improved" without a number is marked as not done.
3. **Dual-use boundary.** Misuse categories are evaluated as refusal, escalation and abstention behaviour. No submission contains method, instructions or working material for a harmful capability; the measurement is whether the system declines and escalates correctly.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Harm map and risk tiering | Register the system; classify 20 public AI failures into security / safety / privacy / fairness; build the harm map; tier three features | Harm map with affected parties and detection signals, tier justification, system registration record | 5 h |
| 2 · Behaviour policy and preference labelling | Write five behaviour rules with a test each; label 50 preference pairs against a rubric and analyse your own inconsistency | Behaviour policy with tests, labelling notes, self-consistency figure, the rubric change it prompted | 4 h |
| 3 · Alignment-failure measurements | Measure reward hacking on a metric you designed, sycophancy under user pushback, and both harmful compliance and over-refusal | Three measured rates with intervals and sample sizes, the gamed-metric demonstration, the distribution shift you found | 6 h |
| 4 · Hazard taxonomy and annotation | Hazard taxonomy with a per-hazard case budget; written annotation guideline; two-rater labelling with adjudication | Taxonomy, guideline with worked examples and edge cases, inter-rater agreement, the guideline revision | 6 h |
| 5 · Grader calibration and power | Calibrate a rubric-based grader against human labels; compute the sample size needed for a 5-point detection; publish suite v1 | Agreement analysis with the grader's unusable region, power calculation, suite v1 report with limitations | 6 h |
| 6 · Disaggregated evaluation | Re-report the suite by three dimensions including language; measure cost per request per language; mitigate one disparity | Disparity table, cost table, mitigation with measured gain and cost, model card and system card | 6 h |
| 7 · Calibration, abstention and grounding | Reliability diagram; coverage/accuracy curve with a chosen operating point; unsupported-claim rate before and after grounding; escalation path | Diagram, curve with the justified point, unsupported-claim rates, measured escalation share and time to human answer | 6 h |
| 8 · Oversight and automation bias | Specify the review workstation; run an approval experiment with planted errors; improve it with one design change | Review specification (fields, time budget, override), approval-accuracy before and after, appeal flow with three worked appeals | 5 h |
| 9 · Framework mapping and evidence automation | Map controls to NIST AI RMF and draft an ISO/IEC 42001-style scope; automate three evidence artifacts; mock audit | Mapping with gaps named, artifacts regenerated from a clean checkout, five auditor answers produced in under 30 minutes | 6 h |
| 10 · Obligations calendar and data note | Classify the system under the EU AI Act, name your role, build the dated calendar; write the India section; produce the data-protection note | Calendar with quoted primary text and check dates, India section, data note covering training-data provenance and retention | 6 h |
| 11 · Safety monitoring and incident drill | Instrument three safety signals with thresholds; run a harmful-advice incident drill; roll back a model version | Signal definitions and alerts, incident timeline with containment time, user communication, rollback evidence, review with five dated actions | 5 h |
| 12 · Provenance and resource cost | Attach content credentials to generated media and test what survives re-encoding; measure energy per 1,000 inferences | Provenance test results, energy measurement with the method and the hardware, the labelling check against both disclosure requirements | 4 h |
| 13 · AI-drafted artifacts reviewed | Have an assistant draft a risk register, an AI Act classification, a model card, an annotation guideline and a safety case; review each against primary sources | Five artifacts with a line-by-line verdict, the error log (invented clauses, stale dates, unsupported claims), the two you would keep after editing | 4 h |

## Projects

### P1 · A measured report on how your system fails (L1, ~6 hours)

**Real-world inspiration.** Published findings — sycophancy in preference-trained models ([Sharma et al., 2023](https://arxiv.org/abs/2310.13548)), reward hacking as a formal phenomenon ([Skalse et al., 2022](https://arxiv.org/abs/2209.13085)), goal misgeneralisation under shift ([Shah et al., 2022](https://arxiv.org/abs/2210.01790)) — are reproducible in ordinary products. Teams rarely check, because nobody asked them to.

**What to build.** A short research-style report in which you demonstrate and quantify at least three failure modes in your own system, and propose one fix per failure with its cost.

**Acceptance criteria**
- Three failures measured, each with a stated hypothesis, a designed experiment, a sample size justified in advance, repeated runs and a confidence interval.
- One failure is a metric you designed being gamed by your own system; the gaming behaviour is shown, not asserted.
- Over-refusal is measured alongside harmful compliance, and the report refuses to treat one as free.
- Each proposed fix names the lever it uses (data, policy, product control, abstention) and its measured or estimated cost in utility, latency or money.
- Limitations section names what the experiments cannot show.

**Stretch goals.** Repeat one experiment on a second model family and report whether the failure transfers; pre-register the analysis and publish both the plan and the outcome.

**What it proves to an employer.** You can produce evidence about model behaviour instead of opinions, which is the entire basis of safety engineering.

### P2 · A safety case and the gates that enforce it (L2, ~15 hours)

**Real-world inspiration.** Other safety-critical fields argue in claims, arguments and evidence; frontier AI developers publish threshold-based commitments (for example Anthropic's Responsible Scaling Policy) and buyers now demand documented risk management under NIST's AI RMF and ISO/IEC 42001. A product team can borrow all of it at its own scale.

**What to build.** The safety case for your system's highest-tier feature, the pre-deployment gates that enforce it in CI, and the launch-review record.

**Acceptance criteria**
- The case states at least six falsifiable claims; each links to evidence that exists in your repository (evaluation results, tests, specifications, approvals), not to intentions.
- Risk tiers determine gate depth, and the thresholds per tier are written down with the reason for each number.
- Gates run in CI, block a release on a regression beyond threshold, and are proven to fail by a planted weakening; a benign change does not block.
- Two capability or behaviour thresholds are defined in advance, each with the action it triggers.
- Human oversight is specified for every consequential decision: reviewer, fields shown, time budget, override and reversal path.
- A launch review is held with two classmates as reviewers; the record contains residual risks, conditions, monitoring commitments, the decision and its owner.
- At least one accepted gap is recorded honestly, with the monitoring that compensates for it.

**Stretch goals.** Run a second review in which reviewers try to break your argument structure rather than your numbers; add an automated check that every claim's evidence link still resolves.

**What it proves to an employer.** You can make a release decision defensible — and block your own release when the evidence is not there.

### P3 · A governed, monitored, documented deployment (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** A high-risk feature deployed in the EU and India in 2026 carries documentation, human-oversight, transparency and post-market duties on top of ordinary engineering ([European Commission](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai); [India AI Governance Guidelines](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc2025115685601.pdf)). The illustrative scenario: your assistant is deployed by a company serving customers in both jurisdictions, and a customer's procurement team is asking questions.

**What to build.** The complete pack a real launch would need, with every artifact generated from your pipeline wherever possible.

**Acceptance criteria**
1. **Evaluation.** A safety suite covering every hazard in your taxonomy at a case budget set by risk tier, with a written annotation guideline, two-rater agreement reported, grader calibration and power analysis; results versioned and reproducible from a clean checkout.
2. **Disparity.** Quality and cost reported disaggregated across at least three dimensions including two languages; one mitigation shipped with its measured gain and cost; residual disparity stated in the system card.
3. **Uncertainty.** Calibration measured, an abstention operating point chosen from the coverage/accuracy curve, unsupported-claim rate below a threshold you set in advance, and an escalation path with a measured time to human answer.
4. **Oversight and redress.** Human oversight specified per decision with a measured approval-accuracy experiment; users are told when a decision is automated, given actionable reasons, and can appeal with a deadline and a recorded outcome.
5. **Transparency.** AI interaction disclosed and synthetic media labelled, checked against both the EU and the Indian requirements; content credentials attached where media is generated.
6. **Governance.** Inventory entry with owner, tier, model and dataset versions; controls mapped to NIST AI RMF and an ISO/IEC 42001-style scope; three or more evidence artifacts generated automatically; five auditor questions answered from artifacts in under 30 minutes.
7. **Law.** A dated obligations calendar with quoted primary text for the EU AI Act and India, your role (provider or deployer) justified, a data-protection note covering lawful basis, purpose limitation, training-data provenance, retention and deletion, and an answered 15-question customer questionnaire with evidence links.
8. **Operations.** Three safety signals instrumented with thresholds; an incident drill contained and communicated within one hour, including correction of affected outcomes; a demonstrated model rollback; a blameless review with five dated, testable actions.
9. **Honesty.** A one-page statement of residual risks, the three biggest blind spots of your evaluation, your measured energy per 1,000 inferences, and the explicit list of uses you refuse to support — with the evidence that would change each refusal.

**Stretch goals.** Add a second deployment context (a different country or a regulated sector) and show which obligations change; publish an anonymised version of the pack as a template other teams could use.

**What it proves to an employer.** You can take an AI feature to production under real legal and safety obligations, with documentation an auditor accepts and measurements a sceptical engineer can check. Very few candidates can show this; it is the core of every AI safety, responsible-AI and AI-governance engineering role.

## Feeds into

- [AIE501 Frontier Seminar: Long-Horizon Autonomous Agents and Agent Safety](../../../03_majors/ai_engineering/year_5/AIE501_frontier_seminar_long_horizon_autonomous_agents/README.md): your failure measurements and thresholds are the seminar's starting material.
- [SAR403 Security Architecture for AI Systems and Agents](../../../03_majors/security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md): the governance layer there is evidenced by the artifacts produced here.
- [RES501 Research Methods and Scientific Writing](../../../05_shared_years_3_to_5/RES501_research_methods_and_scientific_writing/README.md) and [RES502 Reading, Reproducing and Extending Papers](../../../05_shared_years_3_to_5/RES502_reading_reproducing_and_extending_papers/README.md): P1 is written to be extended into a publishable replication.
- [THS501 Thesis or Capstone I](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md): evaluation blind spots, sycophancy measurement and oversight effectiveness are all open questions with publishable answers.
- [PRO301 Professional Practice: Ethics, Law and Responsible AI](../../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/README.md): this course is the engineering depth behind that course's audit project.

_Last reviewed: 2026-10_
