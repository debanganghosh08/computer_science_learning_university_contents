# NoSQL, search, vector and time-series databases

> Other shapes for data, what each is good at, and how to choose without regretting it.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 30 minutes | [Relational databases](relational_databases.md), [Transactions and storage engines](transactions_and_storage_engines.md) | [BE303](../../03_majors/backend_engineering/year_3/BE303_data_modeling_and_storage_for_backends_postgres/README.md), [CLD305](../../03_majors/cloud_engineering/year_3/CLD305_cloud_storage_and_managed_databases/README.md) |

## What it is and why it exists

A relational database is a very good default. Around the late 2000s, large web companies hit limits with it: traffic too big for one machine, and data that did not fit neatly into rows. They built other stores. The loose label for them is **NoSQL**.

The label covers very different things. What they share is a trade: give up some general ability, such as joins or multi-row transactions, to get something else, such as easy spreading over many machines or a fast special kind of search.

So the useful question is not "SQL or NoSQL?" It is: **which questions will I ask of this data, and how often?**

## How it works

### Key-value

A giant dictionary: give a key, get a value. `session:8fa2` maps to a blob. There is nothing to plan, so it is fast and easy to spread across machines. You cannot ask "which sessions belong to users in Pune?" unless you built a key for that. Examples: Redis, Valkey, DynamoDB.

To spread keys over machines, the simple `hash(key) % N` moves most keys when `N` changes. **Consistent hashing** places nodes and keys on a ring, so adding a node moves only its share.

```python
import hashlib
from bisect import bisect

def point(text):
    return int.from_bytes(hashlib.sha256(text.encode()).digest()[:4], "big")

def ring(nodes, copies=100):
    return sorted((point(f"{n}#{i}"), n) for n in nodes for i in range(copies))

def owner(r, key):
    return r[bisect(r, (point(key),)) % len(r)][1]        # next node clockwise

keys = [f"user:{i}" for i in range(10_000)]
three, four = ring(["n1", "n2", "n3"]), ring(["n1", "n2", "n3", "n4"])

moved_ring = sum(owner(three, k) != owner(four, k) for k in keys)
moved_mod = sum(point(k) % 3 != point(k) % 4 for k in keys)
print(f"hash % N, 3 -> 4 nodes:     {moved_mod / len(keys):.0%} of keys move")
print(f"consistent hashing, 3 -> 4: {moved_ring / len(keys):.0%} of keys move")
```

Output:

```text
hash % N, 3 -> 4 nodes:     75% of keys move
consistent hashing, 3 -> 4: 25% of keys move
```

### Document

The value is a structured document, usually JSON, and the database can index fields inside it. An order with its items is stored and read as one unit. It suits data read as a whole. It hurts when the same customer details are copied into thousands of documents and then change. Example: MongoDB. PostgreSQL also stores and indexes JSON with its `jsonb` type.

### Wide-column

Rows are found by a **partition key**, which decides the machine, and kept sorted inside the partition by a **clustering key**. You design one table per query. "Latest 50 messages in chat 17" is cheap. Questions you did not plan for are expensive. Examples: Cassandra and, in a related style, DynamoDB.

Copies of data live on several machines. With N copies, waiting for W on write and R on read, choosing **R + W > N** makes a read overlap the latest acknowledged write. Smaller values are faster and may return old data. This is **eventual consistency**: copies agree after a while. DynamoDB reads are eventually consistent by default, with an option for strong reads.

### Graph

Data is nodes and relationships, and queries follow paths: friends of friends, fraud rings, dependencies. Relational databases can do this with recursive queries, which is often enough:

```sql
CREATE TABLE follows (who TEXT, whom TEXT);
INSERT INTO follows VALUES
    ('asha','ravi'), ('ravi','meena'), ('meena','john'), ('ravi','sara'), ('john','asha');

WITH RECURSIVE reach(person, hops) AS (
    SELECT 'asha', 0
    UNION
    SELECT f.whom, r.hops + 1
    FROM reach r JOIN follows f ON f.who = r.person
    WHERE r.hops < 3                         -- stop, or the cycle goes on
)
SELECT person, MIN(hops) FROM reach
WHERE person <> 'asha'
GROUP BY person
ORDER BY 2, 1;
```

Output:

```text
ravi|1
meena|2
sara|2
john|3
```

A graph database such as Neo4j earns its place when deep traversals are the main work.

### Search index

`WHERE text LIKE '%slow%'` reads every row and cannot rank. A search engine builds an **inverted index**: for each word, the list of documents containing it. Then it scores matches, giving rare words more weight.

```python
import math
import re

docs = {
    1: "Postgres index tuning for slow queries",
    2: "Cooking rice without a pressure cooker",
    3: "Why is my database query slow",
    4: "A slow cooker dal recipe",
}

def words(text):
    return re.findall(r"[a-z]+", text.lower())

index = {}                                          # word -> {doc id: count}
for doc_id, text in docs.items():
    for word in words(text):
        index.setdefault(word, {}).setdefault(doc_id, 0)
        index[word][doc_id] += 1

def search(query):
    scores = {}
    for word in words(query):
        postings = index.get(word, {})
        for doc_id, count in postings.items():
            rarity = math.log(1 + len(docs) / len(postings))     # rare words count more
            scores[doc_id] = scores.get(doc_id, 0) + count * rarity
    return sorted(scores.items(), key=lambda s: (-s[1], s[0]))

for query in ("slow query", "slow cooker", "databases"):
    print(f"{query!r:14}", [(d, round(s, 2)) for d, s in search(query)])
```

Output:

```text
'slow query'   [(3, 2.46), (1, 0.85), (4, 0.85)]
'slow cooker'  [(4, 1.95), (2, 1.1), (1, 0.85), (3, 0.85)]
'databases'    []
```

"databases" finds nothing, although a document says "database". Real engines (Lucene, inside Elasticsearch and OpenSearch) add stemming, language rules and better scoring such as BM25.

### Vector

A model can turn text or images into a list of numbers, an **embedding**, where similar meanings lie close together. A vector database finds the nearest ones. Comparing against every item is exact but slow at scale, so it uses **approximate** search. Two common indexes: **IVF** groups vectors into clusters and searches only the nearest clusters, and **HNSW** walks a layered graph of neighbours. Both trade some accuracy (**recall**) for speed. The pgvector extension adds both to PostgreSQL. The worked example below measures the trade.

### Time series

Measurements with timestamps: CPU, sensor readings, prices. Writes are mostly appends of new time, and queries ask for ranges and summaries. These systems compress well and drop or **downsample** old data.

```sql
CREATE TABLE readings (at TEXT, temp REAL);
INSERT INTO readings VALUES
    ('10:00:10', 30.0), ('10:00:40', 31.0), ('10:01:05', 33.0),
    ('10:01:50', 35.0), ('10:02:30', 40.0);

SELECT substr(at, 1, 5) AS minute, COUNT(*), AVG(temp), MAX(temp)
FROM readings
GROUP BY minute
ORDER BY minute;
```

Output:

```text
10:00|2|30.5|31.0
10:01|2|34.0|35.0
10:02|1|40.0|40.0
```

Examples: Prometheus (see [Prometheus](../05_cloud_and_operations/prometheus.md)), InfluxDB, TimescaleDB.

## Worked example

**How much accuracy does approximate search lose?** This builds a simple IVF index over 3,000 random vectors and checks how many of the true 10 nearest it finds.

```python
import math
import random

rng = random.Random(1)
items = [[rng.gauss(0, 1) for _ in range(8)] for _ in range(3000)]    # toy "embeddings"
queries = [[rng.gauss(0, 1) for _ in range(8)] for _ in range(100)]

centres = rng.sample(items, 30)                     # crude clustering: 30 random centres
lists = [[] for _ in centres]
for i, v in enumerate(items):
    lists[min(range(30), key=lambda c: math.dist(v, centres[c]))].append(i)

def exact(q):
    return set(sorted(range(len(items)), key=lambda i: math.dist(q, items[i]))[:10])

def approximate(q, probes):
    near = sorted(range(30), key=lambda c: math.dist(q, centres[c]))[:probes]
    pool = [i for c in near for i in lists[c]]
    return set(sorted(pool, key=lambda i: math.dist(q, items[i]))[:10]), len(pool)

truth = [exact(q) for q in queries]
print("probes  vectors compared  recall@10")
for probes in (1, 3, 8, 30):
    found = compared = 0
    for q, best in zip(queries, truth):
        result, size = approximate(q, probes)
        found += len(result & best)
        compared += size
    print(f"{probes:6}  {compared / 100:16.0f}  {found / 1000:9.0%}")
```

Output:

```text
probes  vectors compared  recall@10
     1               138        44%
     3               438        79%
     8              1088        97%
    30              3000       100%
```

Searching one cluster is about 20 times less work and misses more than half. Eight clusters recover almost everything for a third of the work. These figures are for this random data only. Always measure recall on your own.

## Where it is used

- **Caches and sessions** in key-value stores, in front of a relational database. See [Caching](../04_software_engineering/caching.md).
- **Shopping carts and very large key lookups.** Amazon's 2007 Dynamo paper described this design. Today's DynamoDB is a different system inside.
- **Product and log search** in search engines.
- **Retrieval for AI assistants** in vector indexes, often combined with keyword search. See [Retrieval-augmented generation](../07_ai_and_machine_learning/retrieval_augmented_generation.md).
- **Monitoring** in time-series databases.

## Choices and trade-offs

```mermaid
flowchart TD
    Q["New data to store"] --> R{"Does one well-tuned relational database handle it?"}
    R -->|"yes"| P["Use it, including JSON, full-text and vector extensions"]
    R -->|"no: what is hard?"| K{"Which need?"}
    K -->|"huge volume of lookups by key"| KV["Key-value"]
    K -->|"known queries, very heavy writes"| WC["Wide-column"]
    K -->|"ranked text search"| S["Search index"]
    K -->|"similarity at large scale"| V["Vector index"]
    K -->|"metrics over time"| T["Time series"]
    K -->|"deep relationship paths"| G["Graph"]
```

| Type | Good at | Weak at |
|---|---|---|
| Relational | Flexible queries, transactions | Scaling writes across machines takes work |
| Key-value | Speed, scale | Any query but by key |
| Document | Self-contained objects | Cross-document consistency |
| Wide-column | Very high write rates | Unplanned queries |
| Search | Text ranking | Being the source of truth |
| Vector | Similarity | Exact filters and guarantees need care |

Also check the licence and who runs it. Redis changed its licence in 2024 and added the AGPL option in 2025, and Valkey is a fork under a BSD licence.

## Common mistakes

1. **Choosing for scale you do not have.** You give up joins and transactions today for traffic that may never come.
2. **"Schemaless" means no schema.** The schema moves into your code. Old document shapes live forever unless you migrate them.
3. **A bad partition key.** `country` or `today's date` sends most traffic to one machine, a **hot partition**.
4. **Two sources of truth.** Writing to the database and then the search index separately will drift when one write fails. Feed the second from the first's change log.
5. **Treating a cache as storage.** Know what survives a restart before you rely on it.

## What strong engineers know

- **List the access patterns before choosing.** For each: how often, how much data, how fresh. In key-value and wide-column stores this list is the schema design.
- **Every extra database is a permanent cost.** Each needs backups, upgrades, monitoring, security and someone who understands it at 3 a.m. One store doing an adequate job often beats two doing excellent jobs.
- **"Consistency" needs a sentence, not a word.** Say what a user may see: their own write immediately, or data a few seconds old. Then check the product's settings actually give that.
- **Derived stores should be rebuildable.** Search indexes, vector indexes and caches go wrong. If you can rebuild them from the source, a bug is an afternoon, not a disaster.
- **Vector search is weak with filters.** "Nearest, but only this customer's documents" can return too few results if filtering happens after the approximate search. Test that exact case.

## Practice

1. **Remodel (45 min).** Take the shop tables from the relational page and design them as documents. *Done when* you can name one query that got easier and one that got harder.
2. **Improve the search (1 hour).** Add stop words, a crude plural rule and title weighting. *Done when* "databases" finds document 3 and you can explain the new ranking.
3. **Measure recall (2 hours).** Run the IVF sample with real centres from a few k-means rounds. *Done when* you can plot recall against vectors compared for both.

## Check yourself

<details><summary>1. Why does `hash(key) % N` cause trouble when you add a cache server?</summary>

Most keys now map to a different server, so most lookups miss at once and the database behind takes the full load.
</details>

<details><summary>2. With 3 copies, what do W = 2 and R = 2 give you?</summary>

2 + 2 > 3, so every read asks at least one copy that has the latest acknowledged write. One node can be down and both still work. Conflicting concurrent writes still need a resolution rule.
</details>

<details><summary>3. Why should a search engine not be your only copy of the data?</summary>

It is built for finding, with analysed and rearranged data, and often without the transaction guarantees you expect. Keep the original elsewhere and index from it.
</details>

<details><summary>4. A vector search returns plausible but not the best matches. Is it broken?</summary>

Not necessarily. Approximate indexes miss some true neighbours by design. Measure recall against an exact search and raise the search effort if needed.
</details>

<details><summary>5. You need orders with payments that must never disagree. Which kind of store, and why?</summary>

A relational database, or any store with real multi-record transactions and constraints, because the rule spans several records.
</details>

## Watch and read

- [Introduction to NoSQL](https://www.youtube.com/watch?v=qI_g07C_Q5I), Martin Fowler, GOTO 2012. Where these databases came from and their data models.
- [DynamoDB under the hood](https://www.youtube.com/watch?v=yvBR71D0nAQ), AWS re:Invent 2018. Partitions, replication and storage in a managed store.
- [Advanced design patterns for DynamoDB](https://www.youtube.com/watch?v=HaEPXoXVf2k), Rick Houlihan, re:Invent 2018. Modelling by access pattern.
- [What is in a Lucene index?](https://www.youtube.com/watch?v=T5RmMNDR5XI), Adrien Grand. Inside a real search index.

## Sources

Checked December 2026.

- [Amazon's Dynamo paper](https://www.allthingsdistributed.com/2007/10/amazons_dynamo.html) (consistent hashing, quorums, eventual consistency)
- [DynamoDB: read consistency](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html)
- [Apache Cassandra: storage engine](https://cassandra.apache.org/doc/latest/cassandra/architecture/storage-engine.html) (memtables and SSTables)
- [PostgreSQL: JSON types](https://www.postgresql.org/docs/current/datatype-json.html)
- [pgvector](https://github.com/pgvector/pgvector) (exact search, HNSW and IVFFlat)
- [HNSW paper](https://arxiv.org/abs/1603.09320), Malkov and Yashunin
- [InfoQ: Redis adds the AGPL licence](https://www.infoq.com/news/2025/05/redis-agpl-license) (2024 and 2025 licence changes, Valkey)

_Last reviewed: 2026-12_
