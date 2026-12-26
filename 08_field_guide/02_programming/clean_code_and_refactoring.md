# Readable code and refactoring

> Code is read far more often than it is written. Refactoring improves its shape without changing what it does, in steps small enough to trust.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 30 minutes | [Testing](../04_software_engineering/testing.md), [Git](git.md) | [SWE302](../../03_majors/software_engineering/year_3/SWE302_low_level_design_and_clean_code_at_scale/README.md), [SWE402](../../03_majors/software_engineering/year_4/SWE402_legacy_modernization_and_refactoring_with_ai/README.md) |

## What it is and why it exists

You are asked to change one discount rule. The function is 300 lines long, the variables are called `d`, `t` and `s2`, and it also sends an email. The change itself takes five minutes. Finding out where to make it, and what else it will break, takes two days.

That difference is the cost of hard-to-read code. It does not show on day one. It shows every time someone, often you, has to change the program.

**Readable** code lets a reader predict what it does with little effort. **Refactoring** is changing the internal structure of code while its observable behaviour stays the same. It is not rewriting, and it is not adding features. If behaviour changes, you did something else.

## How it works

### Names

A good name answers "what is this?" without a trip to another file.

| Weak | Better | Why |
|---|---|---|
| `d` | `days_overdue` | Says what and in which unit |
| `data`, `info` | `unpaid_invoices` | Says which data |
| `process()` | `send_reminders()` | Says the effect |
| `flag` | `is_verified` | Reads as a yes or no question |
| `check(user)` | `can_withdraw(user)` | Says what is checked |

Use the words of the business. If the finance team says "settlement", do not call it "finalisation". If you cannot name a function, it may be doing two things.

### Deep modules

A **module** is a function, class or package with an **interface** (what you must know to use it) and an implementation. John Ousterhout calls a module **deep** when a small interface hides a lot of work, and **shallow** when the interface is nearly as complicated as what is inside. A file's `open`, `read`, `write` and `close` are deep: behind four calls sit disks, caches and permissions.

Splitting code into many tiny functions is not automatically better. If a reader must jump through six of them to follow one idea, the complexity has only moved.

### Coupling and cohesion

- **Cohesion:** the things inside a module belong together and change for the same reason. Aim high.
- **Coupling:** how much one module depends on the details of another. Aim low.

```mermaid
flowchart TD
    subgraph tangled["Tangled: rules know about everything"]
        R1["order rules"] --> DB1["database tables"]
        R1 --> SMS1["SMS vendor library"]
        R1 --> WEB1["web request object"]
    end
    subgraph separated["Separated: rules take data, return results"]
        WEB2["web handler"] --> R2["order rules (plain functions)"]
        WEB2 --> STORE["order store"]
        WEB2 --> NOTE["notifier"]
    end
```

In the second shape you can test the rules with no database and change the SMS vendor without touching them.

### Smells

A **code smell** is a sign that something may be wrong. It is a reason to look, not a verdict.

| Smell | Typical move |
|---|---|
| Long function doing several things | Extract functions along the steps |
| The same logic copied | Extract one function, once you are sure it is the same rule |
| Deep nesting | Return early, or use a lookup table |
| Magic numbers such as `18` or `86400` | Named constants |
| Long parameter list | Group values that travel together into a type |
| One change forces edits in many files | Bring that knowledge into one place |
| Boolean parameter that switches behaviour | Two functions with clear names |

### Comments

Code shows what happens. A comment should tell what the code cannot: **why** it is like this, a limit, a unit, a link to a bug, a warning.

```python
i += 1          # add one to i                  <- noise
timeout = 29    # the gateway cuts us off at 30 <- useful
```

A comment describing each line usually means the code needs better names. Public functions still deserve a short description of what they accept, return and raise. Delete commented-out code. Git remembers it.

### Safe steps

```mermaid
flowchart LR
    T["tests pass"] --> C["make one small structural change"]
    C --> R["run the tests"]
    R -->|"pass"| K["commit"]
    K --> C
    R -->|"fail"| U["undo, take a smaller step"]
    U --> C
```

If there are no tests, write **characterisation tests** first. They record what the code does today, even the odd parts, so you notice if anything changes.

## Worked example

This function prices a small order. It works. Nobody wants to touch it. Below it are three refactoring steps, one careless step, and the tests that run against every version. The prices and rates are example numbers.

```python
# Step 0: the code as we found it
def calc(d, t):
    s = 0
    for i in d:
        if i[2] == "book":
            s = s + i[0] * i[1]
        else:
            if i[2] == "food":
                s = s + i[0] * i[1] + i[0] * i[1] * 5 / 100
            else:
                s = s + i[0] * i[1] + i[0] * i[1] * 18 / 100
    if t == "gold":
        s = s - s * 10 / 100
    else:
        if t == "silver":
            s = s - s * 5 / 100
    if s < 500:
        if t != "gold":
            s = s + 40
    return round(s)

# Step 1: rename only. Same structure, now readable.
def order_total_v1(items, membership):
    total = 0
    for price, quantity, category in items:
        amount = price * quantity
        if category == "book":
            total = total + amount
        else:
            if category == "food":
                total = total + amount + amount * 5 / 100
            else:
                total = total + amount + amount * 18 / 100
    if membership == "gold":
        total = total - total * 10 / 100
    else:
        if membership == "silver":
            total = total - total * 5 / 100
    if total < 500:
        if membership != "gold":
            total = total + 40
    return round(total)

# Step 2: the rules are data, so write them as data
TAX_PERCENT = {"book": 0, "food": 5}
STANDARD_TAX_PERCENT = 18
DISCOUNT_PERCENT = {"gold": 10, "silver": 5}

def order_total_v2(items, membership):
    total = 0
    for price, quantity, category in items:
        amount = price * quantity
        total += amount + amount * TAX_PERCENT.get(category, STANDARD_TAX_PERCENT) / 100
    total -= total * DISCOUNT_PERCENT.get(membership, 0) / 100
    if total < 500 and membership != "gold":
        total += 40
    return round(total)

# Step 3: give each rule a name and a home
FREE_DELIVERY_FROM = 500
DELIVERY_FEE = 40

def with_tax(price, quantity, category):
    amount = price * quantity
    return amount + amount * TAX_PERCENT.get(category, STANDARD_TAX_PERCENT) / 100

def after_discount(total, membership):
    return total - total * DISCOUNT_PERCENT.get(membership, 0) / 100

def delivery_fee(total, membership):
    free = membership == "gold" or total >= FREE_DELIVERY_FROM
    return 0 if free else DELIVERY_FEE

def order_total(items, membership):
    goods = after_discount(sum(with_tax(*item) for item in items), membership)
    return round(goods + delivery_fee(goods, membership))

# A careless "tidy up": >= became > while rewriting a condition
def order_total_careless(items, membership):
    goods = after_discount(sum(with_tax(*item) for item in items), membership)
    free = membership == "gold" or goods > FREE_DELIVERY_FROM
    return round(goods + (0 if free else DELIVERY_FEE))

CASES = [  # items as (price, quantity, category), membership, total the old code gave
    ([], "none", 40),
    ([(200, 1, "book")], "none", 240),
    ([(500, 1, "book")], "none", 500),
    ([(100, 2, "food")], "none", 250),
    ([(1000, 1, "toy")], "none", 1180),
    ([(100, 1, "book")], "gold", 90),
    ([(1000, 1, "book")], "silver", 950),
    ([(520, 1, "book")], "silver", 534),
]

for label, function in [("original", calc), ("step 1", order_total_v1),
                        ("step 2", order_total_v2), ("step 3", order_total),
                        ("careless", order_total_careless)]:
    failed = [(items, want, function(items, who)) for items, who, want in CASES
              if function(items, who) != want]
    print(f"{label:9} {len(CASES) - len(failed)}/{len(CASES)} pass")
    for items, want, got in failed:
        print(f"          {items}: expected {want}, got {got}")
```

Output:

```text
original  8/8 pass
step 1    8/8 pass
step 2    8/8 pass
step 3    8/8 pass
careless  7/8 pass
          [(500, 1, 'book')]: expected 500, got 540
```

Four things to notice:

- The careless version differs by one character, and only the case at exactly 500 catches it. **Test the boundaries.**
- The first case says an empty order costs 40. That looks like a bug. Keep it during the refactoring, then raise it and fix it as a **separate** change with its own test. Mixing the two means a reviewer cannot tell an intended change from an accident.
- The arithmetic kept the same form on purpose. "Simplifying" `a + a * 5 / 100` to `a * 1.05` can change the last decimal of a floating point result, and sometimes a rounded total. Real money code should use integer paise or a decimal type, again as its own change.
- Step 2 turned a chain of `if`s into tables. Adding a tax category is now one line, with no new branch.

## Where it is used

- **Before a feature.** Reshape the code so the change becomes easy, then make the change.
- **In review.** Google's guide asks reviewers to check complexity, naming and comments, and to push back on code built for needs that do not exist yet.
- **In legacy systems.** The **strangler fig** approach replaces an old system piece by piece behind a stable boundary, not in one large rewrite.
- **With AI assistants.** They are quick at renames and extractions, and can also change behaviour while "cleaning". The same rule applies: tests first, small diffs, read every one.

## Choices and trade-offs

| Decision | Lean one way when | Lean the other when |
|---|---|---|
| Refactor now or later | You must change this code this week | It is stable and nobody touches it |
| Remove duplication | It is one rule that must always agree | Two things only look alike today |
| Add an abstraction | You have real cases that differ | You are guessing about the future |
| Rewrite | The platform is dead and behaviour is well understood | Almost any other time |

**Technical debt** is a useful picture for this. Messy internals make each change slower: that extra time is the interest. Cleaning up is repaying the principal. Debt in code you never touch costs little, while debt in a file you change every week costs a great deal.

## Common mistakes

1. **Refactoring without tests** and calling it safe because it looks equivalent.
2. **One huge "cleanup" pull request.** Nobody can review 4,000 changed lines.
3. **Mixing refactoring and behaviour change** in one commit.
4. **Abstracting after the first or second example.** A wrong abstraction is harder to remove than duplication.
5. **Arguing about style in review.** Let a formatter and a linter decide, and spend human attention on design.
6. **Following a rule as law.** "Functions must be under 10 lines" produces scattered code. Ask whether a reader understands it.

## What strong engineers know

- **Complexity arrives in small pieces.** No single shortcut ruins a codebase. That is why each change should leave the part it touched a little clearer.
- **Look where change and complexity meet.** Version history shows which files change often. The complicated ones among them are where cleanup pays first.
- **Design errors out of existence where you can.** A type that cannot hold an invalid value, or a delete that succeeds when the item is already gone, removes checks from every caller.
- **Consistency beats your preference.** A codebase with one ordinary convention is easier to read than one with three excellent ones.
- **Sell refactoring as delivery.** "We need two weeks to clean up" is hard to approve. Doing the cleanup inside the feature that needs it, and showing how the next change got faster, works far better.

## Practice

1. **Add a rule (30 min).** Give orders over 2,000 an extra 2% discount, test first. *Done when* the old cases still pass, you have boundary tests, and you changed as few lines as possible.
2. **Rescue your own code (2 hours).** Take a script you wrote months ago, write characterisation tests, then make at least five small commits that only restructure it. *Done when* every commit passes the tests.
3. **Separate the rules (half a day).** Find code that mixes calculation with database or network calls and pull the calculation into [pure functions](paradigms.md). *Done when* it can be tested with no database and no network.

## Check yourself

<details><summary>1. You fix a bug while renaming variables. Is the commit a refactoring?</summary>

No. Behaviour changed. Split it: one commit that only renames, one that fixes the bug and adds a test.
</details>

<details><summary>2. What is a characterisation test for?</summary>

It records what existing code actually does, so that restructuring cannot change it unnoticed. It does not claim the behaviour is correct.
</details>

<details><summary>3. Two functions are identical today, one for staff discounts and one for student discounts. Merge them?</summary>

Perhaps not. If they are separate business rules that will change for different reasons, merging couples them. Merge when they express one rule.
</details>

<details><summary>4. What makes a module "deep"?</summary>

It hides much complexity behind a small, simple interface, so callers need to know little.
</details>

<details><summary>5. When is leaving ugly code alone the right decision?</summary>

When it works, is covered well enough and is not going to be changed. Refactoring it costs time and adds risk for no return.
</details>

## Watch and read

- [A Philosophy of Software Design](https://www.youtube.com/watch?v=bmSAYlu0NcY), John Ousterhout, Talks at Google. Deep modules and managing complexity. Start here.
- [Prioritizing Technical Debt as if Time and Money Matters](https://www.youtube.com/watch?v=fl4aZ2KXBsQ), Adam Tornhill, GOTO 2019. Using version history to choose what to clean.
- [Refactoring](https://refactoring.com/), Martin Fowler's site, with a catalogue of named moves.
- [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html), Google.

## Sources

Checked December 2026.

- [Refactoring.com: definition](https://refactoring.com/)
- [Martin Fowler: technical debt](https://martinfowler.com/bliki/TechnicalDebt.html)
- [Martin Fowler: strangler fig application](https://martinfowler.com/bliki/StranglerFigApplication.html)
- [Google engineering practices: what to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html)
- [Ousterhout, A Philosophy of Software Design, talk](https://www.youtube.com/watch?v=bmSAYlu0NcY)

_Last reviewed: 2026-12_
