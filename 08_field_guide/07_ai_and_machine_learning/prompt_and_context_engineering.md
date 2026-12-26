# Prompt and context engineering

> Deciding what a language model reads before it answers: the instructions, examples, documents, history and tool results.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 20 minutes | [Large language models](large_language_models.md) | [AIE302](../../03_majors/ai_engineering/year_3/AIE302_prompt_and_context_engineering/README.md) |

## What it is and why it exists

You ask a model, "Write a reply to this customer." You get something polite and useless. It does not know your refund rule, who the customer is, how long the reply should be, or what you would call a good one.

Now you ask: "Reply to this customer. Our rule: refunds within 7 days of delivery. This order arrived 12 days ago. Be kind, say no clearly, offer a repair, and keep it under 80 words." The answer is far better, and the model is the same.

A **prompt** is the text you send. A model reads it as tokens, small pieces of text, and the most it can read at once is its **context window**. **Prompt engineering** is writing clear instructions. **Context engineering** is the wider job: choosing everything that goes into the window on each call. It matters more as applications add documents, tools and long conversations, all competing for the same space.

A useful mental picture: you are briefing a capable new colleague who knows a lot about the world and nothing about your company, and who forgets everything after each task.

## How it works

Most requests have these parts. The order below keeps the parts that rarely change at the start, which helps caching, explained later.

```mermaid
flowchart TB
    B["Tool definitions"] --> A["System instructions: role, goal, rules"]
    A --> C["Examples"]
    C --> D["Conversation so far"]
    D --> E["Documents and tool results for this request"]
    E --> F["The question"]
    F --> G["Model"]
    G --> H["Output, checked by your code"]
```

(Providers differ on the exact order. Check their documentation.)

**Instructions.** State the goal and the reason for it. "Keep it short, because customers read this on a phone" works better than "BE SHORT", since the model can apply the reason to cases you did not list. Say what to do, not only what to avoid. Give a way out: "If the policy does not cover this, say so and pass it to a person."

**Examples.** Showing two or three input and output pairs is called **few-shot prompting**. Examples teach format and tone better than description. Models copy them closely, so vary them. If all your examples are three lines long and about refunds, expect that.

**Structure.** Separate the parts with headings or tags, such as `<policy>` and `<message>`, so that data is not mistaken for instructions. It helps, but it is not a security boundary: text inside the tags can still try to steer the model. See [prompt injection](ai_agents.md).

**Step by step.** For problems with several steps, letting the model work through them before answering tends to help. Many current models can do this reasoning on their own when the setting is turned on. Read your provider's guidance, because old habits such as "think step by step" may add little.

**Structured output.** If code will read the answer, ask for JSON with a fixed shape. Several providers can force the output to follow a JSON Schema, a description of which fields exist and their types. This guarantees shape, within the schema features they support. It does not guarantee that the values are true.

**Testing.** A prompt is code that fails silently. Keep prompts in version control, and run them against a set of cases after each change. See [Evaluating LLM systems](evaluating_llm_systems.md).

## Worked example

**Never trust the shape of a reply.** This program validates the answer and, if it fails, sends the reason back and tries again. The replies are scripted so that you can run it without an account.

```python
import json

FIELDS = {"category": str, "urgent": bool, "order_id": str}
CATEGORIES = {"billing", "delivery", "other"}

def check(reply):
    """Return (data, None) if the reply is usable, else (None, what is wrong)."""
    try:
        data = json.loads(reply)
    except ValueError:
        return None, "reply is not valid JSON"
    if not isinstance(data, dict) or set(data) != set(FIELDS):
        return None, f"expected exactly these keys: {sorted(FIELDS)}"
    for key, kind in FIELDS.items():
        if not isinstance(data[key], kind):
            return None, f"{key} must be of type {kind.__name__}"
    if data["category"] not in CATEGORIES:
        return None, f"category must be one of {sorted(CATEGORIES)}"
    return data, None

# scripted replies stand in for a model, so the run is repeatable
replies = iter([
    'Sure! Here is the JSON: {"category": "delivery"}',
    '{"category": "shipping", "urgent": "yes", "order_id": "A17"}',
    '{"category": "delivery", "urgent": true, "order_id": "A17"}',
])

def classify(message, max_tries=3):
    prompt = f"Classify the message inside the tags as JSON.\n<message>{message}</message>"
    for attempt in range(1, max_tries + 1):
        data, problem = check(next(replies))        # a real program sends `prompt` to a model
        if data:
            return f"try {attempt}: accepted {data}"
        print(f"try {attempt}: rejected, {problem}")
        prompt += f"\nYour last reply was rejected: {problem}. Reply with JSON only."
    return "gave up: send this one to a person"

print(classify("Where is order A17? I need it today."))
```

Output:

```text
try 1: rejected, reply is not valid JSON
try 2: rejected, urgent must be of type bool
try 3: accepted {'category': 'delivery', 'urgent': True, 'order_id': 'A17'}
```

The retry limit matters. So does the last line: when the model cannot produce a usable answer, the program has somewhere safe to go.

**Fit the context to a budget.** When there is more material than room, decide the priority in code. The second part shows what prompt caching does to cost.

```python
# token counts are example numbers
FIXED = [("tool definitions", 1500), ("instructions", 900), ("examples", 600)]
history = [("turn 1", 2200), ("turn 2", 3100), ("turn 3", 700), ("turn 4", 1900)]
documents = [("policy", 1800), ("old policy", 2400), ("faq", 1200)]     # best match first
question = ("question", 100)

def build_context(budget, reserve_for_answer=1000):
    """Priority: fixed parts and question, best document, recent history, other documents."""
    room = budget - reserve_for_answer - sum(n for _, n in FIXED) - question[1]
    best, *others = documents
    docs, turns, history_room = [], [], budget // 3
    if best[1] <= room:
        docs.append(best)
        room -= best[1]
    for turn in reversed(history):                  # newest first
        if turn[1] > min(room, history_room):
            break
        turns.insert(0, turn)
        room, history_room = room - turn[1], history_room - turn[1]
    for doc in others:
        if doc[1] <= room:
            docs.append(doc)
            room -= doc[1]
    return FIXED + turns + docs + [question], room  # what rarely changes goes first

for budget in [8_000, 16_000]:
    parts, spare = build_context(budget)
    print(f"budget {budget:,}: {sum(n for _, n in parts):,} tokens in, {spare:,} spare")
    print("   " + " | ".join(name for name, _ in parts))

# caching the 3,000 fixed tokens: a write costs 1.25x the normal price, a read 0.1x
print("\ncalls  input cost without cache  with cache   (in normal-token units)")
for calls in [1, 2, 100]:
    stable, changing = 3000, 2000
    plain = calls * (stable + changing)
    cached = stable * 1.25 + stable * 0.1 * (calls - 1) + changing * calls
    print(f"{calls:5}  {plain:24,}  {cached:10,.0f}")
```

Output:

```text
budget 8,000: 6,800 tokens in, 200 spare
   tool definitions | instructions | examples | turn 4 | policy | question
budget 16,000: 11,100 tokens in, 3,900 spare
   tool definitions | instructions | examples | turn 3 | turn 4 | policy | old policy | faq | question

calls  input cost without cache  with cache   (in normal-token units)
    1                     5,000       5,750
    2                    10,000       8,050
  100                   500,000     233,450
```

Look at the larger budget. The spare room let in "old policy", which may now contradict the current one. Space in the window is not a reason to fill it.

## Caching and long conversations

**Prompt caching** lets the provider reuse its work on a repeated **prefix**, the identical beginning of a request. The match is exact. A timestamp or a user's name near the top breaks it for everything after. So put stable text first and changing text last.

Rules differ between providers and change. As one example, Anthropic's documentation in December 2026 gives a default cache lifetime of 5 minutes with a 1-hour option, charges 1.25 times the normal input price to write the 5-minute cache, and 0.1 times or less to read it. Those are the multipliers used above. A cache that is written and never read costs more than no cache. How the model reuses this work internally is covered in [Inference and serving](inference_and_serving.md).

As a conversation or an agent run grows, recall of details can get worse. Anthropic calls this **context rot**. Four remedies:

| Remedy | What it does | Risk |
|---|---|---|
| Drop old tool results | Removes bulk that is already used | A needed detail is gone |
| Summarise ("compaction") | Replaces history with a short account | The summary may leave out a constraint |
| Notes outside the window | Saves decisions to a file and reads them back | Notes go stale |
| Fetch when needed | Keeps file names or links, loads content on demand | Extra steps and delay |

## Where it is used

- **Every product feature built on a language model**, from email drafts to form extraction.
- **[Retrieval-augmented generation](retrieval_augmented_generation.md)**, which is context engineering for documents.
- **[AI agents](ai_agents.md)**, where tool descriptions and history management decide success.
- **Coding assistants**, which read a project file of conventions at the start of each session.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Longer, detailed instructions | Fewer surprises on known cases | Cost, and rules that conflict with each other |
| More examples | Consistent format | The model imitates their accidents |
| Put everything in the window | Nothing needed is missing | Higher cost, more distraction |
| Select only what is relevant | Cheaper and often more accurate | Selection can miss the key fact |
| One large prompt | One call | Hard to test and to debug |
| A chain of small prompts | Each step testable | More calls and delay |
| Fine-tuning instead | Shorter prompts and a fixed style | Data, training and upkeep. See [fine-tuning](fine_tuning_and_small_models.md) |

## Common mistakes

1. **Assuming the model knows your situation.** It cannot see your screen, your files or last week's meeting unless you send them.
2. **Shouting and piling up rules.** Each fix for one failure adds a capital-letters rule, and soon rules contradict. Rewrite the section and explain the reason.
3. **Vague requests for quality.** "Be accurate and professional" changes little. Show what a good answer contains.
4. **Changing the prompt after one example.** You may fix that case and break five others. Run the case set.
5. **Putting secrets in the prompt.** Users can often get a model to repeat its instructions. Never put keys or private data there that the user must not see.
6. **Using the model for what code does better.** Arithmetic, sorting, exact lookups and permission checks belong in code.

## What strong engineers know

- **Read exactly what was sent.** Log the final assembled request, after templates and truncation. Many "model problems" are an empty variable or a document that was cut off.
- **Failures show what context is missing.** Ask what a person would have needed to answer correctly from this text alone. Often the answer is a fact, not a cleverer instruction.
- **Prompts are tied to a model.** A workaround for one model can harm its successor. When you upgrade, try deleting old rules and measure again.
- **The smallest sufficient context usually wins.** Every extra document is something to read, pay for and possibly be misled by. Add material when tests show the need.
- **Some problems are not prompt problems.** If the task needs data the model lacks, or a guarantee of correctness, the fix is retrieval, a tool or a check in code.

## Practice

1. **Rewrite a weak prompt (30 min).** Take "Summarise this" and add audience, length, purpose and what to leave out. Try both on three texts in any chat tool. *Done when* you can name two concrete differences.
2. **Stricter validation (1 hour).** Extend `check` so that `order_id` must be a letter followed by digits. *Done when* a bad id is rejected with a message a model could act on.
3. **Break the cache (30 min).** Change the second sample so the fixed part changes on every call, writing the cache each time. *Done when* you can show how much more it costs than no cache.
4. **Case set (2 hours).** Write 15 messages with their expected category, including rude, mixed-language and empty ones. *Done when* a script reports how many a prompt gets right.

## Check yourself

<details><summary>1. A prompt works in testing and fails for a user who pastes a very long document. Name two likely causes.</summary>

The document was cut off or pushed other material out of the window, or the instructions are now a tiny part of a very long input and are followed less well.
</details>

<details><summary>2. Why does adding today's date and time at the start of the system prompt raise cost?</summary>

It changes the prefix on every call, so nothing after it can be read from the cache. Put it near the end, or use only the date if that is enough.
</details>

<details><summary>3. The output is valid JSON that follows the schema. Can you use it without checks?</summary>

No. The shape is right, but values can be wrong or invented. Check them against real data where it matters.
</details>

<details><summary>4. Why give the reason behind a rule?</summary>

The model can then handle cases the rule did not mention, and is less likely to apply it where it makes no sense.
</details>

<details><summary>5. When is summarising the history dangerous?</summary>

When it drops a constraint stated earlier, such as "do not contact the customer". Keep such facts in a separate list that is always included.
</details>

## Watch and read

- [State of GPT](https://www.youtube.com/watch?v=bZQun8Y4L2A), Andrej Karpathy, Microsoft Build. How assistants are trained and why prompting tactics work.
- [A Hackers' Guide to Language Models](https://www.youtube.com/watch?v=jkrNMKz9pWU), Jeremy Howard. Practical use with code, including custom instructions.
- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), Anthropic. Context as a limited resource.
- [Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview), Claude documentation. A provider guide with a starting method.

## Sources

Checked December 2026.

- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (context rot, compaction, notes, fetching when needed)
- [Claude documentation: prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) (lifetimes, multipliers, exact prefix match)
- [OpenAI documentation: prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) (a second provider with different rules)
- [Claude documentation: structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) (schema-constrained output and its limits)
- [Claude documentation: prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) (success criteria before prompting)

_Last reviewed: 2026-12_
