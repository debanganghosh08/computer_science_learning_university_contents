# Debugging as a method

> Debugging is finding the difference between what you believe the program does and what it does. A method finds it faster than guessing.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 30 minutes | [Linux and the shell](linux_and_the_shell.md), [Git](git.md) | [FND101](../../01_year_1_foundations/semester_1/FND101_programming_i_computational_thinking_with_python/README.md), [FDE402](../../03_majors/forward_deployed_engineering/year_4/FDE402_debugging_and_operating_in_customer_environments/README.md) |

## What it is and why it exists

A student's program prints the wrong total. They add a `+1` somewhere. Now the test passes and a different input breaks. They change something else. An hour later the code is worse and nobody knows why it was ever wrong.

The other way is slower for five minutes and faster for the whole hour: make the failure happen on demand, find the exact place where a correct value becomes wrong, explain why, and only then change the code.

Three words are worth keeping apart:

- **Defect:** the mistake in the code.
- **Bad state:** the first wrong value the running program holds because of it.
- **Failure:** what somebody finally sees.

```mermaid
flowchart LR
    D["defect: a wrong line of code"] --> S["bad state: a wrong value appears"]
    S -->|"passes through other code"| S2["more wrong values"]
    S2 --> F["failure: crash or wrong output"]
    F -.->|"debugging walks backwards"| D
```

The crash is often far from the defect. Fixing the place where it crashed, for example by adding an `if value is None: return`, hides the problem and lets the bad state travel further.

## How it works

```mermaid
flowchart TD
    R["Reproduce it on demand"] --> O["Observe: read the whole error and the logs"]
    O --> N["Narrow: halve the input, the code or the history"]
    N --> H["State one hypothesis that could be wrong"]
    H --> T["Run one experiment that tests it"]
    T -->|"disproved"| N
    T -->|"confirmed"| X["Fix the cause"]
    X --> K["Add a test, look for the same mistake elsewhere"]
```

### 1. Reproduce

Write down the exact input, version, configuration and steps. Then make it smaller and automatic: ideally one command that fails every time. Without this you cannot tell whether a change fixed anything.

If it fails only sometimes, look for what varies: timing between threads, random numbers, data order, the clock, leftover files. Run it in a loop, fix the random seed and record the inputs of the failing runs.

### 2. Read what the program told you

A **stack trace** lists the chain of calls that led to the error. In Python read the last line first (the kind of error), then walk up to the lowest frame that is your code. Read the message slowly. A surprising number of bugs are explained in it.

Then ask: **what changed?** A deployment, a dependency, a setting, new data, more traffic.

### 3. Hypothesise and test

"It is probably the cache" is not yet useful. "The cache returns the old price because the key ignores the currency" can be proved wrong in one experiment. Change **one** thing at a time, and write down what you expected and what you saw.

### Tools for seeing inside

| Tool | Answers | Reach for it when |
|---|---|---|
| Print or log lines | What was the value, in what order? | Many runs, distributed or timing-sensitive code |
| Debugger | What is everything right now? | You can reproduce it locally |
| Sanitizers | Where was memory misused first? | [C](c_language.md), C++ and similar |
| Core dump | What did the process look like when it died? | A crash you cannot reproduce |
| `strace` (Linux) | What did it ask the kernel for? | "File not found" with no file name, hangs |
| Profiler, traces, metrics | Where does the time go? | It is slow, not wrong. See [Observability](../05_cloud_and_operations/observability.md) |

A **debugger** pauses a running program so you can look around. In [Python](python.md), put `breakpoint()` on a line, or start with `python -m pdb app.py`. Then `n` steps over a line, `s` steps into a call, `c` continues, `w` shows the call chain and `p name` prints a value. Since Python 3.14, `python -m pdb -p PID` can attach to a process that is already running.

For C and C++:

```bash
gcc -g -O0 app.c -o app     # -g keeps names and line numbers
gdb ./app                   # then: break total, run, bt, next, print x, watch count
```

A **watchpoint** (`watch count`) stops the program whenever a value changes. It answers "who is overwriting this?" without knowing where to look.

A **core dump** is a copy of a process's memory, saved when it crashes. On Linux it needs a non-zero size limit (`ulimit -c`) or a collector such as `systemd-coredump`. Open it with `gdb ./app core`, or with `coredumpctl`, and type `bt`. A dump can contain passwords and personal data, so treat it as sensitive.

`strace -f -p PID` prints the system calls of a running process. It slows the process down, so be careful in production.

### Rubber duck

Explain the code line by line to a colleague, or to a toy duck on your desk. You must say what each line *does*, not what you meant it to do, and the gap often appears mid-sentence.

## Worked example

### A bisect helper

If something worked before and fails now, do not read all the changes. Halve them. The same search works for commits, releases, configuration lines or rows of data.

```python
def first_bad(count, is_bad):
    """Items 0..count-1 look like: good, good, ..., bad, bad. Return (first bad index, tests run)."""
    low, high, tests = 0, count - 1, 0          # assumption: the last item is bad
    while low < high:
        middle = (low + high) // 2
        tests += 1
        if is_bad(middle):
            high = middle                       # the first bad one is here or earlier
        else:
            low = middle + 1                    # it is later
    return low, tests

for size, broke_at in [(16, 11), (1_000, 618), (1_000_000, 4)]:
    found, tests = first_bad(size, lambda commit: commit >= broke_at)
    print(f"{size:>9} commits: broke at {found}, found with {tests} tests")
```

Output:

```text
       16 commits: broke at 11, found with 4 tests
     1000 commits: broke at 618, found with 10 tests
  1000000 commits: broke at 4, found with 20 tests
```

`git bisect run ./check.sh` does this over your history: exit 0 means good, 1 means bad, 125 means "cannot test this commit, skip it". It assumes that once broken, it stays broken. With a flaky test, repeat the check several times per commit or the search will go to the wrong half.

### Shrinking a failing input

A file of 200 lines crashes the program. Which line matters? Remove chunks and keep the smaller input whenever it still fails.

```python
def total_price(lines):
    total = 0
    for line in lines:
        parts = line.split(",")
        total += int(parts[1])                  # assumes: name,price
    return total

def fails(lines):
    try:
        total_price(lines)
        return False
    except ValueError:                          # the same error we are hunting
        return True

def shrink(items, fails):
    runs, chunk = 0, len(items) // 2
    while chunk:
        start = 0
        while start < len(items):
            smaller = items[:start] + items[start + chunk:]
            runs += 1
            if fails(smaller):
                items = smaller                 # that chunk was not needed
            else:
                start += chunk
        chunk //= 2
    return items, runs

data = [f"item{i},{i}" for i in range(200)]
data[137] = "tea, masala,20"                    # a name with a comma in it

small, runs = shrink(data, fails)
print(f"{len(data)} lines shrunk to {small} in {runs} runs")
```

Output:

```text
200 lines shrunk to ['tea, masala,20'] in 16 runs
```

The one remaining line explains the bug: the name contains a comma, so `parts[1]` is not the price. The fix is a real CSV parser, and this line becomes a test.

## Where it is used

- **Everyday development**, where reading and testing code takes more time than typing it.
- **Production incidents.** There the first job is to stop the harm, by rolling back or switching a feature off, and to save the evidence. Root cause comes next.
- **Customer environments**, where you cannot attach a debugger and must work from logs, versions and careful questions.
- **Code review**, which is debugging done before the failure.

### Debugging code an AI wrote

Code from an AI assistant often looks finished: tidy names, comments, a test. That look tells you nothing about whether it is right, and you did not build the mental model that writing it would have given you.

1. **Read it before running it.** If you cannot explain a line, you cannot debug it. Ask for a smaller change.
2. **Check names that may not exist.** Methods, options and packages can be invented. A USENIX Security 2025 study of 16 code models found that at least 5.2% of packages suggested by commercial models, and 21.7% by open ones, did not exist. Attackers can register such names, so confirm a package is real and is the one you meant **before** installing it.
3. **Write the [test](../04_software_engineering/testing.md) from the requirement**, not from the code. A test produced alongside the code may assert the same wrong assumption.
4. **Look for silenced failures:** broad `except` blocks, default values that hide missing data, a check weakened so that a test passes.
5. **Try the edges:** empty input, duplicates, very large input, non-English text, two requests at once.
6. **Commit in small steps**, so that `git bisect` and `git revert` still work.
7. **When a fix fails twice, stop asking for a third.** Reproduce it yourself, find the bad state, and then you can give a precise instruction or fix it by hand.

## Choices and trade-offs

| Choice | Good | Bad |
|---|---|---|
| Print statements | Fast, works everywhere, shows order over time | You guess what to print, then rerun, then clean up |
| Debugger | See any value without editing | Pausing changes timing and can hide race conditions |
| Structured logs left in the code | Available when production fails | Cost money to store; must never contain secrets |
| Read the code | Finds design mistakes tools miss | You see what you expect to see |
| Restart or retry | Restores service quickly | Destroys the state you needed to learn from |

## Common mistakes

1. **Fixing before reproducing.** You cannot know whether the fix worked.
2. **Changing several things at once.** When it starts working you do not know why, and one change may add a new bug.
3. **Blaming the compiler or the library first.** It happens, but check your own code and assumptions before that.
4. **Trusting that the running code is your code.** Old builds, cached files, another environment. Print a version marker if in doubt.
5. **Catching and ignoring exceptions** to make the error message go away.
6. **Stopping at the first fix.** The same mistake is often copied elsewhere. Search for it.

## What strong engineers know

- **The hard part is finding where to look.** Every good technique is a way of cutting the search space in half: history, input, call chain, or the services between the user and the database.
- **Check the things you are sure about.** Long debugging sessions usually rest on one assumption nobody tested. When stuck, list your assumptions and verify each.
- **Make the next bug cheaper.** After the fix, ask why it took so long. A better error message, a request ID in the logs or an assertion near the defect pays back many times.
- **Failing early and loudly is a feature.** A check that stops at the first bad value shortens the chain from defect to failure to almost nothing.
- **Take notes during hard ones.** A short list of observations and disproved ideas stops you running the same experiment twice and lets someone else take over.

## Practice

1. **Debugger drill (30 min).** Put `breakpoint()` inside the `shrink` function and step through one round. *Done when* you can predict the value of `smaller` before printing it.
2. **Bisect a real history (1 hour).** Make a repository with 20 commits, break a test in one, and find it with `git bisect run`. *Done when* Git names the right commit without your help.
3. **Catch a memory bug (1 hour).** Write a C program that reads one element past an array, then run it under AddressSanitizer. *Done when* you can point to the line in the report that names the faulty access.

## Check yourself

<details><summary>1. A function crashes because a value is `None`. Why is `if value is None: return` rarely the fix?</summary>

The defect is wherever the `None` came from. Returning early hides the bad state, and the program carries on with a wrong result.
</details>

<details><summary>2. You have 500 commits between the last good release and the broken one. About how many builds will bisect need?</summary>

About nine, since 2 to the power 9 is 512.
</details>

<details><summary>3. The bug disappears when you run under a debugger. What does that suggest?</summary>

Timing or memory behaviour matters: a [race condition](concurrency_and_async.md), or undefined behaviour in a language such as C. Use logging, stress runs and sanitizers instead.
</details>

<details><summary>4. What makes a hypothesis useful?</summary>

It predicts something you can observe, so an experiment can prove it wrong.
</details>

<details><summary>5. An assistant suggests installing a library you have never heard of. What do you check first?</summary>

That it exists in the official registry, that it is the project you think it is (source, maintainers, age, downloads) and whether the standard library or an existing dependency already does the job.
</details>

## Watch and read

- [Debugging with the Scientific Method](https://www.youtube.com/watch?v=FihU5JxmnBg), Stuart Halloway. Hypotheses, experiments and notes. Start here.
- [Give me 15 minutes and I'll change your view of GDB](https://www.youtube.com/watch?v=PorfLSr3DDI), Greg Law, CppCon 2015.
- [Debugging Under Fire](https://www.youtube.com/watch?v=30jNsCVLpAE), Bryan Cantrill, GOTO 2017. Keeping a clear head during an outage.
- [Python debugger documentation](https://docs.python.org/3/library/pdb.html).

## Sources

Checked December 2026.

- [Python documentation: pdb](https://docs.python.org/3/library/pdb.html)
- [GDB manual: setting watchpoints](https://sourceware.org/gdb/current/onlinedocs/gdb.html/Set-Watchpoints.html)
- [core(5): core dump files](https://man7.org/linux/man-pages/man5/core.5.html)
- [strace(1)](https://man7.org/linux/man-pages/man1/strace.1.html)
- [git-bisect](https://git-scm.com/docs/git-bisect)
- [Spracklen et al., package hallucinations by code generating LLMs](https://arxiv.org/abs/2406.10279)

_Last reviewed: 2026-12_
