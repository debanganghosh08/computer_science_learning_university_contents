# DSC · Data Science: interview question bank

| Role and market | Levels | Practise with | Score with |
|---|---|---|---|
| [DSC role page](../../01_market_map/roles/DSC_data_science.md) · [Data Science major](../../../03_majors/data_science/README.md) | NG → Mid → Sr | [Mock kit 4.6](../how_to_run_a_mock_with_any_llm.md#46-data-case-analytics-or-product-45-minutes) · [Kit 4.7 SQL](../how_to_run_a_mock_with_any_llm.md#47-sql-45-minutes) · [Day 4 simulation](../simulation_days.md#4-day-4-data-analyst-new-grad-or-mid-level) | [Rubrics](../rubrics.md), especially sections 9, 7.10–7.16 and 8 |

Data science loops test whether your evidence holds up. Fitting a model and drawing a chart are now cheap — notebook agents write whole analyses from a sentence, and the vendor announcements say so themselves ([Google, Mar 2025](https://developers.googleblog.com/en/data-science-agent-in-colab-with-gemini/)). What interviewers probe is the part machines are bad at: framing the question, designing an experiment or a causal comparison that cannot fool you, quantifying uncertainty, and saying what the business should do. The "Many Analysts, One Data Set" study is the background fact for the whole field: 29 teams given the same question and the same data produced effect estimates from 0.89 to 2.93, and 9 of them found no significant effect at all ([Silberzahn et al., 2018](https://doi.org/10.1177/2515245917747646)).

## 1. The typical loop

| Round | Duration | What it tests | AI policy you may meet | Mock brief |
|---|---|---|---|---|
| SQL and Python screen | 45–75 min | Joins, window functions, aggregation; pandas or Polars fluency; often timed and auto-graded | AI-off and proctored ([README §4](../README.md#4-online-assessments-and-ai-proctoring)) | Kit 4.7 |
| Statistics and probability | 45 min | Hypothesis tests, power, intervals, Bayes' rule, regression assumptions | AI-off, usually on a call with no editor | Kit 4.6 warm-up |
| Machine learning concepts | 45 min | Bias–variance, regularisation, metrics, leakage, calibration, imbalance | AI-off | Kit 4.4 |
| Product or business case | 45–60 min | Define success metrics, design the experiment, decide under ambiguity | AI-off | Kit 4.6 |
| Take-home analysis | 3 h – 3 days | A modelling or analysis exercise with a written memo | Often AI-allowed, then a live defence of every step | Day 4, take-home brief |
| Causal or experiment deep dive | 45 min | Identification, confounding, interference, quasi-experimental designs | AI-off | Kit 4.6 with a causal question |
| Behavioural, often with a product manager | 45 min | Influence without authority, delivering an unwanted result | AI-off | Kit 4.11, 4.12 |

**Level differences.** NG: SQL, statistics and one case; the take-home carries most of the weight. Mid: the case and the causal deep dive decide the level, and the take-home defence matters more than the take-home. Sr: choosing which question is worth answering, designing a metric system with guardrails, and defending a high-stakes recommendation to leadership.

**India notes.** Analytics-heavy employers (consumer internet, lending, insurance, consulting-style analytics firms) often add a guesstimate or market-sizing round and a case presentation to a mixed panel. Bank, NBFC and insurer teams ask about model documentation and validation, and about personal-data handling, because the Digital Personal Data Protection Rules were notified in November 2025 with a phased compliance window ([PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014)).

## 2. How to use this bank

Answer aloud with a timer, then open the guide. Run any question as a mock by adding `QUESTION: <text>` to the matching brief in the [mock kit](../how_to_run_a_mock_with_any_llm.md). Tags show the lowest level at which a question is common. Where the curriculum prepares each cluster:

| Cluster | Courses |
|---|---|
| Inference, regression, uncertainty, Bayesian basics | [DSC301](../../../03_majors/data_science/year_3/DSC301_statistical_inference_and_modeling/README.md) |
| Applied modelling and baselines | [DSC302](../../../03_majors/data_science/year_3/DSC302_applied_machine_learning_for_data_scientists/README.md) |
| SQL and large-data wrangling | [DSC303](../../../03_majors/data_science/year_3/DSC303_data_wrangling_at_scale_pandas_polars_and_spark/README.md) |
| Experiments and causal inference | [DSC304](../../../03_majors/data_science/year_3/DSC304_experimental_design_and_causal_inference/README.md) |
| Features, leakage, evaluation, calibration | [DSC305](../../../03_majors/data_science/year_3/DSC305_feature_engineering_and_model_evaluation/README.md) |
| Forecasting | [DSC401](../../../03_majors/data_science/year_4/DSC401_time_series_analysis_and_forecasting/README.md) |
| Text analytics with LLM labels | [DSC402](../../../03_majors/data_science/year_4/DSC402_nlp_and_text_analytics_with_llms/README.md) |
| Recommendation and personalisation | [DSC403](../../../03_majors/data_science/year_4/DSC403_recommender_systems_and_personalization/README.md) |
| Production, monitoring, decision memos | [DSC404](../../../03_majors/data_science/year_4/DSC404_data_science_in_production_deployment_monitoring/README.md) |

## 3. Questions

### SQL and data handling

**Q1 · NG · Sessionise.** From an `events(user_id, event_ts, event_name)` table, define sessions that break after 30 minutes of inactivity and report median events per session by week.

<details><summary>Answer guide</summary>

- **Testing:** window functions and a precise definition.
- **Strong answer:** `LAG(event_ts) OVER (PARTITION BY user_id ORDER BY event_ts)` to get the previous timestamp, a boolean for a gap over 30 minutes, a running `SUM` of that boolean as the session index, then aggregate. State the grain of the final table (one row per week) and the timezone you are using, because "week" and "30 minutes" are both timezone-dependent. Medians need `PERCENTILE_CONT` or an approximate quantile function depending on the warehouse. Check duplicates first: identical `(user_id, event_ts, event_name)` rows from an at-least-once pipeline would inflate every count.
- **Common mistakes:** a self-join instead of `LAG`; ignoring duplicates; mixing UTC and local time.
- **Follow-ups:** sessions must not span midnight; how does the query change? What if events arrive late by a day?
</details>

**Q2 · NG · The join that changed the answer.** Revenue per customer jumped 40% after you added a `subscriptions` table. What happened?

<details><summary>Answer guide</summary>

- **Testing:** fan-out awareness, the most common silent error in analysis.
- **Strong answer:** the join multiplied rows because the right table is not unique at the join key — a customer with three subscription rows now contributes their revenue three times. Diagnose by counting rows before and after, and by checking `COUNT(*)` versus `COUNT(DISTINCT key)` on both sides. Fix by aggregating the right table to the join grain first, or by joining to a deduplicated dimension and keeping the fact at its own grain. Always state the grain of every table you join, and reconcile a total against a known source.
- **Common mistakes:** `SELECT DISTINCT` to "fix" it, which hides the duplication and silently drops legitimate rows.
- **Follow-ups:** the subscriptions table has slowly changing history; how do you pick the right version?
</details>

**Q3 · Mid · 300 million rows on a laptop.** You need daily aggregates from a 60 GB Parquet dataset and have 16 GB of RAM.

<details><summary>Answer guide</summary>

- **Testing:** practical scale without reaching for a cluster.
- **Strong answer:** read only the columns you need and push filters into the scan; Parquet's columnar layout and row-group statistics make projection and predicate pushdown the single biggest win. Use a query engine that streams out of core (DuckDB, Polars in lazy mode) and aggregate in one pass rather than loading a DataFrame; partition the work by date and accumulate. Cast to compact types, use categorical encodings for repeated strings, and check the plan before running. Spark is the right answer only when the data or the shuffle genuinely exceeds one machine, because a cluster adds cost and latency.
- **Common mistakes:** `pd.read_parquet` on the whole file; assuming any large job needs Spark.
- **Follow-ups:** you also need a join against a 2 GB dimension; what strategy?
</details>

### Statistics and inference

**Q4 · NG · Explain a p-value** to a product manager who asks "so there's a 3% chance we're wrong?"

<details><summary>Answer guide</summary>

- **Testing:** conceptual clarity, asked in almost every loop.
- **Strong answer:** the p-value is the probability of seeing data at least this extreme *if the null hypothesis were true*; it is not the probability that the null is true, and not the probability the decision is wrong. Give the manager what they actually want: the estimated effect with a confidence interval, in business units, plus the cost of being wrong in each direction. Say explicitly that a non-significant result is not evidence of no effect, and that significance says nothing about size. If they want the probability of a hypothesis, that is a Bayesian quantity and needs a prior.
- **Common mistakes:** accepting the restatement; "95% confident the effect is in this interval" stated as a probability about the parameter.
- **Follow-ups:** the interval includes zero but the point estimate is large; what do you recommend?
</details>

**Q5 · NG · Power.** Conversion is 4%; the team wants to detect a 10% relative lift. How many users per arm, and what do you do if that is more than you have?

<details><summary>Answer guide</summary>

- **Testing:** experiment arithmetic before running anything.
- **Strong answer:** compute from baseline rate, minimum detectable effect (0.4 percentage points absolute), significance level and power; show the formula for two proportions and note the order of magnitude (tens of thousands per arm at these numbers). If traffic is insufficient: run longer, widen the minimum detectable effect, reduce variance (CUPED with a pre-period covariate), choose a more sensitive metric closer to the change, randomise at a finer unit if that is valid, or accept a lower power and say so. Never run underpowered and then interpret a null as "no effect".
- **Common mistakes:** computing sample size after the test; forgetting that ratio metrics and clustered units need variance adjustments.
- **Follow-ups:** the metric is revenue per user, which is heavy-tailed; what changes?
</details>

**Q6 · Mid · Multiple comparisons.** Your dashboard shows 40 metrics per experiment. How do you avoid fooling yourself?

<details><summary>Answer guide</summary>

- **Testing:** inferential discipline.
- **Strong answer:** declare one primary metric and a small set of guardrails before the test; treat everything else as exploratory and label it so. Control the error rate for the pre-declared family — Bonferroni when the set is small, or the Benjamini–Hochberg procedure to control the false discovery rate when it is larger ([Benjamini and Hochberg, 1995](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x)). Do not peek repeatedly at fixed-horizon tests, because the false-positive rate inflates with every look; use a sequential method designed for continuous monitoring ([Johari et al., 2017](https://doi.org/10.1145/3097983.3097992)). Pre-register the analysis, including segments.
- **Common mistakes:** finding a "winning segment" after the fact and shipping on it.
- **Follow-ups:** leadership wants daily readouts; how do you give them something honest?
</details>

**Q7 · Mid · Simpson's paradox.** Overall conversion fell, but it rose in every country. Explain how, and what you report.

<details><summary>Answer guide</summary>

- **Testing:** aggregation reasoning (rubric 9).
- **Strong answer:** the mix changed: traffic shifted towards countries with structurally lower conversion, so a weighted average fell while every component rose. Decompose the change into a within-group effect and a mix effect and report both; this is the same arithmetic as a rate–mix decomposition in finance. Which number is "right" depends on the decision: for judging product quality, the within-group effects; for forecasting revenue, the aggregate including mix. Always show the segment table alongside the headline.
- **Common mistakes:** choosing whichever direction supports the preferred story.
- **Follow-ups:** the mix shifted because of a marketing campaign; who owns the problem?
</details>

**Q8 · Mid · Bootstrap or formula?** When do you resample instead of using a closed-form interval?

<details><summary>Answer guide</summary>

- **Testing:** knowing the tool's conditions.
- **Strong answer:** use the bootstrap when the statistic has no convenient sampling distribution (a median, a ratio of sums, a Gini coefficient, a metric computed after a pipeline of filters) or when the sample is too small or too skewed for the normal approximation. Resample the independent unit, which for clustered data means resampling users or sessions, not rows. It will not rescue dependence you ignore, tiny samples, or biased estimators. For ratio metrics in experiments, the delta method is often the cheaper correct answer.
- **Common mistakes:** bootstrapping rows of clustered data; treating the bootstrap as a fix for bias.
- **Follow-ups:** your metric is revenue per session but randomisation is by user; what do you do?
</details>

### Experiments

**Q9 · Mid · Sample ratio mismatch.** Your 50/50 test shows 50.8% / 49.2% of users. Do you analyse the result?

<details><summary>Answer guide</summary>

- **Testing:** experiment trustworthiness.
- **Strong answer:** no — stop and find the cause. With large samples that imbalance is extremely unlikely by chance, and the usual causes bias the result: assignment logic or a redirect that drops users, different error rates or load times per arm, bot filtering applied asymmetrically, logging loss, or a filter applied after assignment. Run a chi-squared test on the counts, then trace the assignment and exposure funnel, compare arms on pre-experiment metrics, and check per-platform and per-geography splits to localise it. Only analyse once the ratio is explained ([Fabijan et al., KDD 2019](https://doi.org/10.1145/3292500.3330722)).
- **Common mistakes:** "0.8% is small"; adjusting weights to make it balance.
- **Follow-ups:** the mismatch exists only on iOS; what does that suggest?
</details>

**Q10 · Mid · Interference.** You are testing a pricing change on a two-sided marketplace by randomising buyers. What goes wrong?

<details><summary>Answer guide</summary>

- **Testing:** violation of the independence assumption, a senior-level discriminator.
- **Strong answer:** treated and control buyers compete for the same supply, so a lift in the treatment arm can come from taking inventory away from control, and the measured effect is inflated or meaningless. Options: randomise at a level that contains the interference (city, time period, or seller cluster), use switchback or time-sliced designs, or run a budget-split design; each costs power, which is the honest trade. Measure the spillover directly by comparing a cluster-randomised and a user-randomised arm. The same reasoning applies to social features, referrals and shared caches.
- **Common mistakes:** user-level randomisation on marketplace supply; ignoring cannibalisation.
- **Follow-ups:** you only have five cities; how do you analyse a switchback design with so few clusters?
</details>

**Q11 · Mid · Variance reduction.** How does CUPED work, and when does it fail?

<details><summary>Answer guide</summary>

- **Testing:** practical sensitivity engineering.
- **Strong answer:** regress the outcome on a pre-experiment covariate (usually the same metric in the prior period) and analyse the residual; because the covariate is unaffected by treatment, the estimate stays unbiased while variance falls by roughly the squared correlation, often cutting required sample size substantially ([Deng et al., WSDM 2013](https://doi.org/10.1145/2433396.2433413)). It fails or helps little when users are new (no pre-period), when the metric has low autocorrelation, or when the covariate is contaminated by treatment. Never use a post-treatment covariate; that reintroduces bias.
- **Common mistakes:** including a covariate measured during the experiment.
- **Follow-ups:** most of your users are new; what else reduces variance?
</details>

**Q12 · Mid · No experiment possible.** A regulator-mandated feature shipped to everyone last month. Estimate its effect.

<details><summary>Answer guide</summary>

- **Testing:** causal identification without randomisation.
- **Strong answer:** name the design and its assumption. Difference-in-differences with a comparison group that was not exposed, assuming parallel trends, which you partly test with pre-period trends and a placebo period; synthetic control when one unit changed and many did not; regression discontinuity if eligibility had a sharp cutoff; an interrupted time series with a modelled counterfactual if nothing else exists. State the threats explicitly (concurrent changes, seasonality, anticipation effects, selection) and what would falsify your estimate. Standard references: [Cunningham, *Causal Inference: The Mixtape*](https://mixtape.scunning.com/) and [Hernán and Robins, *What If*](https://miguelhernan.org/whatifbook), both free.
- **Common mistakes:** before-and-after comparison presented as a causal effect; "we controlled for everything in a regression".
- **Follow-ups:** the comparison group's trend diverges before the change; is the design dead?
</details>

### Modelling

**Q13 · NG · Leakage.** Name four kinds of leakage and how you would detect each in a churn model.

<details><summary>Answer guide</summary>

- **Testing:** the failure mode that invalidates most junior work.
- **Strong answer:** target leakage (a feature that exists only because the outcome happened, such as a cancellation-survey flag); temporal leakage (any feature computed after the prediction time, including aggregates over a window that spans the label period); preprocessing leakage (scaler, imputer, target encoding or feature selection fitted before splitting); and group leakage (the same customer or household on both sides of the split). Detection: inspect the top features and ask when each becomes available; drop a suspect feature and watch the metric collapse; audit timestamps against the prediction time; re-run everything inside cross-validation folds. Published work documents how often this invalidates results ([Kapoor and Narayanan, 2023](https://doi.org/10.1016/j.patter.2023.100804)).
- **Common mistakes:** trusting a high score; checking the model but not the pipeline.
- **Follow-ups:** your pipeline is clean and the score is still suspiciously high; what else?
</details>

**Q14 · Mid · Baseline first.** Product wants a deep model for demand forecasting. What do you build first?

<details><summary>Answer guide</summary>

- **Testing:** restraint and benchmark discipline (rubric 7.12).
- **Strong answer:** a naive and a seasonal-naive forecast, then exponential smoothing or a simple regression with calendar and promotion features, evaluated with rolling-origin backtesting on the horizon the business actually uses. These baselines are hard to beat and they define the bar; large forecasting competitions have repeatedly found that simple and combined statistical methods beat elaborate ones on many series ([Makridakis, Spiliotis and Assimakopoulos, *The M4 Competition*, International Journal of Forecasting, 2020](https://doi.org/10.1016/j.ijforecast.2019.04.014)). Use a scale-free error measure such as MASE so series of different sizes can be compared, and report the uncertainty interval, because inventory decisions need a quantile, not a mean. [*Forecasting: Principles and Practice*](https://otexts.com/fpp3/) is the free standard text.
- **Common mistakes:** a random split on time series; reporting MAPE on series with near-zero values.
- **Follow-ups:** 20,000 SKUs at store level; how do you forecast them all and keep totals consistent (hierarchical reconciliation)?
</details>

**Q15 · Mid · Which metric?** You must choose between a model with higher AUC and one with better calibration for a retention-discount system.

<details><summary>Answer guide</summary>

- **Testing:** connecting metrics to the decision mechanism.
- **Strong answer:** if the discount size depends on the predicted probability, calibration is the binding requirement, because an over-confident score overspends; AUC only measures ordering and is invariant to monotone transformation ([Guo et al., 2017](https://arxiv.org/abs/1706.04599) on over-confidence in modern models). If the system only ranks a fixed number of users for a fixed offer, ranking quality at that cutoff matters more. Best answer: take the better ranker and calibrate it on a held-out set with isotonic or Platt scaling, then evaluate expected profit under the actual policy, with intervals.
- **Common mistakes:** choosing on a single leaderboard metric with no reference to the policy.
- **Follow-ups:** how would you A/B test the two models' policies rather than their scores?
</details>

**Q16 · Mid · Uplift.** Marketing wants to target "likely churners". Why is that the wrong target, and what is right?

<details><summary>Answer guide</summary>

- **Testing:** the difference between prediction and decision.
- **Strong answer:** the decision is who to *treat*, so the quantity of interest is the treatment effect per person, not the churn probability. Some likely churners will leave regardless (lost causes) and some would have stayed anyway (sure things); treating either wastes budget, and "do-not-disturb" customers are made worse by contact. Estimate heterogeneous effects from a randomised campaign (two-model or transformed-outcome approaches, causal forests, meta-learners), evaluate with a Qini or uplift curve on held-out randomised data, and target by expected incremental value minus cost. This requires a randomised control group to be kept permanently.
- **Common mistakes:** uplift models trained on observational targeting data, which encode the old policy.
- **Follow-ups:** marketing refuses a holdout; what do you negotiate?
</details>

**Q17 · Mid · LLM labels.** You need sentiment on 2 million support tickets. An LLM labels a sample better than crowd workers. Can you run statistics on its labels?

<details><summary>Answer guide</summary>

- **Testing:** a modern trap with a known correct answer.
- **Strong answer:** LLM labels are cheap and often more accurate than crowd annotation ([Gilardi, Alizadeh and Kubli, PNAS 2023](https://doi.org/10.1073/pnas.2305016120)), but using them as if they were ground truth biases downstream estimates and understates uncertainty. Label a small random human-validated subset, measure the error structure (not just overall accuracy — error correlated with the covariate of interest is the dangerous case), and use a correction method that gives valid intervals from predictions plus a small labelled set, such as prediction-powered inference ([Angelopoulos et al., Science 2023](https://doi.org/10.1126/science.adi6000)). Report the human-agreement rate alongside every figure, and pin the model version so the labels are reproducible.
- **Common mistakes:** treating model labels as data; validating on examples the prompt was tuned on.
- **Follow-ups:** the model's errors are concentrated in Hindi–English code-mixed tickets; what does that do to your conclusion?
</details>

### Product and business cases

**Q18 · Mid · Metrics for a launch.** A food-delivery app adds a "schedule for later" option. Define success.

<details><summary>Answer guide</summary>

- **Testing:** metric design (rubric 9, senior descriptors).
- **Strong answer:** state the hypothesis (captures demand that would otherwise be lost, smooths kitchen load), then a metric tree: a primary metric close to the mechanism (incremental orders per user, not total orders), supporting metrics (adoption, scheduled-order completion rate, lead time distribution), and guardrails (cancellation rate, late-delivery rate, rider idle time, support contacts, restaurant churn). Define each precisely: numerator, denominator, window, unit of analysis. Say what would make you roll back. Then the experiment: unit, duration, power, interference with rider supply.
- **Common mistakes:** "increase orders" with no denominator; no guardrails; metrics that cannot move in a two-week test.
- **Follow-ups:** adoption is 2% and the primary metric is flat; is the feature a failure?
</details>

**Q19 · Mid · The drop.** Revenue fell 9% yesterday. Walk me through the first 30 minutes.

<details><summary>Answer guide</summary>

- **Testing:** structured diagnosis under time pressure.
- **Strong answer:** verify the number before explaining it: pipeline freshness, a partial day, a timezone or currency change, a deduplication change, a late-arriving source. Then decompose the metric along its definition (users × conversion × order value) and slice systematically: platform, geography, new versus returning, payment method, acquisition channel, app version. Look for a step change versus a gradual slope, and correlate with releases, campaigns, outages and external events. Form one hypothesis, state the check that would falsify it, and report early with what you know and what you do not.
- **Common mistakes:** jumping to a favourite explanation; slicing randomly until something looks odd.
- **Follow-ups:** the drop is entirely in one payment provider; who do you tell, and what do you ask them?
</details>

**Q20 · Mid · Should we launch?** The test shows +1.1% on the primary metric (p = 0.08) and −0.4% on a guardrail (p = 0.3).

<details><summary>Answer guide</summary>

- **Testing:** decision-making with ambiguous evidence.
- **Strong answer:** state what the numbers mean: neither effect is established, and with this power the test cannot rule out either a meaningful gain or a meaningful guardrail loss. Then make it a decision problem: the cost of launching a neutral feature (maintenance, complexity, risk), the cost of delay, the value if the lift is real, and the reversibility of the change. Options are to extend the test for pre-specified additional sample, to launch to a staged share with monitoring and a rollback rule, or to stop. Pick one and say why. Do not re-cut the data looking for significance.
- **Common mistakes:** "p > 0.05, so no effect"; launching and declaring +1.1%.
- **Follow-ups:** leadership has already announced it; what do you say?
</details>

**Q21 · Sr · Design the measurement system** for a recommendation surface a team will iterate on for a year.

<details><summary>Answer guide</summary>

- **Testing:** systems thinking about evidence (rubrics 7.10–7.16, 9).
- **Strong answer:** a north-star metric tied to user value and a value function that combines short-term engagement with long-term signals (retention, returns, complaints) so the team cannot win by chasing clicks; guardrails with automatic alerts; a logging contract that records impressions, positions, serving propensities and model versions, because without it no counterfactual analysis is possible later; a standing holdout to measure the surface's cumulative value; an experiment platform with pre-declared primary metrics, SRM checks and sequential-safe readouts; and a periodic long-run holdout to catch slow degradation that two-week tests miss. Document metric definitions in one place so "conversion" means one thing.
- **Common mistakes:** a metric system designed after the first experiment; no propensity logging.
- **Follow-ups:** the long-run holdout costs revenue; how do you justify its size?
</details>

### Production and monitoring

**Q22 · Mid · Ship the model.** Your churn model is ready. What has to exist before it affects a customer?

<details><summary>Answer guide</summary>

- **Testing:** production readiness from the data-science side.
- **Strong answer:** a documented decision policy (threshold, action, who can override) agreed with the business; the same feature code in training and serving, with point-in-time-correct training data; validation on a fresh period; slice results and a fairness check where the action is consequential; a canary or holdout so the policy's effect is measured, not assumed; monitoring for input drift, score distribution and action rate, since labels are delayed; a rollback path and an owner; and a short model document stating intended use, limitations and retraining plan. Agree the review cadence before launch.
- **Common mistakes:** handing over a notebook and a pickle; no measurement of the action's effect.
- **Follow-ups:** the business wants to apply it to a segment you never validated; what do you say?
</details>

**Q23 · Mid · Monitoring without labels.** Labels take 90 days. What do you watch?

<details><summary>Answer guide</summary>

- **Testing:** monitoring design.
- **Strong answer:** input distributions and null rates per feature against a training reference; score distribution and action rate overall and by segment; feature freshness and pipeline success; and proxy outcomes that mature faster (early payment behaviour, first-week engagement). Compute metrics by prediction cohort once labels arrive so decay can be attributed to a date. Set alert thresholds on business-relevant deltas, assign owners, and review quarterly whether the thresholds still make sense. Keep a frozen copy of the training reference and the eval set.
- **Common mistakes:** drift alerts on every feature with nobody responsible.
- **Follow-ups:** input drift is flat and the action rate doubled; where do you look?
</details>

### Reviewing AI-generated analysis

**Q24 · Mid · Review this AI-generated analysis snippet.**

```python
df["revenue"] = df["revenue"].fillna(0)
treated = df[df.group == "B"]["revenue"]
control = df[df.group == "A"]["revenue"]
t, p = ttest_ind(treated, control)
print(f"lift {treated.mean()/control.mean()-1:.1%}, p={p:.3f}")
```

<details><summary>Answer guide</summary>

- **Testing:** verification of generated analysis (rubric 8.3, 8.4).
- **Strong answer:** (1) filling missing revenue with zero conflates "no purchase" with "data missing" and can differ by arm; (2) the rows are probably sessions or orders while randomisation is by user, so the test treats correlated observations as independent and the p-value is too small — aggregate to the randomisation unit or use a clustered or delta-method variance; (3) revenue is heavy-tailed, so an unequal-variance (Welch) test and an outlier policy decided in advance are needed; (4) no SRM check on arm sizes, no pre-period comparison, no confidence interval on the lift, no segment or guardrail check; (5) no check that assignment happened before exposure, nor that users appear in only one arm. Rewrite with a user-level aggregate, Welch's test or a bootstrap at the user level, and a reported interval.
- **Common mistakes:** only commenting on the `fillna`.
- **Follow-ups:** write the assertion that would fail if a user appears in both arms.
</details>

**Q25 · Mid · Review this AI-generated model evaluation.** The assistant reports "cross-validated R² = 0.91" for a sales forecast using `KFold(shuffle=True)` on weekly data.

<details><summary>Answer guide</summary>

- **Testing:** recognising an invalid validation design.
- **Strong answer:** shuffled K-fold on time series lets the model see the future and interpolate between neighbouring weeks, so the score is meaningless for forecasting; replace it with rolling-origin backtesting at the real forecast horizon. R² is also a poor forecast metric — compare against a seasonal-naive baseline with a scale-free error such as MASE. Additional checks: are any features (promotions, prices) known only after the fact? Is the series aggregated over entities that should be modelled separately? Is the holdout the most recent period? Report horizon-by-horizon error and an interval.
- **Common mistakes:** accepting the number because the code runs.
- **Follow-ups:** the backtest shows error rising sharply after week 4; what do you tell the planning team?
</details>

### Behavioural and communication

**Q26 · NG · Explain a technical result** to a non-technical stakeholder who wants a yes or no.

<details><summary>Answer guide</summary>

- **Testing:** communication (rubric 5).
- **Strong answer:** lead with the recommendation and the confidence, then the number in business units, then one sentence on the method and one on the main caveat, then what you would do next. Avoid the statistical vocabulary unless asked; replace "not significant" with "we cannot tell the difference from zero with the data we have, and here is what it would take". Offer a decision under uncertainty rather than a refusal to answer. Keep the full method in an appendix the sceptic can read.
- **Common mistakes:** starting with the methodology; hedging with no recommendation.
- **Follow-ups:** they push back with an anecdote that contradicts your result; how do you respond?
</details>

**Q27 · Mid · The unwanted result.** Your analysis showed a senior leader's initiative did not work. What did you do?

<details><summary>Answer guide</summary>

- **Testing:** integrity and influence (rubric 11).
- **Strong answer:** the context and the stake; how you made the analysis hard to dismiss *before* presenting it (pre-registered metric, a reviewer who tried to break it, sensitivity to the main assumptions, the strongest alternative explanation tested); how you delivered it (privately first, with what would change your mind, and with options rather than a verdict); and the outcome, including what you would do differently. Showing that you looked for your own errors first is the point.
- **Common mistakes:** a story about being right; or one about quietly dropping the finding.
- **Follow-ups:** they ask you to re-cut the data by segment until something is positive. What do you say?
</details>

**Q28 · Mid · AI in your workflow.** Where do you use an assistant, and where do you refuse?

<details><summary>Answer guide</summary>

- **Testing:** the AI-collaboration dimension (rubric 8) for analysis work.
- **Strong answer:** useful for first-draft SQL and pandas, dialect translation, plotting, documentation, explaining an unfamiliar library, and generating edge cases to test a query. Verified always: any number that leaves your hands, with a reconciliation against a known total, a row-count check after joins, and a second derivation of the key figure. Refused or heavily guarded: choosing the metric, the experimental design, the statistical test, and the held-out set; and anything involving personal data in a tool not approved by the company. On open-ended analysis, agents remain weak — on BLADE, models were "often limited to basic analyses" ([Gu et al., 2024](https://arxiv.org/abs/2408.09667)), and on DSBench the best agent solved about a third of realistic tasks ([Jing et al., 2024](https://arxiv.org/abs/2409.07703)). Keep a log of the suggestions you rejected; interviewers ask for examples.
- **Common mistakes:** "I check everything" with no concrete method.
- **Follow-ups:** the take-home allowed AI; walk me through one line it wrote and why you kept it.
</details>

## Sources

Checked October 2026.

- Kohavi, Tang and Xu, *Trustworthy Online Controlled Experiments: A Practical Guide to A/B Testing* (Cambridge University Press, 2020)
- Deng et al., *Improving the sensitivity of online controlled experiments by utilizing pre-experiment data* (WSDM 2013): https://doi.org/10.1145/2433396.2433413
- Fabijan et al., *Diagnosing Sample Ratio Mismatch in Online Controlled Experiments* (KDD 2019): https://doi.org/10.1145/3292500.3330722
- Johari et al., *Peeking at A/B Tests: Why it matters, and what to do about it* (KDD 2017): https://doi.org/10.1145/3097983.3097992
- Benjamini and Hochberg, *Controlling the False Discovery Rate*, JRSS-B 57(1), 1995: https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
- Silberzahn et al., *Many Analysts, One Data Set*, AMPPS 1(3), 2018: https://doi.org/10.1177/2515245917747646
- Cunningham, *Causal Inference: The Mixtape* (free online): https://mixtape.scunning.com/ ; Hernán and Robins, *What If* (free online): https://miguelhernan.org/whatifbook ; Angrist and Pischke, *Mostly Harmless Econometrics* (Princeton, 2009)
- Hyndman and Athanasopoulos, *Forecasting: Principles and Practice*, 3rd ed. (free online): https://otexts.com/fpp3/ ; Makridakis, Spiliotis and Assimakopoulos, *The M4 Competition: 100,000 time series and 61 forecasting methods*, IJF 36(1), 2020: https://doi.org/10.1016/j.ijforecast.2019.04.014
- Kapoor and Narayanan, *Leakage and the reproducibility crisis in machine-learning-based science*, Patterns 4(9), 2023: https://doi.org/10.1016/j.patter.2023.100804
- Guo et al., *On Calibration of Modern Neural Networks* (arXiv 1706.04599): https://arxiv.org/abs/1706.04599
- Gilardi, Alizadeh and Kubli, *ChatGPT outperforms crowd workers for text-annotation tasks*, PNAS 120(30), 2023: https://doi.org/10.1073/pnas.2305016120 ; Angelopoulos et al., *Prediction-powered inference*, Science 382, 2023: https://doi.org/10.1126/science.adi6000
- Gu et al., *BLADE* (arXiv 2408.09667): https://arxiv.org/abs/2408.09667 ; Jing et al., *DSBench* (arXiv 2409.07703): https://arxiv.org/abs/2409.07703
- Google Developers Blog, *Data Science Agent in Colab* (3 Mar 2025): https://developers.googleblog.com/en/data-science-agent-in-colab-with-gemini/
- Press Information Bureau, *Government notifies DPDP Rules* (Nov 2025): https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014
- Loop structure and AI policies: [DSC role page](../../01_market_map/roles/DSC_data_science.md), [Data Science major, section 9](../../../03_majors/data_science/README.md), and [section README §6](../README.md#6-company-policies-allowed-required-or-banned)

_Last reviewed: 2026-10_
