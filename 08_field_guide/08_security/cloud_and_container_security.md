# Cloud and container security

> Keeping rented infrastructure safe, where one wrong line of configuration can matter more than any line of code.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 25 minutes | [Docker and containers](../05_cloud_and_operations/docker_and_containers.md), [Kubernetes](../05_cloud_and_operations/kubernetes.md), [Identity and access management](identity_and_access_management.md) | [SAR401](../../03_majors/security_architecture/year_4/SAR401_cloud_security_architecture/README.md), [OV01A](../../04_overlaps/OV01_cloud_security/OV01A_cloud_security_posture_detection_and_response/README.md), [OV01B](../../04_overlaps/OV01_cloud_security/OV01B_kubernetes_and_container_security/README.md), [OFF304](../../03_majors/ethical_hacking_offensive_security/year_3/OFF304_cloud_and_container_security_testing/README.md) |

## What it is and why it exists

A student team deploys a project to the cloud. To get it working, they give the server full access to the storage service and make one storage bucket public for a quick test. The demo goes well. Nobody changes the settings back. No software flaw is needed for that data to be read: the system is doing exactly what it was configured to do.

In the cloud, servers, networks, disks and permissions are all created through an **API** (a programming interface). Anyone holding the right credentials can reach that API from anywhere. So two things decide safety: **who may call it**, and **how things are configured**.

Terms used on this page:

- **Container:** a process that runs with its own view of files, network and other processes, while sharing the host's kernel.
- **Image:** the packaged files a container starts from.
- **IAM** (identity and access management): the service that decides who may do what.
- **Policy:** a document listing allowed or denied actions on resources.
- **Posture:** the overall state of your configuration, safe or not, at one moment.

## How it works

### Shared responsibility

A cloud provider secures some layers and you secure the rest. Amazon describes it as the provider handling security **of** the cloud and the customer handling security **in** the cloud. The line moves with the kind of service.

| Layer | Virtual machine | Managed platform or serverless | Software as a service |
|---|---|---|---|
| Buildings, hardware, hypervisor | Provider | Provider | Provider |
| Operating system patches | **You** | Provider | Provider |
| Application code and dependencies | **You** | **You** | Provider |
| Who may access what | **You** | **You** | **You** |
| Your data and how it is classified | **You** | **You** | **You** |

The bottom two rows never move to the provider. The exact split differs per service, so read the documentation of each one you use.

### IAM: where most of the risk sits

In AWS, every request is refused unless some policy allows it, and an explicit deny beats any allow (the root account is a special case). Other providers differ in detail but follow the same idea of deny by default.

Common mistakes and their fixes:

| Mistake | Fix |
|---|---|
| `*` for actions or resources "to make it work" | List the actions used and name the resources |
| Long-lived access keys in code or CI | Roles and temporary credentials for workloads |
| Daily work with the root or owner account | Separate identities, root locked away with MFA |
| Sign-in with a password only | Multi-factor authentication (MFA), preferably passkeys or security keys |
| Permissions and users that nobody removes | Review last-used data and delete |
| Resources shared publicly or with another account by accident | Scan for public and cross-account access |

Providers offer tools that help, such as IAM Access Analyzer in AWS, which can check policies and suggest narrower ones from recorded activity.

### Posture: find drift before someone else does

Typical posture problems are public storage, management ports open to the whole internet, disks or databases without encryption, and logging switched off.

Two controls work together:

1. **Before deployment:** describe infrastructure as code (see [infrastructure as code](../05_cloud_and_operations/infrastructure_as_code.md)) and check it in CI against written rules. This is **policy as code**.
2. **After deployment:** scan the live account on a schedule, because people also change things by hand. Tools that do this are often sold as **CSPM** (cloud security posture management).

Guardrails set above individual accounts, such as organisation-wide policies, stop whole classes of mistake, for example "nobody may turn off audit logging".

### Containers: the image

A container is not a small virtual machine. All containers on a host share one kernel, so a kernel flaw or a generous setting can let one reach beyond its box. Treat the boundary as useful but not absolute.

- Start from a **small base image**. Fewer programs means fewer flaws and fewer tools for an intruder.
- **Scan images** for known vulnerabilities, misconfiguration and secrets. Trivy is one open-source scanner. By default it exits with code 0 even when it finds issues, so set the exit code option if a CI job should fail.
- **Never copy secrets into an image.** A later layer that deletes the file does not remove it from the earlier layer.
- Run as a **non-root user**.
- Deploy by **digest** (the image's hash), not by a tag that can be moved. See [secure coding and supply chain](secure_coding_and_supply_chain.md) for signing.

### Kubernetes: the cluster

```mermaid
flowchart TD
    U["Person or pipeline sends a manifest"] --> AU["Authentication: who is this?"]
    AU --> RB["RBAC: may they do this?"]
    RB --> AD["Admission: does the pod meet the rules?"]
    AD -->|"no"| X["Rejected"]
    AD -->|"yes"| RUN["Pod runs"]
    RUN --> NP["Network policy limits who it can talk to"]
    RUN --> RT["Runtime detection watches what it does"]
```

**RBAC** (role-based access control) grants verbs on resource types to users and service accounts. Be careful with the right to create pods: whoever can create a pod in a namespace can read the Secrets in that namespace through it.

**Pod Security Standards** define three levels:

| Level | Meaning |
|---|---|
| **Privileged** | No restrictions. Only for trusted system components |
| **Baseline** | Blocks known ways to gain extra privilege, while ordinary pods still run |
| **Restricted** | Current hardening practice: non-root, no privilege escalation, all capabilities dropped, a seccomp profile set |

The built-in Pod Security Admission applies a level per namespace in three modes: `enforce` rejects, `warn` tells the user, `audit` records. Start with `warn` and `audit`, fix what appears, then enforce.

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: shop
  labels:
    pod-security.kubernetes.io/enforce: baseline
    pod-security.kubernetes.io/warn: restricted
    pod-security.kubernetes.io/audit: restricted
```

A container that meets the Restricted requirements declares it like this:

```yaml
securityContext:
  runAsNonRoot: true
  runAsUser: 10001
  allowPrivilegeEscalation: false
  capabilities:
    drop: ["ALL"]
  seccompProfile:
    type: RuntimeDefault
```

**Network policies.** By default, every pod can talk to every other pod. A default-deny policy closes that, and you then allow each needed path. The network plugin must support policies, or they are silently ineffective.

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny
  namespace: shop
spec:
  podSelector: {}
  policyTypes: ["Ingress", "Egress"]
```

Denying egress also blocks DNS lookups, so add an allow rule for your cluster's DNS service.

**Secrets.** A Kubernetes Secret is base64 encoded, which is not encryption. By default it is stored unencrypted in etcd, the cluster's database. Turn on encryption at rest, limit who can read Secrets, or keep them in an external secret manager.

**Runtime detection.** Scanning checks what is in the image. Runtime tools watch what the running container does. Falco, a CNCF project, observes system calls and raises an alert when behaviour matches a rule, such as a shell starting inside a web server container. Send these alerts, with cloud audit logs, to the monitoring described in [security operations](security_operations.md).

## Worked example

A small policy linter. It reads AWS-style policy statements and flags broad grants. The bucket names are made up. Real analysers know far more about each action.

```python
def as_list(value):
    return value if isinstance(value, list) else [value]

def lint(statement):
    """Return (severity, message) pairs for one Allow statement."""
    if statement["Effect"] != "Allow":
        return []
    found = []
    actions = [a.lower() for a in as_list(statement.get("Action", []))]
    resources = as_list(statement.get("Resource", []))
    unconditional = "Condition" not in statement
    if "NotAction" in statement or "NotResource" in statement:
        found.append(("HIGH", "Allow with NotAction/NotResource grants all that is not listed"))
    if statement.get("Principal") in ("*", {"AWS": "*"}) and unconditional:
        found.append(("HIGH", "anyone at all may do this"))
    for action in actions:
        if action == "*":
            found.append(("HIGH", "every action in every service"))
        elif action.endswith(":*"):
            found.append(("HIGH", f"every action of {action[:-2]}"))
        elif "*" in action:
            found.append(("LOW", f"wildcard {action}: check what it matches"))
    if "*" in resources and unconditional:
        found.append(("MEDIUM", "applies to every resource"))
    if "iam:passrole" in actions and "*" in resources:
        found.append(("HIGH", "may hand any role to a service"))
    return found

statements = [
    {"Sid": "ReadReports", "Effect": "Allow", "Action": "s3:GetObject",
     "Resource": "arn:aws:s3:::example-reports/*"},
    {"Sid": "MakeItWork", "Effect": "Allow", "Action": "s3:*", "Resource": "*"},
    {"Sid": "Deploy", "Effect": "Allow", "Action": ["iam:PassRole", "ec2:Describe*"],
     "Resource": "*"},
    {"Sid": "AllButIam", "Effect": "Allow", "NotAction": "iam:*", "Resource": "*"},
    {"Sid": "Website", "Effect": "Allow", "Principal": "*", "Action": "s3:GetObject",
     "Resource": "arn:aws:s3:::example-site/*"},
    {"Sid": "KeepBuckets", "Effect": "Deny", "Action": "s3:DeleteBucket", "Resource": "*"},
]

high = 0
for statement in statements:
    findings = lint(statement)
    print(f"{statement['Sid']}: {'clean' if not findings else ''}".rstrip())
    for severity, message in findings:
        high += severity == "HIGH"
        print(f"  {severity:6} {message}")
print(f"{high} high finding(s): {'fail the build' if high else 'pass'}")
```

Output:

```text
ReadReports: clean
MakeItWork:
  HIGH   every action of s3
  MEDIUM applies to every resource
Deploy:
  LOW    wildcard ec2:describe*: check what it matches
  MEDIUM applies to every resource
  HIGH   may hand any role to a service
AllButIam:
  HIGH   Allow with NotAction/NotResource grants all that is not listed
  MEDIUM applies to every resource
Website:
  HIGH   anyone at all may do this
KeepBuckets: clean
4 high finding(s): fail the build
```

Two findings need judgement. Some read-only "describe" calls cannot be limited to one resource, and a public website bucket may be public on purpose. The right response is an explicit, reviewed exception with an owner, not a weaker linter.

## Where it is used

- **CI pipelines** check infrastructure code, images and manifests before anything is deployed.
- **Platform teams** ship safe defaults (templates that are private, encrypted and logged) so product teams do not start from blank files. See [platform engineering](../05_cloud_and_operations/platform_engineering.md).
- **Audits** ask for evidence of access reviews, encryption and logging. See [privacy and compliance](privacy_and_compliance.md).
- **Authorised testing** of cloud environments checks whether these controls hold. It needs the account owner's written permission and must follow the provider's testing rules. See [penetration testing](penetration_testing.md), which lists legal practice labs.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Managed services | Less to patch and harden yourself | Less control, provider-specific features |
| One account per team or environment | A mistake stays inside one boundary | More setup, cross-account access to manage |
| Enforce Restricted everywhere | Strong default for pods | Older software may need changes or an exception |
| Virtual machine or sandbox isolation for untrusted code | A much stronger boundary than a plain container | More memory, slower start |
| Block deployments on findings | Problems never reach production | Needs an exception path for emergencies |

If you run code that strangers upload, do not rely on an ordinary container alone. Use stronger isolation, no cloud credentials, and no network unless required.

## Common mistakes

1. **Believing the provider secures everything.** Your permissions, data and settings remain yours.
2. **Testing with a public bucket or an open port "for now".** Temporary settings live for years. Use short-lived signed links or a private path instead.
3. **Mounting the host file system or container runtime socket into a pod.** That gives the pod control over the node.
4. **Creating a default-deny policy without checking enforcement.** Test that a blocked connection really fails, in your own cluster.
5. **Scanning images once, at build time.** New flaws are published daily. Rescan what is running.
6. **Turning on every log and watching none.** Decide who receives which alert.

## What strong engineers know

- **Identity is the perimeter.** A leaked key with broad rights bypasses every firewall, because the cloud API is built to be reached from outside. Time spent removing long-lived keys and narrowing roles usually pays back most.
- **Think in blast radius.** For each workload, ask what an intruder could reach if it were fully taken over. Separate accounts, narrow roles and default-deny networking all shrink that answer.
- **Preventive guardrails beat detective reports.** A rule that makes public storage impossible saves more work than a weekly list of public buckets. Keep the reports for what cannot be prevented.
- **The console is where drift begins.** A hand-made fix during an incident disappears at the next deployment, or worse, stays unrecorded. Put it back into code the same week.
- **Audit logs are your memory.** Without them you cannot say what a stolen credential did. Store them where the account that generates them cannot delete them.

## Practice

1. **Extend the linter (45 min).** Add a rule for statements that allow `iam:CreateAccessKey` on every resource. *Done when* a new statement is flagged and `ReadReports` stays clean.
2. **Harden a manifest (1 hour).** Take any deployment YAML of your own and add the Restricted settings, resource limits and a digest-pinned image. *Done when* you can name what each added line prevents.
3. **Default deny in your own cluster (half a day).** In a local test cluster whose network plugin supports policies, add default-deny and then allow only web to API to database. *Done when* the allowed paths work and a direct web-to-database connection fails.
4. **Review a free-tier account (1 hour).** On an account you own, check root MFA, unused keys, public storage and audit logging. *Done when* each has a written status and a fix.

## Check yourself

<details><summary>1. You use a managed database. Is the provider responsible if the data leaks because the database accepted connections from anywhere with a weak password?</summary>

No. The provider runs the database software and machines. Network access rules, accounts and passwords are your configuration.
</details>

<details><summary>2. A policy allows an action and another explicitly denies it. What happens in AWS?</summary>

The request is denied. An explicit deny overrides any allow.
</details>

<details><summary>3. Why is a Kubernetes Secret not protected by its base64 form?</summary>

Base64 is an encoding that anyone can reverse without a key. Protection comes from encryption at rest, access control and limiting which pods can use the Secret.
</details>

<details><summary>4. A clean image scan passed last month. Why scan again?</summary>

The image did not change, but knowledge did. Vulnerabilities found since then apply to the same files.
</details>

<details><summary>5. What can a runtime detector see that an image scanner cannot?</summary>

Behaviour: a new process, an unexpected network connection or a file write while the container runs, including behaviour caused by an unknown flaw or a stolen credential.
</details>

## Watch and read

- [Bryan Cantrill on Jails and Solaris Zones](https://www.youtube.com/watch?v=hgN8pCMLI2U), Papers We Love. Where container isolation came from, and what it was designed to do.
- [AWS Lambda Under the Hood](https://www.youtube.com/watch?v=QdzV04T_kec), re:Invent 2018. How one provider isolates code from many customers.
- [Kubernetes documentation: Security Checklist](https://kubernetes.io/docs/concepts/security/security-checklist/). A short list to check a cluster against.
- [NIST SP 800-190, Application Container Security Guide](https://csrc.nist.gov/pubs/sp/800/190/final). Older (2017), still a clear map of container risks.

## Sources

Checked December 2026.

- [AWS Well-Architected: Shared responsibility](https://docs.aws.amazon.com/wellarchitected/latest/framework/sec-shared-responsibility.html)
- [AWS IAM: Policy evaluation, explicit and implicit deny](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html)
- [AWS IAM: Security best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [Trivy documentation: container images](https://trivy.dev/docs/latest/guide/target/container_image/)
- [Kubernetes: Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/)
- [Kubernetes: Pod Security Admission](https://kubernetes.io/docs/concepts/security/pod-security-admission/)
- [Kubernetes: Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
- [Kubernetes: Good practices for Secrets](https://kubernetes.io/docs/concepts/security/secrets-good-practices/)
- [CNCF: What is container runtime security?](https://www.cncf.io/blog/2023/09/08/introduction-what-is-container-runtime-security/)
- [NIST SP 800-190](https://csrc.nist.gov/pubs/sp/800/190/final)

_Last reviewed: 2026-12_
