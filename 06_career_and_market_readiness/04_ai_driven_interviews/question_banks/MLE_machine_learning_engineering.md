# MLE · Machine Learning Engineering: interview question bank

| Role and market | Levels | Practise with | Score with |
|---|---|---|---|
| [MLE role page](../../01_market_map/roles/MLE_machine_learning_engineering.md) · [Machine Learning Engineering major](../../../03_majors/machine_learning_engineering/README.md) | NG → Mid → Sr | [Mock kit 4.4](../how_to_run_a_mock_with_any_llm.md#44-ml-system-design-60-minutes) · [Day 3 simulation](../simulation_days.md#3-day-3-machine-learning-engineer-mid-level) | [Rubrics](../rubrics.md), especially sections 7.10–7.16, 8 and 9 |

Machine learning engineering loops do not test whether you can fit a model; a library or an agent can do that. They test whether the number you report survives production: a validation design that mirrors deployment, features that are correct at the moment of prediction, serving inside a latency and cost budget, monitoring that notices decay before a user does, and a retraining policy somebody can operate. Chip Huyen reports that almost every company she spoke to asks at least one ML system design question ([*Machine Learning Interviews*](https://huyenchip.com/ml-interviews-book/)), and that round usually decides the level.

## 1. The typical loop

| Round | Duration | What it tests | AI policy you may meet | Mock brief |
|---|---|---|---|---|
| Online assessment | 60–120 min | DSA, or a timed Python/NumPy data task; auto-graded and usually proctored | AI-off; screenshots, webcam and copy-paste blocks are normal ([README §4](../README.md#4-online-assessments-and-ai-proctoring)) | [Day 1 OA prompt](../simulation_days.md#1-day-1-new-grad-software-engineer-at-a-product-company-india) |
| Coding | 45–60 min | Clean code, tests, communication | Usually AI-off | Kit 4.1 |
| ML coding | 45–60 min | Implement a loss, a metric, a sampler or a transformation in NumPy; debug a training script | AI-off, or AI-on at employers that allow it ([README §6](../README.md#6-company-policies-allowed-required-or-banned)) | Kit 4.2 and its review variant |
| ML fundamentals | 45 min | Metrics, calibration, regularisation, imbalance, leakage, trees vs neural networks | AI-off | Kit 4.4, warm-up section |
| ML system design | 45–60 min | Framing, data, features, model, serving, evaluation, monitoring | AI-off | Kit 4.4 |
| Specialised depth | 45–60 min | Distributed training, inference optimisation, ranking, or MLOps, by team | AI-off | Kit 4.3 for the systems parts |
| Take-home or practical | 3 h – 3 days | A modelling task with a written report, then a live defence | Often AI-allowed with disclosure | Day 3, take-home brief |
| Project deep dive and behavioural | 45 min | Ownership, incidents, offline–online gaps, AI judgement | AI-off | Kit 4.11, 4.12 |

**Level differences.** NG: coding, ML fundamentals and one applied exercise; a design round, if given, is a single model end to end. Mid: the system design round and one specialised depth round decide the outcome. Sr: platform-level design (feature stores, registries, eval gates across teams), incident leadership, and investment calls such as buy-versus-build or fine-tune-versus-feature-work.

**India notes.** Product companies and global capability centres commonly add a machine-coding or practical round in Python; services firms and bank or NBFC analytics teams often start with an aptitude and SQL test, sometimes at a supervised centre such as TCS iON's NQT ([TCS iON](https://www.tcsion.com/hub/national-qualifier-test/)). Lending and insurance employers ask about model documentation and validation, because the Reserve Bank of India's FREE-AI committee recommends board-approved AI policies at regulated entities ([RBI, Aug 2025](https://rbidocs.rbi.org.in/rdocs/PublicationReport/Pdfs/FREEAIR130820250A24FF2D4578453F824C72ED9F5D5851.PDF)).

## 2. How to use this bank

Answer aloud with a timer, then open the guide. To run a question as a mock, add `QUESTION: <text>` to the matching brief in the [mock kit](../how_to_run_a_mock_with_any_llm.md). Tags show the lowest level at which a question is common. Where the curriculum prepares each cluster:

| Cluster | Courses |
|---|---|
| Fundamentals, metrics, imbalance | [MLE301](../../../03_majors/machine_learning_engineering/year_3/MLE301_machine_learning_algorithms_from_scratch/README.md), [MLE304](../../../03_majors/machine_learning_engineering/year_3/MLE304_model_evaluation_fairness_and_robustness/README.md) |
| Validation, leakage, applied modelling | [MLE305](../../../03_majors/machine_learning_engineering/year_3/MLE305_applied_ml_tabular_vision_and_text/README.md), MLE304 |
| Features, pipelines, training infrastructure | [MLE303](../../../03_majors/machine_learning_engineering/year_3/MLE303_training_pipelines_feature_stores_and_experiment/README.md) |
| System design | [MLE302](../../../03_majors/machine_learning_engineering/year_3/MLE302_machine_learning_system_design/README.md) |
| MLOps, monitoring, retraining, incidents | [MLE401](../../../03_majors/machine_learning_engineering/year_4/MLE401_mlops_deployment_monitoring_and_retraining/README.md) |
| Distributed training | [MLE402](../../../03_majors/machine_learning_engineering/year_4/MLE402_distributed_training_and_large_scale_ml/README.md) |
| Ranking and recommendation | [MLE403](../../../03_majors/machine_learning_engineering/year_4/MLE403_ranking_and_recommendation_systems_at_scale/README.md) |
| Inference cost and latency | [MLE404](../../../03_majors/machine_learning_engineering/year_4/MLE404_efficient_inference_quantization_distillation/README.md) |

## 3. Questions

### Fundamentals and metrics

**Q1 · NG · Choose the metric.** A fraud team can manually review 500 transactions a day out of 4 million. Which metric decides whether your model is better than the current rules?

<details><summary>Answer guide</summary>

- **Testing:** whether you tie metrics to the decision, not to convention.
- **Strong answer:** the review queue is a fixed budget, so the ranking metric is precision@500 (and the recall of fraud value captured in those 500), not accuracy or ROC-AUC. Precision–recall curves describe rare-positive problems better than ROC curves, which look flattering when negatives dominate. Convert to money: expected fraud value caught minus review cost minus the cost of false accusations. Report per-segment numbers (card-not-present, UPI, new accounts) because a gain concentrated in one segment is a different product decision.
- **Common mistakes:** accuracy on a 0.01% positive rate; optimising a threshold-free metric when the system has a hard capacity limit.
- **Follow-ups:** capacity doubles tomorrow; does your model choice change? What if reviewers are slower on the cases your model likes?
</details>

**Q2 · NG · Bias and variance in practice.** Training error 2%, validation error 18%. What do you do next, in order?

<details><summary>Answer guide</summary>

- **Testing:** diagnosis before remedies.
- **Strong answer:** the gap says variance, so first confirm it is not a data problem: check that validation comes from the same distribution as training and as deployment, look for duplicate rows across splits, and plot a learning curve against training-set size. Then act in cheap-to-expensive order: more data or augmentation, stronger regularisation (depth, weight decay, dropout, early stopping), fewer or better features, a simpler model family. State an irreducible-error estimate (human or current-system error) so you know what "good" is.
- **Common mistakes:** reaching for a bigger model; tuning on the test set.
- **Follow-ups:** training error is also 18%; what changes? The learning curve is flat; what does that mean?
</details>

**Q3 · Mid · Calibration.** Your churn model has 0.90 AUC, but the retention team says "it says 70% and almost nobody churns". Explain and fix.

<details><summary>Answer guide</summary>

- **Testing:** the difference between ranking quality and probability quality.
- **Strong answer:** AUC only measures ordering; a monotone transform of scores leaves it unchanged while destroying probabilities. Modern neural networks and boosted trees with certain losses are commonly over-confident ([Guo et al., 2017](https://arxiv.org/abs/1706.04599)). Diagnose with a reliability diagram plus expected calibration error and Brier score; fix with Platt scaling or isotonic regression fitted on a held-out set, and recalibrate after resampling, because downsampling negatives shifts the base rate and needs a correction. Calibration matters whenever the score enters an expected-value calculation (discount size, credit limit).
- **Common mistakes:** calibrating on training data; ignoring that resampling changed the prior.
- **Follow-ups:** calibration holds overall but fails for new users; what now?
</details>

**Q4 · NG · Imbalance.** 1 positive in 10,000. What do you do, and what do you refuse to do?

<details><summary>Answer guide</summary>

- **Testing:** judgement about a widely mishandled problem.
- **Strong answer:** keep all the data first and try class weights or a threshold tuned on the business cost; use PR-based metrics and stratified cross-validation. Resampling is acceptable but only *inside* the training fold, never before the split, and it changes the predicted base rate, so recalibrate. Collect more positives where you can (labels from chargebacks, investigator outcomes), and consider framing it as anomaly detection only when positives are genuinely unlabelled.
- **Common mistakes:** SMOTE applied to the whole dataset before splitting, which leaks synthetic neighbours into validation; reporting accuracy.
- **Follow-ups:** positives are concentrated in one month; what does that do to your split?
</details>

### Validation and leakage

**Q5 · NG · Design the split.** Monthly customer snapshots for 24 months; predict churn in the next 30 days. How do you split the data?

<details><summary>Answer guide</summary>

- **Testing:** making validation look like deployment.
- **Strong answer:** split by time, not at random: train on months 1–18, validate on 19–21, test on 22–24, and additionally split by customer so the same customer does not appear on both sides. Use rolling-origin evaluation to get several estimates. Define the prediction timestamp and only use features available strictly before it. Keep a frozen final test period you never tune on, and report the metric spread across folds, not a single number.
- **Common mistakes:** `train_test_split(shuffle=True)` on panel data; computing labels and features over the same window.
- **Follow-ups:** a marketing campaign ran in month 20; how does that affect your estimate?
</details>

**Q6 · Mid · Find the leaks.** A notebook reports 0.99 AUC on a hospital readmission model. Name the leaks you would look for and how you detect each.

<details><summary>Answer guide</summary>

- **Testing:** systematic leakage hunting, the single most common cause of models that fail in production.
- **Strong answer:** classes of leakage: target leakage (a feature recorded only for positives, such as a discharge code or a "case closed" flag); temporal leakage (any feature computed after the prediction time); preprocessing leakage (scaler, imputer, target encoding or feature selection fitted before the split); group leakage (the same patient in train and test); duplicate rows; and leakage through an identifier that correlates with the label by collection order. Detection: rank features by importance and interrogate the top ones; drop a suspect feature and see whether the score collapses; check each feature's availability timestamp against the prediction time; re-run the whole pipeline inside cross-validation folds. Leakage has invalidated published results across fields ([Kapoor and Narayanan, *Patterns*, 2023](https://doi.org/10.1016/j.patter.2023.100804)).
- **Common mistakes:** accepting a suspiciously high score; checking only the model, not the pipeline.
- **Follow-ups:** the suspicious feature is genuinely available at prediction time; how do you prove it?
</details>

**Q7 · Mid · Offline gain, no online gain.** Offline AUC rose from 0.81 to 0.84; the A/B test shows no change in conversion. Give five explanations.

<details><summary>Answer guide</summary>

- **Testing:** offline–online alignment, the heart of the job.
- **Strong answer:** (1) the offline metric does not drive the decision (ranking improved in a region the product never shows); (2) training/serving skew, so the served features differ from the trained ones; (3) the gain was on traffic the experiment did not cover (a slice, a geography, a device); (4) the experiment lacks power or the metric is dominated by variance; (5) a feedback loop: the old model shaped the training data, so improvements are measured on its own distribution; also possible are a broken rollout, a latency regression that cost more conversions than the model won, and a guardrail cap. Diagnose by logging features at serving time and replaying them offline, and by checking the experiment's sample-ratio mismatch and power first.
- **Common mistakes:** concluding "offline metrics are useless"; shipping anyway.
- **Follow-ups:** how would you design the offline metric so this gap shrinks next time?
</details>

### Features and pipelines

**Q8 · Mid · Point-in-time correctness.** Explain what it means and how a feature store gives it to you.

<details><summary>Answer guide</summary>

- **Testing:** the core correctness property of feature pipelines.
- **Strong answer:** a training row must contain each feature's value *as it was known* at the label's timestamp, which requires an as-of join against event-time-versioned feature history rather than a join against the current table. Feature stores provide this with a historical (offline) store for point-in-time joins and a low-latency online store for serving, with the same transformation code generating both ([Feast documentation](https://docs.feast.dev/)). Training/serving skew is prevented by sharing transformation definitions, pinning feature versions in the model's metadata, and logging served feature vectors so training can be rebuilt from them.
- **Common mistakes:** joining on the current snapshot ("customer's current plan"), which leaks the future; two implementations of the same feature, one in SQL and one in Python.
- **Follow-ups:** one feature is only available in the online store; how do you backfill training data honestly?
</details>

**Q9 · Mid · Late data.** A daily upstream table that feeds three features starts landing six hours late. What should the model do?

<details><summary>Answer guide</summary>

- **Testing:** operational thinking about data dependencies.
- **Strong answer:** decide the behaviour in advance and encode it: serve with the last known value plus a staleness flag the model was trained to use, or fall back to a model trained without those features, or refuse and return the baseline. Instrument feature freshness as a monitored metric with an SLO, alert on lag rather than on failure only, and make the scoring job wait on data availability (a sensor) instead of a clock. Record in the feature metadata what each feature's maximum tolerable staleness is. Silent substitution of a default value such as zero is the dangerous option, because the model reads it as a real signal.
- **Common mistakes:** imputing silently; discovering the problem from a business metric days later.
- **Follow-ups:** how do you test the degraded path before you need it?
</details>

**Q10 · NG · High-cardinality categories.** Merchant ID has 2 million values. How do you use it?

<details><summary>Answer guide</summary>

- **Testing:** practical feature engineering.
- **Strong answer:** options with trade-offs: frequency or count encoding; target (mean) encoding with out-of-fold computation and smoothing towards the global mean, otherwise it leaks; hashing into a fixed number of buckets (cheap, collisions acceptable for trees and linear models); learned embeddings when a neural model and enough data are available; or replacing the identifier with its attributes (category, city, age on platform, historical rates). Reserve an "unseen" bucket for inference, and decide how long a new merchant stays cold.
- **Common mistakes:** target encoding fitted on the full dataset; one-hot encoding two million columns.
- **Follow-ups:** 30% of traffic comes from merchants created in the last month; which option do you pick now?
</details>

### ML system design

**Q11 · Mid · Design delivery-time prediction** for a food delivery app in an Indian city: the ETA shown to the customer at checkout.

<details><summary>Answer guide</summary>

- **Testing:** full ML system design (rubrics 7.10–7.16).
- **Strong answer:** framing: two different targets, the ETA shown (a quantile, because late hurts more than early) and the internal expected duration used for dispatch; offline metric a quantile loss and the share of orders within the promised window, online metric late-delivery rate and cancellations. Decompose the duration into store preparation, rider assignment wait, pickup travel and drop travel, each predictable with different features. Features: point-in-time store load, live rider supply, distance and routing estimate, hour and weekday, weather, rain-season effects, item count. Serve online with a latency budget of tens of milliseconds, features from an online store, a cached fallback to a city–distance median. Evaluate by slice (city, hour, rain, new store), monitor the realised-versus-promised distribution, and retrain frequently because supply changes weekly. Note the feedback loop: a longer promised ETA changes customer behaviour and therefore the data.
- **Common mistakes:** predicting the mean and showing it; forgetting that the displayed ETA changes demand.
- **Follow-ups:** a festival surge doubles order volume; what breaks first? How do you handle a brand-new store?
</details>

**Q12 · Mid · Design a credit-risk scoring system** for a lender's small-ticket loans.

<details><summary>Answer guide</summary>

- **Testing:** modelling under regulation and delayed labels.
- **Strong answer:** the label needs a definition and a maturity window (for example 90+ days past due within 12 months), so training data is always old and evaluation uses vintage analysis. Through-the-door bias is central: you only observe repayment for applicants you approved, so discuss reject inference honestly and keep a small random-approval holdout if policy allows. Favour models you can explain (scorecards, monotone-constrained gradient boosting) because reasons for decline must be communicable; produce per-decision reason codes. Evaluate with Gini/KS by vintage and by segment, check stability (population stability index) and fairness across protected or proxy attributes, and keep model documentation and a validation report. Serving is usually synchronous at application time with a strict timeout and a conservative fallback.
- **Common mistakes:** random cross-validation on loans of different ages; using features that encode a protected attribute by proxy without analysis.
- **Follow-ups:** the model's score drifts after a product change; what is your first check?
</details>

**Q13 · Sr · Design the ML platform** for 20 product teams who today each ship their own pipelines.

<details><summary>Answer guide</summary>

- **Testing:** platform thinking and restraint.
- **Strong answer:** start from the pain, not the architecture diagram: inventory what teams do twice, and pick the two or three highest-value shared components, usually a feature store with point-in-time joins, experiment tracking plus a model registry with lineage, and a serving layer with canaries and standard monitoring. Define contracts rather than tools: every model registers inputs, owner, eval results, and a rollback point; promotion runs an automated gate (eval suite, slice checks, latency and cost budget). Offer a paved path, not a mandate, and measure adoption, time-from-idea-to-production and incident rate. Google's work on technical debt in ML systems is the standard reference for why glue code and undeclared consumers dominate the cost ([Sculley et al., NeurIPS 2015](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html)), and the ML Test Score gives a usable readiness checklist ([Breck et al., 2017](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/)). Uber's Michelangelo is a published example at scale: more than 5,000 production models and peaks of 10 million real-time predictions a second ([Uber, 2024](https://www.uber.com/blog/from-predictive-to-generative-ai/)).
- **Common mistakes:** building a feature store nobody asked for; a mandate with no migration help.
- **Follow-ups:** two teams want incompatible serving frameworks; how do you decide?
</details>

### Serving, latency and cost

**Q14 · Mid · Latency.** Your scoring endpoint is at p99 400 ms; the product budget is 80 ms. Where do you look?

<details><summary>Answer guide</summary>

- **Testing:** measurement before optimisation.
- **Strong answer:** break the request down with traces: feature fetch (often the largest part, and often several sequential lookups), preprocessing, model forward pass, post-processing, network. Then: fetch features in parallel or in one multi-get, precompute slow-changing features, cache per entity, reduce the feature set, batch requests on the server with a short window, use a compiled runtime (ONNX Runtime, TensorRT) or a smaller distilled model, and pin threads to avoid noisy-neighbour effects. p99 is driven by queueing and fan-out, so a request that touches many services inherits their tails ([Dean and Barroso, "The Tail at Scale", CACM 2013](https://doi.org/10.1145/2408776.2408794)); hedged requests and a timeout with a fallback score are legitimate answers.
- **Common mistakes:** quantising the model when 300 ms was in the feature fetch; reporting means.
- **Follow-ups:** the fallback score is worse; how do you bound how often it is used?
</details>

**Q15 · NG · Batch or online?** How do you decide whether to score nightly or on request?

<details><summary>Answer guide</summary>

- **Testing:** systems judgement about a decision juniors often get wrong.
- **Strong answer:** decide from freshness need, input availability and traffic shape. If the prediction depends on features that only exist at request time (the current cart, the current session), it must be online. If inputs change slowly and the entity set is enumerable, batch scoring into a key-value store is cheaper, simpler to monitor and easy to roll back. Hybrids are common: batch-precompute the expensive embedding, combine with a few live features in a small online model. Also weigh cost per prediction, the share of entities that are ever looked at (batch wastes work on the rest), and the operational burden of a 24/7 service.
- **Common mistakes:** "real time is better"; batch scoring 200 million users when 2 million are active.
- **Follow-ups:** the product wants a 5-minute refresh; what architecture is that?
</details>

### MLOps, monitoring and incidents

**Q16 · Mid · Monitoring with delayed labels.** Chargeback labels arrive 30–60 days after the prediction. What do you monitor meanwhile?

<details><summary>Answer guide</summary>

- **Testing:** monitoring design when accuracy is unavailable.
- **Strong answer:** three layers. Operational: request rate, latency, errors, feature null and default rates, model version in use. Input: per-feature distribution drift against a training reference (population stability index, Kolmogorov–Smirnov, or simple quantile and null-rate alerts), missing-feature counts, new categorical values. Output: score distribution, approval or flag rate, and rate by segment. Then proxy and partial labels: investigator decisions available within a day, manual review outcomes, and early indicators such as authorisation failures. When labels do mature, compute metrics by prediction cohort so you can attribute decay to a date. Alert on business-relevant deltas, not on statistical significance of every feature, or the alerts get muted.
- **Common mistakes:** drift alerts on 400 features with no owner; waiting for labels.
- **Follow-ups:** the flag rate doubled but input drift is flat; what happened?
</details>

**Q17 · Mid · Triage a drift alert.** "Feature `avg_order_value` drifted" fires at 03:00. Walk me through the next hour.

<details><summary>Answer guide</summary>

- **Testing:** incident method, not guessing.
- **Strong answer:** first establish impact: has the prediction distribution or a business metric moved, or only an input? Check for a data-engineering cause before a model cause: an upstream schema change, a unit change (paise to rupees), a currency or timezone change, a backfill, a partial pipeline failure producing nulls that were imputed. Compare against the serving logs of the previous week at the same hour. If the shift is real-world (a sale, a new market, a festival), the model may be fine but out of its training range; decide between widening the feature clipping, retraining, or routing the affected slice to a fallback. Write it up with the timeline and add a test or monitor that would have caught it earlier.
- **Common mistakes:** retraining immediately on data that is itself corrupted.
- **Follow-ups:** the cause was a unit change upstream; what control stops a repeat?
</details>

**Q18 · Mid · Retraining policy.** How often should a model retrain, and how do you justify it?

<details><summary>Answer guide</summary>

- **Testing:** policy reasoning over habit.
- **Strong answer:** measure decay instead of guessing: evaluate the frozen model on each successive week of matured labels and plot the metric over time; the slope sets the cadence. Add trigger-based retraining on drift or metric thresholds. Every retrain must pass the same automated gate as a human-authored change: leak-free evaluation on a fresh holdout, slice checks, comparison against the incumbent, cost and latency checks, and a canary. Keep data and code versioned so any model can be rebuilt, and keep the ability to pin to the previous model. Also ask whether retraining is even the fix; sometimes the feature pipeline, not the model, decayed.
- **Common mistakes:** nightly retraining with no gate, which automates the propagation of bad data.
- **Follow-ups:** the retrained model is better overall and worse for new users; ship or not?
</details>

**Q19 · Mid · Roll out a new model version** safely to a live recommendation endpoint.

<details><summary>Answer guide</summary>

- **Testing:** progressive delivery for models.
- **Strong answer:** shadow first (serve the old model, compute the new one, compare score distributions and latency on real traffic with no user impact), then a small canary with automatic rollback on guardrail breaches (latency, error rate, fallback rate, a business guardrail), then a staged ramp with an A/B test sized for the metric you care about. Keep both models' artefacts and feature versions pinned, make rollback one action, and log which version served each request so analysis is possible afterwards. Decide stopping rules before you start.
- **Common mistakes:** an A/B test as the first exposure, with no shadow stage; no rollback path because the feature schema changed.
- **Follow-ups:** the canary looks fine but the ramp regresses; what explains that?
</details>

**Q20 · Sr · Incident.** A classifier silently started predicting the majority class for 14 hours. Run the postmortem.

<details><summary>Answer guide</summary>

- **Testing:** ownership and systemic fixes.
- **Strong answer:** timeline from the logs; impact quantified in decisions and money; root cause usually in the data or the deployment, not the weights (a feature table that stopped updating and was imputed, a schema change that silently reordered inputs, a model artefact that failed to load and fell back, a one-hot vocabulary mismatch). Immediate action: pin the previous version and disable the automated retrain. Then the durable fixes: schema and value validation at serving with hard failure rather than imputation, a score-distribution alert, a daily shadow comparison against the previous version, an end-to-end smoke test on real traffic in CI, and ownership written down. Blameless write-up, action items with owners and dates.
- **Common mistakes:** "we will add more monitoring" with no specific metric or threshold.
- **Follow-ups:** which single alert, had it existed, would have cut 14 hours to 15 minutes?
</details>

### Ranking and recommendation

**Q21 · Mid · Design feed ranking** for a marketplace with 50 million items and 10 million daily users.

<details><summary>Answer guide</summary>

- **Testing:** multi-stage ranking design.
- **Strong answer:** stages: candidate generation (several cheap retrievers — recent, popular in the user's segment, embedding nearest neighbours, co-visitation), then a ranker on a few hundred candidates, then re-ranking for diversity, business rules and freshness. Training data comes from logged impressions with position and context recorded; the label is a value function, not a single click (weighted combination of click, long dwell, purchase, with negative weight for hides and returns). Position bias must be handled, for example by logging the serving propensity and using inverse-propensity weighting or a position feature used only in training ([Covington et al., RecSys 2016](https://doi.org/10.1145/2959100.2959190) describes the pattern at YouTube scale). Serving: embeddings precomputed, ANN index refreshed, strict latency budget, caching. Evaluate offline with ranking metrics plus counterfactual estimates, then online with interleaving or A/B.
- **Common mistakes:** training on clicks only, which teaches the model to chase clickbait; ignoring that impressions were produced by the previous ranker.
- **Follow-ups:** engagement rises and purchases fall; what do you change?
</details>

**Q22 · Mid · Cold start.** A new seller lists 200 items today. How do they ever get shown?

<details><summary>Answer guide</summary>

- **Testing:** feedback loops and exploration.
- **Strong answer:** content-based features that exist on day one (category, text and image embeddings, price relative to category, seller attributes) so an item is representable without interaction history; a deliberate exploration budget (a share of slots, Thompson sampling or an upper-confidence-bound bonus for high-uncertainty items) with the exploration logged so it can be analysed; segment-level priors as the starting estimate; and a graduation rule once enough impressions accumulate. Explain the cost: exploration loses short-term engagement and buys the data without which the catalogue ossifies.
- **Common mistakes:** pure exploitation, then wondering why new inventory never performs; exploration with no logging, so it cannot be measured.
- **Follow-ups:** how would you measure the long-term value of the exploration budget?
</details>

**Q23 · Sr · Offline–online misalignment in ranking.** NDCG improves, revenue does not. How do you make offline evaluation trustworthy?

<details><summary>Answer guide</summary>

- **Testing:** counterfactual evaluation maturity.
- **Strong answer:** logged data only shows outcomes for items the old policy exposed, so plain NDCG on logged clicks rewards agreeing with the old ranker. Fixes: log propensities and use inverse-propensity or doubly robust estimators with clipping; hold out a small randomised-exposure slice as an unbiased evaluation set; align the offline objective with the online value function including guardrails; and simulate the whole pipeline, not just the ranker, since candidate generation caps the achievable gain. Treat offline evaluation as a screen that filters bad ideas, and the online test as the decision.
- **Common mistakes:** more offline metrics instead of a randomised slice.
- **Follow-ups:** the randomised slice costs revenue; how do you size it?
</details>

### Distributed training and efficient inference

**Q24 · Mid · One GPU to eight.** Your training script takes 30 hours on one GPU. What do you do, and what breaks?

<details><summary>Answer guide</summary>

- **Testing:** distributed training fundamentals.
- **Strong answer:** start with profiling: if the GPU is at 40% utilisation, the fix is the data loader, not more GPUs. Then data parallelism (DistributedDataParallel) as the default, which replicates the model and all-reduces gradients; the effective batch size grows, so scale the learning rate and warm it up, and re-tune. Memory-bound models need sharding of optimiser state, gradients and parameters ([ZeRO, Rajbhandari et al., 2019](https://arxiv.org/abs/1910.02054)) or activation checkpointing; models too large for one device need tensor or pipeline parallelism ([Megatron-LM, Shoeybi et al., 2019](https://arxiv.org/abs/1909.08053)). What breaks: non-deterministic data sharding that duplicates samples, batch-norm statistics computed per replica, metrics averaged incorrectly across ranks, checkpoints that cannot resume, one slow worker stalling the all-reduce, and cross-zone network cost.
- **Common mistakes:** adding GPUs to fix a data-loading bottleneck; keeping the single-GPU learning rate.
- **Follow-ups:** a worker dies at hour 20; what do you need to have done beforehand?
</details>

**Q25 · Mid · Mixed precision regression.** After switching to fp16 and a 4× batch size, loss diverges at step 3,000. Debug it.

<details><summary>Answer guide</summary>

- **Testing:** numerics and controlled changes.
- **Strong answer:** separate the two changes and re-run each alone. For precision: check loss scaling (fp16 underflows small gradients, so a dynamic scaler is required), keep master weights and reductions such as softmax, layer norm and loss in fp32, and consider bf16, which trades mantissa for range and usually removes the scaling problem ([Micikevicius et al., 2017](https://arxiv.org/abs/1710.03740)). For batch size: scale and warm up the learning rate, check that weight decay and gradient clipping were adjusted, and watch the gradient-norm trace for the step where it spikes. Log per-layer gradient norms and the number of skipped steps from the scaler; a divergence at a consistent step often points at a specific data batch.
- **Common mistakes:** changing two things at once and blaming precision.
- **Follow-ups:** bf16 is unavailable on your hardware; what is your plan?
</details>

**Q26 · Mid · Quantise to int8.** A product team needs 3× cheaper inference. Walk through the work and the risks.

<details><summary>Answer guide</summary>

- **Testing:** compression with an evaluation discipline.
- **Strong answer:** measure first where the cost is (memory bandwidth or compute) and set an accuracy budget per slice. Start with post-training quantisation using a representative calibration set, per-channel scales and a careful choice of what stays in higher precision (first and last layers, normalisation, attention softmax); evaluate on the full eval suite including rare slices, not just overall accuracy ([Jacob et al., 2017](https://arxiv.org/abs/1712.05877)). If accuracy drops too far, move to quantisation-aware training. Verify the kernels actually exist for your runtime and hardware, since an unsupported op silently falls back and erases the gain. Report latency, throughput, cost per 1,000 predictions and the per-slice accuracy delta together.
- **Common mistakes:** reporting one overall accuracy number; quantising and never re-measuring latency on the target hardware.
- **Follow-ups:** the long-tail classes regress badly; what do you try next (mixed precision per layer, distillation, keeping the big model for a routed subset)?
</details>

**Q27 · Mid · Distillation.** When is a student model worth it, and how do you evaluate it?

<details><summary>Answer guide</summary>

- **Testing:** knowing the method's conditions, not its slogan.
- **Strong answer:** train a small model to match the teacher's soft outputs on a large pool of unlabelled in-domain data, which transfers more information per example than hard labels ([Hinton et al., 2015](https://arxiv.org/abs/1503.02531)). It pays off when you have abundant unlabelled production traffic, a latency or cost ceiling, and a teacher that is genuinely better than the student trained alone. Evaluate on the production distribution and its slices, on agreement with the teacher (not only accuracy), and on calibration, which distillation often changes. Compare honestly against a simpler baseline: a smaller feature set, pruning, or caching popular predictions.
- **Common mistakes:** distilling on a public dataset unlike production traffic; ignoring tail-class regressions.
- **Follow-ups:** the teacher is retrained monthly; what does that mean for the student's lifecycle?
</details>

### Reviewing AI-generated ML code

**Q28 · Mid · Review this AI-generated training script.**

```python
X = df.drop(columns=["churned"]); y = df["churned"]
X = StandardScaler().fit_transform(X)
X_res, y_res = SMOTE().fit_resample(X, y)
X_tr, X_te, y_tr, y_te = train_test_split(X_res, y_res, test_size=0.2, random_state=0)
model = GradientBoostingClassifier().fit(X_tr, y_tr)
print("accuracy", model.score(X_te, y_te))
```

<details><summary>Answer guide</summary>

- **Testing:** catching the standard failure set in generated ML code (rubric 8.3, 8.4).
- **Strong answer:** (1) the scaler is fitted on all rows, leaking test statistics; (2) SMOTE before the split puts synthetic neighbours of test points into training, which alone can invent most of the reported score; (3) a random split on time-ordered customer data, with no grouping by customer; (4) accuracy on an imbalanced target, and on a resampled test set that no longer has the real base rate; (5) no feature-availability check, so target leakage is unexamined; (6) no seed control beyond one split, no cross-validation, no uncertainty; (7) nothing is saved: no model artefact, feature list or metrics file. Rewrite as a `Pipeline` inside a time-aware, grouped cross-validation, resample only in the training fold, report PR-AUC and precision at the operating point with fold spread.
- **Common mistakes:** fixing the metric and leaving the leakage.
- **Follow-ups:** write the test that would fail if someone reintroduces the scaler leak.
</details>

**Q29 · Mid · Review this AI-generated serving function.**

```python
def predict(request):
    feats = [request["age"], request["income"], request["tenure"]]
    return {"score": float(model.predict_proba([feats])[0][1])}
```

<details><summary>Answer guide</summary>

- **Testing:** training/serving skew and production hygiene.
- **Strong answer:** the feature vector is built positionally, so any change to the training feature order or set silently produces nonsense; there is no schema validation, no type coercion, no handling of missing or out-of-range values, and no "unseen category" path. Also missing: the same transformation code as training (this applies none), model and feature-set version in the response, a timeout and fallback, logging of the served feature vector for later replay, input-range checks against training bounds, and any test. Fix with a named feature contract, shared transformation code, validation that fails loudly, version metadata, and a golden-request test that asserts a known score.
- **Common mistakes:** approving because the function "works" in the happy path.
- **Follow-ups:** how would you detect positional skew in production rather than in review?
</details>

### Behavioural and judgement

**Q30 · Mid · Tell me about a model that was worse for some users than others, or a model you decided not to ship.**

<details><summary>Answer guide</summary>

- **Testing:** ownership, fairness practice and honesty (rubric 11).
- **Strong answer:** the decision at stake; how you discovered the slice problem (slice evaluation by design, not by complaint); the measurement (per-group metrics, intervals, base rates, the chosen fairness definition and why, given that common definitions cannot all hold at once); what you changed (threshold per segment where lawful, better data or labels for the slice, a feature removed, a human-review path); what you documented (a model card in the sense of [Mitchell et al., 2019](https://arxiv.org/abs/1810.03993), with intended use and limitations, and a dataset description in the sense of [Gebru et al., 2018](https://arxiv.org/abs/1803.09010)); and the monitor you left behind. For regulated work, note that AI used in credit and employment decisions is treated as high-risk in the EU ([Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)).
- **Common mistakes:** a fairness story with no numbers; claiming a single metric made the model "fair".
- **Follow-ups:** who decided, and what would you escalate next time?
</details>

## Sources

Checked October 2026.

- Chip Huyen, *Machine Learning Interviews* (2021): https://huyenchip.com/ml-interviews-book/ ; *Designing Machine Learning Systems* (O'Reilly, 2022)
- Sculley et al., *Hidden Technical Debt in Machine Learning Systems* (NeurIPS 2015): https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html
- Breck et al., *The ML Test Score: A Rubric for ML Production Readiness and Technical Debt Reduction* (IEEE Big Data 2017): https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/
- Google, *Rules of Machine Learning: Best Practices for ML Engineering*: https://developers.google.com/machine-learning/guides/rules-of-ml
- Kapoor and Narayanan, *Leakage and the reproducibility crisis in machine-learning-based science*, Patterns 4(9), 2023: https://doi.org/10.1016/j.patter.2023.100804
- Guo et al., *On Calibration of Modern Neural Networks* (ICML 2017): https://arxiv.org/abs/1706.04599
- Dean and Barroso, *The Tail at Scale*, CACM 56(2), 2013: https://doi.org/10.1145/2408776.2408794
- Covington, Adams and Sargin, *Deep Neural Networks for YouTube Recommendations* (RecSys 2016): https://doi.org/10.1145/2959100.2959190
- Rajbhandari et al., *ZeRO* (arXiv 1910.02054): https://arxiv.org/abs/1910.02054 ; Shoeybi et al., *Megatron-LM* (arXiv 1909.08053): https://arxiv.org/abs/1909.08053
- Micikevicius et al., *Mixed Precision Training* (arXiv 1710.03740): https://arxiv.org/abs/1710.03740
- Jacob et al., *Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference* (arXiv 1712.05877): https://arxiv.org/abs/1712.05877 ; Hinton, Vinyals and Dean, *Distilling the Knowledge in a Neural Network* (arXiv 1503.02531): https://arxiv.org/abs/1503.02531
- Mitchell et al., *Model Cards for Model Reporting* (arXiv 1810.03993): https://arxiv.org/abs/1810.03993 ; Gebru et al., *Datasheets for Datasets* (arXiv 1803.09010): https://arxiv.org/abs/1803.09010
- Feast feature store documentation: https://docs.feast.dev/
- Uber, *From Predictive to Generative – How Michelangelo Accelerates Uber's AI Journey* (2 May 2024): https://www.uber.com/blog/from-predictive-to-generative-ai/
- Reserve Bank of India, *FREE-AI Committee report* (13 Aug 2025): https://rbidocs.rbi.org.in/rdocs/PublicationReport/Pdfs/FREEAIR130820250A24FF2D4578453F824C72ED9F5D5851.PDF ; European Union, *Regulation (EU) 2024/1689 (AI Act)*: https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- TCS iON, *National Qualifier Test*: https://www.tcsion.com/hub/national-qualifier-test/
- Loop structure and AI policies: [MLE role page](../../01_market_map/roles/MLE_machine_learning_engineering.md), [Machine Learning Engineering major, section 8](../../../03_majors/machine_learning_engineering/README.md), and [section README §6](../README.md#6-company-policies-allowed-required-or-banned)

_Last reviewed: 2026-10_
