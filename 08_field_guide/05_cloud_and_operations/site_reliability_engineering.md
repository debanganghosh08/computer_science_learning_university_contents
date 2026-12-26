# Site reliability engineering

> Running services with engineering methods: decide how reliable is reliable enough, measure it, and spend the gap on purpose.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 25 minutes | [Prometheus and metrics](prometheus.md), [Observability](observability.md) | [OPS304](../../03_majors/devops_sre_platform_engineering/year_3/OPS304_site_reliability_engineering_slos_error_budgets/README.md) |

## What it is and why it exists

One team wants to ship features every day. Another is woken up when those features break, so it wants to ship less. Both are reasonable, and arguing does not settle it. **Site reliability engineering (SRE)** settles it with a number that both sides agree on.

SRE began at Google, which described it in detail in a 2016 book. The idea is to treat operations as a software problem: measure reliability, automate repeated work, and limit how much of it people do by hand.

Start from the uncomfortable fact: **100% is the wrong target.** Your users reach you through phones, Wi-Fi and networks that fail more often than a good service does. Each extra "nine" (99.9% to 99.99%) costs far more than the last, and users may not notice it.

Three terms sound alike:

| Term | Meaning | Example |
|---|---|---|
| **SLI**, service level indicator | A measurement of how well you are doing | Share of checkout requests that succeed in under 500 ms |
| **SLO**, service level objective | The target for that measurement over a period | 99.9% over 30 days |
| **SLA**, service level agreement | A contract with a penalty if you miss | Refund 10% of the bill below 99.5% |

An SLO is an internal goal. Keep it stricter than any SLA, so that you react before you owe money.

## How it works

### Choose indicators users would recognise

A good SLI is usually a ratio: **good events divided by valid events**. Common ones are availability (did it succeed), latency (was it fast enough) and correctness or freshness (was the answer right and current). Measure as close to the user as you can. A server can report success while the load balancer in front of it returns errors.

### The error budget

If the SLO is 99.9%, then 0.1% of requests are allowed to fail. That allowance is the **error budget**.

```python
minutes = 30 * 24 * 60
for slo in (99.0, 99.9, 99.95, 99.99):
    bad = (100 - slo) / 100
    print(f"SLO {slo:>5}%  budget in 30 days: {minutes * bad:6.1f} minutes of full outage, "
          f"or {10_000_000 * bad:7,.0f} failed requests in 10 million")
```

Output:

```text
SLO  99.0%  budget in 30 days:  432.0 minutes of full outage, or 100,000 failed requests in 10 million
SLO  99.9%  budget in 30 days:   43.2 minutes of full outage, or  10,000 failed requests in 10 million
SLO 99.95%  budget in 30 days:   21.6 minutes of full outage, or   5,000 failed requests in 10 million
SLO 99.99%  budget in 30 days:    4.3 minutes of full outage, or   1,000 failed requests in 10 million
```

At 99.99% there are 4.3 minutes a month. A person cannot wake up, log in and fix something in that time, so recovery must be automatic.

The budget turns into decisions through an **error budget policy**, agreed in advance by product and engineering:

```mermaid
flowchart TD
    S["Agree an SLI and an SLO"] --> M["Measure over a rolling 30 days"]
    M --> Q{"Is error budget left?"}
    Q -->|"Yes"| F["Ship features, run experiments"]
    Q -->|"No, or burning fast"| R["Pause risky releases, fix reliability first"]
    F --> M
    R --> M
    M --> V["Review the SLO every few months"]
    V --> S
```

### Alert on burn rate

Alerting on "error rate above 0.1% for 5 minutes" pages people for tiny blips. Alerting on "the month's budget is gone" is far too late. **Burn rate** is how fast you are using the budget compared with an even spend. A burn rate of 1 uses exactly the whole budget in 30 days. A burn rate of 14.4 uses 2% of it in one hour.

Google's SRE Workbook suggests these starting values for a 99.9% SLO:

| Response | Long window | Short window | Burn rate | Budget used when it fires |
|---|---|---|---|---|
| Page | 1 hour | 5 minutes | 14.4 | 2% |
| Page | 6 hours | 30 minutes | 6 | 5% |
| Ticket | 3 days | 6 hours | 1 | 10% |

Both windows must be over the limit. The long one proves the problem is big enough to matter. The short one proves it is still happening, so the alert stops soon after the fix.

```promql
# Page: burning at 14.4 times the budget, over both 1 hour and 5 minutes
job:request_errors:ratio_rate1h{job="checkout"} > (14.4 * 0.001)
and
job:request_errors:ratio_rate5m{job="checkout"} > (14.4 * 0.001)
```

The two names on the left are recording rules that compute errors divided by requests over each window.

### Incidents

An **incident** is a problem serious enough to need an organised response. The order of work is: notice, limit the damage, restore service, then find the causes. Rolling back a release usually beats debugging it while users wait.

```mermaid
flowchart LR
    A["Alert or report"] --> T["On-call engineer checks: how bad, who is affected"]
    T --> D["Declare an incident"]
    D --> IC["Incident commander: coordinates and decides"]
    IC --> OPS["Operations lead: the only one changing the system"]
    IC --> COM["Communications lead: updates users and teams"]
    OPS --> MIT["Mitigate: roll back, fail over, shed load"]
    MIT --> PM["Blameless postmortem and follow-up actions"]
```

Small incidents need one person holding all roles. The point is that someone is clearly in charge and that two people do not change the same system without knowing.

A **postmortem** is a written review: impact, timeline, contributing causes and actions with owners. **Blameless** means it assumes people acted reasonably on what they knew, and asks why the system let a normal action cause harm. Decide the triggers beforehand, such as user-visible downtime, any data loss, or a problem that monitoring missed.

### Toil and on-call

**Toil** is work that is manual, repetitive, automatable and leaves nothing better behind, such as restarting the same process every Tuesday. It grows with the service. Google's model caps operational work at 50% of an SRE's time so that the rest goes into engineering that removes it.

On-call needs limits too. The SRE book suggests no more than two incidents in a shift of 8 to 12 hours, because each one needs time for follow-up. A healthy rotation also needs written **runbooks** (steps for known problems), a way to ask for help and rest after a bad night.

## Worked example

This simulation feeds four failures into a naive alert and into the burn-rate rules from the table. Traffic is the same every minute, and the normal error rate is 0.02%.

```python
BUDGET = 0.001                      # SLO 99.9%: 0.1% of requests may fail
RULES = {"page":   [(60, 5, 14.4), (360, 30, 6)],     # (long window, short window, burn rate), minutes
         "ticket": [(4320, 360, 1)]}
START = 5000                        # the problem begins at this minute

def run(name, bad_ratio, lasts):
    ratios = [bad_ratio if START <= t < START + lasts else 0.0002 for t in range(START + 4000)]
    total = [0.0]
    for r in ratios:
        total.append(total[-1] + r)                   # running sum: equal traffic every minute

    def over(t, window, limit):
        return (total[t + 1] - total[t + 1 - window]) / window > limit

    result = []
    checks = {"naive": [(5, 5, 1)], **RULES}
    for alert, rules in checks.items():
        firing = [t - START + 1 for t in range(START, len(ratios))
                  if any(over(t, lo, b * BUDGET) and over(t, sh, b * BUDGET) for lo, sh, b in rules)]
        result.append(f"{alert}: " + (f"after {firing[0]:4d} min, on for {len(firing):4d}" if firing else "never"))
    print(f"{name}\n  " + "\n  ".join(result))

run("Blip: 20% errors for 2 minutes", 0.20, 2)
run("Bad release: 5% errors for 40 minutes", 0.05, 40)
run("Total outage for 30 minutes", 1.00, 30)
run("Slow leak: 0.2% errors for 2 days", 0.002, 2880)
```

Output:

```text
Blip: 20% errors for 2 minutes
  naive: after    1 min, on for    6
  page: never
  ticket: never
Bad release: 5% errors for 40 minutes
  naive: after    1 min, on for   44
  page: after   18 min, on for   26
  ticket: never
Total outage for 30 minutes
  naive: after    1 min, on for   34
  page: after    1 min, on for   59
  ticket: after    4 min, on for  386
Slow leak: 0.2% errors for 2 days
  naive: after    3 min, on for 2880
  page: never
  ticket: after 1921 min, on for 1160
```

Read the four cases. The blip pages nobody, which is right. A total outage pages at once. The slow leak never pages, but becomes a ticket after about 32 hours. The bad release takes 18 minutes to page: if that is too slow for you, that is a choice about thresholds, and a canary release would catch it sooner. The page for the total outage stays on for 29 minutes after service returns, because the 30-minute window of the second rule still remembers it.

## Where it is used

- **Web and cloud services** with real users, where releases and reliability must be balanced.
- **Internal platforms.** A CI system or a shared database can have SLOs for the teams that depend on it.
- **Learning from data loss.** In 2017 GitLab.com lost database changes after an engineer removed data on the wrong server. The public postmortem showed that several backup methods had not been working. Kevin Fang's video below tells the story.
- **Beyond software.** Incident command and blameless review borrow from emergency services, aviation and medicine.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| A higher SLO | Fewer visible failures | Slower releases, more redundancy, harder on-call |
| Few SLOs on user journeys | Clear priorities | Some internal problems show up late |
| An SLO for every component | Detail for debugging | Noise, and no one knows which matters |
| A separate SRE team | Deep operational skill | Developers may feel reliability is not their job |
| Developers on call for their own code | Fast feedback into design | Needs training and a fair rota |

**Do not copy the whole model to a small team.** Three developers with one service need one or two SLOs, an alert that reaches a phone, a tested restore and a short note after each outage. A formal error budget policy can wait.

## Common mistakes

1. **SLOs from current performance.** Promising what the system happens to do today says nothing about what users need.
2. **Measuring only the server.** Errors at the network edge and in the app never appear.
3. **Averages as indicators.** A fine average can hide thousands of users with ten-second waits. Use ratios or percentiles.
4. **A budget with no consequence.** If releases continue exactly as before when it is spent, the number is decoration.
5. **"Human error" as the root cause.** It ends the inquiry just before the useful part: why the mistake was easy and why nothing stopped it.
6. **Backups that were never restored.** You have a backup only when you have restored from it.

## What strong engineers know

- **Dependencies multiply.** A request that needs three services in a chain, each 99.9% available and failing independently, is about 99.7% available. To promise more than your dependencies, you need fallbacks, caches or the ability to work without them.
- **Large failures have several causes.** Richard Cook's work on complex systems argues that they run with hidden flaws all the time and stay up because people keep adapting. Ask what usually saves you, not only what broke.
- **Mitigate first, understand later.** Under pressure the mind locks on to one theory. Having a rehearsed way to undo the last change is worth more than clever diagnosis.
- **Frequency of change shapes risk.** Many small releases each carry little that can go wrong and are easy to undo. Freezing releases often just builds one large and dangerous one.
- **The best alert names a user problem and a next step.** Every page that needed no action trains people to ignore the next one. Delete or downgrade such alerts in a regular review.

## Practice

1. **Write an SLO (1 hour).** Pick an app you use and define two SLIs as good over valid events, with targets and a window. *Done when* another person can calculate both from a log without asking you anything.
2. **Tune the alerts (1 hour).** Change the simulation so the bad release pages within 10 minutes, then check what happens to the blip. *Done when* you can state the trade you made in one sentence.
3. **Run a game day (half a day).** With a friend, break a test copy of your own service (stop the database), while the other responds using only dashboards and a runbook. *Done when* you have written a blameless postmortem with two concrete actions.

## Check yourself

<details><summary>1. A service has a 99.9% SLO over 30 days and had one 25-minute full outage. How much budget is left?</summary>

The budget is 43.2 minutes, so about 18.2 minutes, or 42%, is left, assuming even traffic and no other errors.
</details>

<details><summary>2. Why are two windows better than one in a burn-rate alert?</summary>

The long window stops brief noise from paging. The short window confirms the problem is still happening, so the alert clears soon after recovery.
</details>

<details><summary>3. What is the difference between an SLO and an SLA?</summary>

An SLO is the target your team works to. An SLA is a promise to customers with consequences. The SLO should be stricter.
</details>

<details><summary>4. A manager asks for 100% availability. How do you answer?</summary>

It cannot be reached, users cannot see the last fractions because their own networks fail more, and every extra nine raises cost and slows change. Ask what failure would cost and pick a target from that.
</details>

<details><summary>5. An engineer ran a delete command on production. What should the postmortem ask?</summary>

Why production and test looked alike, why one person could run it without a check, why restoring was hard and how long detection took. Actions should change the system, not only remind people to be careful.
</details>

## Watch and read

- [How complex systems fail](https://www.youtube.com/watch?v=2S0k12uZR14), Richard Cook, Velocity 2012. A doctor on why systems usually work, and how to support the people running them.
- [Debugging under fire](https://www.youtube.com/watch?v=30jNsCVLpAE), Bryan Cantrill, GOTO 2017. Keeping your head during an outage.
- [Dev deletes entire production database](https://www.youtube.com/watch?v=tLdRBsuvVKc), Kevin Fang. The GitLab incident, told lightly but usefully.
- [Google SRE Workbook: Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/). How the burn-rate table was built, step by step.

## Sources

Checked December 2026.

- [Google SRE Workbook: Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) (burn rates and windows)
- [Google SRE book: Eliminating toil](https://sre.google/sre-book/eliminating-toil/) and [Being on-call](https://sre.google/sre-book/being-on-call/)
- [Google SRE book: Managing incidents](https://sre.google/sre-book/managing-incidents/) (roles)
- [Google SRE book: Postmortem culture](https://sre.google/sre-book/postmortem-culture/) (blameless reviews and triggers)
- [GitLab: postmortem of the database outage of 31 January 2017](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/)

_Last reviewed: 2026-12_
