# The memory hierarchy: registers, cache, RAM

> Fast memory is small and large memory is slow. Computers stack several kinds, and your program's speed depends on where its data is found.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [From transistor to CPU](transistor_to_cpu.md), [C](../02_programming/c_language.md) | [CS202](../../02_year_2_core_computer_science/semester_3/CS202_computer_architecture_and_systems_programming/README.md), [SWE305](../../03_majors/software_engineering/year_3/SWE305_concurrency_and_performance_engineering/README.md) |

## What it is and why it exists

A processor can add two numbers in about one cycle. Fetching a number from main memory takes a few hundred cycles. If every instruction waited for main memory, the processor would sit idle most of the time.

Memory that is both huge and fast would be far too expensive and too large to place next to the processor. So computers use layers: a little very fast memory, more of a slower kind, and so on.

```mermaid
flowchart TD
    R["Registers: a few hundred bytes to a few KiB, inside the core"] --> L1["L1 cache: tens of KiB per core"]
    L1 --> L2["L2 cache: hundreds of KiB to a few MiB"]
    L2 --> L3["L3 cache: several MiB or more, often shared by cores"]
    L3 --> M["Main memory (RAM): gigabytes"]
    M --> D["SSD or disk: terabytes, keeps data without power"]
```

Going down, capacity grows, cost per byte falls and each access gets slower. A **cache** is a small fast store that keeps copies of data used recently, hoping it will be used again.

## How it works

### Locality

The trick works because programs are not random. They show **locality**:

- **Temporal locality:** data used now is likely to be used again soon, like a loop counter.
- **Spatial locality:** data next to it is likely to be used soon, like the next array element.

### Cache lines

Caches do not fetch one byte. They move a whole block called a **cache line**, usually 64 bytes. Read one 4-byte integer and the other 15 in its line arrive with it. That is why walking an array in order is so fast. The processor also **prefetches**: when it sees a steady pattern, it fetches the next lines before you ask.

A **hit** means the data was in the cache. A **miss** means it had to come from a lower, slower level.

### Sets and associativity

The hardware cannot search the whole cache on every access. Part of the address picks a **set**, and the line may live only in one of the few **ways** of that set.

```mermaid
flowchart LR
    A["Memory address"] --> T["tag: which block is it"]
    A --> S["set index: where to look"]
    A --> O["offset: which byte inside the 64"]
    S --> C["one set with 8 ways"]
    T --> C
    C -->|"tag matches"| H["hit: return the byte at the offset"]
    C -->|"no match"| M["miss: fetch the line, evict the least useful one"]
```

In an **8-way** cache, eight lines that map to the same set can stay at once. A ninth pushes one out, even if the rest of the cache is empty. This is a **conflict miss**. The other kinds are **compulsory** (first ever use) and **capacity** (the working data is simply bigger than the cache).

### Writes, and sharing between cores

A write usually changes the line in the cache and marks it **dirty**; it goes to memory later. With several cores, hardware keeps their caches consistent, and to write a line a core must own it.

That causes **false sharing**. Two threads write two different variables that happen to sit in the same 64-byte line. No data is shared in the program, yet the line bounces between cores on every write.

### NUMA

A large server has several processor sockets, each with its own memory attached. Any core can read all memory, but memory on its own socket is faster to reach. This is **NUMA** (non-uniform memory access). Linux by default tries to give a thread memory from the node it is running on.

## Worked example

### Rows against columns

A matrix in C is stored row by row. This simulator has a 32 KiB, 8-way cache with 64-byte lines and counts misses while reading a 256 × 256 matrix in two orders.

```python
from collections import OrderedDict

LINE = 64                                   # bytes per cache line

class Cache:
    def __init__(self, size=32 * 1024, ways=8):
        self.ways = ways
        self.sets = [OrderedDict() for _ in range(size // LINE // ways)]
        self.misses = 0

    def access(self, address):
        line = address // LINE              # which 64-byte block
        slot = self.sets[line % len(self.sets)]   # which set it must go in
        if line in slot:
            slot.move_to_end(line)          # hit: now the most recently used
        else:
            self.misses += 1
            slot[line] = True
            if len(slot) > self.ways:
                slot.popitem(last=False)    # evict the least recently used

N = 256                                     # N x N matrix of 4-byte integers, row by row

def walk(order):
    cache = Cache()
    for outer in range(N):
        for inner in range(N):
            row, col = (outer, inner) if order == "rows" else (inner, outer)
            cache.access((row * N + col) * 4)
    return cache.misses

for order in ("rows", "columns"):
    misses = walk(order)
    print(f"by {order:8s} {misses:6d} misses in {N * N} reads ({misses / (N * N):.1%})")
```

Output:

```text
by rows       4096 misses in 65536 reads (6.2%)
by columns   65536 misses in 65536 reads (100.0%)
```

By rows, one miss in every 16 reads brings the next 15 values. By columns, each read jumps 1,024 bytes. The lines of one column crowd into a few sets and are thrown out before the next column can use them. The work is identical; only the order changed. In C it looks like this:

```c
for (int row = 0; row < N; row++)         /* fast: moves along memory */
    for (int col = 0; col < N; col++)
        total += m[row][col];
```

### Associativity on its own

```python
from collections import OrderedDict

def misses(blocks, rounds=100, ways=8):
    """Read `blocks` addresses that all map to the same set of an LRU cache, again and again."""
    cache_set, count = OrderedDict(), 0
    for _ in range(rounds):
        for tag in range(blocks):
            if tag in cache_set:
                cache_set.move_to_end(tag)
            else:
                count += 1
                cache_set[tag] = True
                if len(cache_set) > ways:
                    cache_set.popitem(last=False)
    return count

for blocks in (8, 9):
    print(f"{blocks} lines in one 8-way set: {misses(blocks)} misses in {blocks * 100} reads")
```

Output:

```text
8 lines in one 8-way set: 8 misses in 800 reads
9 lines in one 8-way set: 900 misses in 900 reads
```

One line too many, and least-recently-used throws out exactly the line needed next. Real caches use approximations of this rule, but sharp drops like this do appear.

### False sharing, counted

```python
def transfers(offset_a, offset_b, writes=1000, line=64):
    """Two cores take turns writing their own counter. A core must own the line to write it."""
    owner, moved = {}, 0
    for i in range(writes):
        core = i % 2
        block = (offset_a, offset_b)[core] // line
        if owner.get(block) not in (None, core):
            moved += 1                      # the line has to travel from the other core
        owner[block] = core
    return moved

print("counters 8 bytes apart: ", transfers(0, 8), "line transfers")
print("counters 64 bytes apart:", transfers(0, 64), "line transfers")
```

Output:

```text
counters 8 bytes apart:  999 line transfers
counters 64 bytes apart: 0 line transfers
```

### Layout decides how much fits

The compiler adds **padding** so each field sits at a suitable address. Field order changes the size.

```c
#include <stdio.h>
#include <stdint.h>

struct loose { int8_t flag; int32_t id; int8_t kind; };   /* padding after each int8_t */
struct tight { int32_t id; int8_t flag; int8_t kind; };

int main(void) {
    printf("loose: %d bytes, %d per 64-byte line\n",
           (int)sizeof(struct loose), 64 / (int)sizeof(struct loose));
    printf("tight: %d bytes, %d per 64-byte line\n",
           (int)sizeof(struct tight), 64 / (int)sizeof(struct tight));
    return 0;
}
```

Output:

```text
loose: 12 bytes, 5 per 64-byte line
tight: 8 bytes, 8 per 64-byte line
```

### How much slower is each level?

Exact values differ between machines. The ratios are what to remember.

| Access | Cycles on a Pentium M (Drepper, 2007) | Rough time (list by Jeff Dean, about 2012) |
|---|---|---|
| Register | 1 or less | not listed |
| L1 cache | about 3 | 0.5 ns |
| L2 cache | about 14 | 7 ns |
| Main memory | about 240 | 100 ns |
| Random 4 KB read from SSD | not listed | 150,000 ns |

These are old machines. Measure yours when the number matters.

## Where it is used

- **Databases** keep hot pages in a buffer pool and lay out index nodes to match cache lines and disk pages. Column stores read only the columns a query needs.
- **Games** often use arrays of one field at a time (positions together, health together) instead of arrays of large objects. This is called **data-oriented design**.
- **Numerical computing** splits large matrices into blocks that fit in cache, which is why library matrix multiplication beats three naive loops.
- **High-throughput servers** pad per-thread counters to separate lines and pin threads near their memory.
- The same idea appears above the hardware: browser caches, Redis and content delivery networks. See [caching](../04_software_engineering/caching.md).

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Array | Contiguous, prefetch friendly | Inserting in the middle moves elements |
| Linked list or pointer tree | Cheap insertion | Each step may be a cache miss |
| Array of structures | All fields of one item together | Loads fields you do not use |
| Structure of arrays | Dense loops over one field, easy to vectorise | Harder to work with one whole item |
| Padding per-thread data | No false sharing | More memory |
| Blocking or tiling a loop | Keeps the working set in cache | More complex code |

## Common mistakes

1. **Counting operations and ignoring access order.** Two loops with the same arithmetic can differ many times over in speed.
2. **Benchmarking with data that fits in cache.** The result will not hold when production data is a hundred times larger.
3. **Using a linked list by habit.** For small and medium sizes a plain array usually wins, even with some shifting.
4. **Sharing a counter array across threads without padding.** Adding cores can then make the program slower.
5. **Reading "free memory is low" as a problem.** Operating systems use spare RAM to cache files and give it back when needed.

## What strong engineers know

- **The working set is the number that matters.** It is the data a program touches in a short period. Performance often falls sharply, not gradually, when it outgrows a cache level or RAM.
- **Latency and bandwidth are different limits.** Memory can deliver a long sequential stream quickly, yet each random jump still waits the full delay. Pointer chasing is bound by latency, scanning by bandwidth.
- **Data layout is a design decision, made early.** Changing how objects are stored is hard once thousands of lines depend on it. Ask what the hot loop reads before you design the types.
- **Allocation affects speed after it happens.** Objects scattered by many small allocations are slow to walk later. Arenas and pools keep related objects together.
- **Big-O assumes every access costs the same.** It does not. Use it to choose candidates, then measure with profilers that report cache misses.

## Practice

1. **Find the cliff (1 hour).** In C, sum arrays from 4 KiB to 256 MiB repeatedly and print time per element. *Done when* you can match the steps in the timings with your machine's cache sizes (`lscpu` on Linux).
2. **Tile the matrix (2 hours).** Use the simulator to count misses for transposing a 512 × 512 matrix, then process it in 16 × 16 blocks. *Done when* the blocked version has far fewer misses and you can say why.
3. **See false sharing (2 hours).** Start two threads that each increment their own counter many times, adjacent and then 64 bytes apart. *Done when* you have timed both and explained the gap.

## Check yourself

<details><summary>1. Why does reading an array in order cause one miss per 16 integers on a cold cache?</summary>

A 64-byte line holds sixteen 4-byte integers. The first read of a line misses and brings the other fifteen with it.
</details>

<details><summary>2. A cache is only half full, yet your loop keeps missing. How is that possible?</summary>

The addresses map to the same few sets. Each set holds only as many lines as it has ways, so they keep evicting each other while other sets sit unused.
</details>

<details><summary>3. Why is false sharing hard to find by reading the code?</summary>

The variables look independent. The problem is in where they land in memory, which the source does not show.
</details>

<details><summary>4. Two programs have the same O(n) loop. One walks an array, the other a linked list. Why is the array usually much faster?</summary>

Array elements are contiguous, so lines carry many of them and the prefetcher can run ahead. List nodes can be anywhere, and the address of the next one is unknown until the current one arrives.
</details>

<details><summary>5. What does NUMA change for a multithreaded server?</summary>

A thread is faster when its data is in the memory of its own socket. Allocating everything from one thread and using it from another socket adds delay on every miss.
</details>

## Watch and read

- [CPU caches and why you care](https://www.youtube.com/watch?v=WDIkqP4JbkE), Scott Meyers, code::dive 2014. The clearest talk on this topic.
- [Data-oriented design and C++](https://www.youtube.com/watch?v=rX0ItVEVjHc), Mike Acton, CppCon 2014. Designing around the data, from game development.
- [Efficiency with algorithms, performance with data structures](https://www.youtube.com/watch?v=fHNmRkzxHWs), Chandler Carruth, CppCon 2014. Why layout beats cleverness.
- [What every programmer should know about memory](https://www.akkadia.org/drepper/cpumemory.pdf), Ulrich Drepper. Long and old, still worth it.

## Sources

Checked December 2026.

- [Drepper, memory part 2: CPU caches (LWN)](https://lwn.net/Articles/252125/) (line size, associativity, Pentium M cycle counts)
- [Latency comparison numbers, credited to Jeff Dean and Peter Norvig](https://gist.github.com/jboner/2841832)
- [Linux kernel: NUMA memory policy](https://www.kernel.org/doc/html/latest/admin-guide/mm/numa_memory_policy.html)
- [Linux kernel: what is NUMA](https://www.kernel.org/doc/html/v4.18/vm/numa.html)

_Last reviewed: 2026-12_
