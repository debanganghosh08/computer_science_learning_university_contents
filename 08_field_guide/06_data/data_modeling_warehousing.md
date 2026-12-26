# Data modelling and warehousing

> How to arrange a company's data so that questions about the past get fast, correct and repeatable answers.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Relational databases and SQL](../03_cs_core/relational_databases.md), [Data analysis](data_analysis.md) | [DEN301](../../03_majors/data_engineering/year_3/DEN301_data_modeling_and_warehousing/README.md), [DAN304](../../03_majors/data_analysis/year_3/DAN304_analytics_engineering_dbt_modeling_and_semantic/README.md) |

## What it is and why it exists

A shop's app has a database. It is good at its job: take an order, update one customer, reduce one stock count. Then the finance team asks, "What did we sell in each city, month by month, for three years?"

Three problems appear. The query reads millions of rows and slows down the app. The data it needs is spread over twenty tables with unclear column names. And the answer is wrong, because a customer who moved from Pune to Bengaluru last week now seems to have always lived in Bengaluru.

The usual fix is a second copy of the data, built for questions. That copy is a **data warehouse**. The two kinds of work have names:

| | OLTP (online transaction processing) | OLAP (online analytical processing) |
|---|---|---|
| Typical request | "Save this order" | "Revenue by region by quarter" |
| Rows touched | A few | A large part of a table |
| Writes | Many small ones, all day | Mostly loads in batches or streams |
| Model aims for | No duplicated facts, safe updates | Easy, fast reading |
| Storage that suits it | Row by row | Column by column |

Analytical databases usually store each column separately, so a sum over one column does not read the others. [Working with data in Python](dataframes.md) explains that layout. This page is about the other half: the **data model**, meaning which tables exist, what one row of each means, and how they connect.

## How it works

### Facts and dimensions

The best known method is **dimensional modelling**, from Ralph Kimball and the Kimball Group. It splits data into two kinds of table:

- A **fact table** holds measurements of things that happened: one payment, one order line, one delivery. It is long and narrow, mostly numbers and keys.
- A **dimension table** holds the descriptions you filter and group by: customer, product, store, date. It is short and wide, mostly text.

One fact table with its dimensions around it is called a **star schema**.

```mermaid
erDiagram
    DIM_CUSTOMER ||--o{ FACT_SALES : "who"
    DIM_PRODUCT ||--o{ FACT_SALES : "what"
    DIM_STORE ||--o{ FACT_SALES : "where"
    DIM_DATE ||--o{ FACT_SALES : "when"
    FACT_SALES {
        int customer_key
        int product_key
        int store_key
        int date_key
        int quantity
        int rupees
    }
```

Kimball's design process has four steps, in this order:

1. **Choose the business process.** Sales, returns, deliveries. Not a department's report.
2. **Declare the grain.** The grain is what exactly one fact row stands for, such as "one line of one order". Start with the most detailed level the source records, and never mix two grains in one table.
3. **Identify the dimensions.** Everything that describes that row: who, what, where, when, how.
4. **Identify the facts.** The numbers measured at that grain.

Facts are not all alike. An **additive** fact, such as rupees sold, can be summed across every dimension. A **semi-additive** fact, such as an account balance, can be summed across branches but not across days: Monday's balance plus Tuesday's means nothing. A **non-additive** fact, such as a percentage, should not be summed at all. Store its numerator and denominator, sum those, then divide.

If you move a product's category out into its own table and join it to the product table, the star becomes a **snowflake schema**. It repeats less text but needs more joins and is harder to read.

### Keys and history

The source system calls a customer `C1`. That is the **natural key**. The warehouse gives each row of the dimension its own number, a **surrogate key**. The two differ as soon as you keep history.

A **slowly changing dimension** (SCD) is a dimension whose attributes change now and then, such as a city or a plan. You choose what to do per column:

| Type | What happens on a change | History | Use for |
|---|---|---|---|
| Type 1 | Overwrite the value | Lost | Fixing typos |
| Type 2 | Close the old row, add a new one with a new surrogate key | Full | City, plan, price band |
| Type 3 | Keep the old value in an extra column | One step back | A one-off reorganisation |

A type 2 row needs at least a start date, an end date and a "this is the current one" flag. Each fact row stores the surrogate key of the version that was true when the event happened, so old sales keep the old city for ever.

### Layers and tools

Raw data is rarely loaded straight into stars. Most teams keep layers. A common naming, used by Databricks, is the **medallion architecture**:

```mermaid
flowchart LR
    S["Sources: app database, payment provider, files"] --> B["Bronze: raw, as received"]
    B --> C["Silver: cleaned, typed, deduplicated"]
    C --> G["Gold: facts, dimensions, summaries"]
    G --> M["Metric definitions"]
    M --> U["Dashboards, notebooks, applications"]
```

The names matter less than the rule behind them: never edit the raw layer, so that every later table can be rebuilt from it. Moving data between layers is the job of [pipelines and orchestration](pipelines_and_orchestration.md).

**dbt** is a widely used tool for the SQL steps. Each model is a `SELECT` in a file. `ref()` names another model, so dbt knows what to build first. This block needs a dbt project, so it has no output:

```sql
-- models/fact_sales.sql
SELECT o.order_id, o.line_no, o.order_date, c.customer_key, o.rupees
FROM {{ ref('stg_orders') }} AS o
JOIN {{ ref('dim_customer') }} AS c
  ON c.customer_id = o.customer_id
 AND o.order_date >= c.valid_from
 AND o.order_date <  c.valid_to
```

You declare **data tests** in YAML: queries that look for bad rows. dbt can also keep type 2 history for you, with a feature called **snapshots**:

```yaml
snapshots:
  - name: customers_snapshot
    relation: source('shop', 'customers')
    config:
      schema: snapshots
      unique_key: customer_id
      strategy: timestamp        # compare the updated_at column
      updated_at: updated_at

models:
  - name: fact_sales
    columns:
      - name: customer_key
        data_tests:
          - not_null
          - relationships:
              arguments:
                to: ref('dim_customer')
                field: customer_key
```

A snapshot adds columns such as `dbt_valid_from` and `dbt_valid_to`. It only sees the source when it runs. If a value changes twice between two runs, the middle value is never recorded.

A **semantic layer** sits above the tables. It defines each metric once ("revenue means order line rupees minus refunds") and the joins it needs, so every dashboard gets the same number. The dbt Semantic Layer, built on an engine called MetricFlow, is one example.

## Worked example

A small star with a type 2 dimension, in plain SQLite. Asha (customer `C1`) moves from Pune to Bengaluru on 1 March.

```sql
-- Source system: what arrives from the shop's application
CREATE TABLE stg_orders (order_id INTEGER, line_no INTEGER, order_date TEXT, customer_id TEXT, rupees INTEGER);
INSERT INTO stg_orders VALUES
  (101, 1, '2026-01-10', 'C1', 500),
  (101, 2, '2026-01-10', 'C1', 250),
  (102, 1, '2026-02-15', 'C2', 900),
  (103, 1, '2026-03-20', 'C1', 1200),
  (104, 1, '2026-04-02', 'C2', 300);

-- Dimension with history (type 2): one row per customer per version
CREATE TABLE dim_customer (
  customer_key INTEGER PRIMARY KEY,   -- surrogate key, one per version
  customer_id  TEXT,                  -- natural key, from the source
  name         TEXT,
  city         TEXT,
  valid_from   TEXT,                  -- included
  valid_to     TEXT,                  -- excluded
  is_current   INTEGER);
INSERT INTO dim_customer VALUES
  (1, 'C1', 'Asha',  'Pune',  '2025-01-01', '9999-12-31', 1),
  (2, 'C2', 'Imran', 'Delhi', '2025-01-01', '9999-12-31', 1);

-- On 1 March the source says Asha moved: close the old version, add a new one
CREATE TABLE stg_customers (customer_id TEXT, name TEXT, city TEXT, changed_on TEXT);
INSERT INTO stg_customers VALUES ('C1', 'Asha', 'Bengaluru', '2026-03-01');

UPDATE dim_customer
SET valid_to = s.changed_on, is_current = 0
FROM stg_customers AS s
WHERE dim_customer.customer_id = s.customer_id
  AND dim_customer.is_current = 1
  AND dim_customer.city <> s.city;

INSERT INTO dim_customer (customer_id, name, city, valid_from, valid_to, is_current)
SELECT s.customer_id, s.name, s.city, s.changed_on, '9999-12-31', 1
FROM stg_customers AS s
WHERE NOT EXISTS (SELECT 1 FROM dim_customer AS d
                  WHERE d.customer_id = s.customer_id AND d.is_current = 1);

-- Fact table. Grain: one row per order line
CREATE TABLE fact_sales (
  order_id INTEGER, line_no INTEGER, order_date TEXT,
  customer_key INTEGER REFERENCES dim_customer, rupees INTEGER,
  PRIMARY KEY (order_id, line_no));

INSERT INTO fact_sales
SELECT o.order_id, o.line_no, o.order_date, d.customer_key, o.rupees
FROM stg_orders AS o
JOIN dim_customer AS d
  ON d.customer_id = o.customer_id
 AND o.order_date >= d.valid_from AND o.order_date < d.valid_to;

SELECT 'version', customer_key, customer_id, city, valid_from, valid_to
FROM dim_customer ORDER BY customer_key;

-- Question 1: sales by the city the customer lived in at the time of sale
SELECT 'at time of sale', d.city, SUM(f.rupees)
FROM fact_sales AS f JOIN dim_customer AS d USING (customer_key)
GROUP BY d.city ORDER BY d.city;

-- Question 2: sales by the city the customer lives in today
SELECT 'by current city', today.city, SUM(f.rupees)
FROM fact_sales AS f
JOIN dim_customer AS sold USING (customer_key)
JOIN dim_customer AS today ON today.customer_id = sold.customer_id AND today.is_current = 1
GROUP BY today.city ORDER BY today.city;

-- Question 3: where did Asha live on 15 February?
SELECT 'as of 2026-02-15', city FROM dim_customer
WHERE customer_id = 'C1' AND '2026-02-15' >= valid_from AND '2026-02-15' < valid_to;
```

Output:

```text
version|1|C1|Pune|2025-01-01|2026-03-01
version|2|C2|Delhi|2025-01-01|9999-12-31
version|3|C1|Bengaluru|2026-03-01|9999-12-31
at time of sale|Bengaluru|1200
at time of sale|Delhi|1200
at time of sale|Pune|750
by current city|Bengaluru|1950
by current city|Delhi|1200
as of 2026-02-15|Pune
```

Both city reports total 3,150 and both are correct. They answer different questions. "At time of sale" says where the money was earned. "By current city" says what today's Bengaluru customers have ever spent. A good model can answer both, and a report should say which one it shows.

Note the date ranges. `valid_from` is included and `valid_to` is excluded, so a sale on 1 March matches exactly one version. The end date `9999-12-31` avoids `NULL` checks in every join.

## Where it is used

- **Company reporting.** Finance, sales and operations dashboards usually read from facts and dimensions, not from the application's tables.
- **Product analytics.** An events table is a fact table. Users, devices and plans are dimensions.
- **Regulated records.** Banks and insurers need to show what a record said on a past date, which is what type 2 history gives.
- **Machine learning features.** Training data must use values as they were then, not as they are now. Otherwise the model learns from the future.
- **On your laptop.** DuckDB is an analytical database that runs inside your program, so you can practise all of this without a server.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Star schema | Simple joins, reusable dimensions | Some repeated text, work to design |
| One big flat table | No joins for the reader | Repeated data, hard to correct, history gets confusing |
| Highly normalised warehouse | One place for each fact | Long queries that few people can write |
| Type 2 on a column | Correct history | More rows, date ranges in loads and joins |
| Daily snapshot of a whole dimension | Very simple logic | Storage grows with every day kept |
| Summary tables | Fast dashboards | Another thing to refresh, and it can disagree with the detail |

A warehouse is not always needed. With one database, small tables and a few reports, a read replica (a copy used only for reading) and a few SQL views are enough. Build the warehouse when you must join several sources, keep history the source throws away, or protect the application from heavy queries.

## Common mistakes

1. **Not writing down the grain.** Every other error follows from this one.
2. **Joining two grains and summing.** A delivery fee belongs to an order. Join it to order lines and it is counted once per line:

```sql
CREATE TABLE orders (order_id INTEGER, delivery_fee INTEGER);
CREATE TABLE lines  (order_id INTEGER, rupees INTEGER);
INSERT INTO orders VALUES (101, 40), (102, 40);
INSERT INTO lines  VALUES (101, 500), (101, 250), (101, 90), (102, 900);

SELECT 'wrong', SUM(o.delivery_fee) FROM orders AS o JOIN lines AS l USING (order_id);
SELECT 'right', SUM(delivery_fee) FROM orders;
```

Output:

```text
wrong|160
right|80
```

3. **Using the natural key in facts.** With type 2 history, one natural key matches several rows and every sum is multiplied.
4. **Closed ranges on both ends.** Using `BETWEEN valid_from AND valid_to` matches two versions on the change day.
5. **Dropping facts silently.** An inner join loses sales whose customer has not arrived yet. Keep an "unknown" dimension row and point such facts to it, then fix them later.
6. **Each dashboard defining its own metric.** Two "active users" numbers in one meeting cost more trust than a late report.

## What strong engineers know

- **Grain is a promise, so test it.** Put a uniqueness test on the columns that define one row. It is cheap and it catches bad joins and double loads before a director does.
- **History cannot be invented later.** If the source overwrites a value and you did not capture it, it is gone. Start capturing changes early for any column someone might ask about, even before there is a report.
- **Shared dimensions make separate teams agree.** When sales and support both use the same customer and date tables (Kimball calls them conformed dimensions), their numbers can be placed side by side. This is an agreement between people more than a technical step.
- **Model the business process, not the screen.** Reports change every quarter. Orders, payments and deliveries stay. A model built around one dashboard has to be rebuilt for the second.
- **Rebuildable beats clever.** If any table can be dropped and recreated from raw data with the same result, a bug is an afternoon. If it cannot, a bug is permanent.

## Practice

1. **Extend the star (45 min).** Add `dim_product` and `dim_date` to the worked example and report sales by month and category. *Done when* the total is still 3,150.
2. **Handle a second move (1 hour).** Replace the row in `stg_customers` with a move to Chennai on 1 May, run the two dimension statements again, then load one later order. *Done when* there are three versions for `C1`, no date falls in two of them, and running the dimension statements twice changes nothing.
3. **Late data (2 hours).** An order from Asha dated 20 February arrives in April. Load it and check which city it gets. *Done when* it is counted under Pune and you can explain why.

## Check yourself

<details><summary>1. What is the grain, and why declare it before choosing columns?</summary>

The grain is what one fact row stands for. It decides which dimensions and numbers can belong in the table. A column that does not have one clear value per row does not belong there.
</details>

<details><summary>2. A bank stores a daily balance per account. Can you sum it?</summary>

Across accounts for one day, yes. Across days, no. It is semi-additive. Over time, use the closing value or an average.
</details>

<details><summary>3. A customer's phone number was typed wrongly. Type 1 or type 2?</summary>

Type 1. It was never true, so there is no history worth keeping. A real change of city is different.
</details>

<details><summary>4. Why does the fact table store the surrogate key and not the customer ID?</summary>

The surrogate key points to one version of the customer, the one valid at the time of the event. The customer ID points to all versions, so a join on it duplicates rows.
</details>

<details><summary>5. A dbt snapshot runs every night. A plan changes from free to paid at noon and back to free by evening. What does the snapshot record?</summary>

Nothing about the paid period. The snapshot compares what it sees at run time. To capture every change you need the source's change log or events.
</details>

## Watch and read

- [Big Data is (at least) Four Different Problems](https://www.youtube.com/watch?v=KRcecxdGxvQ), Michael Stonebraker. An older talk, still useful on why warehouses moved to column storage.
- [DuckDB, the SQLite for Analytics](https://www.youtube.com/watch?v=PFUZlNQIndo), Mark Raasveldt, CMU Database Group. What an analytical database does differently inside.
- [Kimball Group: dimensional design process](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/four-4-step-design-process/). Short pages on each technique, from the source.
- [dbt: snapshots](https://docs.getdbt.com/docs/build/snapshots). Type 2 history in practice, with every option.

## Sources

Checked December 2026.

- [Kimball Group: Four-Step Dimensional Design Process](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/four-4-step-design-process/)
- [Kimball Group: Grain](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/grain/)
- [Kimball Group: Additive, Semi-Additive, and Non-Additive Facts](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/additive-semi-additive-non-additive-fact/)
- [Kimball Group: Type 1: Overwrite](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-1/)
- [Kimball Group: Type 2: Add New Row](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-2/)
- [Kimball Group: Type 3: Add New Attribute](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-3/)
- [Kimball Group: Conformed Dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/conformed-dimension/)
- [Databricks: What is the medallion lakehouse architecture?](https://docs.databricks.com/aws/en/lakehouse/medallion)
- [dbt: Add snapshots to your DAG](https://docs.getdbt.com/docs/build/snapshots)
- [dbt: Add data tests to your DAG](https://docs.getdbt.com/docs/build/data-tests)
- [dbt Semantic Layer](https://docs.getdbt.com/docs/use-dbt-semantic-layer/dbt-sl)
- [DuckDB: Why DuckDB](https://duckdb.org/why_duckdb)

_Last reviewed: 2026-12_
