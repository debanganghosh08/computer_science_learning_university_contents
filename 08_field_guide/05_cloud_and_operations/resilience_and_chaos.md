# Resilience and chaos engineering

> Designing systems that keep working when parts of them fail, and testing that they really do.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L3 → L4 | 25 minutes | [System design](../04_software_engineering/system_design.md), [Site reliability engineering](site_reliability_engineering.md) | [OPS402](../../03_majors/devops_sre_platform_engineering/year_4/OPS402_chaos_engineering_and_resilience/README.md) |

## What it is and why it exists

Your shop calls a payment service. One afternoon the payment service slows down. Each request to your shop now waits 30 seconds for it. Waiting requests pile up, your server runs out of threads, and the product pages die too, although they never needed payments.

**Resilience** is the ability to keep giving useful service while something is broken, and to recover afterwards. It accepts that failures are normal: disks die, networks drop packets, a bad setting is deployed, a provider has a bad day.

**Chaos engineering** is how you check. The Principles of Chaos Engineering define it as experimenting on a system to build confidence that it can withstand turbulent conditions in production. You break something on purpose, carefully, and see whether your beliefs were true.

## How it works

### Timeouts

Every call across a network needs a **timeout**: a limit on how long you wait. Without one, a silent failure holds your resources forever.

How long? Amazon's engineers describe choosing an acceptable rate of false timeouts, say 0.1%, and using the matching percentile of the downstream service's latency (here p99.9, the time within which 99.9% of calls finish). Also give each user request a **deadline**, and pass the remaining time down the chain, so no service works on an answer nobody is waiting for.

### Retries, backoff and jitter

A **retry** fixes a brief fault. It also adds load to something that may be failing because of load. Retries at several layers multiply. In Amazon's example, five layers with three tries each turn one request into 243 attempts on the database.

Three habits keep retries safe:

- **Exponential backoff:** wait longer after each failure.
- **Jitter:** make the wait random, so thousands of clients do not come back together.
- **A retry budget:** allow retries only up to a share of normal traffic. Google's SRE book describes a per-client limit where retries stay below 10% of requests.

Retry only what is safe to repeat (**idempotent** operations), only errors that may pass, and at one layer.

### Circuit breakers

A **circuit breaker** stops calling a dependency that keeps failing, so callers fail at once and the dependency gets room to recover.

```mermaid
stateDiagram-v2
    [*] --> Closed
    Closed --> Open: too many failures
    Open --> HalfOpen: cool-down time passed
    HalfOpen --> Closed: trial call succeeds
    HalfOpen --> Open: trial call fails
    note right of Open
        Calls fail at once
    end note
```

### Bulkheads and load shedding

A ship's **bulkheads** stop one leak from flooding everything. In software, give each dependency or customer group its own pool of threads or connections. If the payment pool fills up, search still has its own.

**Load shedding** means refusing some work early and cheaply so that the rest succeeds. A server that accepts everything when overloaded finishes almost nothing on time. Shed the least important work first: recommendations before checkout. Related is **graceful degradation**: show a cached price, hide the reviews, accept the order and process it later through a [queue](../04_software_engineering/queues_and_events.md).

```mermaid
flowchart TD
    R["Request arrives"] --> L{"Server overloaded?"}
    L -->|"yes, and low priority"| S["Reject quickly"]
    L -->|"no, or important"| D{"Is the dependency breaker open?"}
    D -->|"yes"| F["Use a fallback: cache, default, queue"]
    D -->|"no"| C["Call with a timeout, in its own pool"]
    C -->|"error"| F
    C -->|"success"| OK["Answer"]
```

### Disaster recovery

Sometimes a whole site or your data is lost. Two numbers define what you are prepared for.

- **Recovery time objective (RTO):** the longest acceptable time from interruption to restored service.
- **Recovery point objective (RPO):** the longest acceptable time since the last recovery point, which is how much data you may lose.

The AWS disaster recovery guide lists four strategies, from cheapest to most complex.

| Strategy | What runs in the second region | Recovery | Cost |
|---|---|---|---|
| Backup and restore | Nothing but the backups | Slowest: rebuild, then restore | Low |
| Pilot light | Data replicated, servers defined but switched off | Faster | Low to medium |
| Warm standby | A small but working copy, always on | Faster still | Medium to high |
| Multi-site active/active | Full service in several regions at once | Fastest | Highest, and hardest |

Replication is not backup. A deleted or corrupted record is copied faithfully to the replica. Keep versioned or point-in-time backups too.

### Chaos experiments

A chaos experiment is a scientific test, not random damage.

1. Define the **steady state**: a number that shows users are being served, such as orders per minute.
2. State a hypothesis: "If one database replica dies, orders per minute stays normal."
3. Inject one realistic fault: kill a process, add delay, block a dependency.
4. Compare with a control group, and stop at once if users are hurt.

Keep the **blast radius** (how much can be affected) small: a test environment first, then a small share of production traffic. A **game day** is a planned exercise where people practise: inject a failure and watch how the team detects, diagnoses and recovers. Get agreement from the owners before you break anything.

## Worked example

**Why jitter matters.** 1,000 clients fail at the same instant and each retries three times.

```python
import random
from collections import Counter

def burst(wait, clients=1000, seed=1):
    """1000 clients all fail at time 0. When do their retries arrive? (0.1 s steps)"""
    rng, arrivals = random.Random(seed), Counter()
    for _ in range(clients):
        t = 0
        for attempt in range(3):
            t += wait(attempt, rng)
            arrivals[t] += 1
    return max(arrivals.values()), len(arrivals)

waits = [
    ("fixed 1 s",                lambda n, rng: 10),
    ("exponential",              lambda n, rng: 10 * 2 ** n),
    ("exponential, full jitter", lambda n, rng: rng.randint(1, 10 * 2 ** n)),
]
print(f"{'waiting rule':<26}{'biggest spike':>14}{'spread over steps':>19}")
for name, wait in waits:
    spike, steps = burst(wait)
    print(f"{name:<26}{spike:>14}{steps:>19}")
```

Output:

```text
waiting rule               biggest spike  spread over steps
fixed 1 s                           1000                  3
exponential                         1000                  3
exponential, full jitter             164                 68
```

Backoff alone only moves the crowd to a later time. Jitter breaks the crowd up.

**Why jitter is not enough.** Now traffic keeps arriving. The server takes 14 requests per step and normally gets 10. It is down from second 10 to second 20. When overloaded, it wastes effort and finishes less.

```python
import random

STEPS, OUTAGE = 600, range(100, 200)      # 1 step = 100 ms; server down from 10 s to 20 s
NEW, CAPACITY, TRIES = 10, 14, 4          # new requests per step, server capacity, max tries

def run(budget=None, breaker=False, seed=1):
    rng = random.Random(seed)
    retries, tokens, open_until = {}, 10.0, 0
    probing = False
    sent = gave_up = 0
    healthy_at = None
    for step in range(STEPS):
        tokens = min(10.0, tokens + NEW * (budget or 0))     # budget: a share of new traffic
        batch = [1] * NEW + retries.pop(step, [])
        if breaker and step < open_until:                    # open: fail at once, send nothing
            gave_up += len(batch)
            continue
        if probing:                                          # half-open: send only two
            gave_up += len(batch) - 2
            batch = batch[:2]
        n = len(batch)
        sent += n
        if step in OUTAGE:
            served = 0
        elif n <= CAPACITY:
            served = n
        else:                                                # overload: wasted work
            served = CAPACITY * CAPACITY // n
        if breaker:
            if served < n / 2:                               # mostly failing: open for 3 s
                open_until, probing = step + 30, True
            elif probing and served == n:
                probing = False
        rng.shuffle(batch)
        for attempt in batch[served:]:                       # the failures
            allowed = attempt < TRIES
            if budget is not None and tokens < 1:            # budget used up: do not retry
                allowed = False
            if allowed:
                if budget is not None:
                    tokens -= 1
                wait = rng.randint(1, 5 * 2 ** (attempt - 1))   # backoff with full jitter
                retries.setdefault(step + wait, []).append(attempt + 1)
            else:
                gave_up += 1
        if healthy_at is None and step >= OUTAGE.stop and served == n and not probing:
            healthy_at = step
    after = "never" if healthy_at is None else f"{(healthy_at - OUTAGE.stop) / 10:.1f} s"
    return sent, gave_up, after

print(f"{'client behaviour':<28}{'calls sent':>11}{'gave up':>9}{'healthy after':>15}")
for name, options in [("retries with jitter only", {}),
                      ("plus retry budget of 10%", {"budget": 0.1}),
                      ("plus circuit breaker", {"breaker": True})]:
    sent, gave_up, after = run(**options)
    print(f"{name:<28}{sent:>11}{gave_up:>9}{after:>15}")
```

Output:

```text
client behaviour             calls sent  gave up  healthy after
retries with jitter only          15777     2192          never
plus retry budget of 10%           6109      997          0.0 s
plus circuit breaker               4808     1208          2.0 s
```

In the first line the server comes back, but the retries keep it overloaded, so it stays broken although the cause has gone. This is a **metastable failure**. The budget limits the extra load, and recovery is immediate. The breaker sends the fewest calls, but recovers a little late, because it only notices at its next trial call.

**The breaker itself** is a few lines. Time is passed in, which makes it easy to test.

```python
class Breaker:
    def __init__(self, threshold=3, cool_down=10):
        self.threshold, self.cool_down = threshold, cool_down
        self.failures, self.state, self.opened_at = 0, "closed", None

    def call(self, now, work):
        if self.state == "open":
            if now - self.opened_at < self.cool_down:
                return "rejected fast"
            self.state = "half-open"                  # let one trial request through
        try:
            work()
        except ConnectionError:
            self.failures += 1
            if self.state == "half-open" or self.failures >= self.threshold:
                self.state, self.opened_at = "open", now
            return "failed"
        self.failures, self.state = 0, "closed"
        return "ok"

def service(now):
    def work():
        if 3 <= now < 20:                             # the dependency is down
            raise ConnectionError
    return work

breaker = Breaker()
for now in [1, 2, 3, 4, 5, 6, 10, 15, 20, 26, 27]:
    result = breaker.call(now, service(now))
    print(f"t={now:<3}{result:<15}state={breaker.state}")
```

Output:

```text
t=1  ok             state=closed
t=2  ok             state=closed
t=3  failed         state=closed
t=4  failed         state=closed
t=5  failed         state=open
t=6  rejected fast  state=open
t=10 rejected fast  state=open
t=15 failed         state=open
t=20 rejected fast  state=open
t=26 ok             state=closed
t=27 ok             state=closed
```

## Where it is used

- **Any service with dependencies**: payments, maps, SMS gateways, identity providers.
- **Client libraries.** AWS added token-bucket retry limiting to its SDKs, so many applications have a retry budget already.
- **Service meshes and gateways**, which can apply timeouts, retries and circuit breaking outside your code. See [Platform engineering](platform_engineering.md).
- **A real failure worth reading.** On 19 and 20 October 2025, AWS's US East (N. Virginia) region was disrupted. AWS reports that a race condition in DynamoDB's DNS management left the regional endpoint with an empty record. Services that depended on it failed. After DNS was fixed, an internal EC2 system had so much recovery work queued that it could not make progress, which AWS calls "congestive collapse".

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Short timeouts | Fast failure, free resources | False failures when the service is merely slow |
| More retries | Fewer brief errors reach users | More load exactly when load hurts |
| Circuit breaker | Protects both sides | Tuning, and slower recovery than necessary |
| Bulkheads | One failure stays in its box | Idle spare capacity in each box |
| Active/active regions | Small RTO and RPO | Money, data conflicts, constant testing |

A fallback is code too. If it runs only during disasters, it is probably broken. Test it, or keep it simple.

## Common mistakes

1. **No timeout, or the library default.** Check what the default is. It can be very long or unlimited.
2. **Retrying a payment without an idempotency key.** The first attempt may have succeeded before the reply was lost.
3. **Health checks that depend on everything.** A slow database then removes all servers at once.
4. **Never restoring a backup.** A backup is proven only by a restore. Time it, and compare with your RTO.
5. **Chaos without a hypothesis or a stop button.** That is only an outage you caused.
6. **A recovery plan that depends on the broken thing.** The runbook lives in the wiki that is down, or failover needs a control plane that is impaired.

## What strong engineers know

- **Recovery is its own load test.** Empty caches, reconnecting clients and queued work arrive together. Bring traffic back in steps, and drop work that is now too old to matter.
- **A removed cause does not end a metastable failure.** If retries, timeouts or cold caches keep the system overloaded, you must reduce load, sometimes by turning traffic away, before it can recover.
- **Blame the system, not the person.** In Richard Cook's account of complex systems, they always run with some broken parts, and outages need several things to line up. Reviews that stop at "human error" learn nothing.
- **Isolate by design.** Cells (separate copies of the whole stack, each serving some customers) mean a bad request or release hurts one slice. AWS describes using this design in its regional services.
- **Test the path you will use at 3 a.m.** Failover that nobody has run is a theory. Run it in daytime, on purpose, with everyone awake.

## Practice

1. **Change the numbers (30 min).** Set `CAPACITY` to 20 and rerun. *Done when* you can explain why the first strategy now recovers.
2. **Add load shedding (1 hour).** Make the server reject work above capacity instead of wasting effort on it. *Done when* you can compare the time to recover with and without it.
3. **Run a small game day (2 hours).** Run an app and a database on your own machine. Write a hypothesis, stop the database, and watch. *Done when* you have a short report: what you expected, what happened, and one fix.

## Check yourself

<details><summary>1. Three layers each make up to 3 attempts. What is the worst case at the bottom?</summary>

3 × 3 × 3 = 27 attempts for one user request.
</details>

<details><summary>2. Why add randomness to backoff?</summary>

Clients that failed together would otherwise wait the same time and return together, making another spike. Random waits spread them out.
</details>

<details><summary>3. Your RPO is 5 minutes and you back up once a night. Is that enough?</summary>

No. You could lose almost a day of data. You need continuous replication or point-in-time recovery, plus backups.
</details>

<details><summary>4. What does the half-open state do?</summary>

It lets a small number of trial calls through. Success closes the breaker, failure opens it again, so a recovering service is not flooded.
</details>

<details><summary>5. A chaos experiment in production starts to reduce successful orders. What do you do?</summary>

Stop it at once and roll back the fault. You have learned that the hypothesis was false, and limiting harm comes first.
</details>

## Watch and read

- [How Complex Systems Fail](https://www.youtube.com/watch?v=2S0k12uZR14), Richard Cook, Velocity 2012. Why failure needs several causes.
- [How AWS Minimizes the Blast Radius of Failures](https://www.youtube.com/watch?v=swQbA4zub20), Peter Vosshall, AWS re:Invent 2018. Cells and shuffle sharding.
- [Stop Rate Limiting! Capacity Management Done Right](https://www.youtube.com/watch?v=m64SWl9bfvk), Jon Moore, Strange Loop 2017. Limiting by concurrency instead of request rate.
- [Timeouts, retries, and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter). Short and practical.

## Sources

Checked December 2026.

- [Principles of chaos engineering](https://principlesofchaos.org/)
- [AWS Builder Center: Timeouts, retries, and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter)
- [Google SRE book: Handling Overload](https://sre.google/sre-book/handling-overload/) and [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/)
- [Microsoft: Circuit Breaker pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) and [Bulkhead pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead)
- [AWS: Business Continuity Plan (BCP)](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/business-continuity-plan-bcp.html) (RTO and RPO) and [Disaster recovery options in the cloud](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html)
- [AWS Well-Architected: REL12-BP05 Conduct game days regularly](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_testing_resiliency_game_days_resiliency.html)
- [Richard Cook, How Complex Systems Fail](https://how.complexsystems.fail/)
- [AWS: Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region](https://aws.amazon.com/message/101925/)

_Last reviewed: 2026-12_
