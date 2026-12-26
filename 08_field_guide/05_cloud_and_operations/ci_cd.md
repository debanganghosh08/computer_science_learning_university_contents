# CI/CD pipelines

> Automation that takes every change from a commit to running software, testing it on the way and making it easy to undo.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Docker and containers](docker_and_containers.md) | [OPS301](../../03_majors/devops_sre_platform_engineering/year_3/OPS301_ci_cd_engineering/README.md), [QAE304](../../03_majors/software_quality_test_engineering/year_3/QAE304_testing_in_ci_cd_and_test_infrastructure/README.md) |

## What it is and why it exists

Four developers work for three weeks on separate branches. On Friday they merge. Nothing builds, nobody knows which change broke it, and the release slips. Then someone deploys by typing commands from memory and forgets one.

CI/CD replaces that with small steps that a machine repeats the same way every time.

- **Continuous integration (CI):** everyone merges small changes into the shared branch often, and each change is built and tested automatically.
- **Continuous delivery:** every change that passes is ready to release. A person may still press the button.
- **Continuous deployment:** there is no button. Every change that passes goes to production.
- **Pipeline:** the ordered set of jobs that does this work.

A 2009 talk by John Allspaw and Paul Hammond described ten or more deploys a day at the photo site Flickr. The argument still holds: most outages follow a change, and the answer is not to change less but to make each change small, visible and easy to reverse.

## How it works

### Work on the trunk

**Trunk** is the main branch. In **trunk-based development**, people use short-lived branches and merge into trunk at least once a day. The DORA research programme recommends three or fewer active branches and no code freezes. Small merges mean small conflicts and a short list of suspects when something breaks.

### The pipeline

```mermaid
flowchart LR
    C["Commit or pull request"] --> F["Fast checks: lint, unit tests"]
    F --> B["Build once: versioned artefact"]
    B --> T["Integration tests and security scans"]
    T --> S["Deploy to staging, smoke test"]
    S --> P["Release to production gradually"]
    P --> W{"Error rate and latency healthy?"}
    W -->|"Yes"| A["Send more traffic"]
    W -->|"No"| R["Roll back to the previous artefact"]
```

Three rules shape a good pipeline.

**Fail fast.** Put the quickest checks first. A developer should learn about a typo in two minutes, not after a long integration run.

**Build once.** Produce one **artefact** (a container image, package or binary), give it an immutable identity, and move that same artefact through every environment. An image digest such as `sha256:...` names exact content. A tag such as `latest` can be moved. If you rebuild for production, you release something you never tested. Differences between environments belong in configuration.

**Cache carefully.** Downloading dependencies on every run wastes time, so pipelines cache them under a key made from the lock file. When the lock file changes, the key changes. Never cache secrets, and do not let untrusted pull requests write caches that release jobs read.

### Releasing safely

| Strategy | How it works | Roll back by | Cost |
|---|---|---|---|
| **Rolling** | Replace instances a few at a time | Rolling the old version out again | Two versions run together |
| **Blue-green** | Run the new version beside the old, then switch all traffic | Switching back | Double capacity for a while |
| **Canary** | Send a small share of traffic first, watch, then increase | Sending traffic back to the old version | Needs traffic splitting and good metrics |
| **Feature flag** | Ship the code switched off, turn it on per user group | Turning the flag off | Flags pile up and must be removed |

A feature flag separates **deploy** (the code is on the servers) from **release** (users see it).

**Databases do not roll back like code.** Use **expand and contract**: first add the new column or table so both versions work, then move the data and the code, and remove the old column only when nothing reads it.

### The DORA metrics

DORA describes five measures of delivery performance:

| Metric | Question |
|---|---|
| Change lead time | How long from commit to production? |
| Deployment frequency | How often do you deploy? |
| Failed deployment recovery time | How long to recover from a bad deploy? |
| Change fail rate | What share of deploys need immediate fixing? |
| Deployment rework rate | What share of deploys are unplanned, caused by an incident? |

The first three are about speed, the last two about instability. Use them to watch your own trend, not to rank people.

### A GitHub Actions example with least privilege

**Least privilege** means each job gets only the rights it needs. This workflow tests every pull request with a read-only token. Only pushes to `main` can publish an image, and only the deploy job can ask for a cloud identity.

```yaml
name: ci
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read                      # default for every job
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.13"
          cache: pip
      - run: pip install -r requirements.txt
      - run: python -m unittest

  image:
    if: github.event_name == 'push'
    needs: test
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write
    outputs:
      digest: ${{ steps.build.outputs.digest }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
      - uses: docker/login-action@8aa5831fb8d48d8f76594c7ddde61ae58019f550 # v4.8.0
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
      - id: build
        uses: docker/build-push-action@c3c9e263c25d99ce0380d002d59b67737d91b0dc # v7.4.0
        with:
          context: .
          push: true
          tags: ghcr.io/${{ github.repository }}:${{ github.sha }}

  deploy:
    needs: image
    runs-on: ubuntu-latest
    environment: production           # can require a reviewer's approval
    concurrency: production           # never two deploys at once
    permissions:
      contents: read
      id-token: write                 # short-lived cloud login through OIDC
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
      - run: ./scripts/deploy.sh "$IMAGE"
        env:
          IMAGE: ghcr.io/${{ github.repository }}@${{ needs.image.outputs.digest }}
```

Container registries need lowercase names, so a repository with capital letters needs its name lowercased first. The deploy script would use **OpenID Connect (OIDC)**, where the cloud trusts a short-lived token for this workflow, so no long-lived cloud key is stored.

The long codes after `@` are commit hashes. A version tag can be pointed at different code later, while a full commit hash cannot. In March 2025 attackers moved the tags of a widely used action, `tj-actions/changed-files`, to malicious code that exposed secrets in build logs (CVE-2025-30066).

## Worked example

**1. A pipeline is a graph.** Jobs that do not depend on each other run at the same time. The second part shows how a cache key follows the lock file.

```python
import hashlib

jobs = {                      # job: the jobs it needs
    "lint": [], "unit": [], "build": ["lint", "unit"],
    "integration": ["build"], "scan": ["build"],
    "staging": ["integration", "scan"], "production": ["staging"],
}
done, wave = set(), 1
while len(done) < len(jobs):
    ready = [j for j, needs in jobs.items() if j not in done and set(needs) <= done]
    print(f"wave {wave}: {', '.join(ready)}")
    done |= set(ready)
    wave += 1

def cache_key(files):
    text = "".join(f"{name}\n{body}\n" for name, body in sorted(files.items()))
    return "deps-" + hashlib.sha256(text.encode()).hexdigest()[:12]

print("same lock file:   ", cache_key({"requirements.lock": "flask==3.1.0"}))
print("again:            ", cache_key({"requirements.lock": "flask==3.1.0"}))
print("one version bumped:", cache_key({"requirements.lock": "flask==3.1.1"}))
```

Output:

```text
wave 1: lint, unit
wave 2: build
wave 3: integration, scan
wave 4: staging
wave 5: production
same lock file:    deps-9efa8fdb5aac
again:             deps-9efa8fdb5aac
one version bumped: deps-cf164e0cff2c
```

**2. A canary with an automatic decision.** The old version fails 1% of requests. The rule is to roll back if the new one fails more than twice as often.

```python
import random

def canary(new_error_rate, seed, steps=(1, 5, 25, 50, 100), requests=20_000, old_error_rate=0.010):
    rng = random.Random(seed)
    for percent in steps:
        n_new = requests * percent // 100
        errors = sum(rng.random() < new_error_rate for _ in range(n_new))
        ratio = errors / n_new
        verdict = "roll back" if ratio > 2 * old_error_rate else "continue"
        print(f"  {percent:>3}% of traffic: {errors:>4} errors in {n_new:>5} requests ({ratio:.1%}) -> {verdict}")
        if verdict == "roll back":
            return
    print("  promoted")

print("healthy release (true error rate 1.0%)")
canary(0.010, seed=1)
print("broken release (true error rate 6.0%)")
canary(0.060, seed=1)
```

Output:

```text
healthy release (true error rate 1.0%)
    1% of traffic:    3 errors in   200 requests (1.5%) -> continue
    5% of traffic:   10 errors in  1000 requests (1.0%) -> continue
   25% of traffic:   59 errors in  5000 requests (1.2%) -> continue
   50% of traffic:  107 errors in 10000 requests (1.1%) -> continue
  100% of traffic:  218 errors in 20000 requests (1.1%) -> continue
  promoted
broken release (true error rate 6.0%)
    1% of traffic:   20 errors in   200 requests (10.0%) -> roll back
```

The broken release reached 1% of users and no more. Notice the noise in the first healthy step: 1.5% from a version whose true rate is 1.0%. Small samples mislead, so give each step enough requests, or enough time, before judging it.

## Where it is used

- **Web services** that deploy many times a day.
- **Mobile apps**, where the pipeline builds and signs releases, and feature flags matter more because users update when they choose.
- **Very large code bases.** A talk on Google's single repository (below) describes thousands of engineers working from one trunk with heavy automated testing.
- **Open source.** Every pull request from a stranger is tested without access to secrets.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Hosted runners | Nothing to maintain, clean machine each time | Per-minute cost, limited hardware |
| Self-hosted runners | Special hardware, private network access | You patch and isolate them. Risky for public repositories |
| Manual approval before production | A human check, audit trail | Changes queue up and batches grow |
| Automatic deployment | Small changes, fast feedback | Demands strong tests and monitoring |
| All tests on every change | High confidence | Slow pipelines |
| Only affected tests | Speed | Needs an accurate dependency graph |

**Do not build a large pipeline for a small project.** One workflow that runs tests and one that deploys on merge is a good start. Add stages when a real failure shows the need.

## Common mistakes

1. **Rebuilding per environment.** Staging passes, production differs.
2. **Secrets in the repository or in logs.** Use the platform's secret store or OIDC. If a secret was committed, rotate it, because deleting the line does not remove it from history.
3. **Untrusted text inside a shell command.** A pull request title pasted into `run:` with `${{ }}` can be executed by the shell. Pass it through an environment variable and quote it.
4. **Privileged triggers on outside code.** Do not check out and run code from a pull request inside a `pull_request_target` workflow, which has elevated access.
5. **Living with flaky tests.** Once people rerun until green, a red build means nothing. Quarantine the test and fix it.
6. **A rollback never tried.** Practise it on an ordinary day.

## What strong engineers know

- **The pipeline is production.** It holds the keys to everything it deploys. Review workflow changes, pin dependencies and keep build and deploy permissions separate.
- **Batch size drives the other numbers.** Smaller changes are quicker to review, safer to deploy and easier to diagnose. Speed and stability tend to improve together when batches shrink.
- **Roll back first, then investigate.** If undoing a release is one command and safe, nobody has to debug in a panic. Designing for that (compatible schemas, versioned APIs) happens long before the incident.
- **Old and new always run together.** During any gradual release, both versions read the same database and queues. Every change to a message or table must survive that overlap.
- **Keep the pipeline fast on purpose.** A slow pipeline makes people batch changes and skip checks. Measure its duration like any other performance problem and give someone the job of protecting it.

## Practice

1. **First pipeline (1 hour).** Take a small project of yours with tests and add a workflow with `permissions: contents: read` that runs them on each pull request. *Done when* a deliberately broken test blocks the merge.
2. **Better canary (1 hour).** In the second sample, change the rule to compare against the old version's measured errors rather than a fixed rate. *Done when* a release with a 1.5% error rate is judged after enough samples, and you can say how many that took.
3. **Zero-downtime schema change (half a day).** In SQLite, rename a column using expand and contract, with an "old" and a "new" script both working during the change. *Done when* neither script fails at any step.

## Check yourself

<details><summary>1. What is the difference between continuous delivery and continuous deployment?</summary>

In delivery, every passing change can be released and a person decides when. In deployment, it goes to production automatically.
</details>

<details><summary>2. Why deploy by image digest instead of the <code>latest</code> tag?</summary>

A digest names exact content. A tag can point to a different image tomorrow, so you would not know what is running or be able to reproduce it.
</details>

<details><summary>3. A new release needs a renamed database column. Why not rename it in the same deploy?</summary>

Old and new code run at the same time during rollout and after a rollback. The old code would fail. Add the new column, migrate, then remove the old one later.
</details>

<details><summary>4. Your deploy job stores a cloud access key as a secret. What is better?</summary>

OIDC federation. The job gets a short-lived token limited to this repository, branch or environment, so there is no long-lived key to leak or rotate.
</details>

<details><summary>5. A team deploys monthly and wants fewer failures. Should it deploy less?</summary>

Usually the opposite. Monthly releases bundle many changes, which raises risk and makes faults hard to find. Deploy smaller pieces more often, with tests, flags and a quick rollback.
</details>

## Watch and read

- [10+ deploys per day: dev and ops cooperation at Flickr](https://www.youtube.com/watch?v=LdOe18KhtT4), John Allspaw and Paul Hammond, Velocity 2009. The talk that shaped much of modern delivery.
- [Why Google stores billions of lines of code in a single repository](https://www.youtube.com/watch?v=W71BTkUbdqE), Rachel Potvin, @Scale. Trunk-based work at very large size, with its costs.
- [DORA: trunk-based development](https://dora.dev/capabilities/trunk-based-development/). Short and practical.
- [GitHub Docs: secure use of GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use). Read before your workflow touches anything important.

## Sources

Checked December 2026.

- [DORA: software delivery metrics](https://dora.dev/guides/dora-metrics/)
- [DORA: trunk-based development](https://dora.dev/capabilities/trunk-based-development/)
- [GitHub Docs: secure use reference](https://docs.github.com/en/actions/reference/security/secure-use) (token permissions, pinning, script injection, OIDC)
- [GitHub Docs: dependency caching](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching)
- [CISA: supply chain compromise of tj-actions/changed-files](https://cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-github-action-cve-2025-30066)
- Action versions in the example: releases of [actions/checkout](https://github.com/actions/checkout/releases), [actions/setup-python](https://github.com/actions/setup-python/releases), [docker/login-action](https://github.com/docker/login-action/releases) and [docker/build-push-action](https://github.com/docker/build-push-action/releases)

_Last reviewed: 2026-12_
