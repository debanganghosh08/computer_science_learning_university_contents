# Java, Kotlin and the JVM

> The Java Virtual Machine runs compiled bytecode, manages memory and compiles busy code while the program runs. Java and Kotlin are the two languages most often written for it.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 30 minutes | [How code runs](how_code_runs.md), [Type systems](type_systems.md) | [FND111](../../01_year_1_foundations/semester_2/FND111_programming_ii_object_oriented_and_typed/README.md), [SWE303](../../03_majors/software_engineering/year_3/SWE303_programming_languages_in_practice_go_rust/README.md), [MOB301](../../03_majors/mobile_engineering/year_3/MOB301_android_with_kotlin_and_jetpack_compose/README.md) |

## What it is and why it exists

A C compiler produces instructions for one kind of processor. The Java compiler produces **bytecode**: instructions for an imaginary machine. A real program, the **JVM** (Java Virtual Machine), runs that bytecode on your actual hardware. The same compiled file can run on a Linux server, a Windows laptop or a Mac.

Here is a method and the bytecode that `javac` produced for it, printed with the `javap -c` tool:

```java
static int add(int a, int b) {
    return a + b;
}
```

```text
static int add(int, int);
  Code:
       0: iload_0
       1: iload_1
       2: iadd
       3: ireturn
```

Load the first integer, load the second, add them, return the result.

The JVM also gives you **garbage collection** (memory is reclaimed for you), strong runtime checks (an array index out of range raises an exception) and very good tools for watching a running program. That mix is why it runs so much backend and business software.

**Kotlin** is a second language that compiles to the same bytecode. It can call Java code and be called by it. Google has treated Android development as Kotlin-first since 2019.

A new Java version appears every six months. Distributors keep some of them supported for years: these are the **LTS** (long-term support) releases, one every two years since 2021. As of December 2026 the newest LTS is Java 25, and the newest release is Java 27. The newest Kotlin release is 2.5.0.

## How it works

```mermaid
flowchart TD
    S["Main.java or Main.kt"] -->|"compiler"| B["class files (bytecode), usually packed in a jar"]
    B --> L["class loader: find and load a class when first needed"]
    L --> V["verify, prepare, resolve"]
    V --> I["interpreter runs the bytecode"]
    I -->|"method becomes hot"| J["JIT compiler turns it into machine code"]
    J --> M["processor"]
    I --> M
```

### Class loading

Classes are loaded **when the program first needs them**, not all at start-up. A **class loader** finds the bytes. The JVM then *links* the class (checks that the bytecode is safe, and prepares static fields) and *initialises* it (runs static initialisers). Loaders usually ask their parent loader first, so your code cannot accidentally replace `java.lang.String`.

```java
public class Main {
    static class Config {
        static { System.out.println("  (Config is being initialised)"); }
        static final String NAME = "shop";      // a compile-time constant
        static int port = 8080;                 // a normal static field
    }

    public static void main(String[] args) {
        System.out.println("start");
        System.out.println(Config.NAME);
        System.out.println("the constant was read without initialising Config");
        System.out.println(Config.port);
        System.out.println("loader of String: " + String.class.getClassLoader());
    }
}
```

Output:

```text
start
shop
the constant was read without initialising Config
  (Config is being initialised)
8080
loader of String: null
```

The constant was copied into the calling class at compile time, so reading it did not touch `Config`. `null` is how the built-in **bootstrap** loader shows itself.

### Interpreter and JIT

At first the JVM interprets bytecode. It counts which methods and loops run often. The **JIT** (just-in-time) compiler turns those hot spots into optimised machine code, using what it has observed about the running program. So a Java service is often slower for its first moments and faster afterwards. [How code runs](how_code_runs.md) compares this with other approaches.

### Memory and garbage collectors

Objects live on the **heap**. The collector finds objects that the program can no longer reach and reuses their space. Most objects die young, so collectors give new objects special treatment. See [Memory management](memory_management.md) for how tracing collection works.

You can choose the collector:

| Collector | Flag | Suits |
|---|---|---|
| Serial | `-XX:+UseSerialGC` | Small heaps, one processor |
| Parallel | `-XX:+UseParallelGC` | Batch jobs where total throughput matters and longer pauses are fine |
| G1 | `-XX:+UseG1GC` | The general default: keeps pauses short while staying efficient |
| ZGC | `-XX:+UseZGC` | Very short pauses, even on very large heaps, for some cost in throughput |

On Java 25 a small machine or container may get Serial instead of G1 by default. JDK 27 changed this so that G1 is the default everywhere. By default the maximum heap is a quarter of the physical memory the JVM detects, which surprises people who give a container 4 GB and expect Java to use it.

### Virtual threads

A classic Java thread is an operating system thread. They are expensive, so servers kept a pool of a few hundred. **Virtual threads** are managed by the JVM. When one waits on the network, the JVM sets it aside and runs another on the same operating system thread. You can create one for every task and write plain blocking code.

```java
import java.time.Duration;
import java.util.ArrayList;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;

public class Main {
    public static void main(String[] args) throws Exception {
        var tasks = new ArrayList<Future<Integer>>();
        try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
            for (int i = 1; i <= 10_000; i++) {
                int id = i;
                tasks.add(executor.submit(() -> {
                    Thread.sleep(Duration.ofMillis(100));   // stands in for a network call
                    return id;
                }));
            }
        }                                                   // close() waits for every task

        long total = 0;
        for (var task : tasks) total += task.get();
        System.out.println(tasks.size() + " tasks finished, sum = " + total);
    }
}
```

Output:

```text
10000 tasks finished, sum = 50005000
```

Run one after another, those waits would add up to 1,000 seconds. Here they overlap.

Virtual threads improve **throughput**, not speed. They do nothing for work that keeps the processor busy. Do not pool them. To protect a database that accepts only 20 connections, use a `Semaphore` with 20 permits. Before JDK 24, blocking inside a `synchronized` block could *pin* a virtual thread to its operating system thread. JDK 24 removed nearly all of that, though calls into native code can still pin.

## Worked example

**Records and sealed types.** A **record** is a short way to declare a class that only carries data: the constructor, accessors, `equals`, `hashCode` and `toString` are written for you. A **sealed** interface lists every type allowed to implement it. Together with pattern matching in `switch`, the compiler can check that you handled every case.

```java
public class Main {
    sealed interface Payment permits Card, Upi, Cash {}
    record Card(String lastFour, int rupees) implements Payment {}
    record Upi(String id, int rupees) implements Payment {}
    record Cash(int rupees) implements Payment {}

    static String receipt(Payment payment) {
        return switch (payment) {                     // no default: all cases are listed
            case Card(var lastFour, var rupees) -> "card ending " + lastFour + ": " + rupees;
            case Upi(var id, var rupees) when rupees > 1000 -> "large UPI from " + id + ": " + rupees;
            case Upi(var id, var rupees) -> "UPI from " + id + ": " + rupees;
            case Cash(var rupees) -> "cash: " + rupees;
        };
    }

    public static void main(String[] args) {
        Payment[] payments = {
            new Card("4242", 250), new Upi("asha@bank", 1500), new Cash(40)
        };
        for (Payment p : payments) System.out.println(receipt(p));

        System.out.println(new Cash(40));
        System.out.println(new Cash(40).equals(new Cash(40)));
    }
}
```

Output:

```text
card ending 4242: 250
large UPI from asha@bank: 1500
cash: 40
Cash[rupees=40]
true
```

Add a fourth record to `permits` and this `switch` stops compiling until you handle it. Without sealing, you would find the missing case in production.

The same idea in Kotlin, with its handling of missing values:

```kotlin
// Needs the Kotlin compiler
sealed interface Payment
data class Card(val lastFour: String, val rupees: Int) : Payment
data class Cash(val rupees: Int) : Payment

fun receipt(p: Payment): String = when (p) {
    is Card -> "card ending ${p.lastFour}: ${p.rupees}"
    is Cash -> "cash: ${p.rupees}"
}

data class Address(val city: String?)
data class User(val address: Address?)

// String cannot hold null; String? can, and the compiler makes you handle it
fun cityLength(user: User?): Int = user?.address?.city?.length ?: 0
```

`?.` stops and yields `null` if the left side is `null`. `?:` supplies a fallback. A value that comes from Java code may have unknown nullness, so Kotlin lets it through unchecked. Be careful at that border.

Kotlin also has **coroutines**, functions that can suspend without blocking a thread. They solve a similar problem to virtual threads in a different way: suspension is visible in the function's type. See [Concurrency and async](concurrency_and_async.md).

### Build tools

Real projects have many files and many libraries, so a build tool compiles, tests, packages and downloads dependencies.

- **Maven** describes the project in `pom.xml` and runs fixed phases in order: `compile`, then `test`, `package`, `verify` and so on. Running a phase runs those before it.
- **Gradle** describes the build in a Kotlin or Groovy script as a graph of tasks. It is more flexible, and is the standard choice for Android.

Use the wrapper script (`mvnw` or `gradlew`) that a project ships with, so everyone builds with the same version.

## Where it is used

- **Backend services** in banks, shops and governments, often with Spring Boot or similar frameworks.
- **Android apps**, mostly Kotlin today with a great deal of older Java.
- **Data systems.** Apache Kafka and Apache Spark run on the JVM.
- **Other languages.** Clojure, for example, compiles to JVM bytecode and uses Java libraries.

## Choices and trade-offs

| Choice | Gains | Costs |
|---|---|---|
| Java | Huge ecosystem, stable, easy to hire for | More words than some newer languages |
| Kotlin | Shorter code, null safety, coroutines | A second compiler and toolchain to keep updated |
| JIT on the JVM | Excellent long-running speed | Warm-up time and more memory |
| Ahead-of-time native image | Fast start, small footprint | Slower builds, extra care with reflection |
| [Go](rust_and_go.md) | Small binaries, quick start | Fewer language features, smaller enterprise ecosystem |

The JVM fits services that run for hours or days. For a command line tool that must start instantly, or a function that runs briefly, its warm-up is a real cost.

## Common mistakes

1. **Comparing strings or boxed numbers with `==`.** In Java it compares identity, not content. Use `equals`.
2. **Overriding `equals` without `hashCode`.** Objects then vanish inside a `HashMap`. Records do both correctly.
3. **Mutable keys.** Changing a field used by `hashCode` after insertion loses the entry.
4. **Pooling virtual threads.** It defeats their purpose. Limit the scarce resource instead.
5. **Swallowing exceptions** with an empty `catch`. At least log with the cause.
6. **Ignoring container memory.** Set `-XX:MaxRAMPercentage` on purpose and leave room for memory outside the heap: threads, metadata and native buffers.

## What strong engineers know

- **Memory use is more than the heap.** A container can be killed for using too much memory while the heap looks fine. Watch the whole process, not only `-Xmx`.
- **Allocation rate and lifetime matter more than GC flags.** Before tuning, profile with **JDK Flight Recorder**, which is built in. Allocating less, or keeping objects for less time, usually beats any flag.
- **Benchmarks lie on the JVM.** The JIT can remove work whose result is unused, and early runs measure the interpreter. Use JMH (the Java Microbenchmark Harness) for small measurements.
- **Read the thread dump.** `jstack` or `jcmd <pid> Thread.print` shows what each thread is waiting for. Many "the service is frozen" problems are answered in one dump.
- **Upgrading the JDK is often a cheap improvement.** Collectors and object layout get better between releases, for example compact object headers became the default in JDK 27. Test, then move from one LTS to the next without waiting years.

## Practice

1. **See the bytecode (30 min).** Compile a class with a loop and a `switch`, then run `javap -c` on it. *Done when* you can point to the instruction that jumps back to repeat the loop.
2. **A warm-up experiment (1 hour).** Time the same pure computation 20 times in one run and print each duration. *Done when* you can explain the difference between the first and last rounds.
3. **A small service (half a day).** Build an HTTP endpoint with the JDK's `com.sun.net.httpserver`, using a virtual thread per request and a `Semaphore` around a fake database. *Done when* 500 concurrent requests succeed while never more than 20 are inside the "database".

## Check yourself

<details><summary>1. What is the difference between the compiler javac and the JIT?</summary>

`javac` turns source code into bytecode before the program runs, and does little optimisation. The JIT turns hot bytecode into optimised machine code while the program runs.
</details>

<details><summary>2. A service is given 8 GB and no heap flags. Roughly what is its maximum heap?</summary>

About 2 GB, a quarter of the memory the JVM detects.
</details>

<details><summary>3. You switch a CPU-heavy image resizer to virtual threads. What improves?</summary>

Almost nothing. The limit is the number of processors. Virtual threads help when tasks spend their time waiting.
</details>

<details><summary>4. Why can a sealed interface make a `default` branch harmful?</summary>

With all cases listed, adding a new type causes a compile error where it is not handled. A `default` would silently swallow it.
</details>

<details><summary>5. Why can Kotlin code still throw a NullPointerException?</summary>

Through `!!`, through values arriving from Java whose nullness is unknown, through some initialisation order problems, or by throwing it explicitly.
</details>

## Watch and read

- [A JVM Does That?](https://www.youtube.com/watch?v=uL2D3qzHtqY), Cliff Click, Google Tech Talk. An older but clear tour of the services a JVM provides beyond running bytecode.
- [Coroutines and Loom behind the scenes](https://www.youtube.com/watch?v=zluKcazgkV4), Roman Elizarov. How Kotlin coroutines and virtual threads differ.
- [Java virtual threads guide](https://docs.oracle.com/en/java/javase/25/core/virtual-threads.html), Oracle.
- [Kotlin null safety](https://kotlinlang.org/docs/null-safety.html), the official page.

## Sources

Checked December 2026.

- [The Java Virtual Machine Specification, chapter 5: loading, linking and initializing](https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-5.html)
- [Java 25: virtual machine technology overview](https://docs.oracle.com/en/java/javase/25/vm/java-virtual-machine-technology-overview.html)
- [Java 25 GC tuning: available collectors](https://docs.oracle.com/en/java/javase/25/gctuning/available-collectors.html) and [ergonomics](https://docs.oracle.com/en/java/javase/25/gctuning/ergonomics.html)
- [Java 25: virtual threads](https://docs.oracle.com/en/java/javase/25/core/virtual-threads.html)
- [Java 25: sealed classes and interfaces](https://docs.oracle.com/en/java/javase/25/language/sealed-classes-interfaces.html)
- [Inside Java: performance improvements in JDK 24](https://inside.java/2025/03/19/performance-improvements-in-jdk24/) (virtual thread pinning)
- [Inside Java: JDK 27 is available](https://inside.java/2026/09/15/jdk-27-available/)
- [Adoptium: support roadmap](https://adoptium.net/support) (LTS releases)
- [Kotlin releases](https://kotlinlang.org/docs/releases.html) and [null safety](https://kotlinlang.org/docs/null-safety.html)
- [Android: Kotlin-first](https://developer.android.com/kotlin/first)
- [Maven: the build lifecycle](https://maven.apache.org/guides/introduction/introduction-to-the-lifecycle.html)
- [Apache Kafka quickstart](https://kafka.apache.org/quickstart) and [Apache Spark overview](https://spark.apache.org/docs/latest/) (Java requirements)
- [Clojure: hosted on the JVM](https://clojure.org/about/jvm_hosted)

_Last reviewed: 2026-12_
