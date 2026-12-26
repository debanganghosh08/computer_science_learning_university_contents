# Type systems

> Rules that say what kind of value each part of a program may hold, so that a whole class of mistakes is caught by a machine instead of by a user.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [How code runs](how_code_runs.md) | [CSG404](../../03_majors/computer_science_general/year_4/CSG404_programming_language_theory_and_type_systems/README.md), [FND111](../../01_year_1_foundations/semester_2/FND111_programming_ii_object_oriented_and_typed/README.md) |

## What it is and why it exists

In memory, everything is bits. The same 32 bits can be an integer, a decimal number or four characters. A **type** says how to read a value and what you may do with it. You may multiply two numbers. Multiplying two email addresses means nothing.

A **type system** is the set of rules a language uses to stop meaningless operations. It can do this before the program runs, while it runs, or both.

Types also serve people. `def refund(order: Order, amount: Money) -> Receipt` tells a reader what goes in and what comes out, and an editor uses the same facts to complete names and rename safely.

## How it works

### Two questions that are often mixed up

**When are types checked?** A **statically typed** language checks before running (Java, Rust, Go, TypeScript). A **dynamically typed** language checks while running: values carry their type, variables do not (Python, JavaScript, Ruby).

**How much is silently converted?** A **strongly typed** language refuses to guess. A **weakly typed** one converts values to make an operation work. These two words are loose, a scale more than a switch.

| | Stronger: refuses to guess | Weaker: converts silently |
|---|---|---|
| **Static** | Rust, Haskell | C |
| **Dynamic** | Python, Ruby | JavaScript |

```mermaid
flowchart LR
    S["Source code"] --> C["Static type checker"]
    C -->|"type error"| F["Fix it now: nothing has run"]
    C -->|"accepted"| R["Running program"]
    R -->|"run time check fails"| E["Error on the line that was reached"]
    R -->|"checks pass"| O["Result"]
```

A static check covers every path, including the error branch nobody tested. A run time check only sees what actually runs.

### Inference

Static typing does not require writing types everywhere. With **type inference** the checker works them out from how values are used. Most modern languages infer local variables. ML, Haskell and OCaml can infer whole functions.

### Nominal and structural

When are two types compatible? In **nominal** typing, by declared name: a class fits an interface only if it says so (Java). In **structural** typing, by shape: anything with the right members fits (TypeScript, Go interfaces, Python's `Protocol`).

TypeScript is structural, with one extra rule. An object written directly in place may not have unknown properties. This is the whole of `point.ts`:

```typescript
type Point = { x: number; y: number };
function distance(p: Point): number { return Math.hypot(p.x, p.y); }

const pixel = { x: 3, y: 4, colour: "red" };
distance(pixel);                                   // accepted: it has x and y
distance({ x: 3, y: 4, colour: "red" });           // rejected
```

`tsc --strict` (version 5.9.3) prints:

```text
point.ts(6,24): error TS2353: Object literal may only specify known properties, and 'colour' does not exist in type 'Point'.
```

### Generics and variance

**Generics** let one piece of code work for many types while keeping track of which: a `list[str]` gives back strings.

Now the surprising part. A `Dog` is an `Animal`. Is a list of dogs a list of animals? **No**, if the list can be changed. A function that accepts a list of animals may add a cat to it. This is `zoo.py`:

```python
class Animal: ...
class Dog(Animal): ...

def add_animal(zoo: list[Animal]) -> None:
    zoo.append(Animal())

dogs: list[Dog] = [Dog()]
add_animal(dogs)
```

The checker mypy (version 1.20.2) prints:

```text
zoo.py:8: error: Argument 1 to "add_animal" has incompatible type "list[Dog]"; expected "list[Animal]"  [arg-type]
zoo.py:8: note: "list" is invariant -- see https://mypy.readthedocs.io/en/stable/common_issues.html#variance
zoo.py:8: note: Consider using "Sequence" instead, which is covariant
Found 1 error in 1 file (checked 1 source file)
```

**Variance** describes how subtyping of the parts carries over to the whole:

| Variance | Meaning | Safe for |
|---|---|---|
| Covariant | `Box[Dog]` fits where `Box[Animal]` is wanted | Things you only read from |
| Contravariant | `Handler[Animal]` fits where `Handler[Dog]` is wanted | Things that only take values in, such as a callback that handles them |
| Invariant | Neither direction | Things you both read and write |

Java arrays are covariant, a choice made before Java had generics. The hole must then be plugged while the program runs:

```java
public class Main {
    public static void main(String[] args) {
        String[] names = new String[1];
        Object[] things = names;          // allowed: arrays are covariant
        try {
            things[0] = 42;               // type checks, fails when it runs
        } catch (ArrayStoreException e) {
            System.out.println("ArrayStoreException: " + e.getMessage());
        }
    }
}
```

Output:

```text
ArrayStoreException: java.lang.Integer
```

### Sum types

A **product type** (a record or class) holds this **and** that. A **sum type** holds this **or** that: a payment is a card or a UPI transfer or cash. Rust calls them `enum`, TypeScript uses unions, Java has sealed interfaces, Python has `X | Y`.

Their strength is **exhaustiveness**: the checker can tell you when a new case was added and some code does not handle it. In TypeScript the usual trick uses `never`, the type with no values. This is `shape.ts`:

```typescript
type Shape = { kind: "circle"; r: number } | { kind: "square"; side: number };

function area(s: Shape): number {
  switch (s.kind) {                     // the checker narrows s in each branch
    case "circle": return Math.PI * s.r ** 2;
    default: {
      const unhandled: never = s;       // "square" was forgotten
      return unhandled;
    }
  }
}
```

```text
shape.ts(7,13): error TS2322: Type '{ kind: "square"; side: number; }' is not assignable to type 'never'.
```

Using a test such as `s.kind === "circle"` to learn a more exact type inside a branch is called **narrowing**.

### Null safety

In many older languages any reference may be `null`, "no object", and using it crashes. Tony Hoare, who introduced the null reference in 1965, later called it his billion-dollar mistake. The fix is to make absence part of the type: `String?` in Kotlin, `Option<T>` in Rust, `str | None` in Python. The checker then forces you to deal with the empty case before using the value. This is `find.py`, and what mypy prints:

```python
def find(name: str) -> str | None:
    return None

print(find("x").upper())
```

```text
find.py:4: error: Item "None" of "str | None" has no attribute "upper"  [union-attr]
Found 1 error in 1 file (checked 1 source file)
```

### Gradual typing

**Gradual typing** lets typed and untyped code live in one program, so a large codebase can adopt types file by file. Python type hints and TypeScript both work this way. The escape hatch is the type `Any` (or `any`): the checker stops checking whatever it touches.

The types are checked by a separate tool and then ignored or removed. Python does not enforce them:

```python
def double(n: int) -> int:
    return n * 2

try:
    print("5" + 1)
except TypeError as error:
    print("TypeError:", error)

print(repr(double("ab")))       # the hint says int, Python does not check it
```

Output:

```text
TypeError: can only concatenate str (not "int") to str
'abab'
```

The first line is strong typing at work. The second shows that a hint is not a check. Compare JavaScript, which converts rather than refuses:

```javascript
console.log(JSON.stringify("5" + 1));
console.log("5" - 1);
console.log([] + {});
console.log(1 == "1", 1 === "1");
console.log(null + 1, undefined + 1);
```

Output:

```text
"51"
4
[object Object]
true false
1 NaN
```

## Worked example

**Type inference from scratch.** The program below is a small version of the method used by ML-family languages. An unknown type gets a variable. Each operation adds a fact of the form "these two types must be equal". **Unification** solves the facts.

```python
from itertools import count

fresh = count()

def var():
    return ("var", next(fresh))                  # a type we do not know yet

def resolve(t, known):
    while t[0] == "var" and t in known:
        t = known[t]
    return t

def occurs(v, t, known):
    t = resolve(t, known)
    return t == v or (t[0] == "fun" and (occurs(v, t[1], known) or occurs(v, t[2], known)))

def unify(a, b, known):
    """Make two types equal, learning what the unknowns must be."""
    a, b = resolve(a, known), resolve(b, known)
    if a == b:
        return
    if a[0] == "var" and not occurs(a, b, known):
        known[a] = b
    elif b[0] == "var" and not occurs(b, a, known):
        known[b] = a
    elif a[0] == b[0] == "fun":
        unify(a[1], b[1], known)
        unify(a[2], b[2], known)
    else:
        raise TypeError(f"cannot match {show(a, known)} with {show(b, known)}")

def infer(node, env, known):
    if isinstance(node, bool):
        return ("bool",)
    if isinstance(node, int):
        return ("int",)
    if isinstance(node, str):                    # a variable name
        return env[node]
    kind = node[0]
    if kind == "+":
        unify(infer(node[1], env, known), ("int",), known)
        unify(infer(node[2], env, known), ("int",), known)
        return ("int",)
    if kind == "if":
        unify(infer(node[1], env, known), ("bool",), known)
        then = infer(node[2], env, known)
        unify(then, infer(node[3], env, known), known)
        return then
    if kind == "lambda":                         # ("lambda", name, body)
        arg = var()
        body = infer(node[2], {**env, node[1]: arg}, known)
        return ("fun", arg, body)
    if kind == "call":                           # ("call", function, argument)
        result = var()
        unify(infer(node[1], env, known), ("fun", infer(node[2], env, known), result), known)
        return result

def show(t, known, names=None):
    names = {} if names is None else names
    t = resolve(t, known)
    if t[0] == "var":
        return names.setdefault(t, "abcdefgh"[len(names)])
    if t[0] == "fun":
        left = show(t[1], known, names)
        if resolve(t[1], known)[0] == "fun":
            left = f"({left})"
        return f"{left} -> {show(t[2], known, names)}"
    return t[0]

programs = {
    "x => x + 1":         ("lambda", "x", ("+", "x", 1)),
    "f => x => f(f(x))":  ("lambda", "f", ("lambda", "x", ("call", "f", ("call", "f", "x")))),
    "c => if c then 1 else 2": ("lambda", "c", ("if", "c", 1, 2)),
    "1 + true":           ("+", 1, True),
}
for text, tree in programs.items():
    known = {}
    try:
        print(f"{text:24} : {show(infer(tree, {}, known), known)}")
    except TypeError as error:
        print(f"{text:24} : error, {error}")
```

Output:

```text
x => x + 1               : int -> int
f => x => f(f(x))        : (a -> a) -> a -> a
c => if c then 1 else 2  : bool -> int
1 + true                 : error, cannot match bool with int
```

Look at the second line. No types were written, yet the checker found the most general one: give me a function from some type to the same type, and a value of that type, and I return that type. The `occurs` check stops a type from containing itself.

## Where it is used

- **Large codebases.** Teams add TypeScript or Python hints mainly so that changes can be made without reading everything.
- **API boundaries.** Data from a network is unknown. Libraries such as Pydantic or Zod check it at run time and produce a typed value.
- **Databases.** A column type and a `NOT NULL` constraint are a type system for stored data.
- **Safety-critical software.** Stricter languages and subsets rule out classes of error before testing starts.
- **AI-assisted coding.** A type checker is a fast, exact reviewer for code that somebody else, or something else, wrote.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Static typing | Errors found early, safe refactoring, editor help | Time spent satisfying the checker |
| Dynamic typing | Quick experiments, little ceremony | Errors found late; tests must cover more |
| Nominal | Intent is explicit, accidental matches impossible | Adapters for types you do not own |
| Structural | Easy to connect independent code | `UserId` and `OrderId` with the same shape are interchangeable |
| A very expressive type system | More rules enforced by the machine | Long error messages, slow checking, a learning curve |

## Common mistakes

1. **Trusting a type on data from outside.** `JSON.parse(body) as User` checks nothing. Validate at the boundary.
2. **Silencing the checker with `any`, casts or ignore comments.** Each one is a hole that spreads. Prefer `unknown` in TypeScript, which forces you to narrow.
3. **Using `str` for everything.** An email, a user id and a currency code are different things. Small distinct types stop arguments being swapped.
4. **Expecting Python hints to be enforced.** Run a checker such as mypy or pyright in continuous integration.
5. **Modelling states with several booleans.** `is_loading`, `has_error` and `data` allow impossible combinations. One sum type allows only the real ones.

## What strong engineers know

- **Make illegal states impossible to write.** Instead of checking everywhere that a paid order has a payment id, define a `PaidOrder` type that cannot exist without one. The check happens once, where the object is made.
- **Parse, do not just validate.** A function that checks a string and returns a `bool` throws away what it learned. Return an `EmailAddress` and the rest of the program never asks again.
- **A checker proves only what you stated.** Correct types with a wrong formula still give wrong answers. Types remove a class of bugs and leave [tests](../04_software_engineering/testing.md) to check behaviour.
- **Some type systems are unsound on purpose.** An **unsound** system accepts some programs that fail at run time, in exchange for convenience. TypeScript does this, so know where its holes are: `any`, assertions, and index access without `noUncheckedIndexedAccess`.
- **Turn strictness on at the start.** Adding strict null checks to a large old codebase is weeks of work. On a new one it is free. In TypeScript 7, `strict` is on by default.

## Practice

1. **Break a hint (30 min).** Write three Python functions with hints, call them wrongly, run them, then run mypy. *Done when* you can name one mistake each tool would miss.
2. **Model a state machine with a sum type (2 hours).** In TypeScript or Python, model an upload as waiting, uploading with a percentage, done with a URL, or failed with a reason. *Done when* adding a "cancelled" state makes the checker point at every function that must change.
3. **Extend the inferencer (3 hours).** Add strings, `==` and a `("let", name, value, body)` form. *Done when* a mismatch in either branch of an `if` reports which two types clashed.

## Check yourself

<details><summary>1. Is Python weakly typed because variables have no declared type?</summary>

No. Declaring types is about static against dynamic. Python is dynamic and fairly strong: `"5" + 1` raises an error instead of converting.
</details>

<details><summary>2. Why is a mutable list of dogs not a list of animals?</summary>

Code that sees a list of animals may add any animal, such as a cat. The original owner would then find a cat among the dogs.
</details>

<details><summary>3. What does structural typing let you do that nominal typing does not?</summary>

Use a class you did not write, and cannot edit, wherever its shape fits an interface you defined, with no wrapper.
</details>

<details><summary>4. A TypeScript program type checks and still crashes on "cannot read properties of undefined". How?</summary>

Types describe what the code claims, not what arrives. An `any`, a cast, unvalidated JSON or an out-of-range array index can all put `undefined` where the type says otherwise.
</details>

<details><summary>5. What does a sum type give you that a class with optional fields does not?</summary>

Only the valid combinations can be built, and the checker can insist that every case is handled.
</details>

## Watch and read

- [Making Impossible States Impossible](https://www.youtube.com/watch?v=IcgmSRJHu_8), Richard Feldman. Designing types so that bad states cannot exist.
- [Types are like the Weather, Type Systems are like Weathermen](https://www.youtube.com/watch?v=XTl7Jn_kmio), Matthias Felleisen. What type systems can and cannot forecast.
- [TypeScript Handbook: Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html). Unions, guards and exhaustiveness with examples.
- [Null References: The Billion Dollar Mistake](https://www.infoq.com/presentations/Null-References-The-Billion-Dollar-Mistake-Tony-Hoare/), Tony Hoare, QCon London 2009.

## Sources

Checked December 2026.

- [TypeScript Handbook: Object types](https://www.typescriptlang.org/docs/handbook/2/objects.html) (excess property checks)
- [TypeScript Handbook: Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) (`never`)
- [Announcing TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) (`strict` by default)
- [Typing documentation: protocols](https://typing.python.org/en/latest/reference/protocols.html)
- [Python documentation: typing](https://docs.python.org/3/library/typing.html) (hints are not enforced)
- [InfoQ: Tony Hoare on null references](https://www.infoq.com/presentations/Null-References-The-Billion-Dollar-Mistake-Tony-Hoare/)

_Last reviewed: 2026-12_
