# Architecture styles: monolith, modular, microservices, event-driven

> How to cut a system into parts, how the parts talk, and what each choice costs you later.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [Design patterns](design_patterns.md), [API design](api_design.md) | [SWE301](../../03_majors/software_engineering/year_3/SWE301_software_architecture_and_design_patterns/README.md), [BE404](../../03_majors/backend_engineering/year_4/BE404_microservices_service_mesh_and_platform_apis/README.md) |

## What it is and why it exists

A small team builds a food ordering app as one program. It works. Two years later there are forty developers, a change to coupons breaks delivery tracking, and nobody can release without asking everybody else.

**Software architecture** is the set of decisions that are expensive to change: where the boundaries are, who may depend on whom, where data lives and how parts communicate. An **architecture style** is a common way of making those decisions.

The goal is to keep change cheap. A good boundary lets one team change one thing without reading, testing or releasing everything else. Scaling for traffic matters too, but most systems hit the people problem first.

## How it works

Four styles cover most conversations.

| Style | What it is | Good when | The price |
|---|---|---|---|
| **Monolith** | One codebase, one deployable program | A new product, a small team | Without discipline, everything depends on everything |
| **Modular monolith** | One deployable, split into modules with enforced borders | Several teams, one product | Borders need tooling and review to stay real |
| **Microservices** | Many small services, each deployed alone and owning its data | Many teams that must release independently | Network failures, distributed data, much more operations |
| **Event-driven** | Parts publish facts and others react | Many reactions to one fact, work that can happen later | The flow is harder to see; data is briefly out of date |

The last one is a way of communicating, not a separate way of packaging. A monolith can use events, and microservices often do.

### Boundaries and dependency direction

A good module groups things that change together, usually by business subject (orders, payments, delivery) and not by technical kind (controllers, models, helpers). Each module offers a small public surface and hides its tables.

**Hexagonal architecture**, also called **ports and adapters**, adds a rule about direction. The business logic sits in the middle and defines the interfaces it needs, called **ports**. Databases, web frameworks and vendors plug in from outside as **adapters**. Alistair Cockburn's aim in describing it was that an application could be driven equally by users, programs or tests.

```mermaid
flowchart LR
    W["Web handlers"] --> P1["Port: place order"]
    CLI["Tests and scripts"] --> P1
    P1 --> D["Business rules: depend on nothing outside"]
    D --> P2["Port: save order"]
    D --> P3["Port: take payment"]
    DB["Database adapter"] -.->|"implements"| P2
    PAY["Vendor adapter"] -.->|"implements"| P3
```

Clean architecture and onion architecture are close relatives. All of them say: dependencies point inward.

### Conway's law

Melvin Conway observed in 1968 that a system's design ends up as a copy of the communication structure of the organisation that built it. Four teams asked to build a compiler will tend to build four passes. So architecture and team structure have to be planned together. Splitting one team into six services does not create independence. It creates one team with six things to deploy.

### Events: four different things

Martin Fowler points out that "event-driven" means at least four patterns:

- **Event notification:** "order 17 was placed". Listeners call back if they need more.
- **Event-carried state transfer:** the event carries the data, so listeners keep their own copy and do not call back.
- **Event sourcing:** the list of events *is* the stored data, and current state is computed from it.
- **CQRS** (Command Query Responsibility Segregation): one model for changing data and a different one for reading it.

They can be used separately. Delivery guarantees, the outbox and sagas are covered in [Queues and events](queues_and_events.md). Fowler also warns that CQRS adds complexity to most systems and belongs only in the parts that clearly need it.

## Worked example

**Enforce the boundaries with a program.** A rule written in a wiki is broken within a month. A check that runs on every change is not. This one reads the import lines of each file and applies a layer rule.

```python
import ast

# Which layers each layer is allowed to import. The domain imports nothing of ours.
ALLOWED = {
    "domain": set(),
    "app":    {"domain"},
    "web":    {"app", "domain"},
    "infra":  {"app", "domain"},
}

# A tiny project, held in a dictionary so the sample runs anywhere.
FILES = {
    "shop/domain/order.py":    "from dataclasses import dataclass\n",
    "shop/domain/discount.py": "from shop.infra.db import load_rules\n",
    "shop/app/checkout.py":    "from shop.domain.order import Order\n",
    "shop/app/refund.py":      "import json\nimport shop.web.views\n",
    "shop/infra/db.py":        "import sqlite3\nfrom shop.domain import order\n",
    "shop/web/views.py":       "from shop.app.checkout import checkout\nfrom shop import infra\n",
}

def imported_names(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield node.lineno, alias.name
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            for alias in node.names:
                yield node.lineno, f"{node.module}.{alias.name}"

def violations(files):
    for path, source in sorted(files.items()):
        layer = path.split("/")[1]
        for line, name in imported_names(source):
            parts = name.split(".")
            if parts[0] != "shop":
                continue                          # not our code
            target = parts[1]
            if target != layer and target not in ALLOWED[layer]:
                yield f"{path}:{line}  {layer} must not import {target}  ({name})"

found = list(violations(FILES))
for message in found:
    print(message)
print(f"{len(found)} violations")
```

Output:

```text
shop/app/refund.py:2  app must not import web  (shop.web.views)
shop/domain/discount.py:1  domain must not import infra  (shop.infra.db.load_rules)
shop/web/views.py:2  web must not import infra  (shop.infra)
3 violations
```

In a real project the script reads files from disk and fails the build. It ignores relative and dynamic imports, so ready-made tools for your language are usually a better long-term choice.

**What a chain of services costs.** If one request needs several services and all must answer, their failure chances add up. This assumes failures are independent, which is optimistic.

```python
month_minutes = 30 * 24 * 60
each = 0.999                                  # example: every service is up 99.9% of the time

print("services in the chain | request succeeds | minutes of failure per 30 days")
for n in (1, 3, 5, 10, 20):
    together = each ** n                      # all of them must be up, if failures are independent
    print(f"{n:>21} | {together:>16.2%} | {month_minutes * (1 - together):>30.0f}")
```

Output:

```text
services in the chain | request succeeds | minutes of failure per 30 days
                    1 |           99.90% |                             43
                    3 |           99.70% |                            129
                    5 |           99.50% |                            216
                   10 |           99.00% |                            430
                   20 |           98.02% |                            856
```

Ten good services in a row make a noticeably worse one. Timeouts, retries, fallbacks and asynchronous calls reduce this, and each is more code to write and operate.

## Where it is used

- **Modular monolith.** Shopify described in 2019 how it reorganised a large Ruby on Rails application by business subject and built tooling to flag calls that crossed module borders, instead of splitting into services.
- **Monolith first.** Fowler advises starting new applications this way, because good boundaries are hard to guess before the product has settled.
- **Microservices.** Large organisations use them so that many teams can release without waiting for each other.
- **Ports and adapters.** Common wherever business rules are complex and must be tested without infrastructure.
- **Events.** Order processing, notifications, audit trails and feeding search or analytics copies.

## Choices and trade-offs

| Question | Keep it together if | Split it out if |
|---|---|---|
| Release | One team, releases are easy | Teams block each other's releases |
| Scale | All parts have similar load | One part needs very different hardware or far more copies |
| Failure | A failure anywhere may stop the request | One part must survive when another is down |
| Data | Changes must be in one transaction | The parts can be briefly inconsistent |
| Technology | One language fits | A part truly needs another, such as Python for models |

```mermaid
flowchart TD
    A["New system"] --> B["Monolith with clear modules"]
    B --> C{"Do teams block each other, or does one part need its own scaling?"}
    C -->|"No"| B
    C -->|"Yes"| D{"Is the module boundary stable and its data separate?"}
    D -->|"No"| E["Fix the boundary inside the monolith first"]
    D -->|"Yes"| F["Extract that one module as a service"]
    E --> C
```

### Write the decision down

An **architecture decision record** (ADR) is a short text file per decision, kept with the code. Michael Nygard's original form has a title, context, decision, status and consequences.

```text
ADR 7: Keep orders and payments in one deployable

Status: accepted
Context: 6 developers. Orders and payments change together most weeks.
Decision: We will keep them as two modules in one service.
Consequences: One transaction covers both. Releases stay simple.
  We cannot scale them separately. Revisit if a second team takes over payments.
```

## Common mistakes

1. **Microservices for a team of four.** Most of the week goes into pipelines, tracing and local setup.
2. **The distributed monolith.** Services that must be released together, or that read each other's tables. You pay for the network and get no independence.
3. **Splitting by layer.** A "database service", a "logic service" and an "API service" mean every feature touches all three.
4. **A shared library of business classes.** One change forces every service to upgrade. Share contracts, not models.
5. **Events used as hidden commands.** If the publisher needs a particular service to act, call it or send a command, and handle the answer.
6. **Event sourcing everywhere.** Old events live forever, so their formats need versions and migrations for years.

## What strong engineers know

- **The hard part is data, not code.** Splitting a module is easy; splitting a table that five modules join is months of work. Give each module its own tables while it is still cheap.
- **A network call is not a function call.** It can be slow, fail, or succeed without telling you. Every new boundary across a network needs a timeout, a retry rule and an answer to "did it happen?".
- **Boundaries are found, not designed.** Early guesses are usually wrong, and moving a boundary inside one codebase is a refactoring, while moving it between services is a project.
- **Architecture decays through small exceptions.** One "temporary" import across a border invites the next. Automated checks protect the design when reviewers are tired.
- **Organise for the change you expect.** Ask which features came through last year and how many modules each one touched. That list is better evidence than any style's reputation.

## Practice

1. **Run the checker on real code (1 hour).** Point the script at a project of yours. *Done when* you have a list of crossings and can say which are mistakes and which show a wrong rule.
2. **Draw your system (45 min).** Show containers and their calls, then mark which team owns each. *Done when* you can name one place where Conway's law shows.
3. **Write an ADR (30 min).** Record one decision you made recently, including what you gave up. *Done when* a new teammate could tell when to reopen it.

## Check yourself

<details><summary>1. Two services must always be deployed together. What does that tell you?</summary>

The boundary is in the wrong place. They are one unit of change. Merge them, or redesign the contract so that each can change alone.
</details>

<details><summary>2. Why does the domain layer not import the database code?</summary>

So that business rules can be tested and changed without infrastructure. The domain declares what it needs and the database code implements it.
</details>

<details><summary>3. What is the difference between event notification and event-carried state transfer?</summary>

A notification says only that something happened, so the listener may call back for details. State transfer puts the details in the event, which removes the call but leaves a copy that can lag.
</details>

<details><summary>4. Twelve services each 99.9% available are all needed for one page. Roughly how available is the page?</summary>

About 0.999 to the power 12, close to 98.8%, if failures are independent. Make some calls optional, cache, or move them out of the request.
</details>

<details><summary>5. When is a monolith the wrong choice?</summary>

When parts must scale, fail or release independently and the organisation can operate them, for example a heavy video processing job beside a light web app.
</details>

## Watch and read

- [The Clean Architecture in Python](https://www.youtube.com/watch?v=DJtef410XaM), Brandon Rhodes, PyOhio 2014. Why input and output belong at the edges.
- [The Many Meanings of Event-Driven Architecture](https://www.youtube.com/watch?v=STKCRSUsyP0), Martin Fowler, GOTO 2017.
- [Avoiding Microservice Megadisasters](https://www.youtube.com/watch?v=gfh-VCTwMw8), Jimmy Bogard. The story of a distributed monolith.
- [Visualising software architecture with the C4 model](https://www.youtube.com/watch?v=x2-rSnhpw0g), Simon Brown, 2019. Diagrams that people can read.

## Sources

Checked December 2026.

- [Melvin Conway, Conway's Law](https://www.melconway.com/Home/Conways_Law.html)
- [Alistair Cockburn, Hexagonal architecture](https://alistair.cockburn.us/hexagonal-architecture/)
- [Martin Fowler, What do you mean by "Event-Driven"?](https://martinfowler.com/articles/201701-event-driven.html)
- [Martin Fowler, CQRS](https://martinfowler.com/bliki/CQRS.html)
- [Martin Fowler, MonolithFirst](https://martinfowler.com/bliki/MonolithFirst.html)
- [Shopify Engineering, Deconstructing the Monolith, 2019](https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity)
- [Michael Nygard, Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)

_Last reviewed: 2026-12_
