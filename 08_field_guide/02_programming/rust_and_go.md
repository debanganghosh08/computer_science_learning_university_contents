# Rust and Go: two modern systems languages

> Both compile to native programs and both take concurrency seriously. Go aims to keep the language small. Rust aims to catch memory and data-race bugs before the program runs.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 30 minutes | [Memory management](memory_management.md), [Concurrency and async](concurrency_and_async.md) | [SWE303](../../03_majors/software_engineering/year_3/SWE303_programming_languages_in_practice_go_rust/README.md) |

## What it is and why it exists

[C](c_language.md) gives speed and control, and leaves memory safety to you. Java and Python are safer, and bring a large runtime. Go and Rust are two newer answers to the question "can we have most of both?"

- **Go** has a garbage collector, very cheap threads called goroutines, a small feature set and fast builds. The design goal is code that a large team can read easily.
- **Rust** has no garbage collector. The compiler tracks who owns each value and who is allowed to use it. Code that breaks the rules does not compile.

The difference shows in one habit. In Go you say what you want to happen and let the runtime handle memory. In Rust you also say how long each value lives and who may change it.

As of December 2026 the current releases are Go 1.27 and Rust 1.101. Rust also has **editions**, opt-in sets of language changes. The 2024 edition arrived with Rust 1.85.

## How it works

The same small task in both: add up a list of price strings, and report a bad one instead of crashing.

```go
// Needs a Go toolchain
func total(prices []string) (int, error) {
    sum := 0
    for _, p := range prices {
        n, err := strconv.Atoi(strings.TrimSpace(p))
        if err != nil {
            return 0, fmt.Errorf("price %q: %w", p, err)
        }
        sum += n
    }
    return sum, nil
}
```

```rust
// Needs a Rust toolchain
use std::num::ParseIntError;

fn total(prices: &[&str]) -> Result<u32, ParseIntError> {
    let mut sum = 0;
    for p in prices {
        sum += p.trim().parse::<u32>()?;
    }
    Ok(sum)
}
```

Neither language uses exceptions for ordinary errors. A Go function returns an extra `error` value and the caller checks it. `%w` wraps the original error so that callers can still recognise it. A Rust function returns a `Result`, which is either `Ok(value)` or `Err(error)`. The `?` operator means "if this is an error, return it now". You cannot read the number inside a `Result` without dealing with the other case.

Both also have `panic`, meant for bugs and impossible states, not for a missing file.

### Go: goroutines, channels, interfaces

A **goroutine** is a function running concurrently, started with `go`. The Go runtime runs many goroutines on a few operating system threads. A goroutine starts with a stack of only a few kilobytes, so a server can have hundreds of thousands.

A **channel** is a typed queue between goroutines. Sending on a full channel waits, and receiving from an empty one waits. This lets one goroutine hand data to another instead of both touching it.

```mermaid
flowchart LR
    P["producer goroutine"] -->|"jobs channel"| W1["worker 1"]
    P -->|"jobs channel"| W2["worker 2"]
    P -->|"jobs channel"| W3["worker 3"]
    W1 -->|"results channel"| C["collector"]
    W2 -->|"results channel"| C
    W3 -->|"results channel"| C
```

An **interface** is a list of methods. A type satisfies it just by having those methods. It never declares that it does.

```go
type Notifier interface {
    Notify(message string) string
}

type Email struct{ Address string }

// Email never says "implements Notifier". Having the method is enough.
func (e Email) Notify(message string) string {
    return "email to " + e.Address + ": " + message
}
```

This keeps packages loosely joined: the code that uses a small interface can define it, next to where it is needed.

### Rust: ownership, borrowing, traits

Rust has three ownership rules. Each value has one **owner**. There is only one owner at a time. When the owner goes out of scope, the value is freed.

Assigning or passing a value usually **moves** it, and the old name can no longer be used. To use a value without taking it, you **borrow** it with a reference. At any moment you may have either any number of shared references (`&T`) or exactly one mutable reference (`&mut T`), never both.

```mermaid
stateDiagram-v2
    state "Owned by one name" as Owned
    state "Shared borrows: many readers" as Shared
    state "Mutable borrow: one writer" as Mutable
    state "Moved: old name is unusable" as Moved
    Owned --> Shared: take a shared reference
    Shared --> Owned: last reader finishes
    Owned --> Mutable: take a mutable reference
    Mutable --> Owned: writer finishes
    Owned --> Moved: assign or pass by value
    Owned --> [*]: owner leaves scope, memory freed
```

```rust
fn main() {
    let a = String::from("report");
    let b = a;                  // ownership moves from a to b
    // println!("{a}");         // would not compile: a was moved
    let length = measure(&b);   // lend b for reading
    println!("{b} {length}");
}

fn measure(s: &str) -> usize {
    s.len()
}
```

The compiler also checks that no reference outlives the value it points to. Together these rules keep use after free, double free and data races out of safe Rust code. They do not prevent deadlocks or logic errors.

A **trait** is Rust's version of an interface, and you implement it explicitly. An **enum** can carry different data in each variant, and `match` must cover every variant.

```rust
trait Notifier {
    fn notify(&self, message: &str) -> String;
}

enum Job {
    Resize { width: u32 },
    Delete(u64),
}

fn describe(job: &Job) -> String {
    match job {
        Job::Resize { width } => format!("resize to {width}"),
        Job::Delete(id) => format!("delete {id}"),
    }
}
```

Add a third variant and every `match` that forgot it becomes a compile error. That is very useful in a large codebase.

## Worked example

**The borrow rules, as a small checker.** The real compiler checks every path before the program runs. This model only walks a list of steps, but it applies the same two rules.

```python
class BorrowError(Exception):
    pass

class Checker:
    def __init__(self):
        self.loans = {}                      # live name -> list of (borrower, mutable)

    def let(self, name):
        self.loans[name] = []

    def live(self, name):
        if name not in self.loans:
            raise BorrowError(f"'{name}' was moved or never existed")
        return self.loans[name]

    def move(self, source, target):
        if self.live(source):
            raise BorrowError(f"cannot move '{source}' while it is borrowed")
        del self.loans[source]
        self.let(target)

    def borrow(self, name, borrower, mutable=False):
        loans = self.live(name)
        if loans and (mutable or any(m for _, m in loans)):
            raise BorrowError(f"'{name}': a mutable borrow must be the only borrow")
        loans.append((borrower, mutable))

    def end(self, borrower):
        for loans in self.loans.values():
            loans[:] = [loan for loan in loans if loan[0] != borrower]

c = Checker()
actions = {"let": c.let, "move": c.move, "read": c.borrow, "use": c.live, "end": c.end,
           "write": lambda name, who: c.borrow(name, who, mutable=True)}

for line in ["let a", "move a b", "use a", "read b r1", "read b r2", "write b w",
             "move b c", "end r1", "end r2", "write b w", "read b r3"]:
    op, *args = line.split()
    try:
        actions[op](*args)
        print(f"ok     {line}")
    except BorrowError as error:
        print(f"ERROR  {line}: {error}")
```

Output:

```text
ok     let a
ok     move a b
ERROR  use a: 'a' was moved or never existed
ok     read b r1
ok     read b r2
ERROR  write b w: 'b': a mutable borrow must be the only borrow
ERROR  move b c: cannot move 'b' while it is borrowed
ok     end r1
ok     end r2
ok     write b w
ERROR  read b r3: 'b': a mutable borrow must be the only borrow
```

**A worker pool.** This is the pipeline from the first diagram. Python's `queue.Queue` with a size limit behaves much like a buffered channel.

```python
import queue
import threading

jobs = queue.Queue(maxsize=2)        # full queue: the sender waits
results = queue.Queue()
STOP = object()

def worker():
    while (n := jobs.get()) is not STOP:
        results.put(n * n)

workers = [threading.Thread(target=worker) for _ in range(3)]
for t in workers:
    t.start()
for n in range(1, 10):
    jobs.put(n)
for _ in workers:
    jobs.put(STOP)                   # plays the part of close(jobs)
for t in workers:
    t.join()

squares = sorted(results.get() for _ in range(9))    # arrival order is not fixed
print(squares)
print("total:", sum(squares))
```

Output:

```text
[1, 4, 9, 16, 25, 36, 49, 64, 81]
total: 285
```

The same pool in Go:

```go
// Needs Go 1.25 or newer
package main

import (
    "fmt"
    "sync"
)

func main() {
    jobs := make(chan int, 2)
    results := make(chan int)
    var wg sync.WaitGroup

    for range 3 {
        wg.Go(func() {
            for n := range jobs { // ends when jobs is closed and empty
                results <- n * n
            }
        })
    }

    go func() {
        for n := 1; n <= 9; n++ {
            jobs <- n
        }
        close(jobs)
    }()

    go func() {
        wg.Wait()
        close(results) // only after every sender has finished
    }()

    total := 0
    for n := range results {
        total += n
    }
    fmt.Println(total)
}
```

And in Rust, with scoped threads that are guaranteed to finish before the block ends:

```rust
// Needs a Rust toolchain
use std::sync::mpsc;
use std::thread;

fn main() {
    let (tx, rx) = mpsc::channel();

    thread::scope(|s| {
        for worker in 0..3 {
            let tx = tx.clone();             // each thread owns its own sender
            s.spawn(move || {
                for n in (1..=9u64).skip(worker).step_by(3) {
                    tx.send(n * n).expect("receiver is alive");
                }
            });
        }
    });
    drop(tx);                                // last sender gone, so rx can end

    let total: u64 = rx.iter().sum();
    println!("{total}");
}
```

Notice where the discipline comes from. In Go you must remember who closes each channel. In Rust a channel closes when its last sender is dropped, and the compiler refuses to share a value between threads unless its type allows it.

## Where it is used

- **Go in cloud infrastructure.** Kubernetes is written in Go, and the language is common for network services and command line tools.
- **Rust in low-level work.** Firecracker, the small virtual machine monitor that AWS built for serverless workloads, is written in Rust.
- **Rust in the Linux kernel.** Maintainers ended its experimental status in December 2025.
- **Rust under other languages.** It suits extension modules for Python or JavaScript, because it needs no runtime of its own.

## Choices and trade-offs

| Question | Go | Rust |
|---|---|---|
| Time to become productive | Short | Longer, mostly learning ownership |
| Memory | Garbage collected, tuned with `GOGC` and `GOMEMLIMIT` | Freed at scope end, no collector pauses |
| Data races | Possible, found by the race detector at run time | Rejected by the compiler in safe code |
| Concurrency | Goroutines and channels built in | Threads in the standard library; `async` needs a runtime crate such as Tokio |
| Build speed | Fast | Slower, especially large clean builds |
| Good first fit | APIs, services, DevOps tooling | Engines, parsers, embedded, performance libraries |

For a typical web service with a team new to both, Go is usually the quicker path. Choose Rust when pauses, memory use or memory safety without a runtime are real requirements. If your team already runs well on Java, C# or [TypeScript](javascript_typescript.md) and has none of those problems, neither switch may pay off.

## Common mistakes

1. **Goroutines that never end.** A goroutine blocked forever on a channel is a leak. Give each one a way to stop, usually a `context` that can be cancelled.
2. **The nil interface trap.** Returning a nil pointer of a concrete type as an `error` gives a value that is *not* equal to `nil`. Return the literal `nil`.
3. **Ignoring errors with `_`.** The code compiles and fails quietly later.
4. **`unwrap()` everywhere in Rust.** It panics on an error. It suits tests and throwaway code, not a request handler.
5. **Cloning to silence the borrow checker.** Sometimes a copy is right. Often the design is asking who should own the data.
6. **Assuming safe Rust cannot deadlock.** It can. Lock order still matters.

## What strong engineers know

- **Ownership is a question in every language.** Who may change this, and when is it finished? Rust forces an answer, and engineers who learn it often write clearer Go, Java and Python afterwards.
- **A channel is not always better than a lock.** To protect one counter or a small map, a mutex is simpler. Use channels when work or ownership really moves from one place to another.
- **Run Go tests with `-race` in CI.** It finds only races that actually happen during the run, so it needs tests that exercise concurrent paths.
- **`unsafe` is a promise, not an escape.** Inside it, you guarantee what the compiler cannot check. Keep such blocks small, explain the guarantee in a comment and hide them behind a safe interface.
- **The compiler error is design feedback.** A long fight with lifetimes often means that two parts of the program both think they own something. Changing the data flow beats adding `Rc` or `Arc` until it compiles.

## Practice

1. **Extend the checker (45 min).** Add a `drop` action that frees a value, and reject dropping while borrowed. *Done when* `let a`, `read a r`, `drop a` prints an error.
2. **A concurrent link checker in Go (2 to 3 hours).** Read URLs from a file and check them with at most 10 goroutines, with a timeout per request. *Done when* `go test -race` is clean and a slow URL cannot hang the program.
3. **A word counter in Rust (2 to 3 hours).** Count words in a file given on the command line, returning `Result` everywhere. *Done when* a missing file prints a clear message and the code has no `unwrap`.

## Check yourself

<details><summary>1. Why can Rust free memory without a garbage collector?</summary>

Each value has exactly one owner, and the compiler knows where that owner goes out of scope. It inserts the cleanup at that point.
</details>

<details><summary>2. What happens if a Go program sends on a closed channel?</summary>

It panics. So the sending side should close the channel, and only when no more sends can happen.
</details>

<details><summary>3. You hold `let first = &items[0];` and then call `items.push(x)` before using `first`. Why does Rust reject it?</summary>

`push` needs a mutable borrow and `first` is a live shared borrow. The push could move the whole buffer to new memory, leaving `first` pointing at freed space.
</details>

<details><summary>4. A Go function returns `error`, the caller sees `err != nil`, yet the pointer inside is nil. How?</summary>

An interface holds a type and a value. A nil pointer stored in it still sets the type, so the interface itself is not nil.
</details>

<details><summary>5. Name one bug that the Rust compiler will not catch.</summary>

A deadlock, a wrong business rule, an integer used in the wrong unit, or a slow algorithm. Memory safety is not correctness.
</details>

## Watch and read

- [Crust of Rust: lifetime annotations](https://www.youtube.com/watch?v=rAl-9HwD858), Jon Gjengset. Builds a small string splitter to show why lifetimes exist.
- [Go Concurrency Patterns](https://www.youtube.com/watch?v=f6kdp27TYZs), Rob Pike, Google I/O 2012. Goroutines, channels and `select`. Older syntax details aside, the patterns hold.
- [Simplicity is Complicated](https://www.youtube.com/watch?v=rFejpH_tAHM), Rob Pike, dotGo 2015. Why Go leaves features out.
- [The Rust Programming Language](https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html). The free official book, starting at ownership.

## Sources

Checked December 2026.

- [Go release history](https://go.dev/doc/devel/release)
- [Go FAQ](https://go.dev/doc/faq) (errors, goroutine stacks, nil interfaces)
- [Effective Go](https://go.dev/doc/effective_go) (interfaces and channels; an older document, not actively updated)
- [Go data race detector](https://go.dev/doc/articles/race_detector)
- [Go GC guide](https://go.dev/doc/gc-guide)
- [sync.WaitGroup.Go](https://pkg.go.dev/sync#WaitGroup.Go)
- [Announcing Rust 1.101.0](https://blog.rust-lang.org/2026/12/24/Rust-1.101.0/)
- [Rust 2024 edition guide](https://doc.rust-lang.org/edition-guide/rust-2024/index.html)
- [The Rust book: references and borrowing](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html)
- [The Rust book: recoverable errors with Result](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html)
- [The Rust book: async and await](https://doc.rust-lang.org/book/ch17-00-async-await.html)
- [Tokio](https://tokio.rs/) (an async runtime)
- [std::thread::scope](https://doc.rust-lang.org/std/thread/fn.scope.html)
- [Go for cloud and network services](https://go.dev/solutions/cloud)
- [Firecracker](https://firecracker-microvm.github.io/)
- [LWN: the end of the kernel Rust experiment](https://lwn.net/Articles/1049831/)

_Last reviewed: 2026-12_
