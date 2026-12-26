# CSS, design systems and accessibility

> Make interfaces that lay out well, stay consistent across a team, and work for people who cannot see, hear or use a mouse as you do.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Browsers and frontend performance](browser_and_frontend.md) | [FE303](../../03_majors/frontend_engineering/year_3/FE303_css_design_systems_and_accessibility/README.md), [QAE403](../../03_majors/software_quality_test_engineering/year_4/QAE403_security_and_accessibility_testing/README.md) |

## What it is and why it exists

A form looks fine on the designer's screen. A user with low vision cannot read the grey hint text. Someone using only a keyboard cannot reach the date picker. A blind user hears "clickable, clickable" where the buttons should be.

Three skills meet here:

- **CSS** (Cascading Style Sheets) controls how a page looks and how it adapts to each screen.
- A **design system** is a shared set of decisions and components, so that twenty screens do not invent twenty kinds of button.
- **Accessibility** means people with disabilities can perceive, understand and operate the product. It is often shortened to **a11y**.

They belong together: a fix made once in a shared button fixes every screen that uses it.

## How it works

### The cascade

Many rules can set the same property on one element. The **cascade** picks the winner, checking in this order:

```mermaid
flowchart TD
    A["Two rules set the same property"] --> B{"Different origin or importance?"}
    B -->|"Yes"| W1["Origin and !important decide"]
    B -->|"No"| C{"Different cascade layer?"}
    C -->|"Yes"| W2["For normal rules, the later layer wins"]
    C -->|"No"| D{"Different specificity?"}
    D -->|"Yes"| W3["The more specific selector wins"]
    D -->|"No"| E{"Different scoping proximity?"}
    E -->|"Yes"| W4["The closer scope root wins"]
    E -->|"No"| W5["The rule written last wins"]
```

One case sits between the first two checks: an inline `style` attribute beats normal rules from any layer or selector.

**Specificity** counts, in order, id selectors, then classes (with attributes and pseudo-classes), then element names. One id beats any number of classes. **Cascade layers** (`@layer`) let you say that, for example, component styles beat base styles whatever the selectors are.

### Layout

| Tool | Thinks in | Use it for |
|---|---|---|
| Normal flow | Blocks and lines of text | Articles and most content |
| **Flexbox** | One direction, sized by content | Toolbars, a row of chips, centring |
| **Grid** | Rows and columns together | Page layout, card galleries, forms |

```css
.cards {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(min(16rem, 100%), 1fr));  /* as many as fit */
  gap: 1rem;
}
.toolbar { display: flex; flex-wrap: wrap; gap: 0.5rem; align-items: center; }
```

The grid rule adapts from phone to wide screen with no media query. Use relative units such as `rem`, so that text and spacing follow the user's font size.

### Design tokens

A **token** is a named design decision: `colour.text.muted`, `space.medium`. Code refers to the name, so a change or a dark theme happens in one place. The Design Tokens Community Group published the first stable version of a shared file format, 2025.10:

```json
{
  "brand": {
    "primary": { "$type": "color", "$value": { "colorSpace": "srgb", "components": [0, 0.4, 0.8] } }
  },
  "button": {
    "background": { "$type": "color", "$value": "{brand.primary}" }
  }
}
```

In CSS, tokens usually become custom properties such as `--colour-text-muted`.

### Accessibility

The main standard is **WCAG** (Web Content Accessibility Guidelines) **2.2**, a W3C Recommendation. It has three levels, A, AA and AAA. Most teams and many laws aim at AA; check which rules apply to your product. Its four principles are that content must be **perceivable, operable, understandable and robust**.

| Criterion | Level | In plain words |
|---|---|---|
| 1.4.3 Contrast | AA | Text 4.5:1 against its background; large text 3:1 |
| 1.4.11 Non-text contrast | AA | Controls and meaningful graphics 3:1 |
| 2.5.8 Target size | AA | Targets at least 24 by 24 CSS pixels, or spaced well enough, with some exceptions |
| 2.4.11 Focus not obscured | AA | A focused item is not completely hidden, for example by a sticky bar |
| 3.3.8 Accessible authentication | AA | Logging in must not force a memory test or puzzle with no other way |

**Large text** means at least 18 point (24 px), or 14 point bold (about 18.5 px).

**Semantic HTML** does much of the work for free. A **screen reader** reads the page aloud or in braille, and relies on each element's role and name.

```text
<div class="btn" onclick="pay()">Pay</div>    Not focusable, no keyboard, not announced as a button
<button type="button" onclick="pay()">Pay</button>    All three, built in
<label for="phone">Phone</label> <input id="phone" type="tel">    The field has a name
```

**ARIA** attributes add roles and states where HTML has no element for them. The W3C's authoring guide warns that no ARIA is better than bad ARIA: a role is a promise, and you must then build the keyboard behaviour yourself.

## Worked example

**Check the colour pairs your product uses.** WCAG defines a **relative luminance** for each colour and a ratio between two of them, from 1:1 to 21:1.

```python
def luminance(hex_colour):
    channels = [int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b          # the eye is most sensitive to green

def contrast(a, b):
    light, dark = sorted((luminance(a), luminance(b)), reverse=True)
    return (light + 0.05) / (dark + 0.05)

# Design tokens: the text/background pairs this product actually uses
pairs = [
    ("body text",      "#1f2937", "#ffffff", 4.5),
    ("muted text",     "#9ca3af", "#ffffff", 4.5),
    ("muted, fixed",   "#6b7280", "#ffffff", 4.5),
    ("white on green", "#ffffff", "#22c55e", 4.5),
    ("large heading",  "#6b7280", "#f3f4f6", 3.0),
    ("focus ring",     "#2563eb", "#ffffff", 3.0),
]
for name, text, background, needed in pairs:
    ratio = contrast(text, background)
    verdict = "pass" if ratio >= needed else "FAIL"      # never round up before comparing
    print(f"{name:<15} {text} on {background}  {ratio:5.2f}:1  needs {needed}:1  {verdict}")
```

Output:

```text
body text       #1f2937 on #ffffff  14.68:1  needs 4.5:1  pass
muted text      #9ca3af on #ffffff   2.54:1  needs 4.5:1  FAIL
muted, fixed    #6b7280 on #ffffff   4.83:1  needs 4.5:1  pass
white on green  #ffffff on #22c55e   2.28:1  needs 4.5:1  FAIL
large heading   #6b7280 on #f3f4f6   4.39:1  needs 3.0:1  pass
focus ring      #2563eb on #ffffff   5.17:1  needs 3.0:1  pass
```

The two failures are very common choices: pale grey hints and white text on a bright button. The "large heading" pair passes only because it is large; the same colours in body text would fail.

**A cascade you can predict.** This models layer, then specificity, then order, for rules with the same origin and importance.

```python
rules = [  # (layer, specificity as (ids, classes, elements), colour, selector), in file order
    ("base",       (0, 0, 1), "black", "a"),
    ("base",       (1, 0, 1), "purple", "#menu a"),
    ("components", (0, 1, 0), "blue", ".link"),
    ("components", (0, 1, 1), "green", "a.link"),
    ("components", (0, 1, 1), "teal", "nav .link"),
]
layer_order = ["base", "components"]                     # declared with @layer: later beats earlier

def strength(numbered_rule):
    position, (layer, specificity, _, _) = numbered_rule
    return layer_order.index(layer), specificity, position

for count in range(1, len(rules) + 1):
    _, winner = max(enumerate(rules[:count]), key=strength)
    print(f"after adding {rules[count - 1][3]:<10} the link is {winner[2]:<6} (from {winner[3]})")
```

Output:

```text
after adding a          the link is black  (from a)
after adding #menu a    the link is purple (from #menu a)
after adding .link      the link is blue   (from .link)
after adding a.link     the link is green  (from a.link)
after adding nav .link  the link is teal   (from nav .link)
```

Note the third line: a plain class in a later layer beats an id in an earlier one.

## Where it is used

- **Every product with a screen.** The same principles apply to native mobile apps.
- **Public sector, banking and education** sites, where accessibility is frequently a legal or contractual requirement.
- **Large companies**, which publish design systems so that many teams build alike.
- **Testing pipelines**, where automated checkers flag missing labels and low contrast on each change.

## Choices and trade-offs

| Styling approach | Gives you | Costs you |
|---|---|---|
| Plain CSS with layers and tokens | No build step, standard skills | Discipline to avoid leaks between parts |
| CSS Modules or scoped styles | Class names cannot collide | A build step |
| Utility classes, such as Tailwind | Fast work, small shared stylesheet | Long class lists in markup |
| CSS written in JavaScript | Styles live with components | Some libraries add work at run time |

| Components | Gives you | Costs you |
|---|---|---|
| Native HTML elements | Keyboard and screen reader support for free | Limited styling for a few of them |
| An accessible component library | Dialogs, menus and comboboxes already solved | Learning it, and depending on it |
| Your own custom widget | Exact look and behaviour | Months of keyboard, focus and screen reader work |

## Common mistakes

1. **Removing the focus outline** because it looks untidy. Keyboard users are then lost. Restyle it instead.
2. **Placeholder text used as the label.** It disappears on typing and is often too pale.
3. **Colour as the only signal**, such as a red border with no message.
4. **Specificity wars.** Adding ids and `!important` to win, until nothing can be overridden.
5. **Images with no `alt`**, or decorative images with a long one. Describe what matters; use `alt=""` for decoration.
6. **Dialogs that leave focus behind.** Move focus in when it opens and back when it closes.
7. **Treating an automated score as proof.** Tools find some problems. They cannot tell whether an `alt` text makes sense or a flow can be completed.

## What strong engineers know

- **Unplug the mouse.** Tabbing through a page takes two minutes and finds missing focus, wrong order and traps that no diagram shows. Then try the same flow with a screen reader.
- **Accessibility is cheap early and expensive late.** Contrast, structure and labels cost nothing at design time. Retrofitting custom widgets can mean rebuilding them.
- **A design system is a product.** It needs owners, documentation, versions and a way to ask for changes, or teams quietly copy components and drift.
- **Name tokens by purpose, not by appearance.** `colour.danger` survives a rebrand and a dark theme; `colour.red500` in component code does not.
- **Let the layout bend.** Test with 200% zoom, long names and translated text. Fixed heights and widths are what break.

## Practice

1. **Keyboard only (30 min).** Complete a sign-up on any site without a mouse. *Done when* you have listed every place you got stuck, with the criterion it may fail.
2. **Extend the checker (1 hour).** Read token pairs from a JSON file and exit with an error on a failure. *Done when* it fails your own palette at least once, or proves every pair passes.
3. **Build an accessible dialog (2 hours).** Use the `<dialog>` element. *Done when* focus moves in, Escape closes it, focus returns, and a screen reader announces its title.

## Check yourself

<details><summary>1. `#nav a` and `a.active` both set a colour, in no layer. Which wins?</summary>

`#nav a`. It has one id, and an id outranks any number of classes.
</details>

<details><summary>2. When do you choose grid over flexbox?</summary>

When items must line up in both rows and columns, or when the layout decides the sizes. Flexbox suits a single row or column sized by its content.
</details>

<details><summary>3. A contrast ratio is 4.48:1 for body text. Does it pass AA?</summary>

No. The threshold is 4.5:1 and values are not rounded up.
</details>

<details><summary>4. Why is a div with role="button" not the same as a button?</summary>

The role changes only what is announced. Focus, Enter and Space handling and disabled behaviour must all be added by hand.
</details>

<details><summary>5. An automated audit reports no errors. Is the page accessible?</summary>

Not necessarily. Such tools check only what a program can decide. Test with a keyboard and a screen reader, ideally with disabled users.
</details>

## Watch and read

- [Flexbox vs CSS Grid](https://www.youtube.com/watch?v=hs3piaN4b5I), Jen Simmons, Layout Land. When to use each.
- [Be the browser's mentor, not its micromanager](https://www.youtube.com/watch?v=5uhIiI9Ld5M), Andy Bell, 2022. Flexible layouts with less CSS.
- [How I Code and Use a Computer at 1,000 WPM](https://www.youtube.com/watch?v=G1r55efei5c), Sina Bahram, !!Con 2016. A blind developer shows screen reader use.
- [ARIA Authoring Practices: Read Me First](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/), W3C. Short and essential.

## Sources

Checked December 2026.

- [W3C: Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/)
- [W3C WAI: What's new in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)
- [W3C: Understanding contrast (minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- [W3C: Understanding target size (minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
- [W3C: Technique G18, contrast formula](https://www.w3.org/WAI/WCAG22/Techniques/general/G18.html)
- [W3C: ARIA Authoring Practices, Read Me First](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/)
- [MDN: Introducing the CSS cascade](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Introduction)
- [Design Tokens Community Group: Format module 2025.10](https://www.designtokens.org/tr/2025.10/format/)

_Last reviewed: 2026-12_
