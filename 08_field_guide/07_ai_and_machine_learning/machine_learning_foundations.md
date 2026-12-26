# Machine learning: the foundations

> Instead of writing the rules yourself, you give a program examples and a way to score its guesses, and it finds rules that score well.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L2 | 20 minutes | [Probability](../03_cs_core/probability.md), [Statistics](../06_data/statistics.md) | [CS214](../../02_year_2_core_computer_science/semester_4/CS214_machine_learning_foundations/README.md), [MLE301](../../03_majors/machine_learning_engineering/year_3/MLE301_machine_learning_algorithms_from_scratch/README.md) |

## What it is and why it exists

Try to write a function that decides whether an email is spam. You start with `if "lottery" in text`. Then spammers write "l0ttery". You add another rule, then fifty more, and each new rule breaks an old case. But you have thousands of emails that people already marked as spam or not spam. Machine learning uses those marked emails to build the function for you.

A problem suits machine learning when three things are true. There is a pattern. You cannot write the pattern down as rules. You have data that shows it. Caltech's introductory course opens with exactly this test.

The words you need:

- **Example:** one row of data, such as one email.
- **Feature:** an input you can measure, such as the number of links in the email.
- **Label** (or target): the answer you want to predict, such as "spam".
- **Model:** a function with adjustable numbers inside, called **parameters**.
- **Loss:** a score for how wrong the model is. Lower is better.
- **Training:** searching for the parameters that make the loss small.
- **Inference:** using the trained model on new input.

Training is a means. The real goal is **generalisation**: being right on examples the model has never seen. A program that only remembers its training data is a lookup table.

## How it works

### Three kinds of learning

| Kind | What you have | What you get | Examples |
|---|---|---|---|
| **Supervised** | Inputs with correct answers | A predictor. A number is *regression*, a category is *classification* | House price, spam filter, disease from a scan |
| **Unsupervised** | Inputs only | Structure: groups, compressed forms, unusual points | Customer segments, finding odd transactions |
| **Reinforcement** | An environment that gives rewards | A *policy*: which action to take in each situation | Game playing, robot control |

A fourth term, **self-supervised learning**, means the labels come from the data itself. Hide the next word of a sentence and ask the model to predict it. This is how [large language models](large_language_models.md) are pretrained.

### Train, validation and test

You cannot judge a model on the data it learned from, for the same reason a teacher does not set the exam from the worked homework. So you split the examples three ways.

| Set | Used for | How often you look |
|---|---|---|
| **Training** | Fitting the parameters | Constantly |
| **Validation** | Choosing between models and settings | Many times |
| **Test** | One honest estimate of performance on new data | Once, at the end |

Settings that you choose and training does not learn, such as the depth of a tree, are called **hyperparameters**. You tune them on the validation set. If you tune them on the test set, the test score stops being honest, because you picked the model that happened to suit those rows.

### The workflow

```mermaid
flowchart TD
    Q["Define the decision the prediction will change"] --> B["Measure a simple baseline"]
    B --> D["Collect and check data"]
    D --> S["Split: train, validation, test"]
    S --> F["Prepare features, fitted on training data only"]
    F --> T["Train a model"]
    T --> V["Score on validation and study the errors"]
    V -->|"improve data, features or model"| F
    V -->|"good enough"| E["Score once on test"]
    E --> R["Release, then monitor"]
    R -->|"the world changes"| D
```

Much of the real effort goes into the first five boxes. The model call itself is often a few lines.

### Overfitting, bias and variance

A model that is too simple cannot follow the pattern. This is **underfitting**: the error is high on training data and on new data. A model that is too flexible also follows the random noise. This is **overfitting**: the error is low on training data and much higher on new data.

The same idea has a second pair of names. **Bias** is error from a model that is wrong in the same direction every time, however you sample the data. **Variance** is how much the model changes when you train it on a different sample. For squared error, the expected error splits into bias squared, plus variance, plus noise that no model can remove.

### Loss functions

| Task | Common loss | Meaning |
|---|---|---|
| Regression | Mean squared error | Average of (guess − truth)². Punishes large misses hard |
| Regression with outliers | Mean absolute error | Average of the size of the miss |
| Classification | Cross-entropy (log loss) | Penalises giving a low probability to the true class |

The loss is what training minimises. The **metric** is what you report to people, such as "fraud caught per 1,000 alerts". They are often different, and [model evaluation](model_evaluation.md) is about the gap.

## Worked example

**One of the simplest models is "look at your neighbours".** To predict for a new input, k-nearest neighbours finds the `k` closest training examples and averages their answers. The setting `k` controls how flexible the model is: `k = 1` copies one example, and `k` equal to the whole training set predicts the same average everywhere.

The data here is invented: a wave with random noise added.

```python
import math
import random
from statistics import mean

rng = random.Random(2)

def make(n):                                  # example data: a wave plus noise
    rows = []
    for _ in range(n):
        x = rng.uniform(0, 6)
        rows.append((x, math.sin(x) + rng.gauss(0, 0.35)))
    return rows

train, valid, test = make(80), make(60), make(60)

def predict(x, k):                            # k-nearest neighbours: average the k closest answers
    nearest = sorted(train, key=lambda row: abs(row[0] - x))[:k]
    return mean(y for _, y in nearest)

def error(rows, model):                       # mean squared error, the loss
    return mean((model(x) - y) ** 2 for x, y in rows)

average = mean(y for _, y in train)
print(f"baseline (always predict the mean): {error(valid, lambda x: average):.3f}")
print(" k   train  valid")
scores = {}
for k in (1, 3, 9, 15, 30, 80):
    model = lambda x, k=k: predict(x, k)
    scores[k] = error(valid, model)
    print(f"{k:>2}   {error(train, model):.3f}  {scores[k]:.3f}")

best = min(scores, key=scores.get)
print(f"chosen on validation: k={best}")
print(f"test error, used once: {error(test, lambda x: predict(x, best)):.3f}")
```

Output:

```text
baseline (always predict the mean): 0.584
 k   train  valid
 1   0.000  0.226
 3   0.084  0.152
 9   0.117  0.134
15   0.138  0.145
30   0.183  0.171
80   0.613  0.584
chosen on validation: k=9
test error, used once: 0.138
```

Read the two columns together. At `k = 1` the training error is exactly zero, and the validation error is much worse: the model memorised the noise. At `k = 80` both are bad. The best validation score is in the middle, and the training column alone would never have told you that.

**Now see bias and variance directly.** Because the data is invented, we know the true curve. We can create 500 different training sets and measure how the predictions behave.

```python
import math
import random
from statistics import mean, pvariance

rng = random.Random(3)
points = [0.5 + 0.5 * i for i in range(11)]          # where we ask for predictions

def training_set():
    xs = [rng.uniform(0, 6) for _ in range(60)]
    return [(x, math.sin(x) + rng.gauss(0, 0.35)) for x in xs]

sets = [training_set() for _ in range(500)]          # 500 worlds with the same truth

print(" k   bias^2  variance    sum")
for k in (1, 5, 15, 40):
    bias2, var = [], []
    for x in points:
        preds = [mean(y for _, y in sorted(s, key=lambda r: abs(r[0] - x))[:k]) for s in sets]
        bias2.append((mean(preds) - math.sin(x)) ** 2)
        var.append(pvariance(preds))
    print(f"{k:>2}   {mean(bias2):.3f}    {mean(var):.3f}    {mean(bias2) + mean(var):.3f}")
```

Output:

```text
 k   bias^2  variance    sum
 1   0.000    0.126    0.127
 5   0.000    0.028    0.028
15   0.008    0.015    0.022
40   0.190    0.021    0.211
```

A flexible model (`k = 1`) is right on average but jumps around from sample to sample. A stiff model (`k = 40`) is stable and wrong. The noise we added has variance 0.35² ≈ 0.12, and no choice of `k` can remove it.

With scikit-learn the same model is `KNeighborsRegressor(n_neighbors=9).fit(X_train, y_train)`. The library is not part of Python, so it is shown without output.

## Where it is used

- **Ranking and recommendation:** which video, product or search result to show first. See [recommender systems](recommender_systems.md).
- **Risk scoring:** card fraud, loan default and account takeover. These are usually models on tables, often [boosted trees](trees_and_ensembles.md).
- **Vision, speech and language:** tasks where nobody can write the rules, handled by [neural networks](neural_networks.md).
- **Forecasting:** demand, load and staffing, covered in [time series and forecasting](../06_data/time_series_and_forecasting.md).
- **Inside developer tools:** code completion, test selection and log clustering.

## Choices and trade-offs

| Model family | Good first choice for | Costs you |
|---|---|---|
| [Linear and logistic regression](linear_models.md) | A fast, explainable baseline, or many sparse features | Misses curves and interactions unless you add them |
| [Trees and ensembles](trees_and_ensembles.md) | Tables with mixed column types | Weak at predicting beyond the range seen in training |
| Nearest neighbours | Small data, and "find similar items" | Slow to predict on large data, poor with many features |
| [Neural networks](neural_networks.md) | Images, audio, text, very large data | More data, more compute, harder to debug |

**When not to use machine learning.** Google's Rules of Machine Learning begins by telling engineers not to be afraid to launch without it. Skip the model when:

- A rule or a lookup table already solves the problem. Tax is computed, not predicted.
- You have no data, or no way to get correct labels.
- A wrong answer is unacceptable and nothing checks it.
- You must explain every decision exactly, and only a clear written policy does that.
- Nobody will act differently because of the prediction.

The same guide advises the other direction too: once a pile of hand-written rules becomes hard to maintain, a learned model is often the simpler system.

## Common mistakes

1. **No baseline.** "92% accurate" means nothing if always guessing "not fraud" is 99% accurate. Measure the dumb answer first.
2. **Leakage.** Information that will not exist at prediction time slips into training. Computing an average over all rows before splitting is enough to do it. Split first, then fit every preparation step on training data only.
3. **Random splits for data with time or groups.** If rows from next week, or other visits by the same patient, sit in the training set, the score is too good. Split by time or by group.
4. **Tuning against the test set.** Each look and each change spends some of its honesty.
5. **Forgetting serving.** A feature computed one way in training and another way in production gives a model that works in the notebook and fails live. This is called **training-serving skew**.

## What strong engineers know

- **Data work beats model work.** Fixing wrong labels and adding a missing feature usually moves the result more than changing the algorithm. Read a few hundred of the model's mistakes by hand before trying anything clever.
- **Build the pipeline before the model.** Get the dumbest possible model from data to a served prediction first. Most early bugs are in the plumbing, and a fancy model hides them.
- **Suspiciously good results are bugs until proven otherwise.** A first model with near-perfect scores has almost always seen the answer. Look for a column that is created after the outcome, such as "account closure reason" in a churn model.
- **A model changes the data it will learn from next.** A blocked loan produces no repayment record, and a hidden video gets no clicks. Keep a small, randomly chosen slice that the model does not control, where that is safe and lawful.
- **The learning problem is a choice you make.** "Predict clicks" and "predict whether the person was satisfied" lead to different products from the same data. No algorithm repairs a target that does not match what you care about.

## Practice

1. **Break the split (30 min).** In the first sample, set `valid = train` and run it again. *Done when* you can explain why the program now picks `k = 1`.
2. **Add a feature that is pure noise (1 hour).** Give each row a second random input and include it in the distance. *Done when* you have a table showing how the validation error changes as you add 1, 3 and 10 noise features, with an explanation.
3. **Frame a real problem (2 hours).** Choose a decision from a project or college life. Write one page: the label, the features available at decision time, the baseline, the metric, the split and one reason not to use machine learning. *Done when* a classmate can find no feature that is only known after the outcome.

## Check yourself

<details><summary>1. Training error is 2% and validation error is 18%. What is happening, and what could you try?</summary>

Overfitting, assuming both sets come from the same source. Try more data, a simpler model, stronger regularisation or fewer noisy features. If the sets come from different sources, the gap may instead be a distribution difference.
</details>

<details><summary>2. Both errors are 25% and the target is 5%. Will more training rows help?</summary>

Probably not much. The model is underfitting. Use a more flexible model or better features. Also check whether the labels themselves are noisy enough to make 5% impossible.
</details>

<details><summary>3. Why is a validation set needed when you already have a test set?</summary>

Choosing is a form of fitting. After comparing many models on one set, the winner's score on that set is too optimistic. The test set stays untouched so that one number remains honest.
</details>

<details><summary>4. A churn model uses "number of support calls in the month of cancellation". Why is that a problem?</summary>

At prediction time you want to know before the month happens, so the value does not exist yet. It is leakage, and the live model will be much worse than the offline score.
</details>

<details><summary>5. Give one task that is supervised, one unsupervised and one reinforcement learning.</summary>

Predicting delivery time from past orders is supervised. Grouping support tickets by similarity is unsupervised. A program that learns to play a game from its score is reinforcement learning.
</details>

## Watch and read

- [Lecture 01: The Learning Problem](https://www.youtube.com/watch?v=mbyG85GZ0PI), Yaser Abu-Mostafa, Caltech. When learning from data is possible at all. Start here.
- [Stanford CS229, lecture 1](https://www.youtube.com/watch?v=UzxYlbK2c7E), Andrew Ng. An overview of the kinds of learning, and the start of a full, maths-based course.
- [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets). Short, practical lessons with exercises.
- [An Introduction to Statistical Learning](https://statlearning.com). A free book with a Python edition. Its early chapters cover bias and variance.

## Sources

Checked December 2026.

- [Google: Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml) (launch without ML, keep the first model simple, training-serving skew, complex heuristics)
- [Google Machine Learning Crash Course: dividing the original dataset](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets) (train, validation and test sets)
- [scikit-learn: common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html) (leakage and preparation steps)
- [Stanford CS229 lecture notes](https://cs229.stanford.edu/main_notes.pdf) (supervised learning, generalisation, bias and variance)
- [An Introduction to Statistical Learning](https://statlearning.com) (book)

_Last reviewed: 2026-12_
