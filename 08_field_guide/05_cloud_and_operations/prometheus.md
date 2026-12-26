# Prometheus and metrics

> A system that asks your programs for numbers every few seconds, stores them as time series, and lets you query and alert on them.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [Kubernetes](kubernetes.md), [Running Linux servers](linux_administration.md) | [OPS303](../../03_majors/devops_sre_platform_engineering/year_3/OPS303_observability_metrics_logs_traces/README.md) |

## What it is and why it exists

Your service was slow last night. To find out what happened you need numbers from before anyone started looking: how many requests arrived, how many failed, how long they took. A **metric** is such a number, measured repeatedly over time.

**Prometheus** is an open source monitoring system built around metrics. It was started at SoundCloud in 2012, joined the Cloud Native Computing Foundation (CNCF) in 2016 and graduated there in 2018. At the end of 2026 the current release line is 3.x (3.17 came out in December 2026, and 3.13 is a long term support release).

Four terms come first:

- **Time series:** a list of (timestamp, value) pairs.
- **Label:** a key and value that describes a series, such as `route="/pay"`. The metric name plus one set of labels identifies exactly one series.
- **Target:** a program that Prometheus collects from.
- **Scrape:** one collection. Prometheus sends an HTTP request to the target, usually to `/metrics`, and reads the current values.

This is the **pull model**. The program only holds counts in memory and answers when asked. Prometheus decides what to watch, usually by asking Kubernetes or a cloud API for the list of targets (**service discovery**). If a scrape fails, you learn that too: Prometheus records a series called `up` with value 0 for that target.

## How it works

```mermaid
flowchart LR
    SD["Service discovery"] --> P["Prometheus server"]
    A["API pods: /metrics"] -->|"scraped"| P
    E["Exporters: node, database"] -->|"scraped"| P
    P --> DB["Local time series database"]
    DB --> R["Recording and alerting rules"]
    R -->|"firing alerts"| AM["Alertmanager"]
    AM --> N["Pager, chat, email"]
    DB --> G["Grafana and PromQL queries"]
    P -->|"remote write"| L["Long-term store: Mimir, Thanos and others"]
```

An **exporter** is a small program that translates something that cannot speak Prometheus, such as a Linux host or a database, into a `/metrics` page.

### The four metric types

| Type | What it does | Example | How you query it |
|---|---|---|---|
| **Counter** | Only goes up, restarts at 0 | Requests served | `rate()` |
| **Gauge** | Goes up and down | Memory in use, queue length | Directly, or `max_over_time()` |
| **Histogram** | Counts observations in buckets | Request duration | `histogram_quantile()` |
| **Summary** | Quantiles computed inside the program | Request duration | Directly. Cannot be combined across instances |

Names use base units and say what they hold: `http_requests_total`, `http_request_duration_seconds`, `process_resident_memory_bytes`.

### Classic and native histograms

A **classic histogram** has bucket boundaries that you choose in code. Each bucket is its own series, labelled `le` ("less than or equal"). Choosing bad boundaries gives bad percentiles, and changing them later is disruptive.

A **native histogram** stores the whole distribution in one series, with exponential buckets that the library chooses for you at a set resolution. It has been a stable feature since Prometheus 3.8. In 3.x you still have to switch on scraping of it:

```yaml
scrape_configs:
  - job_name: api
    scrape_native_histograms: true   # needed in 3.x, the documented default changes in 4.0
    static_configs:
      - targets: ["api:8000"]
```

The official guidance is to prefer native histograms where your client library supports them. Much existing instrumentation is classic, so you need to understand both.

### PromQL

**PromQL** is the query language. A selector such as `http_requests_total{code="500"}` picks series. Adding `[5m]` picks the samples of the last five minutes (a **range vector**), which functions like `rate()` turn into one number per series.

```promql
# Requests per second for each route
sum by (route) (rate(http_requests_total[5m]))

# Fraction of requests that failed
sum(rate(http_requests_total{code=~"5.."}[5m]))
  / sum(rate(http_requests_total[5m]))

# 99th percentile latency, classic histogram: keep the le label
histogram_quantile(0.99, sum by (le) (rate(http_request_duration_seconds_bucket[5m])))

# The same with a native histogram: no _bucket, no le
histogram_quantile(0.99, sum(rate(http_request_duration_seconds[5m])))
```

Read them inside out: take the rate of each series first, then add the series together.

### Rules and Alertmanager

A **recording rule** evaluates a query on a schedule and saves the result as a new series, so that dashboards stay fast. An **alerting rule** fires when a query returns something for long enough.

```yaml
groups:
  - name: api
    rules:
      - record: job:http_requests:rate5m
        expr: sum by (job) (rate(http_requests_total[5m]))
      - alert: HighErrorRatio
        expr: |
          sum by (job) (rate(http_requests_total{code=~"5.."}[5m]))
            / sum by (job) (rate(http_requests_total[5m])) > 0.05
        for: 10m            # must stay true this long before it fires
        keep_firing_for: 5m # stops flapping when it briefly recovers
        labels:
          severity: page
        annotations:
          summary: "More than 5% of requests are failing in {{ $labels.job }}"
```

Prometheus decides *that* something is wrong. **Alertmanager** decides who hears about it. It **groups** related alerts into one message, **routes** them by label to the right team, **inhibits** alerts that another alert already explains, and lets you **silence** them during planned work.

```mermaid
stateDiagram-v2
    [*] --> Inactive
    Inactive --> Pending: expression returns a result
    Pending --> Inactive: condition clears
    Pending --> Firing: true for the whole for period
    Firing --> Inactive: clear for longer than keep_firing_for
    Firing --> Firing: still true
```

## Worked example

**1. What a scrape returns.** Here is a histogram built from nothing. Ten requests are observed and printed in the text format that Prometheus reads.

```python
class Histogram:
    def __init__(self, bounds):
        self.bounds = bounds + [float("inf")]
        self.buckets = [0] * len(self.bounds)
        self.total = 0.0

    def observe(self, value):
        self.total += value
        for i, upper in enumerate(self.bounds):
            if value <= upper:                 # cumulative: count it in every bucket that fits
                self.buckets[i] += 1

    def expose(self, name):
        lines = [f"# TYPE {name} histogram"]
        for upper, count in zip(self.bounds, self.buckets):
            le = "+Inf" if upper == float("inf") else str(upper)
            lines.append(f'{name}_bucket{{le="{le}"}} {count}')
        lines.append(f"{name}_sum {self.total:.2f}")
        lines.append(f"{name}_count {self.buckets[-1]}")
        return "\n".join(lines)

latency = Histogram([0.1, 0.25, 0.5, 1.0])
for seconds in [0.04, 0.08, 0.09, 0.12, 0.19, 0.22, 0.31, 0.48, 0.70, 2.40]:
    latency.observe(seconds)
print(latency.expose("http_request_duration_seconds"))
```

Output:

```text
# TYPE http_request_duration_seconds histogram
http_request_duration_seconds_bucket{le="0.1"} 3
http_request_duration_seconds_bucket{le="0.25"} 6
http_request_duration_seconds_bucket{le="0.5"} 8
http_request_duration_seconds_bucket{le="1.0"} 9
http_request_duration_seconds_bucket{le="+Inf"} 10
http_request_duration_seconds_sum 4.63
http_request_duration_seconds_count 10
```

In a real service an official client library does this for you.

**2. Why counters need `rate()`.** A counter returns to zero when a process restarts. Subtracting the first value from the last gives nonsense. Prometheus notices every drop and corrects for it.

```python
# (time in seconds, counter value). The process restarted between t=45 and t=60.
samples = [(0, 100), (15, 160), (30, 220), (45, 290), (60, 30), (75, 100)]

def increase(points):
    total = 0
    for (_, before), (_, after) in zip(points, points[1:]):
        if after < before:            # a counter never goes down, so this was a restart
            total += after            # it restarted from 0 and reached "after"
        else:
            total += after - before
    return total

window = samples[-1][0] - samples[0][0]
print(f"last minus first:     {(samples[-1][1] - samples[0][1]) / window:6.2f} requests/s")
print(f"reset-aware increase: {increase(samples)} requests in {window} s")
print(f"reset-aware rate:     {increase(samples) / window:6.2f} requests/s")
```

Output:

```text
last minus first:       0.00 requests/s
reset-aware increase: 290 requests in 75 s
reset-aware rate:       3.87 requests/s
```

The real `rate()` also stretches the result to the edges of the time window, which is why `increase()` can return a fraction for a counter of whole numbers.

**3. A percentile from buckets is an estimate.** Prometheus does not keep each latency. It finds the bucket that holds the 99th percentile and assumes the values inside it are spread evenly.

```python
import math
import random

def histogram_quantile(q, buckets):
    """buckets: (upper bound, cumulative count), sorted, the last bound is infinity."""
    rank = q * buckets[-1][1]
    lower, below = 0.0, 0
    for upper, count in buckets:
        if count >= rank:
            if upper == math.inf:
                return lower                          # cannot interpolate towards infinity
            return lower + (upper - lower) * (rank - below) / (count - below)
        lower, below = upper, count

rng = random.Random(3)
latencies = sorted(rng.lognormvariate(math.log(0.12), 0.6) for _ in range(10_000))

def bucketed(bounds):
    return [(b, sum(v <= b for v in latencies)) for b in bounds + [math.inf]]

print(f"true p99:             {latencies[9899]:.3f} s")
print(f"coarse buckets:       {histogram_quantile(0.99, bucketed([0.1, 0.25, 1.0, 5.0])):.3f} s")
print(f"buckets near the p99: {histogram_quantile(0.99, bucketed([0.1, 0.25, 0.4, 0.5, 0.6, 1.0])):.3f} s")
print(f"top bucket too low:   {histogram_quantile(0.99, bucketed([0.05, 0.1, 0.25])):.3f} s")
```

Output:

```text
true p99:             0.500 s
coarse buckets:       0.936 s
buckets near the p99: 0.499 s
top bucket too low:   0.250 s
```

Same requests, three very different answers. The coarse buckets report almost double the true value. The last layout can never report more than 0.25 s, however slow the service gets.

## Where it is used

- **Kubernetes.** Its components publish metrics in the Prometheus format, and Prometheus can discover pods and services from the cluster.
- **Servers and databases.** The node exporter covers Linux hosts, and exporters exist for most databases and queues.
- **Release safety.** Canary tools query error ratios and latency while a new version receives a little traffic (see [CI/CD pipelines](ci_cd.md)).
- **Service level objectives.** Burn-rate alerts are PromQL rules (see [Site reliability engineering](site_reliability_engineering.md)).

## Choices and trade-offs

**Local storage is simple and limited.** One Prometheus server keeps data on its own disk, 15 days by default, at roughly 1 to 2 bytes per sample. That storage is not clustered or replicated. For high availability, teams run two identical servers scraping the same targets. For long retention or one view across many clusters, they send data with **remote write** to a system such as Grafana Mimir, or add Thanos.

| Choice | Gives you | Costs you |
|---|---|---|
| Pull | Easy to see dead targets, programs need no server address | Network access from Prometheus to every target |
| Pushgateway | A place for the result of a short batch job | A single point of failure, stale series, no `up` |
| Classic histogram | Works with every library | You must guess the buckets, many series |
| Native histogram | Better accuracy, one series | Needs library support and a config switch in 3.x |
| Short scrape interval | Finer detail | More samples to store |

**When metrics are the wrong tool.** Metrics are totals. They cannot tell you which customer's request failed or why. For that you need logs and traces, covered in [Observability](observability.md). Do not use Prometheus for billing either: a scrape can be missed, and the numbers are samples, not a ledger.

## Common mistakes

1. **Labels with unlimited values.** Every distinct label combination is a new series. Putting `user_id` or a raw URL in a label can turn one metric into millions of series and run the server out of memory. With example numbers, 5 methods × 40 routes × 8 status codes × 30 pods is already 48,000 series for one counter.
2. **`sum` before `rate`.** Adding counters first hides restarts, so `rate()` sees false resets. Always `rate` first, then `sum`.
3. **A range that is too short.** `rate()` needs at least two samples. A common rule of thumb is a range of at least four times the scrape interval, so that one missed scrape does no harm.
4. **Averaging percentiles.** The mean of the p99 of ten pods is not the p99 of the service. Add the buckets, then compute the quantile.
5. **Alerting on causes.** High CPU may harm no one. Page on what users feel, such as errors and latency, and put CPU on a dashboard.

## What strong engineers know

- **Start from four signals.** Google's SRE book recommends latency, traffic, errors and saturation. A service with those four, split by route, answers most first questions during an incident.
- **Cardinality is the cost.** Memory and query time grow with the number of active series far more than with scrape frequency. Review new labels as carefully as new database columns.
- **Put buckets where the decision is.** If the promise is "under 300 ms", make 0.3 a bucket boundary. Then the fraction of good requests is exact and not interpolated.
- **Ratios aggregate from their parts.** Store or compute the sum of errors and the sum of requests, then divide. Averaging ratios gives a quiet pod the same weight as a busy one.
- **Monitor the monitor.** If Prometheus dies, no alert fires and the screen looks calm. Use an always-firing alert that an outside service expects to receive, so that silence itself pages someone.

## Practice

1. **Break the estimate (30 min).** In the third sample, change the latencies so that 2% of requests take 2 seconds. Find the smallest bucket list that estimates the p99 within 10%. *Done when* you can explain which boundary did the work.
2. **Write an exporter (2 hours).** Using `http.server` from the Python standard library, serve a `/metrics` page with a request counter and your histogram. *Done when* `curl` shows the counts rising after each request.
3. **Run the real thing (half a day).** On a machine where you can run Prometheus and the node exporter, scrape them, then write one recording rule and one alert, and check the file with `promtool check rules`. *Done when* stopping the exporter makes an `up == 0` alert fire.

## Check yourself

<details><summary>1. Why does Prometheus pull metrics instead of waiting for programs to send them?</summary>

The server controls what is collected and how often, programs stay simple, and a failed scrape is itself a signal. The cost is that Prometheus needs network access to every target.
</details>

<details><summary>2. A counter reads 500, then 20. What does <code>rate()</code> assume happened?</summary>

That the process restarted and the counter began again from zero, so the increase across that step is taken as 20. Increases made just before the restart and never scraped are lost.
</details>

<details><summary>3. Why must the <code>le</code> label survive the <code>sum</code> in a classic histogram query?</summary>

`histogram_quantile` needs the separate bucket counts to find which bucket holds the quantile. Summing `le` away leaves one number with no distribution.
</details>

<details><summary>4. A team wants a label with the order ID. What do you suggest?</summary>

Do not add it. Each order would create new series. Put the order ID in logs or trace attributes, and keep metric labels to small fixed sets such as route and status.
</details>

<details><summary>5. An alert keeps firing and resolving every few minutes. What can you change?</summary>

Use a longer `rate` window or a longer `for`, and add `keep_firing_for` so a brief recovery does not resolve it. Also ask whether the threshold matches something users notice.
</details>

## Watch and read

- [Prometheus documentation: histograms and summaries](https://prometheus.io/docs/practices/histograms/). The clearest explanation of percentile error.
- [Google SRE book: Monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/). What to measure and when to page.
- [Prometheus documentation: metric and label naming](https://prometheus.io/docs/practices/naming/). Read before adding your first metric.

## Sources

Checked December 2026.

- [CNCF: Prometheus graduates](https://www.cncf.io/announcements/2018/08/09/prometheus-graduates/) (history)
- [Prometheus releases](https://github.com/prometheus/prometheus/releases) (3.17 and the 3.13 long term support release)
- [Prometheus: native histograms specification](https://prometheus.io/docs/specs/native_histograms/) (stable since 3.8, `scrape_native_histograms`)
- [Prometheus: histograms and summaries](https://prometheus.io/docs/practices/histograms/)
- [Prometheus: query functions](https://prometheus.io/docs/prometheus/latest/querying/functions/) (`rate`, `increase`, `histogram_quantile`)
- [Prometheus: exposition formats](https://prometheus.io/docs/instrumenting/exposition_formats/)
- [Prometheus: storage](https://prometheus.io/docs/prometheus/latest/storage/) (retention, bytes per sample, limits)
- [Prometheus: alerting rules](https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/) and [recording rule practices](https://prometheus.io/docs/practices/rules/)
- [Prometheus: Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/)
- [Prometheus: when to use the Pushgateway](https://prometheus.io/docs/practices/pushing/)
- [Grafana Mimir documentation](https://grafana.com/docs/mimir/next/get-started/about-grafana-mimir-architecture.md) (long-term storage)

_Last reviewed: 2026-12_
