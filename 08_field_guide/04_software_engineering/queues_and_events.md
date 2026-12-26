# Queues, streams and event-driven systems

> Let one part of a system hand work or news to another without waiting for it, and stay correct when messages arrive late, twice or not at all.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 25 minutes | [Backend services](backend_services.md), [Transactions and storage engines](../03_cs_core/transactions_and_storage_engines.md) | [BE304](../../03_majors/backend_engineering/year_3/BE304_asynchronous_systems_queues_streams_and_event/README.md), [OV02B](../../04_overlaps/OV02_cloud_native_backend/OV02B_event_driven_serverless_backends/README.md) |

## What it is and why it exists

A customer places an order. You must charge them, reduce stock, email a receipt and update reports. If the order request does all of this before answering, it is as slow as the slowest step and fails when any step fails.

Instead, the request can do the essential part, write down "this happened" and answer. Other programs pick that message up in their own time.

- A **producer** sends messages. A **consumer** receives them. The **broker** is the server that holds them in between.
- A **command** asks for something to be done: "send this email".
- An **event** states that something has happened: "order 7 was placed". The producer does not know or care who listens.

This gives three things: the caller does not wait, a burst is absorbed instead of crushing the next service, and a failed consumer can catch up later. The price is that work happens later, and you now have to think about duplicates and order.

## How it works

### Queue and log

```mermaid
flowchart TB
    subgraph Q["Queue: work is shared out"]
        P1["Producer"] --> M["Messages"]
        M --> W1["Worker 1 takes some"]
        M --> W2["Worker 2 takes the others"]
    end
    subgraph L["Log: history is kept"]
        P2["Producer"] --> E["Events 0, 1, 2, 3 in order"]
        E --> C1["Billing, reading at position 3"]
        E --> C2["Reports, reading at position 1"]
    end
```

In a **queue**, such as RabbitMQ or Amazon SQS, each message is handled by one worker and removed when the worker **acknowledges** it. In a **log**, such as Apache Kafka, messages are appended and kept for a set time. Each group of readers keeps its own position, called an **offset**, so a new service can read the history from the start.

The line is blurring: Kafka now also has **share groups**, which hand out single records to several consumers with acknowledgements, much like a queue. A side by side table is in [Building blocks](../../06_career_and_market_readiness/03_system_design/building_blocks.md).

### Delivery: how many times?

| Promise | How it arises | Result of a crash |
|---|---|---|
| At most once | Acknowledge first, then work | Work can be lost |
| At least once | Work first, then acknowledge | Work can be repeated |
| Exactly once | Work and acknowledgement happen as one atomic step | Neither, within the system that can do this |

Most systems give **at least once**. A worker that finishes the job and crashes before saying so looks the same as one that never did it, so the broker sends the message again. SQS, for example, hides a received message for a **visibility timeout** (30 seconds by default) and shows it again if it was not deleted.

Kafka offers exactly-once processing when reading from Kafka and writing back to Kafka inside a transaction. Sending an email or calling a bank is outside that, so you still need the next idea.

An **idempotent consumer** gives the same result when it sees a message twice. Either the action is naturally repeatable ("set status to paid"), or the consumer records each message ID it has handled, in the same transaction as the effect.

### Ordering

A log splits a topic into **partitions**, and order is kept only inside one partition. Messages with the same key go to the same partition. So choose the key as the thing whose events must stay in order, such as the order ID.

### When things go wrong

- **Retries** should wait longer each time, with some randomness.
- A **dead letter queue** receives messages that keep failing, so one bad message does not block the rest. Someone must watch it.
- **Backpressure** means a slow consumer can tell the producer to slow down. Without it, the queue grows until something breaks.

## Worked example

### The outbox

The order service must save the order **and** publish an event. These are two systems. If it saves and then crashes before publishing, nobody ever hears about the order. If it publishes first and the save fails, others hear about an order that does not exist.

The **transactional outbox** pattern writes the event into a table in the same database transaction as the order. A separate **relay** reads that table and publishes.

```mermaid
flowchart LR
    S["Order service"] -->|"one transaction"| T["Database: orders table and outbox table"]
    T --> R["Relay reads unsent rows"]
    R --> B["Broker"]
    B --> C["Consumer checks the event id"]
    R -->|"marks as sent"| T
```

The relay can crash between publishing and marking, so it may publish twice. The consumer handles that.

```python
import sqlite3

shop = sqlite3.connect(":memory:")      # the order service
shop.executescript("""
CREATE TABLE orders (id INTEGER PRIMARY KEY, rupees INTEGER);
CREATE TABLE outbox (event_id TEXT PRIMARY KEY, order_id INTEGER, rupees INTEGER, sent INTEGER DEFAULT 0);
""")
rewards = sqlite3.connect(":memory:")   # a different service with its own database
rewards.executescript("""
CREATE TABLE processed (event_id TEXT PRIMARY KEY);
CREATE TABLE points (total INTEGER);
INSERT INTO points VALUES (0);
""")

def place_order(order_id, rupees):
    with shop:                                              # one transaction for both rows
        shop.execute("INSERT INTO orders VALUES (?, ?)", (order_id, rupees))
        shop.execute("INSERT INTO outbox (event_id, order_id, rupees) VALUES (?, ?, ?)",
                     (f"order-{order_id}-placed", order_id, rupees))

def consume(event_id, rupees):
    with rewards:
        first_time = rewards.execute("INSERT OR IGNORE INTO processed VALUES (?)",
                                     (event_id,)).rowcount == 1
        if first_time:
            rewards.execute("UPDATE points SET total = total + ?", (rupees // 100,))
    print(f"  consumer got {event_id}: {'added points' if first_time else 'duplicate, ignored'}")

def relay(crash_before_marking=False):
    rows = shop.execute("SELECT event_id, rupees FROM outbox WHERE sent = 0 ORDER BY order_id").fetchall()
    for event_id, rupees in rows:
        consume(event_id, rupees)                           # "publish"
        if crash_before_marking:
            print("  relay crashed before marking the event as sent")
            return
        with shop:
            shop.execute("UPDATE outbox SET sent = 1 WHERE event_id = ?", (event_id,))

place_order(1, 500)
place_order(2, 900)
print("first run of the relay")
relay(crash_before_marking=True)
print("relay restarted")
relay()
print("points:", rewards.execute("SELECT total FROM points").fetchone()[0])
```

Output:

```text
first run of the relay
  consumer got order-1-placed: added points
  relay crashed before marking the event as sent
relay restarted
  consumer got order-1-placed: duplicate, ignored
  consumer got order-2-placed: added points
points: 14
```

The event arrived twice and the points were added once: 5 for the first order and 9 for the second.

### Partitions, a bounded queue and a dead letter list

```python
import zlib
from collections import deque

# ---- ordering: the same key always goes to the same partition ----------------
partitions = [[] for _ in range(3)]
events = [("order-7", "placed"), ("order-8", "placed"), ("order-7", "paid"),
          ("order-9", "placed"), ("order-7", "shipped"), ("order-8", "cancelled")]
for key, what in events:
    partitions[zlib.crc32(key.encode()) % 3].append(f"{key}:{what}")
for number, log in enumerate(partitions):
    print("partition", number, log)

# ---- a bounded queue with retries and a dead letter list ---------------------
waiting, dead, done = deque(), [], []
LIMIT, MAX_TRIES = 4, 3
refused = []
for job in ["a", "b", "bad", "c", "d", "e"]:
    if len(waiting) >= LIMIT:
        refused.append(job)                  # backpressure: tell the producer to slow down
    else:
        waiting.append((job, 1))

while waiting:
    job, tries = waiting.popleft()
    if job != "bad":
        done.append(job)
    elif tries < MAX_TRIES:
        waiting.append((job, tries + 1))     # try again later, behind the others
    else:
        dead.append(job)                     # give up and keep it for a person to inspect

print("refused:", refused)
print("done:   ", done)
print("dead:   ", dead)
```

Output:

```text
partition 0 ['order-9:placed']
partition 1 ['order-8:placed', 'order-8:cancelled']
partition 2 ['order-7:placed', 'order-7:paid', 'order-7:shipped']
refused: ['d', 'e']
done:    ['a', 'b', 'c']
dead:    ['bad']
```

Each order's events stay in order, though there is no order between different orders.

### Sagas: a change across several services

You cannot hold one database transaction open across payment, stock and delivery services. A **saga** is a chain of local transactions, each with a **compensating action** that undoes its effect if a later step fails. The idea comes from a 1987 paper by Garcia-Molina and Salem about long database transactions.

```mermaid
stateDiagram-v2
    [*] --> Reserved: reserve stock
    Reserved --> Paid: charge card
    Paid --> Shipped: book delivery
    Shipped --> [*]
    Reserved --> Cancelled: charge fails, release stock
    Paid --> Refunded: delivery fails, refund money
    Refunded --> Cancelled: release stock
    Cancelled --> [*]
```

Compensation is not a rollback. The customer may already have seen the charge, so you refund it. In **orchestration** one coordinator tells each service what to do next. In **choreography** each service reacts to the previous event. The first is easier to follow. The second has less central coupling.

## Where it is used

- **Background jobs:** email, image resizing, report generation, video processing.
- **Spikes:** sale or ticket openings, where requests are accepted quickly and processed at a steady rate.
- **Data movement:** database changes streamed to search indexes, caches and warehouses, called **change data capture**.
- **Event sourcing:** storing every change as an event and deriving current state from them, as in a bank ledger.
- **A database as a queue:** for modest volume, a PostgreSQL table with `FOR UPDATE SKIP LOCKED` lets several workers take different jobs without blocking each other.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Direct call | An immediate answer and simple debugging | The caller waits and fails with the callee |
| Job table in your database | One system, and jobs saved in the same transaction | Limited throughput, and polling |
| Message queue | Easy work sharing and per-message retries | No replay once a message is removed |
| Log | Replay, many independent readers, order per key | Partition planning and more to operate |
| Thin events ("order 7 changed") | Small messages, one source of truth | Consumers must call back for details |
| Full events (with the order data) | Consumers work on their own | Larger messages, and the shape becomes a contract |

If the user needs the result on screen now, make a direct call. Add a queue when the work can wait.

## Common mistakes

1. **Assuming each message arrives once.** It works in testing and double-charges on the first network fault.
2. **Writing to the database and the broker separately.** A crash between them loses or invents events. Use an outbox or change data capture.
3. **Assuming global order.** Two partitions, or two workers on one queue, can finish in any order. Carry a version number so that old updates can be ignored.
4. **No plan for poison messages.** One message that always fails is retried for ever and blocks the partition.
5. **Changing an event's shape carelessly.** Consumers you have forgotten will break. Add fields, do not rename them.
6. **Not watching lag.** **Lag** is how far consumers are behind. A queue that grows slowly is an outage with a delay.

## What strong engineers know

- **A queue does not add capacity.** If work arrives faster than it is processed on average, the queue grows without end. It only moves a short burst to a quieter moment.
- **Old messages are different from new ones.** After an outage you have a backlog of stale work, and some of it (a one time password, a live score) is now useless. Give messages an expiry and decide what to skip.
- **Every queue needs a limit and an answer for "full".** Reject, drop the oldest, or slow the producer. If you do not choose, running out of memory or disk chooses for you.
- **Event-driven code hides the flow.** No single file shows what happens after "order placed". Put a correlation ID on every event and keep a written map of who publishes and who consumes.
- **Replay is powerful and dangerous.** Re-reading a log can rebuild a broken table, or send a million old emails. Make side effects switchable before you need to replay.

## Practice

1. **Break the consumer (45 min).** Move the `processed` insert outside the transaction, after the points update, and add a crash between them. *Done when* you can show points being added twice.
2. **Build a job queue on SQLite (2 hours).** Claim a job, do it, mark it done, and return jobs whose claim is older than a timeout (pass the time in). *Done when* a "crashed" worker's job is finished by another.
3. **Design a saga (1 hour).** Book a flight, a hotel and a cab. *Done when* every step has a compensation and you have said what happens if a compensation itself fails.

## Check yourself

<details><summary>1. Why is at-least-once more common than exactly-once?</summary>

The broker cannot tell a lost acknowledgement from unfinished work, so it must either resend or risk losing it. Exactly-once effects need the work and the acknowledgement to commit together, which outside systems usually cannot do.
</details>

<details><summary>2. You need all events for one bank account in order, with high total volume. How do you set up the log?</summary>

Many partitions, keyed by account ID. Each account stays in order, and different accounts are processed in parallel.
</details>

<details><summary>3. What problem does the outbox solve, and what does it not solve?</summary>

It makes sure an event is published if and only if the change was saved. It does not prevent duplicate publishing, so consumers must still be idempotent.
</details>

<details><summary>4. Consumers are 2 million messages behind and you have 4 partitions and 8 consumers in one group. Why does adding consumers not help?</summary>

In a consumer group each partition goes to one consumer, so only 4 are working. Speed up the handler, add partitions (which changes where keys go) or process within a consumer in parallel with care.
</details>

<details><summary>5. A payment step times out inside a saga. Should you compensate at once?</summary>

No. The payment may have succeeded. Ask the payment service for the status, or retry with the same idempotency key, before deciding.
</details>

## Watch and read

- [Zach Tellman, Everything Will Flow](https://www.youtube.com/watch?v=1bNOO3xxMc0). Queues, overload and backpressure.
- [Turning the database inside out](https://www.youtube.com/watch?v=fU9hR3kiOK0), Martin Kleppmann, Strange Loop. The log as the centre of a system.
- [The Many Meanings of Event-Driven Architecture](https://www.youtube.com/watch?v=STKCRSUsyP0), Martin Fowler, GOTO 2017. Sorts out four ideas that share one name.
- [Transactional outbox](https://microservices.io/patterns/data/transactional-outbox), microservices.io. The pattern and its variants.

## Sources

Checked December 2026.

- [Apache Kafka design: delivery semantics and share groups](https://kafka.apache.org/44/design/design/)
- [Amazon SQS: visibility timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html)
- [AWS Prescriptive Guidance: transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)
- [PostgreSQL documentation: SELECT, the locking clause](https://www.postgresql.org/docs/current/sql-select.html) (`SKIP LOCKED`)
- [Garcia-Molina and Salem, Sagas, Princeton technical report](https://www.cs.princeton.edu/research/techreps/598)
- [microservices.io: Transactional outbox](https://microservices.io/patterns/data/transactional-outbox)

_Last reviewed: 2026-12_
