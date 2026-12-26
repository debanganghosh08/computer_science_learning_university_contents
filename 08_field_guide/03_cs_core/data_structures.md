# Data structures and when to use each

> Ways of arranging data in memory so that the questions you ask often are cheap to answer.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 30 minutes | [Complexity](complexity.md) | [FND112](../../01_year_1_foundations/semester_2/FND112_data_structures_and_algorithms_i/README.md), [CS201](../../02_year_2_core_computer_science/semester_3/CS201_algorithms_and_complexity/README.md) |

## What it is and why it exists

A phone book sorted by name answers "what is Asha's number?" quickly and "whose number is this?" very slowly. The data is the same. The arrangement decides which questions are cheap.

A **data structure** is an arrangement of data plus the operations on it. Each one is a bargain: it makes some operations fast by making others slower or by using more memory. No structure wins at everything, so choosing means asking what your program does most often.

Three questions settle most choices:

1. How do you find things: by position, by exact key, by order or range, or by priority?
2. How often do you read compared with write?
3. How much data is there, and does it fit in memory?

## How it works

```mermaid
flowchart TD
    Q["What do you ask most often?"] --> A["Item number i"]
    Q --> B["Is this exact key here?"]
    Q --> C["Keys in order or in a range"]
    Q --> D["The smallest or largest next"]
    A --> A1["Array"]
    B --> B1["Hash table (or Bloom filter if 'maybe' is enough)"]
    C --> C1["Balanced tree, B-tree or skip list"]
    D --> D1["Heap"]
```

**Array.** Items sit side by side in memory, so item `i` is found by arithmetic. Inserting in the middle shifts everything after it. A **dynamic array** (Python `list`) grows by moving to a bigger block now and then. Arrays are usually the fastest to scan because the processor's cache loves neighbours.

**Linked list.** Each node points to the next. Inserting or removing at a node you already hold is instant. Finding the node is a walk, and every hop may miss the cache. Use it rarely, as a part of something else: queues, caches that move items to the front.

**Hash table.** A **hash function** turns a key into a number, and the number picks a **bucket**. Two keys in one bucket is a **collision**. The table either keeps a small list per bucket (**chaining**) or tries another slot (**open addressing**). When it gets too full it grows and re-places every key. Lookups are `O(1)` on average and `O(n)` in the worst case. Order by key is not available.

**Balanced tree.** In a **binary search tree**, smaller keys go left and larger go right. Height decides cost, so balanced versions (red-black, AVL) rearrange themselves to keep the height `O(log n)`. They give ordered iteration, "next larger" and range queries.

**Heap.** A tree where each parent is no larger than its children, stored flat in an array. The smallest item is always at the root. It is the usual way to build a **priority queue**. Python's `heapq` is a min-heap, and version 3.14 added max-heap functions.

**Trie.** A tree where each edge is a letter, so a word is a path from the root. Lookup costs the length of the word, however many words are stored. Good for prefixes: autocomplete and IP routing.

**Graph.** Nodes joined by edges: roads, friendships, dependencies. An **adjacency list** (the neighbours of each node) suits sparse graphs. An **adjacency matrix** suits dense ones and answers "are A and B joined?" at once.

**Union-find** (disjoint set). Keeps track of which items are in the same group, with two operations: merge two groups, and find a group's representative.

**Bloom filter.** A bit array with several hash functions. It answers "definitely not here" or "probably here". It never misses something you added, and uses a few bits per item however long the items are. The basic version cannot delete.

**Skip list.** A sorted linked list with extra express lanes chosen at random. Search and update are `O(log n)` on average, and it is simpler to build than a balanced tree. Redis describes its sorted sets as a skip list combined with a hash table.

**B-tree.** A balanced tree with many keys per node, sized to a disk page. Fewer levels mean fewer reads from storage. SQLite stores both tables and indexes as variants of B-trees.

```mermaid
flowchart TD
    R["root page: keys 100 and 200"] --> L["leaf: 12, 47, 93"]
    R --> M["leaf: 100, 151, 188"]
    R --> N["leaf: 200, 263, 310"]
```

**The cost table.** Average cases, with `n` items. `k` is the length of a key.

| Structure | By position | By key | Insert | Delete | In key order |
|---|---|---|---|---|---|
| Dynamic array | `O(1)` | `O(n)` | `O(1)` amortised at end, `O(n)` elsewhere | `O(n)`, `O(1)` at end | Only if kept sorted |
| Linked list | `O(n)` | `O(n)` | `O(1)` at a held node | `O(1)` with a held node (doubly linked) | Only if kept sorted |
| Hash table | None | `O(1)` | `O(1)` | `O(1)` | No |
| Balanced tree or B-tree | `O(log n)` with counts | `O(log n)` | `O(log n)` | `O(log n)` | Yes |
| Skip list | `O(log n)` with counts | `O(log n)` | `O(log n)` | `O(log n)` | Yes |
| Heap | Root only | `O(n)` | `O(log n)` | `O(log n)` for the root | No |
| Trie | None | `O(k)` | `O(k)` | `O(k)` | Yes |

## Worked example

**A hash table with chaining.** Watch the collisions and the resizes. It uses SHA-256 so that every run places keys the same way.

```python
import hashlib

def stable_hash(key):                    # same answer in every run, unlike hash() on strings
    return int.from_bytes(hashlib.sha256(key.encode()).digest()[:4], "big")

class HashTable:
    def __init__(self):
        self.buckets, self.size = [[] for _ in range(8)], 0

    def put(self, key, value):
        chain = self.buckets[stable_hash(key) % len(self.buckets)]
        for pair in chain:
            if pair[0] == key:
                pair[1] = value
                return
        chain.append([key, value])
        self.size += 1
        if self.size > 0.75 * len(self.buckets):      # too full: double and re-place everything
            old = [pair for c in self.buckets for pair in c]
            self.buckets = [[] for _ in range(2 * len(self.buckets))]
            for k, v in old:
                self.buckets[stable_hash(k) % len(self.buckets)].append([k, v])

    def get(self, key):
        for k, v in self.buckets[stable_hash(key) % len(self.buckets)]:
            if k == key:
                return v
        raise KeyError(key)

    def stats(self):
        lengths = [len(c) for c in self.buckets]
        return (f"{self.size:4d} keys, {len(lengths):4d} buckets, "
                f"{sum(n > 1 for n in lengths):3d} buckets with a collision, longest chain {max(lengths)}")

table = HashTable()
for i in range(1, 1001):
    table.put(f"user{i}", i)
    if i in (6, 7, 100, 1000):
        print(table.stats())
print("user42 ->", table.get("user42"))
```

Output:

```text
   6 keys,    8 buckets,   2 buckets with a collision, longest chain 2
   7 keys,   16 buckets,   0 buckets with a collision, longest chain 1
 100 keys,  256 buckets,  14 buckets with a collision, longest chain 3
1000 keys, 2048 buckets, 174 buckets with a collision, longest chain 5
user42 -> 42
```

Collisions never vanish, but the chains stay short because the table grows.

**Union-find.** Two small tricks change the cost completely.

```python
import random

def run(pairs, n, smart):
    parent, size, hops = list(range(n)), [1] * n, 0

    def find(x):
        nonlocal hops
        while parent[x] != x:
            hops += 1
            if smart:
                parent[x] = parent[parent[x]]      # path halving: shorten the path as we walk
            x = parent[x]
        return x

    groups = n
    for a, b in pairs:
        ra, rb = find(a), find(b)
        if ra == rb:
            continue
        if smart and size[ra] < size[rb]:          # hang the small tree under the big one
            ra, rb = rb, ra
        parent[rb] = ra
        size[ra] += size[rb]
        groups -= 1
    return groups, hops

rng = random.Random(8)
n = 3000
pairs = [(rng.randrange(n), rng.randrange(n)) for _ in range(3000)]   # "a and b are connected"
for name, smart in (("naive", False), ("with both tricks", True)):
    groups, hops = run(pairs, n, smart)
    print(f"{name:17s} groups = {groups}, pointer hops = {hops}")

chain = [(i + 1, 0) for i in range(n - 1)]         # worst case: each union walks up from node 0
for name, smart in (("naive", False), ("with both tricks", True)):
    print(f"chain, {name:17s} pointer hops = {run(chain, n, smart)[1]}")
```

Output:

```text
naive             groups = 472, pointer hops = 217396
with both tricks  groups = 472, pointer hops = 3094
chain, naive             pointer hops = 4495501
chain, with both tricks  pointer hops = 2998
```

**Bloom filter: trading certainty for space.**

```python
import hashlib
from math import exp

class Bloom:
    def __init__(self, bits, hashes):
        self.m, self.k, self.bits = bits, hashes, bytearray(bits)   # one byte per bit, for clarity

    def positions(self, item):
        digest = hashlib.sha256(item.encode()).digest()
        a, b = int.from_bytes(digest[:8], "big"), int.from_bytes(digest[8:16], "big")
        return [(a + i * b) % self.m for i in range(self.k)]

    def add(self, item):
        for p in self.positions(item):
            self.bits[p] = 1

    def __contains__(self, item):
        return all(self.bits[p] for p in self.positions(item))

n = 10_000
print("bits per item  hashes  false positives  formula  missed")
for per_item, k in ((4, 3), (10, 7), (16, 11)):
    bloom = Bloom(per_item * n, k)
    for i in range(n):
        bloom.add(f"url-{i}")
    missed = sum(f"url-{i}" not in bloom for i in range(n))
    wrong = sum(f"other-{i}" in bloom for i in range(100_000)) / 100_000
    print(f"{per_item:13d} {k:7d} {wrong:16.2%} {(1 - exp(-k / per_item)) ** k:8.2%} {missed:7d}")
```

Output:

```text
bits per item  hashes  false positives  formula  missed
            4       3           14.49%   14.69%       0
           10       7            0.82%    0.82%       0
           16      11            0.06%    0.05%       0
```

About 10 bits per item gives under 1% false positives. The formula `(1 - e^(-kn/m))^k` uses `m` bits, `n` items and `k` hashes.

**A trie for autocomplete.**

```python
def insert(root, word):
    node = root
    for letter in word:
        node = node.setdefault(letter, {})
    node["$"] = True                      # marks the end of a word

def complete(root, prefix):
    node = root
    for letter in prefix:
        if letter not in node:
            return []
        node = node[letter]
    found, stack = [], [(node, prefix)]
    while stack:
        node, word = stack.pop()
        for letter, child in node.items():
            if letter == "$":
                found.append(word)
            else:
                stack.append((child, word + letter))
    return sorted(found)

trie = {}
for w in "car card care cart cat dog do".split():
    insert(trie, w)
print(complete(trie, "car"))
print(complete(trie, "do"))
```

Output:

```text
['car', 'card', 'care', 'cart']
['do', 'dog']
```

## Where it is used

- **Databases.** B-trees for indexes; many storage engines also use Bloom filters to skip files that cannot hold a key. See [storage engines](transactions_and_storage_engines.md).
- **Language runtimes.** Objects, namespaces and sets are hash tables.
- **Schedulers and timers.** A heap gives the next thing due.
- **Networks.** Routers use tries to find the longest matching address prefix.
- **Build tools and package managers.** Dependency graphs, sorted topologically.
- **Caches.** A hash table plus a linked list gives least recently used eviction. See [caching](../04_software_engineering/caching.md).

## Choices and trade-offs

| You could use | Or | Choose the first when |
|---|---|---|
| Array | Linked list | Almost always: scanning neighbours is fast |
| Hash table | Balanced tree | You never need order or ranges |
| Heap | Sorted array | Items keep arriving and you only need the next one |
| B-tree | Log-structured merge tree | Reads and in-place updates matter more than write throughput |
| Set | Bloom filter | You can afford the memory and need an exact answer |
| Adjacency list | Adjacency matrix | The graph is sparse |

## Common mistakes

1. **Searching a list in a loop.** Turn it into a set or dictionary first.
2. **Using a list as a queue.** `pop(0)` shifts every item. Use `collections.deque`.
3. **Trusting a heap to be sorted.** Only the root is guaranteed. Pop repeatedly to get order.
4. **Changing a key after storing it.** Its hash changes and the table cannot find it.
5. **Relying on the order of a set.** It is not part of the promise.
6. **Treating a Bloom filter "yes" as proof.** Always confirm with the real data.

## What strong engineers know

- **Memory layout often beats asymptotics.** An array scan of a few hundred items can be faster than a tree lookup, because the processor fetches neighbours together. Measure before you build something clever.
- **Combine structures.** A cache with eviction, a priority queue with updates and Redis sorted sets all pair two structures, one for each kind of question.
- **Hash tables have a bad worst case.** Someone who controls the keys can try to force collisions, called **hash flooding**. Python randomises string hashing per process by default as a defence. Do not switch it off on a server that accepts outside input.
- **Choose by the access pattern, then write it down.** "Mostly read, range queries by date" points to the structure and the database index at the same time.
- **Approximate structures buy huge savings.** Bloom filters answer membership and relatives such as HyperLogLog count distinct items in a small, fixed amount of memory. Use them when a small error is acceptable and say what the error is.

## Practice

1. **Delete from your hash table (45 min).** Add `remove` and shrink when nearly empty. *Done when* 10,000 random puts and removes match a Python `dict`.
2. **Least recently used cache (1 hour).** Build one with a dictionary and a doubly linked list. *Done when* `get` and `put` never loop over the items.
3. **Top 10 words (1 hour).** Count words in a large text and keep the ten most frequent with a heap of size 10. *Done when* it matches a full sort and you can say why it uses less memory.

## Check yourself

<details><summary>1. You need the 100 largest of a billion numbers that arrive one at a time. Which structure?</summary>

A min-heap of size 100. A new number replaces the root if it is larger. Memory stays at 100 items and each step costs `O(log 100)`.
</details>

<details><summary>2. Why do databases prefer B-trees to binary trees?</summary>

Reading a page costs about the same whether you use 16 bytes of it or all of it. Hundreds of keys per node make the tree shallow, so fewer pages are read.
</details>

<details><summary>3. A Bloom filter says "not present". Can it be wrong?</summary>

No, provided the item was never removed by clearing bits. All its bits would have been set when it was added. Only "present" can be wrong.
</details>

<details><summary>4. When does a hash table lookup cost O(n)?</summary>

When many keys land in one bucket, through a poor hash function or deliberately chosen keys.
</details>

<details><summary>5. Which structure answers "are these two computers on the same network segment?" as links are added?</summary>

Union-find. Merging and asking are both nearly constant time. It is not suited to removing links.
</details>

## Watch and read

- [Efficiency with Algorithms, Performance with Data Structures](https://www.youtube.com/watch?v=fHNmRkzxHWs), Chandler Carruth, CppCon 2014. Why memory layout matters so much.
- [Designing a fast, efficient, cache-friendly hash table](https://www.youtube.com/watch?v=ncHmEUmJZf4), Matt Kulukundis, CppCon 2017. How Google rebuilt its C++ hash table.
- [Python: time complexity of built-in types](https://docs.python.org/3/library/time-complexity.html). The costs you use every day.

## Sources

Checked December 2026.

- [Python documentation: time complexity of built-in types](https://docs.python.org/3/library/time-complexity.html) (list, dict and set costs)
- [Python documentation: heapq](https://docs.python.org/3/library/heapq.html) (min-heap and max-heap functions)
- [Python documentation: command line and environment](https://docs.python.org/3/using/cmdline.html) (hash randomisation and its purpose)
- [Burton Bloom, Space/time trade-offs in hash coding with allowable errors, 1970](https://doi.org/10.1145/362686.362692) (the original filter)
- [RocksDB wiki: Bloom filter](https://github.com/facebook/rocksdb/wiki/RocksDB-Bloom-Filter) (a filter in every sorted file)
- [SQLite: database file format](https://sqlite.org/fileformat.html) (B-trees for tables and indexes)
- [Redis: sorted sets](https://redis.io/glossary/redis-sorted-sets/) (hash table plus skip list)

_Last reviewed: 2026-12_
