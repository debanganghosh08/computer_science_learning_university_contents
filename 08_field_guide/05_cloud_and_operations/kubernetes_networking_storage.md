# Kubernetes in depth: networking, storage and scaling

> Pods come and go, so Kubernetes adds stable things around them: names for traffic, claims for disks, and loops that change how many pods and machines there are.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L3 → L4 | 30 minutes | [Kubernetes core ideas](kubernetes.md), [Cloud networking](cloud_networking.md) | [CLD303](../../03_majors/cloud_engineering/year_3/CLD303_containers_and_kubernetes/README.md), [CLD304](../../03_majors/cloud_engineering/year_3/CLD304_cloud_networking_vpcs_dns_load_balancing/README.md) |

## What it is and why it exists

A pod gets an IP address, but the pod may be replaced in a minute, with a different address. Its local files disappear with it. And the three copies that were enough this morning may not be enough at 8 p.m.

Keeping pods running (see the [core ideas](kubernetes.md)) is only the start. Real applications also need traffic to find pods, data to outlive them, capacity to follow demand, and sometimes new object types.

## How it works

### The network model

Kubernetes makes a simple promise: every pod gets its own IP address, and pods can reach each other directly, without address translation. Kubernetes does not build that network itself. A **CNI** (Container Network Interface) plugin does, such as Calico, Cilium or Flannel. The choice matters for speed, features and whether firewall rules are enforced at all.

A **Service** puts a stable virtual address in front of the pods that match a label. The list of ready pod addresses is kept in **EndpointSlices** (the older Endpoints object is deprecated). On each node, `kube-proxy` or the network plugin turns that list into packet-forwarding rules.

| Service type | Reachable from | Use it for |
|---|---|---|
| `ClusterIP` (default) | Inside the cluster | Service to service calls |
| `NodePort` | A port on every node | Testing, or behind your own load balancer |
| `LoadBalancer` | A load balancer your cloud creates | Exposing one service to the outside |
| `ExternalName` | A DNS alias | Pointing a cluster name at an outside host |
| Headless (`clusterIP: None`) | DNS returns the pod addresses | Databases, where clients choose a specific member |

For many HTTP services you want one entry point that routes by host name and path. The old object for this is **Ingress**. It still works, but its API is frozen, and the popular `ingress-nginx` controller was retired in March 2026. New work should use the **Gateway API**, which splits the job by role:

```mermaid
flowchart LR
    U["User"] --> LB["Load balancer"]
    LB --> G["Gateway (owned by the platform team)"]
    G --> R["HTTPRoute (owned by the app team)"]
    R --> S["Service"]
    S --> P1["Pod"]
    S --> P2["Pod"]
```

A `GatewayClass` names the software that implements gateways, a `Gateway` is a listener on ports and certificates, and an `HTTPRoute` holds the routing rules. Weights in a route give you a **canary release**: a small share of traffic goes to the new version first. This route needs a cluster with the Gateway API definitions, a gateway controller and the two Services installed:

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: shop
spec:
  parentRefs: [{name: public-gateway}]
  hostnames: [shop.example.com]
  rules:
  - matches: [{path: {type: PathPrefix, value: /api}}]
    backendRefs:
    - {name: api-v1, port: 80, weight: 90}
    - {name: api-v2, port: 80, weight: 10}
```

**DNS** inside the cluster gives every Service a name of the form `service.namespace.svc.cluster.local`. Pods can use short names because their resolver tries a list of suffixes.

### Who may talk to whom

By default, every pod accepts every connection. A **NetworkPolicy** changes that. Once any policy selects a pod for incoming traffic, only what some policy allows gets in. Policies only add permissions; there is no "deny" rule to order. The usual pattern is to deny everything, then allow what is needed (needs a cluster whose network plugin enforces policies):

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: {name: default-deny, namespace: shop}
spec:
  podSelector: {}
  policyTypes: [Ingress]
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: {name: api-to-db, namespace: shop}
spec:
  podSelector: {matchLabels: {app: db}}
  ingress:
  - from: [{podSelector: {matchLabels: {app: api}}}]
    ports: [{protocol: TCP, port: 5432}]
```

A policy does nothing if the network plugin does not support it, and you get no error. Always test that a forbidden connection really fails.

### Storage

A pod's own files are temporary. For data that must survive, there are three objects:

```mermaid
flowchart LR
    Pod["Pod mounts a claim"] --> PVC["PersistentVolumeClaim: I need 20 GiB"]
    PVC --> SC["StorageClass: what kind of disk"]
    SC --> D["CSI driver creates the disk"]
    D --> PV["PersistentVolume: the real disk"]
    PVC -.->|"bound to"| PV
```

**CSI** (Container Storage Interface) is the plugin standard for storage. Two settings decide whether you keep your data:

- **Reclaim policy.** `Delete` destroys the disk when the claim is deleted, and it is the default for dynamically created volumes. `Retain` keeps it.
- **Access mode.** `ReadWriteOnce` means one **node** can mount it for writing, so two pods on that node can both use it. `ReadWriteOncePod` means one pod only. `ReadWriteMany` needs storage that supports shared access.

A **StatefulSet** is for programs whose copies are not interchangeable, such as database members. Its pods get fixed names (`db-0`, `db-1`, `db-2`), stable DNS names, and each keeps its own claim when it is rescheduled. By default they start in order. Deleting or shrinking a StatefulSet does not delete the volumes.

```yaml
apiVersion: apps/v1
kind: StatefulSet
metadata: {name: db}
spec:
  serviceName: db
  replicas: 3
  selector: {matchLabels: {app: db}}
  template:
    metadata: {labels: {app: db}}
    spec:
      containers:
      - name: db
        image: postgres:18
        env:
        - name: POSTGRES_PASSWORD
          valueFrom: {secretKeyRef: {name: db-secret, key: password}}
        volumeMounts: [{name: data, mountPath: /var/lib/postgresql}]
  volumeClaimTemplates:
  - metadata: {name: data}
    spec:
      accessModes: [ReadWriteOnce]
      resources: {requests: {storage: 20Gi}}
```

To run it you need a cluster with a default StorageClass, a headless Service named `db` and a Secret named `db-secret`. Note what it does **not** do: these are three separate PostgreSQL servers. Replication and failover are the application's job, or an operator's.

### Scaling

| Autoscaler | Changes | Watch out for |
|---|---|---|
| Horizontal (HPA) | Number of pods | Needs resource requests to compute utilisation |
| Vertical (VPA), an add-on | CPU and memory requests of pods | Some update modes evict pods |
| Node autoscaler (Cluster Autoscaler or Karpenter) | Number of machines | Reacts to requests, not to real usage |

The HPA checks its metrics every 15 seconds by default and applies one formula: `desired = ceil(current replicas × current value / target value)`. If the ratio is within 10% of 1, it does nothing. Before scaling down, it takes the highest recommendation of the last 5 minutes, so a short dip does not remove pods you will need again. This manifest needs a Deployment named `api` with CPU requests, and a metrics source such as metrics-server:

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata: {name: api}
spec:
  scaleTargetRef: {apiVersion: apps/v1, kind: Deployment, name: api}
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target: {type: Utilization, averageUtilization: 60}
```

With external or object metrics, such as queue length, the HPA can also scale to zero. This is a beta feature, on by default since Kubernetes 1.37. CPU cannot do this, because there is nothing to measure when no pod runs.

Changing a running pod's CPU and memory **in place**, without recreating it, has been a stable feature since Kubernetes 1.35. It gives the vertical autoscaler a gentler option than eviction. Do not let HPA and VPA both act on the same CPU or memory metric.

The two layers work together: the HPA asks for more pods, some cannot be placed and stay `Pending`, and the node autoscaler adds machines for them.

### Extending the API

A **CustomResourceDefinition (CRD)** adds a new object type, such as `PostgresCluster`. A CRD alone only stores data. An **operator** is a controller that watches those objects and does the work a human expert would do: create members, take backups, fail over.

## Worked example

**The HPA rule, with its safety margins.** Each reading is the average CPU as a percentage of the request, here one per minute (example numbers):

```python
from math import ceil

def recommend(replicas, value, target=60, low=2, high=10):
    ratio = value / target
    if abs(ratio - 1) <= 0.10:            # within tolerance: leave it alone
        return replicas
    return min(high, max(low, ceil(replicas * ratio)))

replicas, history = 3, []
for minute, cpu in enumerate([90, 63, 150, 40, 40, 40, 40, 40]):
    history.append(recommend(replicas, cpu))
    wanted = history[-1]
    # up at once; down only to the highest recommendation of the last 5 minutes
    new = wanted if wanted > replicas else min(replicas, max(history[-5:]))
    print(f"minute {minute}: cpu {cpu:>3}%  replicas {replicas} -> {new}")
    replicas = new
```

Output:

```text
minute 0: cpu  90%  replicas 3 -> 5
minute 1: cpu  63%  replicas 5 -> 5
minute 2: cpu 150%  replicas 5 -> 10
minute 3: cpu  40%  replicas 10 -> 10
minute 4: cpu  40%  replicas 10 -> 10
minute 5: cpu  40%  replicas 10 -> 10
minute 6: cpu  40%  replicas 10 -> 10
minute 7: cpu  40%  replicas 10 -> 7
```

Up is fast and down is slow, on purpose. The cap of 10 also hid demand at minute 2, where the formula asked for 13.

**Why one outside call can cost four DNS lookups.** Pods are configured with `ndots:5`: a name with fewer than five dots is first tried with each cluster suffix.

```python
SEARCH = ["shop.svc.cluster.local", "svc.cluster.local", "cluster.local"]
RECORDS = {"db.shop.svc.cluster.local", "cache.infra.svc.cluster.local", "api.example.com"}

def lookups(name):
    if name.endswith("."):                       # already complete
        return [name[:-1]]
    with_suffix = [f"{name}.{suffix}" for suffix in SEARCH]
    return [name] + with_suffix if name.count(".") >= 5 else with_suffix + [name]

for name in ["db", "cache.infra", "api.example.com", "api.example.com."]:
    for tries, query in enumerate(lookups(name), 1):
        if query in RECORDS:
            print(f"{name!r:20} {tries} lookup(s) -> {query}")
            break
```

Output:

```text
'db'                 1 lookup(s) -> db.shop.svc.cluster.local
'cache.infra'        2 lookup(s) -> cache.infra.svc.cluster.local
'api.example.com'    4 lookup(s) -> api.example.com
'api.example.com.'   1 lookup(s) -> api.example.com
```

A trailing dot, or a lower `ndots` in the pod's DNS settings, removes the wasted queries. In practice the count is often doubled, because resolvers ask for both IPv4 and IPv6 addresses.

## Where it is used

- **Public web applications:** a Gateway in front, ClusterIP Services behind, an HPA on each tier.
- **Queue workers:** scaled on queue length, down to zero when idle.
- **Shared clusters:** default-deny policies keep one team's pods away from another's.
- **Databases and brokers:** StatefulSets managed by an operator.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| One `LoadBalancer` per service | Simple and independent | A cloud load balancer to pay for, each time |
| One Gateway for many services | Shared entry, TLS and routing rules | A shared part whose failure affects everyone |
| Database inside the cluster | One way to deploy everything | You own backups, upgrades and recovery drills |
| Managed database outside | The provider does much of that work | Cost, and a tie to the provider |
| Scaling on CPU | Works with no extra setup | A poor signal for services that wait on input and output |
| Scaling on requests or queue length | Follows real demand | Needs a metrics pipeline, see [Prometheus](prometheus.md) |

## Common mistakes

1. **Assuming namespaces isolate the network.** They do not. Without a NetworkPolicy, a pod in any namespace can connect to your database.
2. **A default-deny egress policy that forgets DNS.** Every connection then fails at the name lookup. Allow traffic to the cluster DNS service.
3. **Deleting a claim to "clean up".** With the `Delete` reclaim policy the disk and its data are gone. Use `Retain` for anything valuable, and keep backups outside the cluster.
4. **An HPA with no requests set.** It has nothing to divide by, so it takes no action.
5. **Fixed `replicas` in the manifest alongside an HPA.** Each deployment resets the count and fights the autoscaler.
6. **Old kube-proxy settings.** The IPVS mode is scheduled for removal. Plan the move to `nftables` mode.

## What strong engineers know

- **A Service balances connections, not requests.** Long-lived HTTP/2 or gRPC connections stick to one pod, so one pod can be busy while the others idle. Balance at the request level with a gateway, a service mesh or client-side balancing.
- **Autoscaling is slower than traffic.** Noticing, scheduling, pulling an image, starting and passing readiness all take time, and a new node takes longer. Keep spare capacity for spikes and make images small and start-up fast.
- **Volumes have a location.** A cloud disk usually lives in one **availability zone** (a separate data centre area inside a cloud region), so its pod can only run there. Use a StorageClass with `volumeBindingMode: WaitForFirstConsumer`, so the disk is created where the pod is scheduled, and spread stateful members across zones deliberately.
- **A snapshot is not a backup until you have restored it.** Disk snapshots taken while a database is writing may need recovery steps. Practise the restore, and time it.
- **Every operator and CRD is software you now depend on.** It has its own bugs, permissions and upgrade rules, and it often holds wide access. Install few, and read what each one is allowed to do.

## Practice

1. **Trace a request (1 hour).** In a local cluster, call a Service by name from another pod and read its EndpointSlice. Delete a pod and read it again. *Done when* you can draw the path from name to pod.
2. **Lock it down (2 hours).** Use a cluster whose network plugin enforces policies, and apply default-deny plus the minimum allow rules. *Done when* the allowed call works, a forbidden one times out, and DNS still resolves.
3. **Survive deletion (2 hours).** Run the StatefulSet, write a row in `db-0`, delete the pod, and read the row again. *Done when* the data is still there and you can say why.
4. **Watch it scale (half a day).** Add an HPA to a CPU-heavy service and generate load against your own cluster. *Done when* you can explain every change in replica count using the formula.

## Check yourself

<details><summary>1. Why does a headless Service exist if a normal Service already load balances?</summary>

Some clients must reach a particular member, such as a database primary. A headless Service returns the pod addresses, and with a StatefulSet each member has its own name.
</details>

<details><summary>2. An HPA has a 50% CPU target, 4 replicas and an average of 80%. What does it ask for?</summary>

ceil(4 × 80 / 50) = ceil(6.4) = 7.
</details>

<details><summary>3. You apply a NetworkPolicy and nothing changes. Name two likely reasons.</summary>

The network plugin does not enforce policies, or the selector matches no pods (a wrong label or namespace). A third: another policy already allows the traffic, since permissions add up.
</details>

<details><summary>4. Why can a pod be Pending after its node fails, though other nodes are free?</summary>

Its volume may be tied to the failed node's zone, or the cloud may still consider the disk attached to the old node.
</details>

<details><summary>5. What is the difference between a CRD and an operator?</summary>

The CRD defines a new kind of object that the API can store. The operator is the running program that reads those objects and acts on them.
</details>

## Watch and read

- [Services, load balancing and networking](https://kubernetes.io/docs/concepts/services-networking/). The official chapter.
- [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/). Roles, kinds and examples.
- [Kubernetes for SysAdmins](https://www.youtube.com/watch?v=HlAXp0-M6SY), Kelsey Hightower, PuppetConf 2016. Useful for seeing how extending the API with your own automation works.

## Sources

Checked December 2026.

- [Services](https://kubernetes.io/docs/concepts/services-networking/service/), [DNS for Services and Pods](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/), [network policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
- [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/) (frozen), [ingress-nginx retirement](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/), [Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/)
- [Scheduling the removal of the kube-proxy IPVS backend](https://kubernetes.io/blog/2026/11/16/ipvs-removal/)
- [Persistent volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/), [storage classes](https://kubernetes.io/docs/concepts/storage/storage-classes/), [StatefulSets](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/)
- [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/), [Vertical Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/vertical-pod-autoscale/), [VPA known limitations](https://github.com/kubernetes/autoscaler/blob/master/vertical-pod-autoscaler/docs/known-limitations.md)
- [In-place pod resize graduates to stable](https://kubernetes.io/blog/2025/12/19/kubernetes-v1-35-in-place-pod-resize-ga/), [node autoscaling](https://kubernetes.io/docs/concepts/cluster-administration/node-autoscaling/)
- [Operator pattern](https://kubernetes.io/docs/concepts/extend-kubernetes/operator/)

_Last reviewed: 2026-12_
