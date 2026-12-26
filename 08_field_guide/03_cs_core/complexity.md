# Algorithmic complexity

> How the cost of a program grows when its input grows, and which problems we do not know how to solve quickly at all.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Discrete maths and logic](discrete_maths_and_logic.md) | [CS201](../../02_year_2_core_computer_science/semester_3/CS201_algorithms_and_complexity/README.md), [CSG402](../../03_majors/computer_science_general/year_4/CSG402_complexity_theory_and_theoretical_cryptography/README.md) |

## What it is and why it exists

Your report runs in 1 second with 1,000 customers. With 100,000 customers it has not finished after two hours. Nothing is broken. The code compares every customer with every other customer, so 100 times more data means 10,000 times more work.

**Complexity** describes that growth. It ignores the machine, the language and small details, and asks: if the input gets bigger, how fast does the work (or the memory) grow?

- **n** is the size of the input: rows, characters, nodes.
- **Time complexity** counts basic steps. **Space complexity** counts extra memory.
- **Big O**, written `O(f(n))`, is an upper bound on growth. It means that beyond some size, the cost is at most a constant times `f(n)`.

So `3n² + 50n + 7` is `O(n²)`. For large n the square term dwarfs the rest, and the constant 3 depends on the machine.

Two related symbols: `Ω(f(n))` is a lower bound and `Θ(f(n))` is both at once. In everyday speech people say "O" when they mean "Θ".

## How it works

**The common classes, from gentle to hopeless.**

| Class | Name | Typical source | n doubles, work roughly |
|---|---|---|---|
| `O(1)` | Constant | Index into an array, average hash lookup | Stays the same |
| `O(log n)` | Logarithmic | Binary search, balanced tree lookup | Adds one step |
| `O(n)` | Linear | One pass over the data | Doubles |
| `O(n log n)` | Linearithmic | Good general sorting | A bit more than doubles |
| `O(n²)` | Quadratic | A loop inside a loop | 4 times |
| `O(2ⁿ)` | Exponential | Trying every subset | Squares |

**Reading code.** Steps in sequence add, and the largest term wins. Nested loops multiply. A loop that halves the problem each time is logarithmic. Watch for hidden loops: `x in some_list`, slicing and string concatenation inside a loop all cost more than they look.

**Which case?** The **worst case** is the most expensive input of size n. The **average case** assumes inputs are random in some way. Big O says nothing about which one you are quoting, so say it.

**Amortised cost** is the cost per operation averaged over a long sequence, with no randomness involved. Appending to a dynamic array is sometimes expensive, because the whole array moves. If the capacity doubles each time, those moves are rare enough that each append costs `O(1)` amortised.

**Recurrences and the master theorem.** A recursive algorithm that makes `a` calls on inputs of size `n/b` and does `f(n)` other work satisfies `T(n) = a × T(n/b) + f(n)`. Compare `f(n)` with `n` raised to `log_b(a)`, which is the number of leaves in the call tree:

| If the other work is | Then `T(n)` is | Example |
|---|---|---|
| Polynomially smaller than the leaves | Θ(leaves) | `T(n) = 2T(n/2) + 1` gives Θ(n) |
| The same size as the leaves | Θ(leaves × log n) | Merge sort, `2T(n/2) + n`, gives Θ(n log n) |
| Polynomially larger, and well behaved | Θ(f(n)) | `2T(n/2) + n²` gives Θ(n²) |

It does not cover every recurrence, for example when the parts have very unequal sizes.

**P, NP and NP-complete.** These classify yes or no questions.

- **P:** can be *solved* in polynomial time, such as `O(n²)` or `O(n³)`.
- **NP:** a proposed "yes" answer can be *checked* in polynomial time. A filled Sudoku is quick to verify.
- **NP-hard:** at least as hard as everything in NP.
- **NP-complete:** in NP and NP-hard. A polynomial algorithm for one of them would give one for all of NP.

```mermaid
flowchart TD
    Q["A new problem"] --> A{"Known fast algorithm?"}
    A -->|"yes"| P["Use it: the problem is in P"]
    A -->|"not found"| B{"Can a solution be checked fast?"}
    B -->|"yes"| C{"Does a known NP-complete problem reduce to it?"}
    C -->|"yes"| D["NP-complete: stop hunting for an exact fast method"]
    C -->|"no"| E["Open: could be easier than it looks"]
    B -->|"no"| F["Possibly harder than NP"]
```

To **reduce** problem X to problem Y means to turn any instance of X into an instance of Y quickly. If X is hard and reduces to Y, then Y is hard too. Whether P equals NP is one of the Clay Institute's Millennium Problems and is still unsolved.

## Worked example

**Count the steps instead of timing them.** The counts below are the same on every machine.

```python
def binary_search(n):                   # O(log n): look for something that is not there
    lo, hi, steps = 0, n, 0
    while lo < hi:
        steps += 1
        lo = (lo + hi) // 2 + 1
    return steps

def linear_scan(n):                     # O(n)
    return sum(1 for _ in range(n))

def merge_sort_steps(n):                # O(n log n): items moved while merging
    return 0 if n < 2 else merge_sort_steps(n // 2) + merge_sort_steps(n - n // 2) + n

def all_pairs(n):                       # O(n^2)
    return sum(1 for i in range(n) for j in range(i + 1, n))

print(f"{'n':>6} {'log n':>6} {'n':>6} {'n log n':>8} {'n^2':>10}")
for n in (500, 1000, 2000, 4000):
    print(f"{n:6d} {binary_search(n):6d} {linear_scan(n):6d} {merge_sort_steps(n):8d} {all_pairs(n):10d}")

def subsets(n):                         # O(2^n)
    return 1 if n == 0 else subsets(n - 1) + subsets(n - 1)

print("\n2^n:", ", ".join(f"n={n}: {subsets(n):,}" for n in (5, 10, 15, 20)))
```

Output:

```text
     n  log n      n  n log n        n^2
   500      8    500     4488     124750
  1000      9   1000     9976     499500
  2000     10   2000    21952    1999000
  4000     11   4000    47904    7998000

2^n: n=5: 32, n=10: 1,024, n=15: 32,768, n=20: 1,048,576
```

Each time n doubles, `log n` gains 1 and `n²` grows 4 times. This is a quick test for your own code: double the input and see what the cost does.

**Amortised cost depends on the growth rule.**

```python
def copies_needed(n, grow):
    capacity, size, copies = 1, 0, 0
    for _ in range(n):
        if size == capacity:            # full: move everything to a bigger block
            copies += size
            capacity = grow(capacity)
        size += 1
    return copies

print(f"{'appends':>8} {'double when full':>17} {'add 100 when full':>18}")
for n in (1_000, 10_000, 100_000):
    print(f"{n:8d} {copies_needed(n, lambda c: c * 2):17d} {copies_needed(n, lambda c: c + 100):18d}")
```

Output:

```text
 appends  double when full  add 100 when full
    1000              1023               4510
   10000             16383             495100
  100000            131071           49951000
```

Doubling never copies more than twice per append. Adding a fixed amount turns a loop of appends into quadratic work.

**When constants win.** Insertion sort is `O(n²)` and merge sort is `O(n log n)`.

```python
import random

def insertion_sort(a):                  # returns comparisons + writes
    work = 0
    for i in range(1, len(a)):
        item, j = a[i], i - 1
        while j >= 0:
            work += 1
            if a[j] <= item:
                break
            a[j + 1] = a[j]
            work += 1
            j -= 1
        a[j + 1] = item
        work += 1
    return work

def merge_sort(a):
    if len(a) < 2:
        return 0
    left, right = a[:len(a) // 2], a[len(a) // 2:]
    work = merge_sort(left) + merge_sort(right) + len(a)     # copying into the halves
    i = j = 0
    for k in range(len(a)):
        if j == len(right) or (i < len(left) and left[i] <= right[j]):
            a[k], i = left[i], i + 1
        else:
            a[k], j = right[j], j + 1
        work += 2                       # about one comparison and one write
    return work

rng = random.Random(4)
print(f"{'n':>5} {'insertion':>10} {'merge':>8}")
for n in (8, 16, 32, 64, 128, 1024):
    data = [[rng.random() for _ in range(n)] for _ in range(50)]
    ins = sum(insertion_sort(row[:]) for row in data) // 50
    mer = sum(merge_sort(row[:]) for row in data) // 50
    print(f"{n:5d} {ins:10d} {mer:8d}")
```

Output:

```text
    n  insertion    merge
    8         39       72
   16        147      192
   32        567      480
   64       2170     1152
  128       8432     2688
 1024     523226    30720
```

Below about 20 items the "slow" algorithm does less work here. Real libraries use this: CPython's sort handles arrays shorter than 64 with a binary insertion sort.

**Checking is easy, finding is hard.** Subset sum asks whether some of the numbers add up to a target.

```python
import random
from itertools import combinations

def search(numbers, target):            # try every subset: exponential
    tried = 0
    for size in range(len(numbers) + 1):
        for chosen in combinations(numbers, size):
            tried += 1
            if sum(chosen) == target:
                return chosen, tried
    return None, tried

rng = random.Random(2)
for n in (10, 14, 18, 22):
    numbers = [rng.randrange(1, 10**9) * 2 for _ in range(n)]   # all even
    answer = numbers[1::2]
    print(f"n={n:2d}: checking a given answer takes {len(answer):2d} additions; "
          f"proving no subset makes an odd target tried {search(numbers, sum(answer) + 1)[1]:>9,} subsets")
```

Output:

```text
n=10: checking a given answer takes  5 additions; proving no subset makes an odd target tried     1,024 subsets
n=14: checking a given answer takes  7 additions; proving no subset makes an odd target tried    16,384 subsets
n=18: checking a given answer takes  9 additions; proving no subset makes an odd target tried   262,144 subsets
n=22: checking a given answer takes 11 additions; proving no subset makes an odd target tried 4,194,304 subsets
```

You can see at once that even numbers cannot sum to an odd one. The brute force cannot. NP-completeness is about the general case, and special structure is often the way out.

## Where it is used

- **Code review.** Spotting a lookup in a list inside a loop, and replacing it with a set.
- **Databases.** An index turns a scan of the whole table into a tree search. See [relational databases](relational_databases.md).
- **System design.** Fan-out per user, per message or per pair decides whether a design survives growth. See [system design](../04_software_engineering/system_design.md).
- **Security.** Password hashing is made deliberately costly, and public key cryptography relies on problems with no known fast method. See [cryptography](../08_security/cryptography.md).
- **Scheduling and routing.** Many are NP-hard, so products use heuristics and solvers.

## Choices and trade-offs

When a problem is NP-hard, you still have to ship something.

| Way out | You keep | You give up |
|---|---|---|
| Solve small inputs exactly | The best answer | Large inputs |
| Solver (SAT or integer programming) | Exact answers, often quickly in practice | Guarantees on running time |
| Approximation algorithm | Speed and a proven bound | The optimum |
| Heuristic or local search | Speed and simplicity | Any guarantee |
| Restrict the input | Exactness and speed | Generality |

Time and space also trade. A cache or a lookup table spends memory to save work.

## Common mistakes

1. **Treating Big O as speed.** It describes growth. An `O(n)` scan of an array can beat an `O(log n)` walk through scattered memory for small n.
2. **Forgetting the size of one step.** Comparing two strings of length m is `O(m)`, so sorting n of them is not `O(n log n)` character work.
3. **Ignoring hidden loops.** `list.index`, `in` on a list and `s += piece` can each turn a linear function into a quadratic one.
4. **Calling amortised or average cost a guarantee.** One append may still pause while the array moves. A hash table has a bad worst case.
5. **Saying "NP means not polynomial".** It means checkable in polynomial time, and it contains all of P.
6. **Optimising before measuring.** If n is 50 and always will be, write the clear version.

## What strong engineers know

- **Ask for n first.** "How many, at most, and how often?" often settles the design before any code. Measure once how many simple steps your language does per second. Then n and a complexity class give you a time estimate.
- **Memory access is part of the constant, and it can be large.** Contiguous arrays are friendly to the cache. Pointer chasing is not. See the [memory hierarchy](../01_history_and_hardware/memory_hierarchy.md).
- **Watch for accidental quadratics.** They pass every test with small data and fail in production a year later. A test that doubles the input and checks the growth catches them.
- **Recognising hardness saves weeks.** If your problem is "pick the best subset subject to rules", suspect NP-hard. Reach for a solver or an approximation before inventing your own search.
- **The worst case can be chosen by someone else.** If outsiders supply the input, an average case promise is not enough. Use randomised or worst case safe methods, and limit input sizes.

## Practice

1. **Find the quadratic (30 min).** Write a function that removes duplicates from a list using `if x not in result`. Count comparisons for 1,000 and 2,000 items, then fix it with a set. *Done when* you can explain both growth rates.
2. **Measure a recurrence (1 hour).** Count the steps of `T(n) = 2T(n/2) + 1`, `+ n` and `+ n²`. *Done when* doubling n changes each count as the master theorem predicts.
3. **Beat brute force (3 hours).** Solve subset sum for 30 numbers by splitting them into two halves and matching the sums. *Done when* it checks far fewer than 2³⁰ subsets and you can state the space cost.

## Check yourself

<details><summary>1. Two loops over n, one after the other. O(n²)?</summary>

No. Sequential steps add: `n + n` is `O(n)`. Only nesting multiplies.
</details>

<details><summary>2. Why is binary search O(log n)?</summary>

Each comparison halves the remaining range. You can halve n about log₂ n times before one item is left.
</details>

<details><summary>3. What does amortised O(1) promise?</summary>

Any sequence of k operations costs `O(k)` in total. It does not promise that each single operation is fast.
</details>

<details><summary>4. Someone finds a polynomial algorithm for one NP-complete problem. What follows?</summary>

P equals NP, because every problem in NP reduces to it in polynomial time. The algorithm might still be too slow to use if the polynomial is huge.
</details>

<details><summary>5. An algorithm is O(n²) and another O(n). Which do you pick for n = 10?</summary>

Whichever is simpler or measures faster. At that size the constants decide.
</details>

## Watch and read

- [P vs. NP and the Computational Complexity Zoo](https://www.youtube.com/watch?v=YX40hbAHx3s), hackerdashery. The clearest short tour of the classes.
- [What P vs NP is actually about](https://www.youtube.com/watch?v=6OPsH8PK7xM), Polylog. Turns programs into circuits and runs them backwards.
- [Efficiency with Algorithms, Performance with Data Structures](https://www.youtube.com/watch?v=fHNmRkzxHWs), Chandler Carruth, CppCon 2014. Why Big O and real speed differ.

## Sources

Checked December 2026.

- [Clay Mathematics Institute: P vs NP](https://www.claymath.org/millennium/p-vs-np/) (statement and status of the problem)
- [MIT 6.046J, Spring 2015, lecture 5 notes on amortised analysis](https://www.ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/13e2c7d165259712327af0af312a068e_MIT6_046JS15_lec05.pdf) (table doubling)
- [CPython: listsort.txt](https://github.com/python/cpython/blob/main/Objects/listsort.txt) (timsort and its use of binary insertion sort)
- [Python documentation: itertools](https://docs.python.org/3/library/itertools.html) (`combinations` used above)

_Last reviewed: 2026-12_
