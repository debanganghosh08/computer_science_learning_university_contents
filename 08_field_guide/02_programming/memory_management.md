# Memory management: stack, heap, garbage collection and ownership

> How a program gets memory, how it gives it back, and what goes wrong when that second step is missed or done too early.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [How code runs](how_code_runs.md), [Virtual memory and file systems](../03_cs_core/virtual_memory_and_filesystems.md) | [CS202](../../02_year_2_core_computer_science/semester_3/CS202_computer_architecture_and_systems_programming/README.md), [SWE303](../../03_majors/software_engineering/year_3/SWE303_programming_languages_in_practice_go_rust/README.md) |

## What it is and why it exists

Every value your program uses lives somewhere in memory. Memory is limited, so space that is no longer needed must be reused. **Memory management** is deciding who reserves that space, and who releases it and when.

The hard part is the word "when". Release too late, or never, and the program grows until it is killed. Release too early and some other part of the program still holds the address. It now reads or overwrites whatever was put there next.

Languages answer this in four main ways: you do it by hand (C), the program counts references (CPython, Swift), a collector finds unused objects (Java, Go, JavaScript), or the compiler enforces rules about ownership (Rust).

## How it works

### Stack and heap

The **stack** holds one **frame** per function call that has not returned: its parameters, local variables and the place to return to. Allocating is just moving a pointer. Returning frees the whole frame at once. That makes it very fast and very strict: nothing on the stack can outlive its function. The stack is also small, so very deep recursion ends in a **stack overflow**.

The **heap** is for data whose size is not known in advance, or that must outlive the function that made it. You ask an **allocator** for a block and receive its address, a **pointer** or **reference**. The allocator keeps track of free blocks. After many allocations and releases the free space can be split into small pieces, which is called **fragmentation**.

```mermaid
flowchart LR
    subgraph ST["Stack (freed when the function returns)"]
        F1["main: variable squares"]
        F2["push: parameter x"]
    end
    subgraph HP["Heap (freed by someone's decision)"]
        B1["block of 16 integers"]
    end
    F1 -->|"pointer"| B1
```

In Java, Python and JavaScript, you never write "heap". Objects go there, and your variables hold references to them. A runtime may keep an object off the heap if it can prove the object never escapes its function.

### Manual: malloc and free

C gives you `malloc` (reserve), `realloc` (resize, possibly moving the block) and `free` (release). The language does not check that you use them correctly. The [C](c_language.md) page covers pointers in detail.

### Reference counting

Each object stores how many references point to it. A new reference adds one; a lost reference subtracts one. At zero the object is freed immediately, and anything it referenced loses one reference too.

It is simple and prompt, but has two costs. Every copy of a reference must update a counter. And a **cycle**, where two objects point to each other, never reaches zero even when nothing else can see it. CPython therefore adds a second collector that looks for cycles. Swift leaves it to you: mark one direction of the cycle as `weak`, a reference that does not count.

### Tracing garbage collection

A tracing collector ignores counts and asks: **what can still be reached?** It starts from the **roots** (local variables, globals, registers), follows every reference and marks what it finds. Anything unmarked is garbage, cycles included.

```mermaid
flowchart TD
    R["Roots: stack and globals"] --> A["object A (marked)"]
    A --> B["object B (marked)"]
    X["object X (not reached)"] --> Y["object Y (not reached)"]
    Y --> X
```

"Mark and sweep" then frees the unmarked blocks. A **copying** or **compacting** collector moves survivors together, which removes fragmentation and makes new allocation as cheap as moving a pointer.

**Generational** collection rests on an observation: most objects die young. New objects go in a young generation that is collected often and cheaply. Survivors are promoted to an older generation that is examined rarely. In the standard build, CPython's cycle collector uses three generations. (Versions 3.14.0 to 3.14.4 shipped a different, incremental design. It was withdrawn in 3.14.5 after reports of high memory use.)

A collector needs a moment when references are not changing under its feet. Pausing the whole program is the simplest way. **Concurrent** collectors do most of their work while the program runs, and pause only briefly.

### Ownership and borrowing

Rust decides at compile time. Each value has exactly one **owner**. When the owner goes out of scope, the value is dropped. You may **move** ownership, or **borrow** the value through a reference. At any moment there may be either one mutable reference or any number of read-only ones, and a reference must not outlive the value.

```rust
fn main() {
    let name = String::from("Ada");
    let owner = name;             // ownership moves from name to owner
    // println!("{name}");        // would not compile: borrow of moved value
    let view = &owner;            // borrow: look, do not own
    println!("{view} {owner}");
}
```

This needs the Rust compiler to run. There is no collector and no `free` in your code, and the whole class of "used after release" mistakes is rejected before the program runs. C++ reaches part of the way with **RAII** (a resource is released when the object that holds it is destroyed) and smart pointers such as `unique_ptr`. See [Rust and Go](rust_and_go.md).

## Worked example

**Two collectors in miniature.** This program keeps its own "heap" as dictionaries. Watch the cycle survive reference counting and fall to tracing.

```python
class Heap:
    def __init__(self):
        self.refs = {}      # object name -> names it points to
        self.count = {}     # object name -> how many pointers point at it
        self.roots = {}     # variables on the stack: variable -> object name

    def new(self, var, name):
        self.refs[name], self.count[name] = [], 0
        self.assign(var, name)

    def link(self, a, b):                       # a gets a pointer to b
        self.refs[a].append(b)
        self.count[b] += 1

    def assign(self, var, name):                # var = name (None clears it)
        old = self.roots.pop(var, None)
        if name is not None:
            self.roots[var] = name
            self.count[name] += 1
        if old is not None:
            self.release(old)

    def release(self, name):                    # reference counting
        self.count[name] -= 1
        if self.count[name] == 0:
            print(f"  count of {name} is 0: freed at once")
            for child in self.refs.pop(name):
                self.release(child)
            del self.count[name]

    def mark_and_sweep(self):                   # tracing collection
        marked, todo = set(), list(self.roots.values())
        while todo:                             # mark: follow pointers from the roots
            name = todo.pop()
            if name not in marked:
                marked.add(name)
                todo.extend(self.refs[name])
        for name in sorted(set(self.refs) - marked):    # sweep: free the rest
            for child in self.refs.pop(name):
                if child in marked:
                    self.count[child] -= 1
            del self.count[name]
            print(f"  {name} is unreachable: swept")

    def show(self, label):
        print(f"{label}: {sorted(self.refs)}")

heap = Heap()
heap.new("u", "user");  heap.new("t", "address");  heap.link("user", "address")
heap.new("a", "node_a"); heap.new("b", "node_b")
heap.link("node_a", "node_b"); heap.link("node_b", "node_a")     # a cycle
heap.new("c", "config")
heap.assign("t", None)
heap.show("start")

print("drop the variable u")
heap.assign("u", None)
print("drop the variables a and b")
heap.assign("a", None)
heap.assign("b", None)
heap.show("after reference counting")

print("run the tracing collector")
heap.mark_and_sweep()
heap.show("after tracing")
```

Output:

```text
start: ['address', 'config', 'node_a', 'node_b', 'user']
drop the variable u
  count of user is 0: freed at once
  count of address is 0: freed at once
drop the variables a and b
after reference counting: ['config', 'node_a', 'node_b']
run the tracing collector
  node_a is unreachable: swept
  node_b is unreachable: swept
after tracing: ['config']
```

**The same thing in real CPython.** A **weak reference** lets us check whether an object still exists.

```python
import gc
import weakref

gc.disable()                    # only reference counting works until we ask

class Node:
    pass

single = Node()
probe = weakref.ref(single)     # watches the object without keeping it alive
del single
print("no cycle, alive after del:", probe() is not None)

x, y = Node(), Node()
x.other, y.other = y, x         # a cycle
probe = weakref.ref(x)
del x, y
print("cycle, alive after del:   ", probe() is not None)

gc.collect()
print("alive after gc.collect(): ", probe() is not None)
```

Output:

```text
no cycle, alive after del: False
cycle, alive after del:    True
alive after gc.collect():  False
```

**Manual memory in C.** A list that grows, with one owner and one `free`.

```c
#include <stdio.h>
#include <stdlib.h>

struct vec { int *data; int len, cap; };

static int push(struct vec *v, int x) {
    if (v->len == v->cap) {
        int cap = v->cap ? v->cap * 2 : 4;
        int *bigger = realloc(v->data, cap * sizeof *bigger);
        if (bigger == NULL) return 0;       /* the old block is still valid */
        printf("grow: %d -> %d slots\n", v->cap, cap);
        v->data = bigger;                   /* the old pointer is now dead */
        v->cap = cap;
    }
    v->data[v->len++] = x;
    return 1;
}

int main(void) {
    struct vec squares = {0};               /* the struct itself is on the stack */
    for (int i = 1; i <= 10; i++) {
        if (!push(&squares, i * i)) { free(squares.data); return 1; }
    }
    printf("len %d, last %d\n", squares.len, squares.data[squares.len - 1]);
    free(squares.data);                     /* exactly once */
    squares.data = NULL;
    return 0;
}
```

Output:

```text
grow: 0 -> 4 slots
grow: 4 -> 8 slots
grow: 8 -> 16 slots
len 10, last 100
```

Two details matter. The result of `realloc` goes into a new variable first, because on failure it returns `NULL` and the old block is still yours. And doubling the capacity means ten pushes cause only three allocations.

**Use after free, as a concept.** After `free`, the pointer still holds the old address, but the memory is no longer yours.

```c
free(session);
log_user(session->user_id);      /* wrong: reads released memory */
```

```c
log_user(session->user_id);      /* right: use it first */
free(session);
session = NULL;                  /* a later use now fails loudly on typical systems */
```

C calls the first version **undefined behaviour**. It may appear to work for months. When the freed block has been reused, the program reads someone else's data, and attackers look for exactly this. It is listed as CWE-416. Setting one pointer to `NULL` does not help other copies of the same address.

## Where it is used

- **Servers.** Pause times of the collector show up directly in the slowest requests.
- **Containers.** A memory limit turns a slow leak into a restart loop. Runtimes must be told, or must detect, how much they may use.
- **Embedded and real-time systems.** Many avoid the heap after start-up, so that no allocation can fail or take unexpected time.
- **Games.** **Arenas** (allocate many objects, free them all at once) match the life of a frame or a level.
- **Operating systems and browsers.** Much of their security work concerns memory safety. Google reports that memory-safety bugs fell below 20% of Android's vulnerabilities in 2025, as new code moved to memory-safe languages.

## Choices and trade-offs

| Approach | Gives you | Costs you | Typical users |
|---|---|---|---|
| Manual | Full control, no hidden work | Leaks, double free, use after free | C |
| Reference counting | Prompt release, spread-out work | Counter updates, cycles | CPython, Swift, `shared_ptr` |
| Tracing GC | No manual release, cycles handled | Extra memory, pauses or background CPU | Java, Go, C#, JavaScript |
| Ownership | Safety with no collector | A stricter way of designing data | Rust |
| Arenas | Very cheap allocation and release | Nothing is freed until everything is | Compilers, games, request handling |

A tracing collector usually wants spare memory. With more headroom it runs less often. With too little it runs almost all the time.

## Common mistakes

1. **Thinking a garbage collector prevents leaks.** It frees what is unreachable. A global dictionary that only grows is reachable for ever. Give caches a size limit, such as `functools.lru_cache(maxsize=...)`.
2. **Forgetting other resources.** Files, sockets and database connections are not memory. Close them with `with`, `try`-with-resources or `defer`; do not wait for a collector.
3. **Keeping a small slice of something huge.** In some languages a substring or slice keeps the whole original alive. Copy the part you need.
4. **Returning the address of a local variable in C.** The frame is gone when the function returns.
5. **Leaving listeners registered.** A callback registered on a long-lived object keeps everything it captured alive.
6. **Using `__del__` or finalizers for important work.** The time they run is not guaranteed, and with a tracing collector they may not run at all.

## What strong engineers know

- **Lifetime is a design question.** Before choosing a data structure, they ask who owns each object and when it dies. Code with clear owners is easy to reason about in any language, including ones with a collector.
- **Allocation rate often matters more than heap size.** A loop that creates millions of short-lived objects keeps the collector busy even though memory use looks flat. Profile allocations, not only totals.
- **A leak is found by comparing, not by staring.** Take two heap snapshots some requests apart, look at what grew, then follow the chain of references back to the root that holds it. [Debugging](debugging.md) covers how to narrow down a cause.
- **Memory layout decides speed.** An array of values read in order uses the processor cache well. The same data as scattered objects behind pointers can be far slower, with the same big-O.
- **Tools beat code review for memory errors.** AddressSanitizer and Valgrind report the line that allocated, freed and misused a block. Run tests under them in continuous integration.

## Practice

1. **Make a leak and find it (1 hour).** Write a function that caches every argument in a global dictionary. Call it 100,000 times and use `tracemalloc` to find the line that owns most memory. *Done when* a size-limited cache keeps memory flat.
2. **Extend the toy heap (3 hours).** Give it a limit of 10 objects and run the tracing collector automatically when the limit is hit. *Done when* a loop creating 1,000 short-lived cycles never exceeds the limit.
3. **Write a free-list allocator (4 hours).** In C, manage a fixed 4 KB array with `my_alloc` and `my_free`, merging neighbouring free blocks. *Done when* a seeded random workload runs and, after freeing everything, one block of the full size remains. Compile with `-fsanitize=address` if your compiler supports it.

## Check yourself

<details><summary>1. Why is stack allocation so much cheaper than heap allocation?</summary>

It only moves the stack pointer, and freeing happens all at once when the function returns. A heap allocator has to find a suitable free block and remember it for later.
</details>

<details><summary>2. Two objects reference each other and nothing else refers to them. What happens under reference counting, and under tracing?</summary>

Their counts stay at one, so plain reference counting never frees them. A tracing collector never reaches them from a root, so it frees both.
</details>

<details><summary>3. A Java service's memory grows for days although it has a garbage collector. Give a likely cause.</summary>

Objects are still reachable: an unbounded cache or map, listeners never removed, or thread-local values on long-lived threads.
</details>

<details><summary>4. What does Rust's borrow rule "one mutable or many shared" prevent?</summary>

Changing data while someone else is reading it. For example, growing a vector while holding a reference to an element, which could move the storage and leave the reference pointing at released memory.
</details>

<details><summary>5. Why assign the result of realloc to a temporary variable?</summary>

If it fails it returns `NULL` and leaves the old block allocated. Writing `NULL` straight into your only pointer would lose the block and the data.
</details>

## Watch and read

- [Leak-Freedom in C++... By Default](https://www.youtube.com/watch?v=JfmTagWcqoE), Herb Sutter, CppCon 2016. Ownership as a habit: scopes, unique owners, shared owners.
- [Go GC: Solving the Latency Problem](https://www.youtube.com/watch?v=aiv1JOfMjm0), Rick Hudson, GopherCon 2015. Why pause times matter and how a concurrent collector attacks them.
- [The Rust Book: references and borrowing](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html). The rules, with compiler messages.
- [Crafting Interpreters](https://craftinginterpreters.com), Robert Nystrom. Includes a chapter that builds a garbage collector.

## Sources

Checked December 2026.

- [Python documentation: gc](https://docs.python.org/3/library/gc.html) (generations, the 3.14.5 change)
- [Python discussion: the 3.14.5 garbage collector](https://discuss.python.org/t/python-3-14-5-is-here-with-a-new-old-garbage-collector/107304)
- [CWE-416: Use After Free](https://cwe.mitre.org/data/definitions/416.html)
- [The Rust Book: references and borrowing](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html)
- [Google: Rust in Android, move fast and fix things](https://blog.google/security/rust-in-android-move-fast-fix-things/) (November 2025 figures)

_Last reviewed: 2026-12_
