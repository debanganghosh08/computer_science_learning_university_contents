# Clustering, PCA and embeddings

> Ways to find structure when nobody has labelled the data: group similar things, squeeze many columns into a few, and search by meaning.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [ML foundations](machine_learning_foundations.md), [Linear algebra](../03_cs_core/linear_algebra.md) | [MLE301](../../03_majors/machine_learning_engineering/year_3/MLE301_machine_learning_algorithms_from_scratch/README.md), [DSC305](../../03_majors/data_science/year_3/DSC305_feature_engineering_and_model_evaluation/README.md) |

## What it is and why it exists

You have 100,000 support tickets and no categories. Which problems keep coming back? Each ticket can be turned into a list of hundreds of numbers, but nobody can look at hundreds of dimensions.

This is **unsupervised learning**: there is no correct answer to learn from. Three tools cover most of the work.

- **Clustering** puts similar items in the same group.
- **Dimensionality reduction** replaces many columns with a few that keep most of the information.
- **Embeddings** turn items such as text or images into vectors (lists of numbers), placed so that similar items are close together.

Because there are no labels, you cannot compute accuracy. The test of a result is whether it is stable and useful to a person.

## How it works

### Distance comes first

Every method here depends on what "close" means. **Euclidean distance** is straight-line distance. **Cosine similarity** compares the direction of two vectors and ignores their length, which suits text. Columns with large units dominate Euclidean distance, so **standardise** them first (subtract the mean, divide by the standard deviation).

### k-means and DBSCAN

```mermaid
flowchart TD
    I["Pick k starting centres"] --> A["Assign every point to its nearest centre"]
    A --> M["Move each centre to the mean of its points"]
    M --> C{"Did any centre move?"}
    C -->|"yes"| A
    C -->|"no"| D["Done: k clusters"]
```

**k-means** minimises **inertia**, the total squared distance from points to their centre. It always stops, but it may stop at a poor arrangement, depending on where the centres started. **k-means++** picks starting centres far apart, and libraries also run several starts and keep the best.

You must choose `k`. Plot inertia against `k` and look for the **elbow**, where extra clusters stop helping much. The **silhouette score** is another guide: it compares how close each point is to its own cluster and to the next nearest one. Neither replaces looking at the members.

k-means assumes round groups of similar size. **DBSCAN** assumes something else: a cluster is a dense region. A **core point** has at least `min_points` neighbours within distance `eps`. Clusters grow from core points to everything reachable. Points that belong nowhere are marked as noise. **HDBSCAN** extends this to clusters of differing density without a single `eps`.

### PCA

**Principal component analysis (PCA)** finds new axes. The first points in the direction where the data varies most. The second does the same, at right angles to the first, and so on. Keeping the first few gives a compact version of the data.

In practice: centre each column, then take the **singular value decomposition (SVD)** of the data matrix. The rows of `Vt` are the axes, and the squared singular values show how much variation each holds.

### t-SNE and UMAP

PCA can only rotate and drop axes. **t-SNE** and **UMAP** bend space to draw a two-dimensional map in which near neighbours stay near. They make striking pictures, and the pictures are easy to misread:

- The size of a cluster on the map means little.
- The distance between two clusters may mean nothing.
- Random noise can form apparent clumps.
- Different settings (t-SNE's **perplexity**, UMAP's **n_neighbors**) and different seeds give different maps.

Use them to look and to form questions. Do not measure on them.

## Worked example

All the data in these samples is invented.

**k-means and DBSCAN from scratch.** First three round blobs, then two rings.

```python
import math
import random
from statistics import mean

rng = random.Random(2)

def nearest(p, centres):
    return min(range(len(centres)), key=lambda i: math.dist(p, centres[i]))

def kmeans(points, k):
    centres = [rng.choice(points)]                      # k-means++: spread the first centres out
    while len(centres) < k:
        gaps = [min(math.dist(p, c) ** 2 for c in centres) for p in points]
        centres.append(rng.choices(points, weights=gaps)[0])
    while True:
        labels = [nearest(p, centres) for p in points]                  # step 1: assign
        groups = [[p for p, l in zip(points, labels) if l == i] for i in range(k)]
        new = [tuple(map(mean, zip(*g))) if g else c for g, c in zip(groups, centres)]   # step 2: move
        if new == centres:
            return labels, sum(math.dist(p, centres[l]) ** 2 for p, l in zip(points, labels))
        centres = new

def dbscan(points, eps, min_points):
    near = [[j for j, q in enumerate(points) if math.dist(p, q) <= eps] for p in points]
    labels, cluster = [None] * len(points), -1
    for i in range(len(points)):
        if labels[i] is not None or len(near[i]) < min_points:
            continue                                    # only a dense point can start a cluster
        cluster += 1
        stack = [i]
        while stack:
            j = stack.pop()
            if labels[j] is None:
                labels[j] = cluster
                if len(near[j]) >= min_points:          # dense points keep the cluster growing
                    stack += near[j]
    return [-1 if l is None else l for l in labels]     # -1 means noise

blobs = [(rng.gauss(cx, 0.6), rng.gauss(cy, 0.6)) for cx, cy in [(0, 0), (6, 0), (3, 5)] for _ in range(60)]
print("three blobs")
for k in range(1, 7):
    print(f"  k={k}: inertia {min(kmeans(blobs, k)[1] for _ in range(5)):7.1f}")

def ring(radius, n):
    angles = [2 * math.pi * i / n for i in range(n)]
    return [(radius * math.cos(a) + rng.gauss(0, 0.1), radius * math.sin(a) + rng.gauss(0, 0.1)) for a in angles]

rings = ring(1, 100) + ring(4, 250)
for name, labels in [("k-means", kmeans(rings, 2)[0]), ("DBSCAN ", dbscan(rings, 0.5, 4))]:
    inner, outer = labels[:100], labels[100:]
    found = {l: (inner.count(l), outer.count(l)) for l in sorted(set(labels))}
    print(f"two rings, {name}: cluster -> (inner points, outer points) {found}")
```

Output:

```text
three blobs
  k=1: inertia  2240.3
  k=2: inertia  1134.1
  k=3: inertia   137.3
  k=4: inertia   118.0
  k=5: inertia   104.0
  k=6: inertia    83.5
two rings, k-means: cluster -> (inner points, outer points) {0: (46, 124), 1: (54, 126)}
two rings, DBSCAN : cluster -> (inner points, outer points) {0: (100, 0), 1: (0, 250)}
```

The elbow is clearly at 3. On the rings, k-means cuts both circles in half, while DBSCAN separates them exactly.

**PCA with SVD.** Needs numpy. Four customer columns come from only two hidden causes.

```python
import numpy as np

rng = np.random.default_rng(0)
size = rng.normal(0, 1, 300)                         # one hidden cause: how big a customer is
other = rng.normal(0, 1, 300)                        # a second, weaker one
X = np.column_stack([
    50 + 20 * size + rng.normal(0, 4, 300),          # orders
    900 + 300 * size + rng.normal(0, 60, 300),       # spend
    30 + 8 * size + rng.normal(0, 2, 300),           # visits
    5 + 2 * other + rng.normal(0, 0.5, 300),         # returns
])

def pca(data):
    U, S, Vt = np.linalg.svd(data - data.mean(axis=0), full_matrices=False)
    for row in Vt:                                   # fix the sign, which SVD leaves open
        if row[np.argmax(np.abs(row))] < 0:
            row *= -1
    return S ** 2 / np.sum(S ** 2), Vt

share, _ = pca(X)
print("raw units, variance share:", np.round(share, 3))

Z = (X - X.mean(axis=0)) / X.std(axis=0)
share, Vt = pca(Z)
print("standardised, share:      ", np.round(share, 3))
print("component 1 weights:      ", np.round(Vt[0], 2) + 0.0)
print("component 2 weights:      ", np.round(Vt[1], 2) + 0.0)

small = (Z @ Vt[:2].T) @ Vt[:2]                      # 4 columns -> 2 numbers -> 4 columns
print(f"rebuilt from 2 numbers, information lost: {np.mean((Z - small) ** 2):.1%}")
```

Output:

```text
raw units, variance share: [1. 0. 0. 0.]
standardised, share:       [0.729 0.25  0.013 0.008]
component 1 weights:       [0.58 0.58 0.58 0.02]
component 2 weights:       [-0.01 -0.01 -0.02  1.  ]
rebuilt from 2 numbers, information lost: 2.1%
```

In raw units, spend swamps everything and PCA seems to find one dimension. After standardising, the true shape appears: one axis for customer size (orders, spend and visits together) and one for returns.

## Where it is used

- **Search by meaning.** A model turns each document and each query into an embedding. Search returns the nearest vectors. This is the retrieval step in [retrieval-augmented generation](retrieval_augmented_generation.md).
- **Recommendations.** Users and items become vectors, and nearby items are candidates. See [recommender systems](recommender_systems.md).
- **Operations.** Grouping similar log lines or crash reports so one bug is one ticket.
- **Anomaly detection.** A point far from every cluster, or badly rebuilt by PCA, deserves a look.
- **Compression and speed.** Fewer dimensions mean smaller indexes and faster models.

### Similarity search at scale

Comparing a query with every vector is exact and simple, and it is fine for thousands of items. With millions, systems use **approximate nearest neighbour (ANN)** search, which gives up a little accuracy for a large speed gain. One common index splits vectors into lists with k-means and searches only the closest lists. Needs numpy.

```python
import numpy as np

rng = np.random.default_rng(1)

def unit(v):                                                  # length 1, so dot product = cosine
    return v / np.linalg.norm(v, axis=1, keepdims=True)

topics = unit(rng.normal(size=(50, 32)))
docs = unit(topics[rng.integers(0, 50, 20000)] + rng.normal(0, 0.25, (20000, 32)))
queries = unit(topics[rng.integers(0, 50, 100)] + rng.normal(0, 0.25, (100, 32)))
exact = np.argsort(-(queries @ docs.T), axis=1)[:, :10]       # compare with every document

centres = docs[rng.choice(len(docs), 100, replace=False)]     # an inverted-file index:
for _ in range(10):                                           # k-means the documents into 100 lists
    owner = np.argmax(docs @ centres.T, axis=1)
    centres = unit(np.array([docs[owner == i].sum(axis=0) if np.any(owner == i) else centres[i]
                             for i in range(100)]))
owner = np.argmax(docs @ centres.T, axis=1)

print("lists searched  documents compared  recall of true top 10")
for probes in (1, 3, 10, 30, 100):
    found, compared = 0, 0
    for q, truth in zip(queries, exact):
        chosen = np.argsort(-(centres @ q))[:probes]
        ids = np.flatnonzero(np.isin(owner, chosen))
        best = ids[np.argsort(-(docs[ids] @ q))[:10]]
        found += len(set(best) & set(truth))
        compared += len(ids)
    print(f"{probes:>14}  {compared / len(queries) / len(docs):>18.1%}  {found / 1000:>21.1%}")
```

Output:

```text
lists searched  documents compared  recall of true top 10
             1                1.3%                  59.3%
             3                3.1%                  81.2%
            10               10.1%                  94.1%
            30               30.2%                  99.4%
           100              100.0%                 100.0%
```

Searching 10% of the data found 94% of the true neighbours here. **Recall** is the number to watch. Another popular index, **HNSW**, walks a layered graph of neighbours. Libraries such as Faiss offer both, and many databases now include them.

## Choices and trade-offs

| Need | Reasonable first choice | Watch out for |
|---|---|---|
| Fast grouping, roughly round clusters | k-means | You must choose `k`; outliers pull centres |
| Odd shapes, noise to be set aside | DBSCAN or HDBSCAN | Choosing `eps`; weak in very high dimensions |
| Fewer columns for a model | PCA | Keeps variation, which is not always what predicts |
| A picture for a person | UMAP or t-SNE | Do not read sizes and gaps |
| Text or image similarity | A pretrained embedding model | It reflects what that model was trained on |
| Nearest neighbours in a modest collection | Exact search, and time it | Memory grows with vectors × dimensions |

For clustering high-dimensional embeddings, a common recipe is to reduce them first (PCA or UMAP), then run HDBSCAN.

## Common mistakes

1. **Forgetting to scale.** One column in rupees can silently become the whole analysis.
2. **Believing clusters exist because the algorithm returned them.** k-means splits even uniform noise into `k` neat groups. Rerun with other seeds and a sample of rows, and see what survives.
3. **Mixing embedding models.** Vectors from two different models do not share a space. Changing the model means embedding everything again.
4. **Fitting PCA on all data before splitting.** For a supervised task this is leakage. Fit it on training data only.
5. **Naming a cluster from its two nicest members.** Read a random sample, and some members far from the centre.

## What strong engineers know

- **The features decide the clusters.** Grouping customers by spend and by complaint text gives different "segments", and both are real. Decide what action the groups should support, then choose what goes in.
- **High dimensions make distances bunch together.** The nearest and farthest points become surprisingly similar, so density and `eps` lose meaning. Reducing dimensions first often helps.
- **Similar is not the same as relevant.** Embeddings place "how to enable X" close to "how to disable X". Combine vector search with keyword search, filters or a reranking model when exactness matters.
- **Measure ANN recall on your own queries.** Recall depends on the data, the filters and the settings. Keep exact search on a sample as the reference, and recheck as the collection grows.
- **Small components can carry the signal.** A fraud pattern may move almost none of the total variance. PCA throws it away unless you check.

## Practice

1. **Fool k-means (30 min).** In the first sample, run k-means on 200 uniformly random points with `k = 4`. *Done when* you can show that it returns four groups and explain why that proves nothing.
2. **Tune DBSCAN (1 hour).** Try `eps` from 0.1 to 4 on the rings and count clusters and noise points. *Done when* you can name the range that gives the correct answer and describe both failures.
3. **Index trade-off (2 hours).** Change the third sample to 30 and then 300 lists. *Done when* you have a small table of recall against fraction compared and can pick a setting for a 95% recall target.

## Check yourself

<details><summary>1. k-means gives different results on each run. Is it broken?</summary>

No. It finds a local minimum that depends on the starting centres. Use k-means++ and several starts. If results still differ a lot, the data may not have clear groups.
</details>

<details><summary>2. The first principal component explains 99% of the variance. What do you check first?</summary>

Units. One column with a much larger scale can produce this. Standardise and look again.
</details>

<details><summary>3. On a t-SNE map one cluster is twice as wide as another. Are its members more varied?</summary>

You cannot tell. t-SNE adjusts to local density, so sizes on the map do not reflect spread in the original space. Measure in the original space.
</details>

<details><summary>4. Why normalise embeddings to length 1?</summary>

The dot product then equals cosine similarity, and ranking by it matches ranking by Euclidean distance. Some models are trained for a specific measure, so follow their documentation.
</details>

<details><summary>5. When is exact search better than an ANN index?</summary>

When the collection is small, when filters leave only a few candidates, or when every true match matters. It has no index to build and perfect recall.
</details>

## Watch and read

- [Visualizing data using t-SNE](https://www.youtube.com/watch?v=RJVL80Gg3lA), Laurens van der Maaten, a co-creator of t-SNE. Why PCA pictures fall short and what t-SNE does instead.
- [Eigenvectors and eigenvalues](https://www.youtube.com/watch?v=PFDu9oVAE-g), 3Blue1Brown. The linear algebra under PCA.
- [How to use t-SNE effectively](https://distill.pub/2016/misread-tsne/), Distill. Interactive examples of how maps mislead.
- [scikit-learn user guide: clustering](https://scikit-learn.org/stable/modules/clustering.html). Pictures of which method handles which shape.

## Sources

Checked December 2026.

- [scikit-learn user guide: clustering](https://scikit-learn.org/stable/modules/clustering.html) (inertia, k-means++, DBSCAN, HDBSCAN, silhouette)
- [Wattenberg, Viégas and Johnson: How to use t-SNE effectively](https://distill.pub/2016/misread-tsne/) (misreadings)
- [UMAP documentation: using UMAP for clustering](https://umap-learn.readthedocs.io/en/latest/clustering.html) (density is not preserved, false splits)
- [Douze and others: The Faiss library](https://arxiv.org/abs/2401.08281) (approximate search and index types)
- [Malkov and Yashunin: HNSW](https://arxiv.org/pdf/1603.09320) (graph index)

_Last reviewed: 2026-12_
