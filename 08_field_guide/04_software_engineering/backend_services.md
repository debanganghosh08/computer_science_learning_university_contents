# Building a backend service

> A program that waits for requests, applies the rules, stores the results and keeps doing so while things around it fail.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [DNS, HTTP and TLS](../03_cs_core/dns_http_tls.md), [API design](api_design.md), [Relational databases](../03_cs_core/relational_databases.md) | [BE302](../../03_majors/backend_engineering/year_3/BE302_backend_frameworks_and_service_internals/README.md), [BE305](../../03_majors/backend_engineering/year_3/BE305_authentication_authorization_and_backend/README.md) |

## What it is and why it exists

A **backend service** is a long-running program that other programs call over a network. The app on a phone shows buttons and lists. The service behind it decides who may see what, checks the input, writes to the database and calls other services.

It exists because some things cannot be trusted to the user's device. The price of an item, the balance of a wallet and the list of who may read a file must be decided on a machine you control.

Writing a function that returns the right answer is the easy part. A service also has to start safely, reject bad input, explain what it did, survive a slow database and stop without losing work.

## How it works

Every request travels through the same stages.

```mermaid
flowchart LR
    A["Request arrives"] --> B["Proxy or load balancer: TLS, routing"]
    B --> C["Server: parse HTTP"]
    C --> D["Middleware: request id, authentication, rate limit"]
    D --> E["Handler: validate input"]
    E --> F["Domain logic: the business rules"]
    F --> G["Data access: database, cache, other services"]
    G --> H["Response, log line, metrics"]
```

**Middleware** is code that runs around every handler, so that each handler does not repeat it.

Keep three **layers** apart:

| Layer | Knows about | Does not know about |
|---|---|---|
| Transport | HTTP paths, headers, status codes | Business rules |
| Domain | Rules such as "a note has an owner" | HTTP and SQL |
| Data access | Queries, connections, transactions | Status codes |

The benefit is practical. You can test the rules without a network, change the web framework without rewriting them, and call the same rule from a background job.

**Validation** happens at the edge. Treat every incoming value as untrusted: check its type, length and allowed range, and reject what you do not expect. After that point, the inner code can assume clean data.

**Configuration** is whatever differs between your laptop, the test system and production: addresses, limits, feature switches and secrets. The Twelve-Factor App method advises keeping it in environment variables, outside the code. Read it once at start-up and stop with a clear message if something is missing. A service that starts and then fails on the first real request is much harder to fix.

## Worked example

A small notes service in standard-library Python. The handler is an ordinary function, so the tests call it directly and no port is opened.

```python
import json
from dataclasses import dataclass, field

# ---- configuration: read once, checked at start-up --------------------------
def load_config(env):
    limit = int(env.get("MAX_NOTE_LENGTH", "100"))
    if limit <= 0:
        raise ValueError("MAX_NOTE_LENGTH must be positive")
    return {"max_length": limit}

# ---- domain: the rules, with no HTTP in sight -------------------------------
class Notes:
    def __init__(self):
        self.rows = {}                                   # a real service uses a database here

    def add(self, owner, text):
        note_id = len(self.rows) + 1
        self.rows[note_id] = {"id": note_id, "owner": owner, "text": text}
        return self.rows[note_id]

# ---- transport: turn a request into a call, and the result into a reply -----
@dataclass
class Request:
    method: str
    path: str
    body: str = ""
    user: str = ""                                       # set by authentication before we get here
    headers: dict = field(default_factory=dict)

def validate(body, max_length):
    try:
        data = json.loads(body)
    except ValueError:
        return None, "body is not valid JSON"
    text = data.get("text") if isinstance(data, dict) else None
    if not isinstance(text, str) or not text.strip():
        return None, "text is required"
    if len(text) > max_length:
        return None, f"text is longer than {max_length} characters"
    return text.strip(), None

def route(request, notes, config):
    if request.path == "/healthz":
        return 200, {"status": "ok"}
    if request.path != "/notes" or request.method != "POST":
        return 404, {"title": "Not found"}
    if not request.user:
        return 401, {"title": "Sign in first"}
    text, problem = validate(request.body, config["max_length"])
    if problem:
        return 422, {"title": problem}
    return 201, notes.add(request.user, text)

def handle(request, notes, config, log):
    request_id = request.headers.get("x-request-id", "local")
    try:
        status, body = route(request, notes, config)
    except Exception as error:                           # last line of defence
        log({"level": "error", "request_id": request_id, "error": type(error).__name__})
        status, body = 500, {"title": "Internal error"}  # no internals in the reply
    log({"level": "info", "request_id": request_id, "method": request.method,
         "path": request.path, "status": status})
    return status, body

# ---- tests: call the function, no port and no network ------------------------
def post(body, user="asha"):
    return Request("POST", "/notes", body, user)

config = load_config({"MAX_NOTE_LENGTH": "20"})
quiet = lambda entry: None

assert handle(post('{"text": " buy milk "}'), Notes(), config, quiet) == (201, {"id": 1, "owner": "asha", "text": "buy milk"})
assert handle(post('{"text": ""}'), Notes(), config, quiet)[0] == 422
assert handle(post('[1, 2]'), Notes(), config, quiet)[0] == 422
assert handle(post('{"text": "' + "x" * 21 + '"}'), Notes(), config, quiet)[0] == 422
assert handle(post('{"text": "hi"}', user=""), Notes(), config, quiet)[0] == 401
assert handle(post('{"text": "hi"}'), None, config, quiet) == (500, {"title": "Internal error"})
print("6 tests passed")

lines = []
handle(Request("POST", "/notes", "{oops", "asha", {"x-request-id": "r-7"}), Notes(), config, lines.append)
for entry in lines:
    print(json.dumps(entry))
```

Output:

```text
6 tests passed
{"level": "info", "request_id": "r-7", "method": "POST", "path": "/notes", "status": 422}
```

Notice four choices. `notes`, `config` and `log` are passed in, so a test can replace any of them. The owner of a note comes from authentication and never from the request body. An unexpected error returns a plain message, while the detail goes to the log. And the log line is structured (JSON), so a machine can filter it by status or request id.

To serve this over HTTP, a thin adapter reads the request and calls `handle`. Python's `http.server` module is fine for learning, but its own documentation says it is not recommended for production.

### Stopping without losing work

Services are stopped all the time: every deployment, scale-down and host repair. The platform usually sends the `SIGTERM` signal first, waits, and then kills the process. A **graceful shutdown** uses that wait well.

```python
import signal
from collections import deque

stopping = False

def on_sigterm(signum, frame):
    global stopping
    stopping = True                      # only set a flag; do the work in the main flow

signal.signal(signal.SIGTERM, on_sigterm)

waiting = deque(["job-1", "job-2", "job-3", "job-4"])
finished = []

while waiting and not stopping:
    job = waiting.popleft()
    if job == "job-2":
        signal.raise_signal(signal.SIGTERM)      # the platform asks us to stop, mid-job
    finished.append(job)                         # the job in hand still completes

print("finished:      ", finished)
print("left for others:", list(waiting))
```

Output:

```text
finished:       ['job-1', 'job-2']
left for others: ['job-3', 'job-4']
```

For an HTTP service the order is the same idea:

```mermaid
sequenceDiagram
    participant P as Platform
    participant L as Load balancer
    participant S as Service
    P->>L: stop sending new requests to this copy
    P->>S: SIGTERM
    S->>S: stop accepting, finish requests in progress
    S->>S: flush logs, close database connections
    S-->>P: process exits
    Note over P,S: If the grace period ends first, the process is killed
```

In Kubernetes the default grace period is 30 seconds. Removing the pod from the load balancer happens in parallel with the signal, so a few requests can still arrive. Many teams keep serving for a few seconds before they close.

### Health checks

| Check | Question | If it fails | Should it test the database? |
|---|---|---|---|
| Liveness | Is this process stuck? | Restart it | No |
| Readiness | Can it take traffic now? | Stop sending traffic | Only what this copy cannot work without, and with care |
| Startup | Has it finished starting? | Keep waiting before other checks | As needed |

If the liveness check calls the database and the database slows down, the platform restarts every copy at once. You have turned a slow database into a full outage.

## Where it is used

- **Web and mobile products.** Almost every screen that shows personal data is answered by a backend service.
- **Internal services.** Larger companies split features such as payments, search and notifications into separate services.
- **Background workers.** The same layers apply when the input is a queue message instead of an HTTP request. See [Queues and events](queues_and_events.md).
- **Very high volume.** In a 2015 talk, a Cloudflare engineer described handling about 4 million log lines a second. At that scale even logging is a system that needs design.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| A large framework (Django, Spring, Rails) | Authentication, data access and admin tools already built | Conventions to learn, and behaviour you did not write |
| A small framework (FastAPI, Express, Gin) | Freedom and less code to read | You assemble the missing parts and own the choices |
| One thread per request | Simple code that reads top to bottom | Each waiting request holds a thread |
| Async event loop | Many waiting requests on one thread | One blocking call stalls all of them |
| One deployable application | Easy to run, test and change | Teams share a release, and one leak affects everything |
| Several services | Independent releases and scaling | Network failures, tracing and more operations work |

For a first service, a well-organised single application with a relational database is a strong default. Clear layers inside it make later splitting possible.

## Common mistakes

1. **No timeouts on outgoing calls.** Many libraries wait a very long time by default. One slow dependency then fills every worker, and your service is down too.
2. **Secrets in the code or in logs.** Source history keeps them for years. Never log passwords, tokens or full card numbers.
3. **Trusting the client.** A hidden form field, a disabled button and a mobile app check nothing. The server must check everything.
4. **Building SQL by joining strings.** Use parameters, as in `db.execute("... WHERE id = ?", (note_id,))`, so input is never read as code.
5. **Opening a new database connection for every request.** Use a **connection pool**, and set its size with the database's limit in mind: ten copies with 50 connections each is 500.
6. **Retrying everything.** A retry of a request that is not idempotent can repeat its effect, and retries at several layers multiply into a flood.

Mistakes 2 to 4 are security faults. Test for them only on your own systems or with **written permission**. PortSwigger Web Security Academy and OWASP Juice Shop are legal places to practise.

## What strong engineers know

- **The timeout budget is one budget.** If the user waits at most 3 seconds, the calls inside must share it. Pass the remaining time downwards, so a deep call does not keep working on an answer nobody will read.
- **Overload is handled by refusing early.** When work arrives faster than you finish it, queues grow and every request becomes slow. Limit how much is in progress and answer 503 quickly, so the requests you do accept still succeed.
- **You debug production from what you logged yesterday.** Put a request id on every line and pass it to the services you call. Without it, you cannot follow one user's failure across machines.
- **Deployments mean two versions run together.** Database changes must work with both: add a column, deploy code that writes it, fill old rows, and only then remove the old one.
- **Every unbounded thing eventually breaks.** A list in memory, a retry count, a queue, a log file, a result set. Give each a limit when you write it, and decide what happens at the limit.

## Practice

1. **Add a feature through the layers (1 hour).** Add `GET /notes/{id}` to the sample. *Done when* a test shows that one user cannot read another user's note and gets 404.
2. **Store it properly (2 hours).** Replace the dictionary with `sqlite3` behind the same `add` method. *Done when* the existing six tests pass unchanged and no SQL appears outside the data layer.
3. **Shed load (1 hour).** Refuse new work with 503 when more than five requests are in progress. *Done when* a test proves the sixth is refused and a later one succeeds.

## Check yourself

<details><summary>1. Why should validation sit at the edge and not deep in the business code?</summary>

Bad input is rejected once, early and with a useful message, and the inner code can rely on its types and limits. Rules that are truly business rules still belong in the domain layer.
</details>

<details><summary>2. A service is healthy, but every request times out on the database. What should liveness report?</summary>

Healthy. Restarting the process will not fix the database, and restarting all copies makes recovery harder. Handle it with timeouts, clear errors and possibly readiness.
</details>

<details><summary>3. Why pass the clock, the database and the logger into a function instead of using globals?</summary>

A test can then supply controlled versions, so it is fast and repeatable. It also makes the function's dependencies visible.
</details>

<details><summary>4. What happens to requests in progress if the service exits on SIGTERM at once?</summary>

Clients get broken connections and cannot tell whether their action happened. Finish what is in progress, within the grace period.
</details>

<details><summary>5. Your service returns the database error text to the client. Why is that a problem?</summary>

It can reveal table names, queries or versions that help an attacker, and it means nothing to an honest caller. Log the detail and return a general message with a request id.
</details>

## Watch and read

- [I got 10 trillion problems, but logging ain't one](https://www.youtube.com/watch?v=LA-gNoxSLCE), John Graham-Cumming, dotScale 2015. What logging looks like at very large volume.
- [The Twelve-Factor App: Config](https://12factor.net/config). One page from a short set of rules for services that are easy to deploy.
- [Kubernetes: Pod lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/). Probes and shutdown, from the source.

## Sources

Checked December 2026.

- [The Twelve-Factor App: Config](https://12factor.net/config)
- [Python documentation: http.server](https://docs.python.org/3/library/http.server.html) (the production warning)
- [Python documentation: signal](https://docs.python.org/3/library/signal.html)
- [Kubernetes documentation: Pod lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/) (SIGTERM, 30 second default grace period, probes)
- [Kubernetes documentation: Pod termination](https://kubernetes.io/docs/concepts/workloads/pods/pod-termination/) (removal from endpoints happens alongside shutdown)
- [Amazon Builders' Library: Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- [John Graham-Cumming, dotScale 2015](https://www.youtube.com/watch?v=LA-gNoxSLCE) (log line volume)

_Last reviewed: 2026-12_
