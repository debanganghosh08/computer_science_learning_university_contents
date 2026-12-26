# The history of computing, from the abacus to agents

> How people moved work from their heads into machines, one limit at a time.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 | 20 minutes | Nothing. This is the first page of the guide | [FND102](../../01_year_1_foundations/semester_1/FND102_how_computers_work_bits_hardware/README.md), [CSG501](../../03_majors/computer_science_general/year_5/CSG501_frontier_seminar_ai_for_mathematics_science/README.md) |

## What it is and why it exists

A "computer" was once a person whose job was to compute. Astronomers, navigators, tax offices and armies needed long tables of numbers, and people produced them by hand. Hand work is slow, and it contains mistakes.

The history of computing is the story of removing those limits. Each invention fixed one problem, worked for a while, and then ran into the next one. If you know the problem, the invention is easy to remember.

It also explains the machine in front of you. Binary numbers, files, the terminal and the internet are all answers to problems that real people had.

## How it works

The pattern repeats: **a limit, then an invention, then a new limit.**

```mermaid
flowchart TD
    A["Hand calculation is slow and full of errors"] --> B["Mechanical calculators and Babbage's engines"]
    B --> C["Gears are slow and hard to build"]
    C --> D["Electronic machines with vacuum tubes"]
    D --> E["Rewiring for each new problem takes days"]
    E --> F["Stored program: instructions live in memory"]
    F --> G["Tubes are large, hot and fail often"]
    G --> H["Transistor, then integrated circuit, then microprocessor"]
    H --> I["Software is tied to one machine"]
    I --> J["C and portable Unix"]
    J --> K["Computers cannot talk to each other"]
    K --> L["TCP/IP, then the web"]
    L --> M["Buying servers before you know the demand"]
    M --> N["Cloud computing"]
    N --> O["Rules written by hand fail on images and language"]
    O --> P["Machine learning, transformers, agents"]
```

**Calculating aids.** The abacus keeps track of digits while you do the thinking. The Antikythera mechanism, about 2,000 years old and found in a Greek shipwreck, used gears to predict the positions of the Sun, Moon and planets. It was a machine for one job.

**Babbage and Lovelace.** Charles Babbage began his Difference Engine in 1821, a machine to calculate and print mathematical tables without human slips. In 1834 he conceived the Analytical Engine, a general machine with separate parts for storing numbers and working on them, programmed with punched cards. Neither was completed in his lifetime. In 1843 Ada Lovelace published notes on it that included a step-by-step method for computing Bernoulli numbers. She also saw that such a machine could handle symbols other than numbers.

**Data at scale.** For the 1890 United States census, Herman Hollerith's machines read punched cards electrically and counted them. Holes in a card are data a machine can read.

**The theory.** In 1936 Alan Turing asked what can be computed at all. He described an imaginary machine that reads and writes symbols on a tape by following a small table of rules. One such machine can imitate any other if the other's rules are written on its tape. That is the idea of a general-purpose computer, and the paper also proved that some problems have no algorithm.

**Electronics.** War paid for speed. Konrad Zuse's Z3 (1941) used relays, which are electrically driven switches. Colossus (1943 to 1944) used vacuum tubes to help break German codes. ENIAC, shown in 1946, was general-purpose, but setting up a new problem meant plugging cables and setting switches for days.

**The stored program.** The fix was to keep instructions in the same memory as data. The Manchester "Baby" ran the first stored program on 21 June 1948, and Cambridge's EDSAC began regular computing service in 1949. Changing the program no longer meant rewiring. It meant writing to memory.

**Smaller switches.** The transistor (Bell Labs, December 1947) replaced the tube. The integrated circuit (Jack Kilby in 1958, Robert Noyce soon after) put many parts on one piece of material. In 1965 Gordon Moore observed that the number of parts on a chip was doubling at a steady rate. The Intel 4004 (1971) put a whole processor on one chip.

**Software becomes portable.** Early programs were written in assembly, the machine's own instructions. In 1973 the Unix kernel was rewritten in C, a higher-level language. Moving Unix to a new machine then mostly meant writing a new compiler and changing a small part of the code.

**Networks.** ARPANET carried its first message in 1969. On 1 January 1983 it switched to TCP/IP, the protocols the internet still uses. In 1989 Tim Berners-Lee proposed the World Wide Web at CERN, and in April 1993 CERN put the web software in the public domain. The **internet** moves data between machines. The **web** is one service on top of it.

**Open source, mobile, cloud.** Richard Stallman announced the GNU project in 1983 to build a free operating system, and Linus Torvalds announced the Linux kernel in 1991. Amazon started renting storage (S3) and servers (EC2) in 2006. The iPhone arrived in 2007.

**Learning from data.** In 2012 a deep neural network trained on two graphics cards (GPUs) won the ImageNet image recognition contest by a wide margin. In 2017 the **transformer** design let models process text in parallel instead of word by word, and large language models grew from it. ChatGPT appeared in November 2022. By 2025, **coding agents**, models that read a code base, edit files and run tests in a loop, had become ordinary products.

### A dated timeline

| When | Event | What it made possible |
|---|---|---|
| Ancient | [Abacus](https://www.computerhistory.org/revolution/calculators/1) | Faster arithmetic with fewer lost digits |
| About 2,000 years ago | [Antikythera mechanism](https://www.computerhistory.org/revolution/calculators/1/42) | Astronomy predictions from gears |
| 1821 to 1834 | [Babbage's engines](https://www.computerhistory.org/babbage/engines/) | The design of an automatic, programmable machine |
| 1843 | [Lovelace's notes](https://www.computerhistory.org/babbage/adalovelace/) | A published program for a general machine |
| 1890 | [Hollerith census machines](https://www.census.gov/about/history/bureau-history/census-innovations/technology/hollerith-machine.html) | Data processing at national scale |
| 1936 | [Turing's paper](https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf) | A precise idea of "algorithm" and its limits |
| 1941 to 1946 | [Z3, Colossus, ENIAC](https://www.computerhistory.org/timeline/computers/) | Calculation at electrical and then electronic speed |
| 1947 to 1958 | [Transistor and integrated circuit](https://www.computerhistory.org/siliconengine/timeline/) | Small, reliable, mass-produced hardware |
| 1948 | [Manchester Baby](https://www.computerhistory.org/timeline/computers/) | Programs stored in memory |
| About 1960 | [TIFRAC, Mumbai](https://www.tifr.res.in/rncentenary/remembering.html) | India's first home-built electronic digital computer |
| 1964 | [IBM System/360](https://www.computerhistory.org/timeline/computers/) | One software family across many machine sizes |
| 1969 to 1973 | [Unix and C](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/chist.pdf) | Portable operating systems |
| 1971 | [Intel 4004](https://www.computerhistory.org/siliconengine/timeline/) | A processor on one chip |
| 1977 to 1981 | [Apple II and IBM PC](https://www.computerhistory.org/timeline/computers/) | Computers on ordinary desks |
| 1983 | [TCP/IP switch](https://www.internetsociety.org/internet/history-internet/brief-history-internet/), [GNU announced](https://www.gnu.org/gnu/initial-announcement) | A network of networks, and the free software movement |
| 1991 | [PARAM 8000](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/oct/doc_10085_20261004_17525901.pdf), [Linux](https://www.linuxfoundation.org/blog/blog/anniversary-of-first-linux-kernel-release-a-look-at-collaborative-value) | India's own supercomputer, and a free kernel |
| 1993 | [Web software made public domain](https://home.cern/science/computing/the-birth-of-the-web/short-history-web/) | Anyone could build websites and browsers |
| 2006 to 2007 | [S3](https://aws.amazon.com/blogs/aws/twenty-years-of-amazon-s3-and-building-whats-next/), [iPhone](https://www.computerhistory.org/timeline/computers/) | Rented infrastructure and a computer in the pocket |
| 2012 | [AlexNet](https://proceedings.neurips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf) | Deep learning on GPUs |
| 2016 | [UPI pilot](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2257087&reg=48&lang=2) | Instant bank-to-bank payments across India from a phone |
| 2017 | [Transformer](https://arxiv.org/abs/1706.03762) | The base of today's large language models |
| 2022 | [ChatGPT](https://openai.com/index/chatgpt/) | Conversation as an interface |
| 2025 | [Claude Code](https://www.anthropic.com/news/claude-3-7-sonnet), [Copilot coding agent](https://github.blog/changelog/2025-09-25-copilot-coding-agent-is-now-generally-available/), [Codex](https://openai.com/index/codex-now-generally-available) | Delegating multi-step programming tasks |
| 2026 | [Stack Overflow survey](https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/) | Of developers who use coding assistants or agents, 73% use them daily |

## Worked example

**Lovelace's problem.** Bernoulli numbers are a sequence of fractions that appears in formulas for sums of powers. Each one is built from all the earlier ones, so it is a good test of a machine that can loop and reuse results. This is not a copy of her table of operations, and she numbered the terms differently. It is the same goal with a modern formula.

```python
from fractions import Fraction
from math import comb

def bernoulli(n):
    """Bernoulli numbers B0..Bn, each built from the ones before it."""
    b = [Fraction(1)]
    for m in range(1, n + 1):
        total = sum(comb(m + 1, k) * b[k] for k in range(m))
        b.append(-total / (m + 1))
    return b

values = bernoulli(8)
for i in (1, 2, 4, 6, 8):
    print(f"B{i} = {values[i]}")
```

Output:

```text
B1 = -1/2
B2 = 1/6
B4 = -1/30
B6 = 1/42
B8 = -1/30
```

**Turing's machine.** The program below is a table: in this state, reading this symbol, write something, move, change state. It adds 1 to a binary number.

```python
# (state, symbol read) -> (symbol to write, move, next state)
rules = {
    ("right", "0"): ("0", +1, "right"),   # walk to the right end of the number
    ("right", "1"): ("1", +1, "right"),
    ("right", " "): (" ", -1, "carry"),
    ("carry", "1"): ("0", -1, "carry"),   # 1 + 1 = 0, carry one to the left
    ("carry", "0"): ("1", 0, "halt"),
    ("carry", " "): ("1", 0, "halt"),
}

def run(number):
    tape = dict(enumerate(number))
    head, state, steps = 0, "right", 0
    while state != "halt":
        symbol = tape.get(head, " ")
        tape[head], move, state = rules[(state, symbol)]
        head, steps = head + move, steps + 1
    result = "".join(tape[i] for i in sorted(tape)).strip()
    print(f"{number} + 1 = {result}  ({steps} steps)")

for n in ("0", "1011", "1111"):
    run(n)
```

Output:

```text
0 + 1 = 1  (3 steps)
1011 + 1 = 1100  (8 steps)
1111 + 1 = 10000  (10 steps)
```

The function `run` never changes. Give it a different `rules` table and it becomes a different machine. The program is just data, which is the idea behind the general-purpose computer.

## Where it is used

History is practical knowledge for a working developer.

- **Reading old decisions.** Unix commands are short and work on streams of text because of the machines and habits of their time. Knowing this makes the shell less strange.
- **Judging new claims.** Many "new" ideas return in a new form. [Time-sharing](https://www.computerhistory.org/revolution/networking/19/399) in the 1960s let many users split the cost of one large machine, and some firms sold that time; cloud computing brought renting back at a much larger scale.
- **Keeping old systems alive.** Banks, railways and governments run software that is decades old. Someone has to understand why it looks that way.
- **India's part.** TIFRAC at the Tata Institute of Fundamental Research trained early programmers. C-DAC built PARAM 8000 after access to foreign supercomputers was restricted. UPI, run by the National Payments Corporation of India, began as a pilot in 2016; the government reported 2,366 crore transactions in July 2026 alone (1 crore is 10 million).

## Choices and trade-offs

The same choices return in every era.

| Choice | One side gives | The other side gives | Where you meet it today |
|---|---|---|---|
| Special or general machine | Speed and low power for one job | Flexibility for any job | GPUs and AI accelerators against CPUs |
| Hardware or software | Fast and fixed | Slow to run, quick to change | Custom chips, FPGAs, plain code |
| Central or local computing | Easy to manage and share | Fast, private, works offline | Cloud against phone and edge |
| Closed or open | One owner who decides and pays | Many contributors, no single owner | Proprietary and open source software, open standards |
| Close to the machine or high-level | Control over speed and memory | Faster writing, fewer bugs | C and Rust against Python and agents |

No side wins for good. When the limit changes, the better side changes too.

## Common mistakes

1. **"Babbage built the first computer."** He designed it. A working Difference Engine No. 2 was built from his plans by the Science Museum in London long after his death.
2. **"ENIAC was the first computer."** It depends on what you count. Z3 was programmable but not electronic. Colossus was electronic but built for one kind of problem. ENIAC was electronic and general but did not at first store programs. Say what "first" means before arguing.
3. **"The internet and the web are the same."** The internet is older. Email used it before the web existed.
4. **"Moore's law is a law of nature."** It is an observation about an industry, and the industry had to work to keep it going. It says nothing about speed directly.
5. **"One genius invented it."** Colossus, ENIAC, Unix and the transistor were team work. The programmers of ENIAC, six women, were left out of the story for many years.

## What strong engineers know

- **Abstractions pile up, and they leak.** A request in a web framework sits on an operating system, on a network protocol, on electronics. When something is strangely slow, the answer is usually one or two layers below where you are looking.
- **The best technology often waits for its limit.** Neural networks were studied for decades before cheap parallel hardware and large data sets made them work well. A rejected idea can be early rather than wrong.
- **Compatibility beats elegance.** IBM's System/360 showed that customers value software that keeps running. Much of what looks odd in current systems is there so that old programs do not break.
- **New tools move the hard part, they do not remove it.** Compilers ended hand-written machine code for most work, and programmers then built bigger programs. Agents write code quickly, so deciding what to build and checking that it is correct matter more.
- **Original sources are readable.** Turing's paper is hard in places, but Ritchie's history of C and the Transformer paper can be read by a student with patience. They say what problem the authors had, which summaries often drop.

## Practice

1. **Make the timeline yours (30 min).** Pick six rows from the table and write one sentence for each in the form "Because X was too slow, costly or hard, people made Y." *Done when* a friend can guess the invention from your first half.
2. **Extend the Turing machine (1 hour).** Change the rules so the machine subtracts 1 from a binary number that is greater than zero. *Done when* `1000` gives `0111` or `111`, and `run` itself is unchanged.
3. **Trace one thing to its source (2 hours).** Choose UPI, Unicode or Git. Read two primary sources and write 200 words on the problem it solved. *Done when* every date in your text has a link.

## Check yourself

<details><summary>1. What problem did the stored program solve?</summary>

Early electronic machines had to be rewired or reset by hand for each new problem, which took days. Keeping instructions in memory means a new program is loaded like data.
</details>

<details><summary>2. Why was Turing's imaginary machine important when nobody planned to build it?</summary>

It gave a precise definition of what a mechanical procedure can do. With it he showed that one machine can imitate any other, and that some questions have no algorithm.
</details>

<details><summary>3. Why did writing Unix in C matter?</summary>

Assembly belongs to one processor. Code in C can be compiled for another processor, so the system could move to new hardware without being written again.
</details>

<details><summary>4. What is the difference between the internet and the web?</summary>

The internet is the network of networks that moves packets using TCP/IP. The web is a system of linked pages and addresses that runs on it.
</details>

<details><summary>5. A company says its new approach has never been tried. How would history make you careful?</summary>

Ask what limit it removes and why that limit can be removed now. If nothing changed in cost, speed or data, look for an earlier attempt and why it failed.
</details>

## Watch and read

- [Charles Babbage and Difference Engine No. 2](https://www.youtube.com/watch?v=7K5p_tBcrd0), Doron Swade, Talks at Google. The curator who led the rebuild explains the machine.
- [Colossus, the greatest secret in the history of computing](https://www.youtube.com/watch?v=g2tMcMQqSbA), The Centre for Computing History. How it was built and why it stayed hidden.
- [The UNIX operating system](https://www.youtube.com/watch?v=tc4ROCJYbm0), AT&T Archives. The people at Bell Labs showing Unix.
- [The Development of the C Language](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/chist.pdf), Dennis Ritchie. A short, honest history by the author of C.

## Sources

Checked December 2026. The timeline table links the source for each row. Other facts come from:

- [Computer History Museum: timeline of computers](https://www.computerhistory.org/timeline/computers/) (Z3, Colossus, ENIAC, EDSAC, System/360, personal computers)
- [Computer History Museum: ENIAC](https://www.computerhistory.org/revolution/birth-of-the-computer/4/78) (setting up a problem took days)
- [University of Pennsylvania: ENIAC](https://www.engineering.upenn.edu/about/history-heritage/eniac/) (the programmers)
- [Computer History Museum: Moore's 1965 paper](https://www.computerhistory.org/collections/catalog/102770822)
- [Lovelace's translation and notes](https://www.yorku.ca/pclassic/Lovelace/lovelace.htm)
- [C-DAC: from PARAM 8000 to PARAM 10000](https://cdac.in/index.aspx?id=print_page&print=moscow)
- [PIB: UPI completes 10 years](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2302657&reg=48&lang=2) (July 2026 volume)

_Last reviewed: 2026-12_
