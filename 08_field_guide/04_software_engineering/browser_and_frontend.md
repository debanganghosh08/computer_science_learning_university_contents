# How browsers work, and frontend performance

> What happens between receiving HTML and showing pixels, and why a page feels fast or slow.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [JavaScript and TypeScript](../02_programming/javascript_typescript.md), [DNS, HTTP and TLS](../03_cs_core/dns_http_tls.md) | [FE304](../../03_majors/frontend_engineering/year_3/FE304_browser_internals_and_web_performance/README.md) |

## What it is and why it exists

You open a shopping page on a mid-range phone. The text appears late. When it does, you reach for "Buy", a banner loads above it, and you tap something else. You tap again and nothing happens for half a second.

Each of those is a separate problem with a separate cause: slow loading, layout moving, and a busy main thread. To fix them you need to know what the browser is doing.

A browser turns three kinds of text into an interactive picture. **HTML** says what is on the page, **CSS** says how it looks and **JavaScript** changes both while you use it. All of this comes over a network you do not control, and runs on a device you did not choose.

## How it works

### From bytes to pixels

```mermaid
flowchart LR
    H["HTML"] --> DOM["DOM tree"]
    C["CSS"] --> CSSOM["CSSOM tree"]
    DOM --> R["Render tree: what is visible"]
    CSSOM --> R
    R --> L["Layout: size and position"]
    L --> P["Paint: draw into layers"]
    P --> X["Composite: assemble layers"]
```

1. **Parse.** The browser reads HTML as it arrives and builds the **DOM** (Document Object Model), a tree of objects. It reads CSS into a second tree, the **CSSOM**.
2. **Render tree.** It combines them and leaves out what will not be shown, such as anything with `display: none`.
3. **Layout.** It works out where every box goes and how big it is.
4. **Paint and composite.** It draws pixels into layers and stacks the layers.

CSS **blocks rendering**: the browser waits for it, because a later rule may change an earlier one. A plain `<script>` in the page **blocks parsing** while it downloads and runs, unless marked `defer` or `async`.

After the first paint, a change may repeat only part of this work:

| You change | Work needed | Example |
|---|---|---|
| Geometry | Style, layout, paint, composite | `width`, `top` |
| Appearance only | Style, paint, composite | `color`, `box-shadow` |
| What the compositor can handle | Style, composite | `transform`, `opacity` |

That is why smooth animations usually move things with `transform` instead of `top` or `left`. At 60 frames per second there are about 16.7 ms per frame, and web.dev advises keeping your own work near 10 ms.

### The event loop

One **main thread** runs your JavaScript, handles input and does rendering. An **event loop** decides what runs next.

```mermaid
flowchart TD
    T["Take one task: a script, a timer, a click"] --> M["Run all microtasks: promise callbacks"]
    M --> Q{"Time to draw a frame?"}
    Q -->|"Yes"| R["Animation callbacks, style, layout, paint"]
    Q -->|"No"| T
    R --> T
```

A **task** is one unit of queued work. A **microtask**, such as the code after `await`, runs as soon as the current code finishes, before anything else. While any of this runs, the page cannot respond or redraw. A long loop freezes it.

### Core Web Vitals

Google's three measures of how a page feels. They are judged at the **75th percentile** of real page loads, separately for mobile and desktop.

| Metric | Question | Good | Poor |
|---|---|---|---|
| **LCP**, Largest Contentful Paint | When did the main content appear? | 2.5 s or less | over 4 s |
| **INP**, Interaction to Next Paint | How long from a tap or key press to visible response? | 200 ms or less | over 500 ms |
| **CLS**, Cumulative Layout Shift | How much did things jump around? | 0.1 or less | over 0.25 |

Values in between are "needs improvement". INP replaced the older First Input Delay in March 2024.

## Worked example

**The render tree is the DOM minus what is hidden.** A very small model, using Python's HTML parser:

```python
from html.parser import HTMLParser

HTML = """<body><h1>Menu</h1><ul><li>Dosa</li><li class="sold-out">Idli</li></ul>
<aside><p>Old offer</p></aside></body>"""
CSS = {"aside": "none", ".sold-out": "none"}          # selector -> value of "display"

class Node:
    def __init__(self, tag, classes=(), text=""):
        self.tag, self.classes, self.text, self.children = tag, classes, text, []

class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__()
        self.root = Node("document")
        self.open = [self.root]                        # stack of elements not yet closed

    def handle_starttag(self, tag, attrs):
        node = Node(tag, tuple((dict(attrs).get("class") or "").split()))
        self.open[-1].children.append(node)
        self.open.append(node)

    def handle_endtag(self, tag):
        self.open.pop()

    def handle_data(self, data):
        if data.strip():
            self.open[-1].children.append(Node("#text", text=data.strip()))

def hidden(node):
    selectors = [node.tag] + ["." + c for c in node.classes]
    return any(CSS.get(s) == "none" for s in selectors)

def show(node, depth=0, render_only=False):
    if render_only and hidden(node):
        return                                         # the element and everything inside it
    print("  " * depth + (f'"{node.text}"' if node.tag == "#text" else node.tag))
    for child in node.children:
        show(child, depth + 1, render_only)

builder = TreeBuilder()
builder.feed(HTML)
print("DOM:")
show(builder.root.children[0], 1)
print("Render tree:")
show(builder.root.children[0], 1, render_only=True)
```

Output:

```text
DOM:
  body
    h1
      "Menu"
    ul
      li
        "Dosa"
      li
        "Idli"
    aside
      p
        "Old offer"
Render tree:
  body
    h1
      "Menu"
    ul
      li
        "Dosa"
```

**Predict the order, then run it.** This one runs in Node, which follows the same rule for tasks and microtasks here.

```javascript
const log = [];

log.push("1 script starts");
setTimeout(() => {
  log.push("5 timer (a task)");
  queueMicrotask(() => log.push("6 microtask queued by the timer"));
}, 0);
setTimeout(() => {
  log.push("7 second timer (a later task)");
  console.log(log.join("\n"));
}, 0);
Promise.resolve()
  .then(() => log.push("3 promise callback (a microtask)"))
  .then(() => log.push("4 chained callback, still before any timer"));
log.push("2 script ends");
```

Output:

```text
1 script starts
2 script ends
3 promise callback (a microtask)
4 chained callback, still before any timer
5 timer (a task)
6 microtask queued by the timer
7 second timer (a later task)
```

A delay of 0 does not mean "now". It means "in a later task".

**Judge field data the way Core Web Vitals do**, and always split by device.

```python
from math import ceil

LIMITS = {"LCP": (2.5, 4.0), "INP": (200, 500)}       # (good up to, poor above): seconds, ms

def p75(values):
    ordered = sorted(values)
    return ordered[ceil(0.75 * len(ordered)) - 1]     # nearest-rank method

def rating(metric, value):
    good, poor = LIMITS[metric]
    return "good" if value <= good else "poor" if value > poor else "needs improvement"

visits = {                                            # example field data: most visitors on desktop
    "LCP": {"desktop": [0.8, 0.9, 1.0, 1.1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.8, 2.0],
            "mobile":  [1.9, 2.6, 3.4, 4.6]},
    "INP": {"desktop": [32, 40, 48, 56, 64, 64, 72, 80, 88, 96, 104, 120],
            "mobile":  [160, 240, 320, 560]},
}
for metric, groups in visits.items():
    groups["all together"] = groups["desktop"] + groups["mobile"]
    for name in ("all together", "desktop", "mobile"):
        value = p75(groups[name])
        print(f"{metric}  {name:<13} p75 {value:>6}  -> {rating(metric, value)}")
```

Output:

```text
LCP  all together  p75    1.9  -> good
LCP  desktop       p75    1.5  -> good
LCP  mobile        p75    3.4  -> needs improvement
INP  all together  p75    120  -> good
INP  desktop       p75     88  -> good
INP  mobile        p75    320  -> needs improvement
```

The combined numbers look fine while phone users are having a worse time.

## Where it is used

- **Every website and web app**, and desktop or mobile apps built on a web view.
- **Debugging.** The Performance panel in browser developer tools shows tasks, layout, paint and each metric on a timeline.
- **Release checks.** Lab tools such as Lighthouse catch regressions before users do.
- **Field monitoring.** Real user measurements show how your actual visitors, on their devices and networks, experience the site.

## Choices and trade-offs

### Fixing each metric

| Metric | Usual causes | First things to try |
|---|---|---|
| LCP | Slow server, main image found late, large files, blocking CSS or scripts | Cache at a CDN; put the image in the HTML and never lazy-load it; compress and resize |
| INP | Long tasks, heavy event handlers, very large DOM | Do less in the handler; split work and yield; move computation to a worker |
| CLS | Images, ads or embeds without reserved space; late banners; font swaps | Set `width` and `height`; reserve space; insert content below what the user is reading |

### Bundling

A **bundler** joins your modules into files the browser can load.

| Technique | What it does | Watch out for |
|---|---|---|
| Minification | Removes spaces and shortens names | Keep source maps for debugging |
| Tree shaking | Drops code nobody imports | Modules with side effects cannot be dropped safely |
| Code splitting | Loads each page's code only when needed | Too many tiny files, or a waterfall of requests |
| Long caching with hashed names | A changed file gets a new name | The HTML that names the files must stay fresh |

### Where to build the HTML

**Client-side rendering** sends a nearly empty page and builds it with JavaScript. **Server-side rendering** sends ready HTML, which shows content sooner, then JavaScript attaches behaviour (**hydration**). **Static generation** builds the HTML once, ahead of time, and is the cheapest to serve when content rarely changes. See [React and component architecture](react_and_ui_architecture.md).

## Common mistakes

1. **Testing only on a fast laptop on office wifi.** Throttle the CPU and network, or use a real budget phone.
2. **Lazy-loading the main image.** It delays the very thing LCP measures.
3. **Reading layout inside a write loop.** Asking for `offsetHeight` after changing styles forces the browser to do layout at once. In a loop this repeats many times. Read everything first, then write.
4. **Shipping a whole library for one function.** Check the size of a dependency before adding it.
5. **Images far larger than they are shown.** Serve sizes that fit the screen, in a modern format.
6. **Trusting a lab score alone.** A lab run cannot tell you how real users tap, scroll and wait.

## What strong engineers know

- **JavaScript costs more than its download size.** A byte of script costs more than a byte of image, because script must also be parsed, compiled and run, mostly on the main thread. Cheap phones feel this most.
- **Find the LCP element before optimising.** Its delay splits into server response, late discovery, download and waiting to render. Each needs a different fix, so measure the split first.
- **The platform already does a lot.** Native lazy loading, `<dialog>`, CSS animations and form validation need little or no script, and they stay off your bundle.
- **Performance is a budget, not a clean-up.** Agree limits for script size and vitals and check them on every change. Winning back a slow app later is far harder.
- **The main thread is a shared queue.** Your code, third-party tags and the framework all wait in it. A single analytics or chat script can ruin responsiveness, so measure what each one adds.

## Practice

1. **Watch the loop (30 min).** Add `await` inside the timer callback of the JavaScript sample and predict the new order. *Done when* prediction and output match.
2. **Audit a real page (1 hour).** Record a load in the developer tools with CPU and network throttled. *Done when* you can name the LCP element, the longest task and the largest layout shift.
3. **Fix one metric (2 hours).** Build a page with an unsized image and a 300 ms click handler, then repair both. *Done when* the tools show no shift and the interaction is under 200 ms.

## Check yourself

<details><summary>1. Why is animating transform smoother than animating left?</summary>

Changing left changes geometry, so layout and paint run again. A transform can usually be handled by the compositor alone.
</details>

<details><summary>2. A promise callback and a timeout of 0 are both queued. Which runs first?</summary>

The promise callback. Microtasks are all run after the current task, before the next task, and a timer is a task.
</details>

<details><summary>3. A page has a good average LCP but fails Core Web Vitals. How?</summary>

The judgement uses the 75th percentile, per device type. A quarter or more of loads on one device can be slow while the average looks fine.
</details>

<details><summary>4. A button feels dead for a second after page load. What is the likely cause?</summary>

The main thread is busy, often parsing and running a large script or hydrating. The click waits in the queue. Ship less script or split the work.
</details>

<details><summary>5. Why set width and height on an image that is resized by CSS anyway?</summary>

The browser gets the aspect ratio before the file arrives and reserves the right space, so nothing jumps when it loads.
</details>

## Watch and read

- [In the Loop](https://www.youtube.com/watch?v=cCOL7MC4Pl0), Jake Archibald, JSConf.Asia 2018. Tasks, microtasks and frames, drawn clearly.
- [What the heck is the event loop anyway?](https://www.youtube.com/watch?v=8aGhZQkoFbQ), Philip Roberts, JSConf EU. A gentler start.
- [MDN: Critical rendering path](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Critical_rendering_path). The steps from HTML to pixels.
- [web.dev: Web Vitals](https://web.dev/articles/vitals). The current metrics and how to measure them.

## Sources

Checked December 2026.

- [web.dev: Web Vitals](https://web.dev/articles/vitals)
- [web.dev: How the Core Web Vitals thresholds were defined](https://web.dev/articles/defining-core-web-vitals-thresholds)
- [web.dev: Rendering performance](https://web.dev/articles/rendering-performance)
- [web.dev: Optimize LCP](https://web.dev/articles/optimize-lcp)
- [web.dev: Optimize CLS](https://web.dev/articles/optimize-cls)
- [web.dev: Optimize INP](https://web.dev/articles/optimize-inp)
- [web.dev: INP becomes a Core Web Vital](https://web.dev/blog/inp-cwv-march-12)
- [MDN: Critical rendering path](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Critical_rendering_path)
- [MDN: Using microtasks](https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API/Microtask_guide)

_Last reviewed: 2026-12_
