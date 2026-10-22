# OFF304 · Cloud and Container Security Testing

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 3 · 6 | 4 (≈ 120 hours) | L2 → L3 | [CS213 Security Foundations](../../../../02_year_2_core_computer_science/semester_4/CS213_security_foundations/README.md); [OFF301](../OFF301_ethics_law_rules_of_engagement_and_methodology/README.md) and [OFF303](../OFF303_network_and_infrastructure_security_testing/README.md) strongly recommended first | [OFF305](../OFF305_reporting_remediation_and_bug_bounty_practice/README.md), [OFF404](../../year_4/OFF404_vulnerability_research_secure_code_review/README.md), [SAR401 Cloud Security Architecture](../../../security_architecture/year_4/SAR401_cloud_security_architecture/README.md) |

Part of the [Ethical Hacking and Offensive Security (Authorized Testing) major](../../README.md).

**Scope of this course, stated plainly.** The catalogue title is "Cloud and Container Security Testing". The content is scoped to concepts, defence and legal labs. Cloud testing has a hard constraint that does not exist on your own hardware: the infrastructure is shared, so an action that would be a finding on your own server can affect other tenants and breach your provider's contract. This course therefore teaches cloud assessment the way professionals actually do it — **read-only review first**, identity and configuration analysis against benchmarks, then narrowly scoped behavioural checks inside your own account with the provider's published policy in hand. You learn why each weakness class exists, how to find it by review, how to harden it, and how it looks in cloud audit logs. You will not find exploitation procedures, container-escape techniques, credential-theft recipes or anything aimed at infrastructure you do not own.

**Where you practise.** Your own cloud account on a free tier (or a local emulation such as LocalStack and a local Kubernetes cluster with kind or minikube), plus training environments built for this purpose and deployed into your own account: CloudGoat (Rhino Security Labs), flaws.cloud (Scott Piper, a public learning site whose author invites testing), Kubernetes Goat (Madhu Akula), and the OWASP training applications in containers. You read your provider's penetration-testing policy before any lab and record the clause that authorises each activity.

## Why this course matters now

Almost every new system is deployed into someone else's data centre, and the failures have moved with it. The dominant cloud incident pattern is not a kernel exploit; it is an identity or configuration mistake — an over-permissive role, a public storage bucket, a long-lived access key in a repository, a workload that can read the instance metadata service and mint credentials, a container registry with no provenance. Mandiant's *M-Trends 2026* reports stolen credentials among the leading initial vectors and tracks abuse of software-as-a-service and token trust relationships; CISA's 2025 directives on edge and identity compromise show the same pattern at national scale. Tooling has industrialised the easy half: cloud security posture management, policy-as-code admission control, image scanning and infrastructure-as-code scanning now catch the known misconfigurations before deployment. What is scarce is someone who can read an identity policy graph and say what it actually permits, test whether a tenancy boundary holds, decide what is safe and lawful to test in a shared environment, and hand a platform team a fix expressed as infrastructure code.

## Learning outcomes

By the end you can:

1. **Determine** what you may lawfully test in a cloud environment: shared-responsibility boundaries, the provider's published testing policy, the account owner's authorisation, and third-party managed services.
2. **Review** cloud identity: policy evaluation logic, roles and trust policies, permission boundaries and organisation-level guardrails, and **identify** privilege-escalation paths as a review finding rather than by attempting them.
3. **Audit** a cloud account against CIS Foundations Benchmarks using open tooling (Prowler, ScoutSuite, CloudSploit-style scanners) and **convert** findings into infrastructure-as-code fixes.
4. **Explain and remove** the classic exposure classes: public object storage and snapshots, unencrypted data, over-wide security groups, exposed management interfaces, metadata-service credential exposure, and secrets in code and pipelines.
5. **Secure** the deployment pipeline: short-lived federated credentials instead of static keys, least-privilege pipeline roles, artefact signing and provenance (Sigstore, SLSA), SBOMs.
6. **Explain** container isolation from first principles (namespaces, cgroups, capabilities, user mapping, seccomp, mandatory access control) and **assess** a container configuration against it.
7. **Assess** a Kubernetes cluster's security posture: RBAC review, Pod Security Standards, admission policy, network policy, secrets handling, control-plane and node configuration, with kube-bench and policy-as-code.
8. **Test** tenancy isolation in a multi-tenant application and **design** the controls that make cross-tenant access structurally impossible.
9. **Read and extend** cloud audit telemetry: what each of your own assessment actions looks like in the provider's logs, and the detections a platform team should have.
10. **Report** cloud findings in the form a platform team can act on: the policy diff, the Terraform change, the admission rule, with blast radius and cost stated.

## Chapters and lessons

### Chapter 1 · What you may test, and who says so (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Shared responsibility, precisely | Who secures what in IaaS, PaaS, containers-as-a-service, serverless and SaaS; where your findings stop and the provider's begin | Draw the responsibility split for four service models and place ten controls |
| 1.2 Provider testing policies | AWS's published penetration-testing policy and its permitted-services list, Microsoft's rules of engagement, Google Cloud's acceptable-use position; prohibited activity (denial of service, testing other tenants, the provider's own planes) | Build a table of permitted and prohibited activities with the clause and date |
| 1.3 Authorisation in a cloud engagement | Who in the client organisation can authorise; which accounts and subscriptions; managed services and subprocessors; data residency and the DPDP Act | Write the cloud-specific scope annex for an illustrative client |
| 1.4 Read-only first | Why cloud assessment starts with a read-only audit role; what read-only cannot answer; staged escalation with written approval per stage | Define three assessment stages and the approval each needs |

**Check your understanding:** Why is a denial-of-service test on your own cloud instance still a contract breach? Why does read-only access find most cloud findings? Which parties must agree before you test a SaaS integration?

### Chapter 2 · Cloud identity, the real attack surface (weeks 2–3)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 How a policy decision is made | Principals, actions, resources, conditions; explicit deny, organisation guardrails, permission boundaries, resource policies, session policies; the evaluation order | Predict the outcome of ten policy combinations, then verify with the policy simulator |
| 2.2 Roles and trust | Assume-role trust policies, external IDs, cross-account access, confused-deputy risk, federation from an identity provider, workload identity | Review five trust policies and rate each for over-breadth |
| 2.3 Escalation paths as a review finding | Why permissions to create roles, attach policies, run code as a role, or modify compute user data are effectively administrative; mapping these as a graph | Map the escalation graph in a deliberately misconfigured training account |
| 2.4 Guardrails and least privilege in practice | Service control policies, permission boundaries, conditions on tags and network, access analysers, right-sizing from usage data | Reduce an over-privileged role to least privilege using usage data; prove nothing broke |
| 2.5 Human and machine identity hygiene | Long-lived keys, key rotation and elimination, break-glass accounts, MFA for humans, no shared credentials, short-lived tokens for machines | Replace a static key workflow with federated short-lived credentials |

**Check your understanding:** Why is `iam:PassRole` (or its equivalents) an administrative permission in effect? Why does an explicit deny in one place not make a policy safe? What usage data justifies removing a permission?

### Chapter 3 · Exposure and configuration review (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Storage and data | Public buckets and objects, bucket policies vs access control lists vs public-access blocks, snapshots and images shared publicly, encryption at rest and key ownership, backup exposure | Audit and fix storage exposure in a training account |
| 3.2 Network exposure | Security groups and network ACLs, exposed management ports, load balancer and API gateway configuration, private endpoints, egress control | Produce the exposure inventory and close it with least-privilege rules |
| 3.3 The metadata service | Why workload credentials are reachable from inside an instance, how server-side request forgery turns into credential access, and the structural defences (IMDSv2-style session requirements, hop limits, disabling it where unused, scoped roles) | Harden two instances and verify the change from inside |
| 3.4 Logging and monitoring posture | Audit logs enabled in every region and account, log integrity and retention, centralised collection, cloud-native detection services, config recording | Enable the full baseline and show the evidence trail for one action |
| 3.5 Benchmark auditing | CIS Foundations Benchmarks, Prowler and ScoutSuite, posture management concepts, triaging a 500-finding report | Run two tools, deduplicate, and produce a 20-item prioritised plan |

**Check your understanding:** Why is "the bucket is private" not enough to say data is safe? Why does hop-limit configuration matter for a containerised workload? What is the first log you would turn on in a brand-new account?

### Chapter 4 · Pipelines, supply chain and secrets (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Secrets everywhere | Secrets in repositories, images, environment variables, build logs, infrastructure state files; secret managers and parameter stores; detection and rotation after exposure | Scan a repository and an image for secrets; design the rotation runbook |
| 4.2 Pipeline identity | Static keys in continuous integration vs OpenID Connect federation to a scoped role; branch and environment conditions; protecting deployment roles | Convert a pipeline to federated credentials with branch conditions |
| 4.3 Build and artefact integrity | Dependency confusion, image provenance, Sigstore signing and verification, SLSA levels, SBOM generation and use (CycloneDX, SPDX) | Sign and verify an image; block an unsigned image at deployment |
| 4.4 Infrastructure as code review | Scanning Terraform and manifests (Checkov, tfsec, Trivy config), state file protection, drift, policy as code in the pipeline | Review a flawed Terraform module and fix ten findings |

**Check your understanding:** Why is an exposed secret in git history still exposed after you delete the file? What does OpenID Connect federation remove that key rotation cannot? Why is an SBOM useful only if you can query it fast?

### Chapter 5 · Container isolation from first principles (weeks 6–7)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 What a container is | Namespaces, cgroups, capabilities, union filesystems; a container is a process with restrictions, not a virtual machine | Build a container by hand from namespaces and explain each restriction |
| 5.2 Where isolation weakens | Privileged containers, added capabilities, host namespace sharing, host path mounts, the container socket, running as root, kernel version dependence | Audit ten container specifications and rank them by isolation strength |
| 5.3 Hardening a container | Rootless and non-root users, read-only filesystems, dropped capabilities, seccomp and AppArmor/SELinux profiles, resource limits, minimal and distroless base images | Harden a provided workload until it passes your own checklist |
| 5.4 Image security | Layer inspection, vulnerability scanning (Trivy, Grype), base-image lifecycle, pinning by digest, registry authentication and private registries | Scan and rebuild an image; reduce findings and image size, measured |
| 5.5 Stronger isolation | User namespaces, gVisor and Kata-style sandboxing, microVMs, when a tenant boundary needs a hypervisor rather than a namespace | Recommend an isolation model for three multi-tenant scenarios |

**Check your understanding:** Why does mounting the container runtime socket into a container give away the host? Why is "non-root" not the same as "unprivileged"? When is a namespace not an acceptable tenancy boundary?

### Chapter 6 · Kubernetes security assessment (weeks 8–9)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 The cluster's trust model | API server, etcd, kubelet, controllers, service accounts and their tokens, node identity; what each component trusts | Draw the cluster trust diagram and mark every credential |
| 6.2 RBAC review | Roles and bindings, wildcard verbs and resources, dangerous permissions (secrets read, pod exec, workload creation), aggregated roles, auditing bindings at scale | Audit a cluster's RBAC and list every effectively administrative binding |
| 6.3 Workload policy | Pod Security Standards (privileged, baseline, restricted) and admission enforcement with Kyverno or Gatekeeper; mutating vs validating policy; exceptions | Enforce `restricted` on one namespace and fix the workloads it breaks |
| 6.4 Network and secrets | Default-allow networking and network policies, service mesh mutual TLS, secrets at rest and encryption providers, external secret stores | Write default-deny network policies and prove the application still works |
| 6.5 Control plane and nodes | kube-bench against CIS Kubernetes Benchmark, kubelet configuration, anonymous access, audit logging, managed vs self-managed responsibilities, NSA/CISA Kubernetes hardening guidance | Audit a cluster with kube-bench and remediate the top findings |
| 6.6 Runtime detection | Falco or equivalent rules, audit log analysis, what suspicious workload behaviour looks like, mapping to ATT&CK for Containers | Write three runtime rules and validate them in your own cluster |

**Check your understanding:** Why is "can create pods in a namespace" close to "can read every secret in that namespace"? Why does enforcing the restricted profile break so many images? What does the audit log show that runtime detection does not, and vice versa?

### Chapter 7 · Serverless, managed services and multi-tenancy (week 10)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Serverless security | Function identity and over-broad roles, event sources as untrusted input, dependency bloat, timeouts and cost-based abuse, logging of sensitive data | Review a function set: least-privilege roles, input validation, log hygiene |
| 7.2 Managed data services | Public endpoints, authentication modes, encryption and key custody, backup exposure, cross-account sharing | Harden a managed database and prove the private path is the only path |
| 7.3 Tenancy isolation in SaaS | Tenant context in tokens vs in requests, pooled vs silo data models, row-level security, shared caches and queues, tenant-scoped keys | Test tenancy isolation on a multi-tenant training application and fix one gap structurally |
| 7.4 Cost and availability as security properties | Resource-exhaustion abuse, quotas and budgets, rate limits, why an unbounded autoscaler is a vulnerability | Add quotas, limits and budget alarms; show the effect under load |

**Check your understanding:** Why is an event source a trust boundary? Why does a pooled data model need row-level security rather than careful queries? How can a scaling policy become a financial denial of service?

### Chapter 8 · Reporting, detection and AI (weeks 11–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Reporting for platform teams | Findings as policy diffs and Terraform changes, blast radius, cost of the fix, grouping by control rather than resource, prioritising with exposure and identity reach | Write a report where every finding ships as a pull request |
| 8.2 Detection gap analysis | Replaying your audit activity against cloud audit logs and cloud-native detection; which of your actions were visible; rules to close the gaps | Produce the gap table and three new detections |
| 8.3 Compliance mapping | CIS Benchmarks, ISO/IEC 27001 and 27017, CSA Cloud Controls Matrix, sector expectations in India (CERT-In log retention, RBI and SEBI frameworks for regulated entities) | Map one account's posture to a chosen framework |
| 8.4 AI in cloud security work | Where assistants help (explaining a policy document, drafting Terraform and policy-as-code, summarising posture reports, writing detections) and where they fail (invented actions and conditions, wrong service behaviour, over-permissive generated policies) | Measure your assistant on 20 policy questions you can verify; count over-permissive suggestions |
| 8.5 Agents with cloud credentials | Why an AI agent holding cloud credentials is a privileged identity: scoping, approval gates, audit, never production write access, prompt injection through cloud resource content | Threat-model an AI agent in your pipeline and apply three controls |

**Check your understanding:** Why does a platform team prefer a pull request to a finding? Which of your read-only actions were invisible in the audit log, and why does that matter? What is the minimum control set before an agent gets any cloud credential?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Policy and authorisation research | Permitted-activity table |
| 2 | 2 | Lab 2 · Policy evaluation and trust review | Prediction accuracy score |
| 3 | 2 | Lab 3 · Escalation graph and least-privilege reduction | Graph; **P1 due** |
| 4 | 3 | Lab 4 · Exposure audit and benchmark run | 20-item plan |
| 5 | 4 | Lab 5 · Secrets, federation and signing | Federated pipeline |
| 6 | 5 | Lab 6 · Container from scratch, then hardened | Hardened workload |
| 7 | 5 | Lab 7 · Image scanning and rebuild | Measured reduction |
| 8 | 6 | Lab 8 · RBAC audit and admission policy | Administrative bindings list |
| 9 | 6 | Lab 9 · kube-bench, network policy, runtime rules | **P2 due** |
| 10 | 7 | Lab 10 · Serverless, managed services, tenancy | Tenancy fix |
| 11 | 8 | Lab 11 · Report as pull requests | Report draft |
| 12 | 8 | Lab 12 · Detection gap analysis | Gap table, detections |
| 13 | 8 | Lab 13 · AI assistance, measured; agent threat model | Error table |
| 14 | 8 | P3 workshop and platform-team debrief | **P3 due** |
| 15 | Review | Practical exam: audit an unseen misconfigured account and cluster | Final exam (AI off) |

## Working with AI in this course

- **Use AI for:** explaining a provider's policy language, drafting Terraform, Kyverno/Gatekeeper policies and detection rules, summarising a 500-finding posture report into themes, and translating findings into developer-facing fixes.
- **Do without AI (drills):** policy evaluation predictions in Lab 2, the RBAC audit, the escalation graph, the final practical. Reading an identity policy correctly is the core skill and it does not transfer to a tool.
- **Verify AI output by:** running the provider's own policy simulator or `kubectl auth can-i` against every generated policy; applying the change in your own account and reading the audit log; checking every action, condition key, API field and resource type against the provider's documentation; reviewing every generated policy for over-breadth before it is applied.
- **Where AI still fails here (show it, do not assume it):** Lab 13 measures it. Assistants invent IAM action names and condition keys, mix up provider services, and generate policies that are far wider than asked for — a wildcard in a generated policy is a real production risk, not a style issue. The wider evidence base is the same as elsewhere in this major: Veracode's 2025 report found OWASP Top 10 weaknesses in 45% of security-relevant generated-code tasks, and Spracklen et al. (USENIX Security 2025) measured recommendations of packages that do not exist.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs 1–13 | 25% |
| P1 · Identity review and least-privilege rebuild | 10% |
| P2 · Container and Kubernetes hardening | 20% |
| P3 · Full cloud assessment with fixes as code | 25% |
| Final practical (AI off) | 20% |

**Mastery gate.** You pass when you can, on an unseen misconfigured account and cluster in one working day and without AI tools: (1) state what you are permitted to test and under which policy clause; (2) produce the identity escalation graph and name every effectively administrative permission and binding; (3) report the ten highest-risk configuration findings with evidence, blast radius and a fix expressed as infrastructure code or policy; (4) prove or disprove one claimed isolation boundary (tenant, namespace or network) with evidence; (5) deliver a detection gap table from your own activity; (6) show that no action you took was outside the provider's policy or the written scope.

## Industry reality

Cloud and container assessment is done by cloud security engineers, platform security teams, consultancies and product security teams; in India it is also central to the security reviews demanded before enterprise procurement and to CERT-In's log-retention expectations. Public anchors used in this course: the CIS Foundations Benchmarks and CIS Kubernetes Benchmark; Kubernetes' own Pod Security Standards and RBAC documentation; the NSA/CISA Kubernetes Hardening Guidance; MITRE ATT&CK for Containers; Sigstore and SLSA for artefact provenance; the providers' published penetration-testing policies; and the training environments CloudGoat, flaws.cloud and Kubernetes Goat. The architecture counterpart is [SAR401 Cloud Security Architecture](../../../security_architecture/year_4/SAR401_cloud_security_architecture/README.md).

**Interview questions from this course**

1. *A client asks for a "cloud penetration test". What do you propose?* Strong answer: a staged engagement — identity and configuration review with a read-only audit role first, then application testing in scope, then narrowly agreed behavioural checks; the provider's testing policy quoted; account owner authorisation; explicit exclusion of provider-plane and other tenants; deliverables as policy and infrastructure-code changes.
2. *How do you find privilege escalation in a cloud account without attempting it?* Strong answer: enumerate principals and policies read-only, evaluate effective permissions, build the graph of permissions that let a principal change identity (role creation, policy attachment, passing roles, running code as a role, modifying compute configuration), confirm with the policy simulator, report with the chain and the fix.
3. *Why is the instance metadata service such a common factor in cloud breaches?* Strong answer: it hands workload credentials to anything that can make a request from inside the workload, so a request-forgery flaw becomes credential access; defences are session-based access, hop limits, disabling it where unused, scoped and short-lived roles, egress controls, and detection on unusual credential use.
4. *What is the fastest way to raise a Kubernetes cluster's security posture?* Strong answer: enforce the restricted Pod Security Standard with an admission policy, remove wildcard RBAC and secret-read bindings, default-deny network policies, encrypt secrets and prefer an external store, run kube-bench against the CIS benchmark on control plane and nodes, enable audit logging and basic runtime rules — then fix the workloads that break, with exceptions documented.
5. *Your scanner reports 500 cloud misconfigurations. What do you do?* Strong answer: deduplicate to controls, map to identity reach and internet exposure, verify the top findings, express each fix as a Terraform or policy change, propose guardrails (service control policies, admission policy, pipeline checks) that prevent recurrence, and report by theme with a 30/60/90 plan.

## Resources (free first)

- **Provider policies:** [AWS penetration testing policy](https://aws.amazon.com/security/penetration-testing/) · Microsoft penetration testing rules of engagement · Google Cloud acceptable use policy and support guidance
- **Benchmarks and guidance:** [CIS Benchmarks (cloud and Kubernetes)](https://www.cisecurity.org/cis-benchmarks) · [Kubernetes Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/) · [Kubernetes RBAC documentation](https://kubernetes.io/docs/reference/access-authn-authz/rbac/) · NSA and CISA, *Kubernetes Hardening Guide* · [NIST SP 800-190 (Application Container Security Guide)](https://csrc.nist.gov/pubs/sp/800/190/final) · [CSA Cloud Controls Matrix](https://cloudsecurityalliance.org/research/cloud-controls-matrix)
- **Tools:** [Prowler](https://github.com/prowler-cloud/prowler) · [ScoutSuite](https://github.com/nccgroup/ScoutSuite) · [Trivy](https://github.com/aquasecurity/trivy) · [kube-bench](https://github.com/aquasecurity/kube-bench) · [Kyverno](https://kyverno.io/) · [OPA Gatekeeper](https://open-policy-agent.github.io/gatekeeper/) · [Falco](https://falco.org/) · [Checkov](https://www.checkov.io/) · [Sigstore](https://www.sigstore.dev/) · [SLSA](https://slsa.dev/) · [LocalStack](https://www.localstack.cloud/) · [kind](https://kind.sigs.k8s.io/)
- **Legal training environments:** [CloudGoat](https://github.com/RhinoSecurityLabs/cloudgoat) · [flaws.cloud](http://flaws.cloud/) · [Kubernetes Goat](https://github.com/madhuakula/kubernetes-goat) · [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) in containers
- **Taxonomies:** [MITRE ATT&CK for Containers](https://attack.mitre.org/matrices/enterprise/containers/) · [CWE](https://cwe.mitre.org/)

## Sources

All checked 2026-10.

- AWS, customer support policy for penetration testing — https://aws.amazon.com/security/penetration-testing/
- Center for Internet Security, CIS Benchmarks (cloud foundations and Kubernetes) — https://www.cisecurity.org/cis-benchmarks
- Kubernetes documentation, Pod Security Standards — https://kubernetes.io/docs/concepts/security/pod-security-standards/ ; RBAC — https://kubernetes.io/docs/reference/access-authn-authz/rbac/
- NIST, SP 800-190, *Application Container Security Guide* (2017) — https://csrc.nist.gov/pubs/sp/800/190/final
- Google Cloud / Mandiant, *M-Trends 2026* (initial infection vectors, credential theft, SaaS and token abuse) — https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026
- CERT-In directions of 28 April 2022 under §70B(6) of the IT Act, 2000 (log retention within India) — https://www.cert-in.org.in/
- SLSA specification — https://slsa.dev/ ; Sigstore — https://www.sigstore.dev/
- Veracode, "AI-Generated Code Poses Major Security Risks in Nearly Half of All Development Tasks" (30 Jul 2025) — https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
- Spracklen et al., "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs", USENIX Security 2025 — https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen

_Last reviewed: 2026-10_
