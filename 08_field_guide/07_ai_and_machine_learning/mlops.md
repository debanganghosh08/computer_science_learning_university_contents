# MLOps: models in production

> The engineering that keeps a machine learning model correct, traceable and replaceable after it leaves your notebook.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 21 minutes | [Machine learning foundations](machine_learning_foundations.md), [CI/CD](../05_cloud_and_operations/ci_cd.md) | [MLE401](../../03_majors/machine_learning_engineering/year_4/MLE401_mlops_deployment_monitoring_and_retraining/README.md), [MLE303](../../03_majors/machine_learning_engineering/year_3/MLE303_training_pipelines_feature_stores_and_experiment/README.md), [OV04A](../../04_overlaps/OV04_mlops_ml_platform/OV04A_ml_platform_engineering/README.md) |

## What it is and why it exists

A team builds a model that predicts which orders will arrive late. It scores well. They copy the file to a server and move on. Six months later a new courier company has joined, customers have changed their habits, and the model is often wrong. Nothing crashed. No alarm rang. Nobody can say which data built the model, so nobody can rebuild it.

Ordinary software does what its code says until someone changes the code. A model's behaviour comes from **code, data and settings** together, and the world that produced the data keeps moving. **MLOps** (machine learning operations) is the set of practices that handles this: record how each model was made, test it, release it safely, watch it and replace it.

A 2015 paper by Google engineers, "Hidden Technical Debt in Machine Learning Systems", explains why this is costly. Its best known picture shows the model code as a small box surrounded by data collection, feature processing, serving and monitoring. It also names the **CACE** principle: "Changing Anything Changes Everything". Add one input and the whole model may behave differently.

## How it works

```mermaid
flowchart LR
    D["Data, validated"] --> F["Features"]
    F --> T["Training run, tracked"]
    T --> E["Evaluation against the current model"]
    E -->|"fails a gate"| T
    E -->|"passes"| R["Model registry"]
    R --> S["Deploy gradually"]
    S --> M["Monitor inputs, outputs, outcomes"]
    M -->|"drift, decay or new data"| D
```

| Piece | What it does |
|---|---|
| Data versioning | Records exactly which data trained a model, by snapshot or hash |
| Experiment tracking | Logs parameters, metrics, code version and files for every run |
| Feature store | Defines each input once and serves it to both training and production |
| Model registry | Holds numbered model versions, with notes on which one is live |
| Pipeline | Runs the steps in order without a person copying files |
| Monitoring | Watches the service, the inputs, the predictions and the real outcomes |

**Training-serving skew** means the model sees different inputs in production than in training. For example, training computes "orders in the last 30 days" in SQL and the service computes it in application code, with a different idea of a day. A feature store attacks this with one shared definition.

A related trap is using information from the future. A training row dated 1 March must contain only what was known on 1 March. This is a **point-in-time join**, and tools such as Feast provide it.

**Tracking and registry.** MLflow is a widely used open source tool for both (version 3.19.0 was released on 21 December 2026). In its registry an **alias** such as `champion` points to one version, and your service loads `models:/late-orders@champion`. To release or roll back, you move the alias. Older tutorials use "stages" such as Staging and Production, which MLflow has deprecated.

**CI for machine learning** tests more than code. On each change, check the data schema, check that the training step runs on a small sample, and check that the new model is no worse than the live one, overall and for important groups. A scheduled or triggered run that retrains the model is often called **continuous training**. Google's architecture guide describes three levels: manual work, an automated training pipeline, and automated testing and release of the pipeline itself.

## Releasing a model

Predictions come in two main forms. **Batch** prediction scores many rows on a schedule and stores the results. **Online** prediction answers one request at a time. Use batch if the answer can be a few hours old, because it is much simpler. For engines, batching and quantisation see [Inference and serving](inference_and_serving.md).

```mermaid
stateDiagram-v2
    [*] --> Registered
    Registered --> Shadow : passes offline gates
    Shadow --> Canary : outputs look sane on live traffic
    Canary --> Champion : metrics hold
    Canary --> Retired : metrics drop
    Champion --> Retired : replaced or rolled back
```

- **Shadow:** the new model receives real requests, but its answers are only recorded. No user is affected.
- **Canary:** a small share of users gets the new answers, and you watch closely.
- **A/B test:** compares the two on a business outcome. See [A/B testing](../06_data/ab_testing.md).

## Worked example

**Drift detection.** **Data drift** means live inputs no longer look like training inputs. The **population stability index** (PSI) compares two distributions. Cut the training values into ten equal groups, see what share of live values falls in each, and add up (live − train) × ln(live / train).

```python
import math
import random

def quantile_edges(reference, bins=10):
    """Cut points that put about the same number of reference values in every bin."""
    ordered = sorted(reference)
    return [ordered[len(ordered) * i // bins] for i in range(1, bins)]

def shares(values, edges):
    counts = [0] * (len(edges) + 1)
    for v in values:
        counts[sum(v >= e for e in edges)] += 1
    return [max(c / len(values), 1e-4) for c in counts]   # avoid log(0) for empty bins

def psi(reference, live, bins=10):
    edges = quantile_edges(reference, bins)
    return sum((q - p) * math.log(q / p)
               for p, q in zip(shares(reference, edges), shares(live, edges)))

rng = random.Random(3)
def amounts(n, mean=500, spread=100):                     # example feature: order amount
    return [rng.gauss(mean, spread) for _ in range(n)]

training = amounts(10_000)
for label, live in [("same as training, 5,000 rows", amounts(5_000)),
                    ("same as training,   100 rows", amounts(100)),
                    ("mean up 30,       5,000 rows", amounts(5_000, mean=530)),
                    ("mean up 80,       5,000 rows", amounts(5_000, mean=580)),
                    ("spread doubled,   5,000 rows", amounts(5_000, spread=200))]:
    score = psi(training, live)
    level = "stable" if score < 0.1 else "look" if score < 0.25 else "large shift"
    print(f"{label}  PSI {score:.3f}  {level}")
```

Output:

```text
same as training, 5,000 rows  PSI 0.002  stable
same as training,   100 rows  PSI 0.099  stable
mean up 30,       5,000 rows  PSI 0.090  stable
mean up 80,       5,000 rows  PSI 0.609  large shift
spread doubled,   5,000 rows  PSI 0.524  large shift
```

The cut-offs 0.1 and 0.25 are an industry habit, and researchers have pointed out that they have no statistical basis. Look at the second line: nothing changed, yet 100 rows give almost the same score as a real shift of 30. Set your thresholds from your own quiet weeks.

**A registry with a gate.** This small version records what made each model and moves `champion` only when the candidate passes. **Recall** is the share of real late orders that the model catches.

```python
import hashlib
import json

registry = {"versions": [], "aliases": {}}

def register(params, data_rows, metrics):
    """A version records what made the model, so it can be traced and rebuilt."""
    data_hash = hashlib.sha256(json.dumps(data_rows).encode()).hexdigest()[:8]
    version = len(registry["versions"]) + 1
    registry["versions"].append({"version": version, "params": params,
                                 "data": data_hash, "metrics": metrics})
    return version

def promote(version, min_recall=0.80, max_slice_drop=0.02):
    """Move the 'champion' alias only if the candidate passes every gate."""
    new = registry["versions"][version - 1]["metrics"]
    current = registry["aliases"].get("champion")
    problems = []
    if new["recall"] < min_recall:
        problems.append("recall below the minimum")
    if current:
        old = registry["versions"][current - 1]["metrics"]
        problems += [f"worse on '{name}'" for name, value in old.items()
                     if new[name] < value - max_slice_drop]
    if not problems:
        registry["aliases"]["champion"] = version
    return "promoted" if not problems else "blocked: " + ", ".join(problems)

runs = [
    ({"depth": 3}, [[1, 0], [2, 1]],         {"recall": 0.81, "recall_new_users": 0.74}),
    ({"depth": 6}, [[1, 0], [2, 1], [3, 1]], {"recall": 0.86, "recall_new_users": 0.69}),
    ({"depth": 4}, [[1, 0], [2, 1], [3, 1]], {"recall": 0.84, "recall_new_users": 0.76}),
]
for params, rows, metrics in runs:
    v = register(params, rows, metrics)
    record = registry["versions"][v - 1]
    print(f"v{v} data={record['data']} {params} -> {promote(v)}")
print("serving: champion =", registry["aliases"]["champion"])
```

Output:

```text
v1 data=5e6043ea {'depth': 3} -> promoted
v2 data=f5babd8f {'depth': 6} -> blocked: worse on 'recall_new_users'
v3 data=f5babd8f {'depth': 4} -> promoted
serving: champion = 3
```

Version 2 had the best overall score and was rightly blocked: it had become worse for new users.

## Monitoring, retraining and governance

| Watch | Catches | Delay |
|---|---|---|
| Errors and response time | Broken service | Seconds |
| Input schema, missing values | Broken upstream data | Minutes |
| Input and prediction distributions | Drift | Hours to days |
| Accuracy against real outcomes | The model is actually wrong | Days to months |

Only the last row measures what you care about. The others are early warnings. **Concept drift** means the link between inputs and the right answer has changed, and input statistics alone may not show it.

Retrain on a schedule, on a signal, or both. Retraining is not automatically safe: bad recent data makes a bad new model, so it must pass the same gates.

**Governance** answers: who approved this model, what was it tested on, what is it for, and what must it not be used for? Keep that in a short **model card** next to each version, with an audit log of releases. Some uses carry legal duties, covered in [Responsible AI](responsible_ai.md). Model files are also a security concern: some formats can run code when loaded, so load only models from sources you trust.

## Where it is used

- **Fraud and risk scoring**, where attackers change behaviour and models age quickly.
- **Demand and delivery-time forecasting**, usually as batch jobs.
- **[Recommender systems](recommender_systems.md)**, which retrain often as items and tastes change.
- **Applications on language models**, where prompts and retrieval indexes need the same versioning and gates. See [Evaluating LLM systems](evaluating_llm_systems.md).

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Batch scoring | Simple, cheap, easy to check before use | Stale answers |
| Online serving | Fresh answers | An always-on service and latency limits |
| Managed cloud ML platform | Fast start | Cost and lock-in |
| Open source stack, for example [Kubeflow](kubeflow.md) | Control and portability | You operate it |
| Feature store | Shared, consistent features | A large system, too much for one model |
| Automatic retraining | Stays current | Needs strong gates and rollback |

A first good setup is small: code in Git, data snapshots, a tracking tool, one scheduled pipeline, a rollback and three alerts.

## Common mistakes

1. **The notebook is the pipeline.** Cells run in the wrong order give results nobody can repeat. Move training into scripts that run from a clean start.
2. **Monitoring only the server.** A model can answer quickly, without errors, and be wrong.
3. **No logged predictions.** Without the inputs, the output and the model version, you cannot measure accuracy later or explain a decision.
4. **Comparing with old numbers.** Evaluate the live model and the candidate on the same recent data.
5. **No rollback.** Every release needs a tested way back.
6. **Alerting on every drifting feature.** With hundreds of features something always moves. Alert on those that matter to the model, and review the rest.

## What strong engineers know

- **Data breaks more often than models.** A renamed column or a unit that changed from seconds to milliseconds does more damage than a poor choice of algorithm. Put checks at the point where data enters.
- **Models create their own future data.** A model that blocks orders never learns whether those orders were fine. Keep a small, random, safe share of traffic outside the model's decisions where the risk allows it.
- **Reproducibility is for the bad day.** When a regulator, a customer or your manager asks why the model did that, you need the version, its data and its inputs.
- **Delete features.** Each input is a dependency on some other team's system. Removing one that adds little makes the whole system safer.
- **The simplest system that can be operated wins.** A plain model you can retrain and explain at 2 a.m. often beats a slightly better one that only its author understands.

## Practice

1. **Find the noise floor (30 min).** Run PSI on identical distributions with 100, 500 and 5,000 rows and 20 different seeds. *Done when* you can propose a minimum sample size.
2. **Track real runs (2 hours).** Install MLflow in a virtual environment, train any small model with three settings, and register the best with a `champion` alias. *Done when* a second script loads it by alias.
3. **Gate in CI (half a day).** Put the promotion function behind a test that fails the build when one group, such as new users, gets worse. *Done when* a bad candidate turns the build red.
4. **Write a model card (45 min).** Cover purpose, data, metrics by group, limits and owner. *Done when* a new colleague can tell when not to use the model.

## Check yourself

<details><summary>1. Accuracy drops but no input distribution has changed. What might have happened?</summary>

Concept drift: the relationship between inputs and outcome changed. Or the way outcomes are labelled changed. Check the labels and retrain on recent data.
</details>

<details><summary>2. Why does a model service need the code version, data version and settings?</summary>

The behaviour comes from all three. With any one missing you cannot rebuild the model or explain a difference between versions.
</details>

<details><summary>3. When would you use shadow mode before a canary?</summary>

When a wrong answer is costly. Shadow mode shows real behaviour and load without affecting any user.
</details>

<details><summary>4. Offline accuracy rose but the business metric fell. Name two reasons.</summary>

The offline data does not match live traffic, for example through leakage or skew. Or the offline metric is not what drives the business result.
</details>

<details><summary>5. Is nightly automatic retraining a good idea?</summary>

Only with data checks, evaluation gates, a gradual release and rollback. Without them a single bad day of data goes straight to users.
</details>

## Watch and read

- [Hidden Technical Debt in Machine Learning Systems](https://proceedings.neurips.cc/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf), Sculley and others. Short and still accurate.
- [I don't like notebooks](https://www.youtube.com/watch?v=7jiPeIFXb6U), Joel Grus. Why hidden notebook state hurts reproducible work.
- [MLOps: continuous delivery and automation pipelines](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning), Google Cloud. The three levels of maturity.
- [MLflow model registry](https://mlflow.org/docs/latest/ml/model-registry). Versions, aliases and tags.

## Sources

Checked December 2026.

- [Sculley et al., Hidden Technical Debt in Machine Learning Systems](https://proceedings.neurips.cc/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf) (NeurIPS 2015)
- [Google Cloud: MLOps continuous delivery and automation pipelines](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning) (levels and continuous training)
- [MLflow releases](https://mlflow.org/releases) (current version)
- [MLflow model registry](https://mlflow.org/docs/latest/ml/model-registry) (aliases)
- [MLflow issue 10336](https://github.com/mlflow/mlflow/issues/10336) (deprecation of model stages)
- [Feast: point-in-time joins](https://docs.feast.dev/getting-started/concepts/point-in-time-joins) (no future information in training rows)
- [Yurdakul and Naranjo, Statistical properties of the population stability index](https://www.risk.net/journal-of-risk-model-validation/7725371/statistical-properties-of-the-population-stability-index) (the usual cut-offs)

_Last reviewed: 2026-12_
