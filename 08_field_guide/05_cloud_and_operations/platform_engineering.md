# Platform engineering, service mesh and developer experience

> Building the shared tools that let product teams ship safely without becoming infrastructure experts.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L3 → L4 | 25 minutes | [Kubernetes](kubernetes.md), [CI/CD pipelines](ci_cd.md) | [OPS401](../../03_majors/devops_sre_platform_engineering/year_4/OPS401_platform_engineering_and_internal_developer/README.md), [BE404](../../03_majors/backend_engineering/year_4/BE404_microservices_service_mesh_and_platform_apis/README.md) |

## What it is and why it exists

A new developer joins and must launch a small service. They need a repository, a build pipeline, a database, secrets, a place to run, logs, alerts and permissions. Each has its own tool and its own person to ask. It takes two weeks. Every team repeats this, each a little differently.

This is **cognitive load**: the amount a person must keep in their head to do a job. "You build it, you run it" gave teams freedom, and also gave each of them all of the operations work.

**Platform engineering** answers with a product for developers. The CNCF's white paper calls a platform an integrated collection of capabilities, defined and presented according to the needs of its users. In daily words, it is an **internal developer platform (IDP)**: self-service tools, templates and APIs that cover the common path from code to production.

The word to notice is **product**. It has users (your developers), who can choose not to use it. A platform built without asking them is just a new set of rules.

## How it works

### Golden paths

A **golden path** (or paved road) is the supported way to do a common task. Spotify's engineers describe it as the "opinionated and supported" path to build something. Pick the path for "a new web service", and you get a repository with a pipeline, a health check, logging, alerts and deployment already wired up.

The path is a recommendation that is easier than the alternative. Teams may leave it, and then they own what they built.

```mermaid
flowchart TD
    D["Product developer"] --> I["Interfaces: portal, command line, templates, APIs"]
    I --> O["Orchestration: CI/CD, GitOps, infrastructure as code, policy checks"]
    O --> R["Resources: clusters, databases, queues, secrets"]
    O --> Q["Shared services: identity, observability, security scanning"]
```

The layers below the interface can change without retraining every developer. That is the value of the platform: a stable promise on top of moving parts. The pieces are covered in [CI/CD pipelines](ci_cd.md), [GitOps](gitops.md), [Infrastructure as code](infrastructure_as_code.md) and [Observability](observability.md).

### Portals and Backstage

A **developer portal** is one website to find services, owners, documents and templates. **Backstage** is an open source framework for building one. It was born at Spotify and is now a CNCF project at the incubating level. Its main parts are a **software catalog** (who owns what), **software templates** (create a new project from a form) and TechDocs (documentation kept with the code).

Each service describes itself in a file in its own repository:

```yaml
apiVersion: backstage.io/v1alpha1
kind: Component
metadata:
  name: pay-api
  description: Takes card and UPI payments
spec:
  type: service
  lifecycle: production
  owner: team-payments
  system: checkout
  dependsOn:
    - resource:default/pay-database
```

This needs a running Backstage instance to show up in a catalog. A template is another file. It asks questions and then runs steps:

```gotemplate
apiVersion: scaffolder.backstage.io/v1beta3
kind: Template
metadata:
  name: web-service
  title: New web service
spec:
  owner: team-platform
  type: service
  parameters:
    - title: About the service
      required: [name, owner]
      properties:
        name:
          type: string
        owner:
          type: string
          ui:field: OwnerPicker
  steps:
    - id: fetch
      name: Copy the skeleton
      action: fetch:template
      input:
        url: ./skeleton
        values:
          name: ${{ parameters.name }}
          owner: ${{ parameters.owner }}
    - id: publish
      name: Create the repository
      action: publish:github
      input:
        repoUrl: github.com?owner=example-org&repo=${{ parameters.name }}
    - id: register
      name: Add to the catalog
      action: catalog:register
      input:
        repoContentsUrl: ${{ steps.publish.output.repoContentsUrl }}
        catalogInfoPath: /catalog-info.yaml
```

A portal is the front of a platform, not the platform. If clicking "create" still opens a ticket that a person handles next week, you have a nicer form, not self-service.

### Service mesh

With many services calling each other, every team needs encryption, identity, timeouts, retries and metrics. Writing them into each program, in each language, does not scale. A **service mesh** moves them into network proxies that sit beside or below your services. A **control plane** tells the proxies what to do.

```mermaid
sequenceDiagram
    participant A as Order service
    participant PA as Proxy for orders
    participant PB as Proxy for payments
    participant B as Payment service
    A->>PA: Plain request
    PA->>PB: Mutual TLS: both sides prove identity
    PB->>PB: Is "orders" allowed to call "payments"?
    PB->>B: Request
    B-->>A: Response, back through both proxies
    PA->>PA: Record latency and status
```

In **mutual TLS (mTLS)**, the server checks the client's certificate as well as the other way round. The mesh issues and renews the certificates itself. So "who is calling" comes from a cryptographic identity, not from an IP address.

Two well known meshes are **Istio** and **Linkerd**. Linkerd turns mTLS on by default between its meshed workloads. Istio can run in two modes. In **sidecar** mode, an Envoy proxy runs next to every application instance. In **ambient** mode, one lightweight proxy per node (ztunnel) handles encryption and identity, and an optional **waypoint** proxy adds HTTP-level features.

By default, Istio uses a **permissive** mode that accepts both encrypted and plain traffic, so you can move service by service. This policy then requires encryption for one namespace. Applying it needs a cluster with Istio.

```yaml
apiVersion: security.istio.io/v1
kind: PeerAuthentication
metadata:
  name: default
  namespace: shop
spec:
  mtls:
    mode: STRICT
```

A mesh is powerful and heavy. It adds a hop, memory, upgrades and a new thing to debug. With five services, TLS libraries and good client timeouts are often enough.

## Worked example

**A golden path needs a check.** Rules written in a wiki are forgotten. Rules that run in the pipeline are followed. Here some rules block a deployment and some only advise.

```python
import re

TEAMS = {"payments", "catalogue", "search"}

# each rule: (name, required?, test)
RULES = [
    ("owner is a real team",     True,  lambda s: s.get("owner") in TEAMS),
    ("image pinned by digest",   True,  lambda s: re.search(r"@sha256:[0-9a-f]{64}$", s.get("image", ""))),
    ("health check path",        True,  lambda s: s.get("health_path", "").startswith("/")),
    ("memory limit set",         True,  lambda s: s.get("memory_mb", 0) > 0),
    ("runbook link",             False, lambda s: s.get("runbook", "").startswith("https://")),
    ("availability target",      False, lambda s: 90 <= s.get("slo_percent", 0) < 100),
]

def check(name, service):
    failed = [(rule, required) for rule, required, ok in RULES if not ok(service)]
    blocked = any(required for _, required in failed)
    score = len(RULES) - len(failed)
    print(f"{name:<10}{score}/{len(RULES)}  {'BLOCKED' if blocked else 'can deploy'}")
    for rule, required in failed:
        print(f"           {'must fix' if required else 'advice  '}: {rule}")
    return blocked

pinned = "registry.example.com/pay@sha256:" + "a" * 64
services = {
    "pay-api": {"owner": "payments", "image": pinned, "health_path": "/healthz",
                "memory_mb": 512, "runbook": "https://example.com/run/pay", "slo_percent": 99.9},
    "search":  {"owner": "search", "image": pinned, "health_path": "/ready", "memory_mb": 256},
    "old-cron": {"owner": "ravi", "image": "registry.example.com/cron:latest", "slo_percent": 100},
}
blocked = [name for name, s in services.items() if check(name, s)]
print("blocked:", ", ".join(blocked))
```

Output:

```text
pay-api   6/6  can deploy
search    4/6  can deploy
           advice  : runbook link
           advice  : availability target
old-cron  0/6  BLOCKED
           must fix: owner is a real team
           must fix: image pinned by digest
           must fix: health check path
           must fix: memory limit set
           advice  : runbook link
           advice  : availability target
blocked: old-cron
```

Each message says what to fix. A check that only says "failed" sends the developer back to your team, which defeats the point.

**Measure whether it helps.** A simple, honest measure is how long a new service takes to reach production. The data below is made up.

```python
from statistics import median

# example data: hours from "repository created" to "first deploy in production"
new_services = [
    ("golden path", 3), ("golden path", 5), ("golden path", 4), ("golden path", 30), ("golden path", 6),
    ("by hand", 40), ("by hand", 72), ("by hand", 26), ("by hand", 120),
]

teams_total, teams_on_path = 14, 9

for way in ("golden path", "by hand"):
    hours = [h for w, h in new_services if w == way]
    print(f"{way:<12}{len(hours)} services  median {median(hours):>5.1f} h  mean {sum(hours) / len(hours):>5.1f} h  worst {max(hours):>3} h")
print(f"teams using the path: {teams_on_path}/{teams_total} = {teams_on_path / teams_total:.0%}")
```

Output:

```text
golden path 5 services  median   5.0 h  mean   9.6 h  worst  30 h
by hand     4 services  median  56.0 h  mean  64.5 h  worst 120 h
teams using the path: 9/14 = 64%
```

The median shows the normal experience. The 30-hour case is worth a conversation: something on the path failed that team. Be careful with cause: teams that chose the path may have had easier services.

## Where it is used

- **Organisations with many teams**, where the same setup work is repeated dozens of times.
- **Regulated work** such as banking and health, where security and audit controls can be built into the path once.
- **Onboarding.** A new developer ships a small change on day one instead of week three.
- **Microservice estates**, where a catalog answers "who owns this, and who calls it?" during an incident.
- **Small companies** too, in a small form: one repository template and one shared pipeline is already a platform.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Buy a hosted platform (PaaS or commercial portal) | Value in days, little to run | Its limits and price, less control |
| Build on open source (Backstage and others) | Fits your organisation exactly | A team to build and keep upgrading it |
| Mandatory platform | Consistency, easier audits | Workarounds, and no signal about quality |
| Optional platform | Honest feedback from adoption | Some teams go their own way |
| Service mesh | Encryption, identity and metrics with no code change | Extra proxies, upgrades and debugging depth |
| Libraries in each service | Simple, fast, no new infrastructure | Repeated per language, uneven upgrades |

**Do not build a platform** for two teams with three services. Write good documentation and one template, and wait until the repeated pain is real.

## Common mistakes

1. **Starting with the portal.** A beautiful catalog over manual processes changes nothing. Automate one full journey first.
2. **Building for the platform team's taste.** Ask developers where they lose time, and watch them do the task.
3. **Hiding everything.** When the abstraction breaks, developers cannot see why. Show the generated files, logs and errors.
4. **One path for every kind of work.** A data pipeline and a mobile backend differ. Offer a few paths, not one, and not fifty.
5. **Measuring tickets closed.** Measure waiting time, adoption, satisfaction and delivery results.
6. **Retries in both the code and the mesh.** Three attempts in each multiply to nine. See [Resilience and chaos engineering](resilience_and_chaos.md).

## What strong engineers know

- **Start with the thinnest thing that removes real pain.** DORA's guidance is to pick the most common workflow and make that one clearly better. A platform built all at once arrives late and solves last year's problem.
- **Adoption is the best review.** If teams avoid a mandatory tool through side doors, the tool is telling you something. Count the side doors.
- **The migration is the work.** A new path helps new services. The hundred old ones need upgrades, help and a date, or you now support two worlds for years.
- **Delivery metrics describe a team, not a person.** DORA uses five: change lead time, deployment frequency, failed deployment recovery time, change fail rate and deployment rework rate. Turn them into individual targets and people will game them.
- **A shared platform is shared risk.** A bad change to a common pipeline, template or mesh reaches everyone at once. Roll platform changes out in stages, exactly as you would a product.

## Practice

1. **Add a rule (30 min).** Require that production services have at least two replicas. *Done when* the failure message tells the developer the exact field to set.
2. **Write a template (1 hour).** Make a folder that is a working skeleton: a small web app, a test, a Dockerfile, a pipeline and a catalog file. *Done when* a friend can copy it and get a green build with only the README.
3. **Interview and map (2 hours).** Ask two developers to walk you through their last new service or deploy. *Done when* you have a list of every wait, with its length, and one proposal for the longest.

## Check yourself

<details><summary>1. What makes something a platform rather than a collection of tools?</summary>

It is offered as one product with self-service interfaces, a clear owner, documentation and support, designed around what its users need to do.
</details>

<details><summary>2. A mesh gives you mTLS. Does that decide which service may call which?</summary>

Not by itself. mTLS proves identity and encrypts. You still need authorisation rules that say which identities may call which services.
</details>

<details><summary>3. Why can a sidecar-less mesh use less memory?</summary>

A sidecar mesh runs one proxy next to every application instance. In ambient mode, the pods on a node share a lightweight proxy, and HTTP-level proxies are added only where needed.
</details>

<details><summary>4. Deployment frequency doubled after the platform launched. Is that proof the platform works?</summary>

No. It is a good sign, but look at failure rate and recovery time, ask developers, and consider other changes made in the same period.
</details>

<details><summary>5. A team wants to leave the golden path for a new database. What do you say?</summary>

They may, if they take on backups, upgrades, monitoring and on-call for it. If many teams want it, that is a signal to add it to the platform.
</details>

## Watch and read

- [What I Wish I Had Known Before Scaling Uber to 1000 Services](https://www.youtube.com/watch?v=kb-m2fasdDY), Matt Ranney, GOTO 2016. The sprawl that platforms exist to tame.
- [CNCF Platforms White Paper](https://tag-app-delivery.cncf.io/whitepapers/platforms/). Definitions, capabilities and how to measure.
- [Platform Engineering Maturity Model](https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/). A way to assess where you are.
- [DORA: Platform engineering](https://dora.dev/capabilities/platform-engineering/). Practical advice from the research programme.

## Sources

Checked December 2026.

- [CNCF Platforms White Paper](https://tag-app-delivery.cncf.io/whitepapers/platforms/) (definition, value, measures)
- [DORA: Capabilities: Platform engineering](https://dora.dev/capabilities/platform-engineering/) and [DORA's software delivery performance metrics](https://dora.dev/guides/dora-metrics/)
- [Spotify Engineering: How We Use Golden Paths to Solve Fragmentation in Our Software Ecosystem](https://engineering.atspotify.com/2020/08/how-we-use-golden-paths-to-solve-fragmentation-in-our-software-ecosystem)
- [Backstage: What is Backstage?](https://backstage.io/docs/overview/what-is-backstage/), [The Spotify Story](https://backstage.io/docs/overview/background/) and [CNCF: Backstage](https://www.cncf.io/projects/backstage/)
- [Backstage: Descriptor Format of Catalog Entities](https://backstage.io/docs/features/software-catalog/descriptor-format/) and [Writing Templates](https://backstage.io/docs/features/software-templates/writing-templates)
- [Istio: Security](https://istio.io/latest/docs/concepts/security/), [Istio ambient mode: Overview](https://istio.io/latest/docs/ambient/overview/) and [PeerAuthentication](https://istio.io/latest/docs/reference/config/security/peer_authentication/)
- [Linkerd: Automatic mTLS](https://linkerd.io/2-edge/features/automatic-mtls/)

_Last reviewed: 2026-12_
