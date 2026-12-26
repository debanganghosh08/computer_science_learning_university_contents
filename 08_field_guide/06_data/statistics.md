# Statistics you will actually use

> How to say something true about many things after measuring only some of them, and how sure you are allowed to be.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 30 minutes | [Probability](../03_cs_core/probability.md) | [FND116](../../01_year_1_foundations/semester_2/FND116_probability_and_statistics_i/README.md), [DAN302](../../03_majors/data_analysis/year_3/DAN302_business_statistics_and_experimentation/README.md), [DSC301](../../03_majors/data_science/year_3/DSC301_statistical_inference_and_modeling/README.md) |

## What it is and why it exists

Your service handled 40 million requests yesterday. You looked at 500 of them. What can you say about the rest?

**Statistics** answers that kind of question. The whole group you care about is the **population**. The part you measured is the **sample**. A number computed from a sample, such as its average, is a **statistic**, and it is an estimate of the unknown value in the population.

Every estimate has two kinds of error:

- **Random error:** a different sample would give a slightly different number. More data shrinks it.
- **Bias:** the sample differs from the population in a systematic way. More data does **not** shrink it.

A survey of your app's happiest users, however large, will not tell you why people left.

## How it works

```mermaid
flowchart LR
    P["Population (unknown truth)"] -->|"sampling"| S["Sample (what you have)"]
    S --> E["Estimate: mean, median, rate"]
    E --> U["Uncertainty: standard error, interval"]
    U --> C["Claim about the population"]
    B["Bias in how you sampled"] -.->|"not fixed by more data"| C
```

### Describe the data first

| Measure | Meaning | Use it when |
|---|---|---|
| Mean | Total divided by count | You care about the total, such as revenue |
| Median | The middle value | Data is skewed and you want the typical case |
| Percentile (p90, p99) | 90% or 99% of values are at or below it | Latency, delivery time, anything with a long tail |
| Standard deviation | Typical distance from the mean | Data is roughly symmetric |
| Interquartile range | Width of the middle half | Outliers would distort the standard deviation |

Here is why the choice matters. These are 20 response times, two of them slow.

```python
from statistics import mean, median, stdev, quantiles

latency = [82, 85, 88, 90, 91, 93, 95, 96, 99, 101,
           104, 106, 109, 113, 118, 124, 133, 150, 420, 1900]   # example, ms

cuts = quantiles(latency, n=100, method="inclusive")
print(f"mean {mean(latency):.0f}   median {median(latency):.1f}   stdev {stdev(latency):.0f}")
print(f"p90 {cuts[89]:.0f}   p99 {cuts[98]:.0f}")
print(f"requests faster than the mean: {sum(x < mean(latency) for x in latency)} of {len(latency)}")
```

Output:

```text
mean 210   median 102.5   stdev 404
p90 177   p99 1619
requests faster than the mean: 18 of 20
```

The "average request" takes 210 ms, yet 18 of 20 are faster than that. One slow request moved the mean.

### Standard error: how much an estimate wobbles

The **standard deviation** describes how spread out the individual values are. The **standard error** describes how spread out your estimate would be if you repeated the sampling. For a mean it is `sigma / sqrt(n)`, where `sigma` is the standard deviation and `n` the sample size. A simulation shows it, even on very skewed data:

```python
import random
from math import sqrt
from statistics import mean, pstdev

rng = random.Random(11)
population = [rng.expovariate(1 / 50) for _ in range(200_000)]   # very skewed, mean near 50
print(f"population mean {mean(population):.1f}, stdev {pstdev(population):.1f}")

for n in (25, 100, 400, 1600):
    means = [mean(rng.sample(population, n)) for _ in range(2_000)]
    print(f"n={n:>4}: sample means spread {pstdev(means):5.2f}   "
          f"formula sigma/sqrt(n) {pstdev(population) / sqrt(n):5.2f}")
```

Output:

```text
population mean 50.0, stdev 49.8
n=  25: sample means spread 10.05   formula sigma/sqrt(n)  9.97
n= 100: sample means spread  4.88   formula sigma/sqrt(n)  4.98
n= 400: sample means spread  2.46   formula sigma/sqrt(n)  2.49
n=1600: sample means spread  1.26   formula sigma/sqrt(n)  1.25
```

Four times the data halves the error. That square root is why the last bit of precision is so expensive.

### Confidence intervals

A **95% confidence interval** is a range built by a method that captures the true value in 95% of repeated samples. For a mean from a large sample it is roughly `estimate ± 1.96 × standard error`.

It does not mean "there is a 95% chance the truth is inside this particular range". It describes the method, not one result. In practice, read it as "values that fit the data reasonably well".

### The bootstrap: intervals for anything

There is a simple formula for the standard error of a mean. There is none for many other numbers, such as a median. The **bootstrap** treats your sample as a stand-in for the population: draw from it again and again, with replacement, and see how much the statistic moves.

```python
import random
from statistics import median

sample = [12, 14, 15, 15, 16, 17, 18, 18, 19, 20,
          21, 22, 24, 25, 27, 30, 34, 41, 55, 90]     # example: days to close a ticket

def bootstrap_interval(data, statistic, resamples=10_000, seed=5):
    rng = random.Random(seed)
    values = sorted(statistic(rng.choices(data, k=len(data)))   # draw WITH replacement
                    for _ in range(resamples))
    return values[int(0.025 * resamples)], values[int(0.975 * resamples)]

print("median:", median(sample))
print("95% interval for the median:", bootstrap_interval(sample, median))
```

Output:

```text
median: 20.5
95% interval for the median: (17.5, 26.0)
```

The bootstrap cannot invent data. With a small or biased sample, or for extremes such as the maximum, it gives confident nonsense.

## Worked example

**Correlation and regression.** Do bigger codebases take longer to build?

**Correlation** (`r`) measures how close two variables are to a straight-line relationship, from -1 to 1. **Linear regression** finds the line `y = a + b·x` that makes the squared vertical misses as small as possible.

```python
from statistics import correlation, linear_regression

size_kloc = [2, 4, 5, 7, 9, 12, 15, 18]            # made-up data: code size, thousand lines
build_s   = [31, 39, 48, 55, 70, 83, 104, 118]     # build time in seconds

slope, intercept = linear_regression(size_kloc, build_s)
r = correlation(size_kloc, build_s)
residuals = [y - (intercept + slope * x) for x, y in zip(size_kloc, build_s)]

print(f"build_s = {intercept:.1f} + {slope:.2f} * kloc")
print(f"r = {r:.3f}, r squared = {r * r:.3f}")
print("largest miss:", f"{max(residuals, key=abs):+.1f} s")
print(f"predicted at 500 kloc: {intercept + slope * 500:.0f} s  (do not believe this)")
```

Output:

```text
build_s = 18.6 + 5.55 * kloc
r = 0.998, r squared = 0.996
largest miss: -2.4 s
predicted at 500 kloc: 2794 s  (do not believe this)
```

How to read it:

- **Slope:** each extra thousand lines goes with about 5.6 more seconds.
- **r squared:** the line accounts for almost all the variation in this data.
- **Residuals:** the misses. Plot them. A curve in the residuals means a straight line is the wrong shape.
- **Range:** the data stops at 18 thousand lines. The prediction at 500 is **extrapolation**, and nothing in the data supports it.

None of this shows that size *causes* slow builds. That needs a different argument: see [causal inference](causal_inference.md).

**Effect size: how big, not just whether.** A p-value mixes the size of an effect with the amount of data. An **effect size** reports the size alone. It can be a raw difference (7 marks), a ratio (1.2 times the conversion rate) or a standardised difference such as **Cohen's d**, which is the difference divided by the standard deviation.

```python
from math import sqrt
from statistics import NormalDist, mean, stdev
import random

def describe(a, b):
    diff = mean(b) - mean(a)
    pooled = sqrt((stdev(a) ** 2 + stdev(b) ** 2) / 2)
    se = sqrt(stdev(a) ** 2 / len(a) + stdev(b) ** 2 / len(b))
    p = 2 * (1 - NormalDist().cdf(abs(diff / se)))
    shown = "< 0.0001" if p < 0.0001 else f"= {p:.4f}"
    return f"diff {diff:5.2f}   d = {diff / pooled:.2f}   p {shown}"

rng = random.Random(8)
def scores(n, centre):                    # made-up test scores, stdev 15
    return [rng.gauss(centre, 15) for _ in range(n)]

print("huge sample, tiny effect:  ", describe(scores(200_000, 70), scores(200_000, 70.3)))
print("small sample, larger effect:", describe(scores(40, 70), scores(40, 80)))
```

Output:

```text
huge sample, tiny effect:   diff  0.28   d = 0.02   p < 0.0001
small sample, larger effect: diff  7.21   d = 0.51   p = 0.0235
```

The first result has the more impressive p-value and the less useful effect.

## Where it is used

- **Monitoring.** Service targets are written as percentiles ("p99 under 300 ms"), because averages hide the slow requests users notice.
- **Experiments.** [A/B tests](ab_testing.md) use standard errors to size a test and intervals to report it.
- **Manufacturing.** Control charts decide whether a change in measurements is ordinary noise or a real shift. The NIST/SEMATECH handbook covers this.
- **Machine learning.** An accuracy of 91% on 200 test examples has a standard error of about 2 percentage points, so a rival at 92% may not be better.
- **Public health and policy.** Surveys weight their samples so that groups who answer less often still count in proportion.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Mean | Uses every value and adds up to totals | Pulled by outliers |
| Median | Stable with skew and outliers | Ignores how extreme the extremes are |
| Formula interval | Instant, and lets you plan sample size | Assumptions about shape and independence |
| Bootstrap interval | Works for almost any statistic | Computing time, and weak for tiny samples and extremes |
| Larger sample | Less random error | Money and time, and no help against bias |
| Stratified sample (sample each group separately) | Small groups are not missed | You must know the groups and their sizes |

## Common mistakes

1. **Averaging percentiles.** The mean of ten servers' p99 values is not the p99 of the system. Combine the raw values or histograms, then take the percentile.
2. **Survivorship bias.** You study only the things that are still there: successful startups, users who did not leave, requests that did not time out.
3. **Regression to the mean, read as an effect.** Pick the worst performers and they will tend to improve by themselves.

```python
import random
from statistics import mean

rng = random.Random(2)
skill = [rng.gauss(60, 8) for _ in range(10_000)]
test1 = [s + rng.gauss(0, 8) for s in skill]       # score = skill + luck
test2 = [s + rng.gauss(0, 8) for s in skill]       # same skill, new luck

order = sorted(range(10_000), key=test1.__getitem__)
for name, group in (("bottom 10%", order[:1000]), ("top 10%", order[-1000:])):
    print(f"{name:<10} first test {mean(test1[i] for i in group):.1f}   "
          f"second test {mean(test2[i] for i in group):.1f}")
```

Output:

```text
bottom 10% first test 40.4   second test 49.7
top 10%    first test 79.9   second test 69.8
```

Nobody was coached or scolded. A training course given to the bottom group would look like a success.

4. **Trusting `r` without a picture.** A curve, two separate clusters or one outlier can all produce the same `r`. The [data visualisation](data_visualization.md) page shows four such datasets.
5. **Forgetting that rows may not be independent.** A thousand measurements from one machine are not a thousand machines.
6. **Reporting a number with no spread and no sample size.** "Satisfaction rose to 4.2" means little if nine people answered.

## What strong engineers know

- **How the data arrived matters more than the method.** Before any formula, ask who or what could not appear in this table. Timeouts that are never logged make a slow system look fast.
- **The right unit changes everything.** Decide what one independent observation is: a user, a day, a server. Using rows as units usually gives intervals that are far too narrow.
- **Small groups produce extreme results.** A shop with five reviews is more likely to be at the top or bottom of a ranking than one with five thousand. Show counts, or pull small groups toward the overall average before ranking them.
- **Simulation is a debugging tool.** If you are not sure a method applies, generate data where you know the truth and run the method on it. If it does not recover the truth there, it will not on real data.
- **Plot before and after modelling.** A histogram of the raw values and a plot of residuals catch wrong units, duplicated rows and impossible values that summaries hide.

## Practice

1. **Know your own latency (45 min).** Collect 200 timings of any command or web request you control. Report median, p90, p99 and a bootstrap interval for the median. *Done when* you can say why the mean and median differ.
2. **Coverage check (1 hour).** Draw 1,000 samples of size 30 from the skewed population above, build `mean ± 1.96 × standard error` for each, and count how often the true mean is inside. *Done when* you can explain why the answer is below 95%.
3. **Rank with small counts (2 hours).** Simulate 500 products with the same true rating and very different numbers of reviews. *Done when* you show that the top and bottom of the ranking are dominated by products with few reviews.

## Check yourself

<details><summary>1. A report says average salary in a team is far above the median. What does that tell you?</summary>

The distribution is skewed: a few high salaries pull the mean up. Most people earn less than the average.
</details>

<details><summary>2. How much more data do you need to cut the standard error to a third?</summary>

Nine times as much, because the error falls with the square root of the sample size.
</details>

<details><summary>3. A phone survey of 100,000 people calls only landlines. Is it accurate because it is large?</summary>

No. It has little random error and possibly a lot of bias, because people with landlines differ from people without them.
</details>

<details><summary>4. Two variables have r = 0. Are they unrelated?</summary>

Not necessarily. `r` measures straight-line relationships only. A perfect U shape can have an `r` near zero.
</details>

<details><summary>5. The ten stores with the worst sales last month got a new manager, and sales rose. What else explains it?</summary>

Regression to the mean. Some of them had a bad month by chance and would have improved anyway. Compare with similar poor stores that did not change manager.
</details>

## Watch and read

- [Statistics for Hackers](https://www.youtube.com/watch?v=Iq9DzN6mvYA), Jake Vanderplas, PyCon 2016. Simulation, shuffling and bootstrap with very little maths.
- [How We're Fooled By Statistics](https://www.youtube.com/watch?v=1tSqSMOyNFE), Veritasium. Regression to the mean, with a well-known story about pilot training.
- [Statistics 110, lecture 1](https://www.youtube.com/watch?v=KbB0FjPg0mw), Joe Blitzstein, Harvard. Start of a full probability course.
- [OpenIntro Statistics](https://www.openintro.org/book/os/). A free textbook with exercises.

## Sources

Checked December 2026.

- [NIST/SEMATECH e-Handbook, 7.1.4: What are confidence intervals?](https://www.itl.nist.gov/div898/handbook/prc/section1/prc14.htm)
- [NIST/SEMATECH e-Handbook, 1.3.5.2: Confidence limits for the mean](https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm) (how to read an interval)
- [NIST/SEMATECH e-Handbook, 1.3.3.4: Bootstrap plot](https://www.itl.nist.gov/div898/handbook/eda/section3/bootplot.htm) (resampling and its limits)
- [Python documentation: statistics](https://docs.python.org/3/library/statistics.html) (`quantiles`, `correlation`, `linear_regression`)

_Last reviewed: 2026-12_
