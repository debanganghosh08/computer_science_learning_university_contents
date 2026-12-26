# Performance engineering

> Making a system fast enough, by measuring where time goes instead of guessing.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [System design](system_design.md), [The memory hierarchy](../01_history_and_hardware/memory_hierarchy.md) | [SWE305](../../03_majors/software_engineering/year_3/SWE305_concurrency_and_performance_engineering/README.md), [OPS404](../../03_majors/devops_sre_platform_engineering/year_4/OPS404_performance_and_capacity_engineering/README.md) |

## What it is and why it exists

A report page takes eight seconds. One developer is sure the database is slow. Another blames string formatting. A third suggests rewriting it in a faster language. All three are guesses, and a week can go into any of them.

**Performance engineering** replaces the guess with a loop: set a target, measure, find the largest cost, change one thing, measure again.

Two words are easy to mix up. **Latency** is how long one operation takes. **Throughput** is how many operations finish per second. A change can improve one and hurt the other: grouping writes into batches often raises throughput and makes each write wait longer.

"Fast" means nothing without a target. "99% of searches answer within 300 ms at 500 requests per second" can be tested, and it also tells you when to stop.

## How it works

```mermaid
flowchart TD
    T["Set a target: which operation, which percentile, what load"] --> M["Measure under that load"]
    M --> Q{"Target met?"}
    Q -->|"Yes"| S["Stop. Add a check so it stays met"]
    Q -->|"No"| P["Profile: where does the time go?"]
    P --> H["Change the largest cost, one change at a time"]
    H --> M
```

### Where can time go?

A request is either **running** on a CPU or **waiting**: for a disk, a database, another service, a lock or a free worker. CPU profilers show the first. They say little about the second, so for slow requests that use little CPU, look at traces and query logs.

A **profiler** records where a program spends its effort. An **instrumenting** profiler, such as Python's `cProfile`, records every function call. It is exact about counts and slows the program. A **sampling** profiler looks at the call stack many times a second, costs very little and can often watch a live service. Python 3.15 added one, `profiling.sampling`.

A **flame graph**, devised by Brendan Gregg, draws those samples. Each box is a function, the box below it is its caller, and the **width** is the share of samples that include it. The left-to-right order is not time; it is alphabetical. Look for wide boxes, especially wide tops.

### Averages hide the pain

A **percentile** says what share of requests were at least this fast. p99 = 800 ms means 99 in 100 finished within 800 ms. The maximum matters too: Gil Tene's advice is that hiding it hides the worst thing that happened. Percentiles from different servers cannot be averaged. Merge the raw data or histograms instead.

### Queues, and why systems fall over

**Little's law** says that in a stable system, the average number of items inside equals the arrival rate times the average time each one spends there: L = λW. At 200 requests per second and 0.25 s each, 50 requests are in flight on average. If your pool holds 20 connections and each request holds one for its whole life, the pool cannot keep up.

As a resource gets close to fully busy, waiting time climbs steeply, because new arrivals find a queue. This is why a server that is fine at 60% can collapse at 95%.

The **Universal Scalability Law**, from Neil Gunther, describes what happens when you add servers or threads. Two costs spoil perfect scaling: **contention** (waiting your turn for something shared) and **coherency** (the work of keeping everyone's view consistent). The second grows with the square of the number of workers, so throughput can go *down* when you add more.

## Worked example

**A profiler finds the real cost.** The guess was string formatting. The report totals each customer's orders.

```python
import cProfile
import pstats

orders = [{"customer": f"c{i % 400:03}", "rupees": 100 + i % 7} for i in range(2000)]

def format_line(name, total):                   # "string formatting is slow", says a guess
    return f"{name}: Rs {total:,}"

def same_customer(order, name):
    return order["customer"] == name

def total_for(name):
    return sum(o["rupees"] for o in orders if same_customer(o, name))

def report_before():
    names = sorted({o["customer"] for o in orders})
    return [format_line(n, total_for(n)) for n in names]

def add(totals, order):
    totals[order["customer"]] = totals.get(order["customer"], 0) + order["rupees"]

def report_after():
    totals = {}
    for o in orders:                            # one pass instead of one pass per customer
        add(totals, o)
    return [format_line(n, totals[n]) for n in sorted(totals)]

def calls(function):
    profiler = cProfile.Profile()
    result = profiler.runcall(function)
    ours = {"format_line", "same_customer", "total_for", "add"}
    stats = pstats.Stats(profiler).stats        # (file, line, name) -> (calls, total calls, ...)
    counts = {key[2]: value[1] for key, value in stats.items() if key[2] in ours}
    for name, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
        print(f"  {name:<14}{count:>9,} calls")
    return result

print("before:")
a = calls(report_before)
print("after:")
b = calls(report_after)
print("same report:", a == b)
```

Output:

```text
before:
  same_customer   800,000 calls
  format_line         400 calls
  total_for           400 calls
after:
  add               2,000 calls
  format_line         400 calls
same report: True
```

The work fell from 800,000 comparisons to 2,000 additions. Formatting ran 400 times both before and after, so it was never the problem. The sample prints counts, which are the same everywhere. On your machine, time both versions with `timeit` to see what the change is worth.

**What the average hides.** Here about 2 in 100 backend calls take a slow path.

```python
import random
from statistics import mean, quantiles

rng = random.Random(1)
# example latencies in ms: most requests are quick, about 2 in 100 hit a slow path
samples = [rng.uniform(20, 40) if rng.random() > 0.02 else rng.uniform(800, 1200) for _ in range(100_000)]

cuts = quantiles(samples, n=100)              # 99 cut points: cuts[49] is p50
print(f"mean {mean(samples):.0f} ms")
for label, value in (("p50", cuts[49]), ("p95", cuts[94]), ("p99", cuts[98]), ("max", max(samples))):
    print(f"{label}  {value:.0f} ms")

slow = sum(s > 500 for s in samples) / len(samples)
print(f"\nshare of backend calls over 500 ms: {slow:.1%}")
for backends in (1, 10, 50, 100):
    print(f"page needs {backends:>3} calls -> {1 - (1 - slow) ** backends:.0%} of pages are slow")
```

Output:

```text
mean 49 ms
p50  30 ms
p95  39 ms
p99  989 ms
max  1200 ms

share of backend calls over 500 ms: 2.0%
page needs   1 calls -> 2% of pages are slow
page needs  10 calls -> 18% of pages are slow
page needs  50 calls -> 63% of pages are slow
page needs 100 calls -> 86% of pages are slow
```

The mean, 49 ms, describes almost no request. And a rare slow call becomes common when one page needs many calls. Dean and Barroso called this problem *The Tail at Scale*.

**Adding servers can make it worse.** The coefficients below are examples; in practice you fit them to load test results.

```python
def throughput(n, one=1000, contention=0.05, coherency=0.001):   # example coefficients
    return one * n / (1 + contention * (n - 1) + coherency * n * (n - 1))

print("servers  requests/s  perfect scaling")
for n in (1, 2, 4, 8, 16, 32, 64):
    print(f"{n:>7}  {throughput(n):>10,.0f}  {1000 * n:>15,}")

best = max(range(1, 200), key=throughput)
print(f"peak at {best} servers: {throughput(best):,.0f} requests/s")
```

Output:

```text
servers  requests/s  perfect scaling
      1       1,000            1,000
      2       1,901            2,000
      4       3,442            4,000
      8       5,690            8,000
     16       8,040           16,000
     32       9,034           32,000
     64       7,822           64,000
peak at 31 servers: 9,038 requests/s
```

## Where it is used

- **Web services.** Latency targets per endpoint, checked in dashboards and release gates.
- **Capacity planning.** Deciding how many servers a sale or exam-result day needs, before it arrives.
- **Databases.** Reading query plans is profiling for SQL.
- **Frontends.** Page loading and responsiveness have their own measures: see [Browsers and frontend performance](browser_and_frontend.md).
- **Cost.** A service that needs half the CPU for the same work has a smaller bill.

## Choices and trade-offs

| Fix | Helps when | Costs you |
|---|---|---|
| Better algorithm or data structure | Work grows faster than the data | A code change, sometimes harder to read |
| [Caching](caching.md) | The same answer is asked for often | Stale data and invalidation |
| Batching | Each operation has a large fixed cost | Extra waiting per item |
| Concurrency | The program mostly waits | Harder bugs, pressure on whatever it waits for |
| More servers | Work is independent | Money, and limits from shared parts |
| Faster language for one part | CPU time is real and concentrated | Two languages to build and debug |

Kinds of load test answer different questions:

| Test | Question |
|---|---|
| **Load** | Do we meet the target at expected traffic? |
| **Stress** | Where does it break, and how? |
| **Spike** | What happens when traffic jumps suddenly? |
| **Soak** | Does it degrade over hours, for example from a memory leak? |

## Common mistakes

1. **Optimising before measuring.** The slow part is rarely where intuition says.
2. **A load test that waits politely.** If each simulated user waits for a reply before sending the next request, a slow server receives less load, and the worst moments go mostly unrecorded. This is called **coordinated omission**. The k6 documentation describes it and offers a fixed-arrival-rate mode that keeps sending.
3. **Testing with toy data.** A query over 100 rows says nothing about 10 million.
4. **One run, one number.** Results vary. Repeat, report the spread, and discard warm-up if it does not reflect real use.
5. **Micro-benchmarks that measure nothing.** A compiler may remove work whose result is unused, or the whole input may sit in cache.
6. **Testing on a laptop, concluding about production.** Different CPU, network and data.

## What strong engineers know

- **The largest cost sets the ceiling.** If a step takes 5% of the time, removing it entirely gains at most 5%. Check that share before starting work.
- **Measurement itself can mislead.** Emery Berger has shown that changes with no logical effect, such as how code is laid out in memory, can move timings as much as a real optimisation. Small wins need many runs, ideally with randomised conditions.
- **Leave headroom on purpose.** A system run near full capacity has no room for a spike or a lost server, and its queues grow long. Spare capacity is part of the design.
- **Reject work early when overloaded.** An unlimited queue only turns overload into timeouts after the work is wasted. Bounded queues, timeouts and load shedding keep the requests you accept fast.
- **Performance is lost in small steps.** No single change looks guilty. A benchmark or a size budget in continuous integration catches the slide.

## Practice

1. **Profile something real (1 hour).** Run `cProfile` on a script of yours and predict the top three functions first. *Done when* you can explain every place your prediction was wrong.
2. **Break the report further (30 min).** Change the data to 4,000 orders and 800 customers. *Done when* you have predicted both call counts before running and can say why one quadruples.
3. **Load test a local app (2 hours).** Serve one endpoint that sleeps 50 ms with only 5 workers, then send 50, 90 and 120 requests per second at a fixed rate. *Done when* you can explain the three latency curves with Little's law.

## Check yourself

<details><summary>1. CPU use is 8% but requests take 3 seconds. Do you open a CPU profiler?</summary>

Not first. The request is mostly waiting. Look at traces, slow query logs, pool sizes, locks and calls to other services.
</details>

<details><summary>2. In a flame graph, one box is very wide but has wide children covering it. Is it the problem?</summary>

The time is in what it calls. Follow the children up to the wide top edges, which are the functions actually on the CPU. It may still be at fault if it calls them far too often.
</details>

<details><summary>3. 100 requests per second arrive and each takes 0.4 s. How many are in flight on average?</summary>

40, by Little's law. If the server can only work on 30 at once, the queue will keep growing.
</details>

<details><summary>4. You doubled the servers and throughput rose by 10%. What would you check?</summary>

What they share: the database, a lock, a single queue partition or a cache. Contention or coherency costs dominate, and more servers will not help until that changes.
</details>

<details><summary>5. Why can a closed load test report a good p99 for a server that froze for five seconds?</summary>

The simulated users stopped sending while they waited, so only a few requests saw the freeze. Real users would have kept arriving.
</details>

## Watch and read

- [How NOT to Measure Latency](https://www.youtube.com/watch?v=lJ8ydIuPFeU), Gil Tene, Strange Loop. Percentiles, maximums and coordinated omission.
- [Performance Matters](https://www.youtube.com/watch?v=r-TLSBdHe1A), Emery Berger, Strange Loop. Why measuring is harder than it looks.
- [Efficiency with Algorithms, Performance with Data Structures](https://www.youtube.com/watch?v=fHNmRkzxHWs), Chandler Carruth, CppCon 2014. Why memory layout decides speed.
- [Flame Graphs](https://www.brendangregg.com/flamegraphs.html), Brendan Gregg. How to make and read them.

## Sources

Checked December 2026.

- [Brendan Gregg, Flame Graphs](https://www.brendangregg.com/flamegraphs.html)
- [Python documentation: profiling.sampling](https://docs.python.org/3/library/profiling.sampling.html)
- [Neil Gunther, Universal Scalability Law](http://www.perfdynamics.com/Manifesto/USLscalability.html)
- [John D. C. Little, Little's Law as Viewed on Its 50th Anniversary](https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf)
- [Dean and Barroso, The Tail at Scale](https://research.google/pubs/the-tail-at-scale/)
- [Grafana k6: open and closed models](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/)

_Last reviewed: 2026-12_
