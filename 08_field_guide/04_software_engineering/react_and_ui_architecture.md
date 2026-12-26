# React and component architecture

> Describe what the screen should look like for the current data, and let a library work out what to change.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [JavaScript and TypeScript](../02_programming/javascript_typescript.md), [Browsers and frontend performance](browser_and_frontend.md) | [FE302](../../03_majors/frontend_engineering/year_3/FE302_react_and_component_architecture/README.md), [FE401](../../03_majors/frontend_engineering/year_4/FE401_full_stack_frameworks_rendering_data_fetching/README.md) |

## What it is and why it exists

A cart icon shows a count. The count changes when you add an item, remove one, apply a coupon or lose stock. With plain DOM code, each of those places must remember to find the icon and update it. Miss one and the screen lies.

**React** turns this around. You write a function from data to screen. When the data changes, the function runs again, and React updates only the parts of the page that differ. You stop writing "change this element" and start writing "for this data, show this".

A **component** is one such function: a named, reusable piece of the screen. It returns **JSX**, an HTML-like syntax inside JavaScript. The newest release on react.dev at the time of writing is 19.3 (September 2026). Vue, Svelte, Angular and Solid solve the same problem in different ways, and most ideas here carry over.

## How it works

### Props and state

**Props** are inputs a parent passes to a child, and the child must not change them. **State** is data a component remembers between renders. Data flows down as props. Changes travel up as callbacks.

```mermaid
flowchart TD
    App["App: owns the cart"] -->|"items (props)"| Icon["CartIcon: shows the count"]
    App -->|"items (props)"| Page["ProductList"]
    Page -->|"product (props)"| Card["ProductCard"]
    Card -->|"onAdd (callback up)"| App
```

When two components need the same value, move the state to their closest shared parent. This is called **lifting state up**. Then there is one copy, and nothing to keep in sync.

### Render, then commit

React updates the screen in three steps. A **trigger** (the first load, or a state change) causes a **render**, where React calls your components to find out what the screen should be. Then it **commits**: it applies the needed changes to the DOM. The browser paints afterwards.

Comparing the new tree with the old one is called **reconciliation**. React decides what is "the same component" by its type and its position, or by a **key** you give it. Same identity keeps its state. A new identity starts fresh.

A render must be **pure**: same inputs, same output, and no side effects. React may call your component more often than you expect.

### Effects

An **effect** is code that runs after rendering to synchronise with something outside React: a network connection, a timer, a map widget. The React documentation calls it an escape hatch. If no outside system is involved, you usually do not need one.

| Need | Put it in |
|---|---|
| A value computed from props or state | The render itself |
| A response to a click or submit | The event handler |
| Staying connected to an external system | An effect, with a cleanup function |
| Resetting state when the item changes | A different `key` |

### Server Components

A **Server Component** renders ahead of time, on a server or during the build. It can read files or a database directly, and its code is not sent to the browser. It cannot use state or event handlers. Parts that need those are **Client Components**, marked with `"use client"`. React 19 treats Server Components as stable, though the lower-level APIs that frameworks use to build on them may still change between minor versions.

## Worked example

**A tiny virtual DOM diff.** The "virtual DOM" is only a tree of plain objects. This compares two trees and lists the changes, once matching list items by position and once by key.

```javascript
const li = (key, text) => ({ tag: "li", key, children: [text] });
const list = (...items) => ({ tag: "ul", children: items });

function diff(before, after, path, ops, useKeys) {
  if (typeof before === "string") {
    if (before !== after) ops.push(`set text of ${path} to "${after}"`);
    return ops;
  }
  if (before.tag !== after.tag) {
    ops.push(`replace ${path} with <${after.tag}>`);        // different type: rebuild
    return ops;
  }
  const idOf = (node, i) => (useKeys && node.key !== undefined ? node.key : i);
  const old = new Map(before.children.map((child, i) => [idOf(child, i), child]));
  after.children.forEach((child, i) => {
    const id = idOf(child, i);
    if (old.has(id)) {
      diff(old.get(id), child, `${path}/${id}`, ops, useKeys);   // same identity: update in place
      old.delete(id);
    } else {
      ops.push(`insert <${child.tag}> "${child.children[0]}" into ${path} at ${i}`);
    }
  });
  for (const id of old.keys()) ops.push(`remove ${path}/${id}`);
  return ops;
}

const first = list(li("a", "Asha"), li("r", "Ravi"));
const next = list(li("m", "Meena"), li("a", "Asha"), li("r", "Ravi"));   // one new name on top

for (const useKeys of [false, true]) {
  console.log(useKeys ? "matched by key:" : "matched by position:");
  for (const op of diff(first, next, "ul", [], useKeys)) console.log("  " + op);
}
```

Output:

```text
matched by position:
  set text of ul/0/0 to "Meena"
  set text of ul/1/0 to "Asha"
  insert <li> "Ravi" into ul at 2
matched by key:
  insert <li> "Meena" into ul at 0
```

Extra work is the smaller problem. Matched by position, anything remembered by the first row, such as a ticked box or half-typed text, now belongs to Meena. That is the bug behind "use a stable id as the key". This toy ignores reordering, which real React handles.

**Why three updates add only one.** State is a snapshot: it does not change while your handler is running.

```javascript
function makeState(initial) {
  let value = initial;
  return {
    click(handler) {
      const snapshot = value;                 // fixed for this whole click
      const queue = [];
      handler(snapshot, (update) => queue.push(update));
      for (const update of queue) {           // applied together, after the handler ends
        value = typeof update === "function" ? update(value) : update;
      }
      return value;
    },
  };
}

const a = makeState(0);
console.log("set(n + 1) three times ->", a.click((n, set) => { set(n + 1); set(n + 1); set(n + 1); }));

const b = makeState(0);
const add = (current) => current + 1;
console.log("set(add) three times   ->", b.click((n, set) => { set(add); set(add); set(add); }));
```

Output:

```text
set(n + 1) three times -> 1
set(add) three times   -> 3
```

**In real React** this looks as follows. It needs React and a build tool, so no output is shown.

```javascript
import { useEffect, useState } from "react";

export default function Search({ city }) {
  const [query, setQuery] = useState("");
  const [shops, setShops] = useState([]);

  useEffect(() => {
    let ignore = false;                              // guards against a late, stale reply
    fetch(`/api/shops?city=${encodeURIComponent(city)}`)
      .then((reply) => reply.json())
      .then((data) => { if (!ignore) setShops(data); });
    return () => { ignore = true; };                 // cleanup when city changes
  }, [city]);

  const visible = shops.filter((s) => s.name.toLowerCase().includes(query.toLowerCase()));

  return (
    <>
      <label>
        Search <input value={query} onChange={(e) => setQuery(e.target.value)} />
      </label>
      <ul>
        {visible.map((s) => <li key={s.id}>{s.name}</li>)}
      </ul>
    </>
  );
}
```

`visible` is not state. It is computed during render, so it can never be out of date. Error and loading states are left out to keep the sample short; a real screen needs both.

## Where it is used

- **Web applications** with a lot of interaction: dashboards, editors, booking flows.
- **Mobile apps** through React Native, covered in [Mobile development](mobile_development.md).
- **Full-stack frameworks.** React recommends starting with a framework, naming Next.js, React Router and Expo, which add routing, data loading and server rendering.
- **Design systems**, where shared components give every team the same buttons and forms. See [CSS, design systems and accessibility](css_design_systems_accessibility.md).

## Choices and trade-offs

### Where should this data live?

| Kind of data | Good home |
|---|---|
| Used by one component | Local state |
| Shared by a few nearby components | Lifted to their parent |
| Theme, language, current user | Context |
| Filters, page number, selected tab | The URL, so it can be shared and bookmarked |
| Data owned by the server | A data-fetching library or the framework's loader, which handles caching and refetching |
| Complex state shared widely | A state library, once the simpler options hurt |

### Data fetching

Fetching inside effects works but has traps: late replies, no caching, and **waterfalls**, where a child cannot start its request until its parent's has finished. Framework loaders, Server Components and fetching libraries exist to start requests early and reuse results.

### When not to use React

| Situation | Often enough |
|---|---|
| A blog, documentation or marketing site | Static HTML, or a static site generator |
| Forms and lists over a database | Server-rendered pages, perhaps with htmx for partial updates |
| One small interactive widget | Plain JavaScript |
| A rich editor, or lots of shared changing state | A framework such as React |

One team described at DjangoCon Europe 2022 how they replaced their React interface with Django templates and htmx and were happier for it. That is one product, not a rule. Judge by how much state truly lives in the browser.

## Common mistakes

1. **Copying props into state.** The copy goes stale when the prop changes. Use the prop, or compute from it.
2. **An effect that sets state from other state.** It renders twice and can loop. Compute during render.
3. **Array index as key** in a list that can be reordered, filtered or added to at the top.
4. **Changing state in place.** `items.push(x)` keeps the same array, so React may not see a change. Make a new one.
5. **Defining a component inside another.** It is a new type on every render, so its state is lost each time.
6. **One giant context.** Every consumer re-renders when any part changes. Split it by how often values change.

## What strong engineers know

- **Most state problems are duplication problems.** Store the smallest set of facts, such as a selected id, and derive the rest. There is then nothing to keep consistent.
- **Composition beats configuration.** A `Card` that accepts children stays small. A `Card` with fifteen boolean props becomes impossible to change.
- **Measure before memoising.** Use the profiler to find what is slow. React Compiler, now stable, can add much of the memoisation automatically at build time, if the code follows React's rules.
- **The server and client boundary is an architecture decision.** Every client component and its imports are shipped to the user. Keep interactive parts small and near the edges of the tree.
- **Design the unhappy states first.** Loading, empty, error, slow and offline are most of what users notice, and they are hard to add once the component assumes data is always there.

## Practice

1. **Extend the diff (1 hour).** Add changed attributes and report moved keys. *Done when* swapping two items reports moves and no text changes.
2. **Remove an effect (30 min).** Find an effect in your code that only sets state from props or state. Replace it. *Done when* behaviour is the same with one render fewer.
3. **Build a search screen (2 hours).** Type to filter a list fetched from any public API, with loading, empty and error states, and the query in the URL. *Done when* reloading the page restores the search and fast typing never shows stale results.

## Check yourself

<details><summary>1. A child needs to change data owned by its parent. How?</summary>

The parent passes a callback as a prop. The child calls it, the parent updates its state, and the new value flows back down.
</details>

<details><summary>2. Why must rendering be pure?</summary>

React may call a component again, more than once, or throw a result away. Side effects during render would then happen an unpredictable number of times.
</details>

<details><summary>3. You switch chat contacts and the half-typed message stays. What is happening, and what fixes it?</summary>

The same component type is at the same position, so React keeps its state. Give it a key equal to the contact id so that a new contact gets a fresh component.
</details>

<details><summary>4. Can a Server Component handle a button click?</summary>

No. It is not sent to the browser. Render a Client Component for the button and pass it the data it needs.
</details>

<details><summary>5. Why can an effect that fetches data show the wrong result?</summary>

Replies can arrive out of order. An older request may finish last and overwrite the newer one unless the cleanup marks it as ignored or cancels it.
</details>

## Watch and read

- [React: Rethinking best practices](https://www.youtube.com/watch?v=x7cQ3mrcKaY), Pete Hunt, JSConf EU 2013. Why components and re-rendering made sense.
- [A Cartoon Intro to Fiber](https://www.youtube.com/watch?v=ZCuYPiUIONs), Lin Clark, React Conf 2017. How reconciliation can be split into small pieces.
- [From React to htmx on a real-world SaaS product](https://www.youtube.com/watch?v=3GObi93tjZI), David Guillot, DjangoCon Europe 2022. The other side of the argument.
- [You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect), React documentation. The most useful single page after the basics.

## Sources

Checked December 2026.

- [React: versions](https://react.dev/versions)
- [React: Render and commit](https://react.dev/learn/render-and-commit)
- [React: Preserving and resetting state](https://react.dev/learn/preserving-and-resetting-state)
- [React: State as a snapshot](https://react.dev/learn/state-as-a-snapshot)
- [React: You might not need an effect](https://react.dev/learn/you-might-not-need-an-effect)
- [React: Server Components](https://react.dev/reference/rsc/server-components)
- [React: React Compiler](https://react.dev/learn/react-compiler/introduction)
- [React: Creating a React app](https://react.dev/learn/creating-a-react-app)

_Last reviewed: 2026-12_
