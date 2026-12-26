# Operating systems: processes, threads and scheduling

> The program that shares one machine between many programs and stops them from damaging each other.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [From transistor to CPU](../01_history_and_hardware/transistor_to_cpu.md), [Linux and the shell](../02_programming/linux_and_the_shell.md) | [CS203](../../02_year_2_core_computer_science/semester_3/CS203_operating_systems/README.md) |

## What it is and why it exists

You are playing music, a browser has 30 tabs, and a build is compiling. The laptop may have 8 CPU cores, but hundreds of programs want to run. The music does not stutter, and a crashed tab does not take your editor with it.

That is the work of the operating system. Its core part, the **kernel**, does three jobs:

- **Share** the CPU, memory, disks and network between programs.
- **Protect** programs from each other and protect the machine from programs.
- **Hide** hardware details. Your code writes to a file. It does not care which make of SSD is inside.

The CPU helps with protection. It can run in at least two modes. In **kernel mode** code may touch any memory and any device. In **user mode** it may not. Your programs run in user mode. When they need something protected, such as reading a file, they ask the kernel through a **system call**, a controlled doorway into kernel mode.

## How it works

### A system call

```mermaid
sequenceDiagram
    participant P as Your program (user mode)
    participant K as Kernel (kernel mode)
    participant D as Disk
    P->>K: read(file, buffer, 4096)
    Note over K: Check the file is open and the buffer is yours
    K->>D: Ask for the block
    Note over K: Put this process to sleep, run another one
    D-->>K: Interrupt: data is ready
    K->>K: Copy data, mark the process ready
    K-->>P: Return number of bytes read
```

Two events move the CPU into the kernel besides system calls. An **interrupt** is a signal from hardware, such as a network card with a new packet or a timer ticking. An **exception** is caused by the running instruction, such as division by zero or touching memory that is not mapped.

The timer interrupt matters most. It guarantees that the kernel gets the CPU back even from a program stuck in an endless loop.

### Processes and threads

A **process** is a running program with its own private view of memory, its open files and its permissions. A **thread** is one path of execution inside a process. All threads of a process share its memory, and each has its own stack and register values.

| | Process | Thread |
|---|---|---|
| Memory | Private | Shared with sibling threads |
| A crash | Ends that process | Usually ends the whole process |
| Talking to others | Needs a kernel mechanism | Just read and write shared variables |
| Main risk | Overhead of communication | Race conditions |

A thread is always in one of a few states:

```mermaid
stateDiagram-v2
    state "Ready: waiting for a CPU" as R
    state "Running" as U
    state "Blocked: waiting for data, a lock or a timer" as B
    [*] --> R: created
    R --> U: scheduler picks it
    U --> R: time used up or preempted
    U --> B: makes a blocking call
    B --> R: the thing it waited for happens
    U --> [*]: exits
```

A **context switch** is the kernel saving one thread's registers and loading another's. If the two threads belong to different processes, the memory map changes too.

### Scheduling

The **scheduler** decides which ready thread runs next. It cannot make everyone happy. Running short jobs first gives a low average finish time. Switching often gives a quick first response but delays completion, and each switch costs something.

Linux uses priorities in layers. Real-time policies (`SCHED_FIFO`, `SCHED_RR`) and deadline scheduling (`SCHED_DEADLINE`) are for work with timing needs. Ordinary programs use `SCHED_OTHER`, where the **nice value** (-20 to 19) shifts their share: each step of difference changes the weight by a factor of about 1.25.

For ordinary programs, Linux began moving in version 6.6 from the Completely Fair Scheduler (CFS) to **EEVDF**, Earliest Eligible Virtual Deadline First. In simple words:

1. Track each task's **lag**: the CPU time it should have had by now minus what it got.
2. A task is **eligible** if its lag is zero or positive, meaning it is owed time.
3. Each eligible task has a **virtual deadline**, earlier for tasks that ask for short slices.
4. Run the eligible task with the earliest virtual deadline.

So a task that needs quick response can ask for short slices and get the CPU soon, without getting more CPU in total.

### Processes talking to each other

Processes cannot read each other's variables. **Inter-process communication** (IPC) goes through the kernel: pipes, sockets, signals, shared memory or message queues.

```python
import subprocess
import sys

counter = 10
child = "value = int(input()); value += 5; print(value)"
result = subprocess.run([sys.executable, "-c", child], input=str(counter),
                        capture_output=True, text=True, check=True)     # two pipes: in and out

print("child answered:", result.stdout.strip())
print("parent still has:", counter)
```

Output:

```text
child answered: 15
parent still has: 10
```

The child got a copy of the number, changed its own, and sent an answer back. On Linux a pipe is a buffer in the kernel, 65,536 bytes by default. A writer that fills it sleeps until the reader catches up. That is free backpressure.

### Boot

At power on, the chain is short:

1. **Firmware** (UEFI or older BIOS) checks the hardware and finds a boot device.
2. A **boot loader** such as GRUB loads the kernel into memory.
3. The **kernel** sets up memory and drivers and mounts the root file system.
4. It starts the first user-space process, **PID 1**. On most Linux distributions this is systemd, which starts every other service.

## Worked example

**A toy kernel.** Python generators can stand in for processes. `yield` plays the role of a system call: the program stops, the kernel does something, and later resumes it exactly where it was.

```python
def app(name, steps):
    total = 0
    for i in range(1, steps + 1):
        total += i                                  # ordinary work, no kernel needed
        yield ("write", f"{name} step {i}")         # "system call": ask the kernel
    yield ("exit", total)

def kernel(programs):
    ready = list(programs.items())                  # the run queue
    switches = 0
    value = {name: None for name in programs}       # what each call returns
    while ready:
        name, proc = ready.pop(0)
        switches += 1
        call, arg = proc.send(value[name])          # run until the next system call
        if call == "write":
            print(f"kernel: write for {name}: {arg!r}")
            value[name] = len(arg)
            ready.append((name, proc))              # back of the queue
        elif call == "exit":
            print(f"kernel: {name} exited with {arg}")
    print(f"context switches: {switches}")

kernel({"A": app("A", 3), "B": app("B", 1)})
```

Output:

```text
kernel: write for A: 'A step 1'
kernel: write for B: 'B step 1'
kernel: write for A: 'A step 2'
kernel: B exited with 1
kernel: write for A: 'A step 3'
kernel: A exited with 6
context switches: 6
```

A real kernel differs in one big way: it can take the CPU back by timer interrupt. This one only gets control when a program yields, which is called **cooperative** scheduling.

**Compare scheduling rules.** Three jobs arrive together and need 6, 2 and 4 units of CPU time.

```python
jobs = {"A": 6, "B": 2, "C": 4}                     # CPU time each needs; all arrive at time 0

def round_robin(order, quantum):
    queue, clock, first, done = [(n, jobs[n]) for n in order], 0, {}, {}
    while queue:
        name, left = queue.pop(0)
        first.setdefault(name, clock)
        run = min(quantum, left)
        clock += run
        if left > run:
            queue.append((name, left - run))
        else:
            done[name] = clock
    return first, done

for label, order, quantum in [("first come first served", "ABC", 99),
                              ("shortest job first", "BCA", 99),
                              ("round robin, slice 1", "ABC", 1)]:
    first, done = round_robin(order, quantum)
    wait = sum(first.values()) / len(jobs)
    finish = sum(done.values()) / len(jobs)
    print(f"{label:24} avg first run {wait:.2f}   avg finish {finish:.2f}")
```

Output:

```text
first come first served  avg first run 4.67   avg finish 8.67
shortest job first       avg first run 2.67   avg finish 6.67
round robin, slice 1     avg first run 1.00   avg finish 9.00
```

Round robin starts everyone soonest and finishes them latest. Shortest job first finishes soonest, but real schedulers do not know how long a job will run.

**The EEVDF idea.** Two tasks have equal weight. Task `a` asks for 1 tick at a time. Task `B` asks for 4.

```python
from fractions import Fraction as F

class Task:
    def __init__(self, name, request):
        self.name, self.request = name, request     # request = slice the task asks for
        self.eligible_at = F(0)                     # virtual time when it is owed CPU again
        self.deadline = F(request)
        self.ran = 0

def schedule(tasks, ticks):
    virtual, clock, timeline = F(0), 0, []
    while clock < ticks:
        eligible = [t for t in tasks if t.eligible_at <= virtual]          # lag >= 0
        t = min(eligible, key=lambda t: (t.deadline, t.name))              # earliest virtual deadline
        timeline.append(t.name * t.request)
        t.ran += t.request
        clock += t.request
        virtual += F(t.request, len(tasks))         # equal weights
        t.eligible_at += t.request
        t.deadline = t.eligible_at + t.request
    return timeline

tasks = [Task("a", 1), Task("B", 4)]
print(" ".join(schedule(tasks, 40)))
for t in tasks:
    print(f"{t.name}: asks for {t.request} ticks at a time, got {t.ran} of 40 ticks")
```

Output:

```text
a BBBB a a a a BBBB a a a a BBBB a a a a BBBB a a a a BBBB a a a
a: asks for 1 ticks at a time, got 20 of 40 ticks
B: asks for 4 ticks at a time, got 20 of 40 ticks
```

Both got half the CPU. The short-slice task got it in small, frequent pieces. This is a teaching model: the real scheduler also handles weights, sleeping tasks and many CPUs.

## Where it is used

- **Web servers** choose between a thread per request, an event loop on a few threads, or worker processes. Each choice is a bet about context switches and blocking calls.
- **Containers** are ordinary processes with limits and a restricted view. See [Docker and containers](../05_cloud_and_operations/docker_and_containers.md).
- **Language runtimes** run their own schedulers on top of the kernel's. Go multiplexes many goroutines onto a few threads, so a blocked goroutine need not block a thread.
- **Phones** kill background apps to free memory and save battery, which is why mobile apps must save state early.
- **Real-time devices** such as motor controllers need a promise about worst-case delay, not average speed. See [Embedded systems and IoT](../09_specialist_fields/embedded_and_iot.md).

## Choices and trade-offs

| Way to run many tasks | Gives you | Costs you |
|---|---|---|
| One process per task | Strong isolation, simple failure | More memory, IPC needed |
| One thread per task | Shared data, familiar blocking code | Races, stack memory per thread |
| Event loop (async) | Thousands of waiting connections cheaply | One slow computation stalls all |
| User-level threads (goroutines, virtual threads) | Simple code at high concurrency | A runtime between you and the kernel to understand |

Start with the simplest model that meets the load. Add complexity when a measurement shows you need it. The details are in [Concurrency, parallelism and async](../02_programming/concurrency_and_async.md).

## Common mistakes

1. **Thinking more threads means more speed.** CPU-bound work cannot go faster than the number of cores. Extra threads only add switching.
2. **Ignoring return values of system calls.** A `write` or `read` may move fewer bytes than you asked for. Loop until done.
3. **Using `kill -9` first.** `SIGKILL` cannot be caught, so the program cannot flush files or finish requests. Send `SIGTERM` and wait.
4. **Leaving zombies.** A finished child stays in the process table until its parent collects the exit status with `wait`. Killing the zombie does nothing. Fix the parent.
5. **Calling `fork` in a multithreaded program and then doing real work.** Only the calling thread exists in the child, but locks held by the others are copied still locked. Call `exec` straight away.

## What strong engineers know

- **The hidden cost of a switch is cold memory.** Saving registers is quick. The new thread then finds the caches and address-translation cache full of someone else's data. This is why a design that switches less can win by far more than the switch time suggests.
- **Linux load average is not CPU usage.** It counts tasks that are ready to run and also tasks in uninterruptible sleep, usually waiting for disk. A load of 20 with idle CPUs points at storage, not at a need for more cores.
- **A CPU limit can cause delays on an idle machine.** Container limits are enforced as a quota per period, 100 ms by default. A multithreaded service can spend its quota early in the period and then wait, which shows up as slow tail latency while average CPU looks low.
- **System calls are a design cost.** Writing a million lines one call at a time means a million trips into the kernel. Buffering and batching are among the cheapest speed wins, and `strace -c` on Linux shows where the calls go.
- **Blocking is a property of the whole stack.** One hidden blocking call, such as a DNS lookup or a disk read, can freeze an event loop that serves thousands of users. Good engineers know which of their library calls can block.

## Practice

1. **Extend the toy kernel (45 min).** Add a `("sleep", ticks)` call, so a process leaves the run queue and returns later. *Done when* two sleepers with different delays wake in the right order.
2. **Watch a real program (30 min, Linux).** Run `strace -c ls` and `strace -f -e trace=%process,/pipe,/dup bash -c 'ls | wc -l'`. *Done when* you can name the calls that created the processes and connected the pipe.
3. **Add arrival times (2 hours).** Give the scheduler simulation jobs that arrive at different times and add preemptive shortest remaining time first. *Done when* your table shows one case where a long job waits far longer than under round robin.

## Check yourself

<details><summary>1. Why does user mode exist? Could a friendly program not just be careful?</summary>

Protection must not depend on every program being correct and honest. With user mode, a bug or an attack in one program cannot overwrite the kernel or another process, because the CPU itself refuses.
</details>

<details><summary>2. A program reads a file that is not cached. Which states does its thread pass through?</summary>

Running, then blocked while the disk works, then ready when the interrupt arrives, then running again when the scheduler picks it.
</details>

<details><summary>3. Your server uses one thread for all connections and one request computes for two seconds. What happens to the others?</summary>

They wait. An event loop switches only when a task gives control back. Move the computation to another thread or process, or break it into pieces.
</details>

<details><summary>4. In EEVDF, how can a task get faster response without getting more CPU time?</summary>

By asking for a shorter slice. Its virtual deadline comes sooner, so it is picked earlier when eligible. Its lag still limits how much it can take in total.
</details>

<details><summary>5. A machine shows load average 16 on 8 cores, but CPU usage is 10%. What would you check?</summary>

Tasks stuck in uninterruptible sleep (state D), usually on slow or failing storage or a network file system. `ps` shows the state, and disk latency tools show the cause.
</details>

## Watch and read

- [The UNIX Operating System](https://www.youtube.com/watch?v=tc4ROCJYbm0), AT&T Bell Labs, 1982. Kernel, shell and pipes explained by the people who built them.
- [Go scheduler: implementing a language with lightweight concurrency](https://www.youtube.com/watch?v=-K11rY57K7k), Dmitry Vyukov. How a scheduler is designed, one problem at a time.
- [It's time for operating systems to rediscover hardware](https://www.youtube.com/watch?v=36myc8wQhLo), Timothy Roscoe, OSDI and ATC 2021 keynote. Advanced: what kernels miss on modern chips.
- [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/), Remzi and Andrea Arpaci-Dusseau. A free book, and the best next step.

## Sources

Checked December 2026.

- [Linux kernel documentation: EEVDF scheduler](https://docs.kernel.org/scheduler/sched-eevdf.html) (version 6.6, lag, eligibility, virtual deadlines, slice requests)
- [sched(7)](https://man7.org/linux/man-pages/man7/sched.7.html) (policies, nice values and the 1.25 factor)
- [strace(1)](https://man7.org/linux/man-pages/man1/strace.1.html) (trace filters)
- [pipe(7)](https://man7.org/linux/man-pages/man7/pipe.7.html) (pipe capacity)
- [boot(7)](https://man7.org/linux/man-pages/man7/boot.7.html) (boot stages)
- [fork(2)](https://man7.org/linux/man-pages/man2/fork.2.html) (copy on write, threads after fork)
- [proc_loadavg(5)](https://man7.org/linux/man-pages/man5/proc_loadavg.5.html) (what load average counts)
- [Linux kernel documentation: CFS bandwidth control](https://docs.kernel.org/scheduler/sched-bwc.html) (quota, period, throttling)

_Last reviewed: 2026-12_
