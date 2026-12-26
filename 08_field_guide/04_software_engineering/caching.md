# Caching

> Keep a copy of an answer close to where it is needed, so you do not work it out again. The hard part is knowing when the copy is wrong.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 25 minutes | [The memory hierarchy](../01_history_and_hardware/memory_hierarchy.md), [Backend services](backend_services.md) | [BE402](../../03_majors/backend_engineering/year_4/BE402_scalability_and_performance_caching_sharding/README.md) |

## What it is and why it exists

A product page needs the same price, photo and description for thousands of visitors. Asking the database each time wastes work and time. So you keep the answer in fast storage and reuse it. That storage is a **cache**.

- A **hit** means the answer was in the cache.
- A **miss** means it was not, so you go to the **source** (the database or another service) and usually save the result.
- The **hit rate** is the share of requests that are hits.

Caching works because requests are uneven. A few items are popular, and something used a moment ago is likely to be used again. The same idea appears in the processor, the operating system, the browser and your application.

The price is that there are now two copies of the truth. When the source changes, the copy is old until something removes or refreshes it.

## How it works

### Where caches live

```mermaid
flowchart LR
    B["Browser cache"] --> C["CDN, near the user"]
    C --> P["Reverse proxy"]
    P --> A["Cache inside the application process"]
    A --> R["Shared cache server, such as Redis or Memcached"]
    R --> D["Database, which also caches pages in memory"]
```

The closer to the user, the faster the answer and the harder it is to remove. You can clear your own Redis in a moment. You cannot reach into a browser that was told to keep a file for a year.

For HTTP, the `Cache-Control` header gives the instructions. `max-age` says how long a response stays fresh. `private` means only the user's own browser may store it, not a shared cache. `no-store` means do not keep it. `no-cache` is the confusing one: the copy may be stored, but it must be checked with the server before use.

### Reading and writing

**Cache-aside** is the usual starting point. The application looks in the cache first. On a miss it reads the database, puts the result in the cache and returns it. On a write, it updates the database and then **deletes** the cached entry instead of updating it. The next reader fills it again.

**Write-through** sends each write to the cache and the database together. Reads just after a write find fresh data, but writes are slower and you may cache things that nobody reads.

Two more patterns, read-through and write-behind, are compared with these in this repository's [Building blocks](../../06_career_and_market_readiness/03_system_design/building_blocks.md).

### Expiry and eviction

A **TTL** (time to live) removes an entry after a set time. It is your safety net: even if you forget to invalidate something, it cannot stay wrong for ever.

**Eviction** is different. It happens when the cache is full and something must go.

- **LRU** (least recently used) drops what has been untouched longest.
- **LFU** (least frequently used) drops what is used least often.
- Real systems approximate. Redis checks a small random sample of keys rather than keeping a perfect order, and offers both kinds.

### The hit rate arithmetic

Average time = cache time + (miss rate × source time). With a 1 ms cache and a 20 ms database (example numbers), a 90% hit rate gives 3 ms on average and a 99% hit rate gives 1.2 ms.

The load on the database depends on the **miss** rate. Going from 90% to 99% hits means ten times less load. Going from 99% down to 98% doubles it.

## Worked example

An LRU cache built from an ordered dictionary, tried on traffic where a few products get most views. For a version with a class design and interview extensions, see [LRU cache](../../06_career_and_market_readiness/03_system_design/lld/02_lru_cache.md).

```python
import random
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity, self.items = capacity, OrderedDict()

    def get(self, key):
        if key not in self.items:
            return None
        self.items.move_to_end(key)              # it is now the most recently used
        return self.items[key]

    def put(self, key, value):
        self.items[key] = value
        self.items.move_to_end(key)
        if len(self.items) > self.capacity:
            self.items.popitem(last=False)       # drop the least recently used

def hit_rate(capacity, keys):
    cache, hits = LRUCache(capacity), 0
    for key in keys:
        if cache.get(key) is None:
            cache.put(key, "value")              # miss: load from the source
        else:
            hits += 1
    return hits / len(keys)

rng = random.Random(3)
products = range(1, 10_001)
weights = [1 / rank for rank in products]        # a few products get most of the views
views = rng.choices(products, weights=weights, k=100_000)

for capacity in (100, 1_000, 5_000):
    rate = hit_rate(capacity, views)
    latency = 1 + (1 - rate) * 20                # example: 1 ms cache, 20 ms database
    print(f"capacity {capacity:>5}: hit rate {rate:.0%}, average {latency:.1f} ms")

scan = list(range(20_000, 30_000))               # a nightly job reads 10,000 other items once
warm, cache = views[:50_000], LRUCache(1_000)
for key in warm:
    cache.put(key, "value")
popular = [k for k in range(1, 101)]
print("popular items cached before the scan:", sum(k in cache.items for k in popular))
for key in scan:
    cache.put(key, "value")
print("popular items cached after the scan: ", sum(k in cache.items for k in popular))
```

Output:

```text
capacity   100: hit rate 39%, average 13.2 ms
capacity  1000: hit rate 67%, average 7.5 ms
capacity  5000: hit rate 88%, average 3.5 ms
popular items cached before the scan: 98
popular items cached after the scan:  0
```

Two lessons. A cache holding 1% of the items already serves 39% of requests, but each further step costs much more memory. And plain LRU has a weak spot: one large scan pushes out everything useful. Policies such as LFU, and the adaptive ARC algorithm, exist partly to resist this.

### The stampede

A popular entry expires. A thousand requests miss at the same moment, and all of them run the same slow query. The database that was comfortable a second ago is now overloaded. This is a **cache stampede**.

The fix is to let one caller load while the others wait. The sample holds all callers inside the query at once, to force the worst case.

```python
import threading

CALLERS = 20
database_reads = 0
count_lock = threading.Lock()

def slow_query(wait_for=None):
    global database_reads
    with count_lock:
        database_reads += 1
    if wait_for:
        wait_for.wait()                  # hold every caller inside the query at once
    return "report"

def run(get):
    global database_reads
    database_reads = 0
    threads = [threading.Thread(target=get) for _ in range(CALLERS)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return database_reads

# without a guard: everyone misses, everyone queries
cache, everyone = {}, threading.Barrier(CALLERS)

def unguarded():
    if "report" not in cache:
        cache["report"] = slow_query(wait_for=everyone)

# with a guard: one caller loads, the others wait and then read the cache
guarded_cache, loading = {}, threading.Lock()

def guarded():
    if "report" not in guarded_cache:
        with loading:
            if "report" not in guarded_cache:        # check again after getting the lock
                guarded_cache["report"] = slow_query()

print("database reads without a guard:", run(unguarded))
print("database reads with a guard:   ", run(guarded))
```

Output:

```text
database reads without a guard: 20
database reads with a guard:    1
```

This lock works inside one process. With many servers you still get one query per server, which is often acceptable. Other tools are:

- Serve the old value while one worker refreshes it. HTTP has `stale-while-revalidate` for this.
- Add a random amount to each TTL, so entries created together do not expire together.
- Refresh popular keys a little early, at random, so that one request renews the entry before everyone needs it.

### The race that keeps old data

Deleting on write is not enough by itself. A slow reader can put the old value back.

```mermaid
sequenceDiagram
    participant R as Reader
    participant C as Cache
    participant D as Database
    participant W as Writer
    R->>C: get price
    C-->>R: miss
    R->>D: read price
    D-->>R: 100
    W->>D: set price to 120
    W->>C: delete price
    R->>C: put price 100
    Note over C: The old price now stays until the TTL ends
```

A TTL limits the damage. Stronger fixes give each reader a token that the delete cancels (Facebook's memcache paper calls these **leases**), or store a version number and refuse to overwrite a newer one with an older one.

## Where it is used

- **Websites and apps.** A CDN serves images, scripts and video from places near users.
- **Social networks.** Facebook's 2013 paper describes memcache used as a very large cache in front of its databases.
- **Databases.** They keep recently used disk pages in memory, which is why a second run of a query is often faster.
- **Language model services.** The work done on a repeated beginning of a prompt can be kept and reused, which is called prompt caching.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| In-process cache | Fastest, no network | Each server has its own copy, so they can disagree |
| Shared cache server | One view, survives application restarts | A network call and another service to run |
| Long TTL | High hit rate, little database load | Data stays old for longer |
| Short TTL | Fresher data | More misses |
| Delete on write | Changes appear quickly | Every write path must remember to do it |
| Invalidate from the database's change log | No write path can be missed | More moving parts and a short delay |

Do not cache when a stale value causes a wrong action, such as deciding whether a wallet has enough money or a seat is still free. Show a cached count if you like, but make the decision from the source.

## Common mistakes

1. **Caching before measuring.** A missing database index is often the real problem. Fix that first, then see what is still slow.
2. **Keys that leave out something.** If the answer depends on the user, language or permission, the key must include it. Otherwise one person sees another's data.
3. **No TTL.** One missed invalidation then lives until someone restarts the cache.
4. **Forgetting "not found".** Requests for things that do not exist miss every time and reach the database. Cache the absence for a short time.
5. **Depending on the cache to survive.** If the database cannot take the load without it, the cache is no longer optional, and restarting it empty causes an outage.
6. **Caching errors.** A temporary failure saved for an hour becomes an hour-long failure.

## What strong engineers know

- **A cache hides your real capacity.** A system can run for years on a 98% hit rate and nobody knows what happens at 50%. Test with a cold cache, and warm new cache nodes before giving them full traffic.
- **Invalidation is a distributed systems problem.** Messages are delayed, lost or reordered. Design for "this copy may be wrong for up to N seconds" and get the product owner to agree on N.
- **The hit rate is an average that can lie.** 99% overall can hide one expensive query that misses every time. Measure hits by key type, and look at the time spent on misses.
- **Hot keys beat clever sharding.** Spreading keys across servers does not help when one key gets most of the traffic. Keep a tiny local copy of it, or copy it to several servers.
- **Never changing is easier than invalidating.** Put a version or content hash in the name, such as `app.3f9a1c.js`, cache it for a year and publish a new name when it changes.

## Practice

1. **Add a TTL (45 min).** Extend `LRUCache` so entries expire, with the clock passed in as a function. *Done when* a test shows an expired entry is a miss, without any sleeping.
2. **Build LFU (2 hours).** Write an LFU cache and run it on the same views and scan. *Done when* you can compare the two and explain where LFU does worse.
3. **Read the headers (30 min).** Open a large website with the browser's network tab and study `Cache-Control` on five requests. *Done when* you can explain why each value fits that kind of file.

## Check yourself

<details><summary>1. A hit rate drops from 99% to 90%. What happens to database load?</summary>

It grows about ten times, because misses grow from 1% to 10% of requests.
</details>

<details><summary>2. Why delete the cached entry on a write instead of updating it?</summary>

Two writers can update the database in one order and the cache in the other, leaving the older value cached. Deleting lets the next read fetch the current value. A slow reader can still race, so keep a TTL.
</details>

<details><summary>3. What is the difference between expiry and eviction?</summary>

Expiry removes an entry because its time is over. Eviction removes one because space is needed, even if it was still fresh.
</details>

<details><summary>4. Ten thousand keys are loaded at start-up with a TTL of one hour. What happens an hour later?</summary>

They all expire together and the database gets a burst. Add a random amount to each TTL.
</details>

<details><summary>5. A response contains a user's bank balance. Which Cache-Control value would you consider?</summary>

`no-store`, so that no cache keeps it. `private` alone would still allow the browser to save it.
</details>

## Watch and read

- [Bryan Cantrill on ARC](https://www.youtube.com/watch?v=F8sZRBdmqc0), Papers We Love. A replacement policy that adapts between recency and frequency.
- [How is this Website so fast!?](https://www.youtube.com/watch?v=-Ln-8QM8KhQ), Wes Bos. Server rendering, prefetching and caching on a real site.
- [Redis: key eviction](https://redis.io/docs/latest/develop/reference/eviction/). How a real cache approximates LRU and LFU.
- [Scaling Memcache at Facebook](https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/nishtala). Leases, stampedes and invalidation at large scale.

## Sources

Checked December 2026.

- [RFC 9111, HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html) (`Cache-Control` directives)
- [RFC 5861, stale-while-revalidate](https://www.rfc-editor.org/rfc/rfc5861.html)
- [Redis documentation: Key eviction](https://redis.io/docs/latest/develop/reference/eviction/) (approximated LRU and LFU)
- [Nishtala and others, Scaling Memcache at Facebook, NSDI 2013](https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/nishtala) (leases)
- [Vattani, Chierichetti, Lowenstein, Optimal Probabilistic Cache Stampede Prevention, PVLDB 2015](https://dblp1.uni-trier.de/rec/journals/pvldb/VattaniCL15.html) (random early refresh)
- [Bryan Cantrill on ARC, Papers We Love](https://www.youtube.com/watch?v=F8sZRBdmqc0)

_Last reviewed: 2026-12_
