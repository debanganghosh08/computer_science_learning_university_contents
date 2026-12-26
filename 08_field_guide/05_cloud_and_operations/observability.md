# Observability: logs, traces, OpenTelemetry and Grafana

> The data a running system gives out, good enough that you can find out why it misbehaves without adding new code first.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [Prometheus and metrics](prometheus.md), [Docker and containers](docker_and_containers.md) | [OPS303](../../03_majors/devops_sre_platform_engineering/year_3/OPS303_observability_metrics_logs_traces/README.md), [SWE403](../../03_majors/software_engineering/year_4/SWE403_reliability_observability_and_incident/README.md) |

## What it is and why it exists

A user says "payment failed". Your system has a web app, an API, a payment service and a database, each running as several copies. Which copy handled that request? What did it call? Where did the time go? Logging in to servers one by one does not answer this.

**Monitoring** watches for problems you already know about: is the error rate high, is the disk full. **Observability** is the wider ability to ask new questions about what your system did, using the data it already sends out. **Instrumentation** is the code that produces that data, and all of it together is called **telemetry**.

The three main signals are:

| Signal | What it is | Best question | Cost grows with |
|---|---|---|---|
| **Metrics** | Numbers over time, such as errors per second | Is something wrong, and since when? | Number of label combinations |
| **Logs** | Timestamped records of single events | What exactly happened here? | Volume of text |
| **Traces** | The path of one request through many services | Where did the time go, and which service failed? | Requests kept |

**Profiles**, which show which lines of code use CPU and memory, are a newer fourth signal. OpenTelemetry announced them as a public alpha in 2026.

## How it works

### Structured logs

A log line written for humans, such as `payment failed for order 81`, is hard to search across millions of lines. A **structured log** writes the same event as fields, usually JSON: level, service, message, `order_id`, `trace_id`. Now you can filter and count. Never log passwords, tokens, card numbers or more personal data than you need. Logs are copied to many places and read by many people.

### Traces and spans

A **trace** is the record of one request. It is made of **spans**, and each span is one timed step: an HTTP call, a database query, a function that matters. A span has a name, a start time, a duration, **attributes** (key and value details), a status and the ID of its parent span. The parents turn a list of spans into a tree.

The hard part is that the services are separate processes. They share a trace only if each one passes the IDs along. This is **context propagation**. The W3C standard for HTTP is one header:

```text
traceparent: 00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01
             version - trace ID (32 hex) - parent span ID (16 hex) - flags
```

```mermaid
sequenceDiagram
    participant U as Browser
    participant A as API
    participant P as Payment service
    participant B as Bank
    U->>A: POST /checkout
    Note over A: new trace ID, span 1
    A->>P: charge, header: trace ID and span 1
    Note over P: same trace ID, span 2, parent span 1
    P->>B: authorise, span 3
    B-->>P: timeout
    P-->>A: error
    A-->>U: payment failed
```

If one service in the middle drops the header, the trace breaks into two unrelated pieces. Message queues need the same care: the IDs travel in message metadata.

### OpenTelemetry

**OpenTelemetry** (often written OTel) is a vendor-neutral standard for producing telemetry: APIs and SDKs for many languages, a wire protocol called **OTLP**, shared attribute names (**semantic conventions**) and a program called the **Collector**. It formed in 2019 from two earlier projects, OpenTracing and OpenCensus, and graduated in the CNCF in May 2026. The point is that you instrument once and can change where the data goes.

Libraries for web servers and database drivers can often be instrumented automatically. You add your own spans for the business steps. In Python this looks like the following (it needs the `opentelemetry-api` package and a configured SDK):

```python
from opentelemetry import trace

tracer = trace.get_tracer("checkout")

def charge(order):
    with tracer.start_as_current_span("charge card") as span:
        span.set_attribute("order.item_count", len(order.items))
        payment_client.charge(order)
```

### The Collector

Applications send data to a nearby Collector. It **receives**, **processes** (limit memory, batch, delete sensitive fields, sample) and **exports** it to one or more backends.

```mermaid
flowchart LR
    A["Service A with OTel SDK"] -->|"OTLP"| C["Collector: receive, process, export"]
    B["Service B with OTel SDK"] -->|"OTLP"| C
    F["Container log files"] --> C
    C --> M["Metrics store: Prometheus or Mimir"]
    C --> L["Log store: Loki or a search engine"]
    C --> T["Trace store: Tempo or Jaeger"]
    M --> G["Grafana: dashboards and search"]
    L --> G
    T --> G
```

```yaml
receivers:
  otlp:
    protocols:
      grpc:
        endpoint: 0.0.0.0:4317
      http:
        endpoint: 0.0.0.0:4318
processors:
  memory_limiter:
    check_interval: 5s
    limit_mib: 4000
    spike_limit_mib: 500
exporters:
  otlp_http:
    endpoint: https://backend.example.com:4318
    sending_queue:
      batch:
service:
  pipelines:
    traces:
      receivers: [otlp]
      processors: [memory_limiter]
      exporters: [otlp_http]
```

Older Collector releases call this exporter `otlphttp`. Binding to `0.0.0.0` accepts connections on every network interface. Do that only behind a network boundary, and use `localhost` when the sender runs on the same machine.

### Where Loki and Tempo fit

**Grafana** is the screen: it draws dashboards and queries many data stores. **Loki** stores logs and indexes only their labels, not the text, which keeps the index small. **Tempo** stores traces in object storage such as Amazon S3. Each has a query language:

```logql
{namespace="shop", app="payment"} |= "timeout"
```

```traceql
{ resource.service.name = "payment" && status = error && duration > 500ms }
```

In Loki, keep labels few and stable, like namespace and app. A user ID as a label creates a new stream for every user. Put such values in the log line or in structured metadata.

### Sampling

Keeping every trace of a busy service costs a lot, and most traces look alike. **Head sampling** decides when the request starts. It is cheap and simple, but it cannot know whether the request will fail. **Tail sampling** waits for the spans to arrive and then decides, so it can keep every error and every slow request. It needs a Collector that holds spans in memory and receives all spans of a trace.

## Worked example

**1. A trace across two services, from scratch.** The payment function receives nothing but headers, like a real network call. It parses `traceparent` and continues the same trace.

```python
import json
import random

rng = random.Random(5)
clock = 0                                   # pretend time in ms, so every run prints the same
spans = []

def new_id(n_bytes):
    return f"{rng.getrandbits(n_bytes * 8):0{n_bytes * 2}x}"

def parse(header):
    """Read a W3C traceparent header. Return (trace_id, parent_id) or None if invalid."""
    parts = (header or "").split("-")
    if len(parts) != 4 or len(parts[1]) != 32 or len(parts[2]) != 16:
        return None
    if set(parts[1]) == {"0"} or set(parts[2]) == {"0"}:
        return None
    return parts[1], parts[2]

def start(service, name, header=None):
    context = parse(header)
    trace_id, parent = context if context else (new_id(16), None)
    return {"service": service, "name": name, "trace_id": trace_id,
            "span_id": new_id(8), "parent": parent, "start": clock}

def end(span, cost_ms):
    global clock
    clock += cost_ms
    span["ms"] = clock - span["start"]
    spans.append(span)

def log(span, level, message, **fields):
    print(json.dumps({"level": level, "service": span["service"], "msg": message,
                      "trace_id": span["trace_id"][:8], **fields}))

def payment_service(headers):                       # a different process: it only sees headers
    span = start("payment", "charge card", headers.get("traceparent"))
    log(span, "error", "bank timeout", order_id=81)
    end(span, 900)

def checkout_service():
    span = start("checkout", "POST /checkout")
    log(span, "info", "order received", order_id=81)
    query = start("checkout", "SELECT cart", f"00-{span['trace_id']}-{span['span_id']}-01")
    end(query, 12)
    payment_service({"traceparent": f"00-{span['trace_id']}-{span['span_id']}-01"})
    end(span, 8)

checkout_service()

def show(parent=None, depth=0):
    for s in sorted((s for s in spans if s["parent"] == parent), key=lambda s: s["start"]):
        print(f"{'  ' * depth}{s['service']}: {s['name']}  start={s['start']}ms  took={s['ms']}ms")
        show(s["span_id"], depth + 1)

print("--- trace ---")
show()
```

Output:

```text
{"level": "info", "service": "checkout", "msg": "order received", "trace_id": "5bc8fbbc", "order_id": 81}
{"level": "error", "service": "payment", "msg": "bank timeout", "trace_id": "5bc8fbbc", "order_id": 81}
--- trace ---
checkout: POST /checkout  start=0ms  took=920ms
  checkout: SELECT cart  start=0ms  took=12ms
  payment: charge card  start=12ms  took=900ms
```

The two log lines came from different services but share a trace ID, so one search finds both. The tree shows that 900 of the 920 ms were spent in the payment step.

**2. Head against tail sampling.** 100,000 simulated traces, about 1% with errors.

```python
import random

rng = random.Random(11)
traces = [{"error": rng.random() < 0.01, "ms": rng.lognormvariate(4.6, 0.7)} for _ in range(100_000)]

def head(trace):              # decided when the request starts: nothing is known yet
    return rng.random() < 0.10

def tail(trace):              # decided after the request ends
    return trace["error"] or trace["ms"] > 500 or rng.random() < 0.05

errors = sum(t["error"] for t in traces)
for name, rule in [("head, keep 10%", head), ("tail, errors + slow + 5%", tail)]:
    kept = [t for t in traces if rule(t)]
    kept_errors = sum(t["error"] for t in kept)
    print(f"{name:26s} stored {len(kept):6d} traces, {kept_errors:4d} of {errors} errors")
```

Output:

```text
head, keep 10%             stored  10021 traces,  103 of 1004 errors
tail, errors + slow + 5%   stored   6958 traces, 1004 of 1004 errors
```

Tail sampling stored less and kept every error. The price is the memory and care needed to hold traces until they finish. Note also that counts taken from sampled traces are biased, so measure rates with metrics.

## Where it is used

- **Incident response.** A metric alert says errors are up, a trace shows which service fails, and its logs say why.
- **Microservices.** Traces reveal chains nobody drew: a page that calls one service, which calls the database 200 times.
- **Very large log volumes.** A Cloudflare talk from 2015 (below) explains why storing every raw line was not practical and data had to be rolled up as it arrived.
- **Operating systems.** DTrace, shown in Bryan Cantrill's 2007 talk, let engineers ask new questions of a live kernel. Today Linux offers similar power through eBPF.
- **AI applications.** Traces record model calls, retrieval steps and token counts, so that a slow or wrong answer can be followed back.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Automatic instrumentation | Traces in an afternoon | Little knowledge of your business steps, some noise |
| Manual spans and attributes | Answers in your own terms | Code to write and keep correct |
| Full-text log index | Fast search on any word | Large index and storage |
| Label-only index (Loki) | Cheap ingest and storage | Slower searches over wide time ranges |
| Self-hosted backends | Control of data and cost | You now run several stateful systems |
| Vendor service | Little to operate | A bill that grows with data, some lock-in of dashboards and alerts |

**A small system does not need all of this.** One service on one server can start with structured logs, four metrics and error reporting. Add tracing when a request crosses enough services that you can no longer follow it in your head.

## Common mistakes

1. **Logs as the only signal.** Counting errors by searching text is slow and costly. Use a counter for how many and logs for which ones.
2. **No shared ID.** Without a trace or request ID, lines from five services cannot be joined.
3. **Broken propagation.** A proxy, a queue consumer or a background job that drops the header splits the trace. Test it.
4. **Sensitive data in telemetry.** Headers, query strings and SQL parameters often carry tokens and personal data. Remove them in the application and again in the Collector.
5. **Trusting outside headers.** Anyone can send a `traceparent` with the sampled flag set and inflate your costs. At the public edge, start a new trace or limit what is recorded.
6. **A wall of dashboards.** Forty graphs that nobody reads do not help at 3 a.m. Each dashboard should answer one question.

## What strong engineers know

- **The link between signals is worth more than any one of them.** A trace ID in every log line, and example trace IDs attached to metrics (**exemplars**), turn a three-tool search into two clicks. Set this up before the incident.
- **Use RED for services and USE for resources.** RED is rate, errors, duration and describes what users feel. USE is utilisation, saturation, errors and describes why a machine struggles. Alert on the first and debug with the second.
- **Wide events answer unplanned questions.** One record per request with many fields (version, region, customer tier, feature flag) lets you find "only version 2 in one region" without new code. Averages hide such groups.
- **Telemetry is a production system.** It needs capacity limits, a plan for backend outages and a budget. An exporter that blocks the application when the backend is down turns a monitoring failure into a user failure.
- **Debug by narrowing, not guessing.** Start from the symptom, split by one dimension at a time, and check each idea against data. Experienced people change their mind quickly when a graph disagrees.

## Practice

1. **Break the trace (30 min).** In the first sample, remove the header passed to `payment_service`. *Done when* you can explain why a second tree root appears and what an engineer would see in Tempo.
2. **Add attributes and errors (1 hour).** Give each span an attributes dictionary and a status, and print only the path from the root to the failed span. *Done when* it works with a third service added.
3. **Instrument a real app (half a day).** Use OpenTelemetry's automatic instrumentation on a small web app you wrote, and export to a Collector with the `debug` exporter. *Done when* one request shows both an HTTP span and a database span with the same trace ID.

## Check yourself

<details><summary>1. What makes two spans from different services belong to one trace?</summary>

They carry the same trace ID, passed from caller to callee in request metadata such as the `traceparent` header. The callee records the caller's span ID as its parent.
</details>

<details><summary>2. You must keep every failed request but cannot afford all traces. Which sampling, and what does it require?</summary>

Tail sampling. It needs a component that buffers spans until the trace is mostly complete, with all spans of one trace reaching the same instance.
</details>

<details><summary>3. Why should a user ID not be a Loki label?</summary>

Each distinct value creates a separate stream, giving a huge index and many tiny chunks. Keep it inside the log line or in structured metadata.
</details>

<details><summary>4. The average latency is normal but some users complain. What do you look at?</summary>

High percentiles rather than the average, then split by route, region, version and customer. Open slow traces from the affected group.
</details>

<details><summary>5. What does the Collector give you that sending straight to a vendor does not?</summary>

One place to batch, retry, remove sensitive fields, sample and route. You can change or add backends without changing application code.
</details>

## Watch and read

- [I got 10 trillion problems, but logging ain't one](https://www.youtube.com/watch?v=LA-gNoxSLCE), John Graham-Cumming, dotScale 2015. What logging looks like at very large volume.
- [DTrace review](https://www.youtube.com/watch?v=6chLw2aodYQ), Bryan Cantrill, Google Tech Talk 2007. The idea of asking a live system new questions.
- [OpenTelemetry documentation: signals](https://opentelemetry.io/docs/concepts/signals/). Short definitions of traces, metrics, logs and baggage.
- [Grafana: dashboard best practices](https://grafana.com/docs/grafana/latest/dashboards/build-dashboards/best-practices/). RED, USE and how to keep dashboards useful.

## Sources

Checked December 2026.

- [W3C Trace Context](https://www.w3.org/TR/trace-context/) (header format, trust and privacy)
- [CNCF: OpenTelemetry graduation](https://www.cncf.io/announcements/2026/05/21/cloud-native-computing-foundation-announces-opentelemetrys-graduation/)
- [OpenTelemetry: Profiles enters public alpha](https://opentelemetry.io/blog/2026/profiles-alpha/)
- [OpenTelemetry: sampling](https://opentelemetry.io/docs/concepts/sampling/) and [context propagation](https://opentelemetry.io/docs/concepts/context-propagation/)
- [OpenTelemetry Collector configuration](https://opentelemetry.io/docs/collector/configuration/)
- [Grafana Loki: labels](https://grafana.com/docs/loki/latest/get-started/labels/)
- [Grafana Tempo: architecture](https://grafana.com/docs/tempo/latest/introduction/architecture/) and [TraceQL queries](https://grafana.com/docs/tempo/latest/traceql/construct-traceql-queries/)
- [Grafana: dashboard best practices](https://grafana.com/docs/grafana/latest/dashboards/build-dashboards/best-practices/) (RED and USE)

_Last reviewed: 2026-12_
