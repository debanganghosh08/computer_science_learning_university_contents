# Kubernetes: the core ideas

> You describe what should be running, and programs inside the cluster keep working until reality matches the description.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 30 minutes | [Docker and containers](docker_and_containers.md), [Networking](../03_cs_core/networking_tcp_ip.md) | [CLD303](../../03_majors/cloud_engineering/year_3/CLD303_containers_and_kubernetes/README.md), [OV01B](../../04_overlaps/OV01_cloud_security/OV01B_kubernetes_and_container_security/README.md) |

## What it is and why it exists

You have 40 containers on 6 machines. At night one machine dies. Someone has to notice, choose other machines with enough room, start the lost containers there, and tell the load balancer the new addresses. In the morning you release a new version without dropping requests.

**Kubernetes** does this work. It is a **container orchestrator**: software that decides where containers run and keeps them running across a group of machines called a **cluster**. Google open sourced it in 2014.

The key idea is **declarative** management. You do not send commands such as "start a container on machine 3". You store a statement such as "three copies of this image should be running". Software compares that wish with the facts, again and again, and fixes the difference. This comparison is a **control loop**, the same idea as a thermostat.

The words you need first:

| Object | What it is |
|---|---|
| **Pod** | The smallest unit that runs: one or a few containers that share an IP address and can share files |
| **Node** | A machine, real or virtual, that runs pods |
| **ReplicaSet** | Keeps a set number of identical pods |
| **Deployment** | Manages ReplicaSets so you can update and roll back |
| **Service** | A stable name and address in front of a changing set of pods |
| **Namespace** | A named space inside a cluster for grouping objects and applying rules |

In December 2026 the newest release is Kubernetes 1.38, published on 16 December. The project keeps patching the recent minor releases, so check your provider's version against the releases page.

## How it works

The cluster has a **control plane** that decides, and nodes that do the work.

```mermaid
flowchart TD
    U["kubectl, CI or GitOps"] --> API["API server"]
    API <--> E["etcd: stores every object"]
    S["Scheduler"] <--> API
    CM["Controller manager"] <--> API
    subgraph N["Each node"]
        K["kubelet"] --> R["Container runtime"]
        R --> P["Pods"]
        KP["kube-proxy or the network plugin"]
    end
    K <--> API
    KP <--> API
```

- The **API server** is the front door. Every read and write goes through it, and it checks who you are and what you may do.
- **etcd** is a small, consistent database that holds the cluster's state. It uses the Raft consensus algorithm, so writes need a majority: a cluster of 3 members survives the loss of 1.
- The **scheduler** picks a node for each new pod.
- The **controller manager** runs many control loops: one for Deployments, one for nodes, one for Jobs, and so on.
- The **kubelet** is the agent on each node. It starts the containers of the pods assigned to its node and reports their health.

Nothing calls anything directly. Each part **watches** the API server and reacts. Here is what happens after `kubectl apply`:

```mermaid
sequenceDiagram
    participant You
    participant API as API server
    participant C as Controllers
    participant S as Scheduler
    participant K as kubelet
    You->>API: Deployment with 3 replicas
    API->>C: watch: a new Deployment
    C->>API: create a ReplicaSet, then 3 pods with no node
    API->>S: watch: unassigned pods
    S->>API: bind each pod to a node
    API->>K: watch: a pod for this node
    K->>K: pull the image, start the containers
    K->>API: pod is running and ready
```

The scheduler works in two steps. It **filters** out nodes that cannot take the pod (not enough unreserved CPU or memory, wrong labels, or a **taint**, a mark on a node that keeps pods away), then **scores** the rest and picks the best one.

## Worked example

**A control loop in a few lines.** The function never asks what happened. It only looks at what exists now and what should exist.

```python
desired, pods, serial = 3, {}, 0

def reconcile():
    global serial
    actions = []
    for name in [n for n, healthy in pods.items() if not healthy]:
        del pods[name]
        actions.append(f"delete {name}")
    while len(pods) < desired:
        serial += 1
        pods[f"web-{serial}"] = True
        actions.append(f"create web-{serial}")
    while len(pods) > desired:
        name = list(pods)[-1]
        del pods[name]
        actions.append(f"delete {name}")
    return ", ".join(actions) or "nothing to do"

print("start:        ", reconcile())
print("again:        ", reconcile())
pods["web-2"] = False
print("web-2 crashed:", reconcile())
del pods["web-1"], pods["web-3"]                 # a node disappeared with two pods
print("node lost:    ", reconcile())
desired = 1
print("scale to 1:   ", reconcile())
```

Output:

```text
start:         create web-1, create web-2, create web-3
again:         nothing to do
web-2 crashed: delete web-2, create web-4
node lost:     create web-5, create web-6
scale to 1:    delete web-6, delete web-5
```

Running it twice is harmless. That property makes the system survive missed events and restarts.

**Scheduling is bin packing.** The scheduler places pods by what they **request**, one whole pod on one node:

```python
nodes = {"node-a": [4000, 8192], "node-b": [4000, 8192]}     # free CPU (millicores), free MiB
pods = [("api", 2500, 2048), ("web", 2500, 2048), ("worker", 2500, 2048), ("cron", 500, 512)]

for name, cpu, mem in pods:
    fits = [n for n, (c, m) in nodes.items() if c >= cpu and m >= mem]          # filter
    if not fits:
        print(f"{name}: Pending (free CPU per node: {[c for c, _ in nodes.values()]})")
        continue
    best = max(fits, key=lambda n: nodes[n][0] / 4000 + nodes[n][1] / 8192)     # score
    nodes[best][0] -= cpu
    nodes[best][1] -= mem
    print(f"{name}: {best}")
```

Output:

```text
api: node-a
web: node-b
worker: Pending (free CPU per node: [1500, 1500])
cron: node-a
```

The cluster has 3,000 millicores free, but no single node has 2,500. A total on a dashboard does not tell you whether the next pod will fit.

**A rolling update** replaces pods a few at a time. Two settings control it, both 25% by default: `maxSurge`, how many extra pods may exist (rounded up), and `maxUnavailable`, how many may be missing (rounded down).

```python
from math import ceil, floor

def rollout(replicas, new_version_works):
    surge, unavailable = ceil(replicas * 0.25), floor(replicas * 0.25)
    old, ready, starting = replicas, 0, 0
    while old or ready < replicas:
        create = min(replicas - ready - starting, replicas + surge - (old + ready + starting))
        starting += create
        if new_version_works:
            ready, starting = ready + starting, 0
        remove = max(0, min(old, old + ready - (replicas - unavailable)))
        old -= remove
        print(f"  old={old} new ready={ready} new not ready={starting}")
        if not create and not remove:
            print("  stalled: old pods keep serving")
            return

print("good release")
rollout(4, True)
print("broken release")
rollout(4, False)
```

Output:

```text
good release
  old=2 new ready=1 new not ready=0
  old=0 new ready=3 new not ready=0
  old=0 new ready=4 new not ready=0
broken release
  old=3 new ready=0 new not ready=1
  old=3 new ready=0 new not ready=2
  old=3 new ready=0 new not ready=2
  stalled: old pods keep serving
```

The broken release never takes the service down, **because** pods that are not ready do not count. Without a readiness check, Kubernetes would treat them as healthy and carry on.

**The real objects.** A Deployment and a Service. To try them you need a cluster, `kubectl`, and your own image in place of the example name:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 3
  selector:
    matchLabels: {app: web}
  template:
    metadata:
      labels: {app: web}
    spec:
      containers:
      - name: web
        image: ghcr.io/example/web:1.4.0
        ports:
        - containerPort: 8000
        resources:
          requests: {cpu: 250m, memory: 256Mi}
          limits: {memory: 256Mi}
        startupProbe:
          httpGet: {path: /healthz, port: 8000}
          failureThreshold: 30
        readinessProbe:
          httpGet: {path: /ready, port: 8000}
        livenessProbe:
          httpGet: {path: /healthz, port: 8000}
---
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector: {app: web}
  ports:
  - port: 80
    targetPort: 8000
```

The Service finds pods by **label**, not by name. Other pods reach it as `web`.

**Probes** are health checks run by the kubelet:

| Probe | Question | If it fails |
|---|---|---|
| Startup | Has the app finished starting? | The container is restarted. The other probes wait until it passes |
| Readiness | Can it take traffic now? | The pod is removed from the Service. No restart |
| Liveness | Is it stuck beyond recovery? | The container is restarted |

**Requests and limits** are different things. The request is reserved and used for scheduling. The limit is a ceiling. A container at its CPU limit is slowed down (throttled). A container over its memory limit can be killed.

## Where it is used

- **Web services and APIs**, where zero-downtime releases and self-repair matter.
- **Batch and data jobs**, using the Job and CronJob objects.
- **Machine learning platforms**, which schedule training and model serving onto GPU nodes. See [MLOps](../07_ai_and_machine_learning/mlops.md).
- **Internal platforms.** Teams build their own tools on top of the Kubernetes API. See [platform engineering](platform_engineering.md).

## Choices and trade-offs

| Option | Gives you | Costs you |
|---|---|---|
| One server with Docker Compose | Very little to learn or operate | No failover to another machine |
| A managed container or serverless service | No cluster to run | Less control, tied to one cloud |
| Managed Kubernetes (EKS, GKE, AKS) | The standard API, control plane run for you | You still own upgrades, add-ons and workload security |
| Self-managed Kubernetes | Full control, runs anywhere | You run etcd, certificates and upgrades yourself |

For one small application, Kubernetes is usually more work than the problem needs. It pays off with many services, several teams, or a need for one way of working across clouds and your own hardware. See [serverless](serverless_and_edge.md) for the other direction.

## Common mistakes

1. **No resource requests.** The scheduler then places pods blindly, and they are the first to be evicted when a node runs short.
2. **A liveness probe that checks the database.** When the database slows down, every pod restarts at once and the outage gets worse.
3. **No readiness probe.** Traffic reaches a pod that is still starting, and a broken release rolls all the way out.
4. **Treating a Secret as encrypted.** By default its value is only base64 encoded in etcd. Turn on encryption at rest, limit who can read Secrets with role-based access control, or use an external secret manager.
5. **Editing live objects by hand.** The next deployment overwrites the change and nobody knows it existed. Keep manifests in Git.

**A debugging order that works** (needs `kubectl` connected to a cluster):

```bash
kubectl get pods -o wide                  # status and node
kubectl describe pod <name>               # events: the most useful lines are at the bottom
kubectl logs <name> --previous            # output of the crashed container
kubectl get events --sort-by=.lastTimestamp
kubectl get endpointslices                # does the Service have any ready pods?
kubectl rollout undo deployment/web       # go back first, investigate second
```

| Status | Usual cause |
|---|---|
| `Pending` | No node fits the requests, or a volume cannot be attached |
| `ImagePullBackOff` | Wrong image name, or no permission to pull |
| `CrashLoopBackOff` | The program keeps exiting. The wait between restarts doubles up to 5 minutes |
| `OOMKilled` | The memory limit is too low, or the program leaks |

## What strong engineers know

- **Controllers react to state, not to events.** A controller that restarts reads the current objects and carries on. When you write your own, make each step safe to repeat.
- **Deleting a pod races with removing its traffic.** The pod receives `SIGTERM` at about the same time as it is taken out of the Service, and the second change takes a moment to reach every node. Finish in-flight requests on `SIGTERM`, and a short `preStop` delay often removes the last errors during releases. The default grace period is 30 seconds.
- **Requests decide your bill, limits decide your incidents.** Nodes are bought to satisfy requests, so inflated requests waste money while the machines sit idle. Many teams set memory limit equal to request, and are careful with CPU limits because throttling shows up as unexplained latency.
- **Quality of service is chosen for you.** Pods with requests equal to limits for CPU and memory are `Guaranteed` and are evicted last under node pressure. Pods with none are `BestEffort` and go first.
- **Upgrades are a routine, not a project.** Minor releases keep coming and old APIs are removed. Teams that upgrade often do small, boring upgrades, and teams that wait do large, risky ones.

## Practice

1. **Self-repair (1 hour).** Create a local cluster with kind or minikube, apply the YAML above with any small web image (change the probe paths to ones it serves), and delete pods while watching `kubectl get pods -w`. *Done when* you can name which controller created each replacement.
2. **Break a release (1 hour).** Deploy an image tag that does not exist, watch the rollout stall, then undo it. *Done when* the service answered every request during the whole exercise.
3. **Fill a node (2 hours).** Raise requests until a pod stays `Pending`. *Done when* you can explain the reason from `kubectl describe` without guessing.
4. **Graceful shutdown (half a day).** Send steady traffic during a rolling update and count failed requests. Add `SIGTERM` handling and a `preStop` delay. *Done when* the count is zero.

## Check yourself

<details><summary>1. Why is etcd usually run with 3 or 5 members, not 4?</summary>

Writes need a majority. A group of 3 survives 1 failure and a group of 4 also survives only 1, so the fourth adds cost and no safety. A group of 5 survives 2.
</details>

<details><summary>2. A readiness probe fails on all pods of a Service. What do users see?</summary>

Errors. The Service has no ready endpoints. The pods are not restarted, because readiness does not restart anything.
</details>

<details><summary>3. The cluster has 8 free CPUs in total, yet a pod asking for 4 is Pending. How?</summary>

The free CPU is spread across nodes and no single node has 4, or the nodes that do are ruled out by labels, taints or memory.
</details>

<details><summary>4. What does <code>kubectl rollout undo</code> actually change?</summary>

It restores the pod template of an earlier ReplicaSet, which the Deployment keeps (10 by default). It does not undo database changes or changes to other objects.
</details>

<details><summary>5. The control plane is down for ten minutes. Do running pods stop?</summary>

No. The kubelets keep containers running. But nothing new is scheduled, scaled or repaired until the control plane returns.
</details>

## Watch and read

- [Kubernetes for SysAdmins](https://www.youtube.com/watch?v=HlAXp0-M6SY), Kelsey Hightower, PuppetConf 2016. The declarative model with a live demo. The commands are old, the ideas still hold.
- [Kubernetes: The Documentary, part 1](https://www.youtube.com/watch?v=BE77h7dmoQU). Why and how the project started.
- [Kubernetes documentation: Concepts](https://kubernetes.io/docs/concepts/). The reference to keep open.

## Sources

Checked December 2026.

- [Kubernetes releases](https://kubernetes.io/releases/) and [the v1.38 announcement](https://kubernetes.io/blog/2026/12/16/kubernetes-v1-38-release/)
- [Kubernetes overview](https://kubernetes.io/docs/concepts/overview/) (open sourced in 2014)
- [Cluster architecture](https://kubernetes.io/docs/concepts/architecture/) and [controllers](https://kubernetes.io/docs/concepts/architecture/controller/)
- [Scheduler](https://kubernetes.io/docs/concepts/scheduling-eviction/kube-scheduler/)
- [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) (surge, unavailable, history limit)
- [Probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/), [resource management](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), [pod QoS](https://kubernetes.io/docs/concepts/workloads/pods/pod-qos/)
- [Pod lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/) (termination, restart backoff)
- [Secrets](https://kubernetes.io/docs/concepts/configuration/secret/) (encryption at rest)
- [etcd FAQ](https://etcd.io/docs/v3.6/faq/) (quorum)

_Last reviewed: 2026-12_
