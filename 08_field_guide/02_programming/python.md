# Python for professionals

> The handful of ideas that turn "I can write Python" into code that other people can run, read and trust.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Programming paradigms](paradigms.md) | [FND101](../../01_year_1_foundations/semester_1/FND101_programming_i_computational_thinking_with_python/README.md), [DSC303](../../03_majors/data_science/year_3/DSC303_data_wrangling_at_scale_pandas_polars_and_spark/README.md) |

## What it is and why it exists

Python is a general-purpose language that favours readability. It is dynamically typed: values have types, names do not. It runs scripts, web services, data analysis and most machine learning work, often by directing fast libraries written in C, C++ or Rust.

Beginners learn statements. Professionals learn the **rules underneath**: how names refer to objects, how your classes plug into the language, how to stream data without loading it all, and how to make a project run the same way on another machine.

As of December 2026 the latest release line is 3.15. Versions 3.11 to 3.15 still receive at least security fixes. 3.10 reached end of life in October 2026.

## How it works

### Names and objects

Everything is an object. A variable is not a box holding a value; it is a **name tied to an object**. Assignment never copies.

```mermaid
flowchart LR
    A["name a"] --> L["list object [1, 2]"]
    B["name b (after b = a)"] --> L
    C["name c (a copy of a)"] --> K["another list [1, 2]"]
```

So `b.append(3)` is visible through `a`. `==` asks whether two objects are equal. `is` asks whether they are the same object; keep it for `None`.

Objects are **mutable** (list, dict, set, most class instances) or **immutable** (int, str, tuple, frozenset). Only immutable, hashable values should be dictionary keys.

### The data model

Python's operators and built-in functions call methods with double underscores, often called **dunder** methods. `len(x)` calls `__len__`, `a + b` calls `__add__`, `for` calls `__iter__`. Implement them and your objects work with the whole language. For plain records, `@dataclass` writes `__init__`, `__repr__` and `__eq__` for you.

### Iterators and generators

An **iterable** can hand out an **iterator**, which yields one item at a time until it raises `StopIteration`. A function with `yield` is a **generator**: it produces items on demand and pauses between them.

```mermaid
sequenceDiagram
    participant F as for loop
    participant G as generator
    F->>G: next()
    G-->>F: yields item 1, then pauses
    F->>G: next()
    G-->>F: yields item 2, then pauses
    F->>G: next()
    G-->>F: StopIteration: the loop ends
```

This lets you process a file larger than memory, or stop early without doing the rest of the work.

### Decorators and context managers

A **decorator** is a function that takes a function and returns a replacement. `@retry(times=3)` above `def fetch` means `fetch = retry(times=3)(fetch)`. Use it for behaviour that surrounds many functions: retries, caching, logging, access checks.

A **context manager** pairs a setup with a guaranteed cleanup, used with `with`. Files, locks and database transactions should always be handled this way.

### Typing

Type hints describe intent. Python does not enforce them when running; a checker such as mypy or pyright does. Since 3.12, generic functions have a short syntax:

```python
def first[T](items: list[T]) -> T | None:        # needs Python 3.12+
    return items[0] if items else None
```

See [type systems](type_systems.md) for the ideas behind it.

### Projects and packaging with uv

Two projects on one machine may need different versions of a library, so each gets its own **virtual environment**. [uv](https://docs.astral.sh/uv/) is a fast tool that manages Python versions, environments and dependencies.

```bash
uv init shop-api && cd shop-api     # creates pyproject.toml and a starter layout
uv add httpx                        # records the dependency and installs it
uv add --dev pytest mypy            # tools needed only while developing
uv run pytest                       # runs inside the project's environment
uv sync --locked                    # in CI: fail if the lock file is out of date
```

`pyproject.toml` states what you need in broad terms. `uv.lock` records the exact versions chosen. Commit both to [Git](git.md). These commands run in a [shell](linux_and_the_shell.md) and need uv and network access. See [testing](../04_software_engineering/testing.md) for what to put in the tests.

A single-file script can carry its own dependencies, and `uv run script.py` will set them up:

```python
# /// script
# requires-python = ">=3.12"
# dependencies = ["rich"]
# ///
```

### Recent additions worth knowing

| Version | Feature | What it does |
|---|---|---|
| 3.14 | Template strings, `t"..."` | Keep the fixed text and the inserted values apart, so a library can escape them |
| 3.14 | Deferred annotations | Hints are evaluated only when asked for |
| 3.15 | `lazy import` | A module loads when first used, which speeds up start-up |
| 3.15 | `frozendict` | A read-only dictionary, hashable if its contents are |

The GIL, free threading and `asyncio` are on the [concurrency](concurrency_and_async.md) page. The bytecode and the experimental JIT are on [how code runs](how_code_runs.md).

## Worked example

**A class that behaves like a number.**

```python
from functools import total_ordering

@total_ordering
class Money:
    def __init__(self, paise):
        self.paise = paise

    def __repr__(self):                      # used by the shell, logs and lists
        return f"Money({self.paise})"

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self.paise == other.paise

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self.paise < other.paise

    def __hash__(self):                      # equal objects must hash equally
        return hash(self.paise)

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return Money(self.paise + other.paise)

prices = [Money(500), Money(250), Money(500)]
print(sorted(prices))
print(max(prices), len(set(prices)))
print(sum(prices, Money(0)))
```

Output:

```text
[Money(250), Money(500), Money(500)]
Money(500) 2
Money(1250)
```

`NotImplemented` tells Python "I do not know this type", so it can try the other operand or raise a clear `TypeError`. Money is held as whole paise, not as a float.

**A lazy pipeline.** Follow the order of the printed lines.

```python
def read_lines(text):
    for line in text.splitlines():
        print("  read:", line)
        yield line

def errors(lines):
    for line in lines:
        if line.startswith("ERROR"):
            yield line.split(" ", 1)[1]

LOG = "INFO boot\nERROR disk full\nINFO retry\nERROR timeout\nINFO done"

pipeline = errors(read_lines(LOG))       # nothing has run yet
print("pipeline built")
print("first:", next(pipeline))          # reads only as far as it must
print("rest:", list(pipeline))
print("again:", list(pipeline))          # a generator is used up after one pass
```

Output:

```text
pipeline built
  read: INFO boot
  read: ERROR disk full
first: disk full
  read: INFO retry
  read: ERROR timeout
  read: INFO done
rest: ['timeout']
again: []
```

**A decorator and a context manager.**

```python
import functools
from contextlib import contextmanager

def retry(times):
    def decorate(function):
        @functools.wraps(function)                 # keep the name and docstring
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return function(*args, **kwargs)
                except ConnectionError as error:
                    print(f"  attempt {attempt} failed: {error}")
                    if attempt == times:
                        raise
        return wrapper
    return decorate

replies = iter(["timeout", "timeout", "ok"])       # a fake, flaky service

@retry(times=3)
def fetch():
    reply = next(replies)
    if reply != "ok":
        raise ConnectionError(reply)
    return reply

@contextmanager
def transaction(name):
    print(f"begin {name}")
    try:
        yield
        print(f"commit {name}")
    except Exception as error:
        print(f"rollback {name}: {error}")
        raise

with transaction("order 1"):
    print("fetch returned", fetch())
print("name is still", fetch.__name__)

try:
    with transaction("order 2"):
        raise ValueError("card declined")
except ValueError:
    print("caller saw the error too")
```

Output:

```text
begin order 1
  attempt 1 failed: timeout
  attempt 2 failed: timeout
fetch returned ok
commit order 1
name is still fetch
begin order 2
rollback order 2: card declined
caller saw the error too
```

A real retry also waits longer after each failure, and only repeats operations that are safe to run twice.

**Five traps, each in two lines.**

```python
def add_tag(tag, tags=[]):                 # one list, created once, shared
    tags.append(tag)
    return tags

add_tag("a")
print("shared default:", add_tag("b"))

makers = [lambda: i for i in range(3)]     # each looks up i when called
print("late binding:  ", [f() for f in makers])
fixed = [lambda i=i: i for i in range(3)]  # each keeps its own value
print("bound early:   ", [f() for f in fixed])

grid = [[0] * 3] * 2                       # the same inner list twice
grid[0][0] = 9
print("aliased rows:  ", grid)

a = [1, 2]
b = [1, 2]
print("== and is:     ", a == b, a is b)
print("float:         ", 0.1 + 0.2 == 0.3, 0.1 + 0.2)
```

Output:

```text
shared default: ['a', 'b']
late binding:   [2, 2, 2]
bound early:    [0, 1, 2]
aliased rows:   [[9, 0, 0], [9, 0, 0]]
== and is:      True False
float:          False 0.30000000000000004
```

**Performance starts with the data structure.** Counting comparisons avoids noisy timing.

```python
class Key:
    comparisons = 0

    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        Key.comparisons += 1
        return self.value == other.value

    def __hash__(self):
        return hash(self.value)

keys = [Key(i) for i in range(1000)]
wanted = [Key(i) for i in range(0, 1000, 10)]       # 100 lookups

for label, container in (("list", list(keys)), ("set ", set(keys))):
    Key.comparisons = 0
    found = sum(key in container for key in wanted)
    print(f"{label}: found {found}, comparisons {Key.comparisons}")
```

Output:

```text
list: found 100, comparisons 49600
set : found 100, comparisons 100
```

A list is searched item by item. A set jumps almost straight to the answer using the hash. See [data structures](../03_cs_core/data_structures.md).

## Where it is used

- **Web services and APIs**, with frameworks such as Django and FastAPI.
- **Data work.** NumPy, pandas and Polars do the heavy loops in compiled code. See [dataframes](../06_data/dataframes.md).
- **Machine learning**, where Python describes the model and native code and GPUs do the arithmetic.
- **Automation and operations scripts**, thanks to a large standard library.
- **Teaching and research**, because a working idea takes few lines.

## Choices and trade-offs

| Need | Reach for | Cost |
|---|---|---|
| A simple record | `@dataclass` | No validation of values |
| Validated data from outside | Pydantic or similar | A dependency and some run time |
| A shape without inheritance | `typing.Protocol` | Checked by tools, not at run time |
| Fast numeric loops | NumPy, or a compiled extension | A second way of thinking, plus build tooling for your own extensions |
| Many network waits | `asyncio` | Every library in the path must be async |
| Parallel CPU work | Processes, or a measured free-threaded build | Data copying, or newer and less tested ground |

Python is a poor choice for code that must start in microseconds, run in very little memory or have predictable pauses. Write that part in another language and call it from Python.

## Common mistakes

1. **Mutable default arguments**, as above.
2. **Bare `except:`.** It catches `KeyboardInterrupt` and hides bugs. Catch the exceptions you can handle, and re-raise the rest.
3. **Installing packages into the system Python.** Projects then break each other. Use a virtual environment.
4. **Naming your file after a module.** A file called `random.py` next to your script shadows the standard one.
5. **Modifying a list while looping over it.** Items get skipped. Build a new list.
6. **Building SQL or shell commands with f-strings.** Pass parameters to the database driver, and pass arguments as a list to `subprocess.run`.
7. **Optimising by guesswork.** Run a profiler first. `cProfile` is built in, and 3.15 added a sampling profiler.

## What strong engineers know

- **Most speed comes from doing less, then from leaving the interpreter.** Fix the algorithm and the data structure first. Then push the hot loop into a built-in or a library that runs in compiled code. Tuning individual lines comes last.
- **Import time is part of the product.** A command-line tool that imports half the scientific stack feels broken. Check with `python -X importtime`.
- **Exceptions are part of the interface.** Define a few exception types for your library, raise them with context using `raise ... from error`, and handle them at a layer that can actually decide what to do.
- **A generator is a resource.** It holds its variables, and any open file, until it finishes or is closed. Passing one around half consumed causes confusing bugs.
- **Simple beats clever.** Metaclasses and descriptors are how frameworks work, and worth understanding. Application code rarely needs them; a function or a dataclass is usually enough.

## Practice

1. **Stream a large file (1 hour).** Generate a million log lines with a seed, then count errors per hour using only generators. *Done when* memory use stays flat as the file grows.
2. **Write a cache decorator (2 hours).** Support a maximum size and expiry, keeping the wrapped function's name. *Done when* tests pass for hits, misses and eviction without real sleeping (inject the clock).
3. **Ship a small tool (4 hours).** Make a command-line app with `uv init`, hints, tests and a locked environment. *Done when* a friend can clone it and run it with one command.

## Check yourself

<details><summary>1. After b = a and b += [3] on a list, what is a?</summary>

The same list, now with 3 added. `+=` on a list changes it in place. With a tuple, `b += (3,)` would make a new tuple and leave `a` alone.
</details>

<details><summary>2. Why define __hash__ when you define __eq__?</summary>

Sets and dictionaries require that equal objects have equal hashes. A class that defines `__eq__` alone becomes unhashable.
</details>

<details><summary>3. What does a generator function do when you call it?</summary>

It returns a generator object and runs none of its body. The code runs only as items are requested.
</details>

<details><summary>4. Why use functools.wraps in a decorator?</summary>

It copies the name, docstring and other metadata, so logs, tracebacks and documentation still describe the original function.
</details>

<details><summary>5. What is the difference between pyproject.toml and uv.lock?</summary>

The first lists the dependencies you want, usually as ranges. The second records the exact versions resolved, so every machine installs the same ones.
</details>

## Watch and read

- [So you want to be a Python expert?](https://www.youtube.com/watch?v=cKPlPJyQrt4), James Powell, PyData 2017. Data model, decorators, generators and context managers built up live.
- [Transforming Code into Beautiful, Idiomatic Python](https://www.youtube.com/watch?v=OSGv2VnC0go), Raymond Hettinger, 2013. Several examples use Python 2 names such as `xrange`; the habits still apply.
- [uv: An Extremely Fast Python Package Manager](https://www.youtube.com/watch?v=gSKTfG1GXYQ), Charlie Marsh, Jane Street. Why packaging tools can be fast.
- [The Python tutorial](https://docs.python.org/3/tutorial/). The official path through the language.

## Sources

Checked December 2026.

- [Python developer guide: status of versions](https://devguide.python.org/versions/)
- [What's new in Python 3.15](https://docs.python.org/3/whatsnew/3.15.html), [3.14](https://docs.python.org/3/whatsnew/3.14.html) and [3.12](https://docs.python.org/3/whatsnew/3.12.html) (generic syntax)
- [Python tutorial: default argument values](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values)
- [uv: working on projects](https://docs.astral.sh/uv/guides/projects/) and [running scripts](https://docs.astral.sh/uv/guides/scripts/)

_Last reviewed: 2026-12_
