# A/B testing and online experiments

> Show two versions to randomly chosen groups of real users, at the same time, and let their behaviour decide which one is better.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 30 minutes | [Hypothesis testing](hypothesis_testing.md), [Statistics](statistics.md) | [DSC304](../../03_majors/data_science/year_3/DSC304_experimental_design_and_causal_inference/README.md), [DAN302](../../03_majors/data_analysis/year_3/DAN302_business_statistics_and_experimentation/README.md), [MOB404](../../03_majors/mobile_engineering/year_4/MOB404_mobile_analytics_experimentation_and_growth/README.md) |

## What it is and why it exists

A shop changes its checkout page on Monday. Purchases rise 6% that week. Was it the new page? It could also be salary day, a festival sale, a competitor's outage or an advertisement. A before-and-after comparison cannot separate these.

An **A/B test** can. Each visitor is assigned at random to the old page (the **control**) or the new page (the **treatment**). Both run during the same days. Salary day affects both groups equally. Random assignment also balances things you never thought to measure, such as patience or phone quality. What is left is the effect of the change, plus some chance noise that statistics can measure.

Terms used on this page:

- **Variant:** one of the versions being compared.
- **Randomisation unit:** the thing you assign at random, usually a user.
- **Primary metric:** the one number that decides the test, chosen in advance. Also called the overall evaluation criterion (OEC).
- **Guardrail metric:** a number that must not get worse, such as page load time, crash rate or refunds.
- **Minimum detectable effect (MDE):** the smallest change you want the test to be able to find.
- **Power:** the chance that the test finds an effect of that size if it really exists.

## How it works

```mermaid
flowchart TD
    H["Hypothesis and one primary metric"] --> S["Choose MDE, compute sample size and duration"]
    S --> A["Random assignment, stable per user"]
    A --> C["Control"]
    A --> T["Treatment"]
    C --> R["Is the split what you planned?"]
    T --> R
    R -->|"no"| F["Sample ratio mismatch: find the bug, discard results"]
    R -->|"yes"| E["Effect with interval, plus guardrails"]
    E --> D["Ship, iterate or drop"]
```

### Choosing the randomisation unit

| Unit | Good for | Problem |
|---|---|---|
| User (account or device ID) | Most product changes | Logged-out users with two devices count twice |
| Session or page view | Back-end changes the user cannot notice | The same person may see both versions |
| Request | Performance and infrastructure changes | Same, and requests from one user are not independent |
| Cluster (company, classroom, city) | Features people share with each other | Far fewer units, so much less power |
| Time slot per region | Marketplaces with shared supply | Effects carry over from one slot to the next |

### Assigning users

You do not need a table of who is in which group. Hash the user ID together with the experiment name. The same input always gives the same bucket, and a different experiment name shuffles everyone again.

```python
import hashlib
from collections import Counter

def variant(user_id, experiment, treatment_share=0.5):
    key = f"{experiment}:{user_id}".encode()
    bucket = int.from_bytes(hashlib.sha256(key).digest()[:8], "big") % 10_000
    return "treatment" if bucket < treatment_share * 10_000 else "control"

print(variant("user-1042", "new-checkout"), variant("user-1042", "new-checkout"))
users = [f"user-{i}" for i in range(100_000)]
a = [variant(u, "new-checkout") for u in users]
b = [variant(u, "blue-button") for u in users]
print(sorted(Counter(a).items()))
both = sum(x == y == "treatment" for x, y in zip(a, b))
print(f"in treatment of both experiments: {both / len(users):.1%}")
```

Output:

```text
control control
[('control', 49910), ('treatment', 50090)]
in treatment of both experiments: 25.2%
```

The two experiments overlap in about a quarter of users, which is what independent coin flips would give. This is why one product can run many experiments at once. Do not use Python's built-in `hash()` here: for strings it changes between program runs.

### The sample size formula

For a metric that is a rate, such as conversion, the number of users needed **in each group** is:

```text
        ( z_alpha * sqrt(2 * p * (1 - p))  +  z_power * sqrt(p1*(1-p1) + p2*(1-p2)) )^2
  n =   -------------------------------------------------------------------------------
                                        (p2 - p1)^2
```

Here `p1` is today's rate, `p2` is the rate you want to be able to detect, and `p` is their average. `z_alpha` is 1.96 for a two-sided test at α = 0.05. `z_power` is 0.84 for 80% power.

The important part is the bottom: the difference is squared. To detect an effect half as large, you need about four times as many users.

## Worked example

**Plan.** The checkout converts at 4.8%. A rise to 5.3% would be worth shipping. How long must the test run?

```python
from math import ceil, sqrt
from statistics import NormalDist

def sample_size(p1, p2, alpha=0.05, power=0.80):
    """Users needed in EACH group to tell rate p1 apart from rate p2 (two-sided)."""
    z_alpha = NormalDist().inv_cdf(1 - alpha / 2)
    z_power = NormalDist().inv_cdf(power)
    p_bar = (p1 + p2) / 2
    spread = (z_alpha * sqrt(2 * p_bar * (1 - p_bar))
              + z_power * sqrt(p1 * (1 - p1) + p2 * (1 - p2)))
    return ceil((spread / (p2 - p1)) ** 2)

daily_users = 6_000                      # example traffic, split over both groups
for target in (0.053, 0.058, 0.068):
    n = sample_size(0.048, target)
    print(f"4.8% -> {target:.1%}: {n:>6,} per group, days of traffic: {ceil(2 * n / daily_users)}")
```

Output:

```text
4.8% -> 5.3%: 30,107 per group, days of traffic: 11
4.8% -> 5.8%:  7,878 per group, days of traffic: 3
4.8% -> 6.8%:  2,143 per group, days of traffic: 1
```

So the test needs 30,107 users per group. Eleven days of traffic covers that, but round up to **two full weeks** so that every weekday appears equally often. Even the "one day" test should run for a week.

**Check the split first.** You planned 50/50. Before reading any result, test whether that is what happened. A mismatch is called a **sample ratio mismatch** (SRM).

```python
from math import erfc, sqrt

def srm_p_value(control, treatment, treatment_share=0.5):
    """Chi-square test (1 degree of freedom): does the split match the plan?"""
    total = control + treatment
    expected = (total * (1 - treatment_share), total * treatment_share)
    chi2 = sum((o - e) ** 2 / e for o, e in zip((control, treatment), expected))
    return erfc(sqrt(chi2 / 2))

for control, treatment in ((50_210, 49_790), (50_600, 49_400)):   # example counts
    p = srm_p_value(control, treatment)
    verdict = "STOP: sample ratio mismatch" if p < 0.001 else "split looks fine"
    print(f"{control:,} vs {treatment:,}: p = {p:.5f}  {verdict}")
```

Output:

```text
50,210 vs 49,790: p = 0.18413  split looks fine
50,600 vs 49,400: p = 0.00015  STOP: sample ratio mismatch
```

The second split is only 50.6 to 49.4, yet chance almost never produces that with 100,000 users. Something removes users from one group: a crash, a redirect that loses people, a bot filter, or logging that fires later in one version. The users who are missing are not random, so the results cannot be trusted.

**Then analyse.** For a conversion rate, use the two-proportion z-test on the [hypothesis testing](hypothesis_testing.md) page, and report the interval for the lift, not only the p-value.

### Peeking and sequential tests

A dashboard updates every day, and it is tempting to stop as soon as it shows "significant". This simulation runs A/A tests, where both groups are identical, and looks ten times.

```python
import random
from math import sqrt

rng = random.Random(1)
looks, runs = 10, 20_000
hits = {"peek, stop at |z| > 1.96": 0, "Pocock boundary": 0,
        "O'Brien-Fleming boundary": 0, "one look at the end": 0}

for _ in range(runs):                       # every run is an A/A test: no real effect
    total, z = 0.0, []
    for k in range(1, looks + 1):
        total += rng.gauss(0, 1)            # one more equal batch of data
        z.append(total / sqrt(k))           # z-score using everything so far
    hits["peek, stop at |z| > 1.96"] += any(abs(v) > 1.96 for v in z)
    hits["Pocock boundary"] += any(abs(v) > 2.555 for v in z)
    hits["O'Brien-Fleming boundary"] += any(
        abs(v) > 2.087 * sqrt(looks / k) for k, v in enumerate(z, 1))
    hits["one look at the end"] += abs(z[-1]) > 1.96

for rule, count in hits.items():
    print(f"{rule:<26} false alarms: {count / runs:.1%}")
```

Output:

```text
peek, stop at |z| > 1.96   false alarms: 19.7%
Pocock boundary            false alarms: 5.1%
O'Brien-Fleming boundary   false alarms: 5.0%
one look at the end        false alarms: 5.3%
```

Peeking turns a promised 5% false alarm rate into almost 20%. **Sequential tests** fix this by demanding stronger evidence at each look. Pocock uses the same higher bar every time. O'Brien-Fleming is very strict early and close to normal at the end. "Always valid" p-values (Johari and others, in Sources) let you look at any moment.

### CUPED: the same answer with fewer users

Much of the noise in a metric comes from differences between users that existed before the test. **CUPED** (controlled-experiment using pre-experiment data) removes the part you could have predicted from each user's past behaviour. The past cannot have been affected by the treatment, so this adds no bias.

```python
import random
from statistics import mean, variance, covariance, correlation

rng = random.Random(3)
before, after = [], []
for _ in range(20_000):                       # made-up minutes per user per week
    habit = rng.gauss(100, 30)                # some users are always heavy users
    before.append(habit + rng.gauss(0, 15))   # week before the experiment
    after.append(habit + rng.gauss(0, 15))    # week of the experiment

theta = covariance(before, after) / variance(before)
base = mean(before)
adjusted = [y - theta * (x - base) for x, y in zip(before, after)]

print(f"correlation before/after: {correlation(before, after):.2f}")
print(f"mean:     raw {mean(after):.1f}   adjusted {mean(adjusted):.1f}")
print(f"variance: raw {variance(after):.0f}   adjusted {variance(adjusted):.0f}")
print(f"users needed: {variance(adjusted) / variance(after):.0%} of before")
```

Output:

```text
correlation before/after: 0.80
mean:     raw 100.1   adjusted 100.1
variance: raw 1144   adjusted 409
users needed: 36% of before
```

The average is unchanged and the noise fell by about two thirds. The saving depends on the correlation: roughly `1 - r²` of the variance remains. In a real test, compute `theta` once from both groups together. The original paper reported about 50% lower variance on Bing. New users have no history, so they gain nothing.

## Where it is used

- **Search and advertising.** A 2013 Bing article reports more than 250 experiments running at once on a typical day. It also reports that fewer than a third of ideas improved the metrics they were built to improve.
- **Small changes with big value.** Kohavi and Thomke describe a change to how Bing showed ad headlines that raised revenue by 12%. The idea had waited months because nobody thought it mattered.
- **Marketplaces.** DoorDash cannot always split by delivery, because deliveries share drivers. It uses **switchback tests**: each region and time window gets one version, chosen at random.
- **Mobile apps.** A **feature flag**, a setting on the server that turns code on per user, lets one app release serve both versions.
- **Engineering.** A new database query, cache or ranking model can be tested the same way, with latency and errors as metrics.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Fixed sample size, one look | Simplest, most power for its size | You must wait, even if the harm is obvious |
| Sequential test | Safe early stopping | A somewhat larger maximum sample |
| Bandit (moves traffic to the winner as it goes) | Less traffic wasted on the loser | Harder to get a clean estimate of the effect |
| Cluster or switchback design | Less spill-over between groups | Fewer independent units, so wider intervals |
| Holdout group kept for months | Long-term and combined effects | Some users wait a long time for features |

**Interference** means that one user's treatment changes another user's outcome. A referral feature, a chat feature or a shared stock of hotel rooms all cause it. Then the control group is not a picture of "the world without the change", and a simple A/B test can overstate or understate the effect.

**When not to test:**

- Traffic is too small. If the sample size formula asks for a year, use interviews, usability tests or judgement.
- The change must happen anyway: a security fix or a legal requirement.
- A version could harm people, or users have a right to be treated the same, as with some prices.
- There is only one of the thing, such as a company rename. See [causal inference](causal_inference.md) for other methods.

## Common mistakes

1. **Stopping when the graph looks good.** See the peeking simulation above. Fix the sample size or use a sequential method.
2. **Ignoring a sample ratio mismatch** because the split "is nearly 50/50". The p-value decides, not your eye.
3. **Counting the wrong unit.** If you randomise users but treat each page view as independent, the interval is far too narrow. Average per user first, or use the delta method or a bootstrap over users.
4. **Choosing the metric after seeing results.** With twenty metrics, one will usually "win" by chance.
5. **Digging through segments until something is positive.** "It works for Android users in one city" is a hypothesis for a new test, not a result.
6. **Running for three days.** Early users are your most frequent users, and weekends differ from weekdays.
7. **Judging a new design in its first week.** Regular users may click more because it is new (**novelty effect**) or less because they must relearn it (**primacy effect**). Plot the effect by day since first exposure.

## What strong engineers know

- **Most of the work is trust, not statistics.** Assignment, logging, bot filtering and joins break more experiments than the wrong formula does. Run A/A tests regularly: about 5% of them should be "significant" at 0.05, and much more means the system is broken.
- **A surprisingly large win is usually a bug.** Before celebrating a 30% lift, check the split, the logging and whether one version fails to record some events. Real large wins exist, but they survive these checks and a repeat run.
- **The metric is the hard design problem.** Revenue per user this week can be raised by annoying people who then leave. Good teams pair a fast metric that predicts long-term value with guardrails that stop short-term tricks.
- **A flat result is still a result.** If the interval is tight around zero, the feature does little, and you can remove code and save maintenance. If the interval is wide, you learned only that the test was too small.
- **Variance reduction beats waiting.** CUPED, trimming extreme values and measuring only users who could have seen the change (**triggering**) can each save weeks. Decide them before the test, not after.

## Practice

1. **Make a calculator (30 min).** Add command line arguments to `sample_size`, then print a table for base rates of 1%, 5% and 20% with a relative lift of 10%. *Done when* you can explain why rare events need more users.
2. **Break the assignment (1 hour).** Simulate a treatment that crashes for 3% of users before the exposure event is logged, and those users are the slow-phone users who buy less. *Done when* your program shows both the SRM and a false "win".
3. **Simulate peeking with real rates (2 hours).** Generate daily conversions for two equal groups, run a z-test every day for 14 days, and count false wins with and without an O'Brien-Fleming boundary. *Done when* your numbers are close to the ones on this page.

## Check yourself

<details><summary>1. You want to detect a lift half as large as planned. What happens to the sample size?</summary>

It becomes about four times larger, because the difference appears squared in the denominator.
</details>

<details><summary>2. The planned split was 50/50. You observe 101,000 against 99,000. Is that fine?</summary>

No. The chi-square statistic is 20, and p is far below 0.001. Find the cause before reading any metric.
</details>

<details><summary>3. Why hash the experiment name together with the user ID?</summary>

So that each experiment splits users independently. Without it, the same people would be in treatment every time, and the effects of different experiments would be mixed up.
</details>

<details><summary>4. A ride-hailing app tests a lower price for half of the riders in one city. Why can the result mislead?</summary>

Both groups compete for the same drivers. If cheaper rides use up drivers, the control group gets longer waits and books less, so the treatment looks better than it would be for everyone.
</details>

<details><summary>5. Can CUPED use each user's behaviour during the experiment as the covariate?</summary>

No. The treatment may have changed it, so adjusting for it can remove part of the effect or create a false one. Use data from before the user was exposed.
</details>

## Watch and read

- [Statistics for Hackers](https://www.youtube.com/watch?v=Iq9DzN6mvYA), Jake Vanderplas, PyCon 2016. Simulation ideas you can use to check any experiment formula.
- [Is Most Published Research Wrong?](https://www.youtube.com/watch?v=42QuXLucH3Q), Veritasium. Why repeated chances to find "significance" mislead; the same trap as peeking and metric shopping.
- [The Surprising Power of Online Experiments](https://web-docs.stern.nyu.edu/executive/The%20Surprising%20Power%20of%20Online%20Experiments.pdf), Kohavi and Thomke, Harvard Business Review. A short, readable case for testing.
- [Trustworthy Online Controlled Experiments, chapter on sample ratio mismatch](https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/sample-ratio-mismatch-and-other-trustrelated-guardrail-metrics/8DBB0F59AC7729D7BC6B94690DB9CCD5), Kohavi, Tang and Xu. The standard book on the subject.

## Sources

Checked December 2026.

- [Deng, Xu, Kohavi, Walker: Improving the sensitivity of online controlled experiments (CUPED), WSDM 2013](https://exp-platform.com/cuped/)
- [Fabijan and others: Diagnosing sample ratio mismatch in online controlled experiments, KDD 2019](https://www.lukasvermeer.nl/publications/papers/2019/07/25/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments.html)
- [Johari, Pekelis, Walsh: Always valid inference, bringing sequential analysis to A/B testing](https://arxiv.org/abs/1512.04922)
- [Bing: Large scale experimentation at Bing, 2013](https://blogs.bing.com/search-quality-insights/August-2013/Large-Scale-Experimentation-at-Bing) (concurrent experiments, share of ideas that work)
- [Kohavi and Thomke, Harvard Business Review, 2017](https://web-docs.stern.nyu.edu/executive/The%20Surprising%20Power%20of%20Online%20Experiments.pdf) (the 12% headline example)
- [DoorDash engineering: switchback tests and their limits](https://careersatdoordash.com/?p=6696)

_Last reviewed: 2026-12_
