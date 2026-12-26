# Decision trees, random forests and gradient boosting

> A tree asks yes or no questions about the data. Hundreds of trees together are among the strongest tools for data that lives in tables.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [ML foundations](machine_learning_foundations.md), [Linear models](linear_models.md) | [MLE301](../../03_majors/machine_learning_engineering/year_3/MLE301_machine_learning_algorithms_from_scratch/README.md), [DSC302](../../03_majors/data_science/year_3/DSC302_applied_machine_learning_for_data_scientists/README.md) |

## What it is and why it exists

A loan officer might think like this: "Is more than 40% of the income already going to debt? If yes, is the income below 70,000?" That chain of questions is a **decision tree**. Each inner point is a **split** on one feature. Each end point is a **leaf** holding a prediction, such as "88% of people like this did not repay".

Trees appeal because they need little preparation. They do not care whether income is in rupees or lakhs, since a split only asks "bigger or smaller". They capture **interactions**, where the effect of one feature depends on another, without you having to spot them.

One tree alone has a serious weakness: it is unstable. Change a few rows and the first question may change, and then everything below it. An **ensemble** combines many trees to fix that. The two main ways are **random forests** and **gradient boosting**.

## How it works

### Choosing a split

Training is greedy. At each point the program tries every feature and every cut value, and keeps the one that makes the two resulting groups most "pure". It then repeats inside each group. It never goes back to revise an earlier split.

Purity is measured with an **impurity** score:

| Task | Common score | Meaning |
|---|---|---|
| Classification | **Gini**: `2p(1 − p)` for two classes | Chance that two random rows of the group have different labels |
| Classification | **Entropy** | Average surprise, from information theory |
| Regression | Squared error around the group mean | How spread out the values are |

`p` is the share of one class. A group that is all one class scores 0. Gini and entropy usually pick similar splits.

Left alone, a tree grows until every leaf is pure, which means it memorises the data. You limit it with a **maximum depth**, a **minimum number of rows per leaf**, or by growing fully and then **pruning** weak branches.

### Two ways to combine trees

```mermaid
flowchart TD
    D["Training data"] --> F["Random forest: many trees, built independently"]
    F --> S["Each tree gets a random sample of rows and random features"]
    S --> A["Average their answers"]
    D --> B["Gradient boosting: trees built one after another"]
    B --> R["Each new small tree predicts the errors still left"]
    R --> M["Add it, scaled by a small learning rate"]
    M -->|"repeat until validation stops improving"| R
```

**Bagging** (bootstrap aggregating) trains each tree on a **bootstrap sample**: rows drawn from the data with replacement, so some repeat and some are left out. A **random forest** adds a second trick. At each split a tree may only look at a random subset of features. This makes the trees disagree in different places, and averaging cancels much of their variance.

**Boosting** starts with a constant guess, such as the average. It computes what is still wrong, fits a small tree to that, and adds a fraction of its answer. For squared error, "what is still wrong" is just the residual. For other losses it is the **negative gradient** of the loss, which is where the name comes from. It is [gradient descent](linear_models.md) where each step is a tree.

| | Random forest | Gradient boosting |
|---|---|---|
| Trees | Deep, independent | Shallow, each depends on the previous ones |
| Mainly reduces | Variance | Bias, with shrinkage keeping variance in check |
| More trees | Stops helping, but does not by itself overfit | Eventually overfits |
| Tuning effort | Low | Higher: learning rate, depth, tree count |
| Training in parallel | Easy, per tree | Only inside each tree |

### XGBoost, LightGBM and CatBoost

These libraries are fast, careful versions of gradient boosting.

- **XGBoost** adds a penalty on the number of leaves and on large leaf values to the objective, and uses second derivatives of the loss to score splits.
- **LightGBM** groups values into bins (histograms) and grows the tree **leaf by leaf**, always splitting the leaf that helps most. This fits well with fewer leaves and can overfit small data.
- **CatBoost** is built to handle category columns with less manual encoding and less leakage.

scikit-learn includes `HistGradientBoostingClassifier`, a histogram method that accepts missing values and categories directly.

## Worked example

**A tree and a forest from scratch.** The data is invented: people default when debt is very high, or fairly high with a low income. Then 15% of labels are flipped, so no model can be expected to beat about 85% on new data. Age is pure noise.

```python
import random
from statistics import mean

NAMES = ["income", "debt_share", "age"]
rng = random.Random(4)

def make(n):                                      # invented loan data: 1 = defaulted
    rows = []
    for _ in range(n):
        x = (rng.uniform(20, 150), rng.uniform(0, 1), rng.uniform(21, 60))
        y = int(x[1] > 0.8 or (x[1] > 0.4 and x[0] < 70))
        if rng.random() < 0.15:                   # life is noisy: flip 15% of labels
            y = 1 - y
        rows.append((x, y))
    return rows

def gini(ys):                                     # 0 = pure group, 0.5 = half and half
    p = sum(ys) / len(ys)
    return 2 * p * (1 - p)

def best_split(rows, features):
    best = (gini([y for _, y in rows]), None, None)
    for f in features:
        ordered = sorted(rows, key=lambda r: r[0][f])
        ys, total, ones = [y for _, y in ordered], len(rows), 0
        all_ones = sum(ys)
        for i in range(1, total):                 # try a cut between each pair of neighbours
            ones += ys[i - 1]
            left, right = ones / i, (all_ones - ones) / (total - i)
            score = (i * 2 * left * (1 - left) + (total - i) * 2 * right * (1 - right)) / total
            if score < best[0]:
                best = (score, f, (ordered[i - 1][0][f] + ordered[i][0][f]) / 2)
    return best[1], best[2]

def grow(rows, depth, pick=3):
    ys = [y for _, y in rows]
    f, cut = best_split(rows, rng.sample(range(3), pick)) if depth and len(set(ys)) > 1 else (None, None)
    if f is None:
        return mean(ys)                           # a leaf: the share of defaults here
    left = [r for r in rows if r[0][f] <= cut]
    right = [r for r in rows if r[0][f] > cut]
    return (f, cut, grow(left, depth - 1, pick), grow(right, depth - 1, pick))

def ask(node, x):
    while isinstance(node, tuple):
        f, cut, left, right = node
        node = left if x[f] <= cut else right
    return node

def show(node, indent=""):
    if not isinstance(node, tuple):
        print(f"{indent}default rate {node:.2f}")
        return
    f, cut, left, right = node
    print(f"{indent}if {NAMES[f]} <= {cut:.2f}:")
    show(left, indent + "    ")
    print(f"{indent}else:")
    show(right, indent + "    ")

def accuracy(rows, score):
    return mean((score(x) > 0.5) == y for x, y in rows)

train, test = make(300), make(1000)
show(grow(train, 2))
print("depth  train   test")
for depth in (1, 2, 4, 8, 20):
    tree = grow(train, depth)
    print(f"{depth:>5}  {accuracy(train, lambda x: ask(tree, x)):.3f}  {accuracy(test, lambda x: ask(tree, x)):.3f}")

forest = []
for _ in range(100):
    sample = [rng.choice(train) for _ in train]   # bootstrap: draw rows with replacement
    forest.append(grow(sample, 8, pick=2))        # and look at 2 random features per split
vote = lambda x: mean(ask(t, x) for t in forest)
print(f"forest of 100 deep trees: train {accuracy(train, vote):.3f}, test {accuracy(test, vote):.3f}")
```

Output:

```text
if debt_share <= 0.40:
    if income <= 85.55:
        default rate 0.07
    else:
        default rate 0.20
else:
    if income <= 69.47:
        default rate 0.88
    else:
        default rate 0.38
depth  train   test
    1  0.697  0.671
    2  0.780  0.770
    4  0.877  0.836
    8  0.963  0.757
   20  1.000  0.752
forest of 100 deep trees: train 0.990, test 0.820
```

The tree found the two thresholds we hid (0.4 and 70). Deeper trees score higher on training data and worse on test data. The forest of deep trees does much better than a single deep tree. It does not beat the depth 4 tree here, because the true rule is very simple.

**Gradient boosting with one-split trees.** A tree with a single split is called a **stump**. The target is a wave on a rising line.

```python
import math
import random
from statistics import mean

rng = random.Random(0)
data = [(x, 10 * math.sin(x) + 3 * x + rng.gauss(0, 2)) for x in (rng.uniform(0, 8) for _ in range(400))]
train, valid = data[:200], data[200:]

def fit_stump(xs, targets):                     # a tree with one split: two constants
    pairs = sorted(zip(xs, targets))
    best = None
    for i in range(1, len(pairs)):
        left = [t for _, t in pairs[:i]]
        right = [t for _, t in pairs[i:]]
        a, b = mean(left), mean(right)
        loss = sum((t - a) ** 2 for t in left) + sum((t - b) ** 2 for t in right)
        if best is None or loss < best[0]:
            best = (loss, (pairs[i - 1][0] + pairs[i][0]) / 2, a, b)
    return best[1:]

xs = [x for x, _ in train]
start = mean(y for _, y in train)
guesses = [start] * len(train)
stumps, rate = [], 0.3

def predict(x):
    return start + rate * sum(a if x <= cut else b for cut, a, b in stumps)

def mse(rows):
    return mean((predict(x) - y) ** 2 for x, y in rows)

print("trees  train   valid")
for count in range(101):
    if count in (0, 1, 5, 20, 100):
        print(f"{count:>5}  {mse(train):6.2f}  {mse(valid):6.2f}")
    residuals = [y - g for (_, y), g in zip(train, guesses)]     # what is still wrong
    cut, a, b = fit_stump(xs, residuals)                         # learn to predict the mistakes
    stumps.append((cut, a, b))
    guesses = [g + rate * (a if x <= cut else b) for g, x in zip(guesses, xs)]

for x in (6, 8, 12, 100):
    print(f"x = {x:>3}: predicts {predict(x):5.1f}   truth {10 * math.sin(x) + 3 * x:6.1f}")
```

Output:

```text
trees  train   valid
    0   95.64   81.08
    1   60.24   51.48
    5   24.00   20.78
   20    9.83    8.72
  100    3.68    5.20
x =   6: predicts  14.9   truth   15.2
x =   8: predicts  33.7   truth   33.9
x =  12: predicts  33.7   truth   30.6
x = 100: predicts  33.7   truth  294.9
```

Error falls quickly, then training keeps improving while validation slows. (Validation starts lower than training only by the luck of which rows landed where.) The last lines show the big limit of trees: **they cannot extrapolate**. Beyond the training range, every input lands in the same outer leaves, so the answer is flat.

With the real libraries, early stopping picks the number of trees. This needs `lightgbm` installed, so there is no output:

```python
import lightgbm as lgb

model = lgb.LGBMClassifier(n_estimators=5000, learning_rate=0.03, num_leaves=31)
model.fit(X_train, y_train,
          eval_X=X_valid, eval_y=y_valid,          # LightGBM 4.7+; older versions use eval_set
          callbacks=[lgb.early_stopping(100)])     # stop after 100 rounds without progress
```

## Where it is used

- **Fraud and credit risk:** mixed column types, missing values and strong interactions.
- **Ranking:** boosted trees with a ranking loss order search results and recommendations.
- **Demand and price prediction,** with features built from dates, lags and categories.
- **Operations:** predicting which jobs, machines or deployments are likely to fail.

## Choices and trade-offs

**Why do trees do so well on tables?** A 2022 study by Grinsztajn and colleagues compared tree models and neural networks on medium-sized tables. It found trees ahead and pointed to three likely reasons. Trees ignore useless columns well. They handle jagged, sudden changes. And they respect that each column has its own meaning, instead of mixing them freely.

The picture has since changed for smaller tables. **Tabular foundation models**, such as TabPFN and TabICL, are neural networks pretrained on a great many tables. They predict on a new one with little or no tuning. On 2026 public benchmarks they lead tuned boosted trees on many small and medium datasets. Large tables are contested: a September 2026 benchmark snapshot had tuned boosted trees ahead from about 100,000 rows, while the makers of TabPFN-3 report beating them on up to 1 million rows. The same snapshot had trees and some tuned neural networks ahead of these models on splits by time or group. Check a current leaderboard, and test on your own data.

| Choose | When | Watch out for |
|---|---|---|
| Single tree | People must read the whole rule | Unstable and often less accurate |
| Random forest | A strong result with almost no tuning | Large model files, slower prediction |
| Gradient boosting | Large tables, data that shifts over time, cheap CPU serving | Needs early stopping and tuning |
| Tabular foundation model | Small tables, quick strong baseline | Usually wants a GPU; check licence and serving cost |
| Neural network | Images, text, audio, or tables mixed with them | More effort on plain tables |

## Common mistakes

1. **Trusting built-in feature importance.** The impurity-based score is computed on training data and favours columns with many distinct values, such as an ID. Use **permutation importance** on validation data: shuffle one column and see how much the score drops.
2. **Using boosting with no early stopping.** A fixed, large number of trees quietly overfits.
3. **Feeding in an ID or a timestamp.** The trees find ways to memorise it, and the pattern does not exist for new rows.
4. **Expecting a trend to continue.** For growing sales or prices, predict the change or the ratio instead of the raw level.
5. **Reading leaf shares as exact probabilities.** Forests and boosted models can be badly calibrated. Check before using the number in a money decision, as in [model evaluation](model_evaluation.md).

## What strong engineers know

- **Lower the learning rate and raise the tree count together.** A small rate with early stopping usually generalises better, at the price of training time. Tune the rate last, after depth or leaf count.
- **In leaf-wise libraries, number of leaves is the real capacity knob.** A tree with 31 leaves can be much deeper than you expect. Raise the minimum rows per leaf when data is small.
- **Feature engineering still pays.** A tree approximates a ratio like debt divided by income with a staircase of many splits. Hand it the ratio and it needs one.
- **Correlated columns share and steal importance.** If two columns carry the same signal, shuffling one barely hurts, so both can look useless. Drop or shuffle them as a group.
- **Model size is a production cost.** Thousands of deep trees cost memory and milliseconds on every request. Compare a much smaller model before shipping the largest one.

## Practice

1. **Instability (30 min).** Change the seed in the first sample five times and write down the first split each time. *Done when* you can say which choices stayed and which moved.
2. **Permutation importance (1 hour).** Using the forest, shuffle one column of the test set at a time and print the drop in accuracy. *Done when* `age` has a drop near zero and `debt_share` has the largest.
3. **Boosting for classification (3 hours).** Change the stump code to use log loss: the residual becomes `label − sigmoid(score)`. *Done when* your loss on a validation set falls and then levels off, and you can plot or print it every 10 trees.

## Check yourself

<details><summary>1. Why does a random forest look at only some features at each split?</summary>

Without it, one strong feature would be the first split in almost every tree, and the trees would make the same mistakes. Averaging only helps when errors differ.
</details>

<details><summary>2. Do you need to scale features before training a tree model?</summary>

No. A split depends only on the order of values, so any order-preserving rescaling gives the same groups.
</details>

<details><summary>3. Training loss keeps falling, validation loss turned upwards at tree 400. What do you do?</summary>

Stop at about 400 (early stopping). You can also lower the learning rate, limit leaves, require more rows per leaf or sample rows and columns, then search again.
</details>

<details><summary>4. A forecast of next year's revenue from a boosted model is flat although the business is growing. Why?</summary>

Trees cannot predict outside the range of targets they learned from. Model the growth rate or the difference from last year, or use a model with a trend.
</details>

<details><summary>5. A customer ID column has the highest importance. Good news?</summary>

No. It is almost certainly memorisation or leakage. Impurity importance favours columns with many distinct values, and new customers have new IDs. Remove it and measure again.
</details>

## Watch and read

- [Introduction to Boosted Trees](https://xgboost.readthedocs.io/en/stable/tutorials/model.html), XGBoost documentation. The objective and the split score, step by step.
- [scikit-learn user guide: ensembles](https://scikit-learn.org/stable/modules/ensemble.html). Forests and boosting with runnable examples.
- [Why do tree-based models still outperform deep learning on tabular data?](https://arxiv.org/abs/2207.08815), the 2022 study.
- [An Introduction to Statistical Learning](https://statlearning.com), the chapter on tree-based methods. Forests and boosting with little maths.

## Sources

Checked December 2026.

- [scikit-learn user guide: ensembles](https://scikit-learn.org/stable/modules/ensemble.html) (random forests, boosting, shrinkage, histogram method, importance caveats)
- [XGBoost: introduction to boosted trees](https://xgboost.readthedocs.io/en/stable/tutorials/model.html) (additive training, penalty, split gain)
- [LightGBM: features](https://lightgbm.readthedocs.io/en/latest/Features.html) (histograms, leaf-wise growth, overfitting on small data)
- [LightGBM: LGBMClassifier](https://lightgbm.readthedocs.io/en/stable/pythonapi/lightgbm.LGBMClassifier.html) (`eval_X`, `eval_y`, `num_leaves`)
- [Prokhorenkova and others: CatBoost](https://arxiv.org/abs/1706.09516v4) (category columns and leakage)
- [Grinsztajn, Oyallon and Varoquaux, 2022](https://arxiv.org/abs/2207.08815) (trees against deep learning on tables)
- [TabPFN-3 technical report](https://arxiv.org/abs/2605.13986) (tabular foundation models, claims by their makers)
- [Qlik: results for tabular machine learning, 2026](https://www.qlik.com/blog/results-for-tabular-machine-learning) (September 2026 benchmark snapshot, large tables and time splits)

_Last reviewed: 2026-12_
