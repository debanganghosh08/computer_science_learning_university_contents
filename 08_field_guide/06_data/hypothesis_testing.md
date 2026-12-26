# Hypothesis testing

> A way to ask whether a difference you measured is bigger than chance alone would usually produce.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Probability](../03_cs_core/probability.md), [Statistics](statistics.md) | [DAN302](../../03_majors/data_analysis/year_3/DAN302_business_statistics_and_experimentation/README.md), [DSC301](../../03_majors/data_science/year_3/DSC301_statistical_inference_and_modeling/README.md) |

## What it is and why it exists

You ship a new build. Ten requests to the old build averaged 311 ms and ten to the new one averaged 290 ms. Is the new build faster, or did you get a lucky ten?

Any two samples differ a little, even when nothing changed. A hypothesis test measures how surprising your difference would be **if nothing had changed**. If it would be very surprising, you stop believing that nothing changed.

Four terms do most of the work:

- **Null hypothesis (H₀):** the boring explanation. "Both builds have the same speed."
- **Alternative hypothesis (H₁):** what you would conclude instead. "The speeds differ."
- **p-value:** the probability of seeing a difference at least this large if H₀ were true.
- **Significance level (α):** the p-value below which you will reject H₀. You choose it before looking at the data. 0.05 is a habit, not a law of nature.

The idea took shape in the 1920s and 1930s. Ronald Fisher used p-values as a measure of evidence. Jerzy Neyman and Egon Pearson turned testing into a decision rule with known error rates. Modern practice mixes the two, which is one reason the p-value is so often misread.

## How it works

```mermaid
flowchart TD
    Q["Question: is the new build faster?"] --> H["Write H0 and H1, choose alpha"]
    H --> N["Work out the sample size you need"]
    N --> D["Collect the data once"]
    D --> T["Compute a test statistic"]
    T --> P["p-value: how rare is this if H0 is true?"]
    P -->|"p below alpha"| R["Reject H0, then report the size of the effect"]
    P -->|"p at or above alpha"| K["Not enough evidence. This does not prove H0"]
```

You can be wrong in two ways:

| | H₀ is really true | H₀ is really false |
|---|---|---|
| **You reject H₀** | Type I error, a false alarm. Its rate is α | Correct. Its rate is the **power** |
| **You do not reject H₀** | Correct | Type II error, a missed effect. Its rate is β = 1 − power |

Lowering α gives fewer false alarms and more missed effects. The way to reduce both is to collect more data or measure with less noise.

**Which test?** Pick by the kind of data:

| You compare | Common test | Watch out for |
|---|---|---|
| Two averages | Welch's t-test | Strong outliers in small samples |
| The same units before and after | Paired t-test | Treating the pairs as independent |
| Two rates, such as conversion | Two-proportion z-test | Very few successes in either group |
| Counts in categories | Chi-square test | Expected counts below about 5 |
| Anything, with few assumptions | Permutation test | Data that is not exchangeable, such as a time series |

## Worked example

**A permutation test needs no formula.** If the build makes no difference, the labels "old" and "new" are meaningless, so shuffling them should often give a gap as large as the real one. Count how often it does.

```python
import random
from statistics import mean

old = [310, 295, 342, 288, 301, 330, 315, 298, 322, 309]   # response time in ms, old build
new = [289, 301, 276, 295, 284, 310, 270, 292, 288, 299]   # response time in ms, new build

observed = mean(old) - mean(new)
pooled, n = old + new, len(old)
rng = random.Random(42)

shuffles, as_extreme = 100_000, 0
for _ in range(shuffles):
    rng.shuffle(pooled)                       # pretend the labels mean nothing
    diff = mean(pooled[:n]) - mean(pooled[n:])
    if abs(diff) >= abs(observed):            # two-sided: a gap in either direction counts
        as_extreme += 1

print(f"observed difference: {observed:.1f} ms")
print(f"p-value: {(as_extreme + 1) / (shuffles + 1):.4f}")
```

Output:

```text
observed difference: 20.6 ms
p-value: 0.0046
```

Only about 5 shuffles in 1,000 gave a gap this large, so chance is a poor explanation.

**For two rates, use the z-test.** Old checkout: 480 purchases from 10,000 visitors. New checkout: 552 from 10,000.

```python
from math import sqrt
from statistics import NormalDist

def two_proportion_test(success_a, n_a, success_b, n_b, confidence=0.95):
    pa, pb = success_a / n_a, success_b / n_b
    pooled = (success_a + success_b) / (n_a + n_b)
    z = (pb - pa) / sqrt(pooled * (1 - pooled) * (1 / n_a + 1 / n_b))
    p_value = 2 * (1 - NormalDist().cdf(abs(z)))
    margin = NormalDist().inv_cdf((1 + confidence) / 2) * sqrt(pa * (1 - pa) / n_a + pb * (1 - pb) / n_b)
    return z, p_value, (pb - pa - margin, pb - pa + margin)

z, p, (low, high) = two_proportion_test(480, 10_000, 552, 10_000)
print(f"z = {z:.2f}, p = {p:.4f}")
print(f"lift = {552/10_000 - 480/10_000:.2%}, 95% interval {low:.2%} to {high:.2%}")
```

Output:

```text
z = 2.30, p = 0.0214
lift = 0.72%, 95% interval 0.11% to 1.33%
```

The interval says more than the p-value. The lift is probably real, but it could be as small as 0.11 percentage points. Whether that pays for the work is a business question, and no test answers it.

## Where it is used

- **Product experiments.** Every [A/B test](ab_testing.md) ends in a hypothesis test, usually on a rate or an average per user.
- **Medicine.** Clinical trials name their main outcome and analysis before the data comes in, so the result cannot be chosen afterwards.
- **Manufacturing.** The NIST/SEMATECH handbook in the sources teaches these tests for checking whether a process has changed.
- **Performance work.** A benchmark that is 2% faster on one run is not evidence. Repeated runs and a test are.
- **Machine learning.** Comparing two models on the same test set is a paired comparison, because both models see the same examples.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Permutation test or bootstrap | Few assumptions, easy to explain | More computing, and care with dependent data |
| Classical formula (t, z, chi-square) | Instant answers and easy sample-size planning | Assumptions you must check |
| One-sided test | More power in one direction | You cannot claim harm if the result goes the other way |
| Stricter α, such as 0.01 | Fewer false alarms | A larger sample for the same power |
| Bayesian analysis | Direct statements such as "92% chance B is better" | You must choose and defend a prior |

Skip the test when you have the whole population and not a sample, when the decision is cheap to reverse, or when the effect is so large that nobody doubts it.

## Common mistakes

1. **Reading p as "the chance H₀ is true".** It is the chance of data like yours *given* H₀. The two can be far apart.
2. **Treating p > 0.05 as proof of no effect.** A small sample misses real effects. Report the interval, which shows what you cannot rule out.
3. **Testing many things and reporting the winner.** This simulation has 20 metrics and no real effect anywhere:

```python
import random

rng = random.Random(7)
experiments, metrics = 10_000, 20
false_alarm = corrected = 0
for _ in range(experiments):
    p_values = [rng.random() for _ in range(metrics)]   # no real effect: p is uniform on 0..1
    false_alarm += min(p_values) < 0.05
    corrected += min(p_values) < 0.05 / metrics         # Bonferroni

print(f"one or more 'wins' with no real effect: {false_alarm / experiments:.0%}")
print(f"after Bonferroni correction:            {corrected / experiments:.0%}")
```

Output:

```text
one or more 'wins' with no real effect: 64%
after Bonferroni correction:            5%
```

4. **Stopping as soon as p drops below 0.05.** Checking again and again raises the false-alarm rate far above α. Fix the sample size first, or use a sequential method built for repeated looks.
5. **Ignoring the unit of analysis.** A million page views from 2,000 users is closer to 2,000 observations than to a million.

## What strong engineers know

- **Significant is not the same as important.** With 50 million users, a 0.01% change can be significant and worthless. Decide the smallest effect worth having before you start, and size the sample for that.
- **Power decides what a "no result" means.** At 30% power you miss seven real effects in ten. The significant results you do get also tend to overstate the effect, because only lucky, large samples cross the line.
- **p-values are uniform when nothing is going on.** Run an A/A test, where both groups get the same thing, a few hundred times. If the p-values are not spread evenly from 0 to 1, your pipeline is broken. Fix that before trusting any A/B result.
- **Most tests are the same idea.** Compute a number, find out how it behaves when H₀ is true, and see how far out yours falls. Once that is clear, simulation can replace almost any formula you forget.
- **The analysis plan is part of the experiment.** Writing down the metric, the test and the stopping rule in advance removes the choices that let honest people fool themselves.

## Practice

1. **Reproduce and break it (30 min).** Run the permutation test with only the first four values of each list. *Done when* you can explain why the p-value changed although the average gap is similar.
2. **Build an A/A checker (1 hour).** Simulate 1,000 experiments in which both groups convert at 5%, run `two_proportion_test` on each, and print a text histogram of the p-values. *Done when* roughly 5% fall below 0.05 and the histogram is flat.
3. **Measure power (2 hours).** Simulate a true lift from 4.8% to 5.3% and find, by trial, the sample size per group that detects it 80% of the time at α = 0.05. *Done when* your answer is within 10% of the formula on the [A/B testing](ab_testing.md) page.

## Check yourself

<details><summary>1. A test gives p = 0.03. Your manager says there is a 97% chance the feature works. What do you say?</summary>

The p-value assumes the feature does nothing and says data like this would then appear about 3% of the time. It does not give the chance that the feature works. That also depends on how plausible the effect was to begin with.
</details>

<details><summary>2. You double the sample size and nothing else changes. What happens to the Type I and Type II error rates?</summary>

The Type I rate stays at α, because you set it. The Type II rate falls, so power rises.
</details>

<details><summary>3. Why is a paired test better when two models are scored on the same examples?</summary>

Some examples are hard for both models. Pairing removes that shared variation, so the difference between the models stands out with less data.
</details>

<details><summary>4. A dashboard shows 40 metrics and two are significant at 0.05. How worried or excited should you be?</summary>

Neither. With 40 independent metrics and no real effect you would expect about 40 × 0.05 = 2 false alarms. Correct for the number of tests, or confirm those two in a fresh experiment.
</details>

<details><summary>5. When is a permutation test the wrong choice?</summary>

When observations cannot be swapped freely under H₀, as with a time series, or several rows from one user. Shuffle whole blocks or whole users instead.
</details>

## Watch and read

- [Statistics Without the Agonizing Pain](https://www.youtube.com/watch?v=5Dnw46eC-0o), John Rauser. The shuffle test, explained in minutes. Start here.
- [Statistics for Hackers](https://www.youtube.com/watch?v=Iq9DzN6mvYA), Jake Vanderplas, PyCon 2016. How a loop replaces most formulas.
- [Statistics 110, lecture 1](https://www.youtube.com/watch?v=KbB0FjPg0mw), Joe Blitzstein, Harvard. The full course, for the probability underneath.
- [OpenIntro Statistics](https://openintro.org/book/os/). A free textbook with exercises on inference.

## Sources

Checked December 2026.

- [NIST/SEMATECH e-Handbook, 7.1.3: What are statistical tests?](https://www.itl.nist.gov/div898/handbook/prc/section1/prc13.htm) (hypotheses, significance level, error types)
- [NIST/SEMATECH e-Handbook, 7.3.3: How can we determine whether two processes produce the same proportion of defectives?](https://www.itl.nist.gov/div898/handbook/prc/section3/prc33.htm) (two-proportion test)
- [Python documentation: statistics](https://docs.python.org/3/library/statistics.html) (`NormalDist`)
- [SciPy documentation: permutation_test](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.permutation_test.html) (a maintained implementation, and when samples are exchangeable)

_Last reviewed: 2026-12_
