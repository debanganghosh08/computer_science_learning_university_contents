# API design: REST, GraphQL, gRPC and webhooks

> How to shape the contract between two programs so that it is easy to use, hard to misuse and possible to change later.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [DNS, HTTP and TLS](../03_cs_core/dns_http_tls.md), [Relational databases](../03_cs_core/relational_databases.md) | [BE301](../../03_majors/backend_engineering/year_3/BE301_api_design_rest_grpc_and_graphql/README.md) |

## What it is and why it exists

An **API** (application programming interface) is the set of requests one program accepts from another, and the answers it promises to give. Your phone app asks a server for your orders through an API. A payment company tells a shop that money arrived through one too.

The code behind an API can be rewritten at any time. The contract cannot, because other people's code depends on it. You may not know who they are, and their old mobile app may stay installed for years.

So good API design is mostly about the unhappy questions. What happens if the client sends this twice? What if the list has ten million rows? What does an error look like? How do you add a field without breaking anyone?

## How it works

Most web APIs follow **REST** ideas over HTTP. You expose **resources** (things, named by nouns) and act on them with HTTP **methods** (verbs).

| Request | Meaning | Safe? | Idempotent? |
|---|---|---|---|
| `GET /orders` | List orders | Yes | Yes |
| `GET /orders/42` | Read one order | Yes | Yes |
| `POST /orders` | Create an order | No | No |
| `PUT /orders/42` | Replace order 42 | No | Yes |
| `PATCH /orders/42` | Change part of it | No | Not guaranteed |
| `DELETE /orders/42` | Remove it | No | Yes |

**Safe** means the request does not ask the server to change anything. **Idempotent** means that sending it twice has the same intended effect as sending it once. RFC 9110 defines both, and clients and proxies rely on them, for example when retrying after a lost connection. A `GET` that deletes data breaks that trust.

**Status codes** say what happened before anyone reads the body. The first digit gives the family: 2xx worked, 3xx look elsewhere, 4xx the caller must change something, 5xx the server failed.

| Code | Use it when |
|---|---|
| 200, 201, 204 | Done; a new resource was created; done with no body |
| 400, 422 | The request is malformed; it is well formed but the values are not acceptable |
| 401, 403 | You are not identified; you are identified but not allowed |
| 404, 409 | No such resource; the request conflicts with the current state |
| 429 | Too many requests; say when to try again with `Retry-After` |
| 500, 503 | Unexpected failure; temporarily unable |

Never answer 200 with `{"success": false}` in the body. Caches, monitoring and retry logic all read the status code, and you have told them a lie.

**Errors** need a machine-readable shape. RFC 9457 defines **problem details**, sent as `application/problem+json`, with `type`, `title`, `status`, `detail` and `instance`, plus any fields of your own. It replaced RFC 7807.

```json
{
  "type": "https://api.example.com/problems/insufficient-balance",
  "title": "Insufficient balance",
  "status": 422,
  "detail": "The wallet has 120 rupees; the order needs 450.",
  "instance": "/orders/attempts/8f1c",
  "balance": 120
}
```

Clients should branch on `type`, which you keep stable, and never on the wording of `title` or `detail`.

## Worked example

### Retrying a payment without paying twice

A client sends "pay 500 rupees". The connection drops before the answer arrives. Did the payment happen? The client cannot know, and both guesses are dangerous.

The fix is an **idempotency key**: the client makes a random value for each intended action and sends the same value on every retry. The server saves the key together with the result.

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    participant D as Database
    C->>S: POST /payments, key k-1
    S->>D: one transaction: save payment and key k-1
    S--xC: reply is lost on the network
    C->>S: POST /payments again, same key k-1
    S->>D: look up k-1
    D-->>S: found, with the stored reply
    S-->>C: 201 with the same payment id
```

```python
import hashlib, json, sqlite3

db = sqlite3.connect(":memory:", isolation_level=None)          # we write BEGIN and COMMIT ourselves
db.execute("CREATE TABLE payment (id INTEGER PRIMARY KEY, account TEXT, rupees INTEGER)")
db.execute("""CREATE TABLE idempotency (account TEXT, key TEXT, request_hash TEXT,
              status INTEGER, body TEXT, PRIMARY KEY (account, key))""")

def fingerprint(payload):
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()

def create_payment(account, key, payload):
    if not key:
        return 400, {"title": "Idempotency-Key header is required"}
    wanted = fingerprint(payload)
    db.execute("BEGIN IMMEDIATE")                               # one writer at a time
    try:
        seen = db.execute("SELECT request_hash, status, body FROM idempotency "
                          "WHERE account = ? AND key = ?", (account, key)).fetchone()
        if seen:
            db.execute("COMMIT")
            if seen[0] != wanted:
                return 422, {"title": "Key already used for a different request"}
            return seen[1], json.loads(seen[2])                 # replay the first answer
        row = db.execute("INSERT INTO payment (account, rupees) VALUES (?, ?)",
                         (account, payload["rupees"])).lastrowid
        status, body = 201, {"payment_id": row, "rupees": payload["rupees"]}
        db.execute("INSERT INTO idempotency VALUES (?, ?, ?, ?, ?)",
                   (account, key, wanted, status, json.dumps(body)))
        db.execute("COMMIT")                                    # payment and key are saved together
        return status, body
    except Exception:
        db.execute("ROLLBACK")
        raise

print(create_payment("asha", None, {"rupees": 500}))
print(create_payment("asha", "k-1", {"rupees": 500}))
print(create_payment("asha", "k-1", {"rupees": 500}))           # the client retries
print(create_payment("asha", "k-1", {"rupees": 900}))           # same key, new request
print("payments stored:", db.execute("SELECT COUNT(*) FROM payment").fetchone()[0])
```

Output:

```text
(400, {'title': 'Idempotency-Key header is required'})
(201, {'payment_id': 1, 'rupees': 500})
(201, {'payment_id': 1, 'rupees': 500})
(422, {'title': 'Key already used for a different request'})
payments stored: 1
```

Three details matter. The key is stored per account, so one user cannot read another's reply. A hash of the request catches a key reused by mistake. And the payment and the key are written in **one transaction**. If they were two separate writes, a crash between them would bring the double payment back.

When the effect is outside your database, such as a call to a bank, you cannot put both in one transaction. Then record the key as "in progress" first, pass an idempotency key on to the bank, and answer 409 to a second request that arrives while the first is still running.

There is an IETF draft for an `Idempotency-Key` header. As of December 2026 it is still a draft, not an RFC. It suggests 400 for a missing key, 409 for a request still being processed and 422 for a key reused with a different body.

### Paging through a list that keeps changing

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE post (id INTEGER PRIMARY KEY, title TEXT)")
db.executemany("INSERT INTO post VALUES (?, ?)", [(i, f"post {i}") for i in range(1, 7)])

def by_offset(offset, limit=3):
    sql = "SELECT id FROM post ORDER BY id DESC LIMIT ? OFFSET ?"
    return [r[0] for r in db.execute(sql, (limit, offset))]

def by_cursor(before=None, limit=3):
    sql = "SELECT id FROM post WHERE id < ? ORDER BY id DESC LIMIT ?"
    ids = [r[0] for r in db.execute(sql, (before or 10**18, limit))]
    return ids, (ids[-1] if len(ids) == limit else None)

first_offset = by_offset(0)
first_cursor, cursor = by_cursor()
db.execute("INSERT INTO post VALUES (7, 'post 7')")     # someone posts between the two requests

print("offset page 1:", first_offset, " page 2:", by_offset(3))
print("cursor page 1:", first_cursor, " page 2:", by_cursor(cursor)[0])
```

Output:

```text
offset page 1: [6, 5, 4]  page 2: [4, 3, 2]
cursor page 1: [6, 5, 4]  page 2: [3, 2, 1]
```

With **offset** paging, the new row pushed everything down and post 4 appeared twice. A **cursor** says "after this item", so new rows do not shift it, and the database can jump to the place with an index instead of counting past all earlier rows. Return the cursor as an opaque string so that you can change what is inside it.

### Describing the contract

**OpenAPI** is a standard file format that lists paths, parameters and response shapes. Tools use it to build documentation, client libraries and request checks. Version 3.2 is the current line.

```yaml
openapi: 3.2.0
info: {title: Orders API, version: "1.0"}
paths:
  /orders/{id}:
    get:
      parameters:
        - {name: id, in: path, required: true, schema: {type: integer}}
      responses:
        "200": {description: The order}
        "404":
          description: No such order
          content:
            application/problem+json: {schema: {type: object}}
```

## Where it is used

| Style | How it works | Fits well | Watch out for |
|---|---|---|---|
| **REST** over HTTP, usually JSON | Resources and standard methods | Public APIs, web and mobile backends | Several calls to build one screen |
| **GraphQL** | The client writes a query naming the fields it wants, checked against a typed schema | Many screens with different data needs | Expensive queries, harder caching, many database calls per query |
| **gRPC** | Typed functions described in a `.proto` file, with generated code | Calls between your own services, streaming | Browsers need a translating layer; messages are not readable by eye |
| **Webhooks** | The server calls *your* URL when something happens | Telling others about events, such as a payment | Duplicates, delays, and forged calls |

GraphQL began at Facebook, and its specification had a new edition in September 2025. gRPC supports one request and one response, streaming in either direction, and streaming both ways. Its guide advises clients to set a **deadline**, because a call may otherwise wait without limit.

A webhook receiver should do very little: check the signature, store the event, answer quickly, and process later.

```mermaid
flowchart LR
    E["Event at the sender"] --> P["Signed POST to your URL"]
    P --> V{"Signature and timestamp valid?"}
    V -->|"no"| X["Reject"]
    V -->|"yes"| S["Save the event by its delivery id"]
    S --> A["Answer 2xx at once"]
    S --> W["Worker processes it, once per id"]
```

GitHub, for example, asks for a 2xx answer within 10 seconds and gives each delivery an id that stays the same on redelivery. The Standard Webhooks project describes a shared way to sign the id, timestamp and body.

## Choices and trade-offs

**Versioning.** Adding an optional field or a new endpoint is usually safe, if clients ignore fields they do not know. Removing or renaming a field, changing its type, making an optional input required or adding a new value to a closed list can break them.

| Way to version | Gives you | Costs you |
|---|---|---|
| Only ever add | No version numbers, no migration | Old names stay forever |
| Version in the path, `/v2/orders` | Obvious and easy to route | You run two versions, and clients move slowly |
| Version in a header, or by date per client | Fine control, stable URLs | Harder to test and to explain |

**Rate limits** protect you and keep one noisy client from hurting others. A **token bucket** is common: tokens refill at a steady rate, each request takes one, and saved tokens allow short bursts. Answer 429 with `Retry-After`. Standard `RateLimit` headers are still an IETF draft. Other algorithms, and more on idempotency, are in this repository's [Building blocks](../../06_career_and_market_readiness/03_system_design/building_blocks.md).

**Synchronous or not.** If work takes longer than a few seconds, answer 202 with a URL where the job's status can be read, or send a webhook when it ends.

## Common mistakes

1. **Exposing your tables as your API.** Then every schema change is a breaking change. Design resources around what callers do.
2. **Lists without limits.** It works with 20 rows in testing and falls over with 200,000. Every list gets a page size and a maximum.
3. **Checking only that the user is logged in.** `GET /orders/42` must also check that order 42 belongs to this caller. See [Authentication and authorisation](authentication_and_authorization.md).
4. **Verbs everywhere.** `/getUser`, `/userDelete2` and `/fetch-all-users-new` show that nobody owns the naming.
5. **Vague errors.** "Something went wrong" sends the caller to your support inbox. Say what was wrong and whether retrying helps.
6. **Retrying without backoff.** Wait longer each time and add randomness, or every client retries at once and keeps the server down.

Mistake 3 is a security fault. Test for it only on your own systems or with **written permission**. PortSwigger Web Security Academy and OWASP Juice Shop are legal places to practise.

## What strong engineers know

- **Every observable behaviour becomes part of the contract.** Field order, error wording and response speed will all be depended on by somebody. Promise little, and be strict about what you accept, because you can relax a rule later but rarely tighten one.
- **A timeout is not a failure, it is "unknown".** The work may have happened. Any operation that moves money or sends messages needs a key or a way to ask for its status before retrying.
- **Design the client code first.** Write the three calls a developer will make for the most common task, before writing the server. Awkward names and missing fields show up in minutes.
- **IDs are forever.** Use identifiers that are unique and unguessable, return them as strings, and do not let callers parse meaning from them. A large 64-bit ID sent as a JSON number can lose precision, because JavaScript reads JSON numbers as floating point values.
- **Webhooks are a queue you do not control.** Expect duplicates, out of order delivery and silence. Keep a way to fetch the current state, and check it periodically.

## Practice

1. **Design a library API (45 min).** Books, members, loans. List methods, paths, status codes and two problem-detail errors. *Done when* "borrow a book that is already out" has one clear answer.
2. **Add expiry to the keys (1 hour).** Extend the payment sample so keys older than 24 hours can be deleted, using a clock you pass in. *Done when* a test shows a replay before expiry and a new payment after it, and you can say why that second case is risky.
3. **Break your own client (2 hours).** Write a JSON reader for one endpoint, then add a field and a new status value to the server data. *Done when* the client survives both.

## Check yourself

<details><summary>1. Why is POST not idempotent by default, while PUT is?</summary>

PUT says "make the resource at this address equal to this", so repeating it changes nothing more. POST says "process this", and repeating it may create a second order.
</details>

<details><summary>2. A request with a used idempotency key has a different body. What should happen?</summary>

Reject it, for example with 422. Returning the old reply would hide a client bug, and processing it would break the promise of the key.
</details>

<details><summary>3. When is offset paging acceptable?</summary>

Small or rarely changing lists where users jump to page numbers, such as a short admin table.
</details>

<details><summary>4. Your mobile app needs five REST calls to draw one screen. Name two fixes.</summary>

A backend endpoint shaped for that screen, or GraphQL so the client asks for all fields in one query. Each moves complexity to the server.
</details>

<details><summary>5. Why answer a webhook before processing it?</summary>

The sender has a time limit and will treat a slow answer as a failure and redeliver. Save the event first, so that answering early cannot lose it.
</details>

## Watch and read

- [How To Design A Good API and Why it Matters](https://www.youtube.com/watch?v=aAb7hSCtvGw), Joshua Bloch, Google Tech Talk. About library APIs, but "easy to use and hard to misuse" applies to web APIs too.
- [Spec-ulation](https://www.youtube.com/watch?v=oyLBGkS5ICk), Rich Hickey. Why breaking changes hurt, and growing by adding.
- [GraphQL: The Documentary](https://www.youtube.com/watch?v=783ccP__No8). Which problems GraphQL was built to solve.
- [RFC 9457, Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html). Short and readable.

## Sources

Checked December 2026.

- [RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) (safe and idempotent methods, status codes)
- [RFC 9457, Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html)
- [IETF draft: The Idempotency-Key HTTP Header Field](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/)
- [IETF draft: RateLimit header fields for HTTP](https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/)
- [OpenAPI Specification versions](https://spec.openapis.org/oas/)
- [GraphQL: September 2025 edition](https://graphql.org/blog/2025-09-08-september-edition/)
- [gRPC core concepts](https://grpc.io/docs/what-is-grpc/core-concepts/) and [deadlines guide](https://grpc.io/docs/guides/deadlines/)
- [GitHub docs: webhook best practices](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks)
- [Standard Webhooks](https://github.com/standard-webhooks/standard-webhooks)
- [GraphQL: The Documentary](https://www.youtube.com/watch?v=783ccP__No8) (its origin at Facebook)

_Last reviewed: 2026-12_
