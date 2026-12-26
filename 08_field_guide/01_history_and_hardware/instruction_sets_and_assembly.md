# Instruction sets and assembly

> The instruction set is the contract between software and the processor. Assembly is that contract written so people can read it.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 30 minutes | [From transistor to CPU](transistor_to_cpu.md), [C](../02_programming/c_language.md) | [CS202](../../02_year_2_core_computer_science/semester_3/CS202_computer_architecture_and_systems_programming/README.md) |

## What it is and why it exists

A processor understands only **machine code**: numbers that stand for simple operations such as "add these two registers". The **instruction set architecture** (ISA) is the list of those operations, the registers they use and how each one is encoded in bytes.

The ISA is a contract. Any chip that follows it can run the same programs, however differently it is built inside. The inside design is the **microarchitecture**.

**Assembly language** writes one machine instruction per line with readable names. You will rarely write it. You will sometimes need to read it: to understand a crash, to see why a loop is slow, to check what the compiler really did with your code, or to work on a kernel, a compiler or an embedded device.

Three instruction sets matter most today:

| ISA | Where you find it | Instruction length | General registers | Who controls it |
|---|---|---|---|---|
| **x86-64** | Most laptops, desktops and servers | 1 to 15 bytes | 16 in the base set | Intel and AMD |
| **AArch64** (64-bit Arm) | Phones, tablets, Apple laptops, many cloud servers | Fixed, 4 bytes | 31, plus a stack pointer | Arm, which licenses it |
| **RISC-V** | Microcontrollers, accelerators, research and a growing set of products | 4 bytes, or 2 with the compressed extension | 32, one always zero | An open standard, free to implement |

## How it works

### From source code to a running program

```mermaid
flowchart LR
    C["C source"] --> CC["compiler"]
    CC --> A["assembly text"]
    A --> AS["assembler"]
    AS --> O["object file: machine code"]
    L["libraries"] --> LD["linker"]
    O --> LD
    LD --> E["executable"]
    E --> R["loader puts it in memory, CPU runs it"]
```

### Registers and memory

A **register** is a storage slot inside the processor. There are only a few, and they are far faster than main memory. Most instructions work on registers.

On AArch64 and RISC-V, only **load** and **store** instructions touch memory. To add a number in memory, you load it, add, and store it. x86-64 also allows many instructions to take an operand straight from memory.

### CISC and RISC

**CISC** (complex instruction set computer), such as x86, grew many instructions of different lengths, some doing several things at once. **RISC** (reduced instruction set computer), such as Arm and RISC-V, keeps instructions simple and regular so they are easy to decode and run in a pipeline.

The line has blurred. Modern x86 processors translate complex instructions into smaller internal operations, and Arm has added many specialised instructions. Performance and power depend more on the design of the chip and the compiler than on the label.

### The stack and function calls

The **stack** is a region of memory used in last-in, first-out order. The **stack pointer** register marks its top. Each active function has a **stack frame** holding its return address, saved registers and local variables that did not fit in registers.

```mermaid
sequenceDiagram
    participant M as main
    participant F as f
    participant S as stack
    M->>M: put arguments in registers
    M->>S: call saves the return address
    M->>F: jump to f
    F->>S: save registers it must preserve, reserve space
    F->>F: do the work, put result in the return register
    F->>S: restore saved registers
    F->>M: ret jumps to the saved address
```

On x86-64 the `call` instruction pushes the return address on the stack. Arm and RISC-V place it in a **link register**, and the function saves it on the stack only if it needs to call something else.

### Calling conventions

A **calling convention**, part of the **ABI** (application binary interface), says which registers carry arguments and which ones a function must leave unchanged. It lets code from different compilers work together.

| Platform | First arguments | Return value | A function must preserve |
|---|---|---|---|
| x86-64 Linux and macOS (System V) | rdi, rsi, rdx, rcx, r8, r9 | rax | rbx, rbp, r12 to r15 |
| x86-64 Windows | rcx, rdx, r8, r9, plus 32 bytes of reserved stack | rax | rbx, rbp, rdi, rsi, r12 to r15 |
| AArch64 | x0 to x7 | x0 | x19 to x28 |
| RISC-V | a0 to a7 | a0 | s0 to s11 |

The same CPU can have two conventions, as the first two rows show. That is why a binary built for one operating system does not simply run on another.

## Worked example

### Reading compiler output

The listings below were produced with GCC 16.2 on [Compiler Explorer](https://godbolt.org/), a website that shows the assembly for code you type. The x86-64 ones use the System V convention and Intel syntax (destination on the left). The comments are explanations, not compiler output. Your compiler version may choose differently.

```c
int mix(int x, int y) {
    return x * 5 + y / 8;
}
```

x86-64 without optimisation (`-O0`):

```asm
mix:
  push rbp
  mov rbp, rsp
  mov DWORD PTR [rbp-4], edi      ; store x on the stack
  mov DWORD PTR [rbp-8], esi      ; store y
  mov edx, DWORD PTR [rbp-4]
  mov eax, edx
  sal eax, 2                      ; x * 4
  lea ecx, [rax+rdx]              ; x * 4 + x
  mov eax, DWORD PTR [rbp-8]
  lea edx, [rax+7]
  test eax, eax
  cmovs eax, edx                  ; if y is negative, use y + 7
  sar eax, 3                      ; shift right by 3: divide by 8
  add eax, ecx
  pop rbp
  ret
```

The same function with `-O2`:

```asm
mix:
  test esi, esi
  lea edx, [rsi+7]
  lea eax, [rdi+rdi*4]            ; x * 5 in one instruction
  cmovns edx, esi                 ; if y is not negative, use y itself
  sar edx, 3
  add eax, edx
  ret
```

And for AArch64 with `-O2`:

```asm
mix:
  add w2, w1, 7
  cmp w1, 0
  csel w2, w2, w1, lt             ; pick y + 7 when y < 0, else y
  add w0, w0, w0, lsl 2           ; x + (x << 2) = x * 5
  add w0, w0, w2, asr 3           ; add (adjusted y) >> 3
  ret
```

Three things to notice. `-O0` keeps every variable in memory so a debugger can find it. The multiply became a shift and an add. And `y / 8` is not a plain shift: C division rounds toward zero, but a right shift rounds down, so the compiler adds 7 to negative values first.

### A loop on RISC-V

```c
long sum(const long *a, long n) {
    long total = 0;
    for (long i = 0; i < n; i++)
        total += a[i];
    return total;
}
```

RISC-V 64-bit with `-O1`:

```asm
sum:
  ble a1,zero,.L4        # no elements: skip the loop
  mv a5,a0               # a5 = pointer to the current element
  slli a1,a1,3           # n * 8 bytes
  add a3,a0,a1           # a3 = address just past the end
  li a0,0                # total = 0
.L3:
  ld a4,0(a5)            # load one element
  add a0,a0,a4
  addi a5,a5,8
  bne a5,a3,.L3          # loop until the end address
  ret
.L4:
  li a0,0
  ret
```

The variable `i` has vanished. The compiler walks a pointer and compares it with the end address instead. On x86-64 with `-O3`, GCC goes further and adds two elements with each instruction (see [modern CPUs](modern_cpu_performance.md)).

### Run it yourself

This small interpreter executes exactly that listing. Writing one makes each instruction's meaning concrete.

```python
PROGRAM = """
sum:
  ble  a1, zero, L4
  mv   a5, a0
  slli a1, a1, 3
  add  a3, a0, a1
  li   a0, 0
L3:
  ld   a4, 0(a5)
  add  a0, a0, a4
  addi a5, a5, 8
  bne  a5, a3, L3
  ret
L4:
  li   a0, 0
  ret
"""

def run(program, registers, memory):
    lines, labels = [], {}
    for text in program.strip().splitlines():
        text = text.strip()
        if text.endswith(":"):
            labels[text[:-1]] = len(lines)
        else:
            op, _, rest = text.partition(" ")
            lines.append((op, [x.strip() for x in rest.split(",")] if rest.strip() else []))
    r, pc, count = dict(registers, zero=0), 0, 0
    while True:
        op, a = lines[pc]
        pc, count = pc + 1, count + 1
        if op == "li":     r[a[0]] = int(a[1])
        elif op == "mv":   r[a[0]] = r[a[1]]
        elif op == "add":  r[a[0]] = r[a[1]] + r[a[2]]
        elif op == "addi": r[a[0]] = r[a[1]] + int(a[2])
        elif op == "slli": r[a[0]] = r[a[1]] << int(a[2])
        elif op == "ld":
            offset, base = a[1].rstrip(")").split("(")
            r[a[0]] = memory[r[base] + int(offset)]
        elif op == "ble":  pc = labels[a[2]] if r[a[0]] <= r[a[1]] else pc
        elif op == "bne":  pc = labels[a[2]] if r[a[0]] != r[a[1]] else pc
        elif op == "ret":  return r["a0"], count

numbers = [5, 10, 15, 20]
memory = {0x1000 + 8 * i: n for i, n in enumerate(numbers)}    # 8 bytes per long
result, count = run(PROGRAM, {"a0": 0x1000, "a1": len(numbers)}, memory)
print(f"sum = {result}, instructions executed = {count}")
```

Output:

```text
sum = 50, instructions executed = 22
```

### From text to bits

RISC-V instructions are 32 bits with fields in fixed places. This is the job of an assembler.

```python
def r_type(funct7, rs2, rs1, funct3, rd, opcode=0b0110011):
    return funct7 << 25 | rs2 << 20 | rs1 << 15 | funct3 << 12 | rd << 7 | opcode

def i_type(imm, rs1, funct3, rd, opcode=0b0010011):
    return (imm & 0xFFF) << 20 | rs1 << 15 | funct3 << 12 | rd << 7 | opcode

# register names used by RISC-V code, mapped to their numbers
R = {"t0": 5, "t1": 6, "a0": 10, "a1": 11, "a2": 12}

print("add  a0, a1, a2 ->", f"{r_type(0, R['a2'], R['a1'], 0, R['a0']):08x}")
print("sub  a0, a0, a1 ->", f"{r_type(0b0100000, R['a1'], R['a0'], 0, R['a0']):08x}")
print("addi t0, t1, -5 ->", f"{i_type(-5, R['t1'], 0, R['t0']):08x}")
```

Output:

```text
add  a0, a1, a2 -> 00c58533
sub  a0, a0, a1 -> 40b50533
addi t0, t1, -5 -> ffb30293
```

The operations `add` and `sub` are told apart by a single bit in the `funct7` field. The other differences between the first two lines come from the register numbers.

## Where it is used

- **Debugging crashes.** A core dump or a kernel panic shows registers and the failing instruction.
- **Performance work.** A profiler points at instructions. Reading them shows whether a loop was vectorised or a function was inlined.
- **Moving to Arm.** Teams move services to Arm servers for cost or power reasons. Container images must then be built for that architecture.
- **Operating systems and embedded code.** The first steps of booting, context switches and interrupt handlers need a few lines of assembly.
- **Security.** Defenders read binaries to analyse malware and check that hardening options were applied.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Higher optimisation (`-O2`, `-O3`) | Faster code | Harder to debug, and it exposes undefined behaviour in your code |
| `-march=native` | Uses every feature of your CPU | The program may not run on an older one |
| Inline assembly | Reaches instructions C cannot express | Not portable, easy to get wrong |
| Compiler intrinsics | Special instructions with type checking | Still tied to one family of CPUs |
| Writing whole routines in assembly | Full control, as in video codecs and cryptography | Very costly to maintain, often worse than the compiler |

## Common mistakes

1. **Assuming fewer instructions means faster.** Instructions have very different costs, and a memory load that misses the cache outweighs dozens of additions.
2. **Reading `-O0` output to judge performance.** It is deliberately simple. Look at the optimised build you ship.
3. **Forgetting which syntax you are reading.** In AT&T syntax, common with GNU tools on Linux, the destination is on the right. In Intel syntax it is on the left.
4. **Ignoring the ABI in hand-written assembly.** Overwriting a register the caller expects to survive causes a crash far from the real mistake.
5. **Assuming a `long` or pointer has one size everywhere.** `long` is 64 bits on 64-bit Linux and 32 bits on 64-bit Windows. Use `int64_t` when size matters.

## What strong engineers know

- **Read the compiler's work before out-clevering it.** Hand tricks such as replacing a division by a shift are usually done already. Code written plainly is often the easiest for the compiler to improve.
- **Undefined behaviour changes generated code.** The compiler may assume your program never does something the language forbids, and remove a check that relied on it. When a release build behaves differently, suspect this first.
- **The backtrace is a walk up the stack.** Knowing what a frame holds explains why stack traces disappear after aggressive inlining and why deep recursion crashes.
- **Portability breaks at the edges.** Code that works on x86-64 can fail on Arm because Arm allows more reordering of memory operations between cores. Use the language's atomics and locks, not assumptions.
- **You need to recognise about twenty instructions.** Moves, loads, stores, add, subtract, compare, branch, call and return cover most of what you will read. Look up the rest when you meet them.

## Practice

1. **Explore (30 min).** Paste a function that multiplies by 16, one that divides by 10 and one with an `if` into Compiler Explorer. Compare `-O0` and `-O2`. *Done when* you can explain each `-O2` line.
2. **Extend the interpreter (1 hour).** Add `sub` and `blt`, then write a loop that finds the largest element. *Done when* it returns the right answer for negative numbers too.
3. **Debug it (2 hours).** Compile a small C program with `-g`, stop inside a function with `gdb` or `lldb`, print the registers and walk the backtrace. *Done when* you can point to the register holding your first argument.

## Check yourself

<details><summary>1. What is the difference between an ISA and a microarchitecture?</summary>

The ISA is the set of instructions and registers that software sees. The microarchitecture is how a particular chip carries them out, including its pipelines and caches.
</details>

<details><summary>2. Why does the compiler add 7 before shifting a negative number right by 3?</summary>

Division in C rounds toward zero. A right shift rounds toward minus infinity. For -1 / 8 the answer must be 0, but -1 shifted right is -1. Adding 7 first gives 6, which shifts to 0.
</details>

<details><summary>3. A function on x86-64 Linux changes rbx and does not restore it. What can happen?</summary>

rbx must be preserved, so the caller may keep a live value there. After the call it reads a wrong value, and the program fails somewhere that looks unrelated.
</details>

<details><summary>4. Why is fixed instruction length helpful for the processor?</summary>

It knows where every instruction starts without decoding the one before, so it can decode several in parallel cheaply.
</details>

<details><summary>5. Your container built on a laptop fails on a server with "exec format error". What is the likely cause?</summary>

The image holds machine code for a different ISA, for example Arm built on the laptop and x86-64 on the server. Build for the target platform or publish a multi-architecture image.
</details>

## Watch and read

- [What has my compiler done for me lately?](https://www.youtube.com/watch?v=bSkpMdDe4g4), Matt Godbolt, CppCon 2017. The best first talk on reading x86-64.
- [What else has my compiler done for me lately?](https://www.youtube.com/watch?v=nAbCKa0FzjQ), Matt Godbolt, C++Now 2018. More optimisations, same method.
- [ISA shootout: RISC-V, Arm and x86](https://www.youtube.com/watch?v=Ii_pEXKKYUg), Chris Celio. How to compare instruction sets by measuring, from the RISC-V side.
- [Compiler Explorer](https://godbolt.org/). The fastest way to learn: change a line, watch the assembly.

## Sources

Checked December 2026.

- [RISC-V unprivileged ISA: RV32I](https://docs.riscv.org/reference/isa/v20260120/unpriv/rv32.html) (registers, instruction formats)
- [RISC-V calling convention](https://github.com/riscv-non-isa/riscv-elf-psabi-doc/blob/master/riscv-cc.adoc)
- [Arm: procedure call standard for AArch64](https://github.com/ARM-software/abi-aa/blob/main/aapcs64/aapcs64.rst)
- [x86-64 psABI (System V)](https://gitlab.com/x86-psABIs/x86-64-ABI)
- [Microsoft: x64 calling convention](https://learn.microsoft.com/en-us/cpp/build/x64-calling-convention?view=msvc-170)

_Last reviewed: 2026-12_
