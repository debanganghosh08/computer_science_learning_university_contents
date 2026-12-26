# How code runs: compilers, interpreters and JITs

> The path from the text you type to the instructions a processor executes, and why that path decides how fast your program starts and runs.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Data structures](../03_cs_core/data_structures.md), [Instruction sets and assembly](../01_history_and_hardware/instruction_sets_and_assembly.md) | [CS216](../../02_year_2_core_computer_science/semester_4/CS216_programming_languages_compilers_and_interpreters/README.md), [CSG302](../../03_majors/computer_science_general/year_3/CSG302_compiler_construction/README.md) |

## What it is and why it exists

A processor understands only **machine code**: numbers that mean "load this", "add these", "jump there". You write `total = price * 5`. Some program has to turn one into the other. That program is a **language implementation**.

There are three classic answers to "when does the translation happen?"

- A **compiler** translates your whole program into another form before it runs. An **ahead-of-time (AOT)** compiler produces machine code that you ship, as C, C++, Rust and Go do.
- An **interpreter** reads a form of your program and carries it out step by step, while it runs.
- A **JIT (just-in-time) compiler** starts by interpreting, watches which parts run often, and compiles those parts to machine code while the program is running.

Real systems mix all three. Java compiles source to **bytecode** (instructions for an imaginary machine), then the [Java virtual machine](java_and_the_jvm.md) interprets it and JIT compiles the busy methods. CPython, the standard Python, compiles your source to bytecode too and then interprets that. So "compiled language" and "interpreted language" describe an implementation, not a language.

Why care? This explains why a command-line tool in one language starts instantly and in another takes a second, why a server gets faster after the first few thousand requests, and why some errors appear before the program runs while others wait until a line is reached.

## How it works

```mermaid
flowchart LR
    S["Source text"] --> L["Lexer: tokens"]
    L --> P["Parser: syntax tree"]
    P --> A["Checks: names, types"]
    A --> I["Intermediate code or bytecode"]
    I --> O["Optimiser"]
    O --> M["Machine code file (AOT)"]
    I --> V["Interpreter or virtual machine"]
    V -->|"hot code"| J["JIT compiler"]
    J --> N["Machine code in memory"]
```

**Lexing** cuts the characters into **tokens**, the words of the language: names, numbers, operators. `price*(2+3)` becomes seven tokens.

**Parsing** arranges tokens into a tree that shows what belongs to what. The rules are a **grammar**. The result is the **abstract syntax tree (AST)**: "multiply `price` by the sum of 2 and 3". Brackets and other punctuation disappear, because the shape of the tree already records them. A **syntax error** means the tokens fit no rule.

**Semantic checks** ask questions the grammar cannot. Is this name declared? Do these types fit? How much a language checks here is the subject of [type systems](type_systems.md).

**Intermediate representation (IR)** is the compiler's own working form, simpler and more regular than your source. Optimisations happen here: computing constant expressions early, removing code that can never run, **inlining** (copying a small function's body into the caller), keeping values in registers. Many languages share one back end, such as LLVM, by producing its IR.

**Code generation** turns IR into machine code for one processor type, or into bytecode for a virtual machine.

### Linking

A compiler handles one source file at a time and produces an **object file**. It contains machine code with holes: "call `area`, address unknown". The **linker** joins object files and libraries and fills the holes.

```c
/* area.c */
int area(int w, int h) { return w * h; }
```

```c
/* main.c */
#include <stdio.h>
int area(int w, int h);                 /* a promise: this exists somewhere */
int main(void) { printf("%d\n", area(3, 4)); return 0; }
```

```bash
gcc -c area.c                 # area.o
gcc -c main.c                 # main.o, with a hole where area should be
gcc area.o main.o -o app      # link
gcc main.o -o app             # link without area.o
```

The last command fails. The message, from GCC on Windows (paths and addresses differ elsewhere):

```text
main.o:main.c:(.text+0x1e): undefined reference to `area'
collect2.exe: error: ld returned 1 exit status
```

The [C](c_language.md) page walks through every build step. "Undefined reference" is a linker error, not a compiler error: every file compiled, but a promised thing was never supplied. **Static linking** copies library code into your program. **Dynamic linking** leaves it in a shared library (`.so`, `.dll`, `.dylib`) that the operating system loads when the program starts, or later.

### JIT compilation

A JIT has information an AOT compiler lacks: what the program actually does. If an `a + b` has only ever seen integers, the JIT can emit fast integer code. It keeps a **guard**, a cheap check that the assumption still holds. When the check fails, it throws the fast code away and returns to the slower general path. This is **deoptimisation**.

```mermaid
stateDiagram-v2
    state "Interpreting and counting" as I
    state "Quick machine code" as B
    state "Optimised machine code" as O
    [*] --> I
    I --> B: run often
    B --> O: hot, and types look stable
    O --> I: guard fails (deoptimise)
```

Large engines use several tiers, because a better compiler is also a slower one. JavaScript's V8 engine has the Ignition interpreter and three compilers: Sparkplug, Maglev and TurboFan. Java's HotSpot virtual machine has an interpreter and two compilers, known as C1 and C2.

Where CPython stands (December 2026, Python 3.15): it ships an **experimental** JIT. The official Windows and macOS builds include it switched off, and `PYTHON_JIT=1` turns it on. The free-threaded build (see [concurrency](concurrency_and_async.md)) cannot use it. Results vary. The 3.15 release notes report average gains on a standard benchmark set of 7 to 8% on x86-64 Linux and 11 to 12% on AArch64 macOS, with individual results from about 15% slower to more than twice as fast.

## Worked example

**A whole language implementation in one file.** It handles integer arithmetic with variables and brackets: lexer, parser, compiler, virtual machine, and one optimisation.

```python
import re

def tokenize(source):
    """Lexer: characters in, tokens out."""
    tokens = []
    for number, name, symbol in re.findall(r"\s*(?:(\d+)|([A-Za-z_]+)|(\S))", source):
        if number:
            tokens.append(("num", int(number)))
        elif name:
            tokens.append(("name", name))
        elif symbol in "+-*/()":
            tokens.append(("op", symbol))
        else:
            raise SyntaxError(f"unexpected character {symbol!r}")
    return tokens + [("end", None)]

def parse(tokens):
    """Parser: tokens in, tree out. One function per precedence level."""
    pos = 0

    def take():
        nonlocal pos
        pos += 1
        return tokens[pos - 1]

    def expression():                       # expression := term (("+" | "-") term)*
        node = term()
        while tokens[pos][1] in ("+", "-"):
            node = (take()[1], node, term())
        return node

    def term():                             # term := factor (("*" | "/") factor)*
        node = factor()
        while tokens[pos][1] in ("*", "/"):
            node = (take()[1], node, factor())
        return node

    def factor():                           # factor := number | name | "(" expression ")"
        kind, value = take()
        if kind in ("num", "name"):
            return (kind, value)
        if value == "(":
            node = expression()
            if take()[1] != ")":
                raise SyntaxError("expected )")
            return node
        raise SyntaxError(f"unexpected {value!r}")

    tree = expression()
    if tokens[pos][0] != "end":
        raise SyntaxError(f"unexpected {tokens[pos][1]!r}")
    return tree

OPCODES = {"+": "ADD", "-": "SUB", "*": "MUL", "/": "DIV"}

def compile_tree(node, code):
    """Compiler: walk the tree and emit instructions, children before parents."""
    if node[0] == "num":
        code.append(("PUSH", node[1]))
    elif node[0] == "name":
        code.append(("LOAD", node[1]))
    else:
        compile_tree(node[1], code)
        compile_tree(node[2], code)
        code.append((OPCODES[node[0]], None))
    return code

def run(code, variables):
    """Virtual machine: a loop over instructions with a stack."""
    stack = []
    for op, arg in code:
        if op == "PUSH":
            stack.append(arg)
        elif op == "LOAD":
            stack.append(variables[arg])
        else:
            right, left = stack.pop(), stack.pop()
            if op == "ADD":
                stack.append(left + right)
            elif op == "SUB":
                stack.append(left - right)
            elif op == "MUL":
                stack.append(left * right)
            else:
                stack.append(left // right)     # this toy language has whole numbers only
    return stack.pop()

source = "price * (2 + 3) - 10"
tokens = tokenize(source)
tree = parse(tokens)
code = compile_tree(tree, [])

print("tokens:", " ".join(str(value) for _, value in tokens[:-1]))
print("tree:  ", tree)
print("bytecode:")
for op, arg in code:
    print("   ", op if arg is None else f"{op} {arg}")
print("result:", run(code, {"price": 40}))

for bad in ("2 + * 3", "(1 + 2"):
    try:
        parse(tokenize(bad))
    except SyntaxError as error:
        print(f"{bad!r}: {error}")

def fold(node):
    """Optimiser: do at compile time what needs no run time values."""
    if node[0] in ("num", "name"):
        return node
    op, left, right = node[0], fold(node[1]), fold(node[2])
    if left[0] == right[0] == "num" and not (op == "/" and right[1] == 0):
        return ("num", run(compile_tree((op, left, right), []), {}))
    return (op, left, right)

print("after constant folding:", len(compile_tree(fold(tree), [])), "instructions, was", len(code))
```

Output:

```text
tokens: price * ( 2 + 3 ) - 10
tree:   ('-', ('*', ('name', 'price'), ('+', ('num', 2), ('num', 3))), ('num', 10))
bytecode:
    LOAD price
    PUSH 2
    PUSH 3
    ADD
    MUL
    PUSH 10
    SUB
result: 190
'2 + * 3': unexpected '*'
'(1 + 2': expected )
after constant folding: 5 instructions, was 7
```

Read it in order. The parser has one function for each level of precedence: `expression` calls `term`, which calls `factor`. That is why `*` binds tighter than `+` without any table of priorities. This style is **recursive descent**, and many production parsers are written by hand this way.

The bytecode lists children before their parent, so the machine never needs brackets: by the time it reaches `ADD`, both numbers are already on the stack. **Constant folding** replaced `2 + 3` with `5` before anything ran. `price * 5` could not be folded, because `price` is only known at run time.

CPython does the same kind of thing. The standard `dis` module shows its bytecode for any function, though the instruction names change between versions.

**A model of JIT specialisation.** This is not a real JIT, since it emits no machine code. It shows the decisions one makes.

```python
class AddSite:
    """One `a + b` in a program, watched while it runs."""

    def __init__(self):
        self.int_runs = 0
        self.specialised = False

    def add(self, a, b):
        if self.specialised:
            if type(a) is int and type(b) is int:       # the guard
                return a + b, "fast path"
            self.specialised, self.int_runs = False, 0  # the guess was wrong
            return a + b, "guard failed, back to generic"
        if type(a) is int and type(b) is int:
            self.int_runs += 1
            if self.int_runs == 3:                      # hot enough
                self.specialised = True
                return a + b, "generic, now specialising for int"
        else:
            self.int_runs = 0
        return a + b, "generic"

site = AddSite()
for a, b in [(1, 2), (3, 4), (5, 6), (7, 8), (9, 10), ("ja", "va"), (1, 1)]:
    result, path = site.add(a, b)
    print(f"{a!r} + {b!r} = {result!r:7} {path}")
```

Output:

```text
1 + 2 = 3       generic
3 + 4 = 7       generic
5 + 6 = 11      generic, now specialising for int
7 + 8 = 15      fast path
9 + 10 = 19      fast path
'ja' + 'va' = 'java'  guard failed, back to generic
1 + 1 = 2       generic
```

The last line matters. After a failed guard the site must earn its fast path again. Real engines also give up on a site that keeps changing its mind.

## Where it is used

- **Programming languages.** C and Rust compile ahead of time. Java, C# and JavaScript engines JIT compile. TypeScript is first translated to JavaScript (see [JavaScript and TypeScript](javascript_typescript.md)).
- **Tools.** Linters, formatters and editors parse your code into trees. A formatter is a parser followed by a printer.
- **Databases.** An SQL query is lexed, parsed, optimised into a plan and then executed. Some engines compile plans to machine code.
- **Your own projects.** Config formats, search query boxes, template engines and rule languages are all small languages.
- **Machine learning.** Array frameworks trace your Python and compile the recorded operations for a GPU.
- **The web.** **WebAssembly** is a portable bytecode that browsers compile to machine code, so C, C++ and Rust can run in a page.

## Choices and trade-offs

| Approach | Gives you | Costs you |
|---|---|---|
| Ahead of time (AOT) | Fast start, predictable speed, a single binary | Build step, one binary per platform, no run time knowledge |
| Interpreter | Simple, portable, instant feedback | Slow for tight loops |
| JIT | High peak speed from real behaviour | Warm-up time, more memory, speed that varies |
| AOT for a JIT language (GraalVM Native Image, for example) | Much faster start | Limits on dynamic features, longer builds |

For a short command-line tool or a function that starts on demand, start-up time usually matters most. For a server that runs for weeks, peak speed matters and warm-up is paid once.

## Common mistakes

1. **Benchmarking a cold JIT.** The first iterations measure the interpreter and the compiler. Warm up first, or use a benchmark tool that does.
2. **Writing a benchmark the optimiser can delete.** If a result is never used, an optimising compiler may remove the whole loop and report an amazing speed.
3. **Parsing structured text with string splitting or one regular expression.** Nested brackets and quoted separators break it. Use a real parser, usually a library.
4. **Running untrusted text with `eval`.** It gives the text the full power of the language. Parse it yourself and accept only the constructs you expect, as the example does.
5. **Confusing compile errors with link errors.** A missing declaration is a compiler problem. A missing definition is a linker problem, fixed by adding the file or library to the link.
6. **Believing the source is what runs.** The compiler may reorder, merge or remove work. In C and C++, **undefined behaviour** (something the language gives no meaning to, such as reading past an array) lets it assume the case never happens. [C](c_language.md) has examples.

## What strong engineers know

- **Look at what the compiler produced before guessing.** Compiler output, `javap -c` for Java bytecode and `dis` for Python settle arguments in a minute. You do not need to write assembly to notice a function call that should have vanished.
- **The hard part of a JIT is being wrong safely.** Emitting fast code for the common case is easier than checking the assumption cheaply and rebuilding the slow state when it breaks. This is why code that keeps mixing types in one place runs slowly.
- **Errors are most of a front end's work.** A toy parser stops at the first problem. A compiler that people like keeps going, reports several errors and points at the right column, and an editor must parse code that is half typed.
- **Optimisers work best on boring code.** Small functions, stable types and data laid out in order give the compiler facts it can use. Clever tricks often hide those facts.
- **Build time is a design property.** Heavy templates, macros and huge dependency trees make every change slow. Teams notice this long before they notice a few percent of run time.

## Practice

1. **Extend the language (1 hour).** Add unary minus and the `%` operator. *Done when* `-(3 + 4) * 2` prints -14 and `17 % 5` prints 2.
2. **Add variables and statements (3 hours).** Support `x = 3` and `print x * x` on separate lines, with a `STORE` instruction. *Done when* using an unknown name gives your own error message with the line number.
3. **Compile instead of interpret (4 hours).** Make a second back end that turns the tree into Python source text, then compare its output with the virtual machine on 1,000 random expressions built with a seeded generator. *Done when* the two agree on every one, including your choice for division by zero.

## Check yourself

<details><summary>1. Is Python compiled or interpreted?</summary>

Both, in CPython: source is compiled to bytecode, and the bytecode is interpreted. An experimental JIT can also compile hot paths to machine code. Another implementation may work differently, because this is a property of the implementation.
</details>

<details><summary>2. Every file compiles, but the build says "undefined reference to parse_line". What do you check?</summary>

That the file or library defining `parse_line` is part of the link command, that the name and signature match the declaration, and, when mixing C and C++, that the declaration uses `extern "C"`.
</details>

<details><summary>3. Why does the parser call term from expression, and not the other way round?</summary>

The level that binds most loosely is at the top. `expression` collects whole terms and adds them, so each multiplication is finished inside `term` before the addition sees it.
</details>

<details><summary>4. A service is slow for the first minute after each deployment. Give two likely reasons from this page.</summary>

The JIT has not yet compiled the hot code, and classes or modules are still being loaded. Caches in the application can cause the same symptom, so measure before deciding.
</details>

<details><summary>5. What does a guard protect against?</summary>

It checks the assumption that the optimised code was built on, such as "both values are integers". Without it, the fast code would give wrong results when the assumption stops being true.
</details>

## Watch and read

- [What Has My Compiler Done for Me Lately?](https://www.youtube.com/watch?v=bSkpMdDe4g4), Matt Godbolt, CppCon 2017. How to read compiler output, and how much work an optimiser does.
- [A Talk Near the Future of Python](https://www.youtube.com/watch?v=r-A78RgMhZU), David Beazley. A stack machine grown live into an interpreter.
- [A JIT Compiler for CPython](https://www.youtube.com/watch?v=HxSHIpEQRjs), Brandt Bucher, 2023. The design of the early prototype.
- [Crafting Interpreters](https://craftinginterpreters.com), Robert Nystrom. A free online book that builds two complete implementations of one language.

## Sources

Checked December 2026.

- [What's new in Python 3.15](https://docs.python.org/3/whatsnew/3.15.html) (release date, JIT results)
- [Python command line and environment](https://docs.python.org/3/using/cmdline.html) (`PYTHON_JIT`)
- [PEP 836](https://peps.python.org/pep-0836/) (withdrawn proposal; describes the JIT as experimental, off by default in official binaries)
- [PEP 744](https://peps.python.org/pep-0744/) (the CPython JIT)
- [Python documentation: dis](https://docs.python.org/3/library/dis.html)
- [V8: Maglev](https://v8.dev/blog/maglev) and [V8: Sparkplug](https://v8.dev/blog/sparkplug) (execution tiers)
- [HotSpot under the hood, OpenJDK slides](https://cr.openjdk.org/~thartmann/talks/2017-Hotspot_Under_The_Hood.pdf) (interpreter, C1, C2)

_Last reviewed: 2026-12_
