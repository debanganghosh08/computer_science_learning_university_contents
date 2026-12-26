# Helm: packaging Kubernetes applications

> Helm turns a folder of templates and a file of settings into Kubernetes objects, and remembers each release so you can go back.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 20 minutes | [Kubernetes core ideas](kubernetes.md) | [CLD303](../../03_majors/cloud_engineering/year_3/CLD303_containers_and_kubernetes/README.md), [OPS305](../../03_majors/devops_sre_platform_engineering/year_3/OPS305_configuration_management_and_gitops/README.md) |

## What it is and why it exists

One application on Kubernetes needs a Deployment, a Service, a ConfigMap, a route, an autoscaler and more. You need them again for staging and production, with small differences. Copying the YAML files means three copies that slowly drift apart.

**Helm** is a package manager for Kubernetes. It has three words worth learning first:

- A **chart** is the package: templates plus default settings.
- **Values** are the settings you supply to change those defaults.
- A **release** is one installed copy of a chart in a cluster. You can install the same chart many times under different names.

The usual analogy is `apt` or `npm`: `helm install` for a database gives you a working set of objects without writing them yourself.

The current major version is **Helm 4**, released in November 2025; 4.3.3 was published in December 2026. Helm 3 is at the end of its life: its final feature release was in September 2026, and security fixes stop on 10 February 2027.

## How it works

A chart is a folder with a fixed layout:

```text
web/
  Chart.yaml            name, version, dependencies
  values.yaml           default settings
  values.schema.json    optional: rules the settings must obey
  templates/            Kubernetes objects with placeholders
    deployment.yaml
    service.yaml
    configmap.yaml
    _helpers.tpl        shared snippets, produces no object itself
    NOTES.txt           text shown after install
  charts/               dependencies (subcharts)
  crds/                 custom resource definitions
```

```mermaid
flowchart LR
    V["values.yaml, your -f files, --set"] --> M["Merged values"]
    C["Chart templates"] --> T["Template engine (on your machine or CI)"]
    M --> T
    T --> Y["Plain Kubernetes YAML"]
    Y --> API["API server"]
    API --> S["Release record stored as a Secret in the namespace"]
```

Helm runs on the client side. There is no Helm server inside the cluster: it renders YAML, sends it to the API server with your permissions, and saves a record of the release.

**Templates** use Go's template language with extra functions. This is `templates/deployment.yaml` from the chart above:

```gotemplate
apiVersion: apps/v1
kind: Deployment
metadata:
  name: {{ include "web.fullname" . }}
spec:
  replicas: {{ .Values.replicaCount }}
  selector:
    matchLabels: {app: {{ include "web.fullname" . }}}
  template:
    metadata:
      labels: {app: {{ include "web.fullname" . }}}
      annotations:
        checksum/config: {{ include (print $.Template.BasePath "/configmap.yaml") . | sha256sum }}
    spec:
      containers:
      - name: web
        image: "{{ .Values.image.repository }}:{{ .Values.image.tag | default .Chart.AppVersion }}"
        resources:
          {{- toYaml .Values.resources | nindent 10 }}
```

The helper it calls:

```gotemplate
{{- define "web.fullname" -}}
{{- printf "%s-%s" .Release.Name .Chart.Name | trunc 63 | trimSuffix "-" -}}
{{- end -}}
```

`.Values` holds the merged settings, `.Release` describes this installation, and `.Chart` comes from `Chart.yaml`. `nindent 10` matters because the output is text: indentation must be right for the result to be valid YAML.

**Values are merged in layers.** From weakest to strongest: the chart's `values.yaml`, a parent chart's values, your `-f` files (the right-most wins), then `--set`.

**Dependencies** are declared in `Chart.yaml`:

```yaml
apiVersion: v2
name: web
version: 1.4.0          # version of the chart
appVersion: "2.7.1"     # version of the application inside
dependencies:
- name: redis
  version: "~21.0.0"
  repository: oci://registry.example.com/charts
  condition: redis.enabled
```

`helm dependency update` downloads them into `charts/` and writes `Chart.lock` so builds repeat. Charts can be stored in the same kind of registry that holds container images (an OCI registry), or in a plain HTTP chart repository.

**Releases have history.** Every install, upgrade and rollback creates a new revision:

```mermaid
sequenceDiagram
    participant U as You
    participant H as Helm
    participant K as Cluster
    U->>H: helm upgrade web ./web -f prod.yaml
    H->>H: render templates
    H->>K: run pre-upgrade hook (a migration Job)
    K-->>H: Job succeeded
    H->>K: apply the changed objects
    H->>K: save revision 7
    U->>H: helm rollback web 6
    H->>K: apply revision 6 again, saved as revision 8
```

A **hook** is an object with a `helm.sh/hook` annotation that runs at a set moment, such as `pre-install`, `pre-upgrade` or `post-install`. Database migration Jobs are the common case. Weights set their order, and a delete policy cleans them up.

## Worked example

**Merging values** is where most surprises come from. Maps merge key by key, lists are replaced whole, and `null` removes a default. This function follows those rules:

```python
import json

def merge(base, override):
    out = dict(base)
    for key, value in override.items():
        if value is None:
            out.pop(key, None)
        elif isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = merge(out[key], value)
        else:
            out[key] = value
    return out

defaults = {"replicas": 1,
            "resources": {"cpu": "100m", "memory": "128Mi"},
            "env": ["LOG=info", "CACHE=on"],
            "debugPort": 9000}
prod = {"replicas": 3, "resources": {"memory": "512Mi"}, "env": ["LOG=warn"], "debugPort": None}
from_set = {"replicas": 5}

print(json.dumps(merge(merge(defaults, prod), from_set), indent=1))
```

Output:

```text
{
 "replicas": 5,
 "resources": {
  "cpu": "100m",
  "memory": "512Mi"
 },
 "env": [
  "LOG=warn"
 ]
}
```

`cpu` survived, because maps merge. `CACHE=on` vanished, because the list was replaced.

**What an upgrade remembers.** By default, if you pass no values at all, Helm reuses the ones from the last release. If you pass even one, the earlier ones are not carried over:

```python
chart_defaults = {"replicas": 1, "tag": "1.0"}
history = []

def upgrade(**given):
    previous = history[-1] if history else {}
    supplied = given or previous              # nothing given: reuse. Something given: only that
    history.append(dict(supplied))
    print(f"revision {len(history)}: {given} -> {chart_defaults | supplied}")

upgrade(replicas=4, tag="1.1")
upgrade()
upgrade(tag="1.2")
```

Output:

```text
revision 1: {'replicas': 4, 'tag': '1.1'} -> {'replicas': 4, 'tag': '1.1'}
revision 2: {} -> {'replicas': 4, 'tag': '1.1'}
revision 3: {'tag': '1.2'} -> {'replicas': 1, 'tag': '1.2'}
```

Revision 3 quietly scaled production down to one replica. The fix is a habit: keep every setting in a values file in Git and pass the whole file every time.

**When a release gets stuck.** Each revision has a status, such as `deployed`, `failed` or `pending-upgrade`. If a CI job is killed halfway through, the latest revision can stay pending, and Helm then refuses the next upgrade because another operation seems to be running. Look at `helm history`, make sure nothing really is running, and roll back to the last good revision. Give pipelines a timeout longer than the slowest rollout, and let only one job deploy a release at a time.

**Everyday commands** (these need Helm and a cluster):

```bash
helm lint ./web                                   # catch mistakes in the chart
helm template web ./web -f prod.yaml              # see the YAML without installing
helm upgrade --install web ./web -n shop -f prod.yaml --rollback-on-failure
helm history web -n shop
helm get values web -n shop                       # what was supplied
helm rollback web 6 -n shop
helm uninstall web -n shop
```

## Where it is used

- **Installing third-party software.** Databases, ingress controllers, certificate managers and monitoring stacks are commonly published as charts.
- **Shipping your own services.** One chart, one values file per environment.
- **GitOps.** [Argo CD and Flux](gitops.md) can render charts from Git, so the cluster follows the repository.
- **Software vendors** hand a chart to customers who run the product in their own clusters.

## Choices and trade-offs

| | Helm | Kustomize | Plain YAML |
|---|---|---|---|
| Method | Templates filled with values | Patches laid over a base | Files as written |
| Packaging and versions | Charts with version numbers | None, it is folders in Git | None |
| Release history and rollback | Yes | No, use Git | No, use Git |
| Readability | Templates can get hard to follow | Stays valid YAML | Simplest |
| Good for | Software others will configure | Your own apps with small differences between environments | A few objects in one place |

Kustomize is built into `kubectl` (`kubectl apply -k`). Many teams use both: Helm for third-party software, Kustomize or a thin chart for their own.

**What changed in Helm 4.** New installs use **server-side apply**, where the API server merges changes and reports conflicts when two tools own the same field. Releases created by Helm 3 keep the old method unless you ask. `--atomic` is now `--rollback-on-failure`. Post-renderers (programs that edit the rendered YAML before it is applied) must now be plugins. Charts can be installed by digest. Existing charts are expected to keep working, but test your pipelines, since scripts and plugins are where breakage shows up.

## Common mistakes

1. **Putting secrets in values.** They end up in Git and in the release record stored in the cluster. Refer to an existing Secret, or use an external secret tool.
2. **Expecting rollback to restore data.** It restores Kubernetes objects. A migration that dropped a column stays dropped. Make schema changes backward compatible.
3. **Expecting `crds/` to be upgraded.** Helm installs those definitions when they are missing, but does not update or delete existing ones. Upgrade CRDs as a separate, deliberate step.
4. **Installing a public chart unread.** A chart can create cluster-wide permissions. Run `helm template` and read the roles, images and volumes first. Pin the chart version.
5. **Templating everything.** A chart where every line is configurable is a new programming language with no tests. Add a setting when a second user needs it.

## What strong engineers know

- **Changing a ConfigMap does not restart pods.** The Deployment's template did not change. The checksum annotation in the template above puts a hash of the configuration into the pod template, so a config change triggers a rolling update.
- **Success can mean "the API accepted it".** Without waiting, a release can be marked deployed while its pods crash. In pipelines, wait for readiness and roll back on failure.
- **Render before you apply.** Comparing `helm template` output between two branches, or saving it in CI, turns a template change into a reviewable diff of real objects.
- **Hooks sit outside the release.** Do not rely on `helm uninstall` to remove objects that hooks created. By default Helm deletes an old hook object only just before creating its replacement, so finished Jobs stay around. Keep hook Jobs safe to run twice.
- **A chart is a public interface.** Renaming a value breaks everyone who set it, silently, because unknown keys are ignored. A `values.schema.json` catches wrong names and types early when you disallow extra properties.

## Practice

1. **Make a chart (1 hour).** Run `helm create`, delete what you do not need, and render it with two values files. *Done when* you can explain every line of the output.
2. **Trigger the traps (1 hour).** Override a list, set a default to `null`, and upgrade with a single `--set`. *Done when* you predicted each result before running `helm template` or `helm get values`.
3. **Safe release (2 hours).** In a local cluster, add a readiness probe, upgrade to a broken image with `--rollback-on-failure`, and read `helm history`. *Done when* the old version is still serving and you can explain the revisions.
4. **Publish it (half a day).** Add a schema, push the chart to an OCI registry and install it from there. *Done when* a wrong value type is rejected before anything reaches the cluster.

## Check yourself

<details><summary>1. What is the difference between a chart version and appVersion?</summary>

The chart version numbers the package and changes when the templates or defaults change. `appVersion` records the version of the application the chart deploys.
</details>

<details><summary>2. You run <code>helm rollback web 3</code> while at revision 5. What is the next revision number?</summary>

6. A rollback is a new revision whose content copies revision 3.
</details>

<details><summary>3. Your values file sets <code>resources.limits.memory</code>. Does this erase the chart's default CPU request?</summary>

No. Maps are merged key by key. Only the keys you set are replaced.
</details>

<details><summary>4. Why is there no Helm process to monitor inside the cluster?</summary>

Helm 3 and later are clients only. They act with your kubeconfig permissions and store release records in the cluster. Nothing watches for drift after the command ends.
</details>

<details><summary>5. When would you choose Kustomize over Helm?</summary>

For your own manifests with a few differences per environment, when you want every file to stay valid YAML and do not need to package or distribute it.
</details>

## Watch and read

- [Helm documentation](https://helm.sh/docs/). Start with the chart template guide.
- [Chart tips and tricks](https://helm.sh/docs/howto/charts_tips_and_tricks/). Short patterns that save hours.
- [Helm 4 overview](https://helm.sh/docs/overview). What changed from Helm 3.
- [Kustomize in Kubernetes](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/). The other approach, explained with examples.

## Sources

Checked December 2026.

- [Helm releases](https://github.com/helm/helm/releases) (current versions) and [Helm 3 end of life](https://helm.sh/blog/helm-v3-end-of-life)
- [Helm 4 overview](https://helm.sh/docs/overview)
- [Values files](https://helm.sh/docs/chart_template_guide/values_files) (order of precedence, deleting a key with null)
- [Charts](https://helm.sh/docs/topics/charts/) (layout, dependencies, CRD rules), [chart hooks](https://helm.sh/docs/topics/charts_hooks/), [OCI registries](https://helm.sh/docs/topics/registries/)
- [helm upgrade reference](https://helm.sh/docs/helm/helm_upgrade/) and [its source](https://github.com/helm/helm/blob/main/pkg/action/upgrade.go) (value reuse, pending releases)
- [Helm value merging source](https://github.com/helm/helm/blob/main/pkg/chart/common/util/coalesce.go) (maps merge, other values are replaced)
- [Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/)

_Last reviewed: 2026-12_
