# How large language models are built

> A large language model is a network trained to guess the next token of a text. Then it is trained again to behave like a helpful assistant.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L3 → L4 | 30 minutes | [Transformers](transformers.md), [Training deep networks](training_deep_networks.md) | [DLR401](../../03_majors/deep_learning/year_4/DLR401_large_language_models_pretraining_fine_tuning/README.md), [AIE301](../../03_majors/ai_engineering/year_3/AIE301_llm_fundamentals_for_engineers/README.md) |

## What it is and why it exists

Your phone keyboard suggests the next word. A **large language model (LLM)** does the same job with a huge [Transformer](transformers.md) and a huge amount of text.

To guess well, a model has to pick up a lot. To finish "The capital of Maharashtra is", it needs a fact. To finish a half-written function, it needs the syntax and the intent. Nobody writes these rules down. They are squeezed into the weights because they help the guess.

This gives one model that can translate, summarise, answer and write code, where earlier systems needed one model per task.

Words used on this page:

- **Token:** a piece of text with a number. The model sees only the numbers.
- **Parameters:** the learned weights.
- **Base model:** the result of the first training stage. It continues text. It does not yet follow instructions reliably.
- **Context window:** the number of tokens the model can read at once.

## How it works

### The pipeline

```mermaid
flowchart TD
    D["Collect and clean a huge amount of text"] --> T["Train a tokeniser"]
    T --> P["Pretraining: predict the next token"]
    P --> B["Base model"]
    B --> S["Supervised fine-tuning on example conversations"]
    S --> R["Preference tuning: better answers over worse ones"]
    R --> Q["Reinforcement learning on tasks that can be checked"]
    Q --> E["Evaluation and safety testing"]
    E --> A["Assistant served to users"]
```

Real recipes differ, and some stages are repeated or mixed.

### Data

Pretraining text comes from web crawls, books, code and other sources. Most of the work is cleaning: removing spam and duplicates, filtering languages, and removing personal information. What goes in shapes what the model is good at. A language or skill that is rare in the data stays weak. Who may train on what text is a live legal question in many countries.

### Tokenisation: byte-pair encoding

Characters make sequences very long. Whole words give a huge vocabulary and fail on new words. The usual answer is **byte-pair encoding (BPE)**:

1. Start with one token per byte.
2. Find the most frequent pair of neighbouring tokens.
3. Replace that pair with a new token.
4. Repeat until the vocabulary is large enough.

Common words become one token. Rare words are built from pieces. Nothing is ever "unknown", because any text is some sequence of bytes.

### Pretraining and scaling

**Pretraining** shows the model text and, at every position, asks it to predict the next token. The loss is high when it gave the true token a low probability. No human labels are needed, because the text supplies its own answers. This is **self-supervised** learning, and it is by far the most expensive stage.

**Scaling laws** are measured curves that show loss falling smoothly as you add parameters, data and compute. Kaplan and others reported them in 2020. In 2022 Hoffmann and others (the "Chinchilla" paper) found that many large models had too little data for their size: parameters and training tokens should grow together. Such curves let teams test small and plan large. They predict loss, not whether a particular skill will appear.

### From base model to assistant

A base model asked "How do I reverse a list in Python?" may reply with more questions, because that is how some web pages continue. **Post-training** fixes this.

- **Instruction tuning:** train on example requests with good answers written or checked by people.
- **RLHF** (reinforcement learning from human feedback): people rank answers, a **reward model** learns to predict those rankings, and [reinforcement learning](reinforcement_learning.md) pushes the model towards higher reward. In the InstructGPT study, people preferred a tuned 1.3 billion parameter model over the untuned 175 billion one.
- **DPO** (direct preference optimisation): skips the separate reward model and the RL loop. It trains directly on pairs of "better" and "worse" answers with a simple loss.

### Reasoning training

A model writes one token at a time, so it can think only in what it writes. Asking it to work step by step often improves answers to hard problems, a technique called **chain of thought**.

**Reasoning models** are trained to do this well. They get problems where the result can be checked automatically, such as maths with a known answer or code with tests. Attempts that reach a correct result are rewarded. The DeepSeek-R1 paper (2025) showed that this can produce habits such as checking and retrying, without human-written reasoning examples. The cost is more tokens per answer, so more money and time.

### Generating text

```mermaid
flowchart LR
    C["Tokens so far"] --> M["Model"]
    M --> L["A score for every token in the vocabulary"]
    L --> S["Adjust: temperature, top-k or top-p"]
    S --> P["Pick one token"]
    P --> Q{"End token or length limit?"}
    Q -->|"no, append it"| C
    Q -->|"yes"| O["Output text"]
```

| Setting | What it does |
|---|---|
| Greedy | Always the most likely token. Repeatable in principle, can be repetitive |
| Temperature | Below 1 sharpens the probabilities, above 1 flattens them |
| Top-k | Sample only among the k most likely tokens |
| Top-p (nucleus) | Sample among the smallest set of tokens whose probability adds up to p |

## Worked example

**A byte-pair tokeniser from scratch.**

```python
from collections import Counter

def merge(ids, pair, new_id):                    # replace every occurrence of pair with new_id
    out, i = [], 0
    while i < len(ids):
        if i + 1 < len(ids) and (ids[i], ids[i + 1]) == pair:
            out.append(new_id)
            i += 2
        else:
            out.append(ids[i])
            i += 1
    return out

def train(text, merges_wanted):
    ids = list(text.encode("utf-8"))             # start from raw bytes: 256 possible tokens
    merges, vocab = [], {i: bytes([i]) for i in range(256)}
    for new_id in range(256, 256 + merges_wanted):
        pairs = Counter(zip(ids, ids[1:]))
        pair = max(pairs, key=lambda p: (pairs[p], -p[0], -p[1]))   # most frequent, fixed tie-break
        ids = merge(ids, pair, new_id)
        merges.append((pair, new_id))
        vocab[new_id] = vocab[pair[0]] + vocab[pair[1]]
    return merges, vocab

def encode(text, merges):
    ids = list(text.encode("utf-8"))
    for pair, new_id in merges:                  # apply merges in the order they were learned
        ids = merge(ids, pair, new_id)
    return ids

def decode(ids, vocab):
    return b"".join(vocab[i] for i in ids).decode("utf-8")

corpus = ("the cat sat on the mat. a dog ran to the log. that hat is on the cat. "
          "the rat hid in the hat. then the dog and the cat sat there. ") * 5
merges, vocab = train(corpus, 20)
print("first merges:", [vocab[new].decode() for _, new in merges[:6]])

for text in ["the cat sat there.", "a zebra!", "नमस्ते"]:
    ids = encode(text, merges)
    pieces = [vocab[i].decode("utf-8", "replace") for i in ids]
    print(f"{len(text):>2} characters -> {len(ids):>2} tokens", pieces if text.isascii() else "(raw bytes)")
    assert decode(ids, vocab) == text
print("round trip is exact")
```

Output:

```text
first merges: [' t', ' th', 'at', ' the', ' the ', 'at ']
18 characters -> 10 tokens ['t', 'h', 'e', ' ', 'cat s', 'at', ' the', 'r', 'e', '.']
 8 characters ->  8 tokens ['a', ' ', 'z', 'e', 'b', 'r', 'a', '!']
 6 characters -> 18 tokens (raw bytes)
round trip is exact
```

Three lessons are hiding here. The first "the" costs three tokens, because the corpus mostly taught " the" with a space before it. Unfamiliar words fall back to single characters. And the Hindi word, six Unicode code points long, becomes 18 tokens, because each code point is three bytes and this tokeniser never saw Hindi. Real tokenisers learn far more merges from far more languages, but the same effect makes some languages cost more.

**What the sampling settings do.** The five scores are made up.

```python
import math
import random

words = ["Paris", "London", "Rome", "banana", "the"]
logits = [5.0, 3.0, 2.5, -1.0, 0.5]           # example scores for the next token

def softmax(scores, temperature):
    top = max(scores)
    e = [math.exp((s - top) / temperature) for s in scores]
    return [v / sum(e) for v in e]

def nucleus(probs, p):                        # keep the smallest set whose total reaches p
    kept, total = [0.0] * len(probs), 0.0
    for i in sorted(range(len(probs)), key=lambda i: -probs[i]):
        kept[i], total = probs[i], total + probs[i]
        if total >= p:
            break
    return [k / total for k in kept]

def show(name, probs):
    print(f"{name:<22}" + "".join(f"{v:>8.3f}" for v in probs))

print(f"{'':<22}" + "".join(f"{w:>8}" for w in words))
show("temperature 0.5", softmax(logits, 0.5))
show("temperature 1.0", softmax(logits, 1.0))
show("temperature 2.0", softmax(logits, 2.0))
show("temp 1.0, top-p 0.9", nucleus(softmax(logits, 1.0), 0.9))

rng = random.Random(3)
draws = rng.choices(words, weights=softmax(logits, 2.0), k=12)
print("12 samples at 2.0:", " ".join(draws))
```

Output:

```text
                         Paris  London    Rome  banana     the
temperature 0.5          0.975   0.018   0.007   0.000   0.000
temperature 1.0          0.812   0.110   0.067   0.002   0.009
temperature 2.0          0.553   0.203   0.158   0.028   0.058
temp 1.0, top-p 0.9      0.881   0.119   0.000   0.000   0.000
12 samples at 2.0: Paris Paris Paris London London Paris Paris Rome Paris Paris the Paris
```

Temperature changes how bold the choice is. Top-p removes the long tail, where nonsense lives. Neither adds knowledge. At low temperature a model that believes something false will say it very consistently.

## Where it is used

- **Coding tools** that complete, explain and change code. See [building with AI agents](../04_software_engineering/building_with_ai_agents.md).
- **Assistants and support bots**, usually with [retrieval](retrieval_augmented_generation.md) so that answers rest on your documents.
- **Turning text into structure:** extracting fields, classifying tickets, routing requests.
- **[Agents](ai_agents.md)** that call tools in a loop to finish a task.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Hosted model through an API | No machines to run, access to large models | Data leaves your system, prices and versions change |
| Open-weight model on your own hardware | Control, privacy, fixed version | You run the [serving](inference_and_serving.md), and licences differ |
| Larger model | Better at hard tasks | Slower, dearer |
| Reasoning mode | Better at multi-step problems | Many more output tokens |
| Better prompts and retrieval | Fast, cheap to change | Limited by what the model can already do |
| [Fine-tuning](fine_tuning_and_small_models.md) | Consistent style or a narrow skill | Data work, evaluation, upkeep |

Do not use an LLM where plain code gives an exact answer. Arithmetic, date rules, permissions and money totals belong in ordinary programs.

### Why models hallucinate, and other limits

A **hallucination** is a fluent statement that is false. The model is trained to produce likely text, and likely is not the same as true. Kalai and others (2025) argue that training and testing often reward a confident guess more than saying "I do not know", so models learn to guess.

Other limits:

- **Knowledge stops** at the training cut-off, unless the system supplies newer text.
- **Spelling and counting letters** can fail, because the model sees tokens, not characters.
- **No memory between chats** unless the application stores text and sends it again.
- **Instructions in documents** can hijack the model. This is **prompt injection**. See [AI security](../08_security/ai_security.md).

## Common mistakes

1. **Trusting a citation or a package name without checking it.** Both are easy to invent. Open the link and check the registry.
2. **Assuming temperature 0 means identical answers.** Hosted services may still vary between runs.
3. **Judging from five examples.** Build a test set from real cases and [evaluate](evaluating_llm_systems.md) every change.
4. **Counting words instead of tokens.** Cost and limits are in tokens, and the ratio depends on the language.
5. **Sending secrets in prompts.** Anything in the context can appear in the output or in logs.
6. **Using a base model as a chat model**, or the wrong chat template. The template is the exact set of special tokens the model was tuned with.

## What strong engineers know

- **The context is the program.** At run time you do not change weights. What you put in the window, and in what order, is most of your control.
- **Verification is the real design problem.** Generating a candidate is cheap. A system is reliable when something else can check it: a compiler, a test, a schema, a lookup, a person.
- **A model is skilled in uneven ways.** It may solve a hard proof and then fail a simple comparison. Do not reason from "a person who can do A can do B"; test B.
- **Model behaviour is a dependency that changes.** Record the exact model version, and rerun your evaluations before switching.
- **Public benchmark scores are a weak guide to your task.** Test questions can leak into training data, and your inputs are not theirs.

## Practice

1. **Extend the tokeniser (45 min).** Train on a longer mixed English and Hindi text and compare token counts before and after. *Done when* you can report tokens per character for each language.
2. **Make a bigram model (2 hours).** Count which token follows which in your BPE output and generate text with temperature. *Done when* you can show output at three temperatures and explain the difference.
3. **Measure hallucination (half a day).** Ask any model 20 questions, 5 of them about things you invented. *Done when* you have a table of right, wrong and "I do not know", and one prompt change you tested against it.

## Check yourself

<details><summary>1. Why does BPE never produce an "unknown word" token when it starts from bytes?</summary>

Every text is a sequence of bytes, and all 256 bytes are tokens. Merges only shorten the sequence.
</details>

<details><summary>2. What is the difference between a base model and an assistant model?</summary>

The base model has only learned to continue text. The assistant has had post-training on instructions and preferences, so it answers requests in the expected form.
</details>

<details><summary>3. How does DPO differ from RLHF?</summary>

RLHF trains a reward model and then runs reinforcement learning against it. DPO trains directly on preference pairs, with no separate reward model or RL loop.
</details>

<details><summary>4. Why can reasoning be trained well with reinforcement learning on maths and code?</summary>

The result can be checked automatically, so a reward is cheap and fairly reliable without a person reading every attempt.
</details>

<details><summary>5. A model gets "how many r are in this word" wrong. Why is that not surprising?</summary>

It reads tokens that often cover several letters, so the individual letters are not directly visible. It must have learned the spelling of each token.
</details>

## Watch and read

- [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI), Andrej Karpathy. The whole pipeline for a general audience. Watch this first.
- [Let's build the GPT Tokenizer](https://www.youtube.com/watch?v=zduSFxRajkE), Andrej Karpathy. BPE in full, and the strange behaviour it causes.
- [State of GPT](https://www.youtube.com/watch?v=bZQun8Y4L2A), Andrej Karpathy. A shorter map of the training stages.
- [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g), Andrej Karpathy. One hour, no code.

## Sources

Checked December 2026.

- [Sennrich, Haddow and Birch: subword units](https://arxiv.org/abs/1508.07909) (BPE for language models)
- [Kaplan and others, 2020](https://arxiv.org/abs/2001.08361) and [Hoffmann and others, 2022](https://arxiv.org/abs/2203.15556) (scaling laws)
- [Ouyang and others, InstructGPT](https://arxiv.org/abs/2203.02155) (instruction tuning and RLHF)
- [Rafailov and others, Direct preference optimization](https://arxiv.org/abs/2305.18290)
- [DeepSeek-AI, DeepSeek-R1](https://arxiv.org/abs/2501.12948) (reasoning through reinforcement learning)
- [Holtzman and others, The curious case of neural text degeneration](https://arxiv.org/abs/1904.09751) (nucleus sampling)
- [Kalai and others, Why language models hallucinate](https://arxiv.org/abs/2509.04664)

_Last reviewed: 2026-12_
