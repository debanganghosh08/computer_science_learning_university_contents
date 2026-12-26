# Probability for engineers

> The rules for reasoning about things that may or may not happen: failures, collisions, spam, slow requests and noisy data.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Discrete maths and logic](discrete_maths_and_logic.md) | [FND116](../../01_year_1_foundations/semester_2/FND116_probability_and_statistics_i/README.md), [CS206](../../02_year_2_core_computer_science/semester_3/CS206_mathematics_for_machine_learning/README.md) |

## What it is and why it exists

Your service calls 100 other services to build one page. Each of them is slow 1% of the time. How often is the page slow? Most people guess "about 1%". The answer is 63%.

Programs live with chance all the time. Disks fail, packets drop, two records get the same ID, a model is unsure. **Probability** gives each possible outcome a number from 0 (never) to 1 (always), with rules for combining those numbers. With the rules you can predict behaviour before you have the traffic to observe it.

- **Outcome:** one thing that can happen, such as "the die shows 4".
- **Event:** a set of outcomes, such as "the die shows an even number". We write its probability as P(event).
- **Random variable:** a number that depends on chance, such as the response time of the next request.
- **Distribution:** the list of values a random variable can take and how likely each one is.
- **Independent:** two events are independent if knowing one tells you nothing about the other.

Statistics runs the other way. Probability starts from a known process and predicts data. [Statistics](../06_data/statistics.md) starts from data and guesses the process.

## How it works

Four rules carry almost everything. `A` and `B` are events.

| Rule | Formula | In words |
|---|---|---|
| Complement | `P(not A) = 1 - P(A)` | "At least one" is easiest as "1 minus none" |
| Union | `P(A or B) = P(A) + P(B) - P(A and B)` | Do not count the overlap twice |
| Chain rule | `P(A and B) = P(A) × P(B given A)` | If independent, this is `P(A) × P(B)` |
| Total probability | `P(B) = P(B given A) × P(A) + P(B given not A) × P(not A)` | Split the world into cases, then add |

**Conditional probability**, `P(A given B)`, is the chance of A once you know B happened. You shrink the world to the cases where B is true and ask how many of those also have A.

**Bayes' rule** turns a conditional around:

`P(cause given evidence) = P(evidence given cause) × P(cause) / P(evidence)`

`P(cause)` is the **prior**, what you believed before the evidence. The result is the **posterior**. The easiest way to see it is to count people, or requests, instead of multiplying decimals.

```mermaid
flowchart TD
    A["100,000 requests"] --> B["100 attacks (0.1%)"]
    A --> C["99,900 clean"]
    B --> D["99 flagged (99% caught)"]
    B --> E["1 missed"]
    C --> F["999 flagged (1% false alarms)"]
    C --> G["98,901 passed"]
    D --> H["1,098 alerts, only 99 real: about 9%"]
    F --> H
```

**Expectation** `E[X]` is the long-run average of a random variable: each value times its probability, added up. It is linear: `E[X + Y] = E[X] + E[Y]`, even when X and Y depend on each other. **Variance** is the average squared distance from the expectation. Its square root is the **standard deviation**, which has the same unit as the data. For independent variables, variances add.

A few distributions cover most engineering work. `p` is the chance of success in one try.

| Distribution | Models | Mean | Variance |
|---|---|---|---|
| Bernoulli | One yes or no: did this request fail? | `p` | `p(1-p)` |
| Binomial | Number of failures in `n` independent tries | `np` | `np(1-p)` |
| Geometric | Tries until the first success, as in retries | `1/p` | `(1-p)/p²` |
| Poisson | Events in a fixed time at a steady average rate `λ` | `λ` | `λ` |
| Exponential | Waiting time between those events | `1/λ` | `1/λ²` |
| Uniform (from a to b) | All values equally likely, as in random jitter | `(a+b)/2` | `(b-a)²/12` |
| Normal | Sums and averages of many small effects | `μ` | `σ²` |

Two theorems explain why averages behave well:

- **Law of large numbers.** The average of more and more independent samples settles on the true expectation.
- **Central limit theorem.** The average of `n` independent samples looks more and more like a normal distribution as `n` grows, even if single values do not. Its standard deviation is `σ / √n`. To halve the noise you need four times the data.

Both need conditions. If the variance is infinite, or close to it in practice, as with some file sizes and traffic bursts, averages stay wild.

## Worked example

**Collisions happen sooner than you expect.** Put items into random buckets. How likely is it that two share one? This is the **birthday problem**, and it governs hash tables, random IDs and shortened URLs. The code computes the exact answer and then checks it by simulation.

```python
import random

def p_collision(items, buckets):
    """Chance that at least two items land in the same bucket."""
    p_all_different = 1.0
    for i in range(items):
        p_all_different *= (buckets - i) / buckets
    return 1 - p_all_different

def simulate(items, buckets, trials, rng):
    hits = 0
    for _ in range(trials):
        seen = {rng.randrange(buckets) for _ in range(items)}
        hits += len(seen) < items
    return hits / trials

rng = random.Random(1)
print("items buckets   exact  simulated")
for items, buckets in [(23, 365), (50, 365), (100, 10_000), (300, 10_000), (1_000, 1_000_000)]:
    print(f"{items:5d} {buckets:7d}  {p_collision(items, buckets):6.3f}  {simulate(items, buckets, 4_000, rng):9.3f}")
```

Output:

```text
items buckets   exact  simulated
   23     365   0.507      0.501
   50     365   0.970      0.971
  100   10000   0.391      0.397
  300   10000   0.989      0.987
 1000 1000000   0.393      0.383
```

A thousand items in a million buckets collide about 39% of the time. The rule of thumb: collisions become likely near `√buckets` items.

**Bayes' rule, checked by simulation.** These are the numbers from the diagram above. All are examples.

```python
import random

p_attack = 0.001        # 1 request in 1,000 is an attack (example)
p_alert_attack = 0.99   # the filter catches 99% of attacks
p_alert_clean = 0.01    # and wrongly flags 1% of clean requests

p_alert = p_alert_attack * p_attack + p_alert_clean * (1 - p_attack)   # total probability
print(f"share of requests that alert:      {p_alert:.4f}")
print(f"P(attack given alert), by Bayes:   {p_alert_attack * p_attack / p_alert:.4f}")

rng = random.Random(5)
alerts = real = 0
for _ in range(1_000_000):
    attack = rng.random() < p_attack
    if rng.random() < (p_alert_attack if attack else p_alert_clean):
        alerts += 1
        real += attack
print(f"simulated: {alerts} alerts, {real} real -> {real / alerts:.4f}")
```

Output:

```text
share of requests that alert:      0.0110
P(attack given alert), by Bayes:   0.0902
simulated: 10861 alerts, 955 real -> 0.0879
```

A filter that is "99% accurate" still raises about ten false alarms for each real one, because attacks are rare.

**Fan-out and retries.** The first part uses the complement rule. The second simulates a geometric distribution.

```python
import random

def p_any_slow(p_one, calls):
    return 1 - (1 - p_one) ** calls

for calls in (1, 10, 100):
    print(f"{calls:3d} parallel calls, each slow 1% of the time: page is slow {p_any_slow(0.01, calls):.1%}")

# Retries: each attempt fails with probability 0.3
rng = random.Random(11)
attempts = []
for _ in range(100_000):
    n = 1
    while rng.random() < 0.3:
        n += 1
    attempts.append(n)
mean = sum(attempts) / len(attempts)
variance = sum((a - mean) ** 2 for a in attempts) / len(attempts)
print(f"attempts per request: mean {mean:.3f} (theory {1 / 0.7:.3f}), "
      f"variance {variance:.3f} (theory {0.3 / 0.7**2:.3f}), worst {max(attempts)}")
```

Output:

```text
  1 parallel calls, each slow 1% of the time: page is slow 1.0%
 10 parallel calls, each slow 1% of the time: page is slow 9.6%
100 parallel calls, each slow 1% of the time: page is slow 63.4%
attempts per request: mean 1.429 (theory 1.429), variance 0.621 (theory 0.612), worst 12
```

The average request needs 1.4 attempts, yet one in this run needed 12. Put a limit on retries.

**The central limit theorem, on screen.** The exponential distribution is very lopsided. Watch what averaging does to it.

```python
import random
from statistics import mean, stdev

rng = random.Random(3)

def histogram(values, low, high, bins=12):
    counts = [0] * bins
    for v in values:
        if low <= v < high:
            counts[int((v - low) / (high - low) * bins)] += 1
    top = max(counts)
    for i, c in enumerate(counts):
        print(f"{low + i * (high - low) / bins:5.2f} | {'#' * round(40 * c / top)}")

draw = lambda: rng.expovariate(1.0)        # mostly small, sometimes large; true mean 1

print("5,000 single values")
histogram([draw() for _ in range(5_000)], 0, 3)

for n in (4, 100):
    means = [mean(draw() for _ in range(n)) for _ in range(5_000)]
    print(f"\n5,000 averages of {n}: mean {mean(means):.2f}, spread {stdev(means):.3f}, "
          f"theory {1 / n ** 0.5:.3f}")
    histogram(means, 0.4, 1.6)
```

Output:

```text
5,000 single values
 0.00 | ########################################
 0.25 | ##################################
 0.50 | #########################
 0.75 | ###################
 1.00 | ##############
 1.25 | ###########
 1.50 | #########
 1.75 | ########
 2.00 | ######
 2.25 | ####
 2.50 | ###
 2.75 | ##

5,000 averages of 4: mean 1.00, spread 0.503, theory 0.500
 0.40 | ###############################
 0.50 | ###################################
 0.60 | ########################################
 0.70 | ########################################
 0.80 | #######################################
 0.90 | ####################################
 1.00 | ###############################
 1.10 | ###########################
 1.20 | #########################
 1.30 | ######################
 1.40 | ##################
 1.50 | ###############

5,000 averages of 100: mean 1.00, spread 0.101, theory 0.100
 0.40 | 
 0.50 | 
 0.60 | 
 0.70 | ##
 0.80 | ################
 0.90 | ########################################
 1.00 | ####################################
 1.10 | ################
 1.20 | ###
 1.30 | 
 1.40 | 
 1.50 | 
```

## Where it is used

- **Reliability.** Chance that replicas fail together, retry budgets, and the error budgets in [site reliability engineering](../05_cloud_and_operations/site_reliability_engineering.md).
- **Data structures.** Hash tables stay fast because collisions are spread out. Bloom filters accept a chosen rate of false positives. See [data structures](data_structures.md).
- **Algorithms.** Random pivots and random sampling protect against bad inputs. See [algorithms](algorithms.md).
- **Machine learning.** A classifier outputs probabilities, training usually minimises negative log-likelihood, and language models pick each next token from a distribution.
- **Experiments.** Every [A/B test](../06_data/ab_testing.md) and [hypothesis test](../06_data/hypothesis_testing.md) rests on the central limit theorem or on simulation.
- **Security.** Key and token sizes are chosen so that guessing and collisions are too unlikely to matter. Use the `secrets` module for tokens, never `random`, as Python's documentation warns.

## Choices and trade-offs

| Approach | Gives you | Costs you |
|---|---|---|
| Exact formula | Instant, precise, shows how the parameters matter | Needs a simple model and correct assumptions |
| Simulation (Monte Carlo) | Handles messy rules, easy to explain | Noisy: ten times more precision needs a hundred times more runs |
| Assume a normal distribution | Easy intervals and thresholds | Badly wrong for latencies, money and file sizes, which have long tails |
| Assume independence | Simple multiplication | Underestimates joint failures that share a cause |
| Measure percentiles from real data | No model needed | Says nothing about events you have not seen yet |

A good habit: derive the formula for the simple case, then simulate to check it and to add the messy details.

## Common mistakes

1. **Swapping the conditional.** `P(alert given attack)` was 99%. `P(attack given alert)` was 9%. This is the **base rate fallacy**.
2. **Assuming independence.** Two servers in one rack share a power supply. Retries to an overloaded service fail together.
3. **The gambler's fallacy.** After five heads, a fair coin is still 50:50. The law of large numbers works by swamping the past, not by correcting it.
4. **Adding probabilities of overlapping events.** Ten risks of 10% each do not give a 100% chance. If independent, it is `1 - 0.9^10`, about 65%.
5. **Averaging what you should not.** The average of the 99th percentile latencies of ten servers is not the 99th percentile of the system.
6. **Using a fast generator for secrets.** A seeded generator is repeatable on purpose. That helps tests and ruins session tokens.

## What strong engineers know

- **Flip the question.** "At least one", "none yet" and "still alive" are much easier through the complement. Most back-of-envelope reliability sums are `1 - (1 - p)^n`.
- **Linearity of expectation needs no independence.** Break a count into small yes or no variables, find each probability, and add. The expected number of colliding pairs is `C(n, 2) / buckets`, with no hard probability at all.
- **Rare events rule large systems.** A one in a million event happens about a thousand times a day at a billion requests a day. At scale, design for the unlikely case.
- **The square root law sets your budget.** Error shrinks as `1/√n`. Ten times more precision costs a hundred times more data, compute or waiting time.
- **Say which distribution you assumed.** A mean without a shape misleads. Plot the data first, and look at the tail before you trust any average.

## Practice

1. **ID sizing (30 min).** Use `p_collision`, or the approximation `1 - exp(-n(n-1)/(2N))`, to find how many random 32-bit IDs give a 50% chance of a duplicate. *Done when* you get a number near 77,000 and can explain why it is so far below 4 billion.
2. **Monty Hall (1 hour).** Simulate the three-door game show where the host always opens a losing door you did not pick. *Done when* switching wins about two thirds of the time and you can say what breaks if the host opens a door at random.
3. **Poisson from scratch (2 hours).** Split one second into 10,000 slots, put a request in each with probability `5/10,000`, and count requests per second over many seconds. *Done when* your histogram matches `e^-5 × 5^k / k!` to within a percentage point or two.

## Check yourself

<details><summary>1. A test is 99% accurate and the disease affects 1 in 10,000. You test positive. Is it likely you have it?</summary>

No. If "99% accurate" means 1% false positives, then per 10,000 people there is about 1 true positive and 100 false ones. The chance is about 1%.
</details>

<details><summary>2. Three replicas are each down 1% of the time. When is the chance that all three are down equal to one in a million?</summary>

Only when their failures are independent: `0.01³`. Shared power, network, software version or a bad deploy make it far more likely.
</details>

<details><summary>3. Why does averaging 100 measurements help, and by how much?</summary>

The standard deviation of the average is `σ / √100`, ten times smaller, if the measurements are independent. It does not remove a bias that all of them share.
</details>

<details><summary>4. Expected value of the number shown by two dice: does it matter if they are glued together?</summary>

No. Expectation is linear, so it is 3.5 + 3.5 = 7 either way. The variance does change.
</details>

<details><summary>5. Why should a simulation take a seed?</summary>

So that a run can be repeated and a bug reproduced. Python documents that a seeded `random()` gives the same sequence again. Do not seed anything that must be unpredictable.
</details>

## Watch and read

- [Bayes theorem, the geometry of changing beliefs](https://www.youtube.com/watch?v=HZGCoVF3YvM), 3Blue1Brown. Bayes' rule as a picture of areas.
- [The medical test paradox, and redesigning Bayes' rule](https://www.youtube.com/watch?v=lG4VkPoG3ko), 3Blue1Brown. Why accurate tests give many false positives, and a faster way to update.
- [Statistics 110, lecture 1](https://www.youtube.com/watch?v=KbB0FjPg0mw), Joe Blitzstein, Harvard. Start of a full university course.
- [Randomness is Random](https://www.youtube.com/watch?v=tP-Ipsat90c), Numberphile. Why real randomness looks streakier than people expect.

## Sources

Checked December 2026.

- [Python documentation: random](https://docs.python.org/3/library/random.html) (distributions, seeding, reproducibility, security warning)
- [Python documentation: secrets](https://docs.python.org/3/library/secrets.html) (random values for security)
- [NIST/SEMATECH e-Handbook, 1.3.6.6: Gallery of distributions](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366.htm) (formulas, means and variances)
- [Harvard Statistics 110: Probability](https://stat110.hsites.harvard.edu/) (course page and free textbook by Blitzstein and Hwang)

_Last reviewed: 2026-12_
