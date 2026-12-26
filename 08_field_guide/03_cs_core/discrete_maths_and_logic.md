# Logic, proof and discrete maths

> The maths of things you can count one by one: true or false, sets, whole numbers, graphs. It is how you say precisely what a program should do, and why it does.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 30 minutes | [Basic Python](../02_programming/python.md) | [FND103](../../01_year_1_foundations/semester_1/FND103_discrete_mathematics_for_computing/README.md), [CSG401](../../03_majors/computer_science_general/year_4/CSG401_formal_methods_and_program_verification/README.md) |

## What it is and why it exists

A requirement says: "Users who are admins or owners and are not suspended can delete files." Does "not suspended" apply to owners only, or to both? Two engineers read it differently and you get a security bug. Logic gives you a way to write it so that it has only one meaning.

**Discrete** means separate and countable. Computers are discrete: bits, integers, records, states. So their maths is mostly logic, sets, counting and graphs, not smooth curves.

- **Proposition:** a statement that is true or false.
- **Predicate:** a statement with a blank, such as "x is even". It becomes true or false once you fill the blank.
- **Set:** a collection of distinct things, with no order.
- **Proof:** a chain of steps, each following from the previous ones or from stated assumptions, that shows a claim must be true.

A test shows that a program works for the inputs you tried. A proof shows it for all inputs that meet the assumptions.

## How it works

**Propositional logic** joins propositions with **and**, **or**, **not** and **implies**. `p → q` ("if p then q") is false only when p is true and q is false. A false p makes the whole statement true. So "if the moon is cheese, I am rich" counts as true: it promised nothing.

Two rules you will use weekly are **De Morgan's laws**:

- `not (a and b)` equals `(not a) or (not b)`
- `not (a or b)` equals `(not a) and (not b)`

For any `p → q`, the **contrapositive** `not q → not p` means the same. The **converse** `q → p` does not.

**Quantifiers** talk about many things at once. `∀x` means "for every x". `∃x` means "there exists an x". Negation swaps them: "not every test passed" means "some test failed". Order matters too. "Every request has a server" is much weaker than "one server handles every request".

**Sets.** Union (in A or B), intersection (in both), difference (in A, not in B), and the **Cartesian product** (all pairs). A **relation** is a set of pairs, which is exactly what a database table generalises. A **function** gives each input exactly one output.

**Ways to prove things.**

| Method | Idea | Typical use |
|---|---|---|
| Direct | Follow from the assumptions | Simple properties |
| Contrapositive | Prove `not q → not p` | "If the hash differs, the files differ" |
| Contradiction | Assume it is false and reach nonsense | There is no largest prime |
| Counterexample | One case that breaks a claim | Disproving "this is always safe" |
| Induction | True for the first case, and each case passes it on | Loops, recursion, lists, trees |

**Induction** works like dominoes. Show the first one falls (**base case**). Show that if any one falls, the next falls too (**inductive step**). Then all fall.

```mermaid
flowchart LR
    B["Base case: true for n = 1"] --> S["Step: true for k means true for k + 1"]
    S --> C["Conclusion: true for every n from 1 up"]
```

For example, `1 + 2 + ... + n = n(n+1)/2`. It holds for `n = 1`. Assume it for `k`. Adding `k+1` gives `k(k+1)/2 + (k+1)`, which is `(k+1)(k+2)/2`, the formula for `k+1`. Done.

**Invariants** are induction for programs. An **invariant** is a fact that is true before the first step and is kept true by every step. So it is true at the end, however many steps ran.

**Counting.** If there are `a` choices and then `b` choices, there are `a × b` outcomes. Ordered picks of k from n are `n!/(n-k)!`. Unordered picks are `C(n, k) = n!/(k!(n-k)!)`. Two more tools: **inclusion-exclusion** (subtract what you counted twice) and the **pigeonhole principle** (more items than boxes means some box holds two).

**Graphs** are a set of **vertices** and a set of **edges** joining pairs. A **path** follows edges; a **cycle** returns to its start. A **tree** is a connected graph with no cycle, and with n vertices it has exactly `n-1` edges. Adding up how many edges touch each vertex counts every edge twice. A **DAG** (directed acyclic graph) has one-way edges and no loops: build steps, spreadsheet cells, git history.

**Modular arithmetic** is clock arithmetic: `17 mod 5 = 2`. Sums and products can be reduced at any step. It runs under hashing, checksums, ring buffers and public key cryptography.

**What cannot be computed.** Alan Turing showed that no program can decide, for every program and input, whether it will finish. This is the **halting problem**. It is one reason no tool can find all bugs in all programs.

## Worked example

**Check a logic law by trying every case.** With two variables there are only four.

```python
from itertools import product

def implies(p, q):
    return (not p) or q

laws = {
    "not (p and q)  ==  (not p) or (not q)":  lambda p, q: (not (p and q)) == ((not p) or (not q)),
    "p -> q  ==  (not q) -> (not p)":         lambda p, q: implies(p, q) == implies(not q, not p),
    "p -> q  ==  q -> p":                     lambda p, q: implies(p, q) == implies(q, p),
}
for text, law in laws.items():
    bad = [(p, q) for p, q in product([True, False], repeat=2) if not law(p, q)]
    print(f"{text:40s} {'holds' if not bad else f'fails when p, q = {bad[0]}'}")

users = {"asha": {"read", "write"}, "bilal": {"read"}, "chen": set()}
print("every user can read:", all("read" in r for r in users.values()))
print("some user can write:", any("write" in r for r in users.values()))
print("every admin can fly:", all("fly" in r for name, r in users.items() if name.startswith("admin")))
```

Output:

```text
not (p and q)  ==  (not p) or (not q)    holds
p -> q  ==  (not q) -> (not p)           holds
p -> q  ==  q -> p                       fails when p, q = (True, False)
every user can read: False
some user can write: True
every admin can fly: True
```

The last line is true because there are no admins. "All of nothing" is true in logic and in Python. Guard permission checks against empty sets.

**Count, and check the formula against brute force.**

```python
from itertools import combinations, permutations, product
from math import comb, perm

letters = "ABCDE"
print("3 of 5, order matters:   ", len(list(permutations(letters, 3))), "=", perm(5, 3))
print("3 of 5, order ignored:   ", len(list(combinations(letters, 3))), "=", comb(5, 3))
print("3 letters, repeats ok:   ", len(list(product(letters, repeat=3))), "=", 5 ** 3)

# Inclusion-exclusion: numbers up to 1000 divisible by 3 or 5
direct = sum(1 for n in range(1, 1001) if n % 3 == 0 or n % 5 == 0)
print("divisible by 3 or 5:     ", direct, "=", 1000 // 3 + 1000 // 5 - 1000 // 15)

# Pigeonhole: 13 people, 12 months, so some month is shared
print("fullest month has at least", -(-13 // 12))
```

Output:

```text
3 of 5, order matters:    60 = 60
3 of 5, order ignored:    10 = 10
3 letters, repeats ok:    125 = 125
divisible by 3 or 5:      467 = 467
fullest month has at least 2
```

**Invariants explain a loop and rule out whole outcomes.**

```python
def multiply(a, b):
    """Multiply by halving and doubling. The invariant holds before and after every step."""
    total, x, y = 0, a, b
    while y > 0:
        assert total + x * y == a * b          # invariant
        if y % 2 == 1:
            total += x
        x, y = x * 2, y // 2
    assert total + x * y == a * b and y == 0   # so total == a * b
    return total

print(multiply(37, 41))

# Two jugs of 6 and 9 litres: which amounts can a jug ever hold?
def next_states(a, b):
    ab, ba = min(a, 9 - b), min(b, 6 - a)
    return [(6, b), (a, 9), (0, b), (a, 0), (a - ab, b + ab), (a + ba, b - ba)]

seen, todo = {(0, 0)}, [(0, 0)]
while todo:
    for s in next_states(*todo.pop()):
        if s not in seen:
            seen.add(s)
            todo.append(s)
print(len(seen), "reachable states; amounts seen:", sorted({x for s in seen for x in s}))
print("invariant 'both amounts are multiples of 3':", all(a % 3 == 0 and b % 3 == 0 for a, b in seen))
```

Output:

```text
1517
10 reachable states; amounts seen: [0, 3, 6, 9]
invariant 'both amounts are multiples of 3': True
```

You can never measure 4 litres: every move keeps both amounts multiples of 3. Searching every reachable state like this is the core idea of **model checking**.

**Modular arithmetic in a toy public key system.** The primes are tiny on purpose. Real systems use huge numbers, padding and vetted libraries.

```python
# A TOY public key system with tiny primes, to show modular arithmetic. Never use for real secrets.
p, q = 61, 53
n, phi = p * q, (p - 1) * (q - 1)
e = 17                        # public exponent
d = pow(e, -1, phi)           # private exponent: the inverse of e modulo phi
print(f"public (n={n}, e={e}), private d={d}, check e*d mod phi = {e * d % phi}")

message = 65
locked = pow(message, e, n)
print(f"message {message} -> encrypted {locked} -> decrypted {pow(locked, d, n)}")

# Clock arithmetic: the remainder of a sum or product depends only on the remainders
a, b, m = 123456, 987654, 97
print((a * b) % m == ((a % m) * (b % m)) % m, (a + b) % m == ((a % m) + (b % m)) % m)
```

Output:

```text
public (n=3233, e=17), private d=2753, check e*d mod phi = 1
message 65 -> encrypted 2790 -> decrypted 65
True True
```

## Where it is used

- **Every condition you write.** Simplifying and negating boolean expressions is propositional logic.
- **Databases.** SQL is built on relations and predicates. Its `NULL` adds a third truth value, "unknown". See [relational databases](relational_databases.md).
- **Circuits.** Gates implement the logical operators. See [from transistor to CPU](../01_history_and_hardware/transistor_to_cpu.md).
- **Design checking.** Tools such as TLA+ explore every state of a design. Amazon engineers reported in 2015 that they had used it on 10 large systems, including DynamoDB.
- **Security.** [Cryptography](../08_security/cryptography.md) rests on modular arithmetic.
- **Type systems.** A type is a claim about values that the compiler checks. See [type systems](../02_programming/type_systems.md).

## Choices and trade-offs

| Way to gain confidence | Covers | Cost |
|---|---|---|
| Example tests | The cases you thought of | Low |
| Property tests with random inputs | Many cases, including odd ones | Low to medium |
| Model checking | Every state of a small model of the design | Medium; the number of states grows fast |
| Proof with a proof assistant | All inputs, for the stated properties | High, needs skill and time |

Most teams live in the first two rows. Climb higher where a bug is very expensive: money, permissions, replication, concurrency.

## Common mistakes

1. **Confusing a statement with its converse.** "All our outages followed a deploy" does not mean every deploy causes an outage.
2. **Negating wrongly.** The opposite of `a and b` is not `(not a) and (not b)`.
3. **Checking many cases and calling it proof.** A pattern that holds for 1,000 numbers can still fail at the next one.
4. **Induction with no base case**, or a step that fails for small values.
5. **Off by one in counting.** Numbers from 10 to 20 inclusive are 11, not 10.
6. **Assuming `%` behaves the same everywhere.** `-7 % 3` is 2 in Python and -1 in C.

## What strong engineers know

- **Write the invariant before the loop.** If you can state what stays true, the code and the edge cases follow. If you cannot, you do not yet understand the loop.
- **Make bad states impossible to write.** Choose types so that "paid and also not paid" cannot be represented. Then you need no code to handle it.
- **Count the state space.** Ten independent boolean flags give 1,024 combinations. That number tells you why the tests miss things and why fewer flags are better.
- **Distinguish safety from liveness.** Safety says nothing bad ever happens (no double charge). Liveness says something good eventually happens (the payment finishes). They need different arguments.
- **Look for the counterexample first.** A few minutes trying to break a claim is cheaper than an hour trying to prove a false one.

## Practice

1. **Untangle a condition (30 min).** Take a long `if` from real code, give each part a letter, and simplify it. *Done when* a truth table shows the old and new forms agree on every row.
2. **Prove and test (1 hour).** Prove by induction that `1 + 3 + 5 + ... + (2n-1) = n²`, then check it for n up to 1,000. *Done when* each step of your proof is one sentence.
3. **Model check a puzzle (3 hours).** Solve the wolf, goat and cabbage river crossing by searching all states. *Done when* your program prints a shortest solution and the number of states it visited.

## Check yourself

<details><summary>1. What is the negation of "every server is healthy"?</summary>

"At least one server is not healthy." Not "every server is unhealthy".
</details>

<details><summary>2. When is "if p then q" false?</summary>

Only when p is true and q is false.
</details>

<details><summary>3. How many ways are there to choose 2 reviewers from 6 people?</summary>

`C(6, 2) = 15`. Order does not matter.
</details>

<details><summary>4. A service issues 16-bit ticket numbers. What is certain after 65,537 tickets?</summary>

At least two tickets share a number, by the pigeonhole principle. Random collisions become likely far earlier.
</details>

<details><summary>5. Does the halting problem mean you can never prove that your loop ends?</summary>

No. You can prove it for particular programs, for example by showing a whole number that falls every step and cannot go below zero. What is impossible is one method that decides it for all programs.
</details>

## Watch and read

- [MIT 6.042J Mathematics for Computer Science, lecture 1](https://www.youtube.com/watch?v=L3LMbpZIKhQ). What counts as a proof.
- [Turing and the halting problem](https://www.youtube.com/watch?v=macM_MtS_w4), Computerphile. Why some questions have no algorithm.
- [Tackling concurrency bugs with TLA+](https://www.youtube.com/watch?v=_9B__0S21y8), Hillel Wayne, Strange Loop. Logic applied to real design bugs.
- [Thinking Above the Code](https://www.youtube.com/watch?v=-4Yp3j_jk8Q), Leslie Lamport. Why to write down what a program should do before writing it.

## Sources

Checked December 2026.

- [Lehman, Leighton and Meyer, Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook_pdf/) (free MIT textbook: logic, proofs, induction, counting, graphs, number theory)
- [MIT 6.042J readings, Fall 2010](https://www.ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/pages/readings) (chapter by chapter notes)
- [Newcombe and others, How Amazon Web Services Uses Formal Methods (excerpt)](https://lamport.azurewebsites.net/tla/amazon-excerpt.html) (TLA+ in industry)
- [Python documentation: pow](https://docs.python.org/3/library/functions.html#pow) (modular power and inverse)

_Last reviewed: 2026-12_
