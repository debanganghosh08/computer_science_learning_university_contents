# Programming paradigms: imperative, object-oriented, functional, declarative

> Four ways of organising a program, each with a different answer to "what are the parts, and who is allowed to change what?"

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L2 | 20 minutes | [Python for professionals](python.md) if the syntax is new | [FND111](../../01_year_1_foundations/semester_2/FND111_programming_ii_object_oriented_and_typed/README.md), [CS216](../../02_year_2_core_computer_science/semester_4/CS216_programming_languages_compilers_and_interpreters/README.md) |

## What it is and why it exists

A short script can be written any way you like. A program of 100,000 lines, changed by twenty people, cannot. A **paradigm** is a style of organising code that limits what one part can do to another, so that you can understand a part without reading the whole.

- **Imperative:** a list of commands that change variables. Grouping commands into functions makes it **procedural**.
- **Object-oriented (OOP):** objects that hold data and offer methods. Other code asks the object and does not reach inside.
- **Functional:** functions that take values and return values, changing nothing.
- **Declarative:** a description of the result you want. Something else works out the steps.

Paradigms are not languages. Python, JavaScript, Java, C++, Kotlin and Rust all let you mix them.

## How it works

```mermaid
flowchart TD
    P["Ways to organise a program"] --> I["Say HOW: imperative"]
    P --> D["Say WHAT: declarative"]
    I --> PR["Procedural: functions over data"]
    I --> OO["Object-oriented: data with behaviour"]
    D --> FP["Functional: expressions and pure functions"]
    D --> Q["Query and logic: SQL, Prolog"]
```

The map is rough. Functional code is often placed under "declarative" because you combine expressions instead of listing state changes.

### State is the real subject

**State** is anything that can change over time: a variable, an object's fields, a database row. Most hard bugs come from state that changed when you did not expect it.

- Imperative code changes state freely.
- OOP hides state inside objects. This is **encapsulation**.
- Functional code avoids changing state. Values are **immutable**: to change one, you make a new one.
- Declarative code hands state to an engine such as a database or a UI library.

A **pure function** depends only on its arguments and does nothing else: no writing to files, no changing its inputs, no reading the clock. Call it twice with the same input and you get the same answer. That makes it trivial to test, cache and run in parallel. Anything else it does is a **side effect**. Programs need side effects. The skill is keeping them at the edges.

### Polymorphism

**Polymorphism** means one call that behaves differently depending on what receives it. `channel.send(text)` may send an email or an SMS. The caller does not test the type. OOP does this with methods; functional style does it by passing functions, or by matching on a [sum type](type_systems.md).

### Inheritance and composition

**Inheritance** builds a class from a parent class and gets its behaviour. **Composition** builds an object out of other objects and passes work to them.

```mermaid
classDiagram
    class Channel {
        send(text)
    }
    Channel <|.. Email
    Channel <|.. Sms
    Channel <|.. Retrying
    Retrying o-- Channel : wraps
```

Suppose you have email and SMS, and want retrying and logging as options. With inheritance you end up with `RetryingEmail`, `LoggedSms`, `LoggedRetryingEmail` and so on. With composition you write each feature once and stack them. [Readable code and refactoring](clean_code_and_refactoring.md) goes further into coupling and cohesion.

## Worked example

**One problem, four ways.** Given orders, list each customer's total of paid orders, highest first.

```python
import sqlite3
from functools import reduce

ORDERS = [("asha", 1200, "paid"), ("ravi", 300, "paid"), ("asha", 800, "cancelled"),
          ("meena", 950, "paid"), ("ravi", 900, "paid")]

# 1. Imperative: say each step, change variables as you go.
def imperative(orders):
    totals = {}
    for customer, amount, status in orders:
        if status == "paid":
            if customer not in totals:
                totals[customer] = 0
            totals[customer] += amount
    result = list(totals.items())
    result.sort(key=lambda pair: (-pair[1], pair[0]))
    return result

# 2. Object-oriented: data and the rules about it live together.
class Customer:
    def __init__(self, name):
        self.name = name
        self._total = 0

    def record(self, amount, status):
        if status == "paid":
            self._total += amount

    @property
    def total(self):
        return self._total

def object_oriented(orders):
    customers = {}
    for name, amount, status in orders:
        customers.setdefault(name, Customer(name)).record(amount, status)
    ranked = sorted(customers.values(), key=lambda c: (-c.total, c.name))
    return [(c.name, c.total) for c in ranked if c.total]

# 3. Functional: build new values from old ones, change nothing.
def add(totals, order):
    customer, amount, _ = order
    return {**totals, customer: totals.get(customer, 0) + amount}

def functional(orders):
    paid = filter(lambda order: order[2] == "paid", orders)
    totals = reduce(add, paid, {})
    return sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))

# 4. Declarative: describe the result, let the engine choose the steps.
def declarative(orders):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE orders (customer TEXT, amount INTEGER, status TEXT)")
    db.executemany("INSERT INTO orders VALUES (?, ?, ?)", orders)
    return db.execute("""
        SELECT customer, SUM(amount) AS total
        FROM orders
        WHERE status = 'paid'
        GROUP BY customer
        ORDER BY total DESC, customer
    """).fetchall()

for solve in (imperative, object_oriented, functional, declarative):
    print(f"{solve.__name__:16} {solve(ORDERS)}")
```

Output:

```text
imperative       [('asha', 1200), ('ravi', 1200), ('meena', 950)]
object_oriented  [('asha', 1200), ('ravi', 1200), ('meena', 950)]
functional       [('asha', 1200), ('ravi', 1200), ('meena', 950)]
declarative      [('asha', 1200), ('ravi', 1200), ('meena', 950)]
```

The same answer, with different strengths:

- The **imperative** version is easy to step through in a debugger. Its intent is spread over several statements.
- The **object** version has one obvious home for a new rule such as "gift cards count half". It is more code for a small job.
- The **functional** version has no changing variables. It copies the dictionary for every order, which is wasteful for large inputs in Python. Some languages have data structures that share most of their memory between versions.
- The **SQL** version says what is wanted. The database may use an index or a different algorithm tomorrow with no change to your code.

Note the `(-total, name)` sort key and `ORDER BY total DESC, customer`. Two customers tie, and without a second key the order between them is not something you should rely on.

**Why changing inputs surprises people.**

```python
def add_fee_in_place(prices):
    for i in range(len(prices)):
        prices[i] += 10
    return prices

def add_fee(prices):
    return [price + 10 for price in prices]        # a new list; the input is untouched

cart = [100, 200]
quote = add_fee_in_place(cart)
print("in place:", cart, quote, "same list?", cart is quote)

cart = [100, 200]
quote = add_fee(cart)
print("pure:    ", cart, quote, "same list?", cart is quote)
```

Output:

```text
in place: [110, 210] [110, 210] same list? True
pure:     [100, 200] [110, 210] same list? False
```

The first function returned a result *and* altered the original cart. A caller who only wanted a quote has now charged the fee to the cart.

**Composition in practice.**

```python
class Email:
    def send(self, text):
        return f"email: {text}"

class Sms:
    def send(self, text):
        return f"sms: {text[:20]}"

class Retrying:
    """Adds retries to any channel that has send()."""
    def __init__(self, inner, attempts):
        self.inner, self.attempts = inner, attempts

    def send(self, text):
        return f"{self.inner.send(text)} (up to {self.attempts} attempts)"

class Logged:
    """Adds logging to any channel that has send()."""
    def __init__(self, inner, log):
        self.inner, self.log = inner, log

    def send(self, text):
        self.log.append(type(self.inner).__name__)
        return self.inner.send(text)

log = []
channels = [Email(), Retrying(Sms(), 3), Logged(Retrying(Email(), 2), log)]
for channel in channels:                       # polymorphism: one call, many behaviours
    print(channel.send("Your order has shipped"))
print("log:", log)
```

Output:

```text
email: Your order has shipped
sms: Your order has shipp (up to 3 attempts)
email: Your order has shipped (up to 2 attempts)
log: ['Retrying']
```

None of the wrappers inherit from a channel. They only need the thing inside to have `send`. The log says `Retrying` because that is what `Logged` wraps: the order of stacking is part of the design.

## Where it is used

- **Systems and embedded code** is mostly procedural: data structures and functions, with control over memory.
- **Business applications** in Java and C# model their domain with objects, and increasingly use immutable records.
- **User interfaces.** React asks components to be pure functions of their inputs and state, and describes the screen instead of editing it step by step.
- **Data work.** SQL and dataframe libraries are declarative. Batch engines rely on pure transformations so that a failed piece can safely be run again.
- **Infrastructure.** [Terraform](../05_cloud_and_operations/infrastructure_as_code.md) and [Kubernetes](../05_cloud_and_operations/kubernetes.md) configuration declare a desired state.
- **Games and simulations** often use data-oriented design: plain arrays laid out for the processor cache.

## Choices and trade-offs

| Style | Fits well | Hurts when |
|---|---|---|
| Imperative | Algorithms, tight loops, scripts | Many parts share and change the same data |
| Object-oriented | Long-lived things with rules, plug-in points | Deep class trees, objects that only pass data along |
| Functional | Data transformation, concurrency, testing | Heavy updates in place, in languages without good immutable structures |
| Declarative | Queries, layouts, infrastructure | The engine picks badly and you cannot see why |

A practical default that works in most languages: a **functional core and an imperative shell**. Keep decisions in pure functions. Keep input, output and database calls in a thin outer layer that calls them.

## Common mistakes

1. **A class for everything.** A class with one method and no state is a function wearing a costume.
2. **Inheritance to reuse code.** Inherit only when the child really can be used anywhere the parent is expected. Otherwise compose.
3. **Getters and setters for every field.** That is a public variable with extra typing. Offer operations (`account.withdraw`) instead.
4. **Clever functional chains.** Five nested `reduce` and `lambda` calls are harder to read than a loop.
5. **Mutable default arguments in Python.** `def add(x, items=[])` creates the list once, and every call shares it. Use `None` and create it inside.
6. **Forgetting that declarative code still runs.** A short SQL query can scan a billion rows. Read the query plan.

## What strong engineers know

- **The paradigm matters less than where the state lives.** A tidy object design with shared mutable objects everywhere is as hard to follow as a pile of globals. Ask, for every piece of data, who is allowed to change it.
- **Classes and sum types pull in opposite directions.** With classes it is easy to add a new kind and hard to add a new operation to all kinds. With a sum type and functions it is the reverse. Choose by which change you expect. This tension is known as the **expression problem**.
- **Interfaces should be small and defined by the caller.** A function that needs `read` should ask for something with `read`, not for a whole file class. Small interfaces make testing and swapping easy.
- **Immutability is a tool for reasoning, not a rule.** Changing a local variable inside a function that nobody else can see is harmless and often fastest.
- **Framework style wins.** Inside a React or Spring codebase, writing in the grain of the framework helps your colleagues more than your favourite paradigm does.

## Practice

1. **Add a rule four times (1 hour).** Count orders above 1,000 with a 5% discount in all four versions. *Done when* you can say which change was smallest and why.
2. **Purify a function (1 hour).** Take a function of yours that reads the time or a file and also computes something. Split it. *Done when* the computation has tests that need no file and no fake clock.
3. **Replace inheritance (3 hours).** Write a report exporter with formats (CSV, JSON) and destinations (file, screen) as separate objects. *Done when* adding a third format touches no destination code.

## Check yourself

<details><summary>1. Is a function that appends to a list passed by the caller pure?</summary>

No. It changes something that existed before the call, so the caller sees an effect besides the return value.
</details>

<details><summary>2. When is inheritance a reasonable choice?</summary>

When the child is truly a kind of the parent, keeps all of its promises and can replace it anywhere, or when a framework requires you to extend a class.
</details>

<details><summary>3. Why are pure functions easy to run in parallel?</summary>

They share nothing that changes, so two calls cannot interfere and the order in which they run does not affect the result.
</details>

<details><summary>4. You often add new payment methods, and rarely new operations on them. Objects or a sum type?</summary>

Objects. A new payment method is one new class, and no existing code needs to change. With a sum type every function that matches on it would need a new case.
</details>

<details><summary>5. What do you give up by writing declarative code?</summary>

Direct control over the steps. When performance is poor you have to understand the engine's plan and influence it indirectly, for example with an index.
</details>

## Watch and read

- [Simple Made Easy](https://www.youtube.com/watch?v=SxdOUGdseq4), Rich Hickey, Strange Loop 2011. Why tangled state makes software hard.
- [Why Isn't Functional Programming the Norm?](https://www.youtube.com/watch?v=QyJZzq0v7Z4), Richard Feldman. A historical view of why styles spread.
- [Data-Oriented Design and C++](https://www.youtube.com/watch?v=rX0ItVEVjHc), Mike Acton, CppCon 2014. A strong argument from game development for thinking about data first.
- [Python functional programming guide](https://docs.python.org/3/howto/functional.html). Iterators, generators and `itertools`.

## Sources

Checked December 2026.

- [Python documentation: functional programming](https://docs.python.org/3/howto/functional.html)
- [Python tutorial: default argument values](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values)
- [React: keeping components pure](https://react.dev/learn/keeping-components-pure)
- [SQLite: SELECT](https://sqlite.org/lang_select.html) (`GROUP BY` and `ORDER BY`)
- [Python documentation: sqlite3](https://docs.python.org/3/library/sqlite3.html)

_Last reviewed: 2026-12_
