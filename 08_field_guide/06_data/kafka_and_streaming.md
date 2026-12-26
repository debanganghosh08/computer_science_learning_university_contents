# Kafka and stream processing

> Keeping events in an ordered, replayable log, and computing answers from them while they are still arriving.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [Queues, streams and event-driven systems](../04_software_engineering/queues_and_events.md), [Distributed systems](../03_cs_core/distributed_systems.md) | [DEN303](../../03_majors/data_engineering/year_3/DEN303_streaming_systems_kafka_and_flink/README.md), [BE304](../../03_majors/backend_engineering/year_3/BE304_asynchronous_systems_queues_streams_and_event/README.md) |

## What it is and why it exists

A food delivery app has events all day: order placed, rider assigned, order delivered. The kitchen screen, the fraud check, the finance reports and the live map all want them. If the order service calls each of these directly, one slow consumer slows orders down, and every new consumer means a code change.

A **log** solves this. It is a list you can only add to at the end. The producer appends each event once. Each consumer reads at its own pace and remembers how far it got. **Apache Kafka** is a widely used system that keeps such logs across many servers.

**Stream processing** computes results from events as they arrive: fraud alerts within seconds, a count of orders per minute, a table that is always up to date. A batch job asks its question after the data has stopped. A stream job never gets to the end.

[Queues, streams and event-driven systems](../04_software_engineering/queues_and_events.md) explains queue against log, the outbox and idempotent consumers. This page goes into how Kafka works and how to compute over a stream.

## How it works

### Topics, partitions and offsets

A **topic** is a named log, such as `orders`. It is split into **partitions**. Each record in a partition has a number called its **offset**: 0, 1, 2 and so on. Records with the same key go to the same partition, so they are read in the order written. There is no order across partitions.

Each partition is copied to several servers, called **brokers**. One copy is the leader and the others follow. The copies that are caught up, leader included, are the **in-sync replicas**. With the producer setting `acks=all`, a write is confirmed only when all current in-sync replicas have it, and the setting `min.insync.replicas` makes such writes fail when too few are in sync. A common production setting is three copies.

Records are not removed when they are read. They stay until the topic's retention limit. A **compacted** topic instead keeps at least the latest value for each key, so a consumer can rebuild the current state without the full history of changes.

### Consumer groups

```mermaid
flowchart LR
    P["Producers"] --> P0["Partition 0"]
    P --> P1["Partition 1"]
    P --> P2["Partition 2"]
    P0 --> A1["Group billing: consumer A"]
    P1 --> A1
    P2 --> A2["Group billing: consumer B"]
    P0 --> B1["Group analytics: consumer C"]
    P1 --> B1
    P2 --> B1
```

Consumers with the same group name share the work: each partition goes to exactly one of them. Different groups each get every record. So the partition count limits how many consumers in one group can do useful work. When a consumer joins or leaves, partitions are reassigned, which is called a **rebalance**.

Kafka stores, per group and partition, the **committed offset**: where to resume. Because this is just a number, you can move it back and read again.

Since version 4.2, **share groups** are also ready for production use. They let several consumers take records from the same partition and acknowledge them one by one, closer to a classic job queue.

### KRaft

A Kafka cluster must agree on facts such as which broker leads each partition. It used to rely on a separate system, ZooKeeper. **KRaft** mode keeps this information inside Kafka using its own replicated log. Kafka 4.0, released in March 2025, was the first major release to run entirely without ZooKeeper. The newest release line in December 2026 is 4.4.

### Delivery guarantees

The guarantee depends on *when* the consumer commits its offset.

```mermaid
sequenceDiagram
    participant K as Kafka
    participant C as Consumer
    participant D as Database
    K->>C: records 0, 1, 2
    C->>D: save results for 0, 1, 2
    Note over C: crash before committing the offset
    K->>C: records from the last committed offset, again
    C->>D: save again (must not count twice)
    C->>K: commit offset
```

| Guarantee | How | Risk |
|---|---|---|
| **At most once** | Commit, then process | A crash loses records |
| **At least once** | Process, then commit | A crash repeats records |
| **Exactly once** | Results and offsets saved as one atomic step | More setup, limited to what can join that step |

Kafka has an **idempotent producer**, so a retried send does not add a duplicate to the log, and **transactions**, which write to several partitions, including consumed offsets, all or nothing. Consumers must set `isolation.level=read_committed` to skip aborted data. The default is `read_uncommitted`. Kafka Streams builds exactly-once processing on these.

When the output is an outside system, such as a database or an email service, Kafka's transaction does not cover it. Make the write idempotent, or save the offset in the same database transaction as the result.

Note also that `enable.auto.commit` is `true` by default, which commits in the background on a timer. Turn it off when you care about exactly when a record counts as done.

### Time, windows and watermarks

An event has two times. **Event time** is when it happened, written in the record. **Processing time** is the clock of the machine handling it. A phone with no signal can send an event minutes late, so the two differ.

A stream never ends, so totals are computed over **windows**:

| Window | Shape | Example |
|---|---|---|
| Tumbling | Fixed size, no overlap | Orders in each minute |
| Sliding | Fixed size, overlapping | Last 5 minutes, updated every minute |
| Session | Closes after a gap with no events | One visit to a website |

When may the job publish the count for 12:00 to 12:01? It cannot wait for ever. A **watermark** is the job's statement that event time has reached a point, and earlier events are not expected any more. A common rule is "the largest event time seen, minus some delay". An event behind the watermark is **late**. A longer delay catches more late events and gives slower answers.

**Apache Flink** is a stream processor built around these ideas. It keeps **state** (the running counts) and takes **checkpoints**, saved snapshots of state and input positions, to recover after a failure. In Flink SQL you declare the watermark on the table. This needs a Flink cluster and a Kafka topic, so there is no output:

```sql
CREATE TABLE clicks (
    page STRING,
    clicked_at TIMESTAMP(3),
    WATERMARK FOR clicked_at AS clicked_at - INTERVAL '20' SECOND
) WITH (
    'connector' = 'kafka'        -- plus topic, broker address and format
);

SELECT window_start, window_end, COUNT(*) AS clicks
FROM TUMBLE(TABLE clicks, DESCRIPTOR(clicked_at), INTERVAL '1' MINUTE)
GROUP BY window_start, window_end;
```

Flink's DataStream API drops late elements by default. It can allow some extra lateness, or send late elements to a side output so that you can count and repair them.

## Worked example

Two small simulations in one program. The first counts events in one-minute windows with a 20 second watermark delay. The second shows a consumer that crashes after doing the work and before committing.

```python
# Part 1: event time, one-minute tumbling windows, a watermark
# Each event: (second it happened, value). The list is in ARRIVAL order.
ARRIVALS = [(5, 1), (20, 1), (61, 1), (50, 1), (75, 1), (130, 1), (58, 1), (119, 1), (200, 1)]
WINDOW, DELAY = 60, 20              # watermark = newest event time seen - 20 seconds

open_windows, closed, newest = {}, {}, 0
for when, value in ARRIVALS:
    start = when // WINDOW * WINDOW
    if start + WINDOW <= newest - DELAY:          # the watermark has passed this window
        print(f"event at {when:>3}s: TOO LATE, window {start} already closed")
        continue
    open_windows[start] = open_windows.get(start, 0) + value
    newest = max(newest, when)
    watermark = newest - DELAY
    print(f"event at {when:>3}s: added to window {start:<3} watermark={watermark}")
    for s in sorted(open_windows):
        if s + WINDOW <= watermark:
            closed[s] = open_windows.pop(s)
            print(f"    window [{s}, {s + WINDOW}) closed with count {closed[s]}")
print("still open:", open_windows)

# Part 2: a consumer crashes after the work and before committing its offset
LOG = [("p1", 500), ("p2", 250), ("p3", 900), ("p4", 100)]   # one partition
committed = 0
plain_total, safe_total, seen = 0, 0, set()

def consume(crash_at=None):
    global committed, plain_total, safe_total
    for offset in range(committed, len(LOG)):
        payment_id, rupees = LOG[offset]
        plain_total += rupees                      # naive sink: always adds
        if payment_id not in seen:                 # idempotent sink: remembers ids
            seen.add(payment_id)
            safe_total += rupees
        if offset == crash_at:
            print(f"crash after handling offset {offset}, before commit")
            return
        committed = offset + 1

consume(crash_at=2)
print("restart from committed offset", committed)
consume()
print("true total:", sum(r for _, r in LOG), "naive:", plain_total, "idempotent:", safe_total)
```

Output:

```text
event at   5s: added to window 0   watermark=-15
event at  20s: added to window 0   watermark=0
event at  61s: added to window 60  watermark=41
event at  50s: added to window 0   watermark=41
event at  75s: added to window 60  watermark=55
event at 130s: added to window 120 watermark=110
    window [0, 60) closed with count 3
event at  58s: TOO LATE, window 0 already closed
event at 119s: added to window 60  watermark=110
event at 200s: added to window 180 watermark=180
    window [60, 120) closed with count 3
    window [120, 180) closed with count 1
still open: {180: 1}
crash after handling offset 2, before commit
restart from committed offset 2
true total: 1750 naive: 2650 idempotent: 1750
```

The event at 50 s arrived after the one at 61 s and was still counted. The event at 58 s arrived after the watermark had passed 60, so it was dropped. The event at 119 s was 11 seconds behind the newest and still made it. In the second part, offset 2 was processed twice, and only the sink that remembered IDs stayed correct. In real code the set of seen IDs must live in the database, saved in the same transaction as the total.

## Where it is used

- **Change data capture:** every change in an application database is published, and other systems follow it.
- **Activity tracking:** page views and clicks flowing to analytics and recommendation systems.
- **Fraud and monitoring:** rules over the last few minutes of payments or logins.
- **Connecting services:** one event, many independent consumers.
- **Feeding the lakehouse:** streams written into tables. See [lakehouse](lakehouse.md).

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Batch every hour | Simple, easy to rerun | Answers are up to an hour old |
| Stream processing | Answers in seconds | State, late data and a job that must run all the time |
| A database table as a queue | Nothing new to operate | Limited throughput and replay |
| Kafka | Replay, many consumers, high volume | A cluster to run or pay for, partition planning |
| Kafka Streams | A library inside your Java application | Java and Kafka focused |
| Flink | Rich event time and large state, many sources | Its own cluster and concepts |
| More partitions | More parallel consumers | More open resources, and keys move when the count changes |

Ask how fresh the answer must be. If an hourly batch satisfies the user, streaming adds cost and on-call work for nothing.

## Common mistakes

1. **A bad key.** A key with one dominant value fills one partition. No key at all loses the per-entity order.
2. **Adding partitions to a keyed topic without a plan.** The same key may now go elsewhere, so order breaks at that moment.
3. **Slow work inside the poll loop.** A consumer that does not call `poll()` within `max.poll.interval.ms` (5 minutes by default) is treated as failed, and its partitions move.
4. **Trusting auto commit.** Offsets can be committed for records your code has not finished.
5. **Using processing time for business counts.** After an outage, the backlog is all counted in the current minute.
6. **State that grows for ever.** Deduplication sets and joins need an expiry.
7. **No schema rules.** A producer renames a field and every consumer fails. Use a schema and allow only compatible changes.

## What strong engineers know

- **Lag is the number to watch.** Lag is the newest offset minus the committed offset. Steady small lag is fine. Lag that only grows means you are processing slower than events arrive, and at some point retention deletes unread data.
- **Exactly once is a property of the whole path.** It holds only where the output and the input position are committed together. At the first outside call, such as an email, you are back to at least once.
- **Replay must be designed.** Being able to reread a week is powerful, but only if consumers can tell a replay from new events, or are safe either way.
- **Watermarks are a business decision.** The delay trades freshness against completeness. Measure how late your events really are, then choose, and keep a batch job that corrects the final numbers if money depends on them.
- **One idle partition can stop the clock.** A job's watermark usually follows the slowest input. A partition with no events can hold every window open unless the engine is told to treat it as idle.

## Practice

1. **Tune the delay (30 min).** Run part 1 with `DELAY` set to 0, 20 and 100. *Done when* you can say for each how many events were dropped and when the first window closed.
2. **Add a session window (1.5 hours).** Group the same events into sessions that end after 30 seconds of silence in event time. *Done when* shuffling the input list gives the same sessions.
3. **Make the sink durable (2 hours).** Store totals and the next offset in SQLite in one transaction, and crash at different points. *Done when* every run ends at 1,750.

## Check yourself

<details><summary>1. A topic has 6 partitions and a group has 10 consumers. How many work?</summary>

Six. Each partition goes to one consumer in the group. The other four wait as spares.
</details>

<details><summary>2. You commit the offset before processing. What can go wrong?</summary>

If the consumer crashes after the commit, it resumes after records it never processed. That is at most once.
</details>

<details><summary>3. Why can a stream job not simply wait until all events for a minute have arrived?</summary>

It has no way to know that all have arrived. A device may send one hours later. The watermark is a chosen cut-off.
</details>

<details><summary>4. Does the idempotent producer stop your consumer from seeing a payment twice?</summary>

No. It stops retries from writing duplicate records into the log. A consumer can still reread a record after a crash, and your application can still send the same event twice on purpose or by bug.
</details>

<details><summary>5. What does a checkpoint need to save, apart from the running counts?</summary>

The input position that matches them. Restoring state without its offsets would count some events twice or skip them.
</details>

## Watch and read

- [Turning the database inside out with Apache Samza](https://www.youtube.com/watch?v=fU9hR3kiOK0), Martin Kleppmann, Strange Loop. The clearest argument for thinking in logs.
- [Is Kafka a Database?](https://www.youtube.com/watch?v=v2RJQELoM6Y), Martin Kleppmann, Kafka Summit 2018. What the log can and cannot guarantee.
- [Kafka design documentation](https://kafka.apache.org/44/design/design/). Why it is built this way, including delivery semantics.
- [Flink: timely stream processing](https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/time/). Event time and watermarks with pictures.

## Sources

Checked December 2026.

- [Apache Kafka: downloads](https://kafka.apache.org/community/downloads/) (4.4.0, October 2026)
- [Apache Kafka: introduction](https://kafka.apache.org/44/getting-started/introduction/)
- [Apache Kafka: design](https://kafka.apache.org/44/design/design/) (groups, replicas, compaction, delivery semantics)
- [Apache Kafka: Consumer and Share Consumer Configs](https://kafka.apache.org/44/configuration/consumer-configs/) (defaults)
- [Apache Kafka 4.0.0 Release Announcement](https://kafka.apache.org/blog/2025/03/18/apache-kafka-4.0.0-release-announcement/) (no ZooKeeper)
- [Apache Kafka 4.2.0 Release Announcement](https://kafka.apache.org/blog/2026/02/17/apache-kafka-4.2.0-release-announcement/) (share groups)
- [Flink: timely stream processing](https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/time/)
- [Flink: windows](https://nightlies.apache.org/flink/flink-docs-stable/docs/dev/datastream/operators/windows/) (window types, late elements)
- [Flink SQL: CREATE statements](https://nightlies.apache.org/flink/flink-docs-stable/docs/sql/reference/ddl/create/) (watermark clause)
- [Flink SQL: windowing table-valued functions](https://nightlies.apache.org/flink/flink-docs-stable/docs/sql/reference/queries/window-tvf/)
- [Apache Flink: generating watermarks](https://nightlies.apache.org/flink/flink-docs-stable/docs/dev/datastream/event-time/generating_watermarks/) (idle sources)

_Last reviewed: 2026-12_
