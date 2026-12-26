# JavaScript and TypeScript for professionals

> The one language every browser runs, the runtime model that explains its surprises, and the type layer most large projects put on top.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Concurrency and async](concurrency_and_async.md), [Type systems](type_systems.md) | [FE301](../../03_majors/frontend_engineering/year_3/FE301_modern_javascript_and_typescript_in_depth/README.md), [FND114](../../01_year_1_foundations/semester_2/FND114_web_foundations_http_html_css_and_javascript/README.md) |

## What it is and why it exists

**JavaScript** started as a way to make web pages react. It now also runs servers, build tools, desktop and mobile apps, usually through **Node.js** or a similar runtime outside the browser.

The language standard is called **ECMAScript** and gets a new edition every year. ECMAScript 2026 was approved in June 2026. Browsers rarely remove old behaviour, because old pages must keep working. That is why early design mistakes are still there and you have to know them.

**TypeScript** is JavaScript plus type annotations and a checker. The types are removed before the code runs. TypeScript 7.0 (July 2026) rebuilt the compiler in Go for much faster checking, and 7.1 followed in December 2026.

## How it works

### The event loop

Your JavaScript runs on one thread. Slow operations such as network calls are handed to the browser or the operating system. When one finishes, its callback waits in a queue.

```mermaid
flowchart TD
    S["Run the current task to the end"] --> M["Run ALL waiting microtasks (promise callbacks)"]
    M --> R["Browser may redraw the screen"]
    R --> T["Take the next task (timer, click, network)"]
    T --> S
```

A **task** is a unit such as a script, a click handler or a timer callback. A **microtask** is a small job such as a promise callback or the code after `await`. After each task, the whole microtask queue is emptied. So promises run before timers, even a timer of 0 ms, and a chain of microtasks that never ends freezes the page.

Node.js has more stages (timers, I/O polling, `setImmediate`) and an extra queue, `process.nextTick`. A detail that catches people: at the top level of a CommonJS file, `nextTick` callbacks run before promise callbacks. At the top level of an ES module the order is reversed, because the module itself is already running inside the promise queue. Do not write code that depends on it.

### Closures

A function keeps access to the variables of the place where it was written, even after that place has returned. The function plus those variables is a **closure**. Callbacks, module privacy and React hooks all rest on this.

### Prototypes

Objects have a hidden link to another object, the **prototype**. Reading a missing property follows the link.

```mermaid
flowchart LR
    D["dog: name, sound"] -->|"prototype"| A["animal: speak"]
    A -->|"prototype"| O["Object.prototype: toString"]
    O -->|"prototype"| N["null"]
```

`class` is a friendlier syntax over the same mechanism. Methods live once on the prototype and are shared by all instances.

`this` is decided by **how a function is called**: `dog.speak()` sets it to `dog`, while a detached `loose()` has no object. Arrow functions have no `this` of their own and use the surrounding one, which is why they suit callbacks.

### Promises and async/await

A **promise** is an object for a result that is not ready yet. It is pending, then either fulfilled or rejected, once. `await` pauses only the current async function, not the program.

| Combinator | Finishes when | Use for |
|---|---|---|
| `Promise.all` | All succeed, or the first one fails | You need every result |
| `Promise.allSettled` | All have finished | Partial results are useful |
| `Promise.race` | The first one finishes, either way | Timeouts |
| `Promise.any` | The first one succeeds | Several equivalent sources |

`Promise.all` does not cancel the others when one fails. To stop a `fetch`, pass an `AbortSignal`.

### Modules

**ES modules** (`import`, `export`) are the standard. They are always in strict mode, have their own scope, and imports are **live read-only views** of the exporter's variables. **CommonJS** (`require`) is the older Node.js system and still common in packages. Current Node.js versions can `require` an ES module, provided nothing in it uses top-level `await`.

### TypeScript: narrowing and generics

A value that may be one of several types is a **union**. Tests such as `typeof`, `in` or a tag field **narrow** it. **Generics** keep the link between input and output types.

```typescript
type Result<T> =
  | { ok: true; value: T }
  | { ok: false; error: string };

function parseAge(input: unknown): Result<number> {
  if (typeof input !== "string") {                 // input: unknown
    return { ok: false, error: "not text" };
  }
  const age = Number(input);                       // input: string
  return Number.isInteger(age) && age >= 0
    ? { ok: true, value: age }
    : { ok: false, error: "not an age" };
}

const result = parseAge("41");
if (result.ok) {
  result.value.toFixed(0);                         // only the success branch has value
} else {
  result.error.toUpperCase();
}

function pluck<T, K extends keyof T>(items: T[], key: K): T[K][] {
  return items.map((item) => item[key]);
}

const names: string[] = pluck([{ name: "Asha", age: 30 }], "name");

function isUser(value: unknown): value is { name: string } {
  return typeof value === "object" && value !== null
    && "name" in value && typeof value.name === "string";
}

const config = { port: 8080, host: "localhost" } satisfies Record<string, string | number>;
config.port.toFixed(0);                            // still known to be a number
```

This needs the TypeScript compiler. `unknown` means "anything, and prove what it is before use". `value is { name: string }` is a **type predicate**: you promise the checker what a `true` result means, and it believes you. `satisfies` checks a value against a type without losing the more exact type.

Node.js can run `.ts` files directly by stripping the types (stable since version 24.12). It does **no type checking**, ignores `tsconfig.json`, and rejects syntax that needs generated code, such as `enum`. Run `tsc --noEmit` in continuous integration.

## Worked example

**Predict the order, then read the output.**

```javascript
const log = [];

setTimeout(() => {
  log.push("6 timeout callback (a task)");
  console.log(log.join("\n"));
}, 0);

Promise.resolve().then(() => log.push("3 promise callback (a microtask)"));
queueMicrotask(() => log.push("4 queueMicrotask (a microtask)"));

(async () => {
  log.push("1 async function runs at once, up to its first await");
  await null;
  log.push("5 code after await (a microtask)");
})();

log.push("2 end of the script");
```

Output:

```text
1 async function runs at once, up to its first await
2 end of the script
3 promise callback (a microtask)
4 queueMicrotask (a microtask)
5 code after await (a microtask)
6 timeout callback (a task)
```

The script itself is one task, so lines 1 and 2 come first. Then the microtasks run in the order they were queued. The timer waits for its own turn.

**Closures, prototypes, `this` and classic traps.** These samples are ES modules, which are always strict. In an old non-strict script, `this` in the detached call would be the global object and no error would be thrown.

```javascript
// Closures: the inner functions keep the variable alive, and private.
function makeCounter() {
  let count = 0;
  return { next: () => ++count, peek: () => count };
}
const a = makeCounter();
const b = makeCounter();
a.next(); a.next(); b.next();
console.log("closures:", a.peek(), b.peek(), a.count);

// Prototypes: objects delegate missing properties to another object.
const animal = { speak() { return `${this.name} says ${this.sound}`; } };
const dog = Object.create(animal);
Object.assign(dog, { name: "Rex", sound: "woof" });
console.log("prototype:", dog.speak(), Object.hasOwn(dog, "speak"), Object.getPrototypeOf(dog) === animal);

// `this` depends on how a function is called, not where it was written.
const loose = dog.speak;
try {
  loose();
} catch (error) {
  console.log("lost this:", error.constructor.name);
}
console.log("bound:", dog.speak.bind(dog)());

// Traps.
console.log([10, 1, 5].sort(), [10, 1, 5].sort((x, y) => x - y));
console.log(0 || 100, 0 ?? 100);
console.log(["1", "2", "3"].map(parseInt));
console.log(0.1 + 0.2 === 0.3, NaN === NaN, typeof null);
```

Output:

```text
closures: 2 1 undefined
prototype: Rex says woof false true
lost this: TypeError
bound: Rex says woof
[ 1, 10, 5 ] [ 1, 5, 10 ]
100 0
[ 1, NaN, NaN ]
false false object
```

Some lines need a word. `sort` compares values as strings unless you give a comparison. `||` replaces any falsy value, including 0, while `??` replaces only `null` and `undefined`. `map` passes the index as a second argument, and `parseInt` reads it as the number base. `typeof null` says `"object"`, an old mistake that was never removed.

**Promises in practice.** The delays stand in for network calls.

```javascript
const wait = (ms, value, fail = false) =>
  new Promise((resolve, reject) => setTimeout(() => (fail ? reject(new Error(value)) : resolve(value)), ms));

const all = await Promise.all([wait(30, "users"), wait(10, "orders")]);
console.log("all:", all);                                  // in request order

try {
  await Promise.all([wait(30, "users"), wait(10, "stock is down", true)]);
} catch (error) {
  console.log("all rejected:", error.message);             // first failure wins
}

const settled = await Promise.allSettled([wait(10, "users"), wait(20, "stock is down", true)]);
console.log("allSettled:", settled.map((r) => r.status));

console.log("race:", await Promise.race([wait(50, "slow"), wait(10, "fast")]));

const squares = async (n) => { await wait(5, null); return n * n; };
const out = [];
[1, 2, 3].forEach(async (n) => out.push(await squares(n)));
console.log("after forEach:", out);                        // forEach did not wait
console.log("with map:", await Promise.all([1, 2, 3].map(squares)));
```

Output:

```text
all: [ 'users', 'orders' ]
all rejected: stock is down
allSettled: [ 'fulfilled', 'rejected' ]
race: fast
after forEach: []
with map: [ 1, 4, 9 ]
```

The empty array is a very common bug: `forEach` ignores the promises its callback returns. Use `for...of` with `await` to go one at a time, or `map` with `Promise.all` to go together.

## Where it is used

- **Every web front end**, with React, Vue, Angular, Svelte or none of them.
- **Servers and APIs** on Node.js, especially where the work is mostly waiting on databases and other services.
- **Edge and serverless functions**, which favour fast start-up.
- **Tooling.** Editors, bundlers and linters are often written in it or configured with it.
- **Desktop and mobile apps** through Electron and React Native.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Plain JavaScript | No build step | Type errors appear at run time |
| TypeScript | Safer changes, better editor help | Configuration, and types that can be wrong about outside data |
| Node type stripping | Run `.ts` with no build | No checking, erasable syntax only |
| ES modules | The standard, better dead code removal | Friction with some older packages |
| A framework | Structure and conventions | Its own rules, upgrades, more code sent to users |

For a server, use a long-term support (LTS) release of Node.js. In December 2026 that means 26 or 24, with 22 still supported. From version 27 Node.js moves to one major release a year, and every major release becomes LTS.

## Common mistakes

1. **Blocking the thread** with a large loop, `JSON.parse` on a huge string or a synchronous file read in a server.
2. **Unhandled rejections.** A promise that nobody awaits or catches can crash a Node.js process.
3. **`await` inside a loop when the calls are independent.** The waits add up.
4. **`==` instead of `===`.** It converts types by rules nobody remembers.
5. **Believing the types of outside data.** `await res.json()` is not a `User` because you wrote so. Validate it.
6. **Using `any` to make an error go away.** It switches checking off for everything it touches. Use `unknown`.
7. **Using floats or large numbers for money and IDs.** Integers are exact only up to `Number.MAX_SAFE_INTEGER`. Use whole paise, `BigInt` or strings.

## What strong engineers know

- **Latency bugs are usually ordering bugs.** When the user types fast, an older search response can arrive after a newer one. Cancel the old request or ignore stale results.
- **Every listener, timer and interval needs an owner that removes it.** Closures keep what they captured alive, so forgotten listeners are the usual [memory leak](memory_management.md).
- **The bundle is a cost users pay.** Each dependency is downloaded, parsed and run on a phone that may be slow. Check what a package brings before adding it, and also who maintains it.
- **Good TypeScript types describe states, not shapes.** A union with a `status` tag beats five optional fields, because the checker then knows which fields exist in each state.
- **Check the runtime, not the tutorial.** Advice ages quickly here. Temporal, the new date and time API, is finished and listed for ECMAScript 2027, so confirm that your target runtimes have it before replacing `Date`.

## Practice

1. **Order puzzle (1 hour).** Write ten lines mixing `setTimeout`, promises and `await`. Predict, then run. *Done when* you can predict three new versions correctly.
2. **Build `withTimeout` and `pool` (3 hours).** One rejects a promise that takes too long; the other runs at most N async jobs at once. *Done when* tests with fake delays show the limit is never exceeded.
3. **Type an API (3 hours).** Fetch JSON from a public API, validate it by hand with type guards, and remove every `any`. *Done when* `tsc --strict` passes and bad data produces a clear message.

## Check yourself

<details><summary>1. Why does a promise callback run before setTimeout(fn, 0)?</summary>

Promise callbacks are microtasks, and all of them run when the current task ends, before the loop takes the next task. The timer is a task.
</details>

<details><summary>2. What does a closure capture: the value or the variable?</summary>

The variable. If it changes later, the function sees the new value. With `let` in a `for` loop, each iteration gets a fresh variable.
</details>

<details><summary>3. Why does passing obj.method as a callback often fail?</summary>

The function is called without the object, so `this` is not `obj`. Use `obj.method.bind(obj)` or wrap it in an arrow function.
</details>

<details><summary>4. What is the difference between any and unknown?</summary>

Both accept every value. `any` lets you do anything with it; `unknown` lets you do nothing until you narrow it.
</details>

<details><summary>5. A TypeScript file runs under Node but has a type error. How is that possible?</summary>

Node only removes the annotations. Nothing checked them. Only the compiler or an editor reports type errors.
</details>

## Watch and read

- [What the heck is the event loop anyway?](https://www.youtube.com/watch?v=8aGhZQkoFbQ), Philip Roberts, JSConf EU. The call stack and queues, animated.
- [In the Loop](https://www.youtube.com/watch?v=cCOL7MC4Pl0), Jake Archibald, JSConf.Asia 2018. Tasks, microtasks and screen drawing.
- [MDN: Closures](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures). The reference explanation with examples.
- [TypeScript Handbook: Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html). The most useful chapter to read first.

## Sources

Checked December 2026.

- [Ecma International: ECMA-262](https://ecma-international.org/publications-and-standards/standards/ecma-262/) (ECMAScript 2026, June 2026)
- [TC39 finished proposals](https://github.com/tc39/proposals/blob/main/finished-proposals.md) (publication years)
- [Announcing TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) and [7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/)
- [MDN: JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model)
- [MDN: modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) and [prototype chain](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Inheritance_and_the_prototype_chain)
- [Node.js: the event loop](https://nodejs.org/learn/asynchronous-work/event-loop-timers-and-nexttick)
- [Node.js: running TypeScript](https://nodejs.org/api/typescript.html) and [loading ES modules with require](https://nodejs.org/api/modules.html)
- [Node.js releases](https://nodejs.org/en/about/previous-releases) and [the new release schedule](https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule)

_Last reviewed: 2026-12_
