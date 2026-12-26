# Cloud cost engineering

> Knowing what your system costs, why, and what each useful thing it does is worth.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 25 minutes | [Cloud computing](cloud_fundamentals.md), [Cloud networking](cloud_networking.md) | [CLD403](../../03_majors/cloud_engineering/year_4/CLD403_finops_and_cloud_cost_engineering/README.md) |

## What it is and why it exists

Your team's cloud bill was 40,000 last month and 70,000 this month. Is that bad? You cannot say. If orders tripled, the system became cheaper per order. If orders stayed flat, something is wrong, and you need to know what.

In a data centre, buying is slow and approved in advance. In the cloud, any engineer can create a costly resource with one command, and the bill arrives later. So cost has become an engineering property, like speed or reliability.

**FinOps** is the name for managing it. The FinOps Foundation defines it as an operational framework and cultural practice that maximizes the business value of technology, with engineering, finance and business teams sharing accountability. The goal is value, not the smallest bill.

## How it works

### The loop

The FinOps framework describes three phases that you repeat.

```mermaid
flowchart LR
    I["Inform: see what you spend and who spends it"] --> O["Optimize: choose changes that are worth it"]
    O --> P["Operate: make them part of daily work"]
    P --> I
```

The framework also groups its work into four domains: understand usage and cost, quantify business value, optimize usage and cost, and manage the practice. Its principles include that everyone takes ownership for their own usage, and that the data must be timely and accurate.

### Allocation: who spent it

You cannot improve a bill that nobody owns. **Allocation** splits it by team, product and environment, using:

- separate accounts, subscriptions or projects (the strongest boundary)
- **tags** (or labels), such as `team=checkout`
- rules for shared costs, such as a cluster, a support plan or data transfer

In AWS, a tag must be activated as a cost allocation tag before it shows in billing reports, and tags can take up to 24 hours to appear. For Kubernetes, tools such as OpenCost estimate the cost of each namespace from what its pods request and use.

**Showback** shows each team its cost. **Chargeback** actually bills their budget. Start with showback.

The **FOCUS** specification gives billing data from different vendors the same columns and meanings, which makes reports across clouds easier.

### Unit cost

**Unit economics** ties cost to something the business does: cost per order, per active user, per 1,000 API calls, per gigabyte processed. A rising total with a falling unit cost is usually healthy growth. A flat total with a rising unit cost is a warning.

### Reduce usage

Start with the changes that are easy to make and safe to undo.

| Action | Example | Risk |
|---|---|---|
| Delete waste | Unattached disks, forgotten test machines, old snapshots | Deleting something that was needed |
| Turn off when idle | Development environments at night and on weekends | Someone works late |
| **Right-size** | A server at 5% CPU gets a smaller type | Memory or peaks you did not measure |
| **Autoscale** | Add servers with traffic, remove them after | Slow scale-up, unstable rules |
| Move data down | Old files to colder, cheaper storage classes | Retrieval fees and delay |
| Move data less | Keep chatty services in one zone, use a CDN and private endpoints | Less resilience if overdone |
| Fix the design | A missing index, a cache, fewer log lines | Engineering time |

Tools such as AWS Compute Optimizer suggest sizes from measured use. Check memory as well as CPU, and look at peaks, not only averages. See [Cloud networking](cloud_networking.md) for data transfer charges.

### Pay a lower rate

The same machine can be bought in three ways.

- **On demand:** pay as you go, no promise, highest rate.
- **Commitment:** promise a level of use for a period and get a discount. AWS Savings Plans are a promise to use a set amount of compute, measured per hour, for one or three years. You pay for it whether you use it or not.
- **Spot:** spare capacity at a large discount that the provider can take back at short notice.

| Spot service | Notice before it is taken back |
|---|---|
| AWS Spot Instances | Two minutes |
| Azure Spot Virtual Machines | 30 seconds |
| Google Cloud Spot VMs | A short shutdown period. You can ask for a 120 second notice when creating the VM; the default adds no extra delay |

Spot suits work that can be stopped and resumed: batch jobs, test runners, training with **checkpoints** (saved progress). It does not suit your only database.

```mermaid
flowchart TD
    W["A workload"] --> A{"Can it be interrupted and resumed?"}
    A -->|"yes"| S["Spot, with checkpoints and a fallback"]
    A -->|"no"| B{"Runs most hours of the year?"}
    B -->|"yes"| C["Commit for the steady base"]
    B -->|"no"| D["On demand, or serverless"]
```

### Guard rails

Set **budgets** with alerts on both actual and forecast spend, and **anomaly detection** for sudden jumps. Billing data arrives with a delay: AWS says Budgets information is updated up to three times a day. For runaway resources, also use quotas, maximum replica counts and spending limits where the service offers them.

## Worked example

**A cost per order from a bill.** All prices and volumes on this page are examples.

```python
# Example bill lines: (service, team tag or None, cost). Not real prices.
bill = [("vm", "checkout", 4200), ("database", "checkout", 2600), ("vm", "search", 3100),
        ("storage", "search", 700), ("data transfer", None, 900), ("vm", None, 1500)]
orders = {"checkout": 340_000}
searches = {"search": 2_600_000}

total = sum(cost for _, _, cost in bill)
by_team = {}
for _, team, cost in bill:
    by_team[team or "untagged"] = by_team.get(team or "untagged", 0) + cost

for team, cost in sorted(by_team.items(), key=lambda x: -x[1]):
    print(f"{team:<10}{cost:>7,}  {cost / total:>4.0%}")

tagged = total - by_team["untagged"]
for team, volume, unit in [("checkout", orders["checkout"], "orders"),
                           ("search", searches["search"], "searches")]:
    direct = by_team[team]
    share = by_team["untagged"] * direct / tagged          # split the unknown part fairly
    print(f"{team}: {direct / volume * 1000:.2f} direct, "
          f"{(direct + share) / volume * 1000:.2f} with shared cost, per 1,000 {unit}")
```

Output:

```text
checkout    6,800   52%
search      3,800   29%
untagged    2,400   18%
checkout: 20.00 direct, 24.53 with shared cost, per 1,000 orders
search: 1.46 direct, 1.79 with shared cost, per 1,000 searches
```

Nearly a fifth of the bill has no owner. Adding it raises each team's unit cost by more than a fifth, so agree the splitting rule and write it down.

**How much should you commit to?** A week of demand, hour by hour.

```python
ON_DEMAND, COMMITTED = 0.10, 0.062          # example price per server per hour
HOURS = 24 * 7

# servers needed in each hour of an example week: busy weekdays, quiet nights and weekend
demand = [(20 if 9 <= h < 21 else 8) if day < 5 else 6
          for day in range(7) for h in range(24)]

def week_cost(committed):
    """Committed servers are paid for every hour, used or not."""
    return sum(committed * COMMITTED + max(0, need - committed) * ON_DEMAND
               for need in demand)

print(f"break-even: a commitment pays off if used more than {COMMITTED / ON_DEMAND:.0%} of the hours")
for level in [0, 6, 8, 12, 20]:
    used = sum(min(level, need) for need in demand)
    use = f"{used / (level * HOURS):.0%}" if level else "-"
    print(f"commit {level:>2}: week costs {week_cost(level):7.2f}   commitment used {use:>4}")
best = min(range(0, max(demand) + 1), key=week_cost)
print("cheapest commitment:", best)
for n in [7, 8, 9]:
    print(f"server number {n} is busy {sum(d >= n for d in demand) / HOURS:.0%} of hours")
```

Output:

```text
break-even: a commitment pays off if used more than 62% of the hours
commit  0: week costs  196.80   commitment used    -
commit  6: week costs  158.50   commitment used 100%
commit  8: week costs  155.33   commitment used  93%
commit 12: week costs  172.99   commitment used  74%
commit 20: week costs  208.32   commitment used  59%
cheapest commitment: 8
server number 7 is busy 71% of hours
server number 8 is busy 71% of hours
server number 9 is busy 36% of hours
```

Think one server at a time. The eighth is busy 71% of the week, above the 62% line, so commit to it. The ninth is busy 36%, so buy it on demand. Committing to the peak of 20 costs more than committing to nothing.

Note also that 100% use of the commitment at 6 servers is not the cheapest. A little unused commitment can be right.

**GPU work: idle time is the price.** For a self-hosted model, what matters is cost per useful result.

```python
GPU_PER_HOUR = 3.00            # example rental price
PEAK_TOKENS_PER_SECOND = 2000  # example throughput when fully loaded

def per_million(utilisation):
    tokens_per_hour = PEAK_TOKENS_PER_SECOND * utilisation * 3600
    return GPU_PER_HOUR / tokens_per_hour * 1_000_000

for u in [0.05, 0.20, 0.50, 0.90]:
    print(f"GPU {u:>4.0%} busy: {per_million(u):6.2f} per million tokens")
```

Output:

```text
GPU   5% busy:   8.33 per million tokens
GPU  20% busy:   2.08 per million tokens
GPU  50% busy:   0.83 per million tokens
GPU  90% busy:   0.46 per million tokens
```

The same hardware differs eighteen-fold in unit cost. Batching requests, sharing GPUs and releasing idle ones matter more than a small price discount. Compare the result with a hosted API's price per token before you decide to run your own.

## Where it is used

- **Startups**, where the bill is a large share of spending and shortens the runway.
- **Large companies**, splitting one bill across hundreds of teams.
- **Software as a service**, to know the cost of serving each customer and whether a plan is priced sensibly.
- **AI products**, where each request can cost real money.
- **Student projects**, where one forgotten machine can use up all the free credit.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Longer commitment | Bigger discount | Locked in if your design or traffic changes |
| Spot capacity | Large savings | Interruptions you must engineer for |
| Aggressive right-sizing | Lower bill | Less headroom for spikes and failover |
| Managed service | Less engineering time | Sometimes a higher rate at large scale |
| Central FinOps team | Consistent rates and reports | Engineers may think cost is someone else's job |

Include people's time. Spending a week to save an amount that equals one hour of salary each month is a poor trade.

## Common mistakes

1. **Buying commitments before cleaning up.** You lock in the waste. Delete and right-size first, then commit to what remains.
2. **Judging by average CPU.** A machine at 10% average may be at 95% every morning, or short of memory.
3. **No owner for tags.** Tags drift. Enforce them when resources are created, through [infrastructure as code](infrastructure_as_code.md) and policy.
4. **Saving money by removing resilience silently.** Dropping the standby database is a business decision. Make it openly, with the [recovery targets](resilience_and_chaos.md) in front of everyone.
5. **Forgetting logs and data transfer.** Teams watch servers while debug logs and cross-zone traffic grow.
6. **A monthly report nobody acts on.** Each finding needs an owner, a date and a saving estimate.

## What strong engineers know

- **The biggest savings are in design.** Fetching less data, caching, a better index or a different storage choice can beat any discount. Discounts lower the price of waste, they do not remove it.
- **Commit to the floor, not the average.** Look at the demand hour by hour. The steady base is safe to commit, and the rest can stay flexible. Buy in small steps so that not everything expires or locks in at once.
- **Headroom is not waste.** Spare capacity is what absorbs a zone failure or a sale. Write down how much you need and why, then remove only what is above it.
- **Unit cost needs a fair denominator.** "Cost per request" falls when a bug sends more requests. Choose a unit the business would pay for, such as an order or a finished job.
- **Fast feedback changes behaviour.** An engineer who sees a cost estimate in the pull request, or a team graph the next day, fixes things. A report six weeks later does not.

## Practice

1. **Add growth (30 min).** Make demand grow 3% each week for a year and recompute the best commitment each quarter. *Done when* you can explain why committing early for the future peak loses money.
2. **Audit your own account (1 hour).** On a free tier or a personal account, list every resource and its monthly cost. *Done when* each one has an owner tag and a reason to exist, and a budget alert is set.
3. **Model a feature (2 hours).** For an app that stores photos, estimate storage, transfer and compute per 1,000 users, with your assumptions in a table. *Done when* you can name the largest cost and one design change that would cut it.

## Check yourself

<details><summary>1. The bill rose 30% and orders rose 50%. Good or bad?</summary>

Cost per order fell by about 13% (1.3 ÷ 1.5 ≈ 0.87), which is good on this measure. Still check that no line grew for another reason.
</details>

<details><summary>2. A commitment price is 70% of the on-demand price. When does it pay off?</summary>

When the committed capacity is used more than 70% of the time.
</details>

<details><summary>3. Why right-size before buying a commitment?</summary>

A commitment is based on current use. If current use includes oversized machines, you promise to keep paying for that excess.
</details>

<details><summary>4. Which of these fits spot capacity: a nightly video conversion queue, or a payment database?</summary>

The video queue. A job can be retried when a machine is taken away. A database that disappears takes the service with it.
</details>

<details><summary>5. A GPU costs the same per hour whether busy or idle. How does that change your design?</summary>

Keep it busy: batch requests, put several small workloads on it, scale down when there is no work, or use a pay-per-token service if traffic is too low.
</details>

## Watch and read

- [What is FinOps?](https://www.finops.org/introduction/what-is-finops/). The Foundation's own introduction.
- [FinOps Framework](https://www.finops.org/framework/). Principles, phases, domains and capabilities.
- [Capability: Unit Economics](https://www.finops.org/framework/capabilities/unit-economics/). How to choose and build unit measures.
- [FOCUS specification](https://focus.finops.org/). A common shape for billing data.

## Sources

Checked December 2026.

- [FinOps Foundation: What is FinOps?](https://www.finops.org/introduction/what-is-finops/)
- [FinOps Framework Overview](https://www.finops.org/framework/), [FinOps Phases](https://www.finops.org/framework/phases/) and [Capability: Unit Economics](https://www.finops.org/framework/capabilities/unit-economics/)
- [FOCUS: FinOps Open Cost & Usage Specification](https://focus.finops.org/)
- [AWS: Organizing and tracking costs using AWS cost allocation tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) and [Activating user-defined cost allocation tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/activating-tags.html)
- [OpenCost: Overview](https://opencost.io/docs/) and [OpenCost Specification](https://opencost.io/docs/specification/)
- [AWS: What is AWS Compute Optimizer?](https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html)
- [AWS: What are Savings Plans?](https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html)
- [AWS: Spot Instance interruption notices](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-instance-termination-notices.html)
- [Microsoft: Azure Spot Virtual Machines](https://learn.microsoft.com/en-us/azure/virtual-machines/spot-vms)
- [Google Cloud: Spot VMs](https://docs.cloud.google.com/compute/docs/instances/spot)
- [AWS: Managing your costs with AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)

_Last reviewed: 2026-12_
