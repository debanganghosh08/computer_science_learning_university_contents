# System design: a method that works

> Turning a vague request such as "build a link shortener" into numbers, interfaces, data and boxes that you can defend.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 25 minutes | [Relational databases](../03_cs_core/relational_databases.md), [Caching](caching.md), [API design](api_design.md) | [SWE401](../../03_majors/software_engineering/year_4/SWE401_large_scale_system_design/README.md), [CAR401](../../05_shared_years_3_to_5/CAR401_career_lab_ii_interviews_system_design_and_ai/README.md) |

## What it is and why it exists

A small program has one job on one machine. A system has many users, data that must survive crashes, and parts that fail separately. **System design** is the work of choosing those parts and how they talk to each other, before you write most of the code.

It exists because some mistakes are expensive to undo. You can rewrite a function in an afternoon. Changing how six billion rows are split across servers, after launch, can take months.

A few terms come up all the time:

- **Functional requirement:** something the system does. "Create a short link."
- **Non-functional requirement:** how well it must do it. "Redirect in under 20 ms."
- **QPS:** queries (requests) per second.
- **p99 latency:** 99 of every 100 requests finish faster than this.
- **Bottleneck:** the part that reaches its limit first and so limits everything else.

The skill matters at work and in interviews. It is also the part of engineering where a confident wrong answer is easiest to give, so the method below keeps you honest with numbers.

## How it works

Work in six moves. Each one feeds the next.

| Move | Question it answers | What you write down |
|---|---|---|
| Requirements | What must it do, and how well? | Three to five features, targets, and things you will not build |
| Estimates | How big is it? | Peak reads and writes per second, storage, memory |
| API | How do callers ask? | A few endpoints with inputs, outputs and errors |
| Data model | What do we store, found by which key? | Tables or records, and the most frequent query |
| High level design | What are the parts? | One diagram, with a read and a write traced through it |
| Bottlenecks | What breaks first? | The limit, the fix, and what the fix costs |

This repository also has an interview-practice layer with a longer nine step version, timings and marking advice: [System design: interviews and practice](../../06_career_and_market_readiness/03_system_design/README.md). The individual parts (load balancers, databases, queues and so on) are described in [Building blocks](../../06_career_and_market_readiness/03_system_design/building_blocks.md).

Moves are not one-way. An estimate may show that a requirement is too costly, and then you go back and ask whether it is really needed. Google's site reliability workbook describes this loop as designing with concrete machine counts and then asking what happens when each part fails.

## Worked example

Design a URL shortener: users submit a long address and get a short one, and opening the short one sends the browser to the long one. All volumes below are **example** assumptions, not data about any company.

### 1. Requirements

- Create a short link, optionally with a custom name and an expiry date.
- Redirect a visitor from the short link to the long address.
- Show the owner click counts. These may be a few minutes late.
- A code, once given out, never starts pointing somewhere else by accident.
- Redirects are fast and stay up even when analytics is broken.

Not building: user profiles, QR design, link pages.

### 2. Estimates

Use round numbers and keep the program, so you can change one assumption and see what moves.

```python
MONTH = 30 * 24 * 3600          # seconds in a 30-day month

new_links = 100_000_000         # per month (assumed)
reads_per_write = 100           # assumed
peak = 5                        # peak rate / average rate (assumed)
years = 5
row_bytes = 500                 # one stored link with index overhead (assumed)
entry_bytes = 250               # one cache entry (assumed)
hot_share = 0.01                # share of all links opened on one day (assumed)

writes = new_links / MONTH
reads = writes * reads_per_write
links = new_links * 12 * years

print(f"writes:     {writes:,.0f}/s average, {writes * peak:,.0f}/s peak")
print(f"reads:      {reads:,.0f}/s average, {reads * peak:,.0f}/s peak")
print(f"links kept: {links:,}")
print(f"storage:    {links * row_bytes / 1e12:.0f} TB before replicas")
print(f"hot set:    {links * hot_share * entry_bytes / 1e9:.0f} GB")
for hit in (0.90, 0.95, 0.99):
    print(f"cache hit {hit:.0%}: {reads * peak * (1 - hit):,.0f} reads/s reach the database")
```

Output:

```text
writes:     39/s average, 193/s peak
reads:      3,858/s average, 19,290/s peak
links kept: 6,000,000,000
storage:    3 TB before replicas
hot set:    15 GB
cache hit 90%: 1,929 reads/s reach the database
cache hit 95%: 965 reads/s reach the database
cache hit 99%: 193 reads/s reach the database
```

Now the numbers make decisions. Writes are small. Reads are a hundred times larger, but the set of links in daily use fits in the memory of one server. Storage is a few terabytes, which is large for one disk-bound table and modest for a partitioned store. The hard problems are choosing codes, keeping redirects fast and keeping analytics out of the way.

### 3. API

```text
POST /v1/links            {"long_url": "...", "alias": "optional", "expires_at": "optional"}
                          201 {"code": "8SUD2"}   409 alias taken   422 address blocked
GET  /{code}              302 Location: <long_url>   404 unknown   410 expired
GET  /v1/links/{code}/stats
```

The redirect status is a real choice. Status 301 means "moved permanently", and browsers may cache it, so later clicks never reach you. Status 302 is temporary, so you see each click and can disable a harmful link.

### 4. Data model and codes

One record per link, found by its code: `code, long_url, owner, created_at, expires_at, status`. Almost all traffic is "get by code", so a key-value store or a relational table keyed by `code` both work.

A code made of digits and letters is a number written in base 62. Seven symbols allow about 3.5 trillion codes, far more than the six billion you need.

```python
import random, sqlite3, string

ALPHABET = string.digits + string.ascii_uppercase + string.ascii_lowercase   # 62 symbols

def encode(number):
    digits = ""
    while True:
        number, remainder = divmod(number, 62)
        digits = ALPHABET[remainder] + digits
        if number == 0:
            return digits

def decode(code):
    number = 0
    for symbol in code:
        number = number * 62 + ALPHABET.index(symbol)
    return number

print("counter ids:", encode(125_000_000), encode(125_000_001), encode(125_000_002))
print("round trip: ", decode(encode(125_000_000)))
print(f"7 symbols give {62 ** 7:,} codes")

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE link (code TEXT PRIMARY KEY, url TEXT NOT NULL)")
rng = random.Random(1)          # seeded so the output repeats; real code uses the secrets module

def create(url, length):
    for attempt in range(1, 11):
        code = "".join(rng.choice(ALPHABET) for _ in range(length))
        try:
            db.execute("INSERT INTO link VALUES (?, ?)", (code, url))   # fails if the code is taken
            return attempt
        except sqlite3.IntegrityError:
            pass
    raise RuntimeError("no free code found")

for length in (2, 7):
    db.execute("DELETE FROM link")
    attempts = [create(f"https://example.com/{i}", length) for i in range(1_000)]
    print(f"length {length}: 1,000 links, {sum(attempts) - 1_000} collisions retried")
```

Output:

```text
counter ids: 8SUD2 8SUD3 8SUD4
round trip:  125000000
7 symbols give 3,521,614,606,208 codes
length 2: 1,000 links, 149 collisions retried
length 7: 1,000 links, 0 collisions retried
```

The first line shows the problem with a plain counter: the codes are neighbours, so anyone can guess the next one and walk through other people's links. Random codes avoid that. The database's primary key, not the application, guarantees that two users never get the same code. Short codes collide often, long ones almost never.

### 5. High level design

```mermaid
flowchart LR
    U["Browser"] --> LB["Load balancer"]
    LB --> R["Redirect service (many copies, no local state)"]
    LB --> A["Link API (create, statistics)"]
    R --> C["Cache: code to address"]
    R -->|"only on a miss"| D["Link store, split by code"]
    A --> D
    R -.->|"click event, sent later"| Q[["Queue"]]
    Q --> G["Aggregator"]
    G --> S["Statistics store"]
    A --> S
```

The two services are separate because they have different loads and different costs of failure. If link creation is down for a minute, a few users are annoyed. If redirects are down, every page that contains one of your links is broken.

### 6. Bottlenecks

Trace one redirect, then break things.

```mermaid
sequenceDiagram
    participant B as Browser
    participant R as Redirect service
    participant C as Cache
    participant D as Link store
    participant Q as Queue
    B->>R: GET /8SUD2
    R->>C: look up 8SUD2
    alt found in cache
        C-->>R: long address
    else not found
        R->>D: read by key
        D-->>R: long address
        R->>C: store with an expiry time
    end
    R-->>B: 302 with the long address
    R--)Q: click event, without waiting
```

| What goes wrong | Effect | Fix |
|---|---|---|
| Cache is lost | About 19,000 reads/s hit the store at peak, not about 1,000 | Size the store to survive it for a while, and merge identical misses (see [Caching](caching.md)) |
| One link goes viral | One cache node takes most of the load | A tiny cache inside each redirect server, held for a few seconds |
| Bots try random codes | Every miss reaches the store | Cache "not found" briefly and limit request rates |
| Queue is down | Click counts have a gap | Buffer a limited amount, then drop. Never block the redirect |
| Short link used for phishing | Harm to visitors | Check addresses on creation and again later, and allow disabling |

The full case study in this repository goes further, into ID allocation, multiple regions and what interviewers expect at each level: [URL shortener](../../06_career_and_market_readiness/03_system_design/case_studies/01_url_shortener.md).

## Where it is used

- **Design documents.** Before a large change, many teams write the requirements, numbers, options and risks, and ask others to review them.
- **Capacity planning.** The same arithmetic tells you how many servers to run before a sale or an exam result day.
- **Real systems.** In a 2014 talk, a WhatsApp engineer said each chat server then held about a million connected phones. Numbers like this show how far one well-tuned machine can go.
- **Incidents.** When something fails at 2 a.m., the design diagram and the list of failure cases are what the on-call person reads.
- **Interviews.** Design rounds are common above entry level. The repository's [practice section](../../06_career_and_market_readiness/03_system_design/README.md) describes what they look for.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| One application and one database | Simple to build, test and debug; transactions work | A ceiling on write load, and one failure stops everything |
| Read replicas | More read capacity | Replicas lag, so a user may not see their own change at once |
| A cache | Lower latency and database load | Stale data and one more thing that can fail |
| Splitting data across servers (sharding) | Room to grow writes and storage | Cross-shard queries and transactions become hard |
| A queue between parts | Spikes are absorbed and failures are isolated | Work happens later, and duplicates must be handled |
| Separate services | Teams deploy and scale independently | Network failures, more operations work, harder debugging |

Start with the top row, one application and one database, and add the others only when a number forces you to. A design for 200 writes per second does not need what a design for 200,000 needs.

## Common mistakes

1. **Drawing boxes before asking questions.** You may solve the wrong problem very well.
2. **Naming products instead of needs.** "Use Kafka" is not a reason. "Clicks must not slow the redirect, and three consumers read them" is.
3. **No numbers.** Without them you cannot say whether one server or a hundred is right.
4. **Planning for average load.** Traffic arrives in bursts. Say what peak you assume and why.
5. **Forgetting the write path, or the delete path.** Takedowns, expiry, privacy deletion and migrations are part of the design.
6. **Treating a component as always up.** For every arrow, ask what the caller does when the other end is slow. Slow is often worse than down, because waiting requests pile up.

## What strong engineers know

- **The access pattern chooses the database.** "What do we look up, by which key, how often?" settles more than any argument about SQL versus NoSQL. Write the three most frequent queries before naming a store.
- **Little's law sizes things quickly.** Items in a system equal arrival rate times time spent. At 4,000 requests a second and 50 ms each, about 200 are in progress at any moment, which tells you how many connections and workers you need.
- **Most of the design is in the failure cases.** The happy path of two good designs often looks identical. The difference is what happens on a timeout, a retry, a duplicate or a cold cache.
- **Stateless parts are cheap to scale; state is the real problem.** You can add web servers in minutes. Moving data takes planning, so spend your design time on where data lives and how it is split.
- **A design includes the path to it.** A better architecture that needs a stop-the-world migration may lose to a slightly worse one you can reach in safe steps while serving users.
- **Simplicity buys options.** An early YouTube engineer, Mike Solomon, described his team's habit as choosing the simplest solution and the loosest guarantees that were practical. Every promise you make is one you must keep at ten times the load.

## Practice

1. **Change the assumptions (30 min).** Set `reads_per_write` to 2 and the peak factor to 50, as for an exam result site. *Done when* you can name which part of the design now needs the most work, and why.
2. **Leased counters (2 hours).** Write a generator where each server takes a block of 1,000 numbers from a shared table and encodes them. *Done when* two generators running in turn never produce the same code, and you can explain why the codes are still guessable.
3. **Design a paste service (1 hour).** Text snippets up to 1 MB with expiry. Follow all six moves on one page. *Done when* every box in your diagram is justified by a requirement or a number.

## Check yourself

<details><summary>1. Reads are 100 times writes and the hot data is 15 GB. What does that suggest?</summary>

A cache in front of the store, because the working set fits in memory and most requests repeat. It also suggests that write scaling is not the first problem to solve.
</details>

<details><summary>2. Why not use the long address's hash as the code?</summary>

A short piece of a hash can still collide, so you need the collision check anyway. Two users who shorten the same address would also share one code and one set of statistics.
</details>

<details><summary>3. A cache has a 99% hit rate. It falls to 95%. How much more load reaches the database?</summary>

Five times as much. Misses went from 1% to 5% of requests. Small changes in hit rate are large changes in database load.
</details>

<details><summary>4. Why should the redirect not wait for the click to be saved?</summary>

The click count is allowed to be late and slightly wrong, but the redirect is not allowed to be slow or down. Waiting would tie the important path to a less important part.
</details>

<details><summary>5. Your interviewer says traffic will grow ten times. What do you do first?</summary>

Recompute the estimates and see which limit is crossed first. Then change only the part that hits it, and say what that change costs.
</details>

## Watch and read

- [Scalability at YouTube](https://www.youtube.com/watch?v=G-lGCC4KKok), Mike Solomon, PyCon 2012. Simplicity and divide and conquer from someone who built it.
- [Scaling to the Next Level at WhatsApp](https://www.youtube.com/watch?v=c12cYAUTXXs), Rick Reed, Erlang Factory 2014. What limits appear at very large connection counts.
- [Distributed Systems 1.1: Introduction](https://www.youtube.com/watch?v=UEAMfLPZZhE), Martin Kleppmann. The start of a Cambridge lecture series on why multiple machines are hard.
- [Introducing Non-Abstract Large System Design](https://sre.google/workbook/non-abstract-design/), Google SRE workbook. A worked design with capacity numbers.

## Sources

Checked December 2026.

- [Google SRE workbook: Non-Abstract Large System Design](https://sre.google/workbook/non-abstract-design/) (iterating a design with concrete capacity and failure questions)
- [RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) (redirect status codes)
- [Rick Reed, Erlang Factory 2014](https://www.youtube.com/watch?v=c12cYAUTXXs) (connections per WhatsApp chat server)
- [Mike Solomon, PyCon 2012](https://www.youtube.com/watch?v=G-lGCC4KKok) (simplest solution, loosest practical guarantees)
- [Amazon Builders' Library: Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) (what callers should do when a dependency is slow)

_Last reviewed: 2026-12_
