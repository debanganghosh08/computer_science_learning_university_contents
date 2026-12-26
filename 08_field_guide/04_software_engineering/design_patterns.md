# Design patterns that still matter

> Named shapes for problems that come back again and again, and the judgement to know when not to use them.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Programming paradigms](../02_programming/paradigms.md), [Testing](testing.md) | [SWE301](../../03_majors/software_engineering/year_3/SWE301_software_architecture_and_design_patterns/README.md), [SWE302](../../03_majors/software_engineering/year_3/SWE302_low_level_design_and_clean_code_at_scale/README.md) |

## What it is and why it exists

Your shop takes payments through one vendor. The vendor's function names are spread across checkout, refunds and reports. Then the business adds a second vendor. Now every one of those places needs an `if`, and none of them can be tested without calling a real bank.

Programmers have met this shape of problem for decades and settled on a fix: put one small interface of your own in front of the vendors. That fix has a name, **Adapter**. A **design pattern** is a named solution to a design problem that keeps coming back, together with its costs.

The idea of a "pattern language" came from the architect Christopher Alexander. Software borrowed it, and the best-known book, *Design Patterns* by four authors called the **Gang of Four**, lists 23 of them.

The name is the useful part. "Put an adapter in front of it" says in six words what would otherwise take a whiteboard. The danger is the reverse: someone learns the names first and then hunts for places to use them.

A pattern is also tied to the language you write in. In 1996 Peter Norvig argued that 16 of the 23 patterns are simpler, or disappear completely, in Lisp or Dylan, where functions and types are ordinary values. Much of that applies to Python and JavaScript too.

## How it works

Almost every useful pattern does one thing: it separates **what changes** from **what stays the same**, and puts a small interface between the two. An **interface** is the list of operations one piece of code expects from another.

```mermaid
classDiagram
    class Checkout
    class Gateway {
        charge(order_id, paise)
    }
    class FastPayAdapter
    class OldBankAdapter
    class FakeGateway
    Checkout --> Gateway : uses
    Gateway <|.. FastPayAdapter
    Gateway <|.. OldBankAdapter
    Gateway <|.. FakeGateway
```

`Checkout` knows only the interface. Vendors can be added or swapped without touching it, and a test can pass in a fake.

The patterns you will actually meet:

| Pattern | The problem | Usual Python or JavaScript shape | Skip it when |
|---|---|---|---|
| **Strategy** | One step has several versions | Pass a function | There is only one version |
| **Adapter** | Someone else's interface does not fit yours | A small wrapper class | You own both sides: change one |
| **Observer** | Several things must react when something happens | A list of callbacks, or an event bus | One caller, one reaction |
| **Factory** | Choosing what to build is logic of its own | A function, or a dict of constructors | Calling the constructor is enough |
| **Decorator** | Add behaviour around a call: logging, retry, cache | A function that wraps a function | The behaviour belongs inside |
| **Repository** | Business code is full of SQL | A class with methods such as `get` and `save` | Simple create, read, update, delete screens |
| **Dependency injection** | A piece creates its own collaborators, so you cannot replace them | Pass them as arguments | Nothing ever needs replacing |

**Dependency injection** sounds grand and is very small: instead of building its database connection, a function receives one. Martin Fowler's article on the subject says the choice of mechanism matters less than separating the setting up of objects from their use. Large frameworks automate the wiring. In most programs a few lines at start-up are enough.

**Repository** deserves care. Fowler describes it as a collection-like interface between your domain objects and the database. It earns its place when queries are complex and business rules need testing without a database. It does not earn it when each method is a thin copy of one ORM call.

### SOLID in one table

**SOLID** is a set of five design principles collected by Robert C. Martin. They explain why the patterns look the way they do.

| Letter | Name | In plain words |
|---|---|---|
| S | Single responsibility | Keep together what changes for the same reason |
| O | Open-closed | Add behaviour by adding code, not by editing working code |
| L | Liskov substitution | Every implementation must keep the promises of the interface |
| I | Interface segregation | Do not force callers to depend on methods they never use |
| D | Dependency inversion | Business rules should not depend on technical details; both depend on an interface |

Treat these as questions to ask, not rules to obey. Applied everywhere, they produce many tiny classes and code that is hard to follow. Some experienced programmers reject parts of them for that reason and for speed.

## Worked example

**Adapter with dependency injection.** Two vendors disagree about names, units and success codes. All of that stays inside two small classes.

```python
from typing import Protocol

# Two vendor SDKs you cannot change. They disagree about names, units and replies.
class FastPaySDK:
    def make_payment(self, amount_in_paise, ref):
        return {"state": "OK", "id": f"fp-{ref}"}

class OldBankSDK:
    def debit(self, order_no, rupees):
        return 0, f"ob-{order_no}"                      # 0 means success

# The shape the rest of the program wants.
class Gateway(Protocol):
    def charge(self, order_id: str, paise: int) -> str: ...

class FastPay:
    def __init__(self, sdk): self.sdk = sdk
    def charge(self, order_id, paise):
        reply = self.sdk.make_payment(paise, order_id)
        if reply["state"] != "OK":
            raise RuntimeError("payment failed")
        return reply["id"]

class OldBank:
    def __init__(self, sdk): self.sdk = sdk
    def charge(self, order_id, paise):
        code, receipt = self.sdk.debit(order_id, paise / 100)
        if code != 0:
            raise RuntimeError("payment failed")
        return receipt

class FakeGateway:                                      # for tests: no network, no money
    def __init__(self): self.calls = []
    def charge(self, order_id, paise):
        self.calls.append((order_id, paise))
        return "fake-receipt"

def checkout(order_id: str, paise: int, gateway: Gateway) -> str:
    return f"order {order_id} paid, receipt {gateway.charge(order_id, paise)}"

print(checkout("A1", 49900, FastPay(FastPaySDK())))
print(checkout("A2", 12500, OldBank(OldBankSDK())))
fake = FakeGateway()
checkout("T1", 100, fake)
print("the test saw:", fake.calls)
```

Output:

```text
order A1 paid, receipt fp-A1
order A2 paid, receipt ob-A2
the test saw: [('T1', 100)]
```

`checkout` did not change between the three calls. `Protocol` is Python's way to name an interface: any class with a matching `charge` method fits, with no inheritance.

**Observer.** Before: `place` calls email, analytics and loyalty points by name, and a broken analytics service stops the order. After: `place` saves the order and announces it.

```python
class Orders:
    def __init__(self):
        self.listeners = []

    def subscribe(self, listener):
        self.listeners.append(listener)

    def place(self, order_id):
        print(f"saved order {order_id}")          # the one thing that must happen
        for listener in self.listeners:           # everything else reacts to it
            try:
                listener(order_id)
            except Exception as error:
                print(f"  {listener.__name__} failed: {error}")

def send_email(order_id):
    print(f"  email sent for {order_id}")

def update_analytics(order_id):
    raise TimeoutError("analytics is down")

def add_loyalty_points(order_id):
    print(f"  points added for {order_id}")

orders = Orders()
for listener in (send_email, update_analytics, add_loyalty_points):
    orders.subscribe(listener)
orders.place("A1")
```

Output:

```text
saved order A1
  email sent for A1
  update_analytics failed: analytics is down
  points added for A1
```

The cost is visible too. Reading `place`, you can no longer see what happens after an order. And this runs in one process: if it crashes after saving, the reactions are lost. Across services you need a [queue and an outbox](queues_and_events.md).

**A pattern Python makes unnecessary.** A Strategy class hierarchy exists so that you can pass behaviour around. A function already does that.

```python
# The shape you would write in a language without first-class functions
class DiscountStrategy:
    def apply(self, total): raise NotImplementedError

class NoDiscount(DiscountStrategy):
    def apply(self, total): return total

class Festival(DiscountStrategy):
    def apply(self, total): return total - total * 10 // 100

class FlatHundred(DiscountStrategy):
    def apply(self, total): return max(total - 100, 0)

classes = {"none": NoDiscount(), "festival": Festival(), "flat": FlatHundred()}

# The same idea in Python: a function is already a strategy
functions = {
    "none":     lambda total: total,
    "festival": lambda total: total - total * 10 // 100,
    "flat":     lambda total: max(total - 100, 0),
}

for name in ("none", "festival", "flat"):
    print(f"{name:<8} classes: {classes[name].apply(1500)}   functions: {functions[name](1500)}")
```

Output:

```text
none     classes: 1500   functions: 1500
festival classes: 1350   functions: 1350
flat     classes: 1400   functions: 1400
```

The pattern did not vanish; "choose the behaviour at run time" is still there. Only the ceremony went. Move back to a class when a strategy needs its own settings or several related methods. The same applies to **Singleton** (one shared instance): a Python module is loaded once and already behaves that way.

## Where it is used

- **Web frameworks.** Middleware that adds logging or login checks around handlers is the Decorator idea. See [backend services](backend_services.md).
- **User interfaces.** Event listeners in the browser are Observer. So is any "when this changes, redraw that" system.
- **Standard libraries.** `functools.singledispatch` in Python picks a function by the type of its first argument, which covers many uses of the classic **Visitor** pattern.
- **Data access.** Django's model managers and Spring's repository interfaces are relatives of Repository.
- **Integrations.** Payment, message and map providers are commonly wrapped in adapters, so that a change of vendor stays local.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Add an interface now | Easy swapping and testing | One more file to read and one more jump to follow |
| Write the direct code, extract later | Simple code, and the interface fits real needs | A refactoring when the second case arrives |
| Inheritance | Reuse with little code | Tight coupling; a change in the parent ripples down |
| Composition (objects holding objects) | Pieces combine freely | A little more wiring |
| A dependency injection framework | Automatic wiring in very large programs | Magic that is hard to trace and debug |

The Gang of Four themselves advised preferring composition to inheritance. Brandon Rhodes' guide to patterns in Python shows why: features that vary independently multiply subclasses, while composed objects simply add up.

A useful order of questions before adding a pattern:

```mermaid
flowchart TD
    A["Some code is awkward to change or test"] --> B{"Is there a real second case, or a test you cannot write?"}
    B -->|"No"| C["Leave it. Write the simple version"]
    B -->|"Yes"| D{"Does a function or a dict solve it?"}
    D -->|"Yes"| E["Use the function or dict"]
    D -->|"No"| F["Use the smallest pattern that solves it, and name it"]
```

## Common mistakes

1. **Patterns first, problem second.** A factory that builds one kind of thing, a strategy with one strategy. Delete them.
2. **An interface for every class.** If there is one implementation and no fake in tests, the interface is only a second copy of the signatures.
3. **Singleton as a global variable with a nice name.** Shared mutable state makes tests depend on their order. Pass the object in instead.
4. **A repository that hides the database badly.** Loading all orders and filtering them in memory, because the interface had no way to ask a precise question.
5. **Observer with no rule for failure or order.** Decide what happens when a listener raises, and never rely on which listener runs first unless you promise it.
6. **Adapters that leak.** If callers must still check `reply["state"]`, the vendor has not been hidden.

## What strong engineers know

- **Refactor toward patterns.** The second or third real case shows you where the line between stable and changing code actually runs. A guess made on day one usually puts it in the wrong place.
- **The interface belongs to the caller.** Design `Gateway` from what checkout needs, not from what the vendor offers. An interface copied from one vendor will not fit the next one.
- **Testability is the fastest design review.** When a test needs a network, a clock or a real database, a collaborator is being created where it should be passed in.
- **Every layer of indirection is paid by readers.** Code is read far more often than it is extended. An extension point nobody has used in a year is a candidate for removal.
- **Say the name in review, not in the class name.** "This is an adapter" helps a colleague. `AbstractPaymentStrategyFactoryManager` helps nobody.

## Practice

1. **Break the adapter (30 min).** Add a third vendor whose function raises an exception on failure. *Done when* `checkout` is unchanged and all failures reach it as the same error type.
2. **Add a decorator (1 hour).** Wrap any `Gateway` in a `Retrying` class that tries three times, and test it with a fake that fails twice. *Done when* the test proves three calls, and you have written why retrying a payment needs an [idempotency key](api_design.md).
3. **Remove a pattern (1 hour).** Find a class in your own code that has a constructor and one method. Turn it into a function. *Done when* the tests pass and you can say whether it reads better.

## Check yourself

<details><summary>1. You have one payment vendor and no plan for a second. Is an adapter still worth it?</summary>

Often yes, if tests must run without calling the vendor, or the vendor's types would otherwise spread through your code. If neither is true, call the vendor directly and extract the adapter later.
</details>

<details><summary>2. What is the difference between Adapter and Decorator? Both wrap an object.</summary>

An adapter changes the interface so that something fits. A decorator keeps the same interface and adds behaviour, so decorators can be stacked.
</details>

<details><summary>3. A subclass raises "not supported" for a method of its parent. Which principle is broken?</summary>

Liskov substitution. Code written for the parent will fail when given this subclass. Split the interface, or use composition instead of inheritance.
</details>

<details><summary>4. Why do many patterns shrink in Python?</summary>

Functions, classes and modules are values that can be stored and passed around, and duck typing means no declared base class is needed. Several patterns exist mainly to get those abilities.
</details>

<details><summary>5. When does Observer become the wrong choice?</summary>

When the reactions are part of the operation itself and must succeed or fail with it, such as reducing stock when taking an order. Call that directly, inside the same transaction.
</details>

## Watch and read

- [Python Design Patterns](https://www.youtube.com/watch?v=0vJJlVBVTFg), Alex Martelli. What a pattern is, and facade, adapter and friends in the standard library.
- [Stop Writing Classes](https://www.youtube.com/watch?v=o9pEzgHorH0), Jack Diederich, PyCon 2012. The cure for too much ceremony.
- [Python Design Patterns guide](https://python-patterns.guide/gang-of-four/composition-over-inheritance/), Brandon Rhodes. Composition over inheritance, worked through step by step.
- [Inversion of Control Containers and the Dependency Injection pattern](https://martinfowler.com/articles/injection.html), Martin Fowler.

## Sources

Checked December 2026.

- [Peter Norvig, Design Patterns in Dynamic Languages, 1996](https://norvig.com/design-patterns/) (the 16 of 23 claim is in the slides)
- [Robert C. Martin, Solid Relevance](https://blog.cleancoder.com/uncle-bob/2020/10/18/Solid-Relevance.html) (the five principles)
- [Martin Fowler, Repository](https://martinfowler.com/eaaCatalog/repository.html)
- [Martin Fowler, Dependency Injection](https://martinfowler.com/articles/injection.html)
- [Brandon Rhodes, Composition over inheritance](https://python-patterns.guide/gang-of-four/composition-over-inheritance/)
- [Python documentation: functools.singledispatch](https://docs.python.org/3/library/functools.html#functools.singledispatch)

_Last reviewed: 2026-12_
