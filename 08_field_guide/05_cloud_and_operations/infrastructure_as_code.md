# Infrastructure as code: Terraform and OpenTofu

> Describe servers, networks and databases in text files, and let a tool work out what to create, change or delete.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [Cloud computing](cloud_fundamentals.md), [CI/CD pipelines](ci_cd.md) | [CLD302](../../03_majors/cloud_engineering/year_3/CLD302_infrastructure_as_code_terraform_opentofu/README.md) |

## What it is and why it exists

You set up a server by clicking through a cloud console: a network, firewall rules, a database. It works. Three months later you need the same setup for testing. Which boxes did you tick? Why is that port open? Nobody knows.

**Infrastructure as code (IaC)** means writing the setup down as files that a tool can apply. The files live in Git, so changes are reviewed, history is kept, and the same code can build a second environment.

Most IaC tools are **declarative**. You state what should exist ("two servers of this size"), and the tool finds the steps. An **imperative** script states the steps ("create a server"), so running it twice may create two servers.

**Terraform**, made by HashiCorp, is the best known tool. In August 2023 HashiCorp changed its licence from the open source MPL to the Business Source License, which restricts some commercial uses. A community fork became **OpenTofu** under the Linux Foundation in September 2023, and it joined the CNCF in 2025. IBM completed its purchase of HashiCorp in February 2025. The two tools share the language and most habits, and they now add features separately. At the end of 2026 the current lines are Terraform 1.17 and OpenTofu 1.13.

## How it works

### Configuration

Both tools use **HCL**, a configuration language made of blocks. A **provider** is a plugin that talks to one platform's API, such as AWS, Azure or Kubernetes. A **resource** is one thing to manage.

```hcl
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
  backend "s3" {
    bucket       = "example-team-tfstate"
    key          = "shop/production.tfstate"
    region       = "ap-south-1"
    encrypt      = true
    use_lockfile = true      # one apply at a time
  }
}

variable "environment" {
  type = string
}

resource "aws_s3_bucket" "uploads" {
  bucket = "example-shop-uploads-${var.environment}"

  tags = {
    environment = var.environment
    managed_by  = "terraform"
  }
}

resource "aws_s3_bucket_public_access_block" "uploads" {
  bucket                  = aws_s3_bucket.uploads.id   # this reference creates the dependency
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
```

You do not write the order. The reference from the second resource to the first tells the tool which to create first. It builds a graph and runs independent parts in parallel.

### State, plan and apply

The tool keeps a **state** file: a record of which real object each block created, with its ID and attributes. Without it, the tool could not tell that `aws_s3_bucket.uploads` is *that* bucket, or notice that you removed a block and the object should go.

```mermaid
flowchart TD
    CFG["Configuration: what you want"] --> P["plan: compare"]
    ST["State: what the tool manages"] --> P
    REAL["Real infrastructure, read through provider APIs"] --> P
    P --> OUT["Plan: create, update, replace, destroy"]
    OUT --> REV{"A person or policy approves?"}
    REV -->|"No"| CFG
    REV -->|"Yes"| AP["apply: call the APIs"]
    AP --> REAL
    AP --> ST
```

The commands are `init` (download providers and set up the backend), `plan` (show what would change) and `apply` (do it). With OpenTofu, type `tofu` where you would type `terraform`.

For a team, state lives in a shared **backend** with **locking**, so two people cannot apply at once. For S3, `use_lockfile` is the current way, and the older DynamoDB table method is deprecated in Terraform.

### Secrets in state

State and saved plan files can contain passwords and keys **in plain text**. Marking a value `sensitive = true` hides it on screen only. So: never commit state to Git, restrict who can read the backend, and encrypt it. OpenTofu can encrypt state and plan files itself. Recent Terraform also offers **ephemeral** values and **write-only** arguments, which are passed to the provider without being stored.

### Modules and environments

A **module** is a folder of resources with inputs and outputs, like a function. A `network` module can be used by staging and production with different values. Give each environment its own state, so that a mistake in staging cannot touch production, and pin module and provider versions.

### Drift, review and policy

**Drift** is a difference between the real infrastructure and your code, usually from a manual change. A scheduled `plan -detailed-exitcode` detects it: exit code 0 means no changes and 2 means there are changes.

In a team, the pipeline runs `plan` on each pull request so reviewers see the effect, and applies after merge. **Policy as code** tools check the plan automatically, for example "no public buckets" or "every resource has an owner tag". The pipeline should log in with short-lived credentials (OIDC), not stored keys.

## Worked example

A tiny planner shows what `plan` does with configuration, state and reality. Some settings cannot be changed in place, so the resource must be destroyed and made again.

```python
REPLACE_IF_CHANGED = {("database", "zone")}      # cannot be edited in place

def order(config):
    """Dependencies first."""
    done = []
    def visit(name):
        if name not in done:
            for need in config[name].get("needs", []):
                visit(need)
            done.append(name)
    for name in sorted(config):
        visit(name)
    return done

def plan(config, state, real):
    changes = []
    for name in order(config):
        want = config[name]["settings"]
        if name not in state or name not in real:
            changes.append(("+", name, "create"))
            continue
        diff = {k: (real[name].get(k), v) for k, v in want.items() if real[name].get(k) != v}
        if diff:
            replace = any((name, k) in REPLACE_IF_CHANGED for k in diff)
            text = ", ".join(f"{k}: {old} -> {new}" for k, (old, new) in diff.items())
            changes.append(("-/+" if replace else "~", name, text))
    for name in state:
        if name not in config:
            changes.append(("-", name, "destroy"))
    return changes

def apply(config, state, real, changes):
    for symbol, name, _ in changes:
        if symbol == "-":
            del state[name], real[name]
        else:
            real[name] = dict(config[name]["settings"])
            state[name] = f"id-{name}"

def show(title, changes):
    print(title)
    for symbol, name, text in changes:
        print(f"  {symbol:>3} {name:9s} {text}")
    if not changes:
        print("  no changes")

config = {
    "server":   {"settings": {"size": "small", "count": 2}, "needs": ["network", "database"]},
    "database": {"settings": {"zone": "a", "storage_gb": 20}, "needs": ["network"]},
    "network":  {"settings": {"cidr": "10.0.0.0/16"}},
}
state, real = {}, {}

first = plan(config, state, real)
show("first plan", first)
apply(config, state, real, first)
show("second plan", plan(config, state, real))

real["server"]["size"] = "large"                  # someone changed it in the cloud console
show("plan after a manual change (drift)", plan(config, state, real))

config["database"]["settings"]["zone"] = "b"      # looks like a small edit
del config["server"]
show("plan after editing the code", plan(config, state, real))
```

Output:

```text
first plan
    + network   create
    + database  create
    + server    create
second plan
  no changes
plan after a manual change (drift)
    ~ server    size: large -> small
plan after editing the code
  -/+ database  zone: a -> b
    - server    destroy
```

Three lessons hide here. Running a plan twice with nothing changed gives no changes. The tool wants to undo a manual fix. And a one-character edit to the zone means **destroying the database**: `-/+` in a real plan deserves a full stop.

## Where it is used

- **Cloud platforms:** networks, clusters, databases, queues and access rules.
- **Repeatable environments:** a full test copy for one pull request, removed afterwards.
- **Other services with APIs:** DNS, monitoring dashboards, repository settings and user access, wherever a provider exists.
- **Recovery:** rebuilding infrastructure in another region. Data needs its own backups.

## Choices and trade-offs

| Tool | You write | Good when | Watch out for |
|---|---|---|---|
| Terraform | HCL | You want HashiCorp's commercial platform and support | The BSL licence terms |
| OpenTofu | HCL | You want open source licensing and state encryption | Features now differ from Terraform |
| Pulumi | TypeScript, Python, Go, C#, Java and more | Your team wants loops, tests and libraries in a normal language | Easy to write clever code that is hard to review |
| Cloud native (CloudFormation, Bicep) | YAML, JSON or Bicep | You use only one cloud | No use elsewhere |

IaC builds infrastructure. **Configuration management** tools such as Ansible set up what runs inside a machine. With containers, much of that moves into the image and into [GitOps](gitops.md). For a one-off experiment that you will delete today, the console is fine.

## Common mistakes

1. **State in Git or on one laptop.** It leaks secrets, gets lost or is applied twice.
2. **Approving a plan without reading it.** Search for `destroy` and `replace` first.
3. **One giant state.** Every plan is slow and every mistake can reach everything.
4. **Editing by hand and leaving it.** The next apply may reverse an emergency fix. Put the change in code.
5. **Editing the state file.** Use the built in ways to rename, import or remove objects, such as `moved` and `import` blocks.
6. **Renaming a resource block casually.** To the tool it is a removal and a new creation, unless you record the move.

## What strong engineers know

- **The plan is the review.** Code that looks harmless can replace a database. Attach the plan to the pull request and apply exactly that saved plan.
- **Split state by blast radius and rate of change.** A network changes rarely and breaks everything. An app's queue changes often and breaks little. Keeping them apart makes daily work fast and safe.
- **`prevent_destroy` has a gap.** It rejects plans that would destroy an object, but not if you delete the whole block that contains it. Turn on the cloud provider's own deletion protection and backups for data.
- **Ownership must be single.** If an autoscaler changes the instance count, tell the tool to ignore that attribute. Two owners of one value cause endless diffs.
- **Do not abstract too early.** A module with forty inputs is harder to understand than the resources it wraps. Extract one after you have written the same thing two or three times.

## Practice

1. **Extend the planner (1 hour).** Make `apply` run changes in dependency order and destroy in the reverse order, printing each step. *Done when* removing all resources destroys the server before the network.
2. **First real configuration (2 hours).** Using a free provider such as `local` or `random`, write two resources with a dependency, then `plan`, `apply`, edit a file by hand and `plan` again. *Done when* you can explain each symbol in the output.
3. **Module and pipeline (half a day).** Turn your configuration into a module used by two environments with separate state, and run `plan` in CI on pull requests. *Done when* a reviewer can see the planned changes without running anything.

## Check yourself

<details><summary>1. Why does the tool need state if it can ask the cloud what exists?</summary>

The cloud does not know which of your code blocks created which object. State maps them, so the tool can update the right one and notice that a block was removed.
</details>

<details><summary>2. Does <code>sensitive = true</code> keep a password out of the state file?</summary>

No. It hides it from screen output. The value is still stored in state, unless you use an ephemeral or write-only mechanism, so protect and encrypt state.
</details>

<details><summary>3. What does <code>-/+</code> in a plan mean, and why care?</summary>

The object will be destroyed and created again. Anything stored in it, or anything depending on its ID or address, may be lost or break.
</details>

<details><summary>4. Someone fixed an outage by changing a setting in the console. What now?</summary>

Write the same change into the code, then run a plan and check that it shows no difference. Otherwise the next apply undoes the fix.
</details>

<details><summary>5. Why give staging and production separate state?</summary>

A plan or mistake in one cannot change the other, access can differ and each run is smaller and faster.
</details>

## Watch and read

- [Terraform: state](https://developer.hashicorp.com/terraform/language/state). Why state exists.
- [Terraform: manage sensitive data](https://developer.hashicorp.com/terraform/language/manage-sensitive-data). What ends up in state and how to keep secrets out.
- [OpenTofu: state and plan encryption](https://opentofu.org/docs/language/state/encryption/). Including what encryption does not protect against.
- [Pulumi concepts](https://www.pulumi.com/docs/iac/concepts/). The same ideas in general purpose languages.

## Sources

Checked December 2026.

- [OpenTofu: announcing the fork of Terraform](https://opentofu.org/blog/opentofu-announces-fork-of-terraform/) (licence change and fork)
- [TechTarget: Linux Foundation hosts the Terraform fork](https://techtarget.com/searchitoperations/news/366552676/Linux-Foundation-ups-ante-on-HashiCorp-hosts-Terraform-fork)
- [The New Stack: OpenTofu joins CNCF](https://thenewstack.io/opentofu-joins-cncf-new-home-for-open-source-iac-project/)
- [Spacelift: the Terraform licence change](https://spacelift.io/blog/terraform-license-change) (IBM acquisition date)
- [Terraform releases](https://github.com/hashicorp/terraform/releases) and [OpenTofu releases](https://github.com/opentofu/opentofu/releases)
- [Terraform: S3 backend](https://developer.hashicorp.com/terraform/language/backend/s3) (`use_lockfile`, DynamoDB deprecation)
- [Terraform: plan command](https://developer.hashicorp.com/terraform/cli/commands/plan) (exit codes, saved plans)
- [Terraform: lifecycle](https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle) (`prevent_destroy`, `ignore_changes`)

_Last reviewed: 2026-12_
