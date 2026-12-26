# Causal inference

> Working out what would have happened if we had done something else, using data and stated assumptions.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L3 → L4 | 30 minutes | [Statistics](statistics.md), [A/B testing](ab_testing.md) | [DSC304](../../03_majors/data_science/year_3/DSC304_experimental_design_and_causal_inference/README.md), [DAN501](../../03_majors/data_analysis/year_5/DAN501_frontier_seminar_decision_intelligence/README.md) |

## What it is and why it exists

Users who turn on dark mode spend more time in your app. Should you turn it on for everyone?

Maybe dark mode keeps people longer. Or maybe your heaviest users are the ones who dig into settings and find it. The data looks the same in both cases, and only one of them justifies the change.

**Causal inference** is the set of methods for telling these apart. The question is always a comparison between two worlds: what happens to the same people **with** the change and **without** it. You only ever see one of the two. The other is the **counterfactual**, and every method here is a way of estimating it.

A **randomised experiment** estimates it directly, because chance decides who gets the change. Use one when you can ([A/B testing](ab_testing.md)). This page is for when you cannot: the change already happened, it would be unethical to withhold it, or it reached a whole city at once.

## How it works

### Draw what you believe causes what

A **DAG** (directed acyclic graph) is a diagram where an arrow means "directly affects", with no loops. Three shapes explain most traps:

```mermaid
flowchart TD
    subgraph one["Confounder: adjust for it"]
        U["Heavy user"] --> DM["Dark mode on"]
        U --> MIN["Minutes in app"]
        DM -.->|"effect we want"| MIN
    end
    subgraph two["Mediator: do not adjust"]
        NEW["Faster page"] --> LOAD["Less waiting"]
        LOAD --> BUY["More purchases"]
    end
    subgraph three["Collider: do not adjust or filter"]
        CODE["Coding skill"] --> HIRE["Hired"]
        TALK["Talking skill"] --> HIRE
    end
```

- A **confounder** causes both the treatment and the outcome. It creates a link that is not the effect. Compare like with like to remove it.
- A **mediator** lies on the path from cause to effect. Adjusting for it removes part of the effect you want to measure.
- A **collider** is caused by both. Looking only at certain values of it *creates* a link between its causes.

### Choose a method

```mermaid
flowchart TD
    Q["Can you randomise?"] -->|"yes"| AB["Experiment"]
    Q -->|"no"| M["Are the important confounders measured?"]
    M -->|"yes"| ADJ["Stratify, match or regress"]
    M -->|"no"| R["Is treatment set by a threshold on a score?"]
    R -->|"yes"| RD["Regression discontinuity"]
    R -->|"no"| D["Before and after data for an untreated group?"]
    D -->|"yes"| DID["Difference in differences"]
    D -->|"no"| IV["Something that pushes treatment and nothing else?"]
    IV -->|"yes"| INS["Instrumental variable"]
    IV -->|"no"| NO["Say that the data cannot answer it"]
```

## Worked example

### Confounding, and adjusting for it

In this simulation we know the truth, because we write it: dark mode adds 5 minutes. Heavy users are both more likely to use it and more active anyway.

```python
import random
from statistics import mean

TRUE_EFFECT = 5.0          # what dark mode really adds, in minutes a day

def simulate(randomised, n=100_000, seed=4):
    rng = random.Random(seed)
    rows = []
    for _ in range(n):
        heavy = rng.random() < 0.3                       # the confounder
        chance = 0.5 if randomised else (0.7 if heavy else 0.1)
        uses = rng.random() < chance
        minutes = rng.gauss(60 if heavy else 20, 10) + TRUE_EFFECT * uses
        rows.append((heavy, uses, minutes))
    return rows

def gap(rows):
    return (mean(m for _, u, m in rows if u) - mean(m for _, u, m in rows if not u))

observed = simulate(randomised=False)
print(f"naive comparison:        {gap(observed):5.1f}")
adjusted = 0.0
for level in (False, True):                              # compare like with like
    group = [r for r in observed if r[0] == level]
    adjusted += gap(group) * len(group) / len(observed)  # weight by group size
print(f"adjusted for heavy use:  {adjusted:5.1f}")
print(f"randomised experiment:   {gap(simulate(randomised=True)):5.1f}")
```

Output:

```text
naive comparison:         30.0
adjusted for heavy use:    5.0
randomised experiment:     5.1
```

The naive answer is six times too big. Splitting by heavy use, comparing inside each group and recombining gives the right answer. This is **stratification**.

With many confounders there are too many groups. **Matching** pairs each treated user with a similar untreated one. A **propensity score**, the estimated chance of being treated given what you know, lets you match on one number. **Regression** adjusts with a model. All three share one weakness: they can only adjust for what you measured.

### A collider, by accident

Two skills are unrelated among applicants. A company hires when their total is high.

```python
import random
from statistics import correlation

rng = random.Random(9)
people = [(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(100_000)]   # (coding, talking)
hired = [(c, t) for c, t in people if c + t > 1.5]                      # hired if the total is high

print(f"correlation, all applicants: {correlation(*zip(*people)):+.2f}")
print(f"correlation, only the hired: {correlation(*zip(*hired)):+.2f}")
```

Output:

```text
correlation, all applicants: +0.00
correlation, only the hired: -0.67
```

Inside the company it looks as if good coders are poor speakers. Filtering on "hired" made that up. Any data set of survivors, customers or published results may have been filtered like this.

### Difference in differences

A new delivery fee starts in Pune but not in Nagpur. Comparing Pune before and after mixes the fee with everything else that changed. Comparing the two cities mixes it with how they always differed. Subtract one change from the other.

```python
# weekly orders per 100 users, example numbers. The new delivery fee went live only in Pune.
orders = {("Pune",   "before"): 40, ("Pune",   "after"): 37,
          ("Nagpur", "before"): 30, ("Nagpur", "after"): 33}

change = {city: orders[city, "after"] - orders[city, "before"] for city in ("Pune", "Nagpur")}
print("Pune changed by  ", change["Pune"])
print("Nagpur changed by", change["Nagpur"])
print("difference in differences:", change["Pune"] - change["Nagpur"])
```

Output:

```text
Pune changed by   -3
Nagpur changed by 3
difference in differences: -6
```

Pune fell by 3 while, judging by Nagpur, it should have risen by 3. The key assumption is **parallel trends**: without the fee, both cities would have changed by the same amount. You cannot prove it. Plot many weeks before the change; if the lines were already drifting apart, do not use this method.

### Instrumental variables

Some confounders cannot be measured, such as motivation. An **instrument** is something that changes who gets the treatment, is as good as random, and affects the outcome **only** through the treatment. A random reminder email for an optional course is one.

```python
import random
from statistics import mean

rng = random.Random(12)
rows = []
for _ in range(200_000):
    motivation = rng.gauss(0, 1)                    # hidden: nobody can measure it
    emailed = rng.random() < 0.5                    # instrument: a coin flip
    took = motivation + 1.2 * emailed + rng.gauss(0, 1) > 1.0       # took the course
    score = 50 + 4 * took + 6 * motivation + rng.gauss(0, 5)        # true effect: 4
    rows.append((emailed, took, score))

naive = mean(s for _, t, s in rows if t) - mean(s for _, t, s in rows if not t)
score_gap = mean(s for e, _, s in rows if e) - mean(s for e, _, s in rows if not e)
take_gap = mean(t for e, t, _ in rows if e) - mean(t for e, t, _ in rows if not e)
print(f"naive: {naive:.1f}")
print(f"effect of the email on scores {score_gap:.2f}, on taking the course {take_gap:.2f}")
print(f"instrumental variable estimate: {score_gap / take_gap:.1f}")
```

Output:

```text
naive: 10.2
effect of the email on scores 1.23, on taking the course 0.32
instrumental variable estimate: 3.9
```

The email raised scores by 1.23 on average and moved only an extra 32% of people into the course, so the course effect is 1.23 divided by 0.32. It applies to the people whose choice the email changed, not to everyone.

### Regression discontinuity

Students scoring 60 or more get a scholarship. Those at 59 and 61 are nearly the same kind of student, so a jump in outcomes exactly at 60 is due to the rule.

```python
import random
from statistics import mean, linear_regression

rng = random.Random(6)
rows = []
for _ in range(50_000):
    score = rng.uniform(0, 100)                     # entrance score
    scholarship = score >= 60                       # the rule
    salary = 3 + 0.08 * score + 1.5 * scholarship + rng.gauss(0, 1)   # true jump: 1.5
    rows.append((score, salary))

def edge_value(points):                             # fit a line, read it at the cutoff
    slope, intercept = linear_regression(*zip(*points))
    return intercept + slope * 60

below = [r for r in rows if 50 <= r[0] < 60]
above = [r for r in rows if 60 <= r[0] < 70]
everyone = mean(y for x, y in rows if x >= 60) - mean(y for x, y in rows if x < 60)
print(f"all winners minus all others: {everyone:.2f}")
print(f"jump at the cutoff:           {edge_value(above) - edge_value(below):.2f}")
```

Output:

```text
all winners minus all others: 5.49
jump at the cutoff:           1.55
```

It fails if people can push themselves just over the line. Check for a suspicious pile-up of scores at 60.

## Where it is used

- **Public policy.** David Card and Alan Krueger compared fast food jobs in New Jersey, which raised its minimum wage, with neighbouring Pennsylvania, which did not. They found no fall in employment. A later re-analysis with payroll records disagreed, which shows that a good design still needs good data. Card's work on such natural experiments was part of the 2021 economics Nobel prize.
- **Education and labour.** Joshua Angrist and Krueger used quarter of birth as an instrument to study how schooling affects earnings.
- **Health.** Much of epidemiology studies harms that nobody may assign at random, such as smoking.
- **Product teams** use these methods for pricing changes, launches in one country, and features users choose to turn on.

## Choices and trade-offs

| Method | Needs | Main way it fails |
|---|---|---|
| Experiment | Control over assignment | Interference, broken randomisation |
| Stratify, match, regress | All important confounders measured | A hidden confounder |
| Difference in differences | A comparison group and earlier data | Trends were not parallel |
| Instrumental variable | A valid and strong instrument | The instrument affects the outcome directly, or barely moves treatment |
| Regression discontinuity | A sharp threshold and many cases near it | People game the threshold |

More assumptions let you answer more questions and give you more ways to be wrong. An experiment trades cost and time for the fewest assumptions.

## Common mistakes

1. **"We controlled for everything."** You controlled for the columns you had.
2. **Adding every variable to a regression.** Mediators and colliders make the estimate worse, not better. Decide from the DAG, not from the column list.
3. **Using information from after the treatment** to form groups, such as "compare only users who were still active a month later". That is filtering on an outcome.
4. **Picking the comparison group after seeing which one gives the nicest result.**
5. **Reading a prediction model's feature importance as cause.** A model can predict churn well from "opened the cancel page". Hiding the page will not keep anyone.

## What strong engineers know

- **The design matters more than the estimator.** A clear source of variation that is close to random beats a clever model on messy data. Ask first: why did some units get this and others not?
- **Define the experiment you wish you could run.** Who is eligible, what is the treatment, when does follow-up start, what is the outcome. Hernán and Robins call this emulating a target trial, and it exposes vague questions at once.
- **Attack your own result.** Test an outcome the treatment cannot affect, or a fake date before the change. If your method finds an "effect" there, it is measuring something else.
- **Ask how strong a hidden confounder would have to be.** If a small unmeasured difference could erase the effect, say so. If it would take something bigger than any known factor, that is real evidence.
- **Correlation still matters.** It is enough for prediction. You need causation only when you plan to *change* something.

## Practice

1. **Draw three DAGs (30 min).** Take three claims from news or work and draw what could cause what. *Done when* each diagram has at least one possible confounder or collider.
2. **Break the adjustment (1 hour).** In the first simulation, add a second hidden confounder and adjust only for the first. *Done when* you can show how the bias grows with its strength.
3. **Break parallel trends (2 hours).** Simulate 20 weeks for two cities where one was already growing faster. *Done when* difference in differences reports an effect although there is none, and your plot shows why.

## Check yourself

<details><summary>1. Cities with more police have more crime. Do police cause crime?</summary>

That does not follow. High crime leads cities to hire more police, so the arrow may point the other way. This is reverse causation.
</details>

<details><summary>2. Why does randomisation remove confounders you do not know about?</summary>

Chance decides treatment, so no trait of the person can affect who gets it. Known and unknown traits are balanced on average.
</details>

<details><summary>3. You study app ratings using only users who left a review. What can go wrong?</summary>

Leaving a review may depend on both the experience and the person. Filtering on it can create or hide relationships: it is a collider.
</details>

<details><summary>4. What makes a bad instrument?</summary>

One that affects the outcome by another route, or one that barely changes who is treated. Dividing by a tiny difference makes the estimate unstable.
</details>

<details><summary>5. A feature launched everywhere on one day. Which method applies?</summary>

None of the comparison methods has an untreated group. You can forecast what would have happened from the past trend, which is weaker. Keeping a holdout group at launch would have avoided the problem.
</details>

## Watch and read

- [Correlation CAN Imply Causation!](https://www.youtube.com/watch?v=HUti6vGctQM), minutephysics. Four minutes on causal diagrams and what correlations can rule out.
- [Causal Inference: What If](https://miguelhernan.org/whatifbook), Hernán and Robins. A free, careful textbook.
- [Causal Inference: The Mixtape](https://www.scunning.com/mixtape), Scott Cunningham. Free online, with code for matching, difference in differences and more.

## Sources

Checked December 2026.

- [Hernán and Robins, Causal Inference: What If](https://miguelhernan.org/whatifbook)
- [Cunningham, Causal Inference: The Mixtape](https://www.scunning.com/mixtape)
- [Nobel Prize 2021 in economics, popular information](https://nobelprize.org/prizes/economic-sciences/2021/popular-information/) (natural experiments, the minimum wage and schooling studies)
- [Card and Krueger, Minimum wages and employment, NBER working paper 4509](https://nber.org/papers/w4509)
- [Neumark and Wascher, a re-evaluation using payroll records, NBER working paper 5224](https://nber.org/papers/w5224)

_Last reviewed: 2026-12_
