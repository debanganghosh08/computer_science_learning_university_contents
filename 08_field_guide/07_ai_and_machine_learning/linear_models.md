# Linear and logistic regression from scratch

> Multiply each input by a weight, add them up, and choose the weights that make the mistakes smallest.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [ML foundations](machine_learning_foundations.md), [Linear algebra](../03_cs_core/linear_algebra.md), [Calculus and optimisation](../03_cs_core/calculus_and_optimization.md) | [MLE301](../../03_majors/machine_learning_engineering/year_3/MLE301_machine_learning_algorithms_from_scratch/README.md), [DSC301](../../03_majors/data_science/year_3/DSC301_statistical_inference_and_modeling/README.md) |

## What it is and why it exists

A flat costs more when it is bigger and less when it is older. You have 200 past sales. What should the next flat cost?

A **linear model** answers with a weighted sum:

`price = b + w1 × area + w2 × age`

The numbers `w1` and `w2` are **weights** (also called coefficients). `b` is the **intercept**, the value when every input is zero. Training means picking these three numbers from the data.

**Linear regression** predicts a number. **Logistic regression** predicts the probability of a yes or no answer, such as "will this customer cancel?". Despite its name, it is used for classification.

These models are old. Least squares was published by Legendre in 1805, and Gauss developed it too. They are still worth learning first for three reasons. They are fast. You can read what they learned. And the same pieces (a weighted sum, a loss and gradient descent) are the building blocks of [neural networks](neural_networks.md).

## How it works

### Least squares

For each example, the **residual** is the true value minus the prediction. Linear regression chooses the weights that make the average of the squared residuals, the **mean squared error (MSE)**, as small as possible. Squaring stops positive and negative misses cancelling, and it punishes large misses hard.

With the examples in a table `X` (one row each) and the answers in a list `y`, the best weights solve the **normal equations**, `XᵀX w = Xᵀy`. Libraries solve this with stable matrix methods instead of computing an inverse.

### Gradient descent

The other way works for almost any model. The loss is a surface over all possible weights. The **gradient** is the direction in which the loss rises fastest. So take a small step the opposite way, and repeat.

```mermaid
flowchart LR
    S["Start: all weights zero"] --> P["Predict with current weights"]
    P --> L["Measure the loss"]
    L --> G["Gradient: how the loss changes per weight"]
    G --> U["w = w - rate x gradient"]
    U -->|"loss still falling"| P
    U -->|"loss flat"| D["Done"]
```

The **learning rate** is the step size. Too small and training crawls. Too large and each step jumps over the bottom, so the loss grows without limit.

Feature **scale** matters. If area is in the thousands and age is below 30, the surface is a long, thin valley. No single step size suits both directions. The fix is to **standardise** each feature: subtract its mean and divide by its standard deviation, using numbers from the training data only.

With millions of rows, use a random handful of them for each step. This is **mini-batch stochastic gradient descent**.

### From a number to a probability

For yes or no questions, a weighted sum can be any number, but a probability must lie between 0 and 1. The **sigmoid** function squashes it:

`p = 1 / (1 + e^(-z))`, where `z` is the weighted sum.

When `z = 0`, `p = 0.5`. Large positive `z` gives `p` near 1. Reading the formula backwards, `z` is the **log-odds**, `ln(p / (1 − p))`. So the model is linear in the log-odds.

The loss is **log loss** (cross-entropy): `−ln(p)` when the answer was yes, `−ln(1 − p)` when it was no. Saying 99% and being wrong costs far more than saying 60% and being wrong. There is no direct formula for the best weights, so it is found by iterating.

### Regularisation

With many features and few rows, a model can use large weights to fit noise. **Regularisation** adds a penalty for large weights to the loss.

| Penalty | Adds to the loss | Effect | Use when |
|---|---|---|---|
| **Ridge (L2)** | λ × sum of squared weights | Shrinks all weights smoothly | Many features that each matter a little, or are correlated |
| **Lasso (L1)** | λ × sum of absolute weights | Sets some weights exactly to zero | You suspect most features are useless |
| **Elastic net** | A mix of both | Sparse, but steadier with correlated features | Groups of related features |

`λ` (lambda) sets the strength. Choose it on validation data. Standardise first, or the penalty treats a feature differently just because of its units. The intercept is normally not penalised.

## Worked example

All three samples use invented data and need numpy.

**Two ways to the same weights.** The data is built from the rule `price = 12 + 0.06 × area − 0.8 × age`, plus noise.

```python
import numpy as np

rng = np.random.default_rng(0)
n = 200
area = rng.uniform(400, 2000, n)                       # square feet
age = rng.uniform(0, 30, n)                            # years
price = 12 + 0.06 * area - 0.8 * age + rng.normal(0, 6, n)   # lakh rupees, invented

X = np.column_stack([np.ones(n), area, age])
exact, *_ = np.linalg.lstsq(X, price, rcond=None)      # least squares, solved directly
print("direct solution: ", np.round(exact, 3))

def descend(X, y, rate, steps):
    w = np.zeros(X.shape[1])
    for _ in range(steps):
        error = X @ w - y
        w -= rate * 2 * X.T @ error / len(y)           # gradient of the mean squared error
    return w

with np.errstate(all="ignore"):
    bad = descend(X, price, 0.001, 200)
print("raw features blew up:", not np.all(np.isfinite(bad)) or bool(np.abs(bad).max() > 1e6))

mean, std = X[:, 1:].mean(axis=0), X[:, 1:].std(axis=0)
Z = np.column_stack([np.ones(n), (X[:, 1:] - mean) / std])   # each column: mean 0, spread 1
w = descend(Z, price, 0.1, 200)
slopes = w[1:] / std                                   # back to original units
start = w[0] - np.sum(w[1:] * mean / std)
print("gradient descent:", np.round(np.r_[start, slopes], 3))
print("typical error:    %.2f lakh" % np.sqrt(np.mean((X @ exact - price) ** 2)))
```

Output:

```text
direct solution:  [11.692  0.06  -0.756]
raw features blew up: True
gradient descent: [11.692  0.06  -0.756]
typical error:    5.94 lakh
```

The recovered weights are close to the true ones, not equal, because of the noise. The typical error is near the noise we added (6), so there is little left to learn.

**Logistic regression for churn.** "Churn" means a customer leaving.

```python
import numpy as np

rng = np.random.default_rng(1)
n = 1000
tickets = rng.poisson(2, n)                 # support tickets last quarter
years = rng.uniform(0, 5, n)                # years as a customer
true_score = -1.0 + 0.7 * tickets - 0.6 * years
left = (rng.random(n) < 1 / (1 + np.exp(-true_score))).astype(float)   # 1 = cancelled

X = np.column_stack([np.ones(n), tickets, years])
sigmoid = lambda z: 1 / (1 + np.exp(-z))
log_loss = lambda p: -np.mean(left * np.log(p) + (1 - left) * np.log(1 - p))

w = np.zeros(3)
for step in range(3001):
    p = sigmoid(X @ w)
    if step in (0, 100, 1000, 3000):
        print(f"step {step:>4}: log loss {log_loss(p):.4f}")
    w -= 0.1 * X.T @ (p - left) / n         # gradient of the log loss

print("weights:    ", np.round(w, 2))
print("odds ratios:", np.round(np.exp(w[1:]), 2))
new = np.array([1, 5, 0.5])                 # 5 tickets, half a year
print(f"churn probability for a new, unhappy customer: {sigmoid(new @ w):.2f}")
```

Output:

```text
step    0: log loss 0.6931
step  100: log loss 0.4679
step 1000: log loss 0.4597
step 3000: log loss 0.4597
weights:     [-0.99  0.77 -0.68]
odds ratios: [2.16 0.51]
churn probability for a new, unhappy customer: 0.93
```

**Reading the weights.** `exp(weight)` is an **odds ratio**. Here each extra ticket multiplies the odds of leaving by about 2.16, holding years fixed. Each extra year roughly halves them. Odds are not probability: odds of 1 to 1 mean 50%, and doubling them gives 67%, not 100%.

**Ridge against lasso.** Ten features, of which only the first two matter.

```python
import numpy as np

rng = np.random.default_rng(5)
n, d = 60, 10
X = rng.normal(size=(n, d))
y = 3 * X[:, 0] - 2 * X[:, 1] + rng.normal(0, 1.5, n)   # only the first 2 columns matter

def ridge(lam):                                         # L2: has a direct formula
    return np.linalg.solve(X.T @ X / n + lam * np.eye(d), X.T @ y / n)

def lasso(lam, steps=2000):                             # L1: step, then shrink towards zero
    w = np.zeros(d)
    rate = 1 / np.linalg.eigvalsh(X.T @ X / n).max()
    for _ in range(steps):
        w = w - rate * X.T @ (X @ w - y) / n
        w = np.sign(w) * np.maximum(np.abs(w) - rate * lam, 0)
    return w

for name, w in [("no penalty", ridge(0)), ("ridge (L2)", ridge(0.3)), ("lasso (L1)", lasso(0.3))]:
    w = np.round(w, 2) + 0.0
    print(f"{name}: real {w[:2]}  noise: largest {np.abs(w[2:]).max():.2f}, exactly zero {int((w[2:] == 0).sum())} of 8")
```

Output:

```text
no penalty: real [ 2.87 -2.11]  noise: largest 0.48, exactly zero 0 of 8
ridge (L2): real [ 2.11 -1.58]  noise: largest 0.40, exactly zero 0 of 8
lasso (L1): real [ 2.56 -1.78]  noise: largest 0.17, exactly zero 7 of 8
```

Both penalties pull the real weights towards zero too. That is the price. Lasso also removed seven of the eight noise features.

In scikit-learn the same models are a few lines. It is not installed with Python, so there is no output here:

```python
from sklearn.linear_model import Lasso, LogisticRegression, Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

model = make_pipeline(StandardScaler(), LogisticRegression())   # L2 penalty is on by default
model.fit(X_train, y_train)
probabilities = model.predict_proba(X_test)[:, 1]
```

The penalty strength is scaled differently from the `lam` above, so do not expect the same numbers. In version 1.10, `LogisticRegression` takes `alpha` (larger means stronger). Older code uses `C`, which is `1/alpha` and is now deprecated.

## Where it is used

- **Credit scorecards** and other regulated decisions, where each feature's effect must be explained.
- **Ad and product ranking**, often with very large numbers of sparse features (mostly zeros).
- **Experiment analysis.** Comparing two groups is a linear regression with one 0/1 feature.
- **A probe on top of a neural network.** A linear model trained on a network's internal vectors checks what information they hold.
- **The baseline** for almost every project.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Linear model | Speed, clear weights, well-behaved training | Straight-line effects only, unless you build new features |
| Add features such as `area²` or `area × age` | Curves and interactions | More features to check and regularise |
| Direct solver | Exact answer, no learning rate | Slow and memory-hungry with very many features |
| Gradient descent | Scales to huge and streaming data | A learning rate and scaling to get right |
| Squared error | Matches the usual noise assumption | One wild value can drag the line |
| Huber or absolute error | Resists outliers | Fitted only by iteration |

Use [trees and ensembles](trees_and_ensembles.md) when effects depend heavily on each other, or when you cannot guess the right features.

## Common mistakes

1. **Reading a weight as a cause.** The weight says how the prediction moves with the feature, given the others. It does not say that changing the feature will change the world. See [causal inference](../06_data/causal_inference.md).
2. **Comparing raw weights.** A weight per square foot and a weight per year are in different units. Standardise before ranking them.
3. **Ignoring correlated features.** With area in square feet and in square metres, the model can split the weight in any way, even with opposite signs. The predictions look fine and the weights are nonsense.
4. **Extrapolating.** A line fitted on flats of 400 to 2,000 square feet says nothing reliable about 20,000.
5. **Using 0.5 as the threshold without thinking.** The model gives a probability. Where to act depends on the cost of each mistake, covered in [model evaluation](model_evaluation.md).

## What strong engineers know

- **"Linear" means linear in the weights.** The inputs can be squares, logs, category flags or vectors from a neural network. Good features often let a linear model match something far more complex.
- **Plot the residuals.** If they curve, fan out or cluster by time or group, the model is missing something, and the error average will not tell you what. Four very different datasets can share the same fitted line.
- **Perfectly separable data breaks plain logistic regression.** If one feature splits the classes exactly, the best weights run to infinity. Regularisation keeps them finite, which is one reason libraries turn it on by default.
- **Logistic regression is a one-neuron network.** The gradient `Xᵀ(p − y)/n` is what backpropagation computes for the last layer of a classifier. Learn it here and the rest is the chain rule.
- **Log the target when errors grow with size.** For prices or durations, a model of `log(y)` treats a 10% miss the same at every scale. Converting back with `exp` gives something closer to the median than the mean, so check which one the business needs.

## Practice

1. **Find the edge (30 min).** In the first sample, standardise the features and try rates 0.01, 0.5, 1.0 and 1.1. *Done when* you can say which converge, which diverge and why.
2. **Write linear regression without numpy (2 hours).** Use lists and loops, on one feature. *Done when* your weights match the formula `slope = cov(x, y) / var(x)` to three decimals.
3. **Break interpretability (2 hours).** In the churn sample, add a column equal to `years` plus tiny random noise (standard deviation 0.01). Fit with no penalty using Newton's method or a library solver, then add a small L2 penalty. *Done when* you can show two large weights of opposite sign turning into two small, similar ones while the loss barely moves.

## Check yourself

<details><summary>1. Why not use squared error on 0/1 labels with a straight line to classify?</summary>

The line predicts values below 0 and above 1, which are not probabilities. Points far on the correct side are also penalised, which pulls the boundary the wrong way.
</details>

<details><summary>2. Training loss rises at every step. What is the first thing to try?</summary>

Lower the learning rate, and check that features are scaled. Also check the sign of the update: you subtract the gradient.
</details>

<details><summary>3. A churn model has weight 0.7 for tickets. Does reducing tickets reduce churn?</summary>

Not necessarily. Tickets may only signal an unhappy customer. Hiding the ticket button would lower tickets and might raise churn. An experiment answers the causal question.
</details>

<details><summary>4. When would you pick lasso over ridge?</summary>

When you want a small model and expect most features to carry no signal. With groups of strongly correlated features, lasso's choice among them is unstable, so elastic net or ridge is safer.
</details>

<details><summary>5. Why must the mean and standard deviation come from the training set only?</summary>

At prediction time you do not know the future data. Using test rows to compute them leaks information and makes the test score slightly optimistic.
</details>

## Watch and read

- [Gradient descent, how neural networks learn](https://www.youtube.com/watch?v=IHZwWFHWa-w), 3Blue1Brown. The best picture of walking downhill on a loss surface.
- [Stanford CS229 lecture notes](https://cs229.stanford.edu/main_notes.pdf). The derivations of least squares and logistic regression.
- [An Introduction to Statistical Learning](https://statlearning.com). A free book with chapters on regression, classification and regularisation.

## Sources

Checked December 2026.

- [scikit-learn user guide: linear models](https://scikit-learn.org/stable/modules/linear_model.html) (least squares, ridge, lasso, elastic net, logistic regression)
- [scikit-learn: LogisticRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html) (version 1.10, `alpha`, deprecation of `C`, default penalty)
- [Stanford CS229 lecture notes](https://cs229.stanford.edu/main_notes.pdf) (normal equations, gradient descent, sigmoid)
- [NIST/SEMATECH e-Handbook: least squares](https://itl.nist.gov/div898/handbook/pmd/section4/pmd431.htm) (the method)
- [Encyclopedia of Mathematics: Adrien-Marie Legendre](https://encyclopediaofmath.org/wiki/Legendre,_Adrien-Marie) (first publication of least squares, and Gauss)
- [Wikipedia: Anscombe's quartet](https://en.wikipedia.org/wiki/Anscombe%27s_quartet) (four datasets with the same fitted line)

_Last reviewed: 2026-12_
