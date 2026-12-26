# Training deep networks

> The practical craft of getting a large network to learn: how big a step to take, how to keep numbers in range, how to split the work and how to read what the curves say.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L3 → L4 | 30 minutes | [Neural networks](neural_networks.md), [Calculus and optimisation](../03_cs_core/calculus_and_optimization.md) | [DLR304](../../03_majors/deep_learning/year_3/DLR304_training_deep_networks_optimization/README.md), [MLE402](../../03_majors/machine_learning_engineering/year_4/MLE402_distributed_training_and_large_scale_ml/README.md) |

## What it is and why it exists

[Backpropagation](neural_networks.md) tells you which way to move each weight. It does not tell you how far to move, what to do when the signal fades after fifty layers, or how to train a model that does not fit on one device.

Try to train a deep network with only the textbook rule and several things can happen. The loss becomes `NaN` (not a number) in the first minute. Or it falls a little and then stays flat for a day. Or training works, but the model is poor on new data. Or the run would take three months on one machine.

A set of tools solves these problems. Three words come up everywhere:

- **Step (or iteration):** one update of the weights from one batch of examples.
- **Epoch:** one full pass over the training data.
- **Hyperparameter:** a setting you choose, such as the learning rate. Training does not learn it.

## How it works

### One training step

```mermaid
flowchart LR
    B["Load a batch"] --> F["Forward pass in mixed precision"]
    F --> L["Loss"]
    L --> G["Backward pass: gradients"]
    G --> C["Clip very large gradients"]
    C --> O["Optimiser updates the weights"]
    O --> S["Schedule sets the next learning rate"]
    S --> V["Every few hundred steps: validate and save a checkpoint"]
    V --> B
```

A **checkpoint** is a saved copy of the weights, optimiser state and step number. It lets you resume after a crash, which on long runs is a normal event.

### Optimisers: how to use the gradient

Plain **gradient descent** subtracts the gradient times the **learning rate**. **Stochastic gradient descent (SGD)** does this with a small random batch instead of all the data. The gradient is noisier but far cheaper.

The weakness is shape. Imagine a long narrow valley: steep across, gently sloping along. A rate small enough not to bounce across the valley is too small to move along it.

| Optimiser | Idea | Typical use |
|---|---|---|
| SGD | Step against the gradient | Simple, little memory |
| SGD with momentum | Keep a running velocity, so steady directions build up and zig-zags cancel | Classic choice for image models |
| Adam | Momentum, plus a separate step size for each weight based on its recent gradient sizes | Good results with little tuning |
| AdamW | Adam with weight decay applied separately from the gradient | Common default for transformers |
| Muon | Makes each weight matrix update more balanced across directions | Newer. Its authors report about 2x the efficiency of AdamW in LLM pretraining |

**Weight decay** shrinks every weight a little at each step, which discourages large weights. Loshchilov and Hutter showed that adding it to the loss is not the same as decaying the weights directly once the optimiser is adaptive. AdamW does the direct version.

Adam keeps two extra numbers for every weight. That matters when you count GPU memory.

### Learning-rate schedules

The learning rate is usually the most important setting. It also does not need to stay fixed.

- **Warmup:** start near zero and rise over the first few hundred or thousand steps. Early gradients are unreliable, and a full-size step can wreck the starting weights.
- **Decay:** lower the rate later, so the weights settle. A **cosine** schedule, which follows half a cosine curve down, is a common choice.
- **Batch size:** a bigger batch gives a less noisy gradient, so it can often take a bigger step. Goyal and others scaled the rate in proportion to batch size, with warmup, to train an image model with very large batches. Treat this as a starting point, not a law.

### Normalisation

**Normalisation** rescales the numbers inside the network so that their mean and spread stay in a sensible range. Then each layer learns from inputs that do not drift wildly.

| Method | Averages over | Typical use |
|---|---|---|
| Batch normalisation | The same channel across the examples in a batch | Convolutional image models |
| Layer normalisation | All features of one example | Transformers |
| RMSNorm | Like layer norm, but only divides by the root mean square | Many language models |

Batch normalisation behaves differently in training and in testing, because at test time it uses stored averages. Very small batches make those averages noisy. Layer normalisation has neither problem.

### Residual connections

In a **residual connection**, a block adds its result to its input: `output = x + block(x)`. The block only has to learn a correction.

This also helps the backward pass. The gradient has a direct path through the addition, so it can reach early layers without shrinking at every block. He and others used this idea to train image networks with 152 layers. Transformers use it around every block, usually with the normalisation *inside* the block (**pre-norm**), which Xiong and others showed makes training more stable than the original order.

### Regularisation: doing well on new data

**Regularisation** means anything that reduces overfitting, which is learning the training examples instead of the pattern.

- **More data and augmentation** (flips, crops, noise). Usually the strongest.
- **Dropout:** zero a random fraction of activations during training.
- **Weight decay**, as above.
- **Early stopping:** keep the best checkpoint on validation data.

### Mixed precision

A Python float has 64 bits. Deep learning uses 32 bits (**float32**) by default, and **mixed precision** does much of the work in 16 bits. This saves memory and is faster on hardware built for it.

| Type | Bits for exponent / fraction | What it means |
|---|---|---|
| float32 | 8 / 23 | Wide range, about 7 decimal digits |
| float16 | 5 / 10 | Narrow range: tiny gradients become zero |
| bfloat16 | 8 / 7 | Same range as float32, fewer digits |

With float16 you use **loss scaling**: multiply the loss by a large number, so that gradients are large enough to survive, then divide before updating. With bfloat16 this is usually unnecessary. In both cases, sensitive steps such as large sums stay in float32, and the optimiser keeps a float32 copy of the weights or an equivalent.

### Distributed training

When one device is too slow or too small, you split the work. There are four main ways.

| Method | What is split | Use when |
|---|---|---|
| Data parallel | The batch. Every device holds the whole model | The model fits on one device |
| Sharded data parallel (ZeRO, FSDP) | Also the weights, gradients and optimiser state | The training state does not fit |
| Tensor parallel | Individual matrix multiplications | Single layers are too large |
| Pipeline parallel | Groups of layers, one group per device | The model is very deep |

Large runs combine several. Data parallelism is the base:

```mermaid
sequenceDiagram
    participant A as Device 1
    participant B as Device 2
    A->>A: forward and backward on shard 1
    B->>B: forward and backward on shard 2
    A->>B: all-reduce: exchange gradients
    B->>A: both now hold the same average
    A->>A: same optimiser step
    B->>B: same optimiser step
```

**All-reduce** is a network operation that combines a value from every device and gives all of them the result. It happens every step, so the network between devices can set the speed of the whole job.

## Worked example

**Optimisers in a narrow valley.** The function below is 50 times steeper in one direction than the other. Each method gets 100 steps.

```python
import math

def grad(x, y):                      # loss = 0.5 * (x*x + 50*y*y): steep in y, flat in x
    return x, 50 * y

def loss(x, y):
    return 0.5 * (x * x + 50 * y * y)

def sgd(lr, steps=100):
    x, y = 10.0, 1.0
    for _ in range(steps):
        gx, gy = grad(x, y)
        x, y = x - lr * gx, y - lr * gy
    return loss(x, y)

def momentum(lr, beta=0.9, steps=100):
    x, y, vx, vy = 10.0, 1.0, 0.0, 0.0
    for _ in range(steps):
        gx, gy = grad(x, y)
        vx, vy = beta * vx + gx, beta * vy + gy
        x, y = x - lr * vx, y - lr * vy
    return loss(x, y)

def adam(lr, b1=0.9, b2=0.999, steps=100):
    p, m, v = [10.0, 1.0], [0.0, 0.0], [0.0, 0.0]
    for t in range(1, steps + 1):
        for i, g in enumerate(grad(*p)):
            m[i] = b1 * m[i] + (1 - b1) * g              # running average of the gradient
            v[i] = b2 * v[i] + (1 - b2) * g * g          # running average of its square
            step = (m[i] / (1 - b1 ** t)) / (math.sqrt(v[i] / (1 - b2 ** t)) + 1e-8)
            p[i] -= lr * step
    return loss(*p)

print(f"starting loss            {loss(10.0, 1.0):.4f}")
print(f"SGD, rate 0.035          {sgd(0.035):.4f}")
print(f"SGD, rate 0.041          {sgd(0.041):.1e}")
print(f"momentum, rate 0.02      {momentum(0.02):.4f}")
print(f"Adam, rate 0.3           {adam(0.3):.4f}")
```

Output:

```text
starting loss            75.0000
SGD, rate 0.035          0.0402
SGD, rate 0.041          4.3e+05
momentum, rate 0.02      0.0009
Adam, rate 0.3           0.0014
```

SGD goes from useful to exploding with a small change of rate. The limit here is 2 divided by the steepest curvature, 2 / 50 = 0.04. Momentum and Adam cope much better with the two different slopes. This is a toy, not a ranking.

**Why float16 needs loss scaling.** Needs numpy.

```python
import numpy as np

tiny = 1e-8                                   # a small but real gradient
print(f"as float32:              {np.float32(tiny):.1e}")
print(f"as float16:              {np.float16(tiny):.1e}")
scale = 65536.0
stored = np.float16(tiny * scale)             # scale the loss, so gradients scale too
print(f"scaled, then float16:    {stored:.4e}")
print(f"unscaled in float32:     {np.float32(stored) / scale:.3e}")
print(f"float16 overflows at:    {np.finfo(np.float16).max:.0f}")
```

Output:

```text
as float32:              1.0e-08
as float16:              0.0e+00
scaled, then float16:    6.5517e-04
unscaled in float32:     9.997e-09
float16 overflows at:    65504
```

Without scaling the gradient is simply gone. If the scale is too large, values overflow instead. PyTorch's `GradScaler` adjusts the scale by itself and skips a step that contains infinities.

**Data parallelism is just averaging, with one catch.**

```python
import random

rng = random.Random(0)
data = [(x, 3 * x + rng.gauss(0, 0.5)) for x in [rng.uniform(-1, 1) for _ in range(12)]]

def gradient(w, batch):                       # d/dw of mean squared error for y = w * x
    return sum(2 * (w * x - y) * x for x, y in batch) / len(batch)

w = 0.0
print(f"one big batch of 12:           {gradient(w, data):.6f}")

equal = [data[0:4], data[4:8], data[8:12]]    # three workers, 4 examples each
grads = [gradient(w, shard) for shard in equal]
print(f"average of 3 equal workers:    {sum(grads) / 3:.6f}")

uneven = [data[0:2], data[2:4], data[4:12]]   # shards of 2, 2 and 8
grads = [gradient(w, shard) for shard in uneven]
print(f"plain average, uneven shards:  {sum(grads) / 3:.6f}")
weighted = sum(g * len(s) for g, s in zip(grads, uneven)) / len(data)
print(f"weighted by shard size:        {weighted:.6f}")
```

Output:

```text
one big batch of 12:           -1.421523
average of 3 equal workers:    -1.421523
plain average, uneven shards:  -1.579035
weighted by shard size:        -1.421523
```

The same rule applies to **gradient accumulation**, where one device runs several small batches and adds up the gradients before one step. It imitates a large batch when memory is short.

**The loop in PyTorch**, following its mixed precision guide. It needs `torch` and a GPU, so there is no output.

```python
import torch

optimiser = torch.optim.AdamW(model.parameters(), lr=3e-4, weight_decay=0.1)   # example values
scaler = torch.amp.GradScaler("cuda")

for inputs, targets in loader:
    optimiser.zero_grad()
    with torch.autocast(device_type="cuda", dtype=torch.float16):
        loss = loss_fn(model(inputs.cuda()), targets.cuda())
    scaler.scale(loss).backward()
    scaler.unscale_(optimiser)                                  # back to true gradient sizes
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)     # cap the total gradient length
    scaler.step(optimiser)
    scaler.update()
```

To use several GPUs, PyTorch wraps the model in `DistributedDataParallel` and gives each process its own slice of data with `DistributedSampler`. For sharded training, its `fully_shard` function (FSDP2) splits the parameters across devices.

### Reading loss curves

Plot training loss and validation loss against step, and compare.

| What you see | Likely cause | First thing to try |
|---|---|---|
| Loss is `NaN` or jumps upward | Rate too high, bad data, overflow | Lower the rate, clip gradients, check inputs |
| Training loss rises steadily | A bug, or a rate far too high | Test on a tiny fixed batch |
| Both losses high and flat | Model cannot learn: rate too low, bug, too small a model | Raise the rate, check labels |
| Training falls, validation rises | Overfitting | More data, more regularisation, stop earlier |
| Validation lower than training | Dropout is on in training, or the validation set is easier or leaked | Evaluate both the same way, check for leaks |
| Very noisy | Batch too small, or rate too high late on | Bigger batch, decay the rate |
| Still falling at the end | The run was too short | Train longer |

## Where it is used

- **Every deep model:** vision, speech, recommendation and [language models](large_language_models.md).
- **[Fine-tuning](fine_tuning_and_small_models.md):** the same loop with a pretrained start and a much lower rate.
- **Large clusters:** big language models need several forms of parallelism at once.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Larger batch | Faster use of hardware, smoother gradients | More memory, may need retuning, sometimes worse generalisation |
| Gradient accumulation | A large effective batch on a small device | Slower per update |
| Gradient checkpointing | Much less memory | Extra compute to redo parts of the forward pass |
| float16 instead of bfloat16 | More precision digits | Needs loss scaling, can overflow |
| Sharding the model state | Fits bigger models | More communication, more complex checkpoints |
| Starting from a pretrained model | Far less data and time | Its licence, size and habits |

For many products, do not train from scratch. Use a pretrained model, or [boosted trees](trees_and_ensembles.md) for tables.

## Common mistakes

1. **Tuning many things at once.** You will not know which change helped. Change one, keep a log of each run.
2. **Comparing runs with one random seed.** Two seeds of the same setup can differ by more than your "improvement". Repeat before you claim a gain.
3. **Watching only training loss.** It can fall forever while the model gets worse on new data.
4. **Tuning on the test set.** Choose settings on validation data. Touch the test set once, at the end.
5. **Forgetting state in checkpoints.** Saving only weights means a resumed run has an empty optimiser and the wrong learning rate.
6. **Feeding the GPU too slowly.** If the data loader cannot keep up, an expensive device sits idle. Check utilisation before buying more.

## What strong engineers know

- **The data pipeline deserves the first look.** Print real batches as the model sees them, decoded back to text or pictures. Wrong labels, broken tokenisation and leaked answers are invisible in a loss curve.
- **A schedule is part of the result.** A cosine run stopped halfway is not the same as a run planned to be half as long. Compare methods with the same total steps and the same effort at tuning.
- **Know the expected starting loss.** A classifier over N balanced classes that knows nothing should start near ln(N). A very different first value points to a bug in initialisation or labels.
- **Budget memory before you run.** Weights, gradients, optimiser state and saved activations all take space. With Adam, the training state is several times the size of the model, which is why sharding exists.
- **Scale changes the failures.** On many devices, one slow or broken machine stalls every step, because all of them wait at the all-reduce. Frequent checkpoints and health checks are part of the training code.

## Practice

1. **Map the edge (30 min).** In the valley program, try SGD rates from 0.001 to 0.05 and record the final loss. *Done when* you can show where it starts to explode and explain the number.
2. **Add a schedule (1 hour).** Give the momentum function warmup for 10 steps and then cosine decay. *Done when* you have a text table comparing it with the fixed rate at 50, 100 and 200 steps.
3. **Break a real run (half a day).** Train a small network on handwritten digits, on a CPU. Make three runs that fail on purpose: rate too high, no shuffling on sorted labels, and tiny training set. *Done when* each has a saved loss plot and two lines on how you would recognise it again.

## Check yourself

<details><summary>1. Why does warmup help?</summary>

At the start the weights are random and gradient statistics are unreliable. Small first steps avoid throwing the model into a bad region while the optimiser's running averages settle.
</details>

<details><summary>2. Why does a residual connection help gradients?</summary>

The addition passes the gradient straight to the block's input, in addition to the path through the block. It does not have to survive every layer's multiplication.
</details>

<details><summary>3. You use float16 and some layers never change. What may be happening?</summary>

Their gradients are too small for float16 and round to zero. Use loss scaling, or bfloat16 if the hardware supports it.
</details>

<details><summary>4. A model fits on one GPU but training is too slow. Which parallelism do you try first?</summary>

Data parallelism. It is the simplest: each device runs the whole model on part of the batch and gradients are averaged.
</details>

<details><summary>5. Training loss is 0.02 and validation loss is 1.4 and rising. What do you do?</summary>

The model is overfitting. Get more or augmented data, add regularisation, use a smaller or pretrained model, and keep the checkpoint from before validation turned upward. Also check that the two sets come from the same distribution.
</details>

## Watch and read

- [Gradient descent, how neural networks learn](https://www.youtube.com/watch?v=IHZwWFHWa-w), 3Blue1Brown. The picture of a loss surface behind every optimiser.
- [Let's build GPT: from scratch, in code, spelled out](https://www.youtube.com/watch?v=kCc8FmEb1nY), Andrej Karpathy. A real training loop, with residuals, layer norm and dropout added one at a time.
- [Deep Learning Tuning Playbook](https://github.com/google-research/tuning_playbook). A careful, practical method for choosing settings and reading curves.

## Sources

Checked December 2026.

- [Deep Learning Tuning Playbook](https://github.com/google-research/tuning_playbook) (training curves)
- [Loshchilov and Hutter, Decoupled weight decay regularization](https://arxiv.org/abs/1711.05101) (AdamW)
- [Liu and others, Muon is scalable for LLM training](https://arxiv.org/abs/2502.16982) (authors' efficiency claim, 2025)
- [Goyal and others, 2017](https://arxiv.org/abs/1706.02677) (large batches, warmup)
- [Ioffe and Szegedy, Batch normalization](https://arxiv.org/abs/1502.03167), [Ba and others, Layer normalization](https://arxiv.org/abs/1607.06450)
- [He and others, Deep residual learning](https://arxiv.org/abs/1512.03385), [Xiong and others, Layer normalization in the transformer](https://arxiv.org/abs/2002.04745)
- [Srivastava and others, Dropout, JMLR 2014](https://jmlr.org/papers/v15/srivastava14a.html)
- [Micikevicius and others, Mixed precision training](https://arxiv.org/abs/1710.03740) (loss scaling)
- [PyTorch: tensor attributes](https://docs.pytorch.org/docs/2.16/tensor_attributes.html) (float16 and bfloat16 bits)
- [PyTorch: automatic mixed precision examples](https://docs.pytorch.org/docs/2.16/notes/amp_examples.html) (the loop)
- [PyTorch: multi-GPU training with DDP](https://docs.pytorch.org/tutorials/beginner/ddp_series_multigpu.html), [fully_shard](https://docs.pytorch.org/docs/main/distributed.fsdp.fully_shard.html)
- [Rajbhandari and others, ZeRO](https://arxiv.org/abs/1910.02054) (sharding the training state)

_Last reviewed: 2026-12_
