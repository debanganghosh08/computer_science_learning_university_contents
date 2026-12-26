# Inside a modern CPU: pipelines, branch prediction and SIMD

> A modern core works on many instructions at once and guesses what comes next. Code that is easy to guess and easy to overlap runs fast.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 30 minutes | [Instruction sets and assembly](instruction_sets_and_assembly.md), [The memory hierarchy](memory_hierarchy.md) | [CS202](../../02_year_2_core_computer_science/semester_3/CS202_computer_architecture_and_systems_programming/README.md), [SWE305](../../03_majors/software_engineering/year_3/SWE305_concurrency_and_performance_engineering/README.md) |

## What it is and why it exists

The simple picture of a CPU is: fetch one instruction, finish it, fetch the next. Real processors stopped working that way long ago.

For years, each new chip ran at a higher clock speed, so old programs got faster for free. Around the mid-2000s that slowed sharply, because smaller transistors no longer brought a matching drop in power (the end of **Dennard scaling**). Designers turned to doing **more per cycle** and putting **more cores** on a chip.

So the same number of instructions can take very different amounts of time, depending on how well they fit the machine.

## How it works

### Pipelining

An instruction passes through several steps. A **pipeline** runs the steps for different instructions at the same time, like stations in a laundry: while one load dries, the next is washing.

```mermaid
flowchart LR
    F["Fetch"] --> D["Decode"]
    D --> X["Execute"]
    X --> M["Memory access"]
    M --> W["Write result"]
```

With five stages, five instructions are in flight, and ideally one finishes every cycle. Real pipelines are much deeper. A **hazard** is anything that stops the next instruction from moving:

- **Data hazard:** it needs a result that is not ready yet.
- **Control hazard:** a branch has not been decided, so the next address is unknown.
- **Structural hazard:** two instructions need the same circuit.

### Superscalar and out-of-order execution

A **superscalar** core starts several instructions in the same cycle. An **out-of-order** core also looks ahead and runs any instruction whose inputs are ready, even if an earlier one is still waiting for memory. It then **retires** them (makes their results official) in the original order, so the program cannot tell the difference.

```mermaid
flowchart TD
    FE["Front end: fetch and decode in program order"] --> W["Waiting window of instructions"]
    W -->|"inputs ready"| U1["integer unit"]
    W -->|"inputs ready"| U2["load and store unit"]
    W -->|"inputs ready"| U3["vector unit"]
    U1 --> R["Retire: commit results in program order"]
    U2 --> R
    U3 --> R
```

The limit is the **dependency chain**. If each step needs the previous result, no amount of extra hardware can overlap them.

### Branch prediction and speculation

A core cannot wait at every `if`. A **branch predictor** guesses the direction from past behaviour, and the core runs ahead on that guess. This is **speculative execution**. If the guess was right, the work is kept. If it was wrong, the work is thrown away and the pipeline refills. Agner Fog's measurements put that cost at roughly 15 to 25 cycles on common processors.

Predictors are very good at regular patterns, such as a loop that runs 1,000 times. They cannot learn what has no pattern.

### SIMD

**SIMD** means single instruction, multiple data. One instruction adds or compares a whole row of values held in a wide register. x86 has 128-bit (SSE), 256-bit (AVX) and on some chips 512-bit (AVX-512) registers. Arm has 128-bit Neon and the variable-length SVE. A 256-bit register holds eight 32-bit numbers.

Compilers can vectorise simple loops by themselves. They give up when iterations depend on each other or when pointers might overlap.

### Multicore and cache coherence

Each core has its own small caches. If two cores cache the same address and one writes it, the other's copy is stale. The hardware prevents this with a **coherence protocol**. A common teaching model is MESI, with four states for each cache line:

```mermaid
flowchart TD
    I["Invalid"] -->|"read, no other core has it"| E["Exclusive"]
    I -->|"read, another core has it"| S["Shared"]
    I -->|"write"| M["Modified"]
    E -->|"write"| M
    S -->|"write, other copies are invalidated"| M
    E -->|"another core reads"| S
    M -->|"another core reads"| S
    S -->|"another core writes"| I
    M -->|"another core writes"| I
    E -->|"another core writes"| I
```

Coherence keeps one address correct. It does not decide the order in which other cores see writes to different addresses. That is the **memory model**, and it is why threads need locks or atomics.

### Speculation and security

In 2018, researchers published **Spectre**. Speculative work is discarded logically, but it can leave traces, such as which data is now in the cache. The attack tricks a processor into speculating past a check and then measures timing to infer data it should not read. The lesson is that performance features can leak information.

The defences are layered: keep firmware, operating system, compiler and browser updated, keep the kernel's mitigations on, use the safe accessor functions in kernel code, and do not put secrets and untrusted code in the same process.

## Worked example

**Why sorted data can be faster.** A classic branch predictor keeps a 2-bit counter per branch: it has to be wrong twice before it changes its mind. The loop below runs `if v >= 128` over the same numbers in two orders.

```python
def numbers(count, seed=1):
    """A tiny pseudo-random generator, so every run gives the same data."""
    x = seed
    for _ in range(count):
        x = (x * 1103515245 + 12345) % 2**31
        yield (x >> 16) % 256

def mispredictions(outcomes):
    """2-bit saturating counter: 0,1 predict 'not taken'; 2,3 predict 'taken'."""
    state, wrong = 1, 0
    for taken in outcomes:
        wrong += (state >= 2) != taken
        state = min(state + 1, 3) if taken else max(state - 1, 0)
    return wrong

data = list(numbers(100_000))
for name, values in (("random order", data), ("sorted", sorted(data))):
    missed = mispredictions(v >= 128 for v in values)      # if v >= 128:
    print(f"{name:13s} {missed:6d} of {len(values)} mispredicted ({missed / len(values):.1%})")
print("alternating  ", mispredictions(i % 2 == 0 for i in range(100_000)), "mispredicted")
```

Output:

```text
random order   50061 of 100000 mispredicted (50.1%)
sorted             2 of 100000 mispredicted (0.0%)
alternating   100000 mispredicted
```

Real predictors also record recent history, so they learn an alternating pattern that fools this one. They still cannot learn random data. A real compiler may also replace such a branch with a conditional move, and then the order stops mattering.

**Out of order hides waiting.** In this toy model a load takes 4 cycles and the front end delivers one new instruction per cycle.

```python
# name: (cycles to finish, names it must wait for)
program = {
    "load a":   (4, []),
    "add b":    (1, ["load a"]),
    "load c":   (4, []),
    "add d":    (1, ["load c"]),
    "mul e":    (3, []),
    "sum":      (1, ["add b", "add d"]),
    "store":    (1, ["sum", "mul e"]),
}

def schedule(in_order):
    done, last_start = {}, -1
    for position, (name, (latency, needs)) in enumerate(program.items()):
        ready = max((done[n] for n in needs), default=0)     # data dependencies
        start = max(ready, position)                         # it cannot start before it is fetched
        if in_order:
            start = max(start, last_start + 1)               # nor overtake the one before
        last_start = start
        done[name] = start + latency
    return max(done.values())

print("in order:    ", schedule(True), "cycles")
print("out of order:", schedule(False), "cycles")
```

Output:

```text
in order:     14 cycles
out of order: 9 cycles
```

The in-order core stops at `add b` and makes everything behind it wait. The out-of-order core starts the second load during that wait.

**SIMD from C.** GCC and Clang let you declare a vector type. With suitable compiler settings the addition becomes one instruction.

```c
#include <stdio.h>
#include <stdint.h>

typedef int32_t v4 __attribute__((vector_size(16)));   /* four 32-bit lanes (GCC, Clang) */

int main(void) {
    int32_t a[16], b[16], c[16];
    for (int i = 0; i < 16; i++) { a[i] = i; b[i] = 100 * i; }

    int operations = 0;
    for (int i = 0; i < 16; i += 4) {
        v4 x = {a[i], a[i + 1], a[i + 2], a[i + 3]};
        v4 y = {b[i], b[i + 1], b[i + 2], b[i + 3]};
        v4 sum = x + y;                                  /* one operation, four additions */
        for (int k = 0; k < 4; k++) c[i + k] = sum[k];
        operations++;
    }
    printf("c[0]=%d c[5]=%d c[15]=%d\n", (int)c[0], (int)c[5], (int)c[15]);
    printf("16 additions in %d vector operations\n", operations);
    return 0;
}
```

Output:

```text
c[0]=0 c[5]=505 c[15]=1515
16 additions in 4 vector operations
```

## Where it is used

- **Databases and analytics engines** process columns in batches so that loops vectorise and branches stay predictable.
- **Video, audio, image and cryptography libraries** use SIMD, often written by hand.
- **Games and trading systems** arrange data and branches carefully to meet tight deadlines.
- **Numerical libraries** such as NumPy run their loops in compiled code, often with vector instructions, which is one reason an array operation beats a Python loop.
- **Cloud operators** weigh speculative execution mitigations against speed when they share machines between customers.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Branch | Cheap when predictable | Expensive when random |
| Branchless code (conditional move, arithmetic) | Steady cost | Always does both sides, can be harder to read |
| Auto-vectorisation | Speed with no extra code | Fragile: a small change can switch it off |
| SIMD intrinsics | Control over every lane | Separate code per CPU family |
| More threads | More cores in use | Coherence traffic, locks and harder bugs |
| Full security mitigations | Protection between programs | Some speed, depending on the workload |

## Common mistakes

1. **Guessing where time goes.** Profile first. Hardware performance counters (for example `perf stat` on Linux) report mispredictions and instructions per cycle.
2. **Benchmarking code the compiler removed.** If a result is never used, the loop may vanish. Use a benchmarking library that guards against this.
3. **Testing with tidy data.** Sorted or repeated test input can make branches look free when production data is mixed.
4. **Adding threads to a memory-bound loop.** The cores then wait for the same memory together.
5. **Turning off mitigations for speed on a shared or internet-facing machine.** The risk is not worth it without a careful review of what runs there.

## What strong engineers know

- **Latency and throughput are different numbers.** A core may start a new multiplication every cycle although each one takes several cycles. Independent work gets the throughput; a chain gets the latency.
- **Breaking a dependency chain is a real optimisation.** Summing into four partial totals and adding them at the end can be much faster than one total, because four chains run side by side. With floating point this can change the last digits, so the compiler will not do it unless you allow it.
- **Big-O is not the whole story.** A linear scan over a small contiguous array often beats a tree, because it is predictable, vectorisable and cache friendly. Measure at the sizes you actually have.
- **Instructions per cycle tells you which problem you have.** A low value suggests waiting for memory or mispredicting. A high value with slow code suggests you are simply doing too much work.
- **Microbenchmarks mislead.** Warm caches and a trained predictor make a small test look better than the same code inside a large program.

## Practice

1. **Improve the predictor (1 hour).** Add 4 bits of recent history that choose between 16 counters. *Done when* the alternating pattern has almost no mispredictions and random data still has about half.
2. **Break the chain (1 hour).** In C, sum a large `float` array with one accumulator, then with four, and time both with `-O2`. *Done when* you can explain the difference and why the two totals may differ slightly.
3. **Watch the counters (2 hours).** On Linux, sort and do not sort an array, then run `perf stat` on a branchy loop over it. *Done when* you can point to the misprediction count and say whether the compiler used a branch at all.

## Check yourself

<details><summary>1. Why can a random `if` inside a hot loop be slow?</summary>

The predictor is wrong often, and each wrong guess throws away the speculative work and refills the pipeline.
</details>

<details><summary>2. What does out-of-order execution not fix?</summary>

A chain where each instruction needs the result of the one before. There is nothing independent to run in the gap.
</details>

<details><summary>3. Why might the compiler refuse to vectorise a loop that adds two arrays into a third?</summary>

The pointers might overlap, so writing one element could change a later input. Telling the compiler they do not overlap (`restrict` in C) removes the doubt.
</details>

<details><summary>4. If caches are coherent, why do threads still need atomics or locks?</summary>

Coherence keeps each single address consistent. It does not make a read and a write one step, and it does not fix the order in which writes to different addresses become visible.
</details>

<details><summary>5. What is the general idea behind Spectre?</summary>

Work done on a wrong guess is discarded, but it can change what is in the cache. Timing those changes can reveal information, so discarded work is not always invisible.
</details>

## Watch and read

- [Going nowhere faster](https://www.youtube.com/watch?v=2EWejmkKlxs), Chandler Carruth, CppCon 2017. Live profiling of tiny loops, showing how the processor surprises you.
- [A crash course in modern hardware](https://www.youtube.com/watch?v=OFgxAFdxYAQ), Cliff Click, Devoxx. Pipelines, speculation and memory explained for programmers.
- [Agner Fog: optimizing software in C++](https://www.agner.org/optimize/optimizing_cpp.pdf). A free, detailed guide.

## Sources

Checked December 2026.

- [Hennessy and Patterson, talk abstract on the new golden age for architecture](https://web.stanford.edu/class/ee380/Abstracts/181010.html) (end of Dennard scaling)
- [Agner Fog: the microarchitecture of Intel, AMD and VIA CPUs](https://www.agner.org/optimize/microarchitecture.pdf) (prediction and misprediction cost)
- [Kocher and others: Spectre attacks, 2018](https://arxiv.org/abs/1801.01203) (publication)
- [Linux kernel documentation: Spectre side channels](https://docs.kernel.org/6.17/admin-guide/hw-vuln/spectre.html) (mitigations)
- [Arm: Neon programming quick reference](https://developer.arm.com/community/arm-community-blogs/b/operating-systems-blog/posts/arm-neon-programming-quick-reference) (128-bit registers)
- [Intel: intrinsics for Advanced Vector Extensions](https://www.intel.com/content/www/us/en/docs/cpp-compiler/developer-guide-reference/2021-8/intrinsics-for-intel-advanced-vector-extensions.html) (256-bit vectors)

_Last reviewed: 2026-12_
