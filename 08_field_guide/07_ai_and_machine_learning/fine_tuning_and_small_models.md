# Fine-tuning and small models

> Taking a model that already knows a lot and training it a little more, so that it does your job well, often at a fraction of the size.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L3 → L4 | 25 minutes | [How language models are built](large_language_models.md), [Model evaluation](model_evaluation.md) | [AIE402](../../03_majors/ai_engineering/year_4/AIE402_fine_tuning_and_small_models_for_products/README.md) |

## What it is and why it exists

You ask a large model to turn support emails into a fixed set of fields. It is right most of the time, but it sometimes invents a field, the prompt has grown to two pages, and every call costs money.

**Fine-tuning** means continuing to train a pretrained model on your own examples. The behaviour moves into the weights, so the prompt can be short. A **small model** tuned on one task can often do that task well enough to replace a much larger one.

Training from nothing needs enormous data and compute. Fine-tuning starts from a model that already reads and writes, so hundreds or thousands of good examples can make a visible difference. The exact number depends on the task.

Fine-tuning is good at changing **how** a model behaves: format, tone, a narrow skill, a labelling scheme. It is a poor way to teach **facts that change**. For those, give the model the documents at question time with [retrieval](retrieval_augmented_generation.md).

## How it works

### Should you tune at all?

Work from cheap to expensive.

```mermaid
flowchart TD
    A["Write an evaluation set from real cases"] --> B["Try a better prompt with examples"]
    B --> C{"Good enough?"}
    C -->|"yes"| S["Ship it"]
    C -->|"no"| D{"What is wrong?"}
    D -->|"missing knowledge"| E["Add retrieval"]
    D -->|"wrong behaviour or format, or too slow or costly"| F["Fine-tune"]
    E --> G["Measure again on the same set"]
    F --> G
```

The evaluation set comes first. Without it you cannot tell whether tuning helped.

### What the data looks like

For **supervised fine-tuning**, each example is an input and the exact output you want, usually written as a chat conversation. For **preference tuning** such as DPO, each example is an input, a better answer and a worse one.

Good data matters more than clever settings:

- Examples look like real traffic, including ugly and rare inputs.
- Outputs are consistent. If two people label the same email differently, the model learns the confusion.
- It includes cases where the right answer is "I cannot tell".
- Duplicates are removed, and no example appears in both training and test data.
- You have the right to use it, and personal data is removed or protected.

### Full tuning, and why LoRA

**Full fine-tuning** updates every weight. For billions of weights, the gradients and optimiser state need far more memory than the model itself.

**LoRA** (low-rank adaptation) freezes the original weights `W` and learns a small change built from two thin matrices:

`output = x·W + (x·A)·B × (alpha / r)`

If `W` is 4096 by 4096, then with `r = 16`, `A` is 4096 by 16 and `B` is 16 by 4096. `r` is the **rank**: a limit on how complex the change can be. `alpha` scales how strongly the change applies. `B` starts at zero, so before training the model behaves exactly as before.

The trained `A` and `B` are called an **adapter**. It is a small file. You can keep one base model and many adapters, or **merge** an adapter into the weights so that it adds no cost at run time.

The LoRA paper reported cutting trainable parameters by a factor of 10,000 for GPT-3 compared with full tuning.

### QLoRA

The frozen base weights still take memory. **QLoRA** stores them in 4 bits and trains LoRA adapters on top in higher precision. The paper reports tuning a 65 billion parameter model on a single 48 GB GPU. See [inference and serving](inference_and_serving.md) for what quantisation does to numbers.

### Distillation

**Distillation** trains a small **student** model to copy a large **teacher**.

```mermaid
flowchart LR
    I["Real inputs"] --> T["Large teacher model"]
    T --> O["Teacher outputs, filtered and checked"]
    O --> S["Train small student"]
    I --> S
    S --> E["Compare student and teacher on the evaluation set"]
```

In the classic form, from Hinton, Vinyals and Dean, the student learns the teacher's full probabilities, not only its top answer. "Nearly a cat, a bit like a dog" carries more information than "cat". With language models, teams often train on the teacher's written answers instead, because that works even through an API. Check the teacher's terms first: they may restrict using its outputs to train other models.

## Worked example

**The parameter arithmetic.** The model shape and its 8 billion size are examples.

```python
def full_and_lora(d_in, d_out, r):
    return d_in * d_out, r * (d_in + d_out)

print("one 4096 x 4096 layer")
for r in (4, 8, 16, 64):
    full, lora = full_and_lora(4096, 4096, r)
    print(f"  rank {r:>2}: full {full:>11,}  LoRA {lora:>9,}  ({lora / full:.2%})")

# a model of 32 layers, hidden size 4096, adapters on the four attention matrices
d, kv, layers, total = 4096, 1024, 32, 8_000_000_000          # 8 billion is an example size
shapes = [(d, d), (d, kv), (d, kv), (d, d)]                   # query, key, value, output
adapter = layers * sum(full_and_lora(i, o, 16)[1] for i, o in shapes)
print(f"adapter at rank 16: {adapter:,} weights, {adapter / total:.3%} of the model")
print(f"adapter file at 2 bytes per weight: {adapter * 2 / 1e6:.0f} MB")
for name, bits in [("16-bit", 16), ("8-bit", 8), ("4-bit", 4)]:
    print(f"base weights in {name:>6}: {total * bits / 8 / 1e9:.0f} GB")
```

Output:

```text
one 4096 x 4096 layer
  rank  4: full  16,777,216  LoRA    32,768  (0.20%)
  rank  8: full  16,777,216  LoRA    65,536  (0.39%)
  rank 16: full  16,777,216  LoRA   131,072  (0.78%)
  rank 64: full  16,777,216  LoRA   524,288  (3.12%)
adapter at rank 16: 13,631,488 weights, 0.170% of the model
adapter file at 2 bytes per weight: 27 MB
base weights in 16-bit: 16 GB
base weights in  8-bit: 8 GB
base weights in  4-bit: 4 GB
```

These figures cover storing weights only. Training also needs memory for activations, gradients and the optimiser.

**LoRA really trains, and really merges.** Needs numpy. The frozen matrix `W` must learn a small rank-2 change.

```python
import numpy as np

rng = np.random.default_rng(0)
d, r, alpha = 6, 2, 2.0
W = rng.normal(size=(d, d))                       # frozen base weights
A = rng.normal(size=(d, r)) * 0.1                 # trainable, starts small and random
B = np.zeros((r, d))                              # trainable, starts at zero
x = rng.normal(size=(3, d))

def with_adapter(B):
    return x @ W + (x @ A) @ B * (alpha / r)

print("before training, same as base:", np.allclose(with_adapter(B), x @ W))

target = x @ (W + rng.normal(size=(d, r)) @ rng.normal(size=(r, d)) * 0.3)   # a rank-2 change
for step in range(1001):
    error = with_adapter(B) - target
    if step in (0, 50, 200, 1000):
        print(f"step {step:>4}: error {np.mean(error ** 2):.5f}")
    grad_B = (x @ A).T @ error * (alpha / r)
    grad_A = x.T @ error @ B.T * (alpha / r)
    A, B = A - 0.02 * grad_A, B - 0.02 * grad_B   # W is never touched

merged = W + A @ B * (alpha / r)
print("merged weights give the same output:", np.allclose(x @ merged, with_adapter(B)))
print("rank of the change:", np.linalg.matrix_rank(merged - W))
```

Output:

```text
before training, same as base: True
step    0: error 0.79251
step   50: error 0.01118
step  200: error 0.00000
step 1000: error 0.00000
merged weights give the same output: True
rank of the change: 2
```

The fit is perfect because the toy change really has rank 2. A real task may need more than your rank allows, which shows up as a training loss that stops falling.

**In practice** the Hugging Face libraries do this. It needs `torch`, `transformers`, `peft` and a GPU, so there is no output. The pattern follows the PEFT documentation:

```python
import torch
from transformers import AutoModelForCausalLM, BitsAndBytesConfig
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training

four_bit = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                              bnb_4bit_use_double_quant=True, bnb_4bit_compute_dtype=torch.bfloat16)
model = AutoModelForCausalLM.from_pretrained("your-chosen-model", quantization_config=four_bit)
model = prepare_model_for_kbit_training(model)

config = LoraConfig(r=16, lora_alpha=16, lora_dropout=0.05, task_type="CAUSAL_LM",
                    target_modules=["q_proj", "k_proj", "v_proj", "o_proj"])   # names vary by model
model = get_peft_model(model, config)
model.print_trainable_parameters()
# train with your usual trainer, then: model.save_pretrained("adapter")
```

### Evaluating the result

Compare, on the same held-out set: the base model with your best prompt, the tuned model, and the large model you hope to replace. Measure task accuracy, format validity, refusals, latency and cost. Also run general checks, because narrow training can damage other behaviour, including safety behaviour. Look at failures by hand.

## Where it is used

- **Extraction and classification** at high volume, where a small tuned model is cheap and predictable.
- **A house style** for support replies, reports or code conventions.
- **Languages and domains** that general models handle weakly.
- **On-device and private settings**, where the data must not leave a phone or a building.
- **Routing:** a small model handles easy requests and sends hard ones to a larger one.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Prompting only | Change in minutes | Long prompts, per-call cost |
| LoRA | Cheap training, small swappable adapters | Limited depth of change |
| QLoRA | Tuning on one modest GPU | Slower training, some quantisation effects |
| Full fine-tuning | The largest change | Much more memory, a full copy per task |
| DPO after supervised tuning | Better choices where "correct" is a matter of preference | Needs paired judgements |
| Hosted tuning service | No infrastructure | Lock-in, the service can change or end |

### Licences

"Open weights" means you can download the weights. It does not mean you may do anything with them. Some models use standard licences such as Apache 2.0 or MIT. Others have their own terms. For example, the Llama 4 licence asks for "Built with Llama" to be shown, requires names of derived models to begin with "Llama", and needs a separate licence for companies above 700 million monthly users. Read the licence of the exact model and of any data you use.

## Common mistakes

1. **Tuning without a baseline.** You may find the untuned model with a good prompt was already as good.
2. **The wrong chat template.** Training with one set of special tokens and serving with another quietly ruins results.
3. **Test data that leaked into training**, often through near-duplicates.
4. **Tuning to add facts.** The model picks up the style of your documents and still makes up details.
5. **Training on model-written data without review.** Errors and habits are copied, and a little more each round.
6. **No plan for the next base model.** Keep data, config and evaluation in version control so that you can redo the tune.

## What strong engineers know

- **The dataset is the product.** Models and libraries change every few months. A clean, well-labelled set of your own cases stays useful across all of them.
- **Read your data.** One hour with 100 random rows finds truncated answers, wrong labels and leaked instructions that no metric will name.
- **Check what the loss is computed on.** In chat tuning, the loss usually counts only the assistant's tokens. Decode one training example with its mask: a wrong mask teaches the model to write the user's turns.
- **Count the whole cost.** A tuned model you host needs serving, monitoring, retraining and someone on call. At low traffic an API call is often cheaper.
- **Small plus checkable beats large plus hopeful.** If code can validate the output, a small model with retries and a fallback can be both cheaper and more reliable.

## Practice

1. **Build the evaluation set (2 hours).** Pick a task, collect 100 real inputs with correct outputs, and score any model on them. *Done when* one command prints accuracy and lists the failures.
2. **Extend the LoRA demo (45 min).** Make the target change rank 4 and train with `r` of 1, 2 and 4. *Done when* you can show how the final error depends on the rank. Give `x` at least 6 rows, or a rank-4 change cannot be told apart from a rank-3 one.
3. **Tune a small model (a weekend).** On a free or rented GPU, apply LoRA to a small open model for your task. *Done when* you have a table comparing base and tuned on your set, and you have checked the model's licence.

## Check yourself

<details><summary>1. Why does LoRA set one of its matrices to zero at the start?</summary>

So that the adapter adds nothing at first and training begins from the pretrained behaviour. The other matrix is random, so that the zero matrix receives a non-zero gradient and can start to move.
</details>

<details><summary>2. Your company's prices change weekly. Should you fine-tune them in?</summary>

No. Fetch them at question time and put them in the prompt. A tuned model would give old prices and could mix them up.
</details>

<details><summary>3. A layer is 1000 by 1000 and the rank is 8. How many parameters does LoRA train?</summary>

8 × (1000 + 1000) = 16,000, against 1,000,000 in the full layer.
</details>

<details><summary>4. What does QLoRA change compared with LoRA?</summary>

The frozen base weights are held in 4 bits to save memory. The adapters are still trained in higher precision.
</details>

<details><summary>5. Training loss is excellent but users complain. Name two likely causes.</summary>

The training examples do not look like real traffic, or the serving setup differs from training, for example another chat template. Test data leakage can also hide the problem.
</details>

## Watch and read

- [A Hackers' Guide to Language Models](https://www.youtube.com/watch?v=jkrNMKz9pWU), Jeremy Howard. A practical tour that includes fine-tuning a model on your own data.
- [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685). The original paper, very readable.
- [PEFT documentation](https://huggingface.co/docs/peft/main/en/developer_guides/lora). Adapters, merging and the options that exist.

## Sources

Checked December 2026.

- [Hu and others, LoRA](https://arxiv.org/abs/2106.09685)
- [Dettmers and others, QLoRA](https://arxiv.org/abs/2305.14314)
- [Hinton, Vinyals and Dean, Distilling the knowledge in a neural network](https://arxiv.org/abs/1503.02531)
- [Rafailov and others, Direct preference optimization](https://arxiv.org/abs/2305.18290)
- [PEFT: quantization guide](https://huggingface.co/docs/peft/main/en/developer_guides/quantization) (the QLoRA code pattern)
- [PEFT: LoRA guide](https://huggingface.co/docs/peft/main/en/developer_guides/lora) (scaling, merging)
- [Llama 4 community licence](https://dev.meta.ai/llama/llama4/license/) (conditions quoted above)

_Last reviewed: 2026-12_
