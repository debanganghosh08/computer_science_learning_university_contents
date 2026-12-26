# Running models fast: inference and serving

> Inference is using a trained model. Serving is doing it for many people at once, fast enough and cheaply enough to stay in business.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L3 → L4 | 30 minutes | [Transformers](transformers.md), [Performance engineering](../04_software_engineering/performance_engineering.md) | [MLE404](../../03_majors/machine_learning_engineering/year_4/MLE404_efficient_inference_quantization_distillation/README.md), [AIE403](../../03_majors/ai_engineering/year_4/AIE403_llmops_observability_guardrails_cost_and_latency/README.md), [BE403](../../03_majors/backend_engineering/year_4/BE403_backends_for_ai_serving_llm_features_vector/README.md) |

## What it is and why it exists

A model on your laptop answers one person, and you wait. A product must answer thousands, each expecting words to appear almost at once, on accelerators (GPUs and similar chips) that are expensive to rent.

A model is trained once, but it is run every time anyone uses it. So a small saving per token matters a great deal.

The serving problem of [language models](large_language_models.md) is unusual, so they are the focus here: one request takes hundreds of model passes, one per output token, and keeps memory the whole time.

## How it works

### One request, two phases

```mermaid
sequenceDiagram
    participant U as User
    participant S as Server
    participant G as GPU
    U->>S: prompt
    S->>S: tokenise, wait in queue
    S->>G: prefill: process the whole prompt
    G-->>U: first token
    loop until done
        S->>G: decode: one more token
        G-->>U: stream it
    end
```

- **Prefill** processes all prompt tokens in parallel. It is limited mostly by arithmetic.
- **Decode** produces one token at a time. For each, the weights and the KV cache are read from memory, so it is usually limited by **memory bandwidth** (how fast data moves from memory to the chip).

The [KV cache](transformers.md) stores the keys and values of earlier tokens, so they are not recomputed.

A rough ceiling for a single request: tokens per second cannot exceed bandwidth divided by the bytes read per token. With example values of 2,000 GB per second and 16 GB of weights, that is 125 tokens per second at best.

### The numbers to watch

| Measure | Meaning | Mostly affected by |
|---|---|---|
| Time to first token (TTFT) | Wait before anything appears | Queue, prompt length, prefill |
| Time per output token (TPOT) | Average gap between later tokens | Model size, batch size, bandwidth |
| End-to-end latency | TTFT plus all the generation | Output length |
| Throughput | Tokens per second for all users together | Batching, hardware |

Report percentiles such as the 95th, not only averages. Users feel the slow ones.

### Batching

Running one request at a time wastes the hardware, because reading the weights once could serve many requests. A **batch** processes several together.

With **static batching**, a group starts together and the slot of a finished request stays empty until the longest one ends. With **continuous batching**, a waiting request takes a free slot at the very next step. This is one of the largest wins in serving.

Bigger batches raise throughput and also raise the time per token for each user. You choose the batch that meets your latency target.

### KV cache management

The cache grows with every token of every active request. It often limits how many requests fit. Two ideas help:

- **PagedAttention**, from the vLLM paper, stores the cache in small blocks, much as an operating system pages memory, so that little space is wasted.
- **Prefix caching** reuses the cache for text that many requests share, such as a long system prompt.

Because prefill and decode want different things, large systems may also run them on separate machines. This is **disaggregated serving**. It removes the interference between them and costs extra data movement.

### Quantisation

**Quantisation** stores numbers with fewer bits. Weights in 8 bits take half the space of 16-bit weights, and 4 bits half again. Less data to read usually means faster decoding.

An 8-bit integer holds whole numbers only, so you store each weight as `whole number × scale`. The difficulty is **outliers**: one very large value forces a large scale, and all the small values lose detail. The fix is to give each row, channel or small group its own scale, or to keep the outliers in higher precision. The LLM.int8() paper found that a few systematic outlier features in transformers need exactly this care.

Common kinds are **weight-only** quantisation (methods such as GPTQ and AWQ), and quantising activations too. Quality loss depends on the model, method and bit width. Measure it on your task.

### Speculative decoding

A small **draft** model guesses the next few tokens. The large model checks them all in one pass, keeps the correct prefix and fixes the first wrong one.

```mermaid
flowchart LR
    C["Text so far"] --> D["Small draft model guesses a few tokens"]
    D --> V["Large model checks them in one pass"]
    V --> A{"How many accepted?"}
    A --> K["Keep the accepted ones, plus one from the large model"]
    K --> C
```

With the right acceptance rule, the output has the same probability distribution as the large model alone. It helps when guessing is easy, such as repetitive code, and can hurt when the guesses are usually wrong.

## Worked example

**Quantise to int8 and see the outlier problem.** Needs numpy.

```python
import numpy as np

rng = np.random.default_rng(0)
W = rng.normal(0, 0.02, size=(256, 256)).astype(np.float32)    # pretend weight matrix

def quantise(W, axis=None):
    """Symmetric int8: store whole numbers from -127 to 127 plus a scale."""
    scale = np.abs(W).max(axis=axis, keepdims=True) / 127
    q = np.round(W / scale).astype(np.int8)
    return q, scale

def report(name, W, axis=None):
    q, scale = quantise(W, axis)
    back = q.astype(np.float32) * scale
    error = np.abs(back - W)
    typical = np.median(error / (np.abs(W) + 1e-12))
    print(f"{name:<30} mean error {error.mean():.6f}  median relative {typical:>6.1%}")

report("one scale, well behaved", W)
spiky = W.copy()
spiky[0, 0] = 4.0                                              # a single outlier
report("one scale, one outlier", spiky)
report("one scale per row, outlier", spiky, axis=1)
q, _ = quantise(W)
print(f"size: {W.nbytes // 1024} KiB as float32, {q.nbytes // 1024} KiB as int8")
```

Output:

```text
one scale, well behaved        mean error 0.000187  median relative   1.3%
one scale, one outlier         mean error 0.007905  median relative 100.0%
one scale per row, outlier     mean error 0.000150  median relative   0.8%
size: 256 KiB as float32, 64 KiB as int8
```

With one outlier and one scale, the typical weight becomes zero: a relative error of 100%. A scale per row keeps the damage inside one row.

**Static against continuous batching.** Each step gives every running request one token.

```python
import random

rng = random.Random(0)
lengths = [rng.choice([20, 40, 60, 400]) for _ in range(64)]    # output tokens wanted per request
SLOTS = 8                                                       # requests the GPU holds at once

def static_batching(lengths):
    return sum(max(lengths[i:i + SLOTS]) for i in range(0, len(lengths), SLOTS))

def continuous_batching(lengths):
    waiting, running, steps = list(lengths), [], 0
    while waiting or running:
        while waiting and len(running) < SLOTS:                 # fill free slots at once
            running.append(waiting.pop(0))
        running = [n - 1 for n in running if n > 1]             # everyone produces one token
        steps += 1
    return steps

useful = sum(lengths)
for name, fn in [("static", static_batching), ("continuous", continuous_batching)]:
    steps = fn(lengths)
    print(f"{name:<11} {steps:>5} steps, slots busy {useful / (steps * SLOTS):.0%}")
```

Output:

```text
static       2860 steps, slots busy 35%
continuous   1220 steps, slots busy 82%
```

The same work finishes in less than half the steps. This model ignores prefill and assumes each step takes the same time.

**Cost, cache memory and drafting.** All prices and speeds here are examples.

```python
# All inputs below are EXAMPLE values. Put your own measurements in.
gpu_price_per_hour = 2.50          # dollars
output_tokens_per_second = 2000    # measured total across the whole batch

def cost_per_million(tokens_per_second, price_per_hour, busy=1.0):
    return price_per_hour / (tokens_per_second * 3600 * busy) * 1e6

for busy in (1.0, 0.5, 0.1):
    cost = cost_per_million(output_tokens_per_second, gpu_price_per_hour, busy)
    print(f"GPU busy {busy:>4.0%}: ${cost:.2f} per million output tokens")

# KV cache memory: keys and values, for every layer, head and token
layers, head_dim, bytes_per_number = 32, 128, 2
for name, kv_heads in [("32 key/value heads", 32), ("8 key/value heads (GQA)", 8)]:
    per_token = 2 * layers * kv_heads * head_dim * bytes_per_number
    total = per_token * 8000 * 64
    print(f"{name:<24} {per_token // 1024:>3} KiB per token, "
          f"{total / 2**30:.1f} GiB for 64 requests of 8,000 tokens")

# speculative decoding: expected tokens gained per pass of the large model
draft = 4
for accept in (0.5, 0.8, 0.95):
    gained = (1 - accept ** (draft + 1)) / (1 - accept)
    print(f"draft {draft}, {accept:.0%} accepted: {gained:.2f} tokens per large-model pass")
```

Output:

```text
GPU busy 100%: $0.35 per million output tokens
GPU busy  50%: $0.69 per million output tokens
GPU busy  10%: $3.47 per million output tokens
32 key/value heads       512 KiB per token, 250.0 GiB for 64 requests of 8,000 tokens
8 key/value heads (GQA)  128 KiB per token, 62.5 GiB for 64 requests of 8,000 tokens
draft 4, 50% accepted: 1.94 tokens per large-model pass
draft 4, 80% accepted: 3.36 tokens per large-model pass
draft 4, 95% accepted: 4.52 tokens per large-model pass
```

An idle GPU is the expensive one. The drafting figures are not speed-ups: the draft model and the longer checking pass also take time.

**Starting a server.** This is the vLLM quickstart pattern. It needs a supported accelerator and downloads a model, so there is no output:

```bash
vllm serve Qwen/Qwen2.5-1.5B-Instruct

curl http://localhost:8000/v1/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "Qwen/Qwen2.5-1.5B-Instruct", "prompt": "San Francisco is a", "max_tokens": 7}'
```

The server speaks an HTTP interface compatible with OpenAI's, which many tools already understand. Add authentication and limits before exposing it.

## Where it is used

As of December 2026, these are common choices:

| Engine | Typical place |
|---|---|
| vLLM | General GPU serving, many models and hardware types |
| SGLang | Large-scale serving, including agent and reinforcement learning workloads |
| llama.cpp | Laptops, CPUs, small devices and local use |
| MLX | Apple silicon |

Hugging Face's older Text Generation Inference is in maintenance mode, and its page recommends engines such as vLLM, SGLang, llama.cpp and MLX. On clusters, serving engines usually run on [Kubernetes](../05_cloud_and_operations/kubernetes.md), for example through [KServe](kubeflow.md).

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Hosted API | No operations, pay per token | Less control, data leaves |
| Self-hosting | Control, fixed versions, cheap at high steady load | Idle hardware, on-call work |
| Larger batches | Cheaper tokens | Slower tokens for each user |
| Quantisation | Less memory, often faster | Some quality risk |
| Smaller or distilled model | Faster and cheaper | Weaker on hard cases. See [fine-tuning](fine_tuning_and_small_models.md) |
| More GPUs per model | Fits larger models | Communication overhead, more that can fail |

The cheapest token is one you do not generate. Cache whole answers where it is safe, shorten prompts and cap output length. See [caching](../04_software_engineering/caching.md).

## Common mistakes

1. **Benchmarking with one request.** Production behaviour is about many at once. Load test with real prompt and output lengths.
2. **Ignoring the queue.** The model can be fast while users wait. Track queue time separately.
3. **Quoting throughput without latency.** A huge tokens-per-second figure may mean each user waits far too long.
4. **No limits.** Without a maximum input, output and concurrency, one client can exhaust the cache for everyone.
5. **Putting changing text at the start of the prompt.** A timestamp on line one destroys prefix caching.
6. **Exposing the server without authentication.** An open model server is free compute for strangers.

## What strong engineers know

- **Know which limit you are hitting.** Arithmetic, bandwidth, cache memory and queueing need different fixes. Measure before buying hardware or changing engines.
- **Utilisation sets the price.** The same GPU is many times cheaper per token when busy. Mixing interactive traffic with batch jobs fills the quiet hours.
- **Overload needs a plan.** When the cache fills, a server must queue, pause or recompute some requests. Decide what gets rejected, and return a clear error early.
- **A quantised or compiled model is a new model.** Outputs differ slightly. Rerun your evaluations before shipping it.
- **Streaming changes what "fast" means.** People read at a limited speed, so a short time to first token often matters more than a very high rate afterwards. Machines calling your API care about total time.

## Practice

1. **Break the batching model (30 min).** Change the length mix and the number of slots. *Done when* you can name a case where static and continuous batching are nearly equal, and say why.
2. **Add groups (45 min).** Quantise the weight matrix with one scale per 32 values, and at 4 bits. *Done when* you have a table of error and size for each setting.
3. **Measure a real server (half a day).** Run a small model locally with llama.cpp or a similar tool, after checking your machine can hold it. Send 1, 4 and 16 requests at once. *Done when* you have TTFT, TPOT and total tokens per second for each.

## Check yourself

<details><summary>1. Why is decoding usually limited by memory bandwidth and prefill by arithmetic?</summary>

Decoding reads all the weights to produce one token per request, so little arithmetic is done per byte read. Prefill processes many tokens per read, so arithmetic dominates.
</details>

<details><summary>2. What does continuous batching change?</summary>

A finished request's slot is given to a waiting one at the next step, instead of waiting for the whole batch to end.
</details>

<details><summary>3. Your cost per token is high but the GPU is at 10% load. What do you try first?</summary>

Raise utilisation: fewer or smaller GPUs, autoscaling, sharing the server across services, adding batch work, or using a hosted API.
</details>

<details><summary>4. Why can one outlier damage int8 quantisation?</summary>

The scale is set by the largest value. With a huge value, the step between integers becomes so large that small weights round to zero.
</details>

<details><summary>5. TTFT is bad but TPOT is fine. Where do you look?</summary>

Queue time, prompt length and prefix caching, and whether long prefills are blocking others.
</details>

## Watch and read

- [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180). The vLLM paper, a clear systems read.
- [vLLM documentation](https://docs.vllm.ai/en/stable/). Current features and settings.
- [Let's build GPT: from scratch](https://www.youtube.com/watch?v=kCc8FmEb1nY), Andrej Karpathy. Watch it to see the generation loop that all this work speeds up.

## Sources

Checked December 2026.

- [Kwon and others, PagedAttention](https://arxiv.org/abs/2309.06180)
- [Leviathan, Kalman and Matias, Speculative decoding](https://arxiv.org/abs/2211.17192)
- [Dettmers and others, LLM.int8()](https://arxiv.org/abs/2208.07339) (outlier features)
- [Zhong and others, DistServe](https://arxiv.org/abs/2401.09670) (separating prefill and decode)
- [Anyscale: serving metrics](https://docs.anyscale.com/llm/serving/benchmarking/metrics) (TTFT, TPOT)
- [vLLM documentation](https://docs.vllm.ai/en/stable/) and [quickstart](https://docs.vllm.ai/en/stable/getting_started/quickstart/)
- [SGLang](https://github.com/sgl-project/sglang), [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Hugging Face: Text Generation Inference](https://huggingface.co/docs/text-generation-inference/index) (maintenance mode notice)

_Last reviewed: 2026-12_
