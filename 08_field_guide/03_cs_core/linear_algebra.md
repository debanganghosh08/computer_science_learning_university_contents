# Linear algebra for programmers

> The maths of lists of numbers and the operations that transform them. It runs under graphics, search, recommendations and every neural network.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Basic Python](../02_programming/python.md) | [FND113](../../01_year_1_foundations/semester_2/FND113_linear_algebra_and_calculus_for_computing/README.md), [CS206](../../02_year_2_core_computer_science/semester_3/CS206_mathematics_for_machine_learning/README.md) |

## What it is and why it exists

You want to find the support article closest to a user's question. You want to turn a 3D model by 30 degrees. You want to guess which film someone will like. These look unrelated. All three are done by arranging numbers in rows and multiplying them.

- **Vector:** an ordered list of numbers, such as `[3, 1]`. You can read it as a point, an arrow, or a row of features of one thing.
- **Matrix:** a grid of numbers. `m × n` means m rows and n columns. It can be a table of data, or an operation on vectors.
- **Dot product:** multiply two vectors position by position and add. `[1, 2] · [3, 4] = 1×3 + 2×4 = 11`.
- **Linear:** an operation f is linear if `f(a + b) = f(a) + f(b)` and `f(c × a) = c × f(a)`. Scaling and rotating are linear. Squaring is not.

The subject exists because linear operations are the ones we can analyse completely and compute very fast. Many harder problems are solved by replacing them with a series of linear steps.

## How it works

**A matrix is a function.** It takes a vector in and gives a vector out. Each output number is the dot product of one row with the input. The columns tell you where the basic arrows land: column 1 is the image of `(1, 0)`, column 2 the image of `(0, 1)`. Once you know those, you know the output for every input.

**Matrix multiplication is function composition.** `R × S` means "apply S, then R". So order matters, and `R × S` is usually not `S × R`. Multiplying an `n × m` matrix by an `m × p` matrix in the ordinary way takes `n × m × p` multiplications.

**Dot products measure similarity.** `a · b = |a| |b| cos θ`, where `|a|` is the length of a and θ is the angle between the arrows. Divide by both lengths and you get **cosine similarity**, which compares direction and ignores size. It runs from -1 (opposite) through 0 (at right angles) to 1 (same direction).

**Rank** is the number of independent directions in a matrix. If one column is the sum of two others, it adds nothing. A rank lower than the size means the operation flattens space and cannot be undone: there is no **inverse**.

**Eigenvectors** are the arrows a square matrix keeps on their own line. It only stretches, shrinks or flips them:

`A × v = λ × v`

The factor `λ` is the **eigenvalue**. Apply A again and again and the direction with the largest `λ` (in absolute value) takes over. That single fact explains page ranking, the long-run behaviour of systems, and why some training loops blow up. Some matrices, such as a quarter turn of the plane, have no real eigenvectors at all.

**Singular value decomposition (SVD)** says that *any* matrix, square or not, is three simple steps:

```mermaid
flowchart LR
    X["input vector"] --> V["Vᵀ: rotate or reflect"]
    V --> S["Σ: stretch each axis by a singular value"]
    S --> U["U: rotate or reflect again"]
    U --> Y["output vector"]
```

For a matrix that is not square, the middle step also adds or removes dimensions. The singular values come out sorted from large to small. Keep only the largest k and you get the closest rank k matrix to the original, measured by the sum of squared differences. This is how you compress a table without choosing by hand what to drop.

## Worked example

**A matrix is a function, and order matters.**

```python
def apply(M, v):                      # matrix times vector: one dot product per row
    return [sum(m * x for m, x in zip(row, v)) for row in M]

def matmul(A, B):                     # the matrix that means "first B, then A"
    return [[sum(a * b for a, b in zip(row, col)) for col in zip(*B)] for row in A]

stretch = [[2, 0], [0, 1]]            # double the x axis
rotate = [[0, -1], [1, 0]]            # quarter turn anticlockwise
v = [3, 1]

print("stretch then rotate, step by step:", apply(rotate, apply(stretch, v)))
print("one combined matrix:             ", matmul(rotate, stretch), "->", apply(matmul(rotate, stretch), v))
print("rotate then stretch:             ", matmul(stretch, rotate), "->", apply(matmul(stretch, rotate), v))
print("columns of the combined matrix are where (1,0) and (0,1) land:",
      apply(matmul(rotate, stretch), [1, 0]), apply(matmul(rotate, stretch), [0, 1]))
```

Output:

```text
stretch then rotate, step by step: [-1, 6]
one combined matrix:              [[0, -1], [2, 0]] -> [-1, 6]
rotate then stretch:              [[0, -2], [1, 0]] -> [-2, 3]
columns of the combined matrix are where (1,0) and (0,1) land: [0, 2] [-1, 0]
```

**Search by meaning.** An **embedding** is a vector a model produces so that similar things point in similar directions. Real ones have hundreds or thousands of numbers that have no names. Here are three made-up ones.

```python
from math import sqrt

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def cosine(a, b):                     # 1 = same direction, 0 = unrelated
    return dot(a, b) / (sqrt(dot(a, a)) * sqrt(dot(b, b)))

# Made-up 3-number "embeddings": (about money, about animals, about code)
docs = {
    "refund policy":        [0.9, 0.0, 0.1],
    "invoice not received": [0.8, 0.1, 0.2],
    "python crashed":       [0.0, 0.3, 0.9],
    "caring for a puppy":   [0.1, 0.9, 0.0],
}
query = [0.9, 0.0, 0.3]               # "why was I charged twice?"

for title, vec in sorted(docs.items(), key=lambda kv: -cosine(query, kv[1])):
    print(f"{cosine(query, vec):.3f}  {title}")
```

Output:

```text
0.990  invoice not received
0.978  refund policy
0.300  python crashed
0.105  caring for a puppy
```

**Rank finds redundant data.**

```python
from fractions import Fraction

def rank(matrix):
    """Count the independent rows by Gaussian elimination, with exact fractions."""
    rows = [[Fraction(x) for x in r] for r in matrix]
    found = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(found, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[found], rows[pivot] = rows[pivot], rows[found]
        for i in range(found + 1, len(rows)):
            factor = rows[i][col] / rows[found][col]
            rows[i] = [a - factor * b for a, b in zip(rows[i], rows[found])]
        found += 1
    return found

sales = [[10, 20, 30],     # columns: online, shop, total
         [5, 5, 10],
         [7, 3, 10],
         [1, 9, 10]]
print("columns: 3, rank:", rank(sales), "-> one column adds no information")
```

Output:

```text
columns: 3, rank: 2 -> one column adds no information
```

**Eigenvectors rank a web.** A page is important if important pages link to it. That sentence is circular, and an eigenvector solves it. Multiply a starting guess by the link matrix until it stops moving. This is **power iteration**.

```python
# Who is important? A tiny web of four pages (the idea behind PageRank).
links = {"home": ["docs", "blog"], "docs": ["home"], "blog": ["home", "docs"], "old": ["home"]}
pages = list(links)
score = {p: 1 / len(pages) for p in pages}

for step in range(1, 101):
    new = {p: 0.15 / len(pages) for p in pages}
    for page, targets in links.items():
        for t in targets:
            new[t] += 0.85 * score[page] / len(targets)
    change = sum(abs(new[p] - score[p]) for p in pages)
    score = new
    if change < 1e-6:
        break

print(f"settled after {step} steps")
for p in sorted(pages, key=score.get, reverse=True):
    print(f"{p:5s} {score[p]:.3f}")
```

Output:

```text
settled after 20 steps
home  0.429
docs  0.313
blog  0.220
old   0.037
```

**SVD finds hidden structure.** These 8,000 ratings were built from just 3 hidden tastes plus noise. Needs numpy.

```python
import numpy as np

rng = np.random.default_rng(0)
users, films, taste_axes = 100, 80, 3
ratings = rng.normal(size=(users, taste_axes)) @ rng.normal(size=(taste_axes, films))
ratings += 0.1 * rng.normal(size=(users, films))              # a little noise

U, s, Vt = np.linalg.svd(ratings, full_matrices=False)
print("largest singular values:", " ".join(f"{x:.1f}" for x in s[:6]))

for k in (1, 2, 3, 10):
    approx = (U[:, :k] * s[:k]) @ Vt[:k]
    error = np.linalg.norm(ratings - approx) / np.linalg.norm(ratings)
    print(f"rank {k:2d}: keep {k * (users + films + 1):5d} of {users * films} numbers, error {error:.1%}")
```

Output:

```text
largest singular values: 100.2 87.2 85.2 1.8 1.8 1.8
rank  1: keep   181 of 8000 numbers, error 77.3%
rank  2: keep   362 of 8000 numbers, error 54.2%
rank  3: keep   543 of 8000 numbers, error 5.5%
rank 10: keep  1810 of 8000 numbers, error 4.7%
```

The cliff after the third value is the answer: there are three tastes. Going from 3 to 10 costs three times the space and only fits noise.

## Where it is used

- **Neural networks.** A layer is a matrix multiplication followed by a simple bend. See [neural networks](../07_ai_and_machine_learning/neural_networks.md) and [transformers](../07_ai_and_machine_learning/transformers.md).
- **Search and recommendation.** Embeddings plus dot products. See [retrieval augmented generation](../07_ai_and_machine_learning/retrieval_augmented_generation.md).
- **Graphics and robotics.** Rotation, scaling and camera projection are matrices. See [computer graphics](../09_specialist_fields/computer_graphics.md).
- **Data analysis.** Principal component analysis is SVD on centred data. See [clustering and dimensionality](../07_ai_and_machine_learning/clustering_and_dimensionality.md).
- **Fitting models.** Least squares finds the line or plane closest to the data. See [linear models](../07_ai_and_machine_learning/linear_models.md).
- **Hardware.** Matrix multiplication is highly parallel, which is why [GPUs and accelerators](../01_history_and_hardware/gpus_and_accelerators.md) are built around it.

## Choices and trade-offs

| Need | Use | Watch out for |
|---|---|---|
| Solve `A x = b` once | A solver such as `numpy.linalg.solve` | Do not compute the inverse first: more work, more error |
| Best fit with more equations than unknowns | Least squares | Nearly identical columns make the weights unstable |
| Compress or denoise a table | Truncated SVD | Cost grows fast with size; very large data uses approximate methods |
| Largest eigenvector only | Power iteration | Slow when the top two eigenvalues are close |
| Mostly zeros | Sparse matrix formats | A dense copy of a large sparse matrix will not fit in memory |
| Fast similarity over millions of vectors | An approximate nearest neighbour index | Trades a little recall for speed |

**Numbers on a computer are approximate.** A float keeps only about 16 significant digits (64-bit) or 7 (32-bit). Some problems magnify that error:

```python
def solve2(a, b, c, d, e, f):         # a x + b y = e,  c x + d y = f
    det = a * d - b * c
    return (e * d - b * f) / det, (a * f - e * c) / det

for target in (2.0001, 2.0002):
    x, y = solve2(1, 1, 1, 1.0001, 2, target)
    print(f"right side (2, {target}) -> x = {x:.3f}, y = {y:.3f}")

# The order of float additions changes the answer
print(f"1e16 plus 1, then plus 1:  {(1e16 + 1.0) + 1.0:.0f}")
print(f"1e16 plus (1 plus 1):      {1e16 + (1.0 + 1.0):.0f}")
```

Output:

```text
right side (2, 2.0001) -> x = 1.000, y = 1.000
right side (2, 2.0002) -> x = 0.000, y = 2.000
1e16 plus 1, then plus 1:  10000000000000000
1e16 plus (1 plus 1):      10000000000000002
```

A change in the fourth decimal place moved the answer from (1, 1) to (0, 2). The two equations are almost the same line. The **condition number** measures this: the largest singular value divided by the smallest. A large one means small input errors become large output errors, whatever code you write.

## Common mistakes

1. **Ignoring shapes.** `(n × m)` times `(m × p)` gives `(n × p)`. Write the shapes next to your code. Most bugs in numeric code are shape bugs.
2. **Confusing `*` with `@`.** In numpy, `*` multiplies element by element. `@` is matrix multiplication.
3. **Assuming `A B = B A`.** Rotate then move is not move then rotate.
4. **Comparing floats with `==`.** Use a tolerance, such as `math.isclose`.
5. **Ranking by raw dot product when you meant cosine.** Long vectors win whatever their direction. Normalise first, or use the measure your embedding model was trained for.
6. **Writing your own loops for production maths.** Libraries call tuned code that handles cache and vector instructions. Write loops to learn, then call the library.

## What strong engineers know

- **Think "function", not "grid".** Ask what a matrix does to inputs: rotate, stretch, project, mix. Shapes, rank and order of multiplication then become obvious.
- **The order of multiplication changes the cost, not the answer.** `(A B) v` and `A (B v)` are equal, but for square matrices of size n the first takes about `n³` operations and the second about `2n²`.
- **Rank is how much information is really there.** Low rank structure is why compression, recommendation and small model adapters work. A sharp drop in the singular values tells you where the signal ends.
- **Ill-conditioning is a property of the problem.** Higher precision only postpones it. Fix the features: remove near duplicates, rescale columns, or add regularisation (a penalty on large weights).
- **Memory layout decides speed.** The same `n³` loop can run many times slower if it walks memory against the grain. See the [memory hierarchy](../01_history_and_hardware/memory_hierarchy.md).

## Practice

1. **Draw with matrices (45 min).** Take the corners of a square, apply a shear, a rotation and a reflection, and print the new corners. *Done when* you can predict the result from the columns before running it.
2. **Count the work (1 hour).** Add a counter to `matmul` and compare `(A B) v` with `A (B v)` for sizes 10, 100 and 200. *Done when* your counts match `n³ + n²` and `2n²`.
3. **Tiny search engine (2 hours).** Turn 20 sentences into word-count vectors, normalise them, and rank them for a query by cosine. *Done when* the obvious best sentence comes first and you can explain one failure.

## Check yourself

<details><summary>1. What do the columns of a matrix tell you?</summary>

Where the basic vectors (1, 0, ...), (0, 1, ...) and so on are sent. Every other output is a weighted sum of those columns.
</details>

<details><summary>2. A 3 × 3 matrix has rank 2. Can you undo it?</summary>

No. It squashes 3D space onto a plane, so different inputs give the same output. There is no inverse.
</details>

<details><summary>3. Why normalise embeddings before storing them?</summary>

For vectors of length 1 the dot product equals the cosine similarity, so search can use the cheaper operation.
</details>

<details><summary>4. What happens to a vector if you apply the same matrix to it 1,000 times?</summary>

It usually lines up with the eigenvector of the largest eigenvalue in absolute value. Its length explodes if that value is above 1 and vanishes if below 1.
</details>

<details><summary>5. When is SVD the wrong tool?</summary>

When the structure is not linear, such as points on a circle or a spiral, or when the matrix is too large to decompose exactly and you only need an approximation.
</details>

## Watch and read

- [Vectors, Essence of linear algebra chapter 1](https://www.youtube.com/watch?v=fNk_zzaMoSs), 3Blue1Brown. Start of the best visual introduction.
- [Eigenvectors and eigenvalues](https://www.youtube.com/watch?v=PFDu9oVAE-g), 3Blue1Brown. What the definition means in pictures.
- [MIT 18.06 Linear Algebra, lecture 1](https://www.youtube.com/watch?v=ZK3O402wf1c), Gilbert Strang. A full university course.
- [Floating Point Numbers](https://www.youtube.com/watch?v=PZRI1IfStY0), Computerphile, with Tom Scott. Why computer arithmetic is approximate.

## Sources

Checked December 2026.

- [NumPy reference: linear algebra](https://numpy.org/doc/stable/reference/routines.linalg) (`solve`, `svd`, `eig`, `cond`)
- [MIT OpenCourseWare 18.06SC Linear Algebra](https://ocw.mit.edu/18-06SCF11) (self-study course by Gilbert Strang)
- [David Goldberg, What Every Computer Scientist Should Know About Floating-Point Arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) (precision and rounding error)
- [Python documentation: fractions](https://docs.python.org/3/library/fractions.html) (exact arithmetic used above)

_Last reviewed: 2026-12_
