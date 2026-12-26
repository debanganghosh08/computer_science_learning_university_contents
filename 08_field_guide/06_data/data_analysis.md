# Data analysis from question to decision

> Turning a vague worry ("sales look bad") into a checked answer that someone can act on.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 30 minutes | [Relational databases and SQL](../03_cs_core/relational_databases.md), [Statistics](statistics.md) | [DAN301](../../03_majors/data_analysis/year_3/DAN301_spreadsheets_to_sql_analytical_querying_in_depth/README.md), [DAN305](../../03_majors/data_analysis/year_3/DAN305_product_and_business_analytics_metrics_funnels/README.md) |

## What it is and why it exists

A manager says, "Conversion dropped. Look into it." This is not yet a question you can answer. Which conversion? Dropped compared with what? What will be done differently depending on the answer?

**Data analysis** is the path from that sentence to a decision: ask a precise question, get the right data, check that it is true, compare, and explain. Writing queries is the small part. Most of the skill is in knowing what to ask and what not to believe.

Terms used here:

- **Metric:** a number with an exact definition. "Conversion = orders divided by sessions, per week."
- **Segment:** a slice of the data, such as mobile users or new customers.
- **Funnel:** the steps a user passes through (view, add to cart, pay), with the share lost at each step.
- **EDA (exploratory data analysis):** looking at the data with summaries and plots before assuming a model.

## How it works

```mermaid
flowchart LR
    Q["Decision to be made"] --> D["Precise question and metric"]
    D --> G["Get the data"]
    G --> C["Check and clean"]
    C --> E["Explore: totals, segments, time"]
    E --> S["Explain and test the explanation"]
    S --> T["Tell: answer, evidence, action"]
    E -->|"something looks impossible"| C
    S -->|"question was wrong"| D
```

### 1. Frame the question

Before opening a tool, write down four things:

| Ask | Example answer |
|---|---|
| What decision depends on this? | Whether to stop the new mobile ad campaign |
| What exactly is measured? | Orders divided by sessions, excluding staff and test accounts |
| Compared with what? | The week before, and the same week last year |
| What result would change our action? | A real fall within devices, not only a change in who visits |

### 2. Define the metrics

A good metric is tied to value, hard to fake and possible to move. Teams usually keep one **outcome metric** (weekly buyers), a few **input metrics** they can act on (visits, share who add to cart, share who pay) and **guardrails** that must not get worse (refunds, delivery time).

Be exact about ratios. "Conversion per session" and "conversion per user" are different numbers from the same data, because one user can have many sessions.

### 3. Check and clean

Real tables contain duplicated rows, test accounts, inconsistent spellings, missing values and impossible values. **Profile** first (count rows, distinct keys, non-null values), then write each cleaning rule as code, and never edit the raw data.

```sql
CREATE TABLE raw_orders(order_id INT, email TEXT, device TEXT, amount REAL, day TEXT);
INSERT INTO raw_orders VALUES
 (1, 'asha@example.com',  'Mobile',   499, '2026-03-02'),
 (2, 'ravi@example.com',  'mobile ',  899, '2026-03-02'),
 (2, 'ravi@example.com',  'mobile ',  899, '2026-03-02'),
 (3, 'qa@ourshop.test',   'desktop',    1, '2026-03-03'),
 (4, 'meena@example.com', 'Desktop', NULL, '2026-03-03'),
 (5, 'john@example.com',  'desktop',  650, '2026-03-04'),
 (6, 'sara@example.com',  'MOBILE', 95000, '2026-03-04');

-- profile first: rows, distinct orders, rows with an amount, spellings of device
SELECT COUNT(*), COUNT(DISTINCT order_id), COUNT(amount), COUNT(DISTINCT device) FROM raw_orders;

-- every cleaning rule written down, raw table left untouched
CREATE VIEW orders AS
SELECT DISTINCT order_id, lower(trim(device)) AS device, amount, day
FROM raw_orders
WHERE email NOT LIKE '%.test';

SELECT device, COUNT(*), COUNT(amount), ROUND(AVG(amount)) FROM orders GROUP BY device ORDER BY device;

-- rows a person has to look at: do not delete them silently
SELECT order_id, amount FROM orders WHERE amount IS NULL OR amount > 50000 ORDER BY order_id;
```

Output:

```text
7|6|6|5
desktop|2|1|650.0
mobile|3|3|32133.0
4|
6|95000.0
```

Read the profile line: 7 rows but only 6 orders, and 5 spellings for 2 devices. Then notice that `AVG` quietly skipped the missing amount, and that one large order pushed the mobile average above 32,000. Is it a real bulk purchase or a typing error? Only someone who knows the business can say.

### 4. Explore

Look at one variable at a time (range, distribution, missing share), then over time, then by segment. NIST describes EDA as an approach that lets the data suggest the model, not the other way round. Draw plots: see [data visualisation](data_visualization.md).

## Worked example

**The question:** conversion fell from week 1 to week 2. Why? Numbers are made up.

```sql
CREATE TABLE traffic(week INT, device TEXT, sessions INT, orders INT);
INSERT INTO traffic VALUES
 (1, 'desktop', 7000, 420), (1, 'mobile', 3000,  60),
 (2, 'desktop', 3000, 195), (2, 'mobile', 7000, 161);   -- example numbers

SELECT week, 'ALL', SUM(sessions), ROUND(100.0 * SUM(orders) / SUM(sessions), 2)
FROM traffic GROUP BY week ORDER BY week;

SELECT device, week, sessions, ROUND(100.0 * orders / sessions, 2),
       ROUND(100.0 * sessions / SUM(sessions) OVER (PARTITION BY week)) AS share
FROM traffic ORDER BY device, week;
```

Output:

```text
1|ALL|10000|4.8
2|ALL|10000|3.56
desktop|1|7000|6.0|70.0
desktop|2|3000|6.5|30.0
mobile|1|3000|2.0|30.0
mobile|2|7000|2.3|70.0
```

Overall conversion fell from 4.8% to 3.56%. Yet desktop rose (6.0 to 6.5) **and** mobile rose (2.0 to 2.3). Both are true. Mobile converts far less than desktop, and its share of visits jumped from 30% to 70%.

A trend that appears in every group and reverses in the total is **Simpson's paradox**. A famous case is graduate admissions at Berkeley in 1973: the totals suggested a bias against women, while the department figures did not, because women had applied more to departments that admitted few people.

Now split the change into its two causes:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE traffic(week INT, device TEXT, sessions INT, orders INT)")
db.executemany("INSERT INTO traffic VALUES (?,?,?,?)", [
    (1, "desktop", 7000, 420), (1, "mobile", 3000, 60),
    (2, "desktop", 3000, 195), (2, "mobile", 7000, 161)])

rows = db.execute("""
    SELECT device, week,
           1.0 * sessions / SUM(sessions) OVER (PARTITION BY week) AS share,
           1.0 * orders / sessions AS rate
    FROM traffic ORDER BY device, week""").fetchall()

data = {(device, week): (share, rate) for device, week, share, rate in rows}
mix = rate = 0.0
for device in ("desktop", "mobile"):
    s1, r1 = data[device, 1]
    s2, r2 = data[device, 2]
    mix += (s2 - s1) * r1          # who visits changed
    rate += s2 * (r2 - r1)         # how well each group converts changed

print(f"change from traffic mix:   {mix * 100:+.2f} points")
print(f"change from conversion:    {rate * 100:+.2f} points")
print(f"total change:              {(mix + rate) * 100:+.2f} points")
```

Output:

```text
change from traffic mix:   -1.60 points
change from conversion:    +0.36 points
total change:              -1.24 points
```

The pattern is now clear, but the analysis is not finished. **Why** did mobile traffic jump? Check for a new campaign, a tracking change or bots. Here, desktop sessions also *fell* by 4,000, which needs its own explanation.

### Tell the result

Lead with the answer, then the evidence, then the action and your doubts. For example:

> Conversion fell 1.24 points because more visitors are on mobile, not because the site got worse. Both devices converted better than last week. Next: confirm where the mobile traffic came from, and find out why desktop visits dropped. Confidence: high on the split, unknown on the cause.

## Where it is used

- **Product teams** follow funnels to find the step where users leave, and cohorts (users grouped by start week) to see whether they stay.
- **Operations** ask why delivery times or failure rates changed, and in which region or hardware batch.
- **Public questions.** In a well-known conference talk, David Kriesel collected a year of German train data himself and checked what the official punctuality figure did and did not count.
- **Engineering.** Finding which release, customer or endpoint explains a jump in errors is the same method with log data.

## Choices and trade-offs

| Tool | Good at | Weak at |
|---|---|---|
| Spreadsheet | Small data, quick looks, sharing with anyone | Repeatability, silent type changes, row limits |
| SQL | Data already in a database, large tables, clear logic | Complex statistics and plotting |
| Python notebook | Cleaning, statistics, plots in one place | Hidden state if cells run out of order |
| BI dashboard | Recurring questions for many people | New, open questions |

The bigger trade-off is speed against certainty. A decision that is cheap to reverse deserves an hour of analysis. One that is expensive to reverse deserves checked definitions, a second reader and perhaps an [experiment](ab_testing.md).

## Common mistakes

1. **Answering the question as asked.** "How many users logged in?" may really mean "Is the new feature used?" Ask what will be decided.
2. **Losing rows without noticing.** An inner join drops unmatched rows, and file formats have limits. In 2020, about 16,000 positive COVID-19 test results in England were left out of reporting after data hit a spreadsheet format limit. Count rows before and after every step.
3. **Comparing unlike periods.** A week with a festival against a week without one.
4. **Trusting an average alone.** Look at the distribution and the segments.
5. **Slicing until something looks interesting.** With enough segments, some will differ by chance.
6. **Calling a correlation a cause.** Users who use feature X stay longer, perhaps because engaged users try every feature. See [causal inference](causal_inference.md).

## What strong engineers know

- **Reconcile with a number you already trust.** Before showing anything, check that your total revenue matches the finance report or explain the gap. One unexplained difference destroys trust in the whole analysis.
- **Sudden changes are often measurement changes.** A new app version, a renamed event, a time zone or a filter explains many "surprising" jumps. Check the logging before inventing a story about user behaviour.
- **Write the grain of every table.** The **grain** is what one row means: one order, one order item, one day per user. Joining tables of different grain multiplies rows and inflates sums.
- **Make the analysis rerunnable.** Someone will ask for the same numbers next month. A script or a saved query with the cleaning rules in it beats a file named `final_v7`.
- **Say what you do not know.** "The data cannot tell us why" is a useful result when you also say what data would.

## Practice

1. **Frame it (20 min).** Take "our app feels slow" and fill in the four framing questions. *Done when* a colleague could collect the data without asking you anything.
2. **Profile a real file (1 to 2 hours).** Load any public CSV into SQLite and report row count, duplicate keys, missing share per column and impossible values. *Done when* every cleaning rule is written as SQL.
3. **Build a paradox (1 hour).** Change the traffic numbers so that the total rises while both devices fall, then run the mix and rate split. *Done when* your two effects add up to the total change.

## Check yourself

<details><summary>1. Every team's bug rate fell, but the company bug rate rose. Is that possible?</summary>

Yes. If more of the code is now written by teams with naturally higher bug rates, the mix shifts and the total rises. This is Simpson's paradox.
</details>

<details><summary>2. You join orders (one row per order) to order items (one row per item) and sum the order total. What goes wrong?</summary>

Each order total is repeated once per item, so the sum is inflated. Aggregate items to one row per order first, or sum item amounts.
</details>

<details><summary>3. The average session length doubled overnight. What do you check first?</summary>

The measurement: a changed definition of a session, a tracking release, bots, or a unit change. Then look at the distribution, because a few stuck sessions can double a mean.
</details>

<details><summary>4. Why keep the raw data unchanged?</summary>

So that you can rerun the cleaning when a rule turns out to be wrong, and so that others can see exactly what was removed and why.
</details>

<details><summary>5. A segment with 12 users converts at 50%. Do you report it?</summary>

Not as a finding. With 12 users the uncertainty is huge. Mention the count, combine segments, or collect more data.
</details>

## Watch and read

- [BahnMining](https://www.youtube.com/watch?v=AGCmPLWZKd8), David Kriesel, 36C3 (English translation). A complete analysis from collecting data to explaining it.
- [VisiData lightning demo](https://www.youtube.com/watch?v=N1CBDTgGtOU), Saul Pwanson. Exploring a new data set quickly in the terminal.
- [Tidy Data](https://www.jstatsoft.org/article/view/v059i10), Hadley Wickham. How to shape tables so that analysis is easy.
- [NIST/SEMATECH e-Handbook, exploratory data analysis](https://www.itl.nist.gov/div898/handbook/toolaids/pff/eda.pdf).

## Sources

Checked December 2026.

- [NIST/SEMATECH e-Handbook: Exploratory data analysis](https://www.itl.nist.gov/div898/handbook/toolaids/pff/eda.pdf)
- [Wickham, Tidy Data, Journal of Statistical Software 59(10), 2014](https://www.jstatsoft.org/article/view/v059i10)
- [Navarro, Learning Statistics with R: the cautionary tale of Simpson's paradox](https://stats.libretexts.org/Bookshelves/Applied_Statistics/Learning_Statistics_with_R_-_A_tutorial_for_Psychology_Students_and_other_Beginners_%28Navarro%29/01%3A_Why_Do_We_Learn_Statistics/1.02%3A_The_Cautionary_Tale_of_Simpsons_Paradox) (the 1973 admissions case)
- [The Conversation: the 2020 spreadsheet error in England's COVID-19 reporting](https://theconversation.com/why-you-should-never-use-excel-to-count-coronavirus-cases-147681)
- [David Kriesel: BahnMining, 36C3](https://www.youtube.com/watch?v=AGCmPLWZKd8) (the train data study)

_Last reviewed: 2026-12_
