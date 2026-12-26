# From transistor to CPU

> One tiny electrical switch, repeated billions of times in layers, becomes a machine that runs programs.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L2 | 25 minutes | [Bits, numbers and text](bits_and_data.md) | [FND102](../../01_year_1_foundations/semester_1/FND102_how_computers_work_bits_hardware/README.md), [CS202](../../02_year_2_core_computer_science/semester_3/CS202_computer_architecture_and_systems_programming/README.md), [EMB404](../../03_majors/embedded_systems_iot/year_4/EMB404_hardware_software_co_design_and_fpga_basics/README.md) |

## What it is and why it exists

A **CPU** (central processing unit) reads instructions from memory and carries them out one after another. It looks like magic until you see that it is built in layers, and each layer is simple.

```mermaid
flowchart BT
    T["Transistor: a switch controlled by a voltage"] --> G["Logic gates: NOT, NAND, AND, OR, XOR"]
    G --> C["Combinational blocks: adder, selector, decoder"]
    G --> S["Sequential blocks: latch, flip-flop, register"]
    C --> D["Datapath: registers plus ALU"]
    S --> D
    D --> CPU["CPU: datapath plus control unit and clock"]
```

Each layer uses only the one below it. A person who designs an adder thinks in gates, not in electrons. This hiding of detail is called **abstraction**, and it is the main tool of all computing.

You need this page to understand why integers have a fixed size, why clock speed stopped rising quickly, and what an instruction really is.

## How it works

### The switch

A **transistor** is a switch with no moving parts: a signal on one terminal controls whether current can flow between the other two. Modern chips use **MOS** transistors, which are controlled by voltage. They come in two kinds. An **nMOS** transistor conducts when its control input (the gate) is 1. A **pMOS** transistor conducts when it is 0.

**CMOS** circuits pair them. A NOT gate has one of each: with input 0, the pMOS connects the output to the power supply (output 1). With input 1, the nMOS connects the output to ground (output 0). Only one of them conducts at a time, so almost no current flows while nothing changes. Power is used mostly at the moment of switching. CMOS was invented in 1963, and its low idle power is why billions of transistors can share one chip.

### Gates

A **logic gate** takes bits in and gives a bit out. A NAND gate ("not and") outputs 0 only when both inputs are 1. It takes four transistors: two pMOS side by side and two nMOS in a chain. NAND is special because **every other gate can be built from it**.

In the late 1930s Claude Shannon showed in his master's thesis that the algebra of true and false describes switching circuits. That turned circuit design from craft into mathematics.

### Adding

Adding two bits gives a sum (XOR) and a carry (AND). A **full adder** also takes the carry from the previous position. Chain eight of them and you add two bytes. The last carry out tells you the result did not fit.

A simple chain is called a **ripple-carry** adder. Each bit waits for the carry before it, so wider numbers take longer. Real chips spend extra gates to predict carries ahead.

The **ALU** (arithmetic logic unit) is a block that can add, subtract, AND, OR and compare. A few control bits select which result comes out.

### Memory

Gates forget as soon as their inputs change. Feed a gate's output back into its own input and it can hold a value. That is a **latch**, which stores one bit. A **flip-flop** is a refined latch that captures its input only at the edge of a clock signal. A **register** is a row of flip-flops, for example 64 of them holding one number.

### The clock

The **clock** is a signal that switches between 0 and 1 at a steady rate. On each tick, registers capture new values. Between ticks, signals travel through gates and settle. The clock can only be as fast as the slowest path between two registers allows, and faster switching means more heat.

### The instruction cycle

The **control unit** is the part that reads each instruction and switches the right paths on. It repeats one cycle:

```mermaid
flowchart LR
    F["Fetch: read the instruction at the program counter"] --> D["Decode: choose the control signals"]
    D --> X["Execute: write the result, move the program counter"]
    X -->|"next instruction"| F
    X -->|"halt"| H["Stop"]
```

The **program counter** (PC) is a register holding the address of the next instruction. A **jump** instruction simply writes a new value into it. Loops and `if` statements come from conditional jumps.

## Worked example

Python will play the part of the wires. **Step 1: everything from NAND.**

```python
def nand(a, b):
    return 0 if a and b else 1

def not_(a):    return nand(a, a)
def and_(a, b): return not_(nand(a, b))
def or_(a, b):  return nand(not_(a), not_(b))
def xor(a, b):  return and_(or_(a, b), nand(a, b))

def full_adder(a, b, carry_in):
    s = xor(a, b)
    return xor(s, carry_in), or_(and_(a, b), and_(s, carry_in))

def add8(x, y, carry=0):
    """Ripple-carry adder: one full adder per bit, carry passed to the next."""
    result = 0
    for i in range(8):
        bit, carry = full_adder(x >> i & 1, y >> i & 1, carry)
        result |= bit << i
    return result, carry

def sub8(x, y):
    return add8(x, y ^ 0xFF, carry=1)       # x + (not y) + 1

print("a b | and or xor")
for a in (0, 1):
    for b in (0, 1):
        print(a, b, "|", and_(a, b), " ", or_(a, b), "", xor(a, b))
print("23 + 42 =", add8(23, 42))
print("200 + 100 =", add8(200, 100), "(result, carry out)")
print("42 - 23 =", sub8(42, 23)[0])
```

Output:

```text
a b | and or xor
0 0 | 0   0  0
0 1 | 0   1  1
1 0 | 0   1  1
1 1 | 1   1  0
23 + 42 = (65, 0)
200 + 100 = (44, 1) (result, carry out)
42 - 23 = 19
```

Subtraction needed no new circuit: flip the bits of `y` and add with a carry of 1. That is two's complement at work.

**Step 2: remember a bit.** The loop inside `step` stands for signals running around the feedback wires until they stop changing.

```python
def nand(a, b):
    return 0 if a and b else 1

class DLatch:
    """Four NAND gates. While enable is 1, q follows d. While enable is 0, q holds."""
    def __init__(self):
        self.q, self.q_not = 0, 1

    def step(self, d, enable):
        s = nand(d, enable)
        r = nand(nand(d, d), enable)
        for _ in range(3):                  # let the feedback loop settle
            self.q = nand(s, self.q_not)
            self.q_not = nand(r, self.q)
        return self.q

latch = DLatch()
for d, enable in [(1, 1), (0, 0), (1, 0), (0, 1), (1, 0)]:
    print(f"d={d} enable={enable} -> q={latch.step(d, enable)}")
```

Output:

```text
d=1 enable=1 -> q=1
d=0 enable=0 -> q=1
d=1 enable=0 -> q=1
d=0 enable=1 -> q=0
d=1 enable=0 -> q=0
```

**Step 3: a CPU.** This one has one register `a`, a program counter, a zero flag, 16 bytes of memory and seven instructions. It computes 3 × 4 by adding 4 three times. Program and data sit in the same memory.

```python
LDA, ADD, SUB, STA, JNZ, OUT, HLT = range(1, 8)
NAMES = {LDA: "LDA", ADD: "ADD", SUB: "SUB", STA: "STA", JNZ: "JNZ", OUT: "OUT", HLT: "HLT"}

def op(code, address=0):
    return code << 4 | address          # one byte: 4 bits of opcode, 4 of address

# memory: program at 0..9, data at 12..15
memory = [op(LDA, 13), op(ADD, 14), op(STA, 13),     # total = total + step
          op(LDA, 15), op(SUB, 12), op(STA, 15),     # count = count - one
          op(JNZ, 0), op(LDA, 13), op(OUT),
          op(HLT), 0, 0,
          1, 0, 4, 3]                                # one, total, step, count

def run(memory, trace=0):
    pc, a, zero, cycles = 0, 0, False, 0
    while True:
        instruction = memory[pc]                     # fetch
        code, address = instruction >> 4, instruction & 0x0F   # decode
        if cycles < trace:
            print(f"pc={pc:2d}  {NAMES[code]} {address:2d}  a={a}")
        pc, cycles = pc + 1, cycles + 1
        if code == LDA:   a = memory[address]        # execute
        elif code == ADD: a = (a + memory[address]) & 0xFF;  zero = a == 0
        elif code == SUB: a = (a - memory[address]) & 0xFF;  zero = a == 0
        elif code == STA: memory[address] = a
        elif code == JNZ: pc = address if not zero else pc
        elif code == OUT: print("output:", a)
        elif code == HLT: return cycles

cycles = run(memory, trace=7)
print("instructions executed:", cycles)
```

Output:

```text
pc= 0  LDA 13  a=0
pc= 1  ADD 14  a=0
pc= 2  STA 13  a=4
pc= 3  LDA 15  a=4
pc= 4  SUB 12  a=3
pc= 5  STA 15  a=2
pc= 6  JNZ  0  a=2
output: 12
instructions executed: 24
```

The trace shows `a` before each instruction runs. A real CPU has more registers, wider numbers and many more instructions, but it is doing this.

## Where it is used

- **Every processor**, from the microcontroller in a washing machine to a server CPU, is built from these layers.
- **GPUs and AI accelerators** repeat simple arithmetic blocks thousands of times.
- **FPGAs** are chips whose gates you can rewire by loading a description written in a hardware language such as Verilog or VHDL.
- **Cryptography and video hardware** build a whole algorithm directly in gates, which is faster and uses less energy than running it as instructions.
- **Emulators** of old consoles are CPU simulators like the one above, with more instructions.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Wider registers (64 bits) | Big numbers and large memory addresses in one step | More transistors and wiring |
| Faster clock | More cycles per second | Much more heat, less time for signals to settle |
| Complex circuit (carry prediction, hardware multiply) | Fewer cycles for the job | Chip area and design effort |
| Fixed-function hardware | Speed and energy efficiency | Cannot be changed after manufacture |
| FPGA | Rewirable hardware | Slower and hungrier than a custom chip |
| Software on a general CPU | Easy to change and debug | The most energy per operation |

## Common mistakes

1. **Thinking a gate is instant.** Every gate adds a small delay, and delays add up along a path. This is what limits the clock.
2. **Believing more GHz means a faster computer.** Work per cycle and waiting for memory matter just as much.
3. **Confusing the CPU with the computer.** Without memory and input and output devices, a CPU can do nothing useful.
4. **Thinking the machine knows what the bytes mean.** In the simulator, jumping into the data area would execute numbers as instructions. Real systems mark memory as non-executable to stop this class of fault and attack.
5. **Expecting subtraction, multiplication and division to cost the same.** Add and subtract share one circuit. Multiplication needs far more gates, and division is usually much slower.

## What strong engineers know

- **Layers are promises, and you can rely on them.** You do not need transistor physics to write a web server. But when a layer's promise breaks, for example a timing bug or a bit flipped in memory, knowing that there is something underneath lets you consider it.
- **Speed is about the longest path.** The same thinking applies to software: a pipeline or a parallel job is only as fast as its slowest dependent chain.
- **Hardware does all its work in parallel.** All gates in a circuit operate at once, so hardware often computes both possible answers and picks one at the end. Modern CPUs use this idea heavily.
- **Energy is the real budget.** Moving bits and switching them costs power, and a chip can only remove so much heat. Many design decisions, from phone chips to data centres, come down to work per watt.
- **Building one small machine pays off for years.** After you have written a CPU simulator, registers, stacks, interrupts and virtual machines stop being words and become things you could implement.

## Practice

1. **Build OR, XOR and a selector from NAND only (30 min).** A selector outputs `a` when `s` is 0 and `b` when `s` is 1. *Done when* each truth table is correct, including all eight input combinations of the selector.
2. **Extend the CPU (2 hours).** Add `JMP` and `LDI` (load a number written in the instruction). *Done when* a program prints 5, 4, 3, 2, 1.
3. **Build a counter in hardware terms (half a day).** Using a free logic simulator or the Nand2Tetris tools, make a 4-bit counter from flip-flops and your adder. *Done when* it counts 0 to 15 and wraps to 0.

## Check yourself

<details><summary>1. Why does CMOS use little power when the inputs do not change?</summary>

In each gate, either the path to the supply or the path to ground is open, not both, so no current flows straight through. Apart from leakage, power is used when outputs switch.
</details>

<details><summary>2. What is the difference between combinational and sequential circuits?</summary>

A combinational circuit's output depends only on its current inputs, like an adder. A sequential circuit has stored state, so the output depends on what happened before, like a register.
</details>

<details><summary>3. Why does a 64-bit ripple-carry adder take longer than an 8-bit one?</summary>

The carry may have to travel through every bit position, one full adder after another, so the delay grows with the width.
</details>

<details><summary>4. What does a conditional jump do inside the CPU?</summary>

It looks at a flag set by an earlier operation and, if the condition holds, writes a new address into the program counter. Otherwise execution continues with the next instruction.
</details>

<details><summary>5. In the simulator, what would happen if HLT were replaced by 0?</summary>

The program counter would move into the empty bytes and then the data, treating them as instructions. All of those bytes are below 16, so their opcode is 0, which does nothing here. The counter then runs past the end of memory and Python raises an error.
</details>

## Watch and read

- [How a transistor works](https://www.youtube.com/watch?v=DXvAlwMAxiA), Ben Eater. A switch you can see, using a bipolar transistor on a breadboard.
- [Making logic gates from transistors](https://www.youtube.com/watch?v=sTu3LwpF6XI), Ben Eater. The next layer, built by hand.
- [8-bit CPU control logic, part 1](https://www.youtube.com/watch?v=dXdoim96v5A), Ben Eater. How instruction numbers become control signals.
- [Nand2Tetris](https://www.nand2tetris.org/project01). A free project course that goes from NAND to a working computer.

## Sources

Checked December 2026.

- [Computer History Museum: CMOS is invented, 1963](https://www.computerhistory.org/siliconengine/complementary-mos-circuit-configuration-is-invented/)
- [MIT DSpace: Shannon, A symbolic analysis of relay and switching circuits](https://dspace.mit.edu/entities/publication/2dffdeb7-2862-4575-8a8e-b29fb59319e5)
- [Nand2Tetris project 1: Boolean logic](https://www.nand2tetris.org/project01) (gates from NAND)
- [Computer History Museum: the silicon engine timeline](https://www.computerhistory.org/siliconengine/timeline/)

_Last reviewed: 2026-12_
