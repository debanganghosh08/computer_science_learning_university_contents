# Evaluating LLM systems

> A repeatable test that tells you whether a change to a prompt, model or pipeline made your product better or worse.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 22 minutes | [Evaluating models honestly](model_evaluation.md), [Hypothesis testing](../06_data/hypothesis_testing.md) | [AIE305](../../03_majors/ai_engineering/year_3/AIE305_evaluating_llm_systems/README.md), [OV12B](../../04_overlaps/OV12_agent_infrastructure_platform/OV12B_agent_evaluation_and_reliability_engineering/README.md), [QAE402](../../03_majors/software_quality_test_engineering/year_4/QAE402_testing_ai_systems_evals_and_non_determinism/README.md) |

## What it is and why it exists

You change one line of a prompt. You try three questions, the answers look better, and you ship. A week later users report that the bot now refuses refunds it used to explain. Nobody saw it, because nobody checked those questions.

Ordinary tests expect one exact output. A language model can answer correctly in a thousand ways, and may answer differently each time. So you need a different kind of test, usually called an **eval**:

1. A set of **cases**: inputs, each with a note on what a good result looks like.
2. The **system under test**: your whole pipeline, not only the model.
3. A **grader**: something that marks each output, often as pass or fail.
4. A **summary** you can compare between versions.

The **golden set** is the collection of cases you trust, checked by people who know the subject. It is the written definition of "good" for your product. Without it, every argument about quality is one person's impression against another's.

## How it works

```mermaid
flowchart LR
    F["Real failures and user questions"] --> G["Golden set"]
    G --> R["Run the current system on every case"]
    R --> M["Grade each output"]
    M --> C{"Better, and nothing important broken?"}
    C -->|"no"| X["Read the failures, change the system"]
    X --> R
    C -->|"yes"| S["Release to some users"]
    S --> O["Watch online signals"]
    O --> F
```

**Building the golden set.** Start with 20 to 50 cases taken from real failures. That is enough while changes have large effects. Include normal requests, hard ones, requests the system should refuse, and questions it cannot answer. Keep separate tags for each group, so that you can see which group got worse.

**Read before you automate.** Read many real outputs and write down, in plain words, what is wrong with the bad ones. Group the notes. The groups become your graders and tell you which failures are common.

**Graders.** Use the simplest one that can judge the property:

| Grader | Good for | Weakness |
|---|---|---|
| Code: exact match, pattern, schema, unit test | Facts with one form, structured output, code | Rejects valid answers phrased differently |
| Model as judge | Tone, completeness, faithfulness to sources | Biased, varies between runs, costs money |
| Human | The reference for everything else | Slow and expensive |

Prefer checking the **outcome** to checking the words. For an agent that books a meeting, look in the calendar. The sentence "I booked it" proves nothing.

**Model judges.** Here a second model reads the output and applies a rubric, a written list of criteria. Ask narrow questions with a yes or no answer ("Does the reply state the refund window?") instead of "Rate from 1 to 10". A 2023 study by Zheng and others found that strong judges can agree with people about as often as people agree with each other, and also found clear biases:

- **Position bias:** preferring the answer shown first (or second). Swap the order and judge twice.
- **Verbosity bias:** preferring longer answers. Say in the rubric that length is not quality, and check.
- **Self-enhancement bias:** favouring answers from itself or a close relative.

## Worked example

**Is 86% really better than 78%?** Both versions ran on the same 100 cases. A **bootstrap** answers this without formulas: draw 100 cases at random with replacement, compute the average, repeat thousands of times, and see how widely the averages spread. The middle 95% is a **confidence interval**, a range of values that fit your data.

```python
import random

# example results: 1 = pass, 0 = fail, the same 100 cases run on both versions
old = [1] * 74 + [1] * 4 + [0] * 12 + [0] * 10
new = [1] * 74 + [0] * 4 + [1] * 12 + [0] * 10

def bootstrap(values, rng, resamples=5000):
    """Resample the cases with replacement and see how much the average moves."""
    n = len(values)
    means = sorted(sum(rng.choices(values, k=n)) / n for _ in range(resamples))
    return means[int(0.025 * resamples)], means[int(0.975 * resamples) - 1]

rng = random.Random(1)
for name, results in [("old", old), ("new", new)]:
    low, high = bootstrap(results, rng)
    print(f"{name}: pass rate {sum(results) / len(results):.0%}, 95% interval {low:.0%} to {high:.0%}")

# paired: look at the change on each case, which removes "some cases are just hard"
change = [n - o for o, n in zip(old, new)]
low, high = bootstrap(change, rng)
print(f"difference: {sum(change) / len(change):+.0%}, 95% interval {low:+.1%} to {high:+.1%}")
print(f"fixed {change.count(1)} cases, broke {change.count(-1)} cases")
```

Output:

```text
old: pass rate 78%, 95% interval 70% to 86%
new: pass rate 86%, 95% interval 79% to 93%
difference: +8%, 95% interval +1.0% to +16.0%
fixed 12 cases, broke 4 cases
```

The two separate intervals overlap, which might suggest no difference. The paired interval, which is the right one here, stays above zero. It only just does, so the gain could be small. And four cases broke: open them before you celebrate.

**Can you trust the judge?** Label some outputs yourself and compare. Raw agreement flatters a judge when most answers pass.

```python
# example labels for 50 answers: (human verdict, model judge verdict), 1 = acceptable
pairs = [(1, 1)] * 34 + [(1, 0)] * 2 + [(0, 1)] * 8 + [(0, 0)] * 6

n = len(pairs)
agree = sum(h == j for h, j in pairs) / n
human_yes = sum(h for h, _ in pairs) / n
judge_yes = sum(j for _, j in pairs) / n
by_luck = human_yes * judge_yes + (1 - human_yes) * (1 - judge_yes)
kappa = (agree - by_luck) / (1 - by_luck)          # Cohen's kappa: agreement beyond luck

bad = [j for h, j in pairs if h == 0]
good = [j for h, j in pairs if h == 1]
print(f"raw agreement:            {agree:.0%}")
print(f"agreement expected by luck: {by_luck:.0%}")
print(f"Cohen's kappa:            {kappa:.2f}")
print(f"good answers it accepts:  {sum(good) / len(good):.0%}")
print(f"bad answers it catches:   {bad.count(0) / len(bad):.0%}")
```

Output:

```text
raw agreement:            80%
agreement expected by luck: 65%
Cohen's kappa:            0.43
good answers it accepts:  94%
bad answers it catches:   43%
```

"80% agreement" sounds fine. But this judge misses more than half of the bad answers, which is the job you hired it for. Improve the rubric, then measure again on fresh labels.

## Gates, repeated runs and online signals

A **regression gate** is a rule in your build pipeline that blocks a release. A sensible one has two parts: cases that must always pass (safety, money, legal wording), and an overall score that must not drop by more than the noise. See [CI/CD](../05_cloud_and_operations/ci_cd.md).

Keep two sets apart. **Regression evals** cover what already works and should pass nearly always. **Capability evals** cover what you are trying to achieve and start with a low score.

Because outputs vary, run important cases several times. "Succeeds at least once in 3 tries" and "succeeds all 3 times" are very different promises. If each try succeeds 75% of the time and tries are independent, all three succeed only about 42% of the time.

Offline evals are a rehearsal. Once live, watch what people do: did they accept the suggestion, edit it, ask the same thing again, escalate to a person, press thumbs down? Also watch cost and delay. Sample real conversations for grading, with personal data removed, and add each new kind of failure to the golden set. To compare two versions on real users, run an [A/B test](../06_data/ab_testing.md).

## Public benchmarks and contamination

Public benchmarks help you shortlist models. They do not tell you how a model will do on your task. A large problem is **contamination**: test questions or their answers appear in the model's training data, so the score partly measures memory. In February 2026 OpenAI said it would stop reporting scores on SWE-bench Verified, a well-known coding benchmark, giving contamination as a main reason. Your private golden set is valuable exactly because no model has been trained on it.

## Where it is used

- **Before changing model or prompt.** Providers retire models, and an eval set tells you in an hour what the replacement breaks.
- **Retrieval systems**, where search and answers are scored separately. See [Retrieval-augmented generation](retrieval_augmented_generation.md).
- **Agents**, graded on the final state of files, databases or tickets.
- **Safety testing**, with cases the system must refuse and harmless cases it must not refuse.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Few well-chosen cases | Fast runs you can read fully | Only large changes are visible |
| Many cases | Small effects become measurable | Cost, time and upkeep |
| Pass or fail | Clear decisions | Loses degrees of quality |
| Scale of 1 to 5 | More detail | Graders disagree on what a 3 is |
| Judge model | Scales to thousands of outputs | Needs checking against people, again after each judge change |
| Synthetic cases | Coverage of rare situations | May not look like real users |

## Common mistakes

1. **Choosing by feel.** Trying a few examples by hand favours whatever you tried last.
2. **Tuning on the test set.** If you edit the prompt until these 50 cases pass, they no longer show how it does on new ones. Keep a held-out set.
3. **One average score.** It can rise while the most important group falls. Report by tag.
4. **Trusting the judge without labels.** An unchecked judge is a second unknown system grading the first.
5. **Ignoring grader bugs.** A sudden drop is often a broken parser or an expected answer that is now out of date. Read the failures first.
6. **Changing several things at once.** You cannot tell which one helped.

## What strong engineers know

- **The golden set is the product specification.** Writing down what a correct answer is forces decisions that the team had been avoiding. Disagreement between two labellers usually means the requirement is unclear, not that one of them is careless.
- **Noise floors come first.** Run the same version twice before comparing two versions. If the score moves by 4 points with no change, a 3-point gain is nothing.
- **Failures are data, scores are a summary.** Teams improve by reading what went wrong and sorting it into types. A dashboard alone never says what to fix.
- **Evals go stale.** Users change, the product changes, and a saturated set stops discriminating. Retire easy cases to the regression set and keep adding hard ones.
- **Sample size is arithmetic.** With 50 cases, one case is 2 points. Do not report decimals, and do not expect to detect a 1% change.

## Practice

1. **Write 20 cases (1 hour).** Pick a task such as summarising a support ticket. For each case write the input and two or three yes or no checks. *Done when* a friend can grade an output using only your checks.
2. **Code graders (1 hour).** Write functions for three of the checks and print pass or fail per case. *Done when* one deliberately bad output fails each check.
3. **Noise and gate (2 hours).** Extend the first sample into a script that exits with an error if any "critical" case fails or the lower end of the paired interval is below minus 3 points. *Done when* you can show one change it blocks and one it allows.
4. **Calibrate a judge (half a day).** Label 50 outputs, run a judge prompt, compute kappa and the share of bad outputs caught. *Done when* you have improved the rubric once and re-measured on 50 new ones.

## Check yourself

<details><summary>1. Your pass rate went from 82% to 84% on 50 cases. What do you say?</summary>

That is one case. It is well within noise. Run more cases, repeat runs, and look at which cases changed.
</details>

<details><summary>2. Why compare two versions on the same cases?</summary>

The difficulty of each case then cancels out. A paired comparison detects a smaller difference with the same number of cases.
</details>

<details><summary>3. A judge always prefers the longer of two answers. What can you do?</summary>

Judge one answer at a time against specific criteria, state that length is not a criterion, swap order in pairwise tests, and measure the judge against human labels.
</details>

<details><summary>4. A model tops a public benchmark but does badly on your task. Why might that be?</summary>

The benchmark may test a different skill, and its questions may have leaked into training data. Only your own cases measure your task.
</details>

<details><summary>5. For a payment agent, would you rather report "at least one of 5 tries succeeds" or "all 5 succeed"?</summary>

All 5. A customer gets one try, and every try must work and do no harm.
</details>

## Watch and read

- [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), Anthropic. Practical advice on cases, graders and suites.
- [Judging LLM-as-a-Judge](https://arxiv.org/abs/2306.05685), Zheng and others. What model judges get right and wrong.
- [Why SWE-bench Verified no longer measures frontier coding capabilities](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), OpenAI. A concrete case of a benchmark wearing out.
- [OpenIntro Statistics](https://openintro.org/book/os/). A free textbook for the intervals and tests behind all of this.

## Sources

Checked December 2026.

- [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (20 to 50 starting tasks, grader types, regression and capability evals, repeated trials)
- [Zheng et al., Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) (agreement and biases)
- [OpenAI: Why SWE-bench Verified no longer measures frontier coding capabilities](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) (February 2026, contamination)
- [Python documentation: random](https://docs.python.org/3/library/random.html) (`choices` for sampling with replacement)
- [scikit-learn: cohen_kappa_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html) (a maintained implementation of kappa)

_Last reviewed: 2026-12_
