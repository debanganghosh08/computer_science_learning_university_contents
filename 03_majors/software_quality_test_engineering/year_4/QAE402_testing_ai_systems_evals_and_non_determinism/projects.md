# QAE402 · Labs and projects

Pick one AI feature in week 1 and keep it all semester. Good choices, all buildable with free tiers or local models: a support assistant over a public documentation set, a document-extraction feature over public forms, a code-review helper, a search-and-answer feature over a corpus you own, or a small tool-using agent in a sandbox. Every result in this course reports the model name and version string with the date, the sampling parameters, the prompt version, the index version, the number of runs, the budget spent, and the confidence interval. No personal data enters an eval set or a third-party service: synthetic data only, generated as in [QAE301](../../year_3/QAE301_testing_foundations_and_test_design_techniques/README.md) Chapter 10. The held-out half of every eval set is access-controlled and never pasted into a prompt.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Quantify non-determinism | Run one prompt 100 times at two temperatures; measure variation in three ways (exact match, structural validity, grader score); repeat after a model version change if one occurs | The distributions, the three measures, and the noise band you will use as a threshold floor all semester | 4 h |
| 2 · Eval set from real failures | Build 30 tasks from a provided failure log (tickets, thumbs-down, incident notes), with slices for language, user type and difficulty | The versioned eval set with provenance for every task, the slice table, and the baseline per slice | 6 h |
| 3 · Graders and agreement | Implement exact, programmatic and rubric-judge graders; label 60 outputs with a classmate; measure judge–human agreement and inter-annotator agreement | The three graders, the labelled set, κ or α for each pair, and a position-bias measurement from swapped ordering | 6 h |
| 4 · Statistics | Compute *pass@k* and *pass^k* at k = 1, 3, 5; bootstrap intervals; run the suite 10 times unchanged; power calculation for a 5-point change | The numbers with intervals, the unchanged-run spread, and the smallest difference your set can detect | 5 h |
| 5 · Contamination and item quality | Run one leakage check on a public benchmark; inspect 30 of its items; write the leakage-protection policy for your own held-out set | The check with its limits, the item-level problem list, and the policy | 4 h |
| 6 · Retrieval and groundedness | Attribute 30 failures to retrieval or generation; build a citation and unsupported-claim checker; change the chunking strategy and measure the delta | Attribution table, checker, unsupported-claim rate with an interval before and after the change | 6 h |
| 7 · Agent sandbox | Build a resettable, seeded sandbox for one agent task with deterministic tool fakes; grade 20 runs by outcome and by trajectory | The sandbox (50 clean runs proven), both grading results, and one case where the outcome passed but the trajectory should fail | 7 h |
| 8 · Budgets and failure injection | Add step, cost and latency budgets as pass criteria; inject tool failures and timeouts; report *pass^k* | Budget definitions, the injection results, and the recovery behaviour you accepted or rejected | 5 h |
| 9 · Injection suite and guardrails | Build an indirect prompt-injection suite against your own app in a lab environment; measure the guardrail's confusion matrix on 100 labelled prompts including benign ones | Defence rate, the confusion matrix, the over-refusal count, and the mitigations you applied | 6 h |
| 10 · Data and slice tests for a classical model | Data schema, range, null and distribution tests; slice report; calibration check; two fairness metrics with the trade-off stated | Tests (each shown failing on a broken input), the slice and calibration report, the fairness note | 5 h |

Security testing in Lab 9 is performed only against your own application in your own lab environment, with no third-party systems involved — the rule from [PRO301](../../../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/README.md) and [QAE403](../QAE403_security_and_accessibility_testing/README.md) applies here too.

## Projects

### P1 · A validated grader (L1, ~6 hours)

**Real-world inspiration.** Teams adopt model judges because human labelling is expensive, then gate releases on a judge nobody validated. The published guidance is explicit that a judge is a measuring instrument and must be calibrated against humans.

**What to build.** For one task type in your feature, build the full grading stack and validate it: a programmatic grader where the task allows one, a rubric-based model judge where it does not, a human labelling protocol with written guidelines, and the agreement analysis that says whether the judge may be trusted.

**Acceptance criteria**
- Written annotation guidelines that a second person can apply without asking you questions.
- At least 60 items labelled independently by two people, with disagreements resolved by a documented procedure.
- Inter-annotator agreement and judge–human agreement reported with κ or α, not accuracy alone.
- Bias checks: position bias measured by swapping order, verbosity bias measured on long and short answers of equal quality, and self-preference noted if the judge and the system share a model family.
- A stated trust threshold: the agreement level below which the judge may not gate anything, and what you would do instead.
- Cost per 100 graded items for the judge and for human labelling.

**Stretch goals.** Compare two judge models at equal cost; build a cheap first-tier grader that defers only uncertain cases to the expensive judge, and measure the quality lost.

**What it proves to an employer.** You can build the measuring instrument everyone else takes on faith.

### P2 · An eval suite that gates a release (L2, ~15 hours)

**Real-world inspiration.** The practical reason AI features ship slowly is that nobody can say whether a prompt change helped. The practical reason they ship badly is that someone said it did, from a single run.

**What to build.** A complete eval suite for your feature, wired into CI with a three-tier plan, able to make a release decision. Capability and regression sets, slices, validated graders from P1, statistics, version pinning, cost control, and a gate.

**Acceptance criteria**
- At least 50 tasks total, every one traceable to a real failure, a requirement or a named risk; capability and regression sets separated with different cadences and thresholds.
- Baseline reported per slice with confidence intervals, *pass@k* and *pass^k*, cost and p95 latency.
- Three-tier execution: a fast deterministic and small-slice check per pull request (under 10 minutes), the full suite nightly, the expensive judge at release; all in CI with caching and a cost cap.
- The gate catches a planted 5-point regression and stays green across 10 clean runs; the threshold is derived from your measured noise band, not chosen by feel.
- Every result records model, prompt, index and tool versions; you demonstrate reproducing a result from two weeks earlier, or explain precisely why you cannot.
- A canary and rollback policy for a prompt or model change, with numeric triggers.
- Flaky-eval handling: detection, quarantine with an owner and a deadline, and no silent retries.

**Stretch goals.** Add shadow evaluation against replayed real traffic; add a second model behind the same suite and report the comparison at equal cost; publish the suite (with the held-out half kept private) as a portfolio repository.

**What it proves to an employer.** You can turn "the demo looks good" into a release decision with evidence, which is the entire job of an AI evaluation engineer.

### P3 · AI quality report for a release (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** Someone has to sign off. In regulated or high-exposure contexts that signature needs documented evidence, and frameworks such as NIST's AI RMF and the EU AI Act's staged obligations describe the shape it takes. Even without regulation, a product owner needs to know what was measured and what remains unknown.

**What to build.** Take your feature through a complete release assessment and write the report that goes with it. Three bodies of evidence, one document, one defence.

1. **Quality:** the P2 suite's results, per slice, with intervals; capability and regression verdicts; retrieval attribution if applicable; agent *pass^k*, cost and latency if applicable; the production signals you would monitor.
2. **Safety and robustness:** the injection and guardrail results from Lab 9 mapped to OWASP's LLM Top 10; personal-data handling in prompts, logs and eval sets; over-refusal rate; the agency and privilege limits of the feature; the risks you tested and the risks you only identified.
3. **Human evaluation:** a 60-item human eval with two annotators and reported reliability, covering the dimensions no automatic grader captures for your feature (tone, helpfulness, cultural fit, harmfulness).

**Acceptance criteria**
- A report of 6–10 pages with a one-page summary at the front: the recommendation (ship, ship behind a flag, ship to a canary only, do not ship) and the three numbers it rests on.
- Every number has its denominator, run count, interval and date, plus the model, prompt and index versions.
- A residual-risk section that names what you did not test and what you could not quantify, in language a release manager can act on. Vagueness loses marks; honest uncertainty does not.
- A NIST-AI-RMF-shaped evidence index: which artefact answers which question, so that an auditor or a security reviewer can follow it.
- A rollback and monitoring plan with numeric triggers, and the eval tasks you would add to the suite after each of the three most likely production failures.
- A 10-minute panel defence against questions from product, security and leadership roles, including "the number is not good enough, can you make it look better" — which you must refuse and explain.

**Stretch goals.** Run the assessment twice across a real model version change and report the drift and what it cost you; extend the suite to a long-horizon agent task and report *pass^k* at k = 10; add an incident postmortem for a failure your own suite missed.

**What it proves to an employer.** You can own the release decision for an AI feature: measure it, bound the uncertainty, say what is still unknown, and defend all three under pressure. That is the senior version of this role.

## Feeds into

- [QAE401 AI in Testing](../QAE401_ai_in_testing_generated_tests_self_healing/README.md): taken in the same semester; the labelled sets, agreement statistics and noise-band discipline are shared, and QAE401 turns the same methods on the testing tools themselves.
- [QAE404 Quality Engineering Leadership and Metrics](../QAE404_quality_engineering_leadership_and_metrics/README.md): P3's report becomes the leadership-facing quality story for AI features, and its metrics join the organisation's metric set there.
- [QAE403 Security and Accessibility Testing](../QAE403_security_and_accessibility_testing/README.md): Lab 9's injection and guardrail work sits inside the wider security-testing programme, under the same authorization rules.
- [QAE501 Frontier Seminar](../../year_5/QAE501_frontier_seminar_property_based_testing_fuzzing/README.md): metamorphic relations, property-based thinking and statistical evaluation standards are the research version of this course's method.
- Overlap OV12 (Agent Infrastructure and Platform Engineering), whose course OV12B on agent evaluation and reliability extends Chapter 7 to long-running production agents: `04_overlaps/OV12_agent_infrastructure_platform/`.
- The [QAE flagship industry project](../../../../06_career_and_market_readiness/05_industry_projects/QAE_software_quality_test_engineering.md): P2 is its eval component for any AI feature in the target application.

_Last reviewed: 2026-10_
