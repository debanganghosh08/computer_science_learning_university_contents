# Data visualisation

> Turning numbers into positions, lengths and colours, so that a reader's eyes can do the comparing.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Statistics](statistics.md), [Data analysis](data_analysis.md) | [DAN303](../../03_majors/data_analysis/year_3/DAN303_data_visualization_and_storytelling/README.md) |

## What it is and why it exists

Here are four small data sets, known as **Anscombe's quartet**. Read their summary statistics.

```python
from statistics import mean, variance, correlation, linear_regression

x = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
sets = {
    "I":   (x, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
    "II":  (x, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
    "III": (x, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
    "IV":  ([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8],
            [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]),
}
for name, (xs, ys) in sets.items():
    slope, start = linear_regression(xs, ys)
    print(f"{name:<3} mean y {mean(ys):.2f}  var y {variance(ys):.1f}  "
          f"r {correlation(xs, ys):.2f}  line y = {start:.1f} + {slope:.2f}x")
```

Output:

```text
I   mean y 7.50  var y 4.1  r 0.82  line y = 3.0 + 0.50x
II  mean y 7.50  var y 4.1  r 0.82  line y = 3.0 + 0.50x
III mean y 7.50  var y 4.1  r 0.82  line y = 3.0 + 0.50x
IV  mean y 7.50  var y 4.1  r 0.82  line y = 3.0 + 0.50x
```

The numbers say the four are the same. Plot them and they are completely different: one is an ordinary noisy line, one is a smooth curve, one is a perfect line with a single stray point, and one is a vertical stack with a single point far to the right. Francis Anscombe published them in 1973 to argue that you must look at data.

**Data visualisation** serves two jobs. When you **explore**, the chart is for you: make many, quickly. When you **explain**, the chart is for someone else: make one, carefully, with a clear point.

## How it works

A chart maps each value to a visual property, called an **encoding**: position, length, angle, area or colour. People do not judge these equally well. Experiments by Cleveland and McGill, later repeated online by Heer and Bostock, found that **position along a common scale** is read most accurately. Length comes next, while angle and area are clearly worse.

So put the number that matters most into position or length, and use colour for categories.

### Pick the chart from the question

```mermaid
flowchart TD
    Q["What is the reader meant to see?"] --> C["Compare amounts between categories"]
    Q --> T["Change over time"]
    Q --> D["Spread of one variable"]
    Q --> R["Relationship between two variables"]
    Q --> P["Parts of a whole"]
    C --> C1["Sorted horizontal bars"]
    T --> T1["Line chart"]
    D --> D1["Histogram or box plot"]
    R --> R1["Scatter plot"]
    P --> P1["Stacked bar, or a pie with very few slices"]
```

For many groups, use **small multiples**: the same small chart repeated once per group, with the same axes. It is easier to read than ten coloured lines on top of each other.

### Honest axes

Both charts below show the same three months of orders, in thousands: 98, 100 and 102. The first axis starts at 97.

```mermaid
xychart-beta
    title "Axis starts at 97: looks like explosive growth"
    x-axis ["Jan", "Feb", "Mar"]
    y-axis "Orders (thousands)" 97 --> 103
    bar [98, 100, 102]
```

```mermaid
xychart-beta
    title "Axis starts at 0: a small rise"
    x-axis ["Jan", "Feb", "Mar"]
    y-axis "Orders (thousands)" 0 --> 110
    bar [98, 100, 102]
```

In the first chart, March's bar is five times as tall as January's. The real difference is about 4%.

The rule follows from the encoding. A **bar** shows its value by length, so its axis must start at zero. A **line** or a **dot** shows value by position, so it may start elsewhere, as long as the axis is clearly labelled.

## Worked example

A team wants to say: "Payment failures are mostly on one bank." The data is made up.

This needs `matplotlib` installed. It draws one chart with one point to make.

```python
import matplotlib.pyplot as plt

banks = ["Bank D", "Bank C", "Bank B", "Bank A"]
failures = [3, 4, 6, 41]                       # example: failed payments per 1,000
colours = ["#999999", "#999999", "#999999", "#0072B2"]   # grey, except the point

fig, ax = plt.subplots(figsize=(7, 3.5))
bars = ax.barh(banks, failures, color=colours)
ax.bar_label(bars, padding=4)                  # the number sits on the bar
ax.set_title("Bank A fails about 7 times as often as the next bank", loc="left")
ax.set_xlabel("Failed payments per 1,000, last 7 days")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("payment_failures.png", dpi=200)
```

What each choice does:

- **Horizontal bars** leave room to read category names.
- **Sorted by value**, so ranking needs no effort.
- **One accent colour.** The eye goes to Bank A first. Colour everything and nothing stands out.
- **The title states the finding**, not "Failures by bank".
- **The unit and period are on the chart**, because charts get copied away from their reports.
- **A rate, not a count.** A large bank has more failures simply because it has more payments.

**Annotation** means writing on the chart itself: label the release date on a line chart, or the outage that explains a spike. A label next to the data beats a legend that sends the eye back and forth.

### Colour and accessibility

Colour can carry three kinds of meaning:

| Data | Palette | Example |
|---|---|---|
| Categories with no order | Distinct hues, a handful at most | Countries |
| Ordered, low to high | **Sequential**: one direction from light to dark | Population density |
| Either side of a middle | **Diverging**: two hues from a neutral centre | Profit and loss |

For heat maps, use a **perceptually uniform** map such as `viridis`, where equal steps in the data look like equal steps in colour. Rainbow maps create sharp bands where the data has none.

Some readers cannot tell certain colours apart, red and green being a common problem, and some print in grey. The web accessibility guidelines (WCAG 2.2) say colour must not be the only way information is shown. They also ask for a **contrast ratio** of at least 3:1 for the parts of a graphic needed to understand it. The ratio is easy to compute:

```python
def luminance(hex_colour):
    """Relative luminance of an sRGB colour, as defined by WCAG."""
    def linear(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (linear(int(hex_colour[i:i + 2], 16)) for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def contrast(a, b):
    light, dark = sorted((luminance(a), luminance(b)), reverse=True)
    return (light + 0.05) / (dark + 0.05)

for name, colour in [("blue", "#0072B2"), ("orange", "#E69F00"),
                     ("yellow", "#F0E442"), ("dark grey", "#595959")]:
    ratio = contrast(colour, "#FFFFFF")
    verdict = "ok" if ratio >= 3 else "too faint for a line or bar"
    print(f"{name:<10} {ratio:4.1f} : 1 on white   {verdict}")
print(f"red against green: {contrast('#D62728', '#2CA02C'):.1f} : 1")
```

Output:

```text
blue        5.2 : 1 on white   ok
orange      2.3 : 1 on white   too faint for a line or bar
yellow      1.3 : 1 on white   too faint for a line or bar
dark grey   7.0 : 1 on white   ok
red against green: 1.5 : 1
```

Red and green of similar brightness differ almost only in hue. Add direct labels, different line styles or different marker shapes. Give every chart a text alternative that states its finding.

## Where it is used

- **Monitoring dashboards** show request rate, errors and latency percentiles over time, so that an engineer can spot a change during an incident.
- **Business reports** compare results with a target and with last year.
- **Science and machine learning** use loss curves, histograms of features and confusion matrices to find bugs that a single score hides.
- **Public communication.** Hans Rosling's animated bubble charts showed two centuries of health and income for 200 countries in a few minutes.

### Dashboards

A dashboard answers a small set of recurring questions for a known reader. Put the most important number top left. Show each number with something to compare it to. Keep the same colour for the same thing on every panel. If no panel would ever change what someone does, delete the dashboard.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Table | Exact values, many units side by side | Patterns are hard to see |
| Chart | Shape, trend and outliers at a glance | Exact values need labels |
| Interactive chart | Readers can filter and inspect | Key facts hide behind hovering, and it does not print |
| Log scale | Growth rates and very different sizes fit together | Many readers misread it, so say it clearly |
| Code library (matplotlib, ggplot2) | Repeatable, in version control | Slower for one quick look |
| BI tool | Fast, shared, connected to live data | Less control, and logic hidden in the tool |

## Common mistakes

1. **Bars that do not start at zero.** See the two charts above.
2. **Two y-axes on one chart.** By changing the scales you can make any two lines appear to follow each other. Use two charts stacked with a shared time axis.
3. **3D effects and decoration.** They distort length and area.
4. **Scaling both sides of an icon.** A value twice as big drawn twice as wide and twice as tall has four times the area.
5. **Too many slices or lines.** Group the small ones into "other", or use small multiples.
6. **Hiding the spread.** A bar of averages can hide two very different groups. Show points, a box plot or an interval.
7. **Cherry-picked date ranges.** Starting at the lowest point makes any series look like growth.

## What strong engineers know

- **Decide the sentence before the chart.** If you cannot write the one thing the reader should conclude, you are still exploring. That sentence usually becomes the title.
- **Comparisons are the content.** A number alone ("4,200 errors") says nothing. Against yesterday, a target or the error rate of another version, it says something.
- **Remove before you add.** Gridlines, borders, legends and extra decimals compete with the data. Take things away until removing one more would lose meaning.
- **Aggregation can erase the event.** Averaging latency over an hour can flatten a two minute outage. When zooming out, keep the maximum or a high percentile, not only the mean.
- **Test on a real reader.** Show the chart for five seconds and ask what it says. If the answer differs from your intention, the chart is wrong, not the reader.

## Practice

1. **Plot the quartet (30 min).** Draw all four data sets as small multiples with identical axes. *Done when* you can say, for each panel, whether a straight line is a fair summary and why.
2. **Repair a bad chart (1 hour).** Find a misleading chart in the news, rebuild it with honest axes and a finding as the title. *Done when* you can list each change and why.
3. **Accessible by test (1 hour).** Take one of your own charts, print it in grey and check every colour with `contrast`. *Done when* all series can still be told apart.

## Check yourself

<details><summary>1. Why may a line chart of body temperature start at 35 degrees when a bar chart may not?</summary>

A line shows value by position, so the reader compares heights against a labelled scale. A bar shows value by its length, and cutting the base changes the ratio of the lengths.
</details>

<details><summary>2. You want to show the share of traffic from 12 sources. Pie chart?</summary>

No. Twelve angles are hard to compare. Use sorted horizontal bars.
</details>

<details><summary>3. When is a diverging palette right?</summary>

When the data has a meaningful middle, such as zero change or a target, and direction from it matters.
</details>

<details><summary>4. Daily sign-ups and monthly revenue are on one chart with two y-axes and they "move together". Do you trust it?</summary>

Not from the picture. The scales can be chosen to make them overlap. Put them in separate charts, and compare the same time grain.
</details>

<details><summary>5. A dashboard shows average response time only. What would you add?</summary>

A high percentile such as p99, the request count and the error rate, each against a normal range.
</details>

## Watch and read

- [A Better Default Colormap for Matplotlib](https://www.youtube.com/watch?v=xAoljeRJ3lU), Nathaniel Smith and Stéfan van der Walt, SciPy 2015. How colour perception works, and why rainbow maps mislead.
- [200 Countries, 200 Years, 4 Minutes](https://www.youtube.com/watch?v=jbkSRLYSojo), Hans Rosling, BBC. A model of explaining while the data moves.
- [Choosing colormaps in Matplotlib](https://matplotlib.org/stable/users/explain/colors/colormaps.html). Short and practical.

## Sources

Checked December 2026.

- [Anscombe's quartet](https://en.wikipedia.org/wiki/Anscombe%27s_quartet) (the data and the 1973 paper)
- [Heer and Bostock, Crowdsourcing graphical perception, 2010](https://homes.cs.washington.edu/~jheer/files/jheer-crowdflower.pdf) (encoding accuracy, repeating Cleveland and McGill)
- [WCAG 2.2, Understanding 1.4.11: Non-text contrast](https://w3.org/WAI/WCAG22/Understanding/non-text-contrast)
- [WCAG 2.2, Understanding 1.4.1: Use of color](https://w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- [Matplotlib: Choosing colormaps](https://matplotlib.org/stable/users/explain/colors/colormaps.html)
- [Hans Rosling: 200 countries, 200 years, 4 minutes, BBC](https://www.youtube.com/watch?v=jbkSRLYSojo)

_Last reviewed: 2026-12_
