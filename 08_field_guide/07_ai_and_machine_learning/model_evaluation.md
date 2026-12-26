# Evaluating models honestly

> The number you report should predict how the model behaves on people and data it has never seen. Most of the work is stopping yourself from fooling yourself.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [ML foundations](machine_learning_foundations.md), [Statistics](../06_data/statistics.md) | [MLE304](../../03_majors/machine_learning_engineering/year_3/MLE304_model_evaluation_fairness_and_robustness/README.md), [DSC305](../../03_majors/data_science/year_3/DSC305_feature_engineering_and_model_evaluation/README.md) |

## What it is and why it exists

A team builds a fraud detector and reports 99% accuracy. Then someone notices that 1% of payments are fraud. A program that says "not fraud" every time also scores 99%, and it catches nothing.

**Evaluation** answers three questions. Is the model better than something simple? Which mistakes does it make, and what do they cost? Will the answer still hold after release? A model is only as trustworthy as the way it was measured.

## How it works

### The four outcomes

For a yes or no question, every prediction falls into one of four boxes. "Positive" means the thing you are looking for, here fraud.

| | Really fraud | Really fine |
|---|---|---|
| **Flagged** | True positive (TP) | False positive (FP), a false alarm |
| **Not flagged** | False negative (FN), a miss | True negative (TN) |

| Metric | Formula | Question it answers |
|---|---|---|
| Accuracy | (TP + TN) / all | How often is it right? Misleading when one class is rare |
| **Precision** | TP / (TP + FP) | Of what we flagged, how much was real? |
| **Recall** | TP / (TP + FN) | Of what was real, how much did we find? |
| F1 | 2 × precision × recall / (precision + recall) | One number that is low if either is low |
| False positive rate | FP / (FP + TN) | How many good cases did we disturb? |

For predicting numbers, use **mean absolute error** (typical miss, in the same units) or **root mean squared error** (punishes large misses more). Compare against always predicting the average.

### Thresholds and curves

Most classifiers output a score. You pick a **threshold**: at or above it, flag. Lowering it raises recall and usually lowers precision.

Two curves show all thresholds at once. The **ROC curve** plots recall against the false positive rate. Its area, **ROC AUC**, is the chance that a random positive is ranked above a random negative. The **precision-recall (PR) curve** plots precision against recall, and its summary is often called **average precision**. When positives are rare, the PR view is more telling, because a tiny false positive rate over a huge number of good cases is still a flood of false alarms.

### Calibration

A model is **calibrated** if, among the cases where it says 70%, about 70% happen. Ranking well and being calibrated are different things. The **Brier score** (mean squared error of the probability) reflects both, so also look at a table or plot of predicted against observed rates. Calibration can often be repaired afterwards with a small second model fitted on held-out data (**Platt scaling** or **isotonic regression**).

### Splits and cross-validation

With little data, a single validation set is noisy. **k-fold cross-validation** splits the data into `k` parts, trains `k` times and validates on each part once. Report the mean and the spread.

```mermaid
flowchart TD
    Q{"Does the data have time order?"} -->|"yes"| T["Train on the past, validate on the future"]
    Q -->|"no"| G{"Do several rows share a person, device or document?"}
    G -->|"yes"| GK["Group k-fold: a group stays on one side"]
    G -->|"no"| I{"Is one class rare?"}
    I -->|"yes"| S["Stratified k-fold: same class share in every part"]
    I -->|"no"| K["Plain k-fold"]
```

The rule behind all of these: **the split must copy how the model will be used**. If it will score new patients, validate on patients it never saw.

### Leakage

**Leakage** is any route by which information unavailable at prediction time reaches training. A review by Kapoor and Narayanan found it affecting hundreds of published research papers across many fields. Common routes:

- Preparing data (scaling, filling gaps, choosing columns) on all rows before splitting.
- A feature recorded after the outcome, such as "refund issued" when predicting complaints.
- Near-copies of the same item on both sides of the split.
- Random splits of time series.

## Worked example

**Rare events change the picture, and cost picks the threshold.** The scores are invented: fraud tends to score higher than honest payments.

```python
import random

rng = random.Random(1)

def scored(n_fraud, n_ok):                       # invented model scores: fraud tends to score higher
    rows = [(rng.gauss(2, 1), 1) for _ in range(n_fraud)] + [(rng.gauss(0, 1), 0) for _ in range(n_ok)]
    rng.shuffle(rows)
    return rows

def counts(rows, threshold):
    tp = sum(1 for s, y in rows if s >= threshold and y)
    fp = sum(1 for s, y in rows if s >= threshold and not y)
    fn = sum(1 for s, y in rows if s < threshold and y)
    return tp, fp, fn, len(rows) - tp - fp - fn

def ranking(rows):                               # walk from the highest score down
    found = false = area = precision_sum = 0
    for _, y in sorted(rows, reverse=True):
        if y:
            found += 1
            precision_sum += found / (found + false)
        else:
            false += 1
            area += found                        # frauds ranked above this good payment
    return area / (found * false), precision_sum / found

for name, rows in [("50% fraud", scored(5000, 5000)), (" 1% fraud", scored(100, 9900))]:
    roc, ap = ranking(rows)
    print(f"{name}: ROC AUC {roc:.3f}   average precision {ap:.3f}")

valid, test = scored(500, 49500), scored(500, 49500)
print("\n1% fraud, validation set")
print("threshold  accuracy  precision  recall   cost")
def cost(rows, t):                               # example prices: missed fraud 100, false alarm 5
    tp, fp, fn, tn = counts(rows, t)
    return 100 * fn + 5 * fp
for t in (1, 2, 3, 4, 99):
    tp, fp, fn, tn = counts(valid, t)
    precision = tp / (tp + fp) if tp + fp else 0
    print(f"{t:>9}  {(tp + tn) / len(valid):8.1%}  {precision:9.1%}  {tp / (tp + fn):6.1%}  {cost(valid, t):>5}")

best = min((t / 20 for t in range(0, 101)), key=lambda t: cost(valid, t))
print(f"cheapest threshold on validation: {best:.2f}, cost on test: {cost(test, best)}")
```

Output:

```text
50% fraud: ROC AUC 0.922   average precision 0.923
 1% fraud: ROC AUC 0.931   average precision 0.309

1% fraud, validation set
threshold  accuracy  precision  recall   cost
        1     84.3%       5.1%   84.4%  46720
        2     97.3%      18.6%   49.8%  30550
        3     99.0%      54.8%   16.0%  42330
        4     99.0%      91.7%    2.2%  48905
       99     99.0%       0.0%    0.0%  50000
cheapest threshold on validation: 1.90, cost on test: 32320
```

The scoring quality is the same in both datasets, and ROC AUC says so. Average precision falls from 0.92 to 0.31, which is what the person reviewing alerts will feel. Accuracy prefers flagging nothing. Cost prefers a threshold near 1.9.

**Good ranking, bad probabilities, and a hidden group.**

```python
import math
import random
from statistics import mean

rng = random.Random(2)
logit = lambda p: math.log(p / (1 - p))
sigmoid = lambda z: 1 / (1 + math.exp(-z))

truth = [rng.uniform(0.02, 0.98) for _ in range(20000)]     # real chance of each event
happened = [int(rng.random() < p) for p in truth]
loud = [sigmoid(3 * logit(p)) for p in truth]               # same order, far too confident

print("model says   really happened")
for low in (0.0, 0.2, 0.4, 0.6, 0.8):
    rows = [(q, y) for q, y in zip(loud, happened) if low <= q < low + 0.2]
    print(f"  {mean(q for q, _ in rows):6.1%}      {mean(y for _, y in rows):6.1%}   ({len(rows)} cases)")
for name, probs in [("honest", truth), ("overconfident", loud)]:
    print(f"Brier score, {name}: {mean((q - y) ** 2 for q, y in zip(probs, happened)):.3f}")

print("\nslice    rows  accuracy  false positive rate")
rows = []
for city, share, limit in [("metro", 9000, 0.5), ("rural", 1000, 0.7)]:
    for _ in range(share):
        x = rng.random()
        y = x + rng.gauss(0, 0.05) > limit                  # the real rule differs by place
        rows.append((city, x > 0.5, y))                     # the model learned the metro rule
for name in ("all", "metro", "rural"):
    part = [(guess, y) for city, guess, y in rows if name in ("all", city)]
    negatives = [guess for guess, y in part if not y]
    print(f"{name:<7}{len(part):>6}  {mean(g == y for g, y in part):8.1%}  {mean(negatives):10.1%}")
```

Output:

```text
model says   really happened
    4.3%       21.1%   (7654 cases)
   29.6%       40.0%   (1668 cases)
   49.9%       46.9%   (1432 cases)
   70.6%       57.8%   (1630 cases)
   95.7%       80.7%   (7616 cases)
Brier score, honest: 0.173
Brier score, overconfident: 0.197

slice    rows  accuracy  false positive rate
all     10000     94.4%        7.5%
metro    9000     96.0%        4.3%
rural    1000     80.6%       28.2%
```

When the model says 96%, the event happens 81% of the time. And "94% accurate" hides a group that is wrongly flagged several times as often.

**Leakage from pure noise.** The labels here are unrelated to the data, so the honest score is about 50%.

```python
import random
from statistics import mean

rng = random.Random(0)
labels = [i % 2 for i in range(100)]
data = [[rng.gauss(0, 1) for _ in range(2000)] for _ in labels]   # pure noise: nothing to learn

def pick(rows, k=10):                       # the k columns that differ most between the classes
    def gap(f):
        return mean(data[i][f] for i in rows if labels[i]) - mean(data[i][f] for i in rows if not labels[i])
    return sorted(((f, gap(f)) for f in range(2000)), key=lambda t: -abs(t[1]))[:k]

def cross_validate(select_inside):
    order = list(range(100))
    random.Random(1).shuffle(order)
    everything = pick(order)                # this has seen every label, test rows included
    correct = 0
    for fold in range(5):
        test = order[fold::5]
        train = [i for i in order if i not in test]
        chosen = pick(train) if select_inside else everything
        mid = {f: mean(data[i][f] for i in train) for f, _ in chosen}
        for i in test:
            score = sum((data[i][f] - mid[f]) * gap for f, gap in chosen)
            correct += (score > 0) == labels[i]
    return correct / 100

print(f"columns chosen on all rows first:   {cross_validate(False):.0%} accuracy")
print(f"columns chosen inside each fold:    {cross_validate(True):.0%} accuracy")
```

Output:

```text
columns chosen on all rows first:   81% accuracy
columns chosen inside each fold:    47% accuracy
```

One line of difference turns nothing into an apparently strong model. In scikit-learn, put every preparation step in a `Pipeline` and cross-validate the pipeline, and the steps are refitted inside each fold.

## Where it is used

- **Release gates:** a new model must beat the current one on agreed metrics and slices before it ships.
- **Medicine and lending,** where the cost of a miss and of a false alarm are very different.
- **Monitoring:** the same metrics, tracked after release as true labels arrive. See [MLOps](mlops.md).
- **Language model systems,** where the same ideas apply to graded answers. See [evaluating LLM systems](evaluating_llm_systems.md).
- **Online tests:** offline scores choose candidates, and an [A/B test](../06_data/ab_testing.md) shows the effect on real users.

## Choices and trade-offs

| Choose | When | Watch out for |
|---|---|---|
| Precision at a fixed alert budget | A team can review only so many cases a day | Says nothing about what was missed |
| Recall at a fixed precision | Misses are dangerous | Precision moves if the base rate moves |
| Expected cost | You can put prices on errors | Prices are estimates; try a range |
| ROC AUC | Comparing ranking quality, balanced or mixed settings | Can look fine while precision is poor |
| Calibration and Brier score | The probability itself drives a decision | Needs enough data in each range |

### Fairness

Measure each metric for each relevant group. Then notice that "fair" has several meanings: equal rates of flagging, equal false positive rates, or scores that mean the same thing for everyone. Chouldechova showed that when the true rate of the outcome differs between groups, a score calibrated in both cannot also have equal false positive and false negative rates, short of perfect prediction. So choosing a fairness measure is a decision about which harm matters. Engineers should surface it, not bury it, and laws may constrain the choice.

## Common mistakes

1. **Reporting accuracy on rare events.** Report precision and recall with the base rate.
2. **Choosing the threshold on the test set.** The threshold is a parameter. Choose it on validation data.
3. **Balancing the test set.** You may rebalance training data. The test set must keep the real mix, or precision is fiction. After rebalancing training data, recheck calibration.
4. **Reporting one number with no uncertainty.** With 200 test cases and 90% accuracy, chance alone moves the result by several points. Give an interval, for example by resampling the test set.
5. **Stopping at the average.** New users, one language, one phone model or night-time traffic can be broken while the total looks healthy.

## What strong engineers know

- **The label is a measurement, and it can be wrong.** "Arrested" is not "committed a crime", and "clicked" is not "liked". A model that scores well on a biased label reproduces the bias with a good metric.
- **A test set wears out.** After many rounds of changes guided by it, the score drifts upwards without real progress. Keep a sealed set, or add fresh data on a schedule.
- **Compare models on the same examples.** Looking at cases where the two disagree is far more sensitive than comparing two averages, and it shows you what actually changed.
- **Offline gains can vanish online.** The old system shaped which outcomes you observed: loans it refused have no repayment record. Treat offline scores as a filter, not as proof.
- **Write the evaluation before the model.** Agreeing on the metric, slices and pass mark in advance prevents choosing whichever number looks best later.

## Practice

1. **Move the prices (30 min).** In the first sample, make a false alarm cost 1 and then 50. *Done when* you can explain which way the best threshold moved and why.
2. **Repair calibration (2 hours).** Split the second sample's data, then fit one number `a` so that `sigmoid(a × logit(q))` has the lowest log loss on the first half. *Done when* the Brier score on the second half returns close to the honest one.
3. **Catch a leak (1 hour).** Make a dataset with several rows per customer and compare a random split with a group split using a nearest-neighbour model. *Done when* you can show the gap and explain it.

## Check yourself

<details><summary>1. A test has 99% recall and 2% precision. Is it useless?</summary>

Not necessarily. As a cheap first filter before a careful second check, it may be excellent. As a system that blocks accounts automatically, it would be a disaster.
</details>

<details><summary>2. Why can ROC AUC stay the same while precision collapses?</summary>

ROC AUC compares positives with negatives in pairs and does not depend on how many there are of each. Precision counts all false alarms against all hits, so more negatives mean more false alarms.
</details>

<details><summary>3. You have ten X-rays from each of 500 patients. How do you split?</summary>

By patient, so that all of one patient's images are on the same side. Otherwise the model can recognise the person instead of the disease.
</details>

<details><summary>4. A model ranks well but says 90% when the true rate is 60%. When does that matter?</summary>

Whenever the number is used directly, as in expected cost, pricing or showing confidence to a user. If you only take the top 100 cases, the ranking is what counts.
</details>

<details><summary>5. Your cross-validation says 95% and production says 70%. Name three causes.</summary>

Leakage, a split that did not match real use (random instead of by time or group), and a change in the data between collection and release. A feature computed differently in production is a fourth.
</details>

## Watch and read

- [AI Ethics, Impossibility Theorems and Tradeoffs](https://www.youtube.com/watch?v=Zn7oWIhFffs), Chris Stucchio. Why several fairness goals cannot all be met, with examples that include lending in India.
- [scikit-learn: common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html). Leakage shown with short code.
- [The precision-recall plot is more informative than the ROC plot on imbalanced data](https://pmc.ncbi.nlm.nih.gov/articles/PMC4349800/), Saito and Rehmsmeier.

## Sources

Checked December 2026.

- [Saito and Rehmsmeier, PLOS ONE, 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4349800/) (ROC against precision-recall)
- [Kapoor and Narayanan: leakage and the reproducibility crisis](https://arxiv.org/abs/2207.07048v1) (how common leakage is, and its types)
- [Chouldechova: fair prediction with disparate impact](https://arxiv.org/abs/1610.07524) (fairness conditions that conflict)
- [scikit-learn: probability calibration](https://scikit-learn.org/stable/modules/calibration.html) (calibration curves, Platt and isotonic, Brier score)
- [scikit-learn: cost-sensitive threshold tuning](https://scikit-learn.org/1.10/auto_examples/model_selection/plot_cost_sensitive_learning.html) (choosing a threshold by cost)
- [scikit-learn: common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) (pipelines and leakage)

_Last reviewed: 2026-12_
