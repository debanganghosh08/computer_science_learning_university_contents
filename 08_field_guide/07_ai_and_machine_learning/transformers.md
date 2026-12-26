# Transformers and attention

> A network design in which every token can look back at other tokens and decide which of them matter. It is the base of today's language models and of much of vision and audio.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L3 → L4 | 30 minutes | [Neural networks](neural_networks.md), [Linear algebra](../03_cs_core/linear_algebra.md) | [DLR303](../../03_majors/deep_learning/year_3/DLR303_sequence_models_and_transformers/README.md) |

## What it is and why it exists

Read this sentence: "The trophy did not fit in the suitcase because **it** was too big." To know what "it" means, you must connect it to "trophy", several words earlier.

Older **recurrent networks** read one word at a time and squeezed everything seen so far into a fixed-size memory. Distant facts got lost, and the work could not be done in parallel, because each step waited for the one before.

The **Transformer**, introduced in the 2017 paper "Attention Is All You Need", removes the recurrence. Each position looks directly at other positions and pulls in what it needs. All positions are computed at once during training, which suits GPUs very well.

Two words first:

- **Token:** the unit the model reads. It may be a word, part of a word or punctuation. See [how language models are built](large_language_models.md) for how text is cut into tokens.
- **Embedding:** the list of numbers (a vector) that stands for a token. The numbers are learned.

## How it works

### The whole model

```mermaid
flowchart TD
    T["Token ids"] --> E["Embedding table: one vector per token"]
    E --> B1["Norm, then masked multi-head attention"]
    B1 -->|"add to input (residual)"| B2["Norm, then feed-forward network"]
    B2 -->|"add to input (residual)"| N["Repeat the block many times"]
    N --> F["Final norm and linear layer"]
    F --> P["A score for every token in the vocabulary"]
    P --> S["Softmax: probabilities for the next token"]
```

A block has two parts. **Attention** moves information between positions. The **feed-forward network** (a small two-layer network) processes each position on its own. [Residual connections and normalisation](training_deep_networks.md) make it possible to stack many blocks.

### Self-attention

Each token produces three vectors by multiplying its embedding by three learned matrices:

- **Query:** what am I looking for?
- **Key:** what do I contain, so that others can find me?
- **Value:** what do I hand over if someone picks me?

For one token, take the dot product of its query with every key. A large number means a good match. Turn the scores into weights that sum to 1 with softmax. The output is the weighted average of the values.

In one line: `Attention(Q, K, V) = softmax(Q Kᵀ / √d) V`, where `d` is the length of a key.

Why divide by `√d`? Dot products of long vectors tend to be large. Large scores make softmax put almost all weight on one item, and then gradients become tiny.

It is a **soft lookup**. A dictionary returns the value for the one matching key. Attention returns a blend of all values, weighted by how well each key matches.

### The causal mask

A language model learns to predict the next token. If a position could see later tokens, it would simply copy the answer. The **causal mask** sets the score for every future position to minus infinity, which softmax turns into a weight of zero.

A useful side effect: one training sentence of 100 tokens gives 100 predictions in a single forward pass.

### Multiple heads

One attention operation can track one kind of relation at a time. **Multi-head attention** runs several in parallel, each with its own smaller query, key and value matrices, then joins the results. One head might follow grammar, another might find the earlier mention of a name. These roles are learned, and most are not so tidy.

### Positions

Attention on its own does not know word order. Shuffle the input and the set of scores is just shuffled too. Position must be added.

- The original paper **added** a fixed pattern of sines and cosines to each embedding.
- Many models learn one vector per position.
- **RoPE** (rotary position embedding), now very common, **rotates** each query and key by an angle that depends on its position. The dot product then depends on how far apart the two tokens are.

### Cost, and the KV cache

With `n` tokens, attention compares every query with every earlier key. That is about `n²/2` comparisons per head per layer. Doubling the context makes this part about four times more work.

When **generating**, the model adds one token at a time. The keys and values of earlier tokens never change, because of the causal mask. So store them. This store is the **KV cache**. Each new token computes only its own query, key and value, and reads the rest.

### Variants you will meet

- **Grouped-query attention (GQA):** several query heads share one key and value head. This makes the KV cache much smaller with little quality loss.
- **FlashAttention:** computes exact attention while moving far less data in and out of GPU memory. It changes speed and memory use, not the result.
- **Mixture of experts (MoE):** replaces the single feed-forward network with many "experts" and a small **router** that sends each token to only a few. The model has many more parameters, but each token uses only a fraction of them.
- **Hybrid models:** some recent open-weight models mix full attention layers with cheaper **linear** ones, such as state space models like Mamba, whose cost grows in a straight line with length. This area was changing quickly in late 2026.

```mermaid
flowchart LR
    X["Token vector"] --> R["Router: scores each expert"]
    R -->|"chosen"| E1["Expert 2"]
    R -->|"chosen"| E2["Expert 5"]
    R -.->|"skipped"| E3["All other experts"]
    E1 --> M["Weighted sum"]
    E2 --> M
```

## Worked example

**Self-attention with a causal mask.** Needs numpy. The weights are random, so the pattern has no meaning yet. Look at its shape and at what the mask guarantees.

```python
import numpy as np

rng = np.random.default_rng(0)
words = ["the", "cat", "sat", "down"]
d_model, d_head = 8, 4
x = rng.normal(size=(len(words), d_model))           # one vector per token
W_q, W_k, W_v = (rng.normal(size=(d_model, d_head)) for _ in range(3))

def attention(x):
    q, k, v = x @ W_q, x @ W_k, x @ W_v
    scores = q @ k.T / np.sqrt(d_head)               # every query against every key
    future = np.triu(np.ones_like(scores, dtype=bool), k=1)
    scores[future] = -np.inf                         # causal mask: no looking ahead
    scores -= scores.max(axis=1, keepdims=True)
    weights = np.exp(scores) / np.exp(scores).sum(axis=1, keepdims=True)
    return weights, weights @ v

weights, out = attention(x)
print("weights (row = the token that is looking)")
for word, row in zip(words, weights):
    print(f"{word:>5} " + " ".join(f"{w:.2f}" for w in row))

changed = x.copy()
changed[3] = rng.normal(size=d_model)                # replace the last token
_, out2 = attention(changed)
print("earlier outputs unchanged:", np.allclose(out[:3], out2[:3]))
print("last output unchanged:    ", np.allclose(out[3], out2[3]))
```

Output:

```text
weights (row = the token that is looking)
  the 1.00 0.00 0.00 0.00
  cat 0.97 0.03 0.00 0.00
  sat 0.92 0.00 0.08 0.00
 down 0.01 0.25 0.08 0.66
earlier outputs unchanged: True
last output unchanged:     False
```

The zeros above the diagonal are the mask. Changing the last token left the first three outputs exactly as before. That fact is what makes caching safe.

**What the KV cache saves.** Generate 100 tokens through one attention head, with and without it.

```python
import math
import random

rng = random.Random(0)
D, N = 16, 100                                        # vector size, tokens generated

def matrix():
    return [[rng.gauss(0, 1) / math.sqrt(D) for _ in range(D)] for _ in range(D)]

W_q, W_k, W_v = matrix(), matrix(), matrix()
tokens = [[rng.gauss(0, 1) for _ in range(D)] for _ in range(N)]
work = {"projections": 0, "scores": 0}

def project(W, x):
    work["projections"] += 1
    return [sum(w * a for w, a in zip(row, x)) for row in W]

def attend(q, keys, values):
    work["scores"] += len(keys)
    s = [sum(a * b for a, b in zip(q, k)) / math.sqrt(D) for k in keys]
    top = max(s)
    e = [math.exp(v - top) for v in s]
    return [sum(w * v[i] for w, v in zip(e, values)) / sum(e) for i in range(D)]

def without_cache():
    for t in range(1, N + 1):                         # redo the whole prefix every step
        q = [project(W_q, x) for x in tokens[:t]]
        k = [project(W_k, x) for x in tokens[:t]]
        v = [project(W_v, x) for x in tokens[:t]]
        outputs = [attend(q[i], k[:i + 1], v[:i + 1]) for i in range(t)]
        yield outputs[-1]

def with_cache():
    keys, values = [], []                             # the KV cache
    for x in tokens:
        keys.append(project(W_k, x))
        values.append(project(W_v, x))
        yield attend(project(W_q, x), keys, values)

def measure(method):
    work.update(projections=0, scores=0)
    outputs = list(method())
    print(f"{method.__name__:<14}{work['projections']:>12,}{work['scores']:>14,}")
    return outputs

print(f"{'':<14}{'projections':>12}{'scores':>14}")
a, b = measure(without_cache), measure(with_cache)
same = all(math.isclose(p, q, abs_tol=1e-12) for x, y in zip(a, b) for p, q in zip(x, y))
print("same outputs:", same)
```

Output:

```text
               projections        scores
without_cache       15,150       171,700
with_cache             300         5,050
same outputs: True
```

Same answers, about 50 times fewer projections and 34 times fewer scores. The gap grows with length. The price is memory, worked out on the [inference and serving](inference_and_serving.md) page.

**Why rotation encodes relative position.** A two-number version of RoPE:

```python
import math

def rotate(vec, position, speed=0.3):                 # turn a 2-D vector by an angle set by position
    a = position * speed
    x, y = vec
    return (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a))

def score(q, k, q_pos, k_pos):
    q2, k2 = rotate(q, q_pos), rotate(k, k_pos)
    return q2[0] * k2[0] + q2[1] * k2[1]

q, k = (1.0, 0.5), (0.2, 0.9)
for q_pos, k_pos in [(5, 2), (105, 102), (1005, 1002), (5, 4)]:
    print(f"query at {q_pos:>4}, key at {k_pos:>4}: score {score(q, k, q_pos, k_pos):+.4f}")
```

Output:

```text
query at    5, key at    2: score +1.0307
query at  105, key at  102: score +1.0307
query at 1005, key at 1002: score +1.0307
query at    5, key at    4: score +0.8574
```

A gap of three tokens gives the same score anywhere in the text. A different gap gives a different score. Real RoPE applies this to many pairs of numbers, each with its own speed.

In PyTorch, attention with a causal mask is one call, `torch.nn.functional.scaled_dot_product_attention(q, k, v, is_causal=True)`. It picks a fast implementation when the hardware allows.

## Where it is used

- **Chat and code models.** These are mostly **decoder-only** Transformers: causal mask, next-token prediction. See [large language models](large_language_models.md).
- **Search and classification.** **Encoder-only** models read the whole text in both directions, without the mask, and produce embeddings. See [retrieval-augmented generation](retrieval_augmented_generation.md).
- **Translation and speech to text.** **Encoder-decoder** models add **cross-attention**, where the decoder's queries look at the encoder's keys and values.
- **Images.** A **vision transformer** cuts a picture into patches and treats each patch as a token. See [computer vision](computer_vision.md).
- **Image and video generation.** Many [diffusion models](generative_models.md) use a Transformer as their network.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Longer context | More text visible at once | Attention work grows with the square, KV cache grows in a line |
| More heads | More kinds of relation | Smaller size per head |
| Fewer key and value heads (GQA) | Smaller cache, faster generation | A little quality in some cases |
| Mixture of experts | More capacity for the same work per token | All experts must be in memory, harder to train and serve |
| Linear or hybrid layers | Long inputs become much cheaper | Exact recall of distant details can be weaker |

A Transformer is not always the answer. For small tabular data, [trees](trees_and_ensembles.md) usually do better. For a tiny device and a narrow signal, a small convolutional network may be enough.

## Common mistakes

1. **A wrong mask.** A model that can see the future shows a very low training loss and produces nonsense when generating. Test it as above: change a later token and check that earlier outputs do not move.
2. **Confusing padding masks and causal masks.** Batches with different lengths need both.
3. **Reading attention weights as an explanation.** They show where information was mixed in one head. They do not show why the model answered as it did.
4. **Assuming the longest context is used well.** A model that accepts a very long input may still miss facts buried in it. Test on your own data.
5. **Changing the tokeniser and keeping the weights.** Token ids index the embedding table. New ids mean wrong vectors.

## What strong engineers know

- **The bottleneck in generation is usually memory movement.** For each new token the weights and the cache must be read from memory, while the arithmetic per token is modest. That is why small caches, small weights and batching matter so much.
- **Most parameters sit in the feed-forward layers.** In a standard block the feed-forward part holds about twice as many weights as the attention matrices. MoE targets exactly this part.
- **Prompt prefixes can be reused.** Because earlier keys and values never depend on later tokens, a server can keep the cache for a shared system prompt. Put the fixed text first and the changing text last.
- **Tensor shapes are the real documentation.** Most bugs are a swapped axis that still runs. Write the shape, such as `(batch, heads, tokens, size)`, next to every line and assert it.
- **Much of the progress is in the same skeleton.** Norm placement, activation, position method and head layout have changed, but a 2017 reader would still recognise the block. Learn the skeleton well and new papers become small diffs.

## Practice

1. **Add heads (45 min).** Extend the numpy code to two heads of size 4 and an output matrix. *Done when* the output has shape `(4, 8)` and the causal test still passes.
2. **Remove the scaling (30 min).** Multiply `W_q` and `W_k` by `1 / np.sqrt(d_model)`, set `d_head` to 512, and print the weights with and without the `√d` division. *Done when* you can show that without it the rows move much closer to one-hot (almost all weight on one token).
3. **Build a tiny GPT (a weekend).** Following Karpathy's video below, train a character model on a small text file. *Done when* you can explain every tensor shape and your samples look like the training text. A small version runs slowly but fine on a CPU.

## Check yourself

<details><summary>1. What would happen without the causal mask during training?</summary>

Each position could see the token it must predict. The loss would drop close to zero by copying, and the model would be useless at generating, when the future does not exist.
</details>

<details><summary>2. Why are queries not stored in the KV cache?</summary>

A token's query is used once, when that token is processed. Keys and values are read again by every later token.
</details>

<details><summary>3. You double the context length. What happens to attention work and to KV cache size when processing the full input?</summary>

The attention work grows about four times. The cache grows about two times.
</details>

<details><summary>4. Why do we need position information at all?</summary>

Attention compares contents only. Without positions, "dog bites man" and "man bites dog" would look like the same bag of tokens, apart from what the mask hides.
</details>

<details><summary>5. A mixture-of-experts model uses few parameters per token. Why does it still need a lot of memory?</summary>

Any token may be routed to any expert, so all experts must be loaded, or spread over several devices.
</details>

## Watch and read

- [Attention in transformers, step-by-step](https://www.youtube.com/watch?v=eMlx5fFNoYc), 3Blue1Brown. Queries, keys and values with pictures. Start here.
- [Transformers, the tech behind LLMs](https://www.youtube.com/watch?v=wjZofJX0v4M), 3Blue1Brown. The full path from tokens to probabilities.
- [Let's build GPT: from scratch, in code, spelled out](https://www.youtube.com/watch?v=kCc8FmEb1nY), Andrej Karpathy. Write one yourself, line by line.
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762). The original paper. Read it after the videos.

## Sources

Checked December 2026.

- [Vaswani and others, Attention is all you need, 2017](https://arxiv.org/abs/1706.03762)
- [Su and others, RoFormer: rotary position embedding](https://arxiv.org/abs/2104.09864)
- [Ainslie and others, Grouped-query attention](https://arxiv.org/abs/2305.13245)
- [Dao and others, FlashAttention](https://arxiv.org/abs/2205.14135)
- [Fedus, Zoph and Shazeer, Switch Transformers](https://arxiv.org/abs/2101.03961) (mixture of experts)
- [Gu and Dao, Mamba](https://arxiv.org/abs/2312.00752) (linear-time sequence models)
- [PyTorch: scaled_dot_product_attention](https://docs.pytorch.org/docs/2.16/generated/torch.nn.functional.scaled_dot_product_attention.html)
- [Competing learning in hybrid architectures, 2026](https://arxiv.org/html/2610.26830v1) (hybrid attention in recent open-weight models)

_Last reviewed: 2026-12_
