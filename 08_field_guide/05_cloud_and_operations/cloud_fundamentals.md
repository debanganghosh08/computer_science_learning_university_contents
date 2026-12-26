# Cloud computing: AWS, Azure and Google Cloud

> Renting computers, storage and networks from a provider through an API, and paying for what you use.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Running Linux servers](linux_administration.md), [Networking](../03_cs_core/networking_tcp_ip.md) | [CS215](../../02_year_2_core_computer_science/semester_4/CS215_cloud_and_devops_foundations/README.md), [CLD301](../../03_majors/cloud_engineering/year_3/CLD301_cloud_architecture_on_aws_azure_and_google_cloud/README.md) |

## What it is and why it exists

Your college fest sells tickets online. For 360 days a year the site gets almost no visitors. For five days it gets thousands an hour. If you buy a server big enough for those five days, it sits idle the rest of the year. If you buy a small one, it falls over on the day that matters.

The **cloud** is the third option. A provider owns very large data centres. You ask for a server, a database or storage through a website or an **API** (a way for programs to make requests). It appears in minutes. When you delete it, you stop paying for it.

The US standards body NIST gives the definition most people cite. Cloud computing is a model for "on-demand network access to a shared pool of configurable computing resources" that can be provided and released quickly. NIST lists five characteristics: you help yourself without phoning anyone, you reach it over a network, many customers share the provider's pool, capacity can grow and shrink fast, and usage is metered.

NIST also names three **service models**. They differ in how much you still manage.

| Model | You get | You still manage | Examples |
|---|---|---|---|
| **IaaS** (infrastructure as a service) | Virtual machines, disks, networks | Operating system, runtime, your application, data | A virtual machine |
| **PaaS** (platform as a service) | A place to deploy your code | Your application, its settings, data | A managed application platform |
| **SaaS** (software as a service) | A finished application | Your users, their permissions, your data | Web email |

The **deployment models** are public (open to anyone who pays), private (for one organisation), community (for a group with shared needs) and hybrid (a connected mix). The examples below come from three widely used public clouds: Amazon Web Services (AWS), Microsoft Azure and Google Cloud.

## How it works

### Regions and zones

Cloud hardware sits in real buildings. The providers group them in two levels.

- A **region** is a geographic area, such as one around Mumbai. You pick a region for each resource. The choice affects the delay your users feel, the price, and which country holds the data.
- An **availability zone** (or just **zone**) is one or more data centres inside a region, with its own power, cooling and networking. Zones are far enough apart that one fire or flood should not take out two, and close enough for fast copying between them. AWS and Azure both describe zones as usually within about 100 km of each other.

AWS builds each public region with at least three zones. In Azure, many regions have zones but not all, so check before you design around them.

```mermaid
flowchart TD
    C["Cloud provider"] --> R1["Region A"]
    C --> R2["Region B, far away"]
    R1 --> Z1["Zone 1: own power and network"]
    R1 --> Z2["Zone 2: own power and network"]
    R1 --> Z3["Zone 3: own power and network"]
    Z1 --> D1["One or more data centres"]
    Z2 --> D2["One or more data centres"]
    Z3 --> D3["One or more data centres"]
```

The rule that follows is simple. Copies in one zone survive a broken server. Copies in several zones survive a broken data centre. Copies in several regions survive a regional problem, but they cost much more to build, because data now travels far and arrives late.

### Control plane and data plane

Every cloud service has two halves. The **control plane** handles changes: create a server, edit a rule, delete a bucket. The **data plane** does the daily work: your server answering requests, a file being read.

The control plane is more complex, so design your recovery so that it needs as few control plane actions as possible. AWS calls this **static stability**: the system keeps working in its current state without having to change anything. In practice, run enough spare servers in the other zones now, instead of planning to create them during the failure.

### Shared responsibility

The provider secures the buildings, hardware and the software that runs its services. AWS calls this security *of* the cloud. You are responsible for security *in* the cloud: your data, your permissions and your settings. The line moves with the service: on a virtual machine you patch the operating system, and on a managed database or a function you do not. [Cloud and container security](../08_security/cloud_and_container_security.md) has the layer-by-layer table.

### The four building blocks

Almost every service is a form of one of these.

**Compute** runs code. The choices, from most control to least work, are virtual machines, [containers](docker_and_containers.md), and [functions](serverless_and_edge.md).

**Storage** keeps data, in three shapes:

- **Object storage** holds whole files with a name (a **key**) and reads them over HTTP. It suits images, backups and logs.
- **Block storage** is a virtual disk attached to a machine. It suits operating systems and databases.
- **File storage** is a shared folder that several machines mount.

Databases, caches and [queues](../04_software_engineering/queues_and_events.md) are usually offered as managed services on top.

**Network** connects them: your private network, load balancers, DNS and content delivery. See [Cloud networking](cloud_networking.md).

**Identity** decides who may do what. It is called **IAM** (identity and access management). A **principal** is a person or program that makes a request. A **policy** is a list of allowed or denied actions on resources. A **role** is a set of permissions that a principal takes on for a while, with **temporary credentials** that expire. AWS advises using temporary credentials for both people and programs, adding multi-factor login, and granting **least privilege** (only what the job needs).

```mermaid
sequenceDiagram
    participant A as Your application
    participant I as Identity service
    participant S as Object storage
    A->>I: I run with role "report-job"
    I-->>A: Temporary credentials with an expiry time
    A->>S: Signed request to read reports/in/may.csv
    S->>S: Check signature, then evaluate policies
    S-->>A: File, or "access denied"
```

No password or permanent key is stored in the application. The platform it runs on proves what it is. Every request is refused unless a policy allows it, and in AWS an explicit deny beats any allow.

Resources also live in a hierarchy, which is where you set limits and see bills. AWS uses accounts, which can be grouped into an organisation. Azure uses management groups, subscriptions and resource groups. Google Cloud uses an organisation, folders and projects. Keep production and testing in separate accounts, subscriptions or projects, so a mistake in one cannot touch the other.

### The same idea, three names

| Need | AWS | Azure | Google Cloud |
|---|---|---|---|
| Virtual machines | EC2 | Virtual Machines | Compute Engine |
| Managed Kubernetes | EKS | AKS | GKE |
| Functions | Lambda | Functions | Cloud Run functions |
| Object storage | S3 | Blob Storage | Cloud Storage |
| Block storage | EBS | Disk Storage | Hyperdisk |
| Managed relational database | RDS, Aurora | Azure SQL Database and others | Cloud SQL |
| Private network | VPC | Virtual Network (VNet) | VPC |
| CDN | CloudFront | Front Door | Cloud CDN |
| Identity | IAM | Microsoft Entra ID | IAM |
| Secrets | Secrets Manager | Key Vault | Secret Manager |
| Monitoring | CloudWatch | Azure Monitor | Cloud Monitoring |

The names match only roughly. Limits, pricing and behaviour differ, so read the documentation for the one you use.

### Well-architected frameworks

Each provider publishes a checklist for reviewing a design. The headings are close cousins.

| AWS (six pillars) | Azure (five pillars) | Google Cloud (six pillars) |
|---|---|---|
| Operational excellence | Operational excellence | Operational excellence |
| Security | Security | Security, privacy and compliance |
| Reliability | Reliability | Reliability |
| Performance efficiency | Performance efficiency | Performance optimization |
| Cost optimization | Cost optimization | Cost optimization |
| Sustainability | (not a separate pillar) | Sustainability |

The useful part is not the list. It is that the pillars pull against each other. A second region improves reliability and raises cost. Write down which you chose, and why.

## Worked example

**How available is a design?** **Availability** is the share of time something works. When a request needs every part, multiply the availabilities (parts in **series**). When any one copy is enough, multiply the chances of failure and subtract from 1 (copies in **parallel**). All numbers below are examples.

```python
from math import prod

MONTH = 30 * 24 * 60                    # minutes in a 30-day month

def series(*parts):                     # every part must work
    return prod(parts)

def parallel(*copies):                  # at least one copy must work
    return 1 - prod(1 - c for c in copies)

def report(name, a):
    print(f"{name:<34}{a * 100:8.4f}%  down {(1 - a) * MONTH:6.1f} min/month")

# example availabilities, not any provider's promise
lb, vm, db = 0.9999, 0.995, 0.999

report("one VM, one database", series(lb, vm, db))
report("two VMs, one database", series(lb, parallel(vm, vm), db))
report("two VMs, database with standby", series(lb, parallel(vm, vm), parallel(db, db)))

# something every copy shares: a bad config, a full quota, one identity service
shared = 0.999
report("same, plus one shared dependency", series(shared, lb, parallel(vm, vm), parallel(db, db)))
report("four VMs instead of two", series(shared, lb, parallel(vm, vm, vm, vm), parallel(db, db)))
```

Output:

```text
one VM, one database               99.3906%  down  263.3 min/month
two VMs, one database              99.8875%  down   48.6 min/month
two VMs, database with standby     99.9874%  down    5.4 min/month
same, plus one shared dependency   99.8874%  down   48.6 min/month
four VMs instead of two            99.8899%  down   47.6 min/month
```

Read it line by line. A second VM removes about 215 minutes of expected downtime. A standby database removes another 43. Then one shared dependency puts 43 minutes back, and doubling the VMs buys almost nothing.

The parallel formula assumes the copies fail **independently**. Two VMs on one rack do not. Separate zones make the assumption closer to true for power and buildings. They do nothing for a bug or a bad setting that you push to every copy at once. The formula also ignores the time it takes to notice a failure and switch over.

## Where it is used

- **Web and mobile backends.** A load balancer, a few application servers, a managed database and object storage for uploads.
- **Spiky work.** Exam results, ticket sales and festival shopping, where capacity is needed for hours.
- **Data and machine learning.** Store raw data cheaply in object storage, then rent many machines for a few hours to process it.
- **Disaster recovery.** Keep copies of data in a second region without building a second data centre.
- **Learning.** You can try a load balancer or a managed database for an afternoon. Set a budget alert first.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Virtual machines you manage | Control, runs almost anything | Patching, scaling and backups are your job |
| Managed services | Less operating work | Higher unit price at some sizes, and harder to move |
| One region, several zones | Survives a data centre failure, simple data model | A regional failure stops you |
| Several regions | Survives a regional failure, closer to users | Data replication, conflicts, much more testing |
| One cloud | Deep skills, one bill, one identity system | Dependence on one company |
| Several clouds | Bargaining power, or a rule demands it | Two of everything, and the lowest common features |

Most teams should use one cloud and several zones, then add a second region only when a written recovery target demands it. [Resilience and chaos engineering](resilience_and_chaos.md) explains those targets.

The cloud is not always cheaper. A steady load that runs day and night on hardware you already know how to manage can cost less on your own machines. See [Cloud cost engineering](finops.md).

## Common mistakes

1. **Creating things by clicking and never writing them down.** You cannot rebuild what you cannot describe. Use [infrastructure as code](infrastructure_as_code.md).
2. **Permanent access keys in code or in Git.** Give the workload a role. If a key leaks, disable and replace it at once, then check what it was used for.
3. **One account or project for everything.** A test script then has a path to production data.
4. **Storage open to the public by accident.** Block public access by default and open single cases on purpose.
5. **No budget alert.** A forgotten large machine or a runaway loop is found on the invoice.
6. **Confusing replication with backup.** Replicas copy your mistakes faithfully. If you delete a table, the replicas delete it too. Keep backups with history, and practise restoring them.

## What strong engineers know

- **Shared things set your availability.** Extra copies stop helping once failures come from something they all use: one config system, one certificate, one identity service. Experienced people look for that common item first, and roll changes out in small stages.
- **A zone's letter is not its location.** In AWS, a name such as `us-east-1a` can point to a different physical zone in another account. Use the **AZ ID**, which is the same for every account, when two teams need to sit in the same zone or in different ones.
- **Quotas fail you on the worst day.** Accounts have default limits, mostly per region. A recovery plan that needs 200 new machines in another region is only a wish if the quota there is 20.
- **Some "global" services have a home.** AWS documents that several global services run their control plane in a single region. A plan that must edit DNS or identity settings to recover may depend on the very thing that is down.
- **The bill is a design review.** Sudden growth in data transfer, requests or logs often shows a bug or a bad design before any alarm does. Read it monthly and be able to explain the top five lines.

## Practice

1. **Extend the calculator (30 min).** Add a cache that is optional: if it is down, the site still works. *Done when* you can say why it should not be multiplied in with the required parts.
2. **Map an app (1 hour).** Take a project of yours and write a table: each component, the service you would use on two clouds, its zone setup, and who patches it. *Done when* every row has a named owner.
3. **Add a region (1 hour).** Extend the calculator: a second region with the same design, used only if the first fails, with a switch that works 99% of the time. *Done when* you can say how much downtime the switch itself leaves.

## Check yourself

<details><summary>1. You run two servers in one zone behind a load balancer. What failures does this survive?</summary>

The failure of one server, or a deploy done one server at a time. It does not survive the loss of the zone.
</details>

<details><summary>2. A managed database service is running an old operating system. Whose job is that? What if it is your own database on a virtual machine?</summary>

For the managed service, the provider patches the host, though you may choose the maintenance window. On your own virtual machine it is your job.
</details>

<details><summary>3. Three parts in series each work 99% of the time. What is the availability?</summary>

0.99 × 0.99 × 0.99 = 0.970299, about 97%. A chain is weaker than its weakest link.
</details>

<details><summary>4. Your application must read one folder in object storage. Why give it a role instead of an access key?</summary>

A role hands out temporary credentials that expire, and there is no permanent key in the code to leak. Its policy can name just that folder and just reading.
</details>

<details><summary>5. Why keep spare capacity running in other zones instead of creating it during a failure?</summary>

Creating machines needs the control plane and free capacity, which may be impaired or in heavy demand at that moment. Capacity that is already running needs neither.
</details>

## Watch and read

- [How AWS Minimizes the Blast Radius of Failures](https://www.youtube.com/watch?v=swQbA4zub20), Peter Vosshall, AWS re:Invent 2018. Regions, zones and the isolation inside them.
- [AWS Innovation at Scale](https://www.youtube.com/watch?v=JIQETrFC_SQ), James Hamilton, AWS re:Invent 2014. The numbers are old, the view of what a cloud is made of still helps.
- [AWS Fault Isolation Boundaries](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/availability-zones.html). Short chapters on zones, regions and static stability.
- [Compare AWS and Azure services to Google Cloud](https://docs.cloud.google.com/docs/get-started/aws-azure-gcp-service-comparison). The full name map.

## Sources

Checked December 2026.

- [NIST SP 800-145, The NIST Definition of Cloud Computing](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf) (definition, characteristics, service and deployment models)
- [AWS: Availability Zones](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/availability-zones.html) and [Regions](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/regions.html)
- [Microsoft: What are availability zones?](https://learn.microsoft.com/en-us/azure/reliability/availability-zones-overview)
- [AWS: Static stability](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/static-stability.html) and [Global services](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/global-services.html)
- [AWS: Shared Responsibility Model](https://aws.amazon.com/compliance/shared-responsibility-model/)
- [AWS: Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) and [Policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)
- [Google Cloud: About resource hierarchy](https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy) and [Microsoft: Organize your Azure resources effectively](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/azure-setup-guide/organize-resources)
- [Google Cloud: Compare AWS and Azure services to Google Cloud](https://docs.cloud.google.com/docs/get-started/aws-azure-gcp-service-comparison)
- [AWS: What is AWS Well-Architected Framework?](https://docs.aws.amazon.com/wellarchitected/latest/userguide/waf.html) and [Cloud Workloads](https://docs.aws.amazon.com/wellarchitected/latest/framework/workloads.html)
- [Microsoft Azure Well-Architected Framework pillars](https://learn.microsoft.com/en-us/azure/well-architected/pillars)
- [Google Cloud Well-Architected Framework](https://docs.cloud.google.com/architecture/framework)
- [AWS: Availability Zone IDs for your AWS resources](https://docs.aws.amazon.com/ram/latest/userguide/working-with-az-ids.html)
- [AWS service quotas](https://docs.aws.amazon.com/general/latest/gr/aws_service_limits.html)

_Last reviewed: 2026-12_
