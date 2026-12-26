# Concurrency, parallelism and async

> How a program makes progress on many things at once, and how to stop those things from corrupting each other.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [Operating systems](../03_cs_core/operating_systems.md) | [SWE305](../../03_majors/software_engineering/year_3/SWE305_concurrency_and_performance_engineering/README.md), [CS203](../../02_year_2_core_computer_science/semester_3/CS203_operating_systems/README.md) |

## What it is and why it exists

A web server handles thousands of users. Most of the time each request is waiting: for a database, a disk, another service. Doing them one at a time would leave the processor idle while users queue.

Two words are often confused:

- **Concurrency** is *dealing with* many things at once: tasks overlap in time and take turns. One cook can run three pans.
- **Parallelism** is *doing* many things at once: tasks run at the same instant on different cores. Three cooks.

Concurrency is how you structure a program. Parallelism is something the hardware may then do with that structure.

The kind of work decides the tool. **I/O-bound** work spends its time waiting for input and output. **CPU-bound** work spends its time computing. Concurrency alone helps the first. The second needs parallelism.

## How it works

### Processes, threads and tasks

| Unit | Memory | Switched by | Good for |
|---|---|---|---|
| Process | Its own | Operating system | Isolation, parallel CPU work |
| Thread | Shared within the process | Operating system | Parallel work on shared data, blocking I/O |
| Async task or coroutine | Shared | The language runtime, at `await` | Very many waits, such as network connections |

Some runtimes add lightweight threads that they schedule over a few operating system threads: Go's **goroutines** and Java's **virtual threads**. See [Rust and Go](rust_and_go.md) and [Java and the JVM](java_and_the_jvm.md).

### The event loop and async/await

An **event loop** runs on one thread. It takes a task that is ready, runs it until the task has to wait, then takes the next. `await` marks the points where a task may hand control back.

```mermaid
flowchart LR
    Q["Ready tasks"] --> L["Event loop picks one"]
    L --> R["Run until it hits await or returns"]
    R -->|"waiting for I/O or a timer"| W["Parked, waiting"]
    W -->|"the operating system says it is ready"| Q
    R -->|"finished"| D["Done"]
```

This is **cooperative** scheduling. A task that computes for two seconds without awaiting freezes every other task for two seconds. JavaScript's version is covered in [JavaScript and TypeScript](javascript_typescript.md).

### Race conditions

A **race condition** is a result that depends on timing. The classic case is a **lost update**:

```mermaid
sequenceDiagram
    participant A as Thread A
    participant M as balance
    participant B as Thread B
    A->>M: read 100
    B->>M: read 100
    A->>M: write 150
    B->>M: write 150 (A's deposit is lost)
```

Even `count += 1` is a read, an add and a write. A part of a program that must not be interleaved is a **critical section**.

- A **lock** (mutex) lets one thread at a time into the critical section.
- An **atomic** operation is one the hardware performs as an indivisible step, such as "add to this number" or **compare-and-swap** (write only if the value is still what I read).
- A **semaphore** admits up to N at once, useful to cap connections.
- A **condition variable** lets a thread sleep until another says something changed.

A second, quieter problem is **visibility**. Compilers and processors may reorder or cache memory operations, so one thread can see another's writes late or out of order. A language's **memory model** says which actions, such as releasing a lock and then acquiring it, guarantee that writes become visible.

### Deadlock

A **deadlock** is a circle of waiting. Thread 1 holds lock A and wants B. Thread 2 holds B and wants A. Neither ever moves. The usual cure is to take locks in one agreed order everywhere.

### Sharing less: channels and actors

Instead of guarding shared data with locks, give each piece of data one owner and send messages. A **channel** is a typed queue between tasks, in the style of Go. An **actor** (Erlang, Akka) is a small unit with private state and a mailbox, handling one message at a time.

### Python: the GIL and free threading

Standard CPython has a **global interpreter lock (GIL)**: only one thread executes Python code at a time. Threads still help with I/O, because the lock is released while waiting, and some C extensions release it while computing. For pure Python CPU work, the usual answer has been `multiprocessing` or `concurrent.futures.ProcessPoolExecutor`.

This is changing. Since Python 3.14 the **free-threaded build**, without a GIL, is officially supported. It is still a separate, optional build, not the default (December 2026, Python 3.15). The documentation puts its single-threaded overhead on the pyperformance benchmarks at about 1% on macOS ARM and 8% on x86-64 Linux. Importing a C extension that is not marked as safe can switch the GIL back on. Python 3.14 also added `concurrent.interpreters`: several interpreters in one process, each with its own lock.

The GIL never made your code thread safe. It protects the interpreter's internals, not your sequence of read, compute, write.

## Worked example

**A lost update, on demand, then fixed.** Real races appear rarely, which makes them hard to study. A barrier forces the bad timing every run.

```python
import threading

balance = 100
both_have_read = threading.Barrier(2)

def deposit_unsafe(amount):
    global balance
    seen = balance              # read
    both_have_read.wait()       # force the unlucky timing: both read before either writes
    balance = seen + amount     # write, using a value that is now stale

def run(worker):
    threads = [threading.Thread(target=worker, args=(50,)) for _ in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return balance

print("without a lock:", run(deposit_unsafe))

balance = 100
lock = threading.Lock()

def deposit(amount):
    global balance
    with lock:                  # read and write now happen as one step
        seen = balance
        balance = seen + amount

print("with a lock:   ", run(deposit))
```

Output:

```text
without a lock: 150
with a lock:    200
```

**Deadlock, detected with timeouts.** A timeout turns a silent hang into a message.

```python
import threading

savings, current = threading.Lock(), threading.Lock()
names = {savings: "savings", current: "current"}

def attempt(order_for_1, order_for_2, meet):
    results = {}

    def worker(name, first, second):
        with first:
            meet()                                  # make both hold their first lock
            got = second.acquire(timeout=0.2)
            results[name] = f"holds {names[first]}, " + (
                f"got {names[second]}" if got else f"gave up waiting for {names[second]}")
            meet()                                  # neither lets go before both have tried
            if got:
                second.release()

    threads = [threading.Thread(target=worker, args=("T1", *order_for_1)),
               threading.Thread(target=worker, args=("T2", *order_for_2))]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    for name in sorted(results):
        print(" ", name, results[name])

print("opposite order:")
barrier = threading.Barrier(2)
attempt((savings, current), (current, savings), barrier.wait)

print("same order:")
moved = []

def worker_same(name):
    with savings:
        with current:
            moved.append(f"{name} moved money")

threads = [threading.Thread(target=worker_same, args=(name,)) for name in ("T1", "T2")]
for t in threads:                                   # both run at the same time
    t.start()
for t in threads:
    t.join()
for line in sorted(moved):
    print(" ", line)
```

Output:

```text
opposite order:
  T1 holds savings, gave up waiting for current
  T2 holds current, gave up waiting for savings
same order:
  T1 moved money
  T2 moved money
```

**Async: the same three calls, one by one and together.** `TaskGroup` needs Python 3.11 or later.

```python
import asyncio

async def fetch(name, seconds, log):
    log.append(f"start {name}")
    await asyncio.sleep(seconds)                # stands in for a network call
    log.append(f"end {name}")
    return name.upper()

async def main():
    jobs = [("users", 0.06), ("orders", 0.02), ("stock", 0.04)]

    log = []
    for name, seconds in jobs:                  # one after another
        await fetch(name, seconds, log)
    print("sequential:", ", ".join(log))

    log = []
    async with asyncio.TaskGroup() as group:    # all in flight together
        tasks = [group.create_task(fetch(name, s, log)) for name, s in jobs]
    print("concurrent:", ", ".join(log))
    print("results:   ", [t.result() for t in tasks])

asyncio.run(main())
```

Output:

```text
sequential: start users, end users, start orders, end orders, start stock, end stock
concurrent: start users, start orders, start stock, end orders, end stock, end users
results:    ['USERS', 'ORDERS', 'STOCK']
```

The concurrent run takes about as long as the slowest call, not the sum of all three. Tasks finish in order of speed, while results stay in the order you asked.

**An atomic counter in Java**, with four threads that run in parallel:

```java
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    public static void main(String[] args) throws InterruptedException {
        AtomicInteger hits = new AtomicInteger();
        Thread[] threads = new Thread[4];
        for (int t = 0; t < threads.length; t++) {
            threads[t] = new Thread(() -> {
                for (int i = 0; i < 100_000; i++) {
                    hits.incrementAndGet();      // one indivisible read-add-write
                }
            });
            threads[t].start();
        }
        for (Thread thread : threads) {
            thread.join();
        }
        System.out.println("hits = " + hits.get());
    }
}
```

Output:

```text
hits = 400000
```

Replace `AtomicInteger` with a plain `int` and `hits++`, and the total will usually come out lower, by a different amount each run.

**Amdahl's law** limits what more cores can do. If a fraction of the work must happen one step at a time, that part sets the ceiling.

```python
def speedup(serial_fraction, workers):
    return 1 / (serial_fraction + (1 - serial_fraction) / workers)

print(f"{'serial':>7}{'4 cores':>10}{'16 cores':>10}{'64 cores':>10}{'no limit':>10}")
for serial in (0.01, 0.05, 0.25):
    row = "".join(f"{speedup(serial, n):>9.1f}x" for n in (4, 16, 64))
    print(f"{serial:>7.0%}{row}{1 / serial:>9.0f}x")
```

Output:

```text
 serial   4 cores  16 cores  64 cores  no limit
     1%      3.9x     13.9x     39.3x      100x
     5%      3.5x      9.1x     15.4x       20x
    25%      2.3x      3.4x      3.8x        4x
```

## Where it is used

- **Web backends.** Async frameworks or thread pools serve many requests while each one waits.
- **User interfaces.** Slow work moves off the main thread so the screen keeps responding.
- **Data and machine learning.** Data loading runs beside training; large jobs are split into independent pieces.
- **Databases.** [Transactions](../03_cs_core/transactions_and_storage_engines.md) are concurrency control for stored data. A lost update happens there too.
- **Distributed systems.** Many machines racing is the same problem without a shared lock. See [queues and events](../04_software_engineering/queues_and_events.md).

## Choices and trade-offs

| Model | Gives you | Costs you |
|---|---|---|
| Threads and locks | Direct, fast sharing | Races and deadlocks that hide until production |
| Async/await | Very many connections cheaply | One blocking call stalls all; `async` spreads through the codebase |
| Processes | Isolation and parallelism | Data must be copied between them; more memory |
| Channels and actors | Clear ownership, fewer locks | Queues that fill up, harder to trace a request |
| No shared state (split the data) | Scales and is easy to reason about | Only works when the pieces are independent |

Start with the last row if you can. Most parallel speed comes from work that never needs to talk.

## Common mistakes

1. **Blocking inside async code.** `time.sleep`, a synchronous database driver or a heavy loop stops the whole loop. Use the async version, or move the work with `asyncio.to_thread` or a process pool.
2. **Forgetting to await, or losing a task.** A coroutine that is never awaited does not run. A task that nobody holds can fail unnoticed. Prefer task groups.
3. **Locking writes but not reads.** A reader can then see half of an update.
4. **Holding a lock during I/O.** Everyone else waits for your network.
5. **Unlimited concurrency.** Ten thousand simultaneous calls can knock over the service you depend on. Limit with a semaphore or a fixed pool.
6. **Fixing a race with `sleep`.** It changes the odds, not the bug.

## What strong engineers know

- **Passing [tests](../04_software_engineering/testing.md) prove little about races.** The bad interleaving may need one run in a million. Run race detectors (ThreadSanitizer, `go test -race`), stress the code, and reason about which lock protects which data. [Debugging](debugging.md) covers how to chase a failure that will not repeat.
- **Every queue needs a limit.** An unbounded queue turns overload into growing delay and then a crash. A bounded one pushes back on the sender, which is called **backpressure**.
- **Cancellation and timeouts are the hard part.** Starting tasks is easy. Deciding what happens when one fails, the user leaves or a deadline passes is the real design. Structured concurrency, where child tasks cannot outlive their parent block, makes this manageable.
- **Contention can make more threads slower.** Cores that fight over one lock, or even over neighbouring bytes in one cache line, spend their time passing ownership around. Measure before adding threads.
- **The easiest race to fix is the one designed away.** Immutable data, one owner per item and idempotent operations (safe to repeat) remove whole families of bugs.

## Practice

1. **Remove the barrier (1 hour).** Let four threads deposit 1 a million times each without a lock, several runs. *Done when* you can explain your results, whether or not you saw a loss, and the locked version is always exact.
2. **Bounded crawler (3 hours).** With `asyncio`, process 100 fake requests of seeded random length, at most 10 at a time, with a timeout on each. *Done when* slow ones are cancelled and counted, and no more than 10 ever run together.
3. **Bank transfers (3 hours).** Many threads move money between 20 accounts, one lock per account. *Done when* it never deadlocks and the total is unchanged after 100,000 transfers.

## Check yourself

<details><summary>1. Your Python program does heavy arithmetic. You add four threads to the standard build and it is no faster. Why?</summary>

The GIL lets one thread run Python code at a time. Use processes, a library that releases the lock, or the free-threaded build after measuring it.
</details>

<details><summary>2. Can single-threaded async code have a race condition?</summary>

Yes. If you read a value, `await`, then write it back, another task can change it during the await. Only the code between two awaits is uninterrupted.
</details>

<details><summary>3. Why does taking locks in a fixed order prevent deadlock?</summary>

A circle of waiting would need someone to hold a later lock while waiting for an earlier one, which the rule forbids.
</details>

<details><summary>4. 10% of a job is serial. What is the best possible speed-up on any number of cores?</summary>

Ten times, because the serial tenth still takes its full time.
</details>

<details><summary>5. What does backpressure prevent?</summary>

A fast producer piling up work faster than the consumer can handle it, which would grow memory and delay without limit.
</details>

## Watch and read

- [Concurrency is not Parallelism](https://www.youtube.com/watch?v=oV9rvDllKEg), Rob Pike. The difference, built up with Go channels.
- [Keynote on Concurrency](https://www.youtube.com/watch?v=9zinZmE3Ogk), Raymond Hettinger, PyBay 2017. Threads, processes and async in Python, with live examples.
- [Build Your Own Async](https://www.youtube.com/watch?v=Y4Gt3Xjd7G8), David Beazley. An event loop written from nothing.
- [Tackling Concurrency Bugs with TLA+](https://www.youtube.com/watch?v=_9B__0S21y8), Hillel Wayne. Checking a design for races before writing code.

## Sources

Checked December 2026.

- [Python: free-threading guide](https://docs.python.org/3/howto/free-threading-python.html) (GIL behaviour, overhead)
- [PEP 779: supported status for free-threaded Python](https://peps.python.org/pep-0779/)
- [What's new in Python 3.14](https://docs.python.org/3/whatsnew/3.14.html) (`concurrent.interpreters`)
- [Python: coroutines and tasks](https://docs.python.org/3/library/asyncio-task.html) (`TaskGroup`)
- [Python: threading](https://docs.python.org/3/library/threading.html) (locks, barriers)

_Last reviewed: 2026-12_
