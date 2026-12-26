# Serverless and edge computing

> You hand over a function, and the provider decides where it runs, how many copies exist and when they stop.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 25 minutes | [Cloud computing](cloud_fundamentals.md), [DNS, HTTP and TLS](../03_cs_core/dns_http_tls.md) | [CLD401](../../03_majors/cloud_engineering/year_4/CLD401_serverless_and_event_driven_cloud/README.md), [BE501](../../03_majors/backend_engineering/year_5/BE501_frontier_seminar_durable_execution_serverless/README.md) |

## What it is and why it exists

A student uploads a photo, and you must make a thumbnail. This happens 40 times on a normal day and 40,000 times in admission week. A server waiting for those uploads is idle almost always and too small on the busy week.

With **serverless** computing you upload only the code that makes the thumbnail. The platform runs it when a file arrives, runs many copies when many arrive, and runs none when nothing happens. There are still servers. You just do not manage them, and you pay mainly for use.

**Functions as a service (FaaS)**, such as AWS Lambda, Azure Functions or Google Cloud Run functions, is the best known form. **Edge computing** runs your code in many locations close to users, instead of one region. Cloudflare Workers is one example. The two ideas overlap: edge platforms are usually serverless too.

## How it works

### Events in, function out

A function runs because of an **event**: a description of something that happened. Three styles matter, because they behave differently when your code fails.

| Style | Example source | Who retries on failure |
|---|---|---|
| **Synchronous** | An HTTP request | The caller, if it chooses |
| **Asynchronous** | A file upload notification | The platform. Lambda by default tries two more times after a function error |
| **Polled** | A queue or a stream | The platform reads in batches. Failed messages come back |

```mermaid
flowchart LR
    H["HTTP request"] -->|"caller waits"| F["Your function"]
    U["File uploaded"] -->|"platform queues the event"| F
    Q["Queue or stream"] -->|"platform polls, sends batches"| F
    F --> DB["Database or object storage"]
    F -->|"gave up after retries"| DL["Dead letter queue"]
```

Queues and streams deliver **at least once**, so a function can see the same message twice. Make it **idempotent**: running it twice has the same effect as running it once. See [Queues and events](../04_software_engineering/queues_and_events.md). A **dead letter queue** holds messages that keep failing, so they are not lost.

### The life of an execution environment

The platform runs your code inside an **execution environment**, a small isolated machine or sandbox. On Lambda it has three phases.

```mermaid
stateDiagram-v2
    [*] --> Init: no idle environment
    Init --> Invoke: runtime and your start-up code ready
    Invoke --> Frozen: response returned
    Frozen --> Invoke: next event reuses it
    Frozen --> Shutdown: idle too long or recycled
    Shutdown --> [*]
```

A **cold start** is the extra delay when a new environment must be created: fetch the code, start the runtime, run your imports and set-up. A **warm** start reuses a frozen environment and skips all that. Code outside the handler runs once per environment, so put database clients and loaded files there. Do not rely on it staying.

You have no control over when an environment is removed. Ways to reduce cold starts:

- Ship less code and fewer dependencies.
- Give the function more memory. On Lambda, CPU grows with memory, and 1,769 MB equals one virtual CPU.
- Keep environments ready in advance (**provisioned concurrency**), which you pay for.
- Restore from a snapshot of an already started environment. Lambda calls this **SnapStart** and offers it for Java, Python and .NET versions listed in its docs.

Lambda has billed the start-up (INIT) phase for all function types since August 2025.

### Scaling and concurrency

**Concurrency** is the number of requests being processed at the same moment. It follows from two numbers:

```text
concurrency = requests per second × seconds per request
```

100 requests a second that each take 1 second need 100 environments, because by default a Lambda environment handles one request at a time. Platforms cap this, along with time and memory. At the end of 2026:

| Limit | AWS Lambda | Cloudflare Workers (paid plan) |
|---|---|---|
| Time | 30 minutes per invocation | 30 s of CPU by default, up to 5 minutes, per HTTP request |
| Memory | 128 MB to 10,240 MB | 128 MB |

Lambda also has a default of 1,000 concurrent executions per account and region, which can be raised. It adds up to 1,000 new environments every 10 seconds for each function. A synchronous request and its response may each be 6 MB, or more if the response is streamed.

Limits change often. Check the two limit pages in Sources before you design around them. Note the difference in meaning: Lambda limits **elapsed** time, while Workers limits **CPU** time, and waiting for a network reply does not count.

### Isolates and microVMs

Running strangers' code on shared machines needs strong walls. Two common designs:

| | MicroVM | Isolate |
|---|---|---|
| Example | Firecracker, used by AWS Lambda and Fargate | V8 isolates, used by Cloudflare Workers |
| What separates tenants | A small virtual machine with its own kernel | The JavaScript engine's sandbox inside a shared process |
| Start-up | Has to boot a guest kernel | Much faster, little memory each |
| Runs | Almost any Linux program | JavaScript, TypeScript, WebAssembly and what compiles to them |

Cloudflare says an isolate can start about a hundred times faster than a Node process in a container or virtual machine. The price is a narrower environment.

### State

Functions are **stateless** by design: anything kept in memory can vanish. Put state in a database, a cache or object storage. At the edge, this has a twist. Cloudflare's KV store copies data around the world and is **eventually consistent**: a write can take 60 seconds or more to be seen elsewhere. A **Durable Object** is a single named instance with its own strongly consistent storage, useful for a chat room or a counter.

For work with several steps and long waits, **durable execution** saves a checkpoint after each step and replays the function after an interruption, skipping finished steps. Lambda durable functions can run for up to one year this way. Cloudflare Workflows and tools such as Temporal use the same idea.

### A configuration you can read

This template for AWS SAM describes a queue and a function that reads it. Deploying needs an AWS account and the SAM command line tool.

```yaml
AWSTemplateFormatVersion: "2010-09-09"
Transform: AWS::Serverless-2016-10-31
Resources:
  ResizeQueue:
    Type: AWS::SQS::Queue
    Properties:
      VisibilityTimeout: 180          # at least 6 times the function timeout
  Resize:
    Type: AWS::Serverless::Function
    Properties:
      Runtime: python3.13
      Handler: app.handler
      CodeUri: src/
      MemorySize: 512
      Timeout: 30
      ReservedConcurrentExecutions: 20     # never more than 20 at once
      Events:
        FromQueue:
          Type: SQS
          Properties:
            Queue:
              Fn::GetAtt: [ResizeQueue, Arn]
            BatchSize: 10
            FunctionResponseTypes:
              - ReportBatchItemFailures
```

The **visibility timeout** is how long the queue hides a message while someone works on it. Too short, and a second copy starts while the first is still running.

## Worked example

**Where do cold starts come from?** This model uses a fake clock. Idle environments are kept for 300 seconds, starting one takes 0.8 seconds, and work takes 0.2 seconds. These are model values, not any platform's promises.

```python
import heapq, random

KEEP_WARM = 300.0          # seconds an idle instance is kept (model value)
COLD = 0.8                 # extra seconds to start a new instance (model value)
WORK = 0.2                 # seconds to handle one request

def simulate(arrivals, prewarmed=0):
    idle = [0.0] * prewarmed            # time at which each idle instance became free
    busy = []                           # heap of finish times
    cold = peak = 0
    for now in arrivals:
        while busy and busy[0] <= now:
            idle.append(heapq.heappop(busy))
        if prewarmed == 0:              # on demand: long-idle instances are removed
            idle = [t for t in idle if now - t <= KEEP_WARM]
        if idle:
            idle.pop()                  # reuse the most recently freed one
            finish = now + WORK
        else:
            cold += 1
            finish = now + COLD + WORK
        heapq.heappush(busy, finish)
        peak = max(peak, len(busy))
    return cold, peak

def traffic(rate, seconds, seed=1):
    rng, t, out = random.Random(seed), 0.0, []
    while True:
        t += rng.expovariate(rate)      # random gaps, "rate" requests a second on average
        if t > seconds:
            return out
        out.append(t)

quiet = traffic(1 / 600, 86_400)        # about one request every 10 minutes
steady = traffic(20, 600)
spike = traffic(2, 300) + [300 + t for t in traffic(200, 60, seed=2)]

print(f"{'pattern':<22}{'requests':>9}{'cold starts':>13}{'cold %':>8}{'peak':>6}")
for name, arrivals, warm in [("quiet site, one day", quiet, 0), ("steady 20/s", steady, 0),
                             ("spike to 200/s", spike, 0), ("spike, 60 pre-warmed", spike, 60)]:
    cold, peak = simulate(arrivals, warm)
    print(f"{name:<22}{len(arrivals):>9}{cold:>13}{cold / len(arrivals):>8.1%}{peak:>6}")
```

Output:

```text
pattern                requests  cold starts  cold %  peak
quiet site, one day         159           98   61.6%     1
steady 20/s               11975           29    0.2%    27
spike to 200/s            12740          194    1.5%   194
spike, 60 pre-warmed      12740            5    0.0%    65
```

The quiet site suffers most: most visitors wait. Steady traffic hardly notices. In the spike, 200 requests a second × 0.2 s suggests 40 environments, but the model reached 194. While new environments are still starting, requests keep arriving and force yet more. With 60 ready in advance, there are only 5 cold starts and the peak is 65: the arithmetic's 40 plus the bumps of random traffic.

**Handling a queue batch.** Report only the failed message, so the good ones are not repeated.

```python
import json

done = set()                       # real code keeps this in a database, not in memory

def resize(key):
    if not key.endswith(".jpg"):
        raise ValueError("not an image")

def handler(event, context=None):
    failures = []
    for record in event["Records"]:
        key = json.loads(record["body"])["key"]
        if key in done:            # the queue may deliver a message twice
            continue
        try:
            resize(key)
            done.add(key)
        except ValueError:         # report only this one, so only this one is retried
            failures.append({"itemIdentifier": record["messageId"]})
    return {"batchItemFailures": failures}

def message(message_id, key):
    return {"messageId": message_id, "body": json.dumps({"key": key})}

batch = {"Records": [message("m1", "a.jpg"), message("m2", "notes.txt"), message("m3", "a.jpg")]}
print(handler(batch))
print("resized:", sorted(done))
```

Output:

```text
{'batchItemFailures': [{'itemIdentifier': 'm2'}]}
resized: ['a.jpg']
```

**What it costs.** Functions are billed per request and per **GB-second** (memory in GB × seconds run). The prices below are made up to show the shape.

```python
# Example prices, chosen to show the arithmetic. Not any provider's price list.
PER_MILLION_REQUESTS = 0.50
PER_GB_SECOND = 0.00002
SERVER_PER_MONTH = 40.0        # one small always-on server that can do this work
MONTH = 30 * 24 * 3600

def function_cost(requests, seconds_each, memory_gb):
    return (requests / 1e6 * PER_MILLION_REQUESTS
            + requests * seconds_each * memory_gb * PER_GB_SECOND)

for requests in [100_000, 1_000_000, 10_000_000, 50_000_000]:
    cost = function_cost(requests, 0.1, 0.5)
    print(f"{requests:>11,} requests: functions {cost:7.2f}  server {SERVER_PER_MONTH:6.2f}"
          f"  average rate {requests / MONTH:6.2f}/s")

one = function_cost(1, 0.1, 0.5)
print(f"break-even: {SERVER_PER_MONTH / one:,.0f} requests a month")
```

Output:

```text
    100,000 requests: functions    0.15  server  40.00  average rate   0.04/s
  1,000,000 requests: functions    1.50  server  40.00  average rate   0.39/s
 10,000,000 requests: functions   15.00  server  40.00  average rate   3.86/s
 50,000,000 requests: functions   75.00  server  40.00  average rate  19.29/s
break-even: 26,666,667 requests a month
```

Low traffic is almost free, and high steady traffic can be cheaper on servers. Your break-even moves with duration, memory, real prices and the work of running a server, which this sum ignores.

## Where it is used

- **File processing**: thumbnails, document conversion, virus scanning on upload.
- **Glue between services**: a payment webhook that writes to a database and sends a message.
- **Scheduled jobs**: a nightly report, a cleanup.
- **APIs with uneven traffic**: internal tools, event sites, early products.
- **Edge**: redirects, authentication checks, A/B assignment and cached pages close to users.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Functions | Scales to zero, little to operate | Cold starts, hard limits, platform-specific code |
| Serverless containers (Cloud Run, Fargate) | Your own image and runtime, no servers to manage | Slower to start, you pick sizes |
| Servers or Kubernetes | Full control, long connections, steady-load economy | You operate them |
| Edge functions | Very low delay near users | Narrow runtime, far from your database |

**When serverless is wrong:** load that is high and flat all day, jobs longer than the time limit, work needing a GPU or large memory, software that holds many open connections, and latency targets that cannot absorb a cold start.

## Common mistakes

1. **A new database connection per request.** Hundreds of environments open hundreds of connections and exhaust the database. Create the client outside the handler and use a connection proxy such as RDS Proxy.
2. **A function that triggers itself.** It writes output to the same bucket or queue that starts it, and loops. Lambda detects some such loops, not all.
3. **Ignoring the downstream limit.** The function scales to 1,000, the service it calls allows 50 at once. Set a concurrency limit and put a queue in front.
4. **Assuming exactly once.** Charging a card in a handler that may run twice needs an idempotency key.
5. **Secrets in environment variables or code with wide permissions.** Give each function its own role with only what it needs, and read secrets from a secret store.
6. **Edge code that calls a far database many times.** Five round trips from a nearby edge to another continent are slower than one trip to a function beside the data.

## What strong engineers know

- **Latency of the slow requests is the real cold start problem.** Averages hide it. Watch the 99th percentile, and remember that a chain of three functions can hit three cold starts in one request.
- **Concurrency is the unit you design with.** Request rate tells you little until you multiply by duration. When a downstream call slows from 0.1 s to 1 s, concurrency grows tenfold at the same traffic, and you hit the limit.
- **Quotas are shared.** Functions in one account and region draw from the same pool, so one noisy job can starve your login function. Reserve concurrency for the critical ones.
- **Snapshots copy everything, including mistakes.** A random seed or a unique ID made during start-up is cloned into every environment restored from that snapshot. Create unique values inside the handler or a restore hook.
- **Serverless moves the operations work, it does not remove it.** You no longer patch servers. You still own alerts, permissions, retries, costs and tracing across many small pieces.

## Practice

1. **Turn the knobs (30 min).** Change `WORK` to 2.0 and rerun the spike. *Done when* you can explain the new peak with the concurrency formula and the start-up time.
2. **Downstream protection (1 hour).** Add a `max_instances` setting to `simulate`, and queue requests that find no free slot. *Done when* you can report the longest wait for limits of 50, 100 and 200.
3. **Build one for real (2 hours).** On a free tier or a local emulator, write an HTTP function with module-level set-up that logs "cold" or "warm". *Done when* you have seen both and measured the difference. Set a budget alert first.

## Check yourself

<details><summary>1. Why does code outside the handler sometimes run once and sometimes many times?</summary>

It runs once for each new execution environment. A warm environment handles many events without running it again, and scaling out or recycling creates new environments that run it again.
</details>

<details><summary>2. A function takes 300 ms and receives 500 requests a second. About how much concurrency does it need?</summary>

500 × 0.3 = 150.
</details>

<details><summary>3. A queue function processes 10 messages, one fails, and it throws an error. What happens to the other nine?</summary>

The whole batch is treated as failed and returns to the queue, so the nine run again. Report partial batch failures instead, and make processing idempotent.
</details>

<details><summary>4. Why can an isolate start faster than a microVM?</summary>

An isolate is created inside a runtime process that is already running. A microVM has to boot a guest operating system kernel and then start your runtime.
</details>

<details><summary>5. A counter must be exact, with users all over the world. Is an eventually consistent edge store a good place for it?</summary>

No. Updates from different places can be lost or seen late. Use one strongly consistent owner, such as a database row updated atomically or a Durable Object.
</details>

## Watch and read

- [A Serverless Journey: AWS Lambda Under the Hood](https://www.youtube.com/watch?v=QdzV04T_kec), Holly Mesrobian and Marc Brooker, AWS re:Invent 2018. Workers, warm sandboxes and Firecracker.
- [Firecracker: Lightweight Virtualization for Serverless Applications](https://www.usenix.org/conference/nsdi20/presentation/agache), NSDI 2020. The paper behind the microVM.
- [How Workers works](https://developers.cloudflare.com/workers/reference/how-workers-works/). Isolates explained clearly.
- [Understanding the Lambda execution environment lifecycle](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html). The phases in detail.

## Sources

Checked December 2026.

- [AWS: Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html) (time, memory, concurrency, payload, CPU per memory)
- [AWS: Understanding the Lambda execution environment lifecycle](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html)
- [AWS: What is AWS Lambda?](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) (one request per environment by default)
- [AWS: Event Function scaling behavior](https://docs.aws.amazon.com/lambda/latest/dg/scaling-behavior.html) and [Understanding Lambda Event Function scaling](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html)
- [AWS: AWS Lambda standardizes billing for INIT Phase](https://aws.amazon.com/blogs/compute/aws-lambda-standardizes-billing-for-init-phase/) and [AWS Lambda pricing](https://aws.amazon.com/lambda/pricing/)
- [AWS: Improving startup performance with Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html) and [Handling uniqueness with Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-uniqueness.html)
- [AWS: How Lambda handles errors and retries with asynchronous invocation](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-error-handling.html), [Using Lambda with Amazon SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html), [Handling errors for an SQS event source in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html) and [Creating and configuring an Amazon SQS event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html)
- [AWS SAM: AWS::Serverless::Function](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html) and [AWS SAM: SQS](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-sqs.html)
- [AWS: Lambda durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html), [Using AWS Lambda with Amazon RDS](https://docs.aws.amazon.com/lambda/latest/dg/services-rds.html) and [Use Lambda recursive loop detection to prevent infinite loops](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html)
- [Cloudflare Workers: How Workers works](https://developers.cloudflare.com/workers/reference/how-workers-works/) and [Cloudflare Workers: Limits](https://developers.cloudflare.com/workers/platform/limits/)
- [Cloudflare: How KV works](https://developers.cloudflare.com/kv/concepts/how-kv-works/) and [What are Durable Objects?](https://developers.cloudflare.com/durable-objects/concepts/what-are-durable-objects/)
- [Cloudflare Workflows](https://developers.cloudflare.com/workflows/) and [Temporal: What is Temporal?](https://docs.temporal.io/temporal)
- [USENIX NSDI 2020: Firecracker](https://www.usenix.org/conference/nsdi20/presentation/agache)

_Last reviewed: 2026-12_
