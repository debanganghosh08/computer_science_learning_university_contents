# Recommender systems

> Software that picks, from far too many items, the few to show this person now.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 22 minutes | [Linear models](linear_models.md), [Clustering, PCA and embeddings](clustering_and_dimensionality.md) | [DSC403](../../03_majors/data_science/year_4/DSC403_recommender_systems_and_personalization/README.md), [MLE403](../../03_majors/machine_learning_engineering/year_4/MLE403_ranking_and_recommendation_systems_at_scale/README.md) |

## What it is and why it exists

A shop has 200,000 products. A phone screen shows six. Which six? A person cannot browse 200,000 items, so something has to choose. That something is a **recommender system**.

The simplest one shows the best sellers to everyone. It works surprisingly well, and it is the baseline every clever method must beat. But it gives a vegetarian and a butcher the same page. To do better, the system uses signals about people and items:

- **Explicit feedback:** ratings, likes, "not interested". Clear, but rare.
- **Implicit feedback:** clicks, views, purchases, watch time. Plentiful, but unclear. A click is not a sign that someone was happy.

There are two basic ideas. **Content-based** methods recommend items similar in description to what you liked. **Collaborative filtering** ignores descriptions and uses behaviour: people who watched this also watched that. Real systems mix both.

## How it works

**Item-based collaborative filtering.** Two items are similar if many of the same people used both. To recommend, take what you used and collect the closest items. Amazon researchers described this approach in 2003. Item similarities can be computed ahead of time, so answering is fast.

**Matrix factorisation.** Picture a huge table of users by items, mostly empty. Give every user and every item a short list of numbers, a **vector**, and predict a rating as the sum of the products of the two lists (the **dot product**). Learn the numbers so that predictions match the known cells. The numbers come to stand for hidden tastes, such as "likes technical depth". This method became widely known through the Netflix Prize competition.

**Two-tower models** extend the same idea with neural networks. One network turns the user and context into a vector. A second turns an item, including its text or image, into a vector. Because a new item has a description, the item tower can give it a vector before anyone has clicked it. Item vectors are computed in advance and searched with an approximate nearest neighbour index.

**Stages.** No system can afford to run its best model on every item, so large systems narrow down in steps. YouTube engineers described the split into candidate generation and ranking in 2016.

```mermaid
flowchart LR
    A["All items (millions)"] --> B["Candidate generation: several cheap sources (hundreds)"]
    B --> C["Filtering: seen, out of stock, not allowed"]
    C --> D["Ranking: rich model predicts clicks, watch time, satisfaction"]
    D --> E["Re-ranking: variety, freshness, business rules"]
    E --> F["The few shown on screen"]
```

Candidate generation must not miss good items. Ranking must put them in the right order. The **ranking model** can use many more features, such as time of day or how long ago you saw something similar, and is often gradient boosted [trees](trees_and_ensembles.md) or a neural network.

**Cold start** is the problem of new users and new items, which have no behaviour yet. Use what you do have: item descriptions, the user's language or device, a few onboarding questions, popular items, and a little deliberate exposure for new things.

## Worked example

**Item-based filtering from scratch.** Similarity is the number of shared viewers, divided by the square root of the product of the two audience sizes, so that popular items do not look similar to everything.

```python
import math

watched = {                                            # example data
    "asha":  {"python intro", "sql basics", "pandas"},
    "bilal": {"python intro", "pandas", "ml basics"},
    "chen":  {"sql basics", "pandas", "dashboards"},
    "divya": {"python intro", "ml basics", "neural nets"},
    "esha":  {"html", "css", "javascript"},
    "farid": {"html", "javascript", "python intro"},
}
catalog = sorted(set().union(*watched.values()) | {"rust intro"})   # "rust intro" is brand new

audience = {item: {u for u, seen in watched.items() if item in seen} for item in catalog}

def similarity(a, b):
    """Cosine similarity of two items: shared viewers, scaled by how popular each one is."""
    if not audience[a] or not audience[b]:
        return 0.0
    return len(audience[a] & audience[b]) / math.sqrt(len(audience[a]) * len(audience[b]))

def recommend(history, k=3):
    scores = {}
    for item in catalog:
        if item in history:
            continue
        parts = {seen: similarity(item, seen) for seen in sorted(history)}
        best = max(parts, key=parts.get, default=None)
        total = sum(parts.values())
        if total > 0:
            scores[item] = (total, best)
    return sorted(scores.items(), key=lambda x: (-x[1][0], x[0]))[:k]

for user, history in [("asha", watched["asha"]), ("new user", set())]:
    print(f"for {user}:")
    for item, (score, because) in recommend(history):
        print(f"  {item:12} {score:.2f}  (because of '{because}')")
    if not recommend(history):
        print("  nothing: no history to compare with")

print("can 'rust intro' ever be recommended?",
      any("rust intro" in dict(recommend(h, 10)) for h in watched.values()))
```

Output:

```text
for asha:
  dashboards   1.28  (because of 'sql basics')
  ml basics    1.12  (because of 'python intro')
  neural nets  0.50  (because of 'python intro')
for new user:
  nothing: no history to compare with
can 'rust intro' ever be recommended? False
```

Both cold-start problems appear. The method also explains itself, which users and engineers both value.

**Matrix factorisation.** Here 40 users and 30 items have hidden tastes that we invent, and we check whether learning recovers enough to predict ratings it never saw. **RMSE** is the typical size of the error, in rating points.

```python
import math
import random

rng = random.Random(0)
USERS, ITEMS, FACTORS = 40, 30, 2

# make example ratings from two hidden tastes per user and two hidden traits per item, plus noise
taste = [[rng.uniform(-1, 1) for _ in range(2)] for _ in range(USERS)]
trait = [[rng.uniform(-1, 1) for _ in range(2)] for _ in range(ITEMS)]
ratings = [(u, i, 3 + 1.5 * sum(a * b for a, b in zip(taste[u], trait[i])) + rng.gauss(0, 0.2))
           for u in range(USERS) for i in range(ITEMS) if rng.random() < 0.4]
rng.shuffle(ratings)
cut = len(ratings) * 4 // 5
train, test = ratings[:cut], ratings[cut:]

mean = sum(r for _, _, r in train) / len(train)
P = [[rng.gauss(0, 0.1) for _ in range(FACTORS)] for _ in range(USERS)]   # user vectors
Q = [[rng.gauss(0, 0.1) for _ in range(FACTORS)] for _ in range(ITEMS)]   # item vectors

def predict(u, i):
    return mean + sum(p * q for p, q in zip(P[u], Q[i]))

def rmse(data, model):
    return math.sqrt(sum((r - model(u, i)) ** 2 for u, i, r in data) / len(data))

print(f"{len(train)} ratings to learn from, {len(test)} held out")
print(f"always guess the average: test error {rmse(test, lambda u, i: mean):.2f}")
for epoch in range(1, 61):
    for u, i, r in train:                              # stochastic gradient descent
        error = r - predict(u, i)
        for f in range(FACTORS):
            p, q = P[u][f], Q[i][f]
            P[u][f] += 0.03 * (error * q - 0.02 * p)   # 0.02 is regularisation
            Q[i][f] += 0.03 * (error * p - 0.02 * q)
    if epoch in (1, 10, 60):
        print(f"epoch {epoch:2}: train error {rmse(train, predict):.2f}, test error {rmse(test, predict):.2f}")
```

Output:

```text
384 ratings to learn from, 96 held out
always guess the average: test error 0.67
epoch  1: train error 0.76, test error 0.67
epoch 10: train error 0.73, test error 0.68
epoch 60: train error 0.19, test error 0.31
```

Learning starts slowly because the vectors begin near zero, then drops sharply. The test error is higher than the training error, as it should be for unseen cells.

## Feedback loops and exploration

A recommender learns from clicks on things it chose to show. Items it never shows collect no clicks, so they look bad, so they are never shown.

```mermaid
flowchart LR
    A["Model ranks items"] --> B["Users see the top ones"]
    B --> C["Clicks are logged only for what was seen"]
    C --> D["Model trains on those logs"]
    D --> A
```

This simulation has five items. One recommender always shows the current favourite. The other shows a random item one time in ten.

```python
import random

quality = [0.10, 0.11, 0.12, 0.13, 0.20]        # true click chance: the last item is clearly best

def run(explore, seed, rounds=10_000):
    rng = random.Random(seed)
    shown, clicked = [0] * 5, [0] * 5
    for turn in range(rounds):
        if turn < 50:
            item = turn % 5                     # a fair start: every item is shown 10 times
        elif rng.random() < explore:
            item = rng.randrange(5)             # try something at random
        else:                                   # otherwise show the best click rate so far
            item = max(range(5), key=lambda i: clicked[i] / shown[i])
        shown[item] += 1
        clicked[item] += rng.random() < quality[item]
    return shown, sum(clicked)

for explore in [0.0, 0.1]:
    results = [run(explore, seed) for seed in range(100)]
    missed = sum(shown.index(max(shown)) != 4 for shown, _ in results)
    clicks = sum(c for _, c in results) / len(results)
    print(f"explore {explore:3.0%}: best item buried in {missed:2} of 100 runs, average clicks {clicks:,.0f}")
```

Output:

```text
explore  0%: best item buried in 30 of 100 runs, average clicks 1,753
explore 10%: best item buried in  2 of 100 runs, average clicks 1,902
```

Without exploration, an unlucky first ten showings can bury the best item for good. A little randomness costs a few weak impressions and earns more clicks overall. **Bandit algorithms** explore more cleverly, spending trials where the system is uncertain.

## Measuring quality

| Metric | Question it answers |
|---|---|
| Recall@k | Of the items the user went on to use, how many were in our top k? |
| Precision@k | Of our top k, how many did they use? |
| NDCG@k (normalised discounted cumulative gain) | Were the good ones near the top? Lower positions count for less |
| Coverage | What share of the catalogue ever gets shown? |
| Online: retention, returns, complaints, purchases | Did it actually help people? |

Test offline by training on the past and predicting the following days. A random split lets the model peek at the future. Offline scores also favour whatever the old system showed, so confirm with an [A/B test](../06_data/ab_testing.md).

## Where it is used

- **Video, music and news feeds**, where ranking is most of the product.
- **Online shops**, for "bought together" and home page suggestions.
- **Learning and job platforms**, for the next course or suitable openings.
- **Search**, where personal signals reorder the results.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Popularity | Trivial and robust | No personalisation, and the popular get more popular |
| Item-based filtering | Simple and explainable | No help for new items |
| Content-based | Works for new items | Narrow, more of the same |
| Matrix factorisation | Good accuracy, small and fast | New users and items need extra work |
| Two-tower plus ranker | Uses any feature, scales far | Training data, pipelines and monitoring |
| Optimising clicks | Fast, plentiful signal | Rewards clickbait |

## Common mistakes

1. **No popularity baseline.** Without it you cannot tell whether the model adds anything.
2. **Optimising the easy signal.** Clicks and watch time are stand-ins. A system can raise them while users become unhappy.
3. **Treating "not clicked" as "disliked".** Usually the person never saw it.
4. **Training and serving features that differ.** The same trap as in any [MLOps](mlops.md) system.
5. **Forgetting filters.** Recommending something already bought, removed or unsuitable for children damages trust more than a slightly worse ranking.
6. **Ignoring privacy.** Behaviour data can reveal health, religion or sexuality. Collect what you need, let people see and control it, and follow the law.

## What strong engineers know

- **The objective is the product decision.** Whatever you maximise, the system will find ways to get more of it, including ways you would not choose. Use several signals and keep some that measure harm.
- **Position changes behaviour.** The top slot gets clicks partly because it is at the top. Log the position shown and account for it in training.
- **Log what was shown, not only what was clicked.** Without impressions and their random share, you cannot evaluate a new model on old data or repair the feedback loop.
- **Better candidates often beat a better ranker.** If the right item is not retrieved, no ranking model can show it. Measure recall of each candidate source separately.
- **A recommender shapes its users.** What people are shown changes what they later want, and creators change what they make. Aggregate metrics rarely show this, so keep a long-term holdout group, some users left on a simple system, to compare against.

## Practice

1. **Add popularity (30 min).** Write a popularity recommender for the first sample and compare the two lists for three users. *Done when* you can say where they differ and why.
2. **Measure recall (1 hour).** For each user hide one watched item and check if it returns in the top 3. *Done when* you have a recall@3 number for both methods.
3. **Tune factorisation (2 hours).** Try 1, 2, 8 and 20 factors and two regularisation values. *Done when* you can show overfitting in a table of train and test error.
4. **Beat greedy (half a day).** Replace the 10% rule with Thompson sampling: draw a plausible click rate for each item with `random.betavariate(clicks + 1, misses + 1)` and show the highest. *Done when* it earns more average clicks over the same 100 seeds.

## Check yourself

<details><summary>1. Why can collaborative filtering not recommend a brand new item?</summary>

It has no users in common with anything, so its similarity to every item is zero. Use content features or give it some exposure.
</details>

<details><summary>2. Why split a system into candidate generation and ranking?</summary>

A rich model is too slow to run on millions of items. A cheap step cuts them to hundreds, then the rich model orders those.
</details>

<details><summary>3. Offline recall improved but online engagement fell. Give one reason.</summary>

Offline data only contains what the old system showed, so the new model was rewarded for imitating it. Or recall is not the thing users value.
</details>

<details><summary>4. What does exploration cost and buy?</summary>

It costs some impressions on items that look weaker. It buys information, so good items are not buried because of early bad luck.
</details>

<details><summary>5. A feed optimised for watch time grows watch time. Is that success?</summary>

Not necessarily. Check whether people return, report regret or complain, and what kind of content is growing.
</details>

## Watch and read

- [We're building a dystopia just to make people click on ads](https://www.youtube.com/watch?v=iFTWM7HV2UI), Zeynep Tufekci, TED. What optimising engagement can do to people.
- [There is No Algorithm for Truth](https://www.youtube.com/watch?v=leX541Dr2rU), Tom Scott, Royal Institution. Recommendation and incentives explained for everyone.
- [Matrix factorization techniques for recommender systems](https://www.cs.columbia.edu/%7Eblei/fogm/2023F/readings/KorenBellVolinsky2009.pdf), Koren, Bell and Volinsky. The clearest introduction to the method.
- [Deep Neural Networks for YouTube Recommendations](https://research.google/pubs/pub45530), Covington and others. A real two-stage system.

## Sources

Checked December 2026.

- [Linden, Smith and York, Amazon.com recommendations: item-to-item collaborative filtering](https://ieeexplore.ieee.org/document/1167344) (IEEE Internet Computing, 2003)
- [Koren, Bell and Volinsky, Matrix factorization techniques](https://www.cs.columbia.edu/%7Eblei/fogm/2023F/readings/KorenBellVolinsky2009.pdf) (Computer, 2009, and the Netflix Prize)
- [Covington, Adams and Sargin, Deep Neural Networks for YouTube Recommendations](https://research.google/pubs/pub45530) (RecSys 2016, two stages)
- [Yi et al., Sampling-bias-corrected neural modeling for large corpus item recommendations](https://research.google/pubs/sampling-bias-corrected-neural-modeling-for-large-corpus-item-recommendations/) (two-tower retrieval, RecSys 2019)
- [Python documentation: random.betavariate](https://docs.python.org/3/library/random.html#random.betavariate) (used in the last exercise)

_Last reviewed: 2026-12_
