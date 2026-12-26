# C and working close to the machine

> C is a small language that lets you work directly with memory and bytes. Learning it shows you what other languages do on your behalf.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 30 minutes | [How code runs](how_code_runs.md), [Instruction sets and assembly](../01_history_and_hardware/instruction_sets_and_assembly.md) | [CS202](../../02_year_2_core_computer_science/semester_3/CS202_computer_architecture_and_systems_programming/README.md), [EMB301](../../03_majors/embedded_systems_iot/year_3/EMB301_microcontrollers_and_embedded_c/README.md) |

## What it is and why it exists

In Python you write `x = 3` and never ask where the 3 lives. In C you can ask.

```c
int x = 3;      /* four bytes, on most machines, somewhere in memory */
int *p = &x;    /* p holds the address of those bytes */
*p = 10;        /* write through the address: x is now 10 */
```

A **pointer** is a value that holds the address of another value. `&x` means "the address of x". `*p` means "the thing at address p". Those two symbols are most of what makes C feel different.

C gives you very little for free. There is no garbage collector, no bounds checking on arrays, no string type, no exceptions and no built-in list or map. In return you get a language that compiles to fast machine code, needs almost no runtime, and can run on a server or on a chip with a few kilobytes of memory.

The language is defined by an ISO standard. The published edition is ISO/IEC 9899:2024, usually called C23, and the committee is working on the next one, nicknamed C2y. Plenty of real code still targets older editions such as C99 or C11, so check which one a project uses before adding newer syntax.

## How it works

### From source file to program

```mermaid
flowchart LR
    S["main.c"] -->|"preprocess: expand include and define"| I["main.i"]
    I -->|"compile"| A["main.s (assembly)"]
    A -->|"assemble"| O["main.o (object file)"]
    U["util.o and libraries"] --> L["linker"]
    O --> L
    L --> X["executable"]
```

You can stop after any step and look at what you got:

```bash
gcc -std=c17 -E main.c -o main.i    # preprocess only
gcc -std=c17 -S main.i -o main.s    # compile to assembly
gcc -c main.s -o main.o             # assemble
gcc main.o util.o -o app            # link
```

The compiler sees one `.c` file at a time. A **header** file (`.h`) holds the declarations that let one file call functions written in another. The linker then joins the pieces. So "undeclared function" is a compile error, while "undefined reference" is a link error: the name was promised but no object file supplied it.

### Memory is a long row of bytes

Every variable occupies some bytes, and every byte has an address. A pointer has a **type** as well as an address. The type says how many bytes to read and how to interpret them.

```mermaid
flowchart LR
    P["p (an int pointer)"] --> A0["scores[0] = 70"]
    Q["p + 2"] --> A2["scores[2] = 90"]
    A0 --- A1["scores[1] = 85"]
    A1 --- A2
    A2 --- A3["scores[3] = 65"]
```

An **array** is several values of one type placed side by side. In most expressions the array name turns into a pointer to its first element. So `p[2]` and `*(p + 2)` mean the same thing, and adding 1 to a pointer moves it forward by one element, not by one byte.

This has a big consequence: a function that receives an array receives only a pointer. It cannot know the length, so you must pass the length too.

```c
#include <stdio.h>

static void swap(int *a, int *b) {
    int tmp = *a;
    *a = *b;
    *b = tmp;
}

static int sum(const int *values, int count) {   /* an array arrives as a pointer */
    int total = 0;
    for (int i = 0; i < count; i++) total += values[i];
    return total;
}

int main(void) {
    int x = 3, y = 8;
    swap(&x, &y);                       /* pass addresses so swap can change them */
    printf("x = %d, y = %d\n", x, y);

    int scores[4] = {70, 85, 90, 65};
    int *p = scores;                    /* same as &scores[0] */
    printf("third score: %d, also %d\n", p[2], *(p + 2));
    printf("sum = %d, count = %d\n", sum(scores, 4), (int)(sizeof scores / sizeof scores[0]));

    const char *word = "code";
    int length = 0;
    while (word[length] != '\0') length++;      /* a string ends at the zero byte */
    printf("\"%s\": %d characters in %d bytes\n", word, length, (int)sizeof "code");
    return 0;
}
```

Output:

```text
x = 8, y = 3
third score: 90, also 90
sum = 310, count = 4
"code": 4 characters in 5 bytes
```

Note the last line. A C string is just an array of characters with a zero byte at the end. Forget to leave room for that byte and you write past the array.

### Structs, padding and byte order

A **struct** groups values of different types into one block. The compiler may insert unused **padding** bytes so that each member starts at an address the processor likes. The order of members can therefore change the size.

```c
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

struct loose { char kind; int32_t length; char flag; };
struct tight { int32_t length; char kind; char flag; };

static uint32_t read_be32(const unsigned char *b) {     /* most significant byte first */
    return ((uint32_t)b[0] << 24) | ((uint32_t)b[1] << 16) | ((uint32_t)b[2] << 8) | b[3];
}

int main(void) {
    printf("loose: %d bytes, length at offset %d\n",
           (int)sizeof(struct loose), (int)offsetof(struct loose, length));
    printf("tight: %d bytes, length at offset %d\n",
           (int)sizeof(struct tight), (int)offsetof(struct tight, length));

    uint32_t n = 0x11223344;
    unsigned char raw[4];
    memcpy(raw, &n, sizeof raw);                      /* look at the bytes of n */
    printf("bytes in memory: %02x %02x %02x %02x\n", raw[0], raw[1], raw[2], raw[3]);

    const unsigned char packet[4] = {0x00, 0x00, 0x01, 0x2c};   /* from a network */
    printf("payload length: %u\n", (unsigned)read_be32(packet));
    return 0;
}
```

Output:

```text
loose: 12 bytes, length at offset 4
tight: 8 bytes, length at offset 0
bytes in memory: 44 33 22 11
payload length: 300
```

The third line comes from a **little-endian** machine, which stores the smallest part of a number first. x86-64 works this way. Network protocols usually send the biggest part first. That is why the code builds the number byte by byte instead of copying the packet into an integer: it gives the same answer on every machine.

The exact sizes and padding depend on the platform. Never assume them when you write a file or a network format.

### Where values live

Local variables live on the **stack** and vanish when the function returns. Memory you request with `malloc` lives on the **heap** until you `free` it. The rules, and the bugs that follow from breaking them, are covered in [Memory management](memory_management.md).

### Undefined behaviour

The standard leaves some mistakes with **no defined meaning at all**. This is called undefined behaviour (UB). Reading past an array, using freed memory, following a null pointer and overflowing a signed integer are all UB.

UB does not mean "it crashes". The program may crash, give a wrong answer, or appear to work for years. The compiler is also allowed to assume that UB never happens, and it optimises using that assumption. A safety check can disappear:

```c
/* Wrong: if x + 100 overflows, the behaviour is undefined,
   so the compiler may decide this test is never true and remove it */
if (x + 100 < x) return -1;

/* Right: test the limit before you add (INT_MAX is in <limits.h>) */
if (x > INT_MAX - 100) return -1;
```

Two related terms are milder. **Implementation-defined** behaviour is a choice your compiler makes and documents, such as the size of `int`. **Unspecified** behaviour is one of several allowed outcomes, such as the order in which function arguments are evaluated.

## Worked example

**A fixed-size queue.** Embedded programs often avoid `malloc` completely. A queue with a fixed capacity, reusing its slots in a circle, is a classic tool for passing data from a sensor or a serial port to the code that processes it.

```c
#include <stdbool.h>
#include <stdio.h>

#define CAPACITY 4

struct queue {
    int items[CAPACITY];
    int head;      /* next slot to read */
    int count;     /* how many items are stored */
};

static bool push(struct queue *q, int value) {
    if (q->count == CAPACITY) return false;       /* full: refuse, never overwrite */
    q->items[(q->head + q->count) % CAPACITY] = value;
    q->count++;
    return true;
}

static bool pop(struct queue *q, int *out) {
    if (q->count == 0) return false;              /* empty */
    *out = q->items[q->head];
    q->head = (q->head + 1) % CAPACITY;
    q->count--;
    return true;
}

int main(void) {
    struct queue q = {{0}, 0, 0};
    int value;

    for (int i = 1; i <= 6; i++)
        printf("push %d: %s\n", i, push(&q, i * 10) ? "ok" : "full");

    pop(&q, &value);
    printf("popped %d\n", value);
    printf("push 7: %s\n", push(&q, 70) ? "ok" : "full");   /* reuses the freed slot */

    while (pop(&q, &value)) printf("%d ", value);
    printf("\n");
    return 0;
}
```

Output:

```text
push 1: ok
push 2: ok
push 3: ok
push 4: ok
push 5: full
push 6: full
popped 10
push 7: ok
20 30 40 70 
```

Three habits here carry over to any C code. Functions report failure through their return value and the caller can check it. Results come back through a pointer parameter (`out`). The bounds test sits next to the write it protects.

This version is for one thread. Sharing it between an interrupt handler or two threads needs atomics or a lock.

### Let tools find your mistakes

Compile with warnings on, then run your tests with **sanitizers**: checks that the compiler adds to the program.

```bash
# Needs GCC or Clang with the sanitizer runtimes, for example on Linux
gcc -std=c17 -Wall -Wextra -g -fsanitize=address,undefined main.c -o app
./app
```

AddressSanitizer detects out-of-bounds access and use after free. UndefinedBehaviorSanitizer detects many kinds of UB, such as signed overflow. They report the file and line at the moment of the mistake, which is far better than a crash somewhere else later. They only check paths that actually run.

## Where it is used

- **Operating system kernels.** The Linux kernel is written in C. Rust is now accepted there too: kernel maintainers ended its experimental status in December 2025.
- **Embedded devices.** Microcontrollers in appliances, vehicles and sensors are very often programmed in C, because it needs little memory and can write to hardware registers.
- **Libraries that everything else calls.** SQLite is written in C. Its authors list speed, few dependencies, stability and the fact that almost any language can call a C library.
- **Language runtimes and extensions.** When a [Python](python.md) library needs speed, a compiled extension is a common answer, and the C calling convention is the usual meeting point between languages.

## Choices and trade-offs

| Language | You gain | You pay |
|---|---|---|
| C | Small, portable, predictable, easy to call from anywhere | Memory safety is entirely your job |
| C++ | Automatic cleanup and rich libraries, C-like speed | A very large language with its own traps |
| [Rust](rust_and_go.md) | Memory safety checked at compile time, no garbage collector | Longer learning curve, stricter design |
| Go or [Java](java_and_the_jvm.md) | Garbage collection, faster to write safely | A runtime and less control over memory |

Choose C when you must fit a tiny device, extend or maintain an existing C codebase, or offer a library that any language can use. For a new program that parses untrusted input, think hard before choosing it.

## Common mistakes

1. **Off by one.** `for (i = 0; i <= n; i++)` over an array of `n` elements touches one element past the end. Use `<`.
2. **Using `sizeof` on a pointer to get an array length.** Inside a function it gives the size of the pointer. Pass the length.
3. **Ignoring return values.** `malloc` returns a null pointer when it fails. File and network calls report errors the same way.
4. **Unbounded string copies.** `strcpy` and `sprintf` cannot know how big the destination is. Prefer `snprintf`, pass the size, and check whether the result was cut short.
5. **Returning the address of a local variable.** The variable is gone when the function returns, so the pointer refers to reused memory.
6. **Silencing a warning with a cast.** The warning usually pointed at a real problem. Fix the type instead.

## What strong engineers know

- **"It works on my machine" proves nothing about UB.** A new compiler version or a higher optimisation level can change the result of code that was always wrong. Test with sanitizers and more than one compiler.
- **Ownership is a design decision you write down.** For every pointer, someone must free the memory, exactly once. Good C interfaces say in the header who that is, often with matching `create` and `destroy` functions.
- **Read the assembly when you doubt.** `gcc -S -O2`, or an online compiler explorer, shows what the compiler really did. It ends many arguments about what is "faster".
- **Data layout often matters more than clever code.** Values that sit next to each other are loaded into the cache together. An array of small structs can beat a linked list by a wide margin even when both do the same number of steps.
- **The boundary is where the bugs are.** Lengths and offsets that come from a file or a network are claims, not facts. Validate them against the real buffer size before you use them, and test that code with a fuzzer.

## Practice

1. **Write your own string functions (30 min).** Write `my_strlen` and a bounded copy that always ends the string with a zero byte. *Done when* copying a 10-character word into a 5-byte buffer yields 4 characters and no sanitizer complains.
2. **Grow an array (1 to 2 hours).** Build a dynamic array of integers with `push`, using `malloc`, `realloc` and `free`. Double the capacity when it fills. *Done when* pushing 1,000,000 values runs cleanly under AddressSanitizer and failure of `realloc` does not lose the old block.
3. **Split a program into files (2 hours).** Move the queue above into `queue.h` and `queue.c`, write a `main.c` that uses it, and build it with a Makefile. *Done when* changing `main.c` alone does not recompile `queue.c`.

## Check yourself

<details><summary>1. `int a[10];` What is the difference between `sizeof a` here and inside a function that receives `a`?</summary>

Here it is the size of the whole array, ten times the size of an `int`. Inside the function the parameter is a pointer, so `sizeof` gives the size of a pointer. That is why lengths are passed separately.
</details>

<details><summary>2. A program has undefined behaviour but all tests pass. Is it correct?</summary>

No. UB means the standard places no demands on what happens. Passing tests show only what this compiler did with these inputs today. A different compiler, flag or input may behave differently.
</details>

<details><summary>3. Why can two structs with the same members have different sizes?</summary>

The compiler adds padding so members are aligned. A different order can need less padding.
</details>

<details><summary>4. You get "undefined reference to `push`". Which stage failed, and what do you check?</summary>

The linker. The declaration was found, but no object file or library given to the linker defines `push`. Check that the file containing it was compiled and listed, and that the name matches.
</details>

<details><summary>5. Why return `bool` from `push` instead of silently dropping the value when full?</summary>

The caller is the only one who knows what losing data means. Returning a result lets it wait, count the loss or report an error. Silent loss is very hard to find later.
</details>

## Watch and read

- [Garbage In, Garbage Out: arguing about undefined behavior](https://www.youtube.com/watch?v=yG1OZ69H_-o), Chandler Carruth, CppCon 2016. A compiler engineer explains why UB exists. The language is C++, and the reasoning applies to C.
- [How I program C](https://www.youtube.com/watch?v=443UNeGrFoM), Eskil Steenberg. A long, opinionated talk on style and structure in a large C codebase.
- [Beej's Guide to C Programming](https://beej.us/guide/bgc/). A free, friendly book for beginners.

## Sources

Checked December 2026.

- [WG14 project list](https://www.open-std.org/jtc1/sc22/wg14/www/projects) (ISO/IEC 9899:2024 and the C2y work)
- [cppreference: undefined, unspecified and implementation-defined behaviour](https://en.cppreference.com/w/c/language/behavior)
- [GCC manual: instrumentation options](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html) (AddressSanitizer and UndefinedBehaviorSanitizer)
- [Linux kernel documentation: programming language](https://docs.kernel.org/process/programming-language.html)
- [LWN: the end of the kernel Rust experiment](https://lwn.net/Articles/1049831/)
- [SQLite: why SQLite is coded in C](https://sqlite.org/whyc.html)

_Last reviewed: 2026-12_
