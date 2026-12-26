# Kubeflow: machine learning on Kubernetes

> A family of open source tools that run the steps of machine learning, from notebook to served model, on a Kubernetes cluster.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L3 → L4 | 20 minutes | [Kubernetes](../05_cloud_and_operations/kubernetes.md), [MLOps](mlops.md) | [OV04A](../../04_overlaps/OV04_mlops_ml_platform/OV04A_ml_platform_engineering/README.md), [MLE303](../../03_majors/machine_learning_engineering/year_3/MLE303_training_pipelines_feature_stores_and_experiment/README.md) |

## What it is and why it exists

Five data scientists share a few expensive GPU machines. One runs training by logging in and starting a script. Another cannot start because the GPUs are busy, and nobody knows with what. A model in production was built from a notebook on someone's laptop.

**Kubernetes** already knows how to share machines: you describe what you need, and it places **containers** (packaged programs with their dependencies) on machines that have room. It does not know what a training run, a model or a pipeline is. **Kubeflow** adds those ideas on top of it, as a set of separate projects. You can install one of them, or the whole bundle, now called the Kubeflow Community Distribution.

It is a platform for teams that build platforms. If you have never used Kubernetes, learn that first.

## How it works

Most Kubeflow parts follow the same pattern. They add **custom resources**, new kinds of object that you describe in YAML, and a **controller**, a program that watches those objects and creates the **pods** needed to make them real. A pod is the Kubernetes unit that runs one or more containers together.

```mermaid
flowchart TB
    U["Data scientists"] --> D["Dashboard and Workspaces (notebooks)"]
    D --> P["Pipelines: run steps as a graph"]
    P --> T["Trainer: distributed training and fine-tuning"]
    T --> O["Hyperparameter search"]
    P --> H["Hub: model registry and catalog"]
    H --> S["KServe: serve models"]
    P --> Sp["Spark Operator: data processing"]
    subgraph K["Kubernetes cluster"]
        P
        T
        S
        Sp
    end
```

The versions below are those in Community Distribution **26.10**, released on 2 November 2026. Releases are numbered by year and month.

| Component | Job | Version in 26.10 |
|---|---|---|
| Pipelines (KFP) | Define workflows in Python, run and record them | 2.18.0 |
| Trainer | Training and fine-tuning jobs across several machines | 2.4.0 |
| KServe | Serve models behind an HTTP API | 0.21.0 |
| Katib | Hyperparameter search | 0.19.0, **deprecated** |
| Hub (formerly Model Registry) | Keep model versions and metadata, browse catalogs | 0.3.18 |
| Workspaces (Notebooks v2) | Jupyter and other editors inside the cluster | 2.0.0 |
| Spark Operator | Run Apache Spark jobs | 2.5.2 |

**Changes that make older tutorials wrong:**

- The old training operator with separate `PyTorchJob` and `TFJob` objects has been replaced by Trainer v2 with one object, `TrainJob`.
- Katib is deprecated. Its successor is `OptimizationJob` in Trainer, which was still an alpha feature in Trainer 2.4.
- Notebooks v1 and support for KFP v1 pipelines are scheduled for removal in release 27.03.
- Model Registry has been renamed to Kubeflow Hub.

**Hyperparameters** are settings chosen before training, such as the learning rate or tree depth. A search tool starts many trials with different values and keeps the best.

## Worked example

**A pipeline.** Each `@dsl.component` function runs in its own container. The `@dsl.pipeline` function only wires them into a graph. This needs the `kfp` package (2.18 line) to compile, and a cluster with Kubeflow Pipelines to run.

```python
from kfp import compiler, dsl
from kfp.dsl import Dataset, Input, Model, Output

@dsl.component(base_image="python:3.12")
def prepare(rows: int, data: Output[Dataset]):
    with open(data.path, "w") as f:
        for i in range(rows):
            f.write(f"{i},{2 * i + 1}\n")

@dsl.component(base_image="python:3.12")
def train(data: Input[Dataset], model: Output[Model]):
    pairs = [tuple(map(float, line.split(","))) for line in open(data.path)]
    slope = sum(x * y for x, y in pairs) / sum(x * x for x, _ in pairs)
    with open(model.path, "w") as f:
        f.write(str(slope))

@dsl.component(base_image="python:3.12")
def evaluate(data: Input[Dataset], model: Input[Model]) -> float:
    pairs = [tuple(map(float, line.split(","))) for line in open(data.path)]
    slope = float(open(model.path).read())
    return sum(abs(y - slope * x) for x, y in pairs) / len(pairs)

@dsl.component(base_image="python:3.12")
def register(model: Input[Model]):
    print("would register", model.uri)

@dsl.pipeline
def training_pipeline(rows: int = 100, max_error: float = 1.0):
    prepared = prepare(rows=rows)
    trained = train(data=prepared.output)
    checked = evaluate(data=prepared.output, model=trained.output)
    with dsl.If(checked.output <= max_error):              # the quality gate
        register(model=trained.output)

compiler.Compiler().compile(training_pipeline, "pipeline.yaml")
```

A component must be self-contained: imports it needs go inside the function, because only that function travels to the container. Files pass between steps as **artifacts**, which the system stores and links to the run that made them.

**Step caching.** KFP enables caching by default: a step with the same definition and inputs reuses its earlier output. This small runner shows the idea.

```python
import hashlib
import json

def prepare(params):
    return [[x, 2 * x + 1] for x in range(params["rows"])]

def train(params, data):
    return sum(x * y for x, y in data) / sum(x * x for x, _ in data)      # slope through zero

def evaluate(params, data, model):
    return round(sum(abs(y - model * x) for x, y in data) / len(data), 3)

# step: (function, steps it depends on, parameters it reads)
PIPELINE = {"prepare": (prepare, [], ["rows"]),
            "train": (train, ["prepare"], []),
            "evaluate": (evaluate, ["prepare", "train"], [])}
cache = {}

def run(pipeline, params):
    outputs, log = {}, []
    for name, (function, needs, reads) in pipeline.items():     # listed in dependency order
        inputs = [outputs[n] for n in needs]
        own = {k: params[k] for k in reads}
        key = hashlib.sha256(json.dumps([name, own, inputs]).encode()).hexdigest()
        if key in cache:
            log.append(f"{name}: cached")
        else:
            cache[key] = function(own, *inputs)
            log.append(f"{name}: ran")
        outputs[name] = cache[key]
    print(f"{params} -> " + ", ".join(log) + f" | error {outputs['evaluate']}")

run(PIPELINE, {"rows": 100, "note": "first run"})
run(PIPELINE, {"rows": 100, "note": "same inputs again"})
run(PIPELINE, {"rows": 200, "note": "more data"})
```

Output:

```text
{'rows': 100, 'note': 'first run'} -> prepare: ran, train: ran, evaluate: ran | error 0.42
{'rows': 100, 'note': 'same inputs again'} -> prepare: cached, train: cached, evaluate: cached | error 0.42
{'rows': 200, 'note': 'more data'} -> prepare: ran, train: ran, evaluate: ran | error 0.418
```

Caching has a trap. If a step reads "today's rows" from a database, its inputs look unchanged while the data is not. Turn caching off for such steps with `set_caching_options(enable_caching=False)`, or pass the date as an input.

**Training and serving as YAML.** A `TrainJob` names a **runtime**, a template prepared by the platform team, so the data scientist states only what differs.

```yaml
apiVersion: trainer.kubeflow.org/v1alpha1
kind: TrainJob
metadata:
  name: late-orders-train
spec:
  runtimeRef:
    name: torch-distributed
  trainer:
    image: registry.example.com/late-orders:1.4.0   # example image
    numNodes: 2
    resourcesPerNode:
      requests:
        nvidia.com/gpu: 1
```

The same job can be started from Python with `TrainerClient` in the Kubeflow SDK. To serve the result, KServe uses an `InferenceService`:

```yaml
apiVersion: serving.kserve.io/v1beta1
kind: InferenceService
metadata:
  name: late-orders
spec:
  predictor:
    model:
      modelFormat:
        name: sklearn
      storageUri: s3://models/late-orders/v3        # example location
```

KServe became an incubating project of the Cloud Native Computing Foundation (CNCF) in 2025 and can be installed without the rest of Kubeflow. It has a separate `LLMInferenceService` object for large language models. Depending on how it is installed, it can add autoscaling and gradual rollouts. For what happens inside a model server, see [Inference and serving](inference_and_serving.md). For how training is split across machines, see [Training deep networks](training_deep_networks.md).

## When it is too much

```mermaid
flowchart TD
    A{"Do you already run Kubernetes, with people who can operate it?"}
    A -->|"no"| M["Use a managed ML service, or scripts plus MLflow"]
    A -->|"yes"| B{"Do several teams share GPUs or need standard pipelines?"}
    B -->|"no"| S["Use Kubernetes Jobs, or install one component only"]
    B -->|"yes"| C["Start with the one component that hurts most, then add more"]
```

## Where it is used

- **Shared GPU clusters** in companies and universities, where teams need quotas and isolation.
- **On-premises and regulated settings**, where data may not leave the organisation's own machines.
- **Repeated training workflows** that must be recorded and rerun.
- **Model serving**, often KServe alone, for teams that want one standard way to deploy models.

## Choices and trade-offs

| Option | Good at | Weaker at |
|---|---|---|
| Full Kubeflow | One integrated, portable platform | Installation, upgrades and security are your work |
| Single components | Solving one problem | You connect them yourself |
| [MLflow](https://mlflow.org/docs/latest/ml/model-registry) | Tracking and registry with little setup | Does not schedule cluster workloads by itself |
| Apache Airflow or Dagster | General data workflows | ML artifacts and training jobs need extra work |
| Ray | Python-first distributed computing | A different programming model to learn |
| Cloud ML platforms (SageMaker, Vertex AI and others) | Little to operate | Cost and lock-in |

## Common mistakes

1. **Installing everything on day one.** The bundle brings many services, including login components and a service mesh (software that manages traffic between services). Each needs upgrades and someone who understands it.
2. **Using an old tutorial.** Check the release it was written for. KFP v1 code and `PyTorchJob` YAML are common online.
3. **Latest image tags.** A pipeline that uses `:latest` can change between two runs. Pin versions.
4. **Huge data through step outputs.** Pass a reference to a file or table, not gigabytes in parameters.
5. **No resource requests or quotas.** One experiment then takes every GPU. Set limits per team and consider a job queue.
6. **Exposing notebooks and dashboards to the internet.** A notebook can run any code with whatever access its pod has. Put it behind login, give pods minimal rights and keep secrets out of notebooks.

## What strong engineers know

- **The hard part is Kubernetes underneath.** Most failures are pods that stay pending, images that cannot be pulled, missing permissions or full disks. `kubectl describe` and the events usually tell you more than the Kubeflow screen.
- **Distributed training usually needs all-or-nothing scheduling.** If four workers are required and three start, they hold GPUs and wait. This is called **gang scheduling**, and you need a scheduler that supports it.
- **Write the training code so it runs without the platform.** A plain script that takes paths and settings can be tested on a laptop and moved to another orchestrator. The pipeline file should be a thin wrapper.
- **A platform is a product.** It succeeds when the common path is easy: a good template, one command, readable errors. Without that, people go back to logging in to machines.
- **Watch deprecation notes.** The Katib and Notebooks changes show that parts move. Read the release notes before each upgrade and budget time for migration.

## Practice

1. **Compile a pipeline (1 hour).** Install `kfp` in a virtual environment and compile the example. *Done when* you can find the four components and the condition in `pipeline.yaml`.
2. **Extend the runner (1 hour).** Save the cache to a file, and add each function's source code to the key using `inspect.getsource`. *Done when* editing `train` reruns it and the steps that depend on its new output.
3. **Serve one model (half a day).** On a test cluster, follow the KServe quickstart with a small model. *Done when* a request returns a prediction.
4. **Decide (45 min).** For a team you know, write one page: what hurts, the smallest tool that fixes it, and who operates it. *Done when* a colleague can argue with it.

## Check yourself

<details><summary>1. What do a custom resource and a controller do together?</summary>

The resource describes what you want, such as a training job. The controller watches it and creates and manages the pods that make it happen.
</details>

<details><summary>2. A pipeline step keeps returning yesterday's result. Why?</summary>

Caching. Its inputs did not change, so the old output was reused. Disable caching for that step or make the changing thing an input.
</details>

<details><summary>3. A tutorial uses PyTorchJob and Katib. What should you check?</summary>

Its release. Trainer v2 uses TrainJob, and Katib is deprecated in 26.10 in favour of OptimizationJob, which was still alpha.
</details>

<details><summary>4. A team of two has one model retrained monthly. Do they need Kubeflow?</summary>

Very unlikely. A scheduled script, a tracking tool and a simple service are enough and far cheaper to operate.
</details>

<details><summary>5. Why can a runtime template help data scientists?</summary>

The platform team sets the framework, image defaults and distributed settings once. Users then give only their code and resource needs.
</details>

## Watch and read

- [Kubeflow Community Distribution 26.10 release notes](https://blog.kubeflow.org/kubeflow-26.10-release/). What is in the current bundle.
- [Kubeflow Pipelines: getting started](https://www.kubeflow.org/docs/components/pipelines/getting-started/). The official first pipeline.
- [Kubeflow Trainer: getting started](https://trainer.kubeflow.org/en/latest/getting-started/). Distributed training from the Python SDK.
- [KServe: first InferenceService](https://kserve.github.io/website/docs/getting-started/genai-first-isvc). Serving a model step by step.

## Sources

Checked December 2026.

- [Kubeflow 26.10 release announcement](https://blog.kubeflow.org/kubeflow-26.10-release/) (versions, deprecations, removals)
- [Kubeflow 26.03 release announcement](https://blog.kubeflow.org/kubeflow-26.03-release/) (Hub rename, calendar versions)
- [Kubeflow Trainer 2.4 announcement](https://blog.kubeflow.org/kubeflow-trainer-v2.4-release/) (TrainJob, alpha OptimizationJob)
- [Kubeflow Pipelines: caching](https://www.kubeflow.org/docs/components/pipelines/user-guides/core-functions/caching/) (on by default, how to disable)
- [KServe: first InferenceService](https://kserve.github.io/website/docs/getting-started/genai-first-isvc) (resource format)
- [CNCF: KServe becomes an incubating project](https://www.cncf.io/blog/2025/11/11/kserve-becomes-a-cncf-incubating-project/) (project status)

_Last reviewed: 2026-12_
