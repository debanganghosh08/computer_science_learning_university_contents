# Neural networks and backpropagation

> Stacks of simple weighted sums with a bend after each one, trained by working out how much every weight contributed to the error.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [Linear models](linear_models.md), [Calculus and optimisation](../03_cs_core/calculus_and_optimization.md) | [DLR301](../../03_majors/deep_learning/year_3/DLR301_neural_networks_from_scratch_autograd/README.md) |

## What it is and why it exists

A [linear model](linear_models.md) draws one straight boundary. Now consider **XOR** ("exclusive or"): the answer is yes when exactly one of two inputs is on.

| a | b | a XOR b |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Plot the four points and try to separate the 1s from the 0s with one straight line. You cannot. You could invent a new input by hand, but for photos or speech nobody knows which inputs to invent.

A **neural network** learns those new inputs itself. Early layers turn the raw input into more useful numbers, and the last layer does something close to linear or logistic regression on them. A 1986 paper by Rumelhart, Hinton and Williams made **backpropagation** the well-known way to train the hidden layers.

## How it works

### Neurons, layers and activations

A **neuron** multiplies each input by a weight, adds a **bias** (a constant), and passes the result through an **activation function**:

`output = f(w1·x1 + w2·x2 + ... + b)`

A **layer** is many neurons reading the same inputs. Its weights form a matrix, so a whole layer is one matrix multiplication followed by `f`. A network of fully connected layers is called a **multilayer perceptron (MLP)**. Layers between input and output are **hidden**.

The activation must be **non-linear**. Without it, two layers multiply out to a single matrix, and the deep network is just a linear model.

| Activation | Formula | Typical use |
|---|---|---|
| Sigmoid | 1 / (1 + e^(−z)), from 0 to 1 | Output for one yes or no probability |
| Tanh | From −1 to 1, centred on 0 | Small networks, some recurrent ones |
| ReLU | max(0, z) | Common default in hidden layers |
| GELU, SiLU | Smooth versions of ReLU | Transformers and many recent models |
| Softmax | Turns a list of scores into probabilities that sum to 1 | Output for choosing one of many classes |

### Forward, then backward

```mermaid
flowchart LR
    X["Inputs"] --> H["Hidden layer: weights, bias, activation"]
    H --> O["Output layer"]
    O --> L["Loss: how wrong"]
    L -.->|"backward: gradient for each weight"| O
    O -.-> H
    L --> U["Update: weight = weight - rate x gradient"]
```

The **forward pass** computes the output and the loss. Training then needs one number for every weight: if this weight grows a little, how much does the loss change? That is its **gradient**.

You could nudge each weight in turn and run the network again. With a million weights that is a million forward passes per step. **Backpropagation** gets all of them in one backward sweep, at roughly the cost of a couple of forward passes.

It is the **chain rule** from calculus, applied in order. Each operation knows only its **local slope**: how its output changes with each input. Starting at the loss with a gradient of 1, pass it backwards and multiply by the local slope at each step. When a value was used in several places, add the gradients from all of them.

### Autograd

Frameworks do this for you. As your code computes, they record each operation in a graph. Calling "backward" walks that graph in reverse. This is **automatic differentiation**, and it is exact up to floating point rounding, unlike the nudge method.

### Starting weights

If all weights start at zero, every neuron in a layer computes the same thing and receives the same gradient, so they stay identical for ever. Random starting values break the tie. Their **size** matters too. Each layer multiplies the signal, so a factor slightly below or above 1 compounds over many layers. **Xavier** (Glorot) initialisation chooses the spread from the layer width to keep the signal steady. **He** initialisation doubles the variance for ReLU, because ReLU sets about half the values to zero.

## Worked example

**An autograd engine in a few dozen lines, then XOR.** Each `Num` remembers its inputs and the local slope towards each.

```python
import math
import random

class Num:
    """A number that remembers how it was made."""
    def __init__(self, value, parents=()):
        self.value, self.parents, self.grad = value, parents, 0.0     # parents: (input, local slope)

    def __add__(self, other):
        other = other if isinstance(other, Num) else Num(other)
        return Num(self.value + other.value, ((self, 1.0), (other, 1.0)))

    def __mul__(self, other):
        other = other if isinstance(other, Num) else Num(other)
        return Num(self.value * other.value, ((self, other.value), (other, self.value)))

    def tanh(self):
        t = math.tanh(self.value)
        return Num(t, ((self, 1 - t * t),))

    def backward(self):
        order, seen = [], set()
        def visit(node):                          # list every node after its inputs
            if node not in seen:
                seen.add(node)
                for parent, _ in node.parents:
                    visit(parent)
                order.append(node)
        visit(self)
        self.grad = 1.0
        for node in reversed(order):              # from the output back to the inputs
            for parent, slope in node.parents:
                parent.grad += node.grad * slope  # chain rule; += because paths add up

# check one gradient against a tiny nudge
w, x, b = Num(0.5), Num(2.0), Num(-0.3)
(w * x + b).tanh().backward()
nudge = (math.tanh((0.5 + 1e-6) * 2 - 0.3) - math.tanh((0.5 - 1e-6) * 2 - 0.3)) / 2e-6
print(f"dy/dw: backprop {w.grad:.6f}, nudge test {nudge:.6f}")

rng = random.Random(1)
def weight():
    return Num(rng.uniform(-1, 1))

hidden = [[weight(), weight(), weight()] for _ in range(4)]     # 4 neurons: w1, w2, bias
output = [weight() for _ in range(5)]                           # 4 weights and a bias
params = [p for row in hidden for p in row] + output
data = [((0, 0), -1), ((0, 1), 1), ((1, 0), 1), ((1, 1), -1)]   # XOR, as -1 and 1

def network(a, c):
    h = [(u * a + v * c + bias).tanh() for u, v, bias in hidden]
    total = output[4]
    for out_weight, value in zip(output, h):
        total = total + out_weight * value
    return total.tanh()

for step in range(201):
    loss = Num(0.0)
    for (a, c), target in data:
        miss = network(a, c) + (-target)
        loss = loss + miss * miss
    for p in params:
        p.grad = 0.0                      # forget last step's gradients
    loss.backward()
    if step % 50 == 0:
        print(f"step {step:>3}: loss {loss.value:.4f}")
    for p in params:
        p.value -= 0.1 * p.grad           # gradient descent

for (a, c), target in data:
    print(f"{a} xor {c} -> {network(a, c).value:+.2f} (want {target:+d})")
```

Output:

```text
dy/dw: backprop 1.269479, nudge test 1.269479
step   0: loss 4.3126
step  50: loss 0.1010
step 100: loss 0.0295
step 150: loss 0.0161
step 200: loss 0.0108
0 xor 0 -> -0.96 (want -1)
0 xor 1 -> +0.95 (want +1)
1 xor 0 -> +0.94 (want +1)
1 xor 1 -> -0.94 (want -1)
```

Four ideas are enough for a working trainer: record, run forward, sweep backward, step downhill. Real frameworks do the same on whole arrays (**tensors**) instead of single numbers, so that a GPU can work on them in parallel.

**Why the starting size matters.** Needs numpy. A signal passes through 30 random layers, and we print its typical size.

```python
import numpy as np

def run(name, activation, scale):
    rng = np.random.default_rng(0)
    signal = rng.normal(size=(500, 256))
    sizes = []
    for _ in range(30):                                   # 30 layers, 256 wide, random weights
        W = rng.normal(0, scale, (256, 256))
        signal = activation(signal @ W)
        sizes.append(np.sqrt(np.mean(signal ** 2)))
    print(f"{name:<28}" + "".join(f"{sizes[i]:>10.1e}" for i in (0, 9, 29)))

relu = lambda z: np.maximum(z, 0)
print(f"{'typical size at layer':<28}{1:>10}{10:>10}{30:>10}")
run("tanh, weights too small", np.tanh, 0.01)
run("tanh, weights too large", np.tanh, 1.0)
run("tanh, Xavier: sqrt(1/n)", np.tanh, np.sqrt(1 / 256))
run("ReLU, sqrt(1/n)", relu, np.sqrt(1 / 256))
run("ReLU, He: sqrt(2/n)", relu, np.sqrt(2 / 256))
```

Output:

```text
typical size at layer                1        10        30
tanh, weights too small        1.6e-01   1.1e-08   1.2e-24
tanh, weights too large        9.8e-01   9.7e-01   9.7e-01
tanh, Xavier: sqrt(1/n)        6.3e-01   2.3e-01   1.2e-01
ReLU, sqrt(1/n)                7.1e-01   3.8e-02   4.4e-05
ReLU, He: sqrt(2/n)            1.0e+00   1.2e+00   1.4e+00
```

Too small and the signal vanishes. Too large and `tanh` is stuck near −1 or +1, where its slope is almost zero, so gradients barely flow. The **matched** choices keep the signal alive.

In PyTorch the whole XOR network is a few lines. It needs `torch`, so there is no output:

```python
import torch
from torch import nn

model = nn.Sequential(nn.Linear(2, 4), nn.Tanh(), nn.Linear(4, 1))
optimiser = torch.optim.SGD(model.parameters(), lr=0.1)
loss_fn = nn.BCEWithLogitsLoss()            # sigmoid + log loss, computed stably

for step in range(2000):
    optimiser.zero_grad()                   # gradients add up unless cleared
    loss = loss_fn(model(X), y)             # X: shape (4, 2), y: shape (4, 1), floats
    loss.backward()
    optimiser.step()
```

## Where it is used

- **Images:** classification, detection and segmentation. See [computer vision](computer_vision.md).
- **Language and code:** [transformers](transformers.md) are neural networks trained by this same loop.
- **Speech:** recognition and synthesis.
- **Recommendation:** learned vectors for users and items, followed by MLP rankers.
- **Science:** fast approximations of expensive simulations, and predicting molecular structure.

## Choices and trade-offs

| Choice | More of it gives | And costs |
|---|---|---|
| Width (neurons per layer) | Capacity | Memory and compute grow with its square in dense layers |
| Depth (layers) | Features built from features | Harder training without the tools in [training deep networks](training_deep_networks.md) |
| Special structure (convolution, attention) | Much better use of data on images or text | Less general |
| A pretrained model | Good results with little data | Size, licence and whatever it learned from |

In theory one wide hidden layer can approximate any continuous function on a bounded region. The theory does not say that training will find it, or that the layer will be a sensible size. In practice depth is more efficient.

For plain tables, try [boosted trees](trees_and_ensembles.md) before a network.

## Common mistakes

1. **Forgetting to clear gradients.** Most frameworks add new gradients to old ones. The loss then behaves strangely.
2. **Applying softmax or sigmoid twice.** Many loss functions expect raw scores (**logits**) and apply it inside. Check the documentation.
3. **Unscaled inputs.** Pixels from 0 to 255 push activations into flat regions. Normalise them.
4. **Training and evaluation modes.** Dropout and batch normalisation behave differently in each. Switch the model to evaluation mode before testing.
5. **Silent shape errors.** A target of shape `(n,)` against an output of shape `(n, 1)` can broadcast to `(n, n)` and train on nonsense. Assert shapes.

## What strong engineers know

- **First overfit one small batch.** A correct setup can drive the loss on a handful of examples to nearly zero. If it cannot, there is a bug, and no amount of data or tuning will help.
- **Training memory is mostly about saved activations.** The backward pass needs values from the forward pass, so memory grows with batch size and depth. **Gradient checkpointing** stores fewer and recomputes the rest, trading time for memory.
- **Gradients can tell you what is broken.** Print their size per layer. Near zero in early layers means vanishing; huge or `NaN` means exploding or a numerical error such as `log(0)`.
- **Backpropagation is about a graph, not about neurons.** Anything built from differentiable operations can be trained this way, including a physics simulator or an image filter.
- **A network answers confidently on inputs it has never seen anything like.** A high softmax score is not a measure of knowing. Check [calibration](model_evaluation.md) and plan for unfamiliar input.

## Practice

1. **Break the activation (20 min).** In the XOR program, make `tanh` return its input with slope 1. *Done when* the loss stops falling well above zero and you can say why.
2. **Extend the engine (2 hours).** Add `exp` and `log`, then train with sigmoid and log loss. *Done when* your gradients match nudge tests to four decimals.
3. **Digits from scratch (a weekend).** Using numpy only, train a one-hidden-layer network on a small set of handwritten digits. *Done when* test accuracy is above 90% and you can show the gradient check for one weight in each layer.

## Check yourself

<details><summary>1. Why does a network without activation functions not benefit from depth?</summary>

A composition of linear functions is linear. All the matrices multiply into one, so it can only draw straight boundaries.
</details>

<details><summary>2. Why is backpropagation far cheaper than nudging each weight?</summary>

Nudging needs a forward pass per weight. Backpropagation reuses the shared intermediate gradients and gets every weight's gradient in one backward pass.
</details>

<details><summary>3. In the engine, why is it `+=` and not `=` for gradients?</summary>

A value used in several places affects the loss through each of them. The total effect is the sum.
</details>

<details><summary>4. What goes wrong if all weights start at zero?</summary>

Neurons in a layer stay identical, since they get identical gradients. In many set-ups the gradients to early layers are also zero. The network cannot use its width.
</details>

<details><summary>5. Your loss is `NaN` after a few hundred steps. What do you check?</summary>

The learning rate, operations such as `log` or division near zero, bad values in the input data, and numerical range if you use reduced precision. Print gradient sizes and lower the rate.
</details>

## Watch and read

- [The spelled-out intro to neural networks and backpropagation: building micrograd](https://www.youtube.com/watch?v=VMj-3S1tku0), Andrej Karpathy. Builds an engine like the one above, slowly and completely. Watch this one.
- [Backpropagation, intuitively](https://www.youtube.com/watch?v=Ilg3gGewQ5U), 3Blue1Brown. What each gradient means, with pictures.
- [But what is a neural network?](https://www.youtube.com/watch?v=aircAruvnKk), 3Blue1Brown. Start here if neurons and layers are new.
- [Dive into Deep Learning](https://d2l.ai/chapter_multilayer-perceptrons/backprop.html). A free book with code.

## Sources

Checked December 2026.

- [Dive into Deep Learning: forward and backward propagation](https://d2l.ai/chapter_multilayer-perceptrons/backprop.html) (the two passes, cost, memory)
- [Dive into Deep Learning: numerical stability and initialization](https://d2l.ai/chapter_multilayer-perceptrons/numerical-stability-and-init.html) (vanishing and exploding, symmetry, Xavier)
- [He and others, 2015](https://arxiv.org/abs/1502.01852v1) (initialisation for ReLU networks)
- [PyTorch: autograd mechanics](https://docs.pytorch.org/docs/2.16/notes/autograd.html) (recording and replaying the graph)
- [Rumelhart, Hinton and Williams, Nature 323, 1986](https://www.doi.org/10.1038/323533A0) (backpropagation)

_Last reviewed: 2026-12_
