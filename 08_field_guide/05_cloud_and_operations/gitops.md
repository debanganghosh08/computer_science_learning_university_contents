# GitOps with Argo CD and Flux

> Keep the description of what should be running in Git, and let a program inside the cluster keep reality matching it.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [Kubernetes](kubernetes.md), [CI/CD pipelines](ci_cd.md) | [OPS305](../../03_majors/devops_sre_platform_engineering/year_3/OPS305_configuration_management_and_gitops/README.md) |

## What it is and why it exists

Production is behaving oddly. Someone changed a setting by hand last Tuesday and nobody remembers who or why. The test environment is "the same" except for a dozen differences nobody wrote down. If the cluster were destroyed, no one could say exactly what to put back.

**GitOps** is a way of operating that answers these problems. You write the **desired state** of your system (which applications, which versions, how many copies) as files in a Git repository. A **controller** (a program running a control loop) reads those files and changes the cluster until it matches. You change production by changing Git, normally through a reviewed pull request.

The OpenGitOps project (version 1.0.0 of its principles) states four ideas. The desired state is:

1. **Declarative:** it describes the result you want, not the steps to get there.
2. **Versioned and immutable:** every version is kept and none is silently rewritten.
3. **Pulled automatically:** software agents fetch it themselves.
4. **Continuously reconciled:** the agents keep comparing it with reality and correcting the difference.

**Argo CD** and **Flux** are the two best known tools for Kubernetes. Both became graduated CNCF projects in 2022.

## How it works

### The reconcile loop

```mermaid
flowchart LR
    DEV["Developer"] -->|"pull request"| G["Config repository"]
    CI["CI pipeline: test and build image"] -->|"proposes new image digest"| G
    CI --> REG["Image registry"]
    G -->|"controller pulls"| C["Controller in the cluster"]
    C --> D{"Live state equals desired state?"}
    D -->|"No"| A["Apply the difference"]
    D -->|"Yes"| W["Wait, then check again"]
    A --> W
    W --> C
    REG -->|"nodes pull images"| K["Running workloads"]
    A --> K
```

The important change from a normal pipeline is direction. In **push** deployment, the CI system holds cluster credentials and sends changes in. In **pull** deployment, the controller inside the cluster fetches them. CI then needs only permission to write to a repository, and the powerful credentials never leave the cluster.

Two words appear everywhere:

- **Drift:** the live state no longer matches Git, for example after a manual edit.
- **Prune:** deleting live objects that were removed from Git.

### Argo CD

Argo CD has a web interface that shows each **Application** and the differences between Git and the cluster.

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: checkout
  namespace: argocd
spec:
  project: default
  source:
    repoURL: https://git.example.com/shop/deploy.git
    targetRevision: main
    path: apps/checkout/overlays/production
  destination:
    server: https://kubernetes.default.svc
    namespace: shop
  syncPolicy:
    automated:
      prune: true       # off by default
      selfHeal: true    # off by default: undo manual changes
```

Note both defaults. With automated sync alone, Argo CD applies new commits but does not delete removed objects and does not revert hand edits.

### Flux

Flux is a set of small controllers configured by Kubernetes objects. One says where the source is, another what to apply.

```yaml
apiVersion: source.toolkit.fluxcd.io/v1
kind: GitRepository
metadata:
  name: shop-deploy
  namespace: flux-system
spec:
  interval: 1m
  url: https://git.example.com/shop/deploy.git
  ref:
    branch: main
---
apiVersion: kustomize.toolkit.fluxcd.io/v1
kind: Kustomization
metadata:
  name: checkout
  namespace: flux-system
spec:
  interval: 10m          # also corrects drift on this schedule
  sourceRef:
    kind: GitRepository
    name: shop-deploy
  path: ./apps/checkout/overlays/production
  prune: true
```

### Promotion between environments

A release moves from staging to production by changing Git. A common layout keeps one folder per environment, built with Kustomize overlays or Helm values (see [Helm](helm.md)):

```text
apps/checkout/
  base/                     shared manifests
  overlays/staging/         image digest and settings for staging
  overlays/production/      image digest and settings for production
```

**Promotion** is a pull request that copies the digest tested in staging into the production folder. Folders are usually easier than one long-lived branch per environment, because branches drift apart and merges between them carry changes you did not mean to move.

Keep application source and deployment configuration in separate repositories when you can. Then a configuration change does not rebuild the code, the history of releases stays readable and write access to production can be smaller.

### Secrets

Git keeps everything forever, so **never commit a plain secret**. A Kubernetes Secret is only base64 encoded, which anyone can decode. Common options:

| Approach | What is in Git | Where the real value lives |
|---|---|---|
| External Secrets Operator | A reference by name | A secret manager, copied into the cluster |
| Sealed Secrets | Encrypted data only your cluster can open | The sealed file |
| SOPS (built into Flux) | Encrypted values | The file, with keys held elsewhere |
| CSI Secrets Store driver | A reference | A secret manager, mounted into the pod |

The Argo CD documentation recommends handling secrets on the destination cluster and advises against plugins that inject them while manifests are generated, partly because generated manifests are cached in plain text.

### Many clusters

One central controller can manage many clusters, which gives one view but concentrates powerful credentials. Or each cluster runs its own controller and pulls only its own folder, which isolates failures. Argo CD's **ApplicationSet** generates many Applications from one template, for example one per cluster.

## Worked example

Here is the core loop in plain Python. Git and the cluster are two dictionaries. Self-healing is switched on in this sample.

```python
import copy

def reconcile(git, cluster, prune=False, self_heal=True, new_commit=False):
    """One pass of the loop: make the cluster match what Git says."""
    if not (new_commit or self_heal):
        return ["drift ignored until the next commit"] if cluster != git else []
    actions = []
    for name, spec in git.items():
        if name not in cluster:
            actions.append(f"create {name}")
        elif cluster[name] != spec:
            changed = [k for k in spec if cluster[name].get(k) != spec[k]]
            actions.append(f"update {name}: " + ", ".join(f"{k} {cluster[name].get(k)} -> {spec[k]}" for k in changed))
        cluster[name] = copy.deepcopy(spec)
    for name in sorted(set(cluster) - set(git)):
        if prune:
            actions.append(f"delete {name}")
            del cluster[name]
        else:
            actions.append(f"{name} is not in Git (kept, pruning is off)")
    return actions

def step(title, **options):
    print(title)
    for line in reconcile(git, cluster, **options) or ["in sync, nothing to do"]:
        print("  " + line)

git = {"web": {"image": "web:1.4", "replicas": 3}, "worker": {"image": "worker:1.4", "replicas": 1}}
cluster = {}

step("1. first sync", new_commit=True)
step("2. no change")
cluster["web"]["replicas"] = 10
step("3. someone scales web by hand")
git["web"]["image"] = "web:1.5"
step("4. a commit upgrades web", new_commit=True)
del git["worker"]
step("5. a commit removes worker, pruning off", new_commit=True)
step("6. pruning switched on", prune=True)
git["web"]["image"] = "web:1.4"
step("7. rollback is just another commit (git revert)", new_commit=True)
```

Output:

```text
1. first sync
  create web
  create worker
2. no change
  in sync, nothing to do
3. someone scales web by hand
  update web: replicas 10 -> 3
4. a commit upgrades web
  update web: image web:1.4 -> web:1.5
5. a commit removes worker, pruning off
  worker is not in Git (kept, pruning is off)
6. pruning switched on
  delete worker
7. rollback is just another commit (git revert)
  update web: image web:1.5 -> web:1.4
```

Look at step 3. The person who scaled to 10 may have had a good reason, such as a traffic spike. The loop undid it. With self-healing, the fast way to make an emergency change is still a commit.

Real controllers compare far more than this. The API server adds default values and other controllers write fields, so deciding what counts as a difference is much of the hard work.

## Where it is used

- **Kubernetes platforms** where many teams deploy to shared clusters and the platform team wants one audited path.
- **Fleets of clusters**, such as one per region, shop or customer, that must stay alike.
- **Disaster recovery.** A new cluster plus the repository rebuilds the applications. It does not restore their data, which needs separate backups.
- **Regulated work.** The Git history shows what changed, when, and who approved it.
- **Platform components** themselves: ingress, monitoring and policy tools installed the same way as applications.

## Choices and trade-offs

| Question | Option A | Option B |
|---|---|---|
| Tool | **Argo CD:** strong web interface and app-centred view | **Flux:** small composable controllers, managed through Kubernetes objects |
| Drift | **Self-heal:** the cluster always matches | **Report only:** people decide, drift can linger |
| Delivery | **Pull:** credentials stay in the cluster | **Push from CI:** simpler to start, one less system to run |
| Layout | **One config repository:** easy to search | **One per team:** clearer ownership, more to manage |

**When not to use it.** With one small service on a single server, a deploy script or a platform-as-a-service is simpler. GitOps fits poorly with one-off jobs that must run exactly once in a certain order, and with systems that have no declarative interface.

## Common mistakes

1. **Using `kubectl edit` in an emergency and forgetting Git.** Either the change is reverted, or it survives unnoticed. Commit it.
2. **Fighting another controller.** If an autoscaler sets `replicas` and Git also sets it, they overwrite each other. Leave the field out of the manifest, or tell the tool to ignore that difference.
3. **Pruning without protection.** A wrong path or a bad merge can remove many objects. Review deletions, and protect storage and namespaces from automatic removal.
4. **Expecting one-click rollback.** Argo CD does not allow its rollback command while automated sync is on. Revert the commit.
5. **Image tags that move.** If Git says `web:latest`, Git does not say what is running. Commit digests or unique tags.
6. **Forgetting ordering and data.** A database migration is not undone by reverting YAML.

## What strong engineers know

- **"Synced" does not mean "working".** It means the objects match Git. A pod can be synced and crash in a loop. Check health, and combine GitOps with gradual rollout and alerts (Argo Rollouts and Flagger do canaries).
- **The config repository is now a production door.** Whoever can merge to it can run code in the cluster. Protect the branch, require review and limit what each Application or Kustomization may create.
- **The loop keeps running when you are not looking.** That is its value and its danger. Know how to pause reconciliation before an incident, not during one.
- **Design for Git being down.** Workloads keep running, since the cluster does not need Git to serve traffic. But you cannot change anything the normal way, so have a written break-glass procedure.
- **Render and review the real output.** A small change to a Helm chart or overlay can change many objects. Showing the final manifests diff in the pull request catches surprises that the source diff hides.

## Practice

1. **Add health (45 min).** Give each object in the sample a `healthy` flag and report "synced but unhealthy". *Done when* a bad image shows as synced and unhealthy until a revert.
2. **Fix the autoscaler fight (45 min).** Add a function that changes `replicas` between loops and make `reconcile` ignore chosen fields. *Done when* the replica count stays where the autoscaler put it while image changes still apply.
3. **Real cluster (half a day).** On a local test cluster such as kind, install Flux or Argo CD and deploy a small app from your own repository. Edit it with `kubectl` and watch. *Done when* you can show a deploy, a drift correction and a rollback by `git revert`.

## Check yourself

<details><summary>1. What is the security advantage of pull over push deployment?</summary>

The CI system does not need cluster credentials. The controller inside the cluster reads from Git, so a compromised CI job cannot call the cluster API directly. It could still propose or push bad configuration, so the repository must be protected.
</details>

<details><summary>2. You delete a manifest from Git but the object is still running. Why?</summary>

Pruning is probably off, which is the default in Argo CD's automated sync.
</details>

<details><summary>3. Why should a plain Kubernetes Secret not be committed, even to a private repository?</summary>

Base64 is encoding, not encryption. Everyone with read access, every clone and the history will hold the value.
</details>

<details><summary>4. How do you roll back a bad release?</summary>

Revert the commit that introduced it, so the controller applies the previous desired state. Changes to data or database schemas need their own plan.
</details>

<details><summary>5. Replicas keep jumping between 3 and 8. What is happening?</summary>

Two controllers own one field: the autoscaler sets 8 and the GitOps tool restores 3. Remove the field from Git or ignore it in the comparison.
</details>

## Watch and read

- [OpenGitOps](https://opengitops.dev/). The four principles on one page.
- [Argo CD: automated sync policy](https://argo-cd.readthedocs.io/en/stable/user-guide/auto_sync/). Read what prune and self-heal do before enabling them.
- [Flux: Kustomization](https://fluxcd.io/flux/components/kustomize/kustomizations/). Intervals, pruning and SOPS decryption.
- [Argo CD: secret management](https://argo-cd.readthedocs.io/en/stable/operator-manual/secret-management/). Why secrets belong on the destination cluster.

## Sources

Checked December 2026.

- [OpenGitOps principles](https://opengitops.dev/)
- [Argo CD: automated sync policy](https://argo-cd.readthedocs.io/en/stable/user-guide/auto_sync/) (prune, self-heal, rollback limit)
- [Argo CD: secret management](https://argo-cd.readthedocs.io/en/stable/operator-manual/secret-management/)
- [Flux: Kustomization](https://fluxcd.io/flux/components/kustomize/kustomizations/)
- [CNCF: Argo and Flux graduate](https://cncf.io/blog/2022/12/27/argo-and-flux-grown-up-gitops-for-cloud-native-generation)

_Last reviewed: 2026-12_
