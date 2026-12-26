# Calculus and optimisation

> Calculus tells you which way is downhill. Optimisation is walking there. This is how models learn and how many engineering settings get tuned.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Linear algebra](linear_algebra.md) | [FND113](../../01_year_1_foundations/semester_2/FND113_linear_algebra_and_calculus_for_computing/README.md), [CS206](../../02_year_2_core_computer_science/semester_3/CS206_mathematics_for_machine_learning/README.md), [DLR304](../../03_majors/deep_learning/year_3/DLR304_training_deep_networks_optimization/README.md) |

## What it is and why it exists

You are setting the size of a cache. Too small and requests miss. Too large and you pay for memory you do not use. Somewhere in between is the best value. Now imagine a billion such settings at once. That is training a neural network.

**Optimisation** means finding the input that makes some number as small (or as large) as possible. That number is the **loss** or **objective**, and the inputs you may change are the **parameters**. Trying every value is hopeless with many parameters. You need to know, from where you stand, which change would help. Calculus answers that.

- **Derivative:** how fast the output changes when one input changes a little. For `x²` at `x = 3` it is 6: moving x by 0.01 moves the output by about 0.06.
- **Partial derivative:** the same, changing one input while holding the others still.
- **Gradient:** the list of all partial derivatives. It points in the direction of steepest increase, so the opposite direction is the fastest way down.
- **Integral:** the running total of a rate, such as total bytes from bytes per second. Engineers use it less in daily work than the derivative.

## How it works

**Gradient descent** is one line, repeated:

`parameters = parameters - learning_rate × gradient`

```mermaid
flowchart LR
    P["Parameters"] --> F["Forward: compute the loss"]
    F --> B["Backward: compute the gradient"]
    B --> U["Update: step against the gradient"]
    U --> S{"Good enough?"}
    S -->|"no"| P
    S -->|"yes"| D["Stop"]
```

The **learning rate** is the step size. Too small and you crawl. Too large and you jump over the bottom, land higher on the other side, and move further away each time.

**The chain rule** handles functions inside functions. If `y` depends on `u` and `u` depends on `x`, then `dy/dx = dy/du × du/dx`. A neural network is a long chain of simple functions. **Backpropagation** applies the chain rule from the output backwards, so one backward pass gives the derivative for every parameter at a cost similar to the forward pass. Tools that do this for any program are called **automatic differentiation**.

**Convexity** decides how much you can trust the answer. A function is **convex** if the straight line between any two points on its graph never goes below the graph. A bowl is convex. Then every local minimum is also the global minimum. The usual losses for linear and logistic regression are convex. Neural networks are not, so where you start affects where you end.

**Better steps.** Plain gradient descent uses only the current slope.

- **Stochastic (mini-batch) gradient descent** estimates the gradient from a small random batch of data. Each step is noisy but far cheaper.
- **Momentum** keeps a running velocity, so steps that agree build up and steps that zigzag cancel.
- **Adam** also tracks the typical size of each parameter's gradient and divides by it, so every parameter gets its own effective step size. The usual defaults in PyTorch are a learning rate of 0.001, betas of 0.9 and 0.999, and epsilon of 1e-8.

**Constraints.** Real problems have rules: weights must add to 1, spend must stay under budget. Common methods are **projection** (step, then move back to the nearest allowed point), **penalties** (add a cost for breaking the rule) and **Lagrange multipliers**, which give each rule a price. When the objective and the constraints are all linear, it is a **linear programme**, and mature solvers handle very large ones.

## Worked example

**A derivative from nothing but the function.** Nudge the input both ways and divide.

```python
def f(x):
    return x * x * x                    # exact slope at x = 2 is 12

for h in (1e-1, 1e-3, 1e-5, 1e-9, 1e-13, 1e-16):
    slope = (f(2 + h) - f(2 - h)) / (2 * h)
    print(f"h = {h:.0e}   slope = {slope:12.8f}   error = {abs(slope - 12):.1e}")
```

Output:

```text
h = 1e-01   slope =  12.01000000   error = 1.0e-02
h = 1e-03   slope =  12.00000100   error = 1.0e-06
h = 1e-05   slope =  12.00000000   error = 2.1e-10
h = 1e-09   slope =  12.00000099   error = 9.9e-07
h = 1e-13   slope =  11.99040867   error = 9.6e-03
h = 1e-16   slope =   0.00000000   error = 1.2e+01
```

A smaller nudge helps, then hurts. Below a point, `2 + h` and `2 - h` differ by rounding noise. This is why training uses exact rules (automatic differentiation) and keeps this trick only for testing them.

**Learning rates and two valleys.**

```python
def descend(grad, x, rate, steps):
    for _ in range(steps):
        x -= rate * grad(x)             # step against the slope
    return x

bowl = lambda x: 2 * (x - 3)            # slope of (x - 3)^2, lowest at x = 3
for rate in (0.01, 0.1, 0.5, 0.9, 1.1):
    print(f"rate {rate:4}: after 20 steps x = {descend(bowl, 0.0, rate, 20):8.3f}")

f = lambda x: x**4 - 3 * x**2 + x       # not convex: two valleys
slope = lambda x: 4 * x**3 - 6 * x + 1
for start in (-2.0, 2.0):
    x = descend(slope, start, 0.02, 200)
    print(f"start {start:+.0f} -> x = {x:+.3f}, f = {f(x):+.3f}")
```

Output:

```text
rate 0.01: after 20 steps x =    0.997
rate  0.1: after 20 steps x =    2.965
rate  0.5: after 20 steps x =    3.000
rate  0.9: after 20 steps x =    2.965
rate  1.1: after 20 steps x = -112.013
start -2 -> x = -1.301, f = -3.514
start +2 -> x = +1.131, f = -1.070
```

The last two lines start on different sides and finish in different valleys. Only one is the lowest.

**Three optimisers in a narrow valley.** The loss is 100 times steeper in one direction than the other.

```python
from math import sqrt

def loss(p):                            # a long narrow valley: steep in y, flat in x
    return 0.5 * (p[0] ** 2 + 100 * p[1] ** 2)

def grad(p):
    return [p[0], 100 * p[1]]

def run(update):
    p, state = [10.0, 1.0], [[0.0, 0.0], [0.0, 0.0]]
    for step in range(1, 100_000):
        g = grad(p)
        for i in range(2):
            p[i] -= update(i, g[i], state, step)
        if loss(p) < 1e-6:
            return step

def plain(i, g, state, step):
    return 0.018 * g                    # the rate must stay below 2 / 100

def momentum(i, g, state, step):
    v = state[0]
    v[i] = 0.7 * v[i] + g               # keep part of the last step
    return 0.018 * v[i]

def adam(i, g, state, step):
    m, v = state
    m[i] = 0.9 * m[i] + 0.1 * g         # running mean of the gradient
    v[i] = 0.999 * v[i] + 0.001 * g * g # running mean of its square
    m_hat, v_hat = m[i] / (1 - 0.9 ** step), v[i] / (1 - 0.999 ** step)
    return 0.3 * m_hat / (sqrt(v_hat) + 1e-8)

for name, rule in (("gradient descent", plain), ("with momentum", momentum), ("Adam", adam)):
    print(f"{name:17s} {run(rule):4d} steps")
```

Output:

```text
gradient descent   488 steps
with momentum      120 steps
Adam               157 steps
```

The steep direction limits plain descent to tiny steps, so the flat direction crawls. These rates were picked by hand for this toy. Change them and the ranking can change.

**Scaling your features can matter more than the optimiser.** Fit price against house size.

```python
size = [500, 750, 1000, 1250, 1500]     # square feet (made-up data)
price = [30, 41, 52, 58, 71]            # lakh rupees

def fit(xs, ys, rate, max_steps=100_000):
    w = b = 0.0
    n = len(xs)
    for step in range(1, max_steps + 1):
        errors = [w * x + b - y for x, y in zip(xs, ys)]
        grad_w = 2 / n * sum(e * x for e, x in zip(errors, xs))
        grad_b = 2 / n * sum(errors)
        w, b = w - rate * grad_w, b - rate * grad_b
        if abs(grad_w) < 1e-6 and abs(grad_b) < 1e-6:
            break
    return step, w, b

mean = sum(size) / len(size)
std = (sum((x - mean) ** 2 for x in size) / len(size)) ** 0.5
scaled = [(x - mean) / std for x in size]

steps, w, b = fit(size, price, rate=8e-7)
print(f"raw square feet: {steps:6d} steps, price = {w:.4f} * size + {b:.2f}")
steps, w, b = fit(scaled, price, rate=0.1)
print(f"scaled feature:  {steps:6d} steps, price = {w / std:.4f} * size + {b - w * mean / std:.2f}")
```

Output:

```text
raw square feet: 100000 steps, price = 0.0490 * size + 0.19
scaled feature:      84 steps, price = 0.0396 * size + 10.80
```

With raw values the run gave up after 100,000 steps with a wrong line. With a scaled input, 84 steps found the right one.

**The chain rule as a program.** This is automatic differentiation in miniature.

```python
class Value:
    """A number that remembers how it was made, so slopes can flow backwards."""
    def __init__(self, data, parents=()):
        self.data, self.grad, self.parents = data, 0.0, parents

    def __add__(self, other):
        return Value(self.data + other.data, ((self, 1.0), (other, 1.0)))

    def __mul__(self, other):
        return Value(self.data * other.data, ((self, other.data), (other, self.data)))

    def backward(self):
        order, seen = [], set()
        def visit(v):
            if v not in seen:
                seen.add(v)
                for parent, _ in v.parents:
                    visit(parent)
                order.append(v)
        visit(self)
        self.grad = 1.0
        for v in reversed(order):
            for parent, local in v.parents:
                parent.grad += v.grad * local        # chain rule; paths add up

w, x, b = Value(2.0), Value(3.0), Value(1.0)
prediction = w * x + b
error = prediction + Value(-10.0)
loss = error * error
loss.backward()
print(f"loss = {loss.data}, d/dw = {w.grad}, d/dx = {x.grad}, d/db = {b.grad}")

def f(w_value):                         # check one of them by nudging w
    return (w_value * 3 + 1 - 10) ** 2
print(f"numerical d/dw = {(f(2.0001) - f(1.9999)) / 0.0002:.4f}")
```

Output:

```text
loss = 9.0, d/dw = -18.0, d/dx = -12.0, d/db = -6.0
numerical d/dw = -18.0000
```

**A constraint, handled by projection.** Get close to the point (3, 2) while keeping `x + y` at most 3.

```python
x = y = 0.0
for _ in range(200):
    x -= 0.1 * 2 * (x - 3)              # ordinary gradient step
    y -= 0.1 * 2 * (y - 2)
    excess = x + y - 3
    if excess > 0:                      # broke the rule: project back onto the line
        x -= excess / 2
        y -= excess / 2
print(f"best allowed point: ({x:.3f}, {y:.3f}), x + y = {x + y:.3f}")
```

Output:

```text
best allowed point: (2.000, 1.000), x + y = 3.000
```

## Where it is used

- **Machine learning.** Training is optimisation of a loss. See [linear models](../07_ai_and_machine_learning/linear_models.md) and [training deep networks](../07_ai_and_machine_learning/training_deep_networks.md).
- **Graphics and games.** Fitting curves, physics steps and camera smoothing use derivatives.
- **Control.** A controller that holds a temperature or a drone steady uses the error, its integral and its rate of change.
- **Operations research.** Routing, scheduling and pricing are optimisation with constraints.
- **Systems tuning.** Autoscalers and congestion control adjust a setting step by step from a measured signal, which is the same idea with a noisy slope.

## Choices and trade-offs

| Method | Good for | Weak point |
|---|---|---|
| Plain gradient descent | Small, well-scaled, smooth problems | Slow in narrow valleys |
| SGD with momentum | Large data, when you can tune the schedule | Needs a good learning rate |
| Adam and AdamW | A strong default for deep networks | More memory, and not always the best final result |
| Newton and quasi-Newton (L-BFGS) | Smooth problems with modest size, few steps | Curvature information is costly to build and noisy with mini-batches |
| Linear or convex solver | Problems you can write in that form | Modelling effort |
| Random or Bayesian search | Settings with no usable gradient, such as config flags | Many trials, poor in high dimensions |

Before reaching for a clever optimiser, ask whether the problem is convex, whether the features are on similar scales, and whether a closed formula or a standard solver already exists.

## Common mistakes

1. **Blaming the model when the learning rate is wrong.** A loss that rises or becomes `nan` usually means steps too large. A flat loss may mean steps too small, or no gradient at all.
2. **Skipping feature scaling.** One column in thousands and one below 1 make a narrow valley.
3. **Forgetting to reset gradients.** PyTorch adds new gradients to old ones until you clear them.
4. **Optimising the training loss only.** A perfect fit to the training data can be worse on new data. See [model evaluation](../07_ai_and_machine_learning/model_evaluation.md).
5. **Treating one run as the answer.** On non-convex problems, different starting points and batch orders give different results. Fix the seed to debug, vary it to judge.
6. **Optimising the wrong number.** An optimiser is very good at exploiting a badly chosen objective.

## What strong engineers know

- **Overfit one batch first.** Before a long training run, check that the model can drive the loss near zero on a handful of examples. If it cannot, you have a bug, not a tuning problem.
- **Check gradients numerically.** When you write your own derivative, compare it with a two-sided nudge on a few values. It takes minutes and catches silent sign errors.
- **The learning rate and its schedule matter most.** Warm up from a small value, then decay. Tune this before anything exotic.
- **Curvature explains most trouble.** How fast the slope itself changes, and how unequal that is across directions, sets the largest safe step. Momentum, Adam, normalisation layers and feature scaling all fight the same problem.
- **In many dimensions, flat regions and saddle points are common.** A small gradient does not prove you found a minimum.

## Practice

1. **Plot by print (30 min).** Change the rate in the bowl example from 0.1 to 1.0 in steps of 0.1 and print each step. *Done when* you can say which rates converge, which oscillate and why 1.0 never settles.
2. **Extend the autograd (2 hours).** Add subtraction, powers and `tanh` to `Value`. *Done when* every derivative agrees with the numerical check to four decimal places.
3. **Train logistic regression from scratch (3 hours).** Use mini-batches and compare with and without feature scaling. *Done when* you can show both loss curves and explain the difference.

## Check yourself

<details><summary>1. The gradient at your current point is (4, -3). Which way do you step?</summary>

Against it: in the direction (-4, 3). With learning rate 0.1 the change is (-0.4, 0.3).
</details>

<details><summary>2. Your loss goes 2.3, 5.1, 40, nan. First thing to try?</summary>

Lower the learning rate, for example by ten times. Also check the input data for huge or missing values.
</details>

<details><summary>3. Why is one backward pass enough for millions of parameters?</summary>

The chain rule shares work. Each intermediate result's derivative is computed once, starting from the single output, and reused for everything that fed into it.
</details>

<details><summary>4. Does a zero gradient mean you are at the best point?</summary>

No. It may be a local minimum, a maximum or a saddle. Only for a convex function does it guarantee the global minimum.
</details>

<details><summary>5. Why does a mini-batch gradient still work if it is noisy?</summary>

On average, over random batches, it points the same way as the full gradient. You get many more updates for the same computation.
</details>

## Watch and read

- [The essence of calculus](https://www.youtube.com/watch?v=WUvTyaaNkzM), 3Blue1Brown. Derivatives and integrals as pictures.
- [Gradient descent, how neural networks learn](https://www.youtube.com/watch?v=IHZwWFHWa-w), 3Blue1Brown. The idea on a network that reads digits.
- [The spelled-out intro to neural networks and backpropagation](https://www.youtube.com/watch?v=VMj-3S1tku0), Andrej Karpathy. Builds automatic differentiation from zero.
- [Why Momentum Really Works](https://distill.pub/2017/momentum/), Gabriel Goh, Distill. Interactive, with sliders to try.

## Sources

Checked December 2026.

- [Boyd and Vandenberghe, Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/) (free book: convexity, constraints, Lagrange multipliers)
- [Kingma and Ba, Adam: A Method for Stochastic Optimization](https://arxiv.org/abs/1412.6980) (the Adam algorithm)
- [PyTorch documentation: torch.optim.Adam](https://docs.pytorch.org/docs/main/generated/torch.optim.Adam.html) (default settings)
- [Gabriel Goh, Why Momentum Really Works](https://distill.pub/2017/momentum/) (momentum on quadratic valleys)

_Last reviewed: 2026-12_
