# The algorithms worth knowing by heart

> A small set of methods that solve a large share of programming problems, and the ideas behind them that solve the rest.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 30 minutes | [Complexity](complexity.md), [Data structures](data_structures.md) | [CS201](../../02_year_2_core_computer_science/semester_3/CS201_algorithms_and_complexity/README.md), [CSG301](../../03_majors/computer_science_general/year_3/CSG301_advanced_algorithms/README.md) |

## What it is and why it exists

To find a word in a paper dictionary you do not read from page one. You open the middle, decide which half, and repeat. That is an **algorithm**: a finite, precise list of steps that turns an input into an output. This one finds a word among 100,000 in about 17 looks.

You will rarely write a sort at work, since libraries do it better. You learn the classics because real problems are often one of them in disguise. "Which services must restart first?" is a graph ordering. "How similar are these two strings?" is dynamic programming.

Judge any algorithm by three things: is it correct on every input, how does its cost grow (see [complexity](complexity.md)), and how hard is it to get right.

## How it works

Most algorithms come from a few design ideas.

| Idea | What you do | Works when | Examples |
|---|---|---|---|
| Binary search | Throw away half each step | The answers are ordered | Sorted lookup, "smallest size that works" |
| Divide and conquer | Split, solve the parts, combine | Parts are independent | Merge sort, quicksort, fast Fourier transform |
| Greedy | Take the best-looking choice now | A local choice is never regretted | Dijkstra, scheduling by earliest finish, Huffman coding |
| Dynamic programming | Solve each subproblem once and reuse it | Subproblems overlap | Edit distance, knapsack, shortest paths |
| Graph traversal | Visit nodes without repeating | Things and links between them | BFS, DFS, topological order |
| Randomisation | Let a random choice break bad patterns | A bad input could hurt a fixed rule | Random pivot, sampling, hashing |

```mermaid
flowchart TD
    Q["A new problem"] --> G{"Things with links between them?"}
    G -->|"yes"| GA["Graph: BFS, DFS, Dijkstra, topological sort"]
    G -->|"no"| S{"Would sorting make it easy?"}
    S -->|"yes"| SA["Sort, then scan or binary search"]
    S -->|"no"| O{"Best choice among many combinations?"}
    O -->|"no"| D["Hash table, heap or divide and conquer"]
    O -->|"yes"| GR{"Can you prove the obvious choice is safe?"}
    GR -->|"yes"| GRA["Greedy"]
    GR -->|"no"| DP["Dynamic programming, or a solver if it is too large"]
```

**How you show a greedy rule is safe.** Take any best solution. Show you can swap its first choice for the greedy choice without making it worse. This is an **exchange argument**. For example, to fit the most meetings into one room, always take the one that ends earliest: it leaves at least as much time for the rest as any other first choice. If you cannot make the swap work, look for a counterexample.

**Sorting.** The ones to understand:

| Sort | Typical time | Worst time | Extra memory | Stable | Remember it for |
|---|---|---|---|---|---|
| Insertion | `O(n²)` | `O(n²)` | None | Yes | Tiny or nearly sorted input |
| Merge | `O(n log n)` | `O(n log n)` | `O(n)` | Yes | Guaranteed time, data on disk |
| Quicksort | `O(n log n)` | `O(n²)` | `O(log n)` if written carefully | No | Fast in memory |
| Heapsort | `O(n log n)` | `O(n log n)` | None | No | Guaranteed time, little memory |
| Counting or radix | Linear in `n` plus key size | Same | Yes | Yes | Small integer keys |

**Stable** means equal items keep their original order. Python's sort is **timsort**, a stable merge sort that takes advantage of runs that are already sorted. Sorting by comparisons cannot beat `O(n log n)` in the worst case. Counting and radix sort escape the limit because they do not compare.

**Graphs.** **Breadth-first search (BFS)** explores in rings using a queue, so it finds the path with the fewest edges. **Depth-first search (DFS)** follows one path as far as it can using a stack or recursion; it is the base for cycle detection and dependency ordering. Both cost `O(V + E)` for `V` nodes and `E` edges. **Dijkstra's algorithm** finds cheapest paths when no edge cost is negative: always finish the closest unfinished node. With a binary heap it costs `O((V + E) log V)`.

**Dynamic programming.** Define the answer in terms of smaller answers, then compute each smaller answer once, either by caching a recursive function (**memoisation**) or by filling a table from the bottom (**tabulation**). The hard part is choosing what a subproblem is.

```mermaid
flowchart LR
    T["Define the state: what describes a subproblem?"] --> R["Write the recurrence: how do states combine?"]
    R --> B["Set the base cases"]
    B --> O["Choose an order, or memoise"]
    O --> P["Keep choices if you need the actual solution"]
```

## Worked example

**Binary search, on data and on answers.** Write it once as "find the first place where a condition becomes true".

```python
def first_true(low, high, good):
    """Smallest x in [low, high] with good(x), when good is False...False True...True."""
    while low < high:
        mid = (low + high) // 2
        if good(mid):
            high = mid
        else:
            low = mid + 1
    return low

marks = [31, 45, 52, 52, 52, 67, 90]
print("first 52 is at index", first_true(0, len(marks), lambda i: marks[i] >= 52))

# Binary search on the answer: smallest truck that ships these parcels in 3 trips, keeping their order
parcels = [4, 8, 2, 7, 5, 6, 3]

def trips(capacity):
    used, load = 1, 0
    for p in parcels:
        if load + p > capacity:
            used, load = used + 1, 0
        load += p
    return used

best = first_true(max(parcels), sum(parcels), lambda c: trips(c) <= 3)
print("smallest capacity:", best, "-> trips:", trips(best), "; one less needs", trips(best - 1))
```

Output:

```text
first 52 is at index 2
smallest capacity: 14 -> trips: 3 ; one less needs 4
```

**Three ways across one map.**

```python
import heapq
from collections import deque

roads = {                                 # minutes (made-up)
    "home":   [("bridge", 1), ("market", 4)],
    "bridge": [("park", 1)],
    "park":   [("school", 8), ("market", 1)],
    "market": [("office", 6)],
    "school": [("office", 1)],
    "office": [],
}

def fewest_roads(start, goal):            # breadth-first search: nearest ring first
    queue, seen = deque([[start]]), {start}
    while queue:
        path = queue.popleft()
        if path[-1] == goal:
            return path
        for nxt, _ in roads[path[-1]]:
            if nxt not in seen:
                seen.add(nxt)
                queue.append(path + [nxt])

def some_path(here, goal, seen):          # depth-first search: go deep, back up when stuck
    seen.add(here)
    if here == goal:
        return [here]
    for nxt, _ in roads[here]:
        if nxt not in seen:
            rest = some_path(nxt, goal, seen)
            if rest:
                return [here] + rest

def quickest(start, goal):                # Dijkstra: closest unfinished place first
    heap, done = [(0, [start])], set()
    while heap:
        cost, path = heapq.heappop(heap)
        here = path[-1]
        if here == goal:
            return cost, path
        if here not in done:
            done.add(here)
            for nxt, minutes in roads[here]:
                heapq.heappush(heap, (cost + minutes, path + [nxt]))

def minutes(path):
    return sum(dict(roads[a])[b] for a, b in zip(path, path[1:]))

for name, path in (("BFS", fewest_roads("home", "office")), ("DFS", some_path("home", "office", set()))):
    print(f"{name:8s} {minutes(path):2d} min  {' > '.join(path)}")
cost, path = quickest("home", "office")
print(f"Dijkstra {cost:2d} min  {' > '.join(path)}")
```

Output:

```text
BFS      10 min  home > market > office
DFS      11 min  home > bridge > park > school > office
Dijkstra  9 min  home > bridge > park > market > office
```

Each answers a different question: fewest roads, any path, least time.

**Where greedy fails and dynamic programming does not.** Make an amount with coins of 1, 3 and 4, using as few as possible.

```python
from functools import lru_cache

def greedy(amount, coins):
    used = []
    for c in sorted(coins, reverse=True):     # always take the biggest coin that fits
        while amount >= c:
            used.append(c)
            amount -= c
    return used

def dynamic(amount, coins):
    best = [[]] + [None] * amount             # best[a] = shortest list of coins making a
    for a in range(1, amount + 1):
        options = [best[a - c] + [c] for c in coins if c <= a and best[a - c] is not None]
        best[a] = min(options, key=len) if options else None
    return best[amount]

for amount in (6, 14, 30):
    print(f"{amount:2d}: greedy {greedy(amount, [1, 3, 4])}  dynamic {dynamic(amount, [1, 3, 4])}")

@lru_cache(maxsize=None)                      # the same idea, written top-down
def edit_distance(a, b):
    if not a or not b:
        return len(a) + len(b)
    return min(edit_distance(a[1:], b) + 1,                       # delete
               edit_distance(a, b[1:]) + 1,                       # insert
               edit_distance(a[1:], b[1:]) + (a[0] != b[0]))      # replace or keep

print("kitten -> sitting:", edit_distance("kitten", "sitting"), "edits,",
      edit_distance.cache_info().currsize, "subproblems solved once")
```

Output:

```text
 6: greedy [4, 1, 1]  dynamic [3, 3]
14: greedy [4, 4, 4, 1, 1]  dynamic [4, 4, 3, 3]
30: greedy [4, 4, 4, 4, 4, 4, 4, 1, 1]  dynamic [4, 4, 4, 4, 4, 4, 3, 3]
kitten -> sitting: 3 edits, 56 subproblems solved once
```

**String matching.** The Knuth-Morris-Pratt (KMP) method remembers what it already matched, so it never steps back in the text.

```python
def naive(text, pattern):
    comparisons = 0
    for i in range(len(text) - len(pattern) + 1):
        for j, ch in enumerate(pattern):
            comparisons += 1
            if text[i + j] != ch:
                break
        else:
            return i, comparisons
    return -1, comparisons

def kmp(text, pattern):
    back = [0] * len(pattern)              # how much of the match survives a mismatch
    k = 0
    for i in range(1, len(pattern)):
        while k and pattern[i] != pattern[k]:
            k = back[k - 1]
        k += pattern[i] == pattern[k]
        back[i] = k
    comparisons = j = 0
    for i, ch in enumerate(text):
        while True:
            comparisons += 1
            if ch == pattern[j]:
                j += 1
                break
            if j == 0:
                break
            j = back[j - 1]                # slide the pattern, never move back in the text
        if j == len(pattern):
            return i - j + 1, comparisons
    return -1, comparisons

text = "a" * 10_000 + "b"
pattern = "a" * 100 + "b"
for name, search in (("naive", naive), ("KMP", kmp)):
    where, comparisons = search(text, pattern)
    print(f"{name:5s} found at {where}, {comparisons:,} comparisons")
```

Output:

```text
naive found at 9900, 1,000,001 comparisons
KMP   found at 9900, 19,901 comparisons
```

**Randomness defeats a bad input.** Quickselect finds the k-th smallest item by splitting around a **pivot** and keeping only one side.

```python
import random

def quickselect(items, k, pick):
    """k-th smallest (from 0), and how many items were examined along the way."""
    examined = 0
    while True:
        pivot = pick(items)
        examined += len(items)
        smaller = [x for x in items if x < pivot]
        equal = sum(x == pivot for x in items)
        if k < len(smaller):
            items = smaller
        elif k < len(smaller) + equal:
            return pivot, examined
        else:
            k -= len(smaller) + equal
            items = [x for x in items if x > pivot]

data = list(range(3000))                   # already sorted: a common real input
rng = random.Random(9)
for name, pick in (("first item as pivot", lambda xs: xs[0]), ("random pivot", rng.choice)):
    value, examined = quickselect(data, 1500, pick)
    print(f"{name:20s} median = {value}, items examined = {examined:,}")
```

Output:

```text
first item as pivot  median = 1500, items examined = 3,377,250
random pivot         median = 1500, items examined = 7,084
```

## Where it is used

- **Version control.** Comparing files uses dynamic programming or graph search on the differences.
- **Maps and networks.** Route planners and routing protocols build on shortest path methods.
- **Build systems and schedulers.** Topological order of a dependency graph. Python ships it as `graphlib`.
- **Databases.** Sorting, merging and hashing are how joins are done. See [relational databases](relational_databases.md).
- **Debugging.** `git bisect` is binary search over commits.
- **Compression and signals.** Huffman coding is greedy; audio and image processing lean on the fast Fourier transform.

## Choices and trade-offs

| Choice | Pick the first when | Pick the second when |
|---|---|---|
| BFS or DFS | You need the fewest steps | You need to explore structure with little memory on wide graphs |
| Sort or hash | You need order, ranges or nearby items | You only need exact matches |
| Greedy or dynamic programming | You can prove no choice is regretted | You cannot prove it |
| Recursion or iteration | Depth is small and it reads better | Depth can be large (Python limits recursion) |
| Library or your own | Nearly always | Your data has structure the library cannot use |

## Common mistakes

1. **Off by one in binary search.** Decide whether `high` is included and keep that rule in every line. Test with 0, 1 and 2 items.
2. **Using BFS for weighted paths.** It counts edges, not cost.
3. **Using Dijkstra with negative edge costs.** Use Bellman-Ford.
4. **Forgetting the visited set.** A graph with a cycle then loops for ever.
5. **Trusting greedy because the examples passed.** Search for a counterexample, or compare with brute force on many small random inputs.
6. **Deep recursion on large input.** A DFS over a long chain can overflow the stack. Use an explicit stack.

## What strong engineers know

- **Reduce before you invent.** Ask which known problem this is. Naming it gives you the algorithm, its cost and its pitfalls at once.
- **Brute force is your best test.** Write the slow obvious version, then compare both on thousands of random small inputs. This finds bugs that hand-picked cases miss.
- **State the invariant.** "Everything left of `low` is too small" turns binary search from guesswork into something you can check line by line.
- **Binary search works on any monotonic question.** Capacity, rate limits, the first bad release: if "works" stays true once true, search for the boundary.
- **The input's shape matters.** Data that is nearly sorted, full of duplicates or chosen by an attacker changes which algorithm is good.

## Practice

1. **Merge sort and count inversions (1 hour).** Count pairs that are out of order while merging. *Done when* it matches a two-loop brute force on 1,000 random lists.
2. **Grid pathfinder (2 hours).** Run BFS and Dijkstra on a grid with walls and slow cells and print the paths. *Done when* you can show a grid where the two paths differ.
3. **Knapsack (2 hours).** Solve it by brute force, greedy by value per weight, and dynamic programming. *Done when* you have a small case where greedy loses and the other two agree.

## Check yourself

<details><summary>1. A sorted array has a million items. At most how many comparisons does binary search need?</summary>

About 20, because 2²⁰ is just over a million.
</details>

<details><summary>2. Why does Dijkstra fail with negative edges?</summary>

It declares a node finished when it is the closest one so far. A later negative edge could give a cheaper route to it, which it never revisits.
</details>

<details><summary>3. What two properties suggest dynamic programming?</summary>

The best answer is built from best answers to smaller problems, and the same smaller problems come up again and again.
</details>

<details><summary>4. When do you care whether a sort is stable?</summary>

When sorting by several keys one after another, for example by name and then by city. A stable second sort keeps names in order within each city.
</details>

<details><summary>5. Does a random pivot make quicksort's worst case impossible?</summary>

No. It makes it very unlikely, and no fixed input can trigger it reliably, provided the random choices cannot be predicted.
</details>

## Watch and read

- [15 Sorting Algorithms in 6 Minutes](https://www.youtube.com/watch?v=kPRA0W1kECg), Timo Bingmann. See and hear how each one moves data.
- [MIT 6.006 lecture: Dynamic Programming I](https://www.youtube.com/watch?v=OQ5jsbhAv_M), Erik Demaine. The idea as careful brute force.
- [Sorting Algorithms: Speed Is Found In The Minds of People](https://www.youtube.com/watch?v=FJJTYQYB1JQ), Andrei Alexandrescu, CppCon 2019. How far real tuning goes beyond the textbook.
- [The Fast Fourier Transform](https://www.youtube.com/watch?v=h7apO7q16V0), Reducible. A striking example of divide and conquer.

## Sources

Checked December 2026.

- [MIT OpenCourseWare 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes) (sorting, graph search, shortest paths, dynamic programming)
- [E. W. Dijkstra, A note on two problems in connexion with graphs, 1959](https://doi.org/10.1007/BF01386390) (the original shortest path paper)
- [CPython: listsort.txt](https://github.com/python/cpython/blob/main/Objects/listsort.txt) (timsort)
- [cp-algorithms: prefix function and Knuth-Morris-Pratt](https://cp-algorithms.com/string/prefix-function.html)
- [Python documentation: bisect](https://docs.python.org/3/library/bisect.html) (binary search in the standard library)
- [Python documentation: graphlib](https://docs.python.org/3/library/graphlib.html) (topological sorting)

_Last reviewed: 2026-12_
