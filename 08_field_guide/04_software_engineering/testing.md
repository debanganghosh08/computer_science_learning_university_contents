# Testing software well

> Write code that checks your code, so you can change it next month without fear.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Python for professionals](../02_programming/python.md), [Debugging](../02_programming/debugging.md) | [CS205](../../02_year_2_core_computer_science/semester_3/CS205_software_engineering_i_design_testing/README.md), [QAE301](../../03_majors/software_quality_test_engineering/year_3/QAE301_testing_foundations_and_test_design_techniques/README.md), [QAE501](../../03_majors/software_quality_test_engineering/year_5/QAE501_frontier_seminar_property_based_testing_fuzzing/README.md) |

## What it is and why it exists

A **test** runs a piece of your program with chosen inputs and checks that the result is what you expect. A program can do this thousands of times a day, in seconds, without getting bored.

You could check by hand once. But code changes. A fix in one place breaks something far away, and nobody clicks through every screen after every change. A test suite remembers each promise the program has made and checks all of them again.

Testing cannot prove that there are no bugs. It can show that particular behaviour works, and it can find the cases you got wrong. The skill is choosing which cases to check, at what level, so that the suite stays fast and trustworthy.

Three words appear in every testing discussion:

- **Assertion:** the check itself, such as `assert total == 500`.
- **Regression:** something that used to work and stopped. A test written for a fixed bug is a regression test.
- **Test double:** a stand-in for a real part, such as a payment service. A **stub** returns fixed answers, a **fake** is a simple working version (a database in memory), and a **mock** records how it was called so the test can check it.

## How it works

### Levels of testing

```mermaid
flowchart TD
    E["End to end: the whole system, as a user. Few, slow, broad"]
    I["Integration: your code with a real database or service. Some"]
    U["Unit: one function or class. Many, fast, precise"]
    E --> I --> U
```

This shape is often called the **test pyramid**. A low level test runs in milliseconds and points at the broken line. A high level test catches wiring mistakes but is slow, and when it fails you have to search. If a bug is caught only by a high level test, add a lower one that catches it too.

The exact proportions depend on the software. A service that mostly moves data between systems may learn more from integration tests than from unit tests full of doubles.

Every test has the same three steps: set up the situation, perform one action, check the result.

### What to check

Choose inputs where behaviour changes. If fares are halved from age 60, test 59, 60 and 61. Also test empty input, one item, very large input, repeated values and invalid input.

Sandi Metz gives a useful rule for testing an object:

| Message | Test it how |
|---|---|
| A question coming in ("what is the total?") | Check the returned value |
| A command coming in ("add this item") | Check the visible effect |
| A command going out ("send the email") | Check that it was sent |
| The object's own private calls, and questions it asks others | Usually do not test them |

The idea behind it: test **behaviour**, not the way the code happens to do it. Then you can rewrite the inside and the tests still pass.

### Test-driven development

In **test-driven development** (TDD) you write the test before the code.

```mermaid
stateDiagram-v2
    [*] --> Red
    Red --> Green: write just enough code to pass
    Green --> Refactor: clean up with tests passing
    Refactor --> Red: write the next failing test
```

Seeing the test fail first proves that it can fail. TDD helps most when you know the behaviour and are unsure of the design. It helps less while you are still exploring what to build. Ian Cooper argues that many teams went wrong by writing a test for every class or method, when the thing to test is each new behaviour.

## Worked example

### A property-based test

Example tests check cases you thought of. A **property-based test** states a rule that must hold for **every** input, generates many random inputs and, when one fails, **shrinks** it to a small one you can read.

The function below merges overlapping time slots. It passes a reasonable example and still has a bug. The property is simple: merging must not change which minutes are busy.

```python
import random

def merge(intervals):
    """Join overlapping or touching time slots. Has a deliberate bug."""
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            result[-1] = (result[-1][0], end)          # BUG: should keep the larger end
        else:
            result.append((start, end))
    return result

def covered(intervals):
    """The slow but obviously correct view: the set of minutes that are busy."""
    return {minute for start, end in intervals for minute in range(start, end)}

def holds(intervals):                                  # the property
    return covered(merge(intervals)) == covered(intervals)

def random_case(rng):
    case = []
    for _ in range(rng.randint(0, 6)):
        start = rng.randint(0, 20)
        case.append((start, start + rng.randint(1, 8)))
    return case

def shrink(case):
    """Keep making the failing case smaller while it still fails."""
    while True:
        smaller = [case[:i] + case[i + 1:] for i in range(len(case))]          # drop one slot
        first = min((s for s, _ in case), default=0)
        if first:
            smaller.append([(s - first, e - first) for s, e in case])          # start at zero
        smaller += [case[:i] + [(s, e - 1)] + case[i + 1:]                     # make it shorter
                    for i, (s, e) in enumerate(case) if e - s > 1]
        for candidate in smaller:
            if not holds(candidate):
                case = candidate
                break
        else:
            return case

print("example test passes:", merge([(1, 3), (2, 5), (8, 9)]) == [(1, 5), (8, 9)])

rng = random.Random(1)
for attempt in range(1, 1001):
    case = random_case(rng)
    if not holds(case):
        print(f"property failed on random case {attempt}: {case}")
        print("smallest failing case found:", shrink(case))
        break
```

Output:

```text
example test passes: True
property failed on random case 5: [(0, 4), (14, 22), (17, 21)]
smallest failing case found: [(0, 5), (3, 4)]
```

The small case explains itself: one slot sits **inside** another, and the merged slot wrongly takes the inner end. The fix is `max(result[-1][1], end)`.

Libraries such as **Hypothesis** (Python) generate and shrink far better than this. The idea began with **QuickCheck**, from Koen Claessen and John Hughes in 2000. Good properties include: decoding an encoded value returns the original, sorting twice changes nothing, and a fast function agrees with a slow, obvious one.

### Are the tests any good?

**Code coverage** is the share of lines that ran during the tests. It shows what was never run. It does not show that anything was checked. **Mutation testing** goes further: change the code on purpose and see whether a test fails.

```python
# Mutation testing by hand: break the code on purpose and see whether the tests notice.
CODE = """
def fare(age, km):
    price = 10 + 2 * km
    if age >= 60:
        price = price // 2
    return price
"""

MUTANTS = {
    "age >= 60  becomes  age > 60": ("age >= 60", "age > 60"),
    "base 10    becomes  base 0":   ("price = 10", "price = 0"),
    "half fare  becomes  no discount": ("price // 2", "price"),
}

def passes(source, cases):
    space = {}
    exec(source, space)                                  # fine here: we wrote the source above
    return all(space["fare"](age, km) == expected for age, km, expected in cases)

weak = [(30, 5, 20), (70, 5, 10)]                        # runs every line of fare()
strong = weak + [(60, 5, 10)]                            # adds the boundary

for name, suite in (("weak suite", weak), ("strong suite", strong)):
    assert passes(CODE, suite)
    survivors = [label for label, (old, new) in MUTANTS.items()
                 if passes(CODE.replace(old, new), suite)]
    print(f"{name}: {len(survivors)} mutant(s) survive {survivors}")
```

Output:

```text
weak suite: 1 mutant(s) survive ['age >= 60  becomes  age > 60']
strong suite: 0 mutant(s) survive []
```

The weak suite has full line coverage and still misses the off-by-one at exactly 60. Tools do this automatically, and Google researchers have described running it on changed lines during code review.

## Where it is used

- **Every change.** A CI (continuous integration) server runs the suite before code is merged. See [CI/CD pipelines](../05_cloud_and_operations/ci_cd.md).
- **Between services.** **Contract tests** check that a provider still returns what its consumers rely on.
- **Parsers and anything that reads untrusted input.** **Fuzzing** feeds a program large numbers of unusual inputs to find crashes. Run it on your own code. Testing anyone else's system needs written permission. To practise security testing legally, use PortSwigger Web Security Academy, OWASP Juice Shop, TryHackMe, Hack The Box, picoCTF or OverTheWire.
- **Distributed databases.** The FoundationDB team tested in a simulator that controlled network and disk faults, so a failing run could be replayed exactly.
- **AI-written code.** Generated code often looks right. Treat it like code from a new colleague. Review the tests first: check that they would fail if the feature were removed, and watch for tests that were loosened or deleted to get a pass.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Real database in tests | Catches real query and constraint errors | Slower, needs setup and clean data |
| Fake or stub | Fast, easy to force failures | Can drift from the real thing |
| Mocks that check calls | Verifies that effects happen | Breaks when you refactor, if overused |
| Snapshot tests (compare with saved output) | Very cheap to write | Easy to approve a wrong change without reading it |
| End to end tests | Proof that the parts work together | Slow and more often unreliable |
| Property-based tests | Finds cases you did not imagine | Good properties take thought |

For a small script, a few example tests are enough. For money, permissions and data migration, spend much more.

## Common mistakes

1. **Testing the implementation.** If renaming a private method breaks ten tests, the tests are tied to the wrong thing.
2. **Tests that depend on each other.** Each test should set up its own data and pass alone or in any order.
3. **Real time, randomness and network inside tests.** Pass in a clock, seed the random generator and use a fake for remote services.
4. **Tolerating flaky tests.** A **flaky** test passes and fails on the same code. Google reported in 2016 that about 1.5% of its test runs gave a flaky result. Once people rerun red builds by habit, real failures slip through. Fix it, or move it out of the blocking set and give it an owner.
5. **Only the happy path.** Most serious bugs sit in the error handling that never ran.
6. **Chasing a coverage number.** People write tests that run code and assert nothing.

## What strong engineers know

- **Hard to test usually means hard to change.** If a test needs ten doubles, the code knows too much. Separate the decisions (pure functions) from the input and output, and most tests become easy.
- **A test is documentation that cannot go stale.** Name it after the behaviour, such as `rejects_refund_larger_than_payment`, so a failure tells the reader which promise broke.
- **Make time, randomness and failure into inputs.** Once your code accepts a clock and a failing network, you can test a timeout in a millisecond, the same way every run.
- **Value per second matters.** A suite that takes 40 minutes gets skipped or batched, and bugs pile up. Keeping feedback fast is engineering work worth scheduling.
- **Tests do not replace watching production.** Some bugs need real traffic and real data. Release gradually, monitor, and be able to roll back.

## Practice

1. **Fix and extend (30 min).** Fix `merge`, run the property again, then add a second property: the result never overlaps itself. *Done when* both hold for 1,000 cases.
2. **Control the clock (1 hour).** Write a rate limiter that allows 5 calls a minute, with the time function passed in. *Done when* your tests cover the minute boundary and finish instantly.
3. **Kill the mutants (1 hour).** Take a function of your own with full coverage, make five small changes to it by hand, and count which your tests miss. *Done when* none survive, or you can say why a survivor does not matter.

## Check yourself

<details><summary>1. A test suite has 100% line coverage. What do you still not know?</summary>

Whether the results were checked, whether boundaries and combinations of conditions were tried, and whether the requirements themselves are right.
</details>

<details><summary>2. When would you use a fake instead of a mock?</summary>

When you care about the resulting state and not the exact calls, such as saving and reading back from an in-memory store. The test then survives refactoring better.
</details>

<details><summary>3. A test passes on your machine and fails on the server one time in twenty. Name three likely causes.</summary>

Shared state between tests, dependence on timing or ordering, and use of the real clock, time zone or network.
</details>

<details><summary>4. What property could test a function that compresses text?</summary>

Decompressing the compressed text returns the original, for every input including the empty string and unusual characters.
</details>

<details><summary>5. An AI assistant says "all tests pass" after changing your code. What do you check?</summary>

Read the diff of the tests as well as the code, look for skipped or weakened checks, run them yourself, and confirm that at least one test would fail without the change.
</details>

## Watch and read

- [The Magic Tricks of Testing](https://www.youtube.com/watch?v=URSWYvyc42M), Sandi Metz, RailsConf 2013. What to test and what to leave alone, in one clear grid.
- [TDD, Where Did It All Go Wrong](https://www.youtube.com/watch?v=EZ05e7EMOLM), Ian Cooper. Test behaviour, not classes.
- [Testing the Hard Stuff and Staying Sane](https://www.youtube.com/watch?v=zi0rHwfiX1Q), John Hughes. Property-based testing finding real bugs, with shrinking shown live.
- [Testing Distributed Systems with Deterministic Simulation](https://www.youtube.com/watch?v=4fFDFbi3toc), Will Wilson. How FoundationDB made failures repeatable.

## Sources

Checked December 2026.

- [Ham Vocke, The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html)
- [Claessen and Hughes, QuickCheck, ICFP 2000](https://research.chalmers.se/en/publication/155860)
- [Hypothesis documentation](https://hypothesis.readthedocs.io/)
- [John Micco, Flaky tests at Google and how we mitigate them](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html) (the 1.5% figure)
- [Petrović and Ivanković, State of Mutation Testing at Google](https://research.google/pubs/pub46584/)
- [Sandi Metz, RailsConf 2013](https://www.youtube.com/watch?v=URSWYvyc42M) (the message grid)
- [Ian Cooper, TDD, Where Did It All Go Wrong](https://www.youtube.com/watch?v=EZ05e7EMOLM) (test behaviour)
- [Will Wilson, Strange Loop](https://www.youtube.com/watch?v=4fFDFbi3toc) (FoundationDB simulation testing)

_Last reviewed: 2026-12_
