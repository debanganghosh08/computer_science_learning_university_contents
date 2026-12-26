# Relational databases and SQL

> Store facts once, in tables, and ask questions about them in a language that says what you want, not how to get it.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Logic, proof and discrete maths](discrete_maths_and_logic.md), [Data structures](data_structures.md) | [FND115](../../01_year_1_foundations/semester_2/FND115_databases_i_data_modeling_and_sql/README.md), [CS211](../../02_year_2_core_computer_science/semester_4/CS211_database_systems_internals/README.md) |

## What it is and why it exists

A shop keeps orders in a spreadsheet, with the customer's name, phone and city typed on every row. A customer changes phone number. Someone updates three rows and misses the fourth. Now the data disagrees with itself. Two staff editing at once make it worse.

A **database** is a program that keeps data safe, consistent and searchable while many users read and change it. A **relational** database, following E. F. Codd's model from 1970, stores it as **tables**. You query it with **SQL** (Structured Query Language).

| Term | Meaning |
|---|---|
| Table (relation) | A set of rows with the same columns |
| Row | One fact, such as one order |
| Column | One property, with a type |
| Primary key | The column(s) that identify a row |
| Foreign key | A column that points to a row in another table |
| Constraint | A rule the database enforces, such as `amount > 0` |

## How it works

### Keys, constraints and joins

You keep each fact in one place and connect tables by keys. A **join** puts them back together.

```sql
PRAGMA foreign_keys = ON;                 -- SQLite checks foreign keys only if asked

CREATE TABLE customers (
    id    INTEGER PRIMARY KEY,
    name  TEXT NOT NULL,
    city  TEXT NOT NULL
);
CREATE TABLE orders (
    id          INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    day         TEXT NOT NULL,
    amount      INTEGER NOT NULL CHECK (amount > 0)
);
INSERT INTO customers VALUES (1,'Asha','Pune'), (2,'Ravi','Kochi'), (3,'Meena','Pune');
INSERT INTO orders VALUES
    (10,1,'2026-01-05',500), (11,2,'2026-01-06',900),
    (12,1,'2026-01-09',300), (13,1,'2026-02-02',700);

-- LEFT JOIN keeps customers with no orders
SELECT c.name, COUNT(o.id) AS orders, COALESCE(SUM(o.amount), 0) AS total
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
GROUP BY c.id
ORDER BY total DESC;
```

Output:

```text
Asha|3|1500
Ravi|1|900
Meena|0|0
```

With an ordinary (inner) join, Meena would disappear. Note `COUNT(o.id)`, not `COUNT(*)`, which would count her empty row as one order.

### Normalisation

**Normalisation** means arranging columns so that each fact is stored once.

- **First normal form:** one value per cell, no lists in a column.
- **Second:** every other column depends on the whole key, not part of it.
- **Third:** other columns depend on the key only, not on each other. If `pincode` determines `city`, the pair belongs in its own table.

Start normalised. Copy data on purpose (**denormalise**) only when a measured read is too slow, and decide who keeps the copy correct.

### The order a query is evaluated

SQL is written in one order and processed, logically, in another. This explains many errors, such as why a column alias from `SELECT` cannot be used in `WHERE`.

```mermaid
flowchart LR
    F["FROM and JOIN"] --> W["WHERE: filter rows"]
    W --> G["GROUP BY"]
    G --> H["HAVING: filter groups"]
    H --> S["SELECT and window functions"]
    S --> O["ORDER BY"]
    O --> L["LIMIT"]
```

The database is free to run the steps differently, as long as the answer is the same. Choosing how is the job of the **query planner**.

### Indexes and the B+tree

Without an index, finding one row means reading every row. An **index** is a sorted structure that maps values to row locations. The usual kind is a **B-tree**, commonly in the B+tree form: inner pages guide the search, and leaf pages hold the entries in order, linked to each other.

```mermaid
flowchart TD
    R["root: below 40 go left, else right"] --> A["inner: split at 20"]
    R --> B["inner: split at 70"]
    A --> L1["leaf: 3, 11, 17"]
    A --> L2["leaf: 20, 28, 35"]
    B --> L3["leaf: 40, 52, 66"]
    B --> L4["leaf: 70, 81, 97"]
    L1 -.->|"next"| L2
    L2 -.->|"next"| L3
    L3 -.->|"next"| L4
```

Each node is a disk page holding many keys, so the tree stays shallow even for millions of rows. The linked leaves make ranges such as `BETWEEN 20 AND 60` cheap: find the start, then walk.

## Worked example

**Window functions** compute across related rows **without** collapsing them, unlike `GROUP BY`. `PARTITION BY` picks the group, `ORDER BY` the sequence.

```sql
CREATE TABLE orders (customer TEXT, day TEXT, amount INTEGER);
INSERT INTO orders VALUES
    ('Asha','2026-01-05',500), ('Ravi','2026-01-06',900),
    ('Asha','2026-01-09',300), ('Asha','2026-02-02',700),
    ('Ravi','2026-02-10',100);

SELECT customer, day, amount,
       SUM(amount)  OVER (PARTITION BY customer ORDER BY day) AS running_total,
       RANK()       OVER (PARTITION BY customer ORDER BY amount DESC) AS size_rank,
       amount - LAG(amount) OVER (PARTITION BY customer ORDER BY day) AS change
FROM orders
ORDER BY customer, day;
```

Output:

```text
Asha|2026-01-05|500|500|2|
Asha|2026-01-09|300|800|3|-200
Asha|2026-02-02|700|1500|1|400
Ravi|2026-01-06|900|900|1|
Ravi|2026-02-10|100|1000|2|-800
```

One query gives a running total, a ranking and the change from the previous order. The first `change` is empty because there is no earlier row.

**Read the query plan.** Ask the database how it will run a query before guessing. In SQLite it is `EXPLAIN QUERY PLAN`. Its wording is for people and may change between versions.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INT, amount INT)")
db.executemany("INSERT INTO orders (customer_id, amount) VALUES (?, ?)",
               ((i % 1000, i % 97) for i in range(100_000)))

def plan(sql):
    return " / ".join(row[3] for row in db.execute("EXPLAIN QUERY PLAN " + sql))

query = "SELECT SUM(amount) FROM orders WHERE customer_id = 42"
print("no index:     ", plan(query))
db.execute("CREATE INDEX by_customer ON orders (customer_id)")
print("index:        ", plan(query))
db.execute("CREATE INDEX by_customer_amount ON orders (customer_id, amount)")
print("covering:     ", plan(query))
print("function used:", plan("SELECT SUM(amount) FROM orders WHERE abs(customer_id) = 42"))
print("answer:       ", db.execute(query).fetchone()[0])
```

Output:

```text
no index:      SCAN orders
index:         SEARCH orders USING INDEX by_customer (customer_id=?)
covering:      SEARCH orders USING COVERING INDEX by_customer_amount (customer_id=?)
function used: SCAN orders
answer:        4775
```

Four lessons. `SCAN` reads everything. `SEARCH` jumps to the rows. A **covering** index holds every column the query needs, so the table is never touched. And wrapping the column in a function stops the plain index from helping.

PostgreSQL has `EXPLAIN ANALYZE`, which runs the query and shows estimated and actual row counts. A large gap between them usually explains a bad plan.

## Where it is used

- **Most business systems:** payments, orders, bookings, accounts. The current major PostgreSQL release is 19, from November 2026.
- **Inside apps.** SQLite is a library that stores a whole database in one file, used on phones, browsers and devices.
- **Analytics** uses the same SQL on column-oriented engines. See [Data modelling and warehousing](../06_data/data_modeling_warehousing.md).

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Another index | Faster reads and sorting on those columns | Slower writes, more disk |
| Normalised schema | One source of truth | More joins |
| Denormalised copy | Fast reads | You must keep copies in step |
| Raw SQL | Full power, visible cost | More code to write and check |
| ORM (object mapper) | Less boilerplate | Hidden queries you still need to understand |
| SQLite | No server, one file | One writer at a time |
| PostgreSQL or MySQL | Many writers, users, replication | A server to run |

## Common mistakes

1. **Building SQL by joining strings with user input.** It breaks on ordinary text and allows SQL injection, where input is read as a command. Always pass values as parameters.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (name TEXT)")
db.execute("INSERT INTO users VALUES ('Sean O''Brien')")
name = "Sean O'Brien"                               # an ordinary name with a quote in it

try:                                                # WRONG: input becomes part of the SQL text
    db.execute(f"SELECT * FROM users WHERE name = '{name}'")
except sqlite3.OperationalError:
    print("string building: the query broke")

rows = db.execute("SELECT name FROM users WHERE name = ?", (name,)).fetchall()
print("parameter:", rows)                           # RIGHT: the value is sent separately
```

Output:

```text
string building: the query broke
parameter: [("Sean O'Brien",)]
```

   Test only applications you own or have written permission to test. PortSwigger Web Security Academy and OWASP Juice Shop are legal places to practise. See [Web application security](../08_security/web_application_security.md).

2. **Comparing with `= NULL`.** `NULL` means unknown, so the comparison is never true. Use `IS NULL`.
3. **The N+1 query.** One query for a list, then one per item. Use a join or fetch them all at once.
4. **Forgetting to index foreign keys.** PostgreSQL does not create these indexes for you, and deletes on the parent table can become slow.
5. **Storing money as floating point.** Use an integer number of paise or a decimal type.

## What strong engineers know

- **The planner guesses from statistics.** A query that was fast for a year can turn slow when the data's shape changes. Check estimated against actual rows before rewriting the SQL.
- **An index is sorted by its columns in order.** An index on `(city, day)` serves a filter on `city`, or on `city` and `day`, but not usually `day` alone. Design indexes from your real queries, not from your tables.
- **Constraints are the last line of defence.** Application code changes, scripts bypass it and two requests race. A `UNIQUE` or `CHECK` in the database holds in all those cases.
- **Schema changes are deployments.** On a large live table, adding a column or index can block writes. Add new things first, move the code, and remove old things later.
- **Think in sets.** A loop in application code that updates rows one by one is usually far slower than one statement, because each step crosses the network and repeats the planning.

## Practice

1. **Model a library (45 min).** Tables for books, copies, members and loans in SQLite. *Done when* the database rejects a loan for a copy that does not exist.
2. **Five questions (1 hour).** Using the shop tables, find top customers per city, the gap between orders, monthly totals, customers with no orders, and a three-order moving average. *Done when* each is a single query.
3. **Index by measurement (2 hours).** Fill a table with a million rows and time three queries before and after adding indexes. *Done when* you can explain one case where an index did not help.

## Check yourself

<details><summary>1. Why does `COUNT(*)` give 1 for a customer with no orders after a LEFT JOIN?</summary>

The join keeps the customer as one row with `NULL` in the order columns. `COUNT(*)` counts rows. `COUNT(o.id)` skips nulls and gives 0.
</details>

<details><summary>2. What is the difference between `WHERE` and `HAVING`?</summary>

`WHERE` filters rows before grouping. `HAVING` filters the groups afterwards, so it can use aggregates such as `SUM`.
</details>

<details><summary>3. An index exists on `email`, but `WHERE lower(email) = ?` is slow. Why?</summary>

The index is sorted by the stored value, not by the result of the function. Create an index on the expression, or store the email already lowercased.
</details>

<details><summary>4. When is a sequential scan the right choice even with an index available?</summary>

When the query needs a large share of the table, or the table is tiny. Reading pages in order is then cheaper than jumping through the index.
</details>

<details><summary>5. Two users register the same username at the same moment. The code checks first, then inserts. What goes wrong, and what fixes it?</summary>

Both checks find nothing, so both insert. A `UNIQUE` constraint makes the database reject the second one, and the code handles that error.
</details>

## Watch and read

- [Course introduction and the relational model](https://www.youtube.com/watch?v=oeYBdghaIjc), Andy Pavlo, CMU 15-445. The start of a superb course on how databases are built.
- [Modern SQL: a lot has changed since SQL-92](https://www.youtube.com/watch?v=xEDZQtAHpX8), Markus Winand. `WITH`, window functions and more.
- [How modern SQL databases come up with algorithms you would never have dreamed of](https://www.youtube.com/watch?v=wTPGW1PNy_Y), Lukas Eder. What the planner does for you.
- [Use The Index, Luke](https://use-the-index-luke.com/), Markus Winand. A free web book on indexing.

## Sources

Checked December 2026.

- [IBM history: the relational database](https://www.ibm.com/history/relational-database) (Codd's 1970 paper)
- [SQLite: appropriate uses](https://www.sqlite.org/whentouse.html) (one writer at a time)
- [PostgreSQL 19 release notes](https://www.postgresql.org/docs/19/release-19.html) (release date)
- [PostgreSQL: using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) (estimated and actual rows)
- [PostgreSQL: index types](https://www.postgresql.org/docs/current/indexes-types.html) (B-tree as the default)
- [PostgreSQL: constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) (foreign keys are not indexed automatically)
- [SQLite: query planning](https://www.sqlite.org/queryplanner.html) (indexes, covering indexes, column order)
- [SQLite: EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html) (SCAN and SEARCH, unstable format)
- [SQLite: window functions](https://www.sqlite.org/windowfunctions.html)
- [SQLite: foreign key support](https://www.sqlite.org/foreignkeys.html) (off by default)

_Last reviewed: 2026-12_
