# OFF304 · Labs and projects

**Targets and authority.** Every lab runs in an account, subscription or cluster **you own**, or in a local emulation (LocalStack, kind, minikube), or in a training environment you deployed into your own account (CloudGoat, Kubernetes Goat), or on flaws.cloud, whose author publishes it for learning. Before the first lab you record, for each provider you use, the clause in its published penetration-testing policy that covers your planned activity, with the date you read it. Shared infrastructure means a careless test can affect strangers, so the rules are stricter than in [OFF303](../OFF303_network_and_infrastructure_security_testing/README.md): no load or stress testing, no denial-of-service experiments, no scanning of provider endpoints, no activity against any resource that is not yours.

**Cost safety.** Set a budget alarm and a hard spending limit before the first lab, use free tiers and the smallest instance sizes, and destroy resources at the end of every session with `terraform destroy` or the equivalent. A forgotten cluster is a real bill. Lab 1 includes the cost guardrails as a graded deliverable.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Policy, authorisation and cost guardrails | Build the permitted/prohibited activity table from provider policies; write the cloud scope annex; set budgets, limits and destroy automation | Activity table with clauses and dates, scope annex, budget alarm evidence, teardown script | 3 h |
| 2 · Policy evaluation | Predict the outcome of ten identity policy combinations (identity, resource, boundary, organisation guardrail, explicit deny), then verify with the provider's policy simulator | Predictions, verified results, your accuracy score and an analysis of each miss | 4 h |
| 3 · Escalation graph and least privilege | Map the privilege-escalation graph in a deliberately misconfigured training account (review only, no attempts); then reduce one over-privileged role to least privilege using access and usage data | The graph with the permission that creates each edge, the reduced policy, evidence nothing broke | 5 h |
| 4 · Exposure audit | Audit storage, snapshots, network exposure, encryption, the metadata service and logging posture; run Prowler and ScoutSuite and reconcile them with a CIS Foundations Benchmark | Deduplicated findings, the 20-item prioritised plan, metadata-service hardening verified from inside an instance | 5 h |
| 5 · Secrets, federation and signing | Scan a repository and an image for secrets and write the rotation runbook; convert a pipeline from static keys to OpenID Connect federation with branch conditions; sign an image and block unsigned images at deployment | Scan results, rotation runbook, pipeline diff, signature verification and a blocked deployment | 5 h |
| 6 · Container from scratch, then hardened | Build a container by hand from namespaces, cgroups and capabilities; audit ten container specifications for isolation strength; harden one workload (non-root, read-only, dropped capabilities, seccomp, limits) | The hand-built container with each restriction explained, the ranked audit, the hardened specification and proof it still works | 5 h |
| 7 · Image security | Scan with Trivy and Grype, rebuild on a minimal base, pin by digest, measure the change | Before/after vulnerability counts and image sizes, the rebuilt Dockerfile, an SBOM | 4 h |
| 8 · RBAC and admission policy | Audit a cluster's RBAC for effectively administrative bindings; enforce the restricted Pod Security Standard on a namespace with Kyverno or Gatekeeper and fix what breaks | Binding audit, policy manifests, the list of workloads that broke and how you fixed each | 5 h |
| 9 · Cluster hardening and runtime rules | Run kube-bench against the CIS Kubernetes Benchmark, remediate the top findings, apply default-deny network policies, enable audit logging, write three Falco rules | Benchmark before/after, network policies with a connectivity test, audit log sample, validated runtime rules | 6 h |
| 10 · Serverless, managed services and tenancy | Review a function set for role breadth, input trust and log hygiene; make a managed database reachable only privately; test tenancy isolation on a multi-tenant training application and fix one gap structurally | Reviews with fixes, private-path proof, tenancy test matrix, the structural fix with a test | 5 h |
| 11 · Report as pull requests | Turn one audit's findings into a report where every finding ships as a Terraform or policy pull request, with blast radius and cost | Report, the pull requests, and a note on which fixes a platform team would reject and why | 4 h |
| 12 · Detection gap analysis | Replay your own assessment activity against cloud audit logs and native detection; build the gap table; write three detections | Gap table mapped to ATT&CK, the detection rules, evidence of them firing | 4 h |
| 13 · AI assistance, measured, and agent threat model | Ask an assistant 20 verifiable policy and service questions and grade them; generate five policies and measure over-breadth; threat-model an AI agent holding cloud credentials and apply three controls | Error table (invented actions, wrong service behaviour, over-permissive output), the threat model, the controls applied | 4 h |

## Projects

### P1 · Identity review and least-privilege rebuild (L1, ~6 hours)

**Real-world inspiration.** The most common serious cloud finding is not a vulnerability; it is a role that can do far more than its job. Every cloud security review begins and often ends with identity.

**What to build.** A full identity review of one account or subscription — a training environment such as CloudGoat deployed into your own account, or your own account after you deliberately build a realistic over-privileged set-up — followed by a rebuild of its permissions.

**Acceptance criteria**
- An inventory of every principal (human users, roles, service accounts, workload identities) with its effective permissions, how they are granted, and whether it is used.
- A privilege-escalation graph, built by review only, where every edge names the permission that creates it and the fix that removes it.
- Every long-lived credential identified, with a replacement design (federation, short-lived tokens, or removal).
- At least three roles reduced to least privilege using access and usage data, with evidence the dependent workload still functions.
- Guardrails added: at least one organisation-level restriction and one permission boundary or condition, with the escalation path they close.
- A one-page explanation for a non-specialist of what the worst-case blast radius was before and after.
- An authorisation record showing the account is yours and the activity is inside the provider's policy.

**Stretch goals.** Add an access-analyser-based review of resource policies for external access; write a policy-as-code rule that fails any future policy containing a wildcard action on a sensitive service; model the same account's permissions in a graph database and query for escalation paths automatically.

**What it proves to an employer.** You can read cloud identity and say what it really permits — the single most transferable cloud security skill.

### P2 · Container and Kubernetes hardening (L2, ~15 hours)

**Real-world inspiration.** Platform teams inherit clusters built for speed: privileged workloads, wildcard RBAC, default-allow networking, unsigned images, no runtime visibility. The job is to raise the floor without stopping delivery.

**What to build.** Take a deliberately insecure cluster and workload set (Kubernetes Goat, or a cluster you intentionally build badly from a documented specification) and produce a hardened version, as code, with proof at every step.

Deliverables:

1. **Baseline assessment:** kube-bench against the CIS Kubernetes Benchmark, RBAC audit, workload isolation audit, image inventory with scan results, network reachability inside the cluster, secrets handling review, audit and runtime visibility review.
2. **Threat model:** the cluster's trust diagram with every credential marked, the tenancy boundary claimed, and the abuse cases you will test.
3. **Hardening, as code:** admission policy enforcing the restricted Pod Security Standard with documented exceptions; RBAC rewritten with no wildcards and no unnecessary secret-read or exec permissions; default-deny network policies with explicit allows; secrets moved to an external store or encrypted with a managed key; images rebuilt minimal, scanned, pinned by digest and signature-verified at admission; node and control-plane settings corrected where you control them.
4. **Runtime detection:** rules for the behaviours your threat model predicted, validated in your own cluster, mapped to ATT&CK for Containers.
5. **Verification:** the whole assessment re-run, with a before/after table; the applications still working, proven by their own tests.
6. **Operations:** a document for the platform team explaining each control, what it breaks, how to request an exception, and what it costs.

**Acceptance criteria**
- kube-bench and the RBAC audit both improve measurably, with the remaining findings justified (managed-service responsibility, documented exception).
- No workload runs privileged, as root, with added capabilities, with host namespaces or with host path mounts, except documented exceptions with a compensating control.
- Admission policy blocks a deliberately non-compliant workload, demonstrated.
- Default-deny networking in place with the application's own tests passing.
- Unsigned image deployment blocked, demonstrated; every running image pinned by digest with a current scan.
- At least five runtime detections validated, each with the evidence of it firing in your cluster.
- The whole cluster is reproducible from code, and a teardown script removes everything.
- A classmate's review confirms no operational attack tooling or escape technique is included anywhere in the repository.

**Stretch goals.** Add a stronger isolation layer (gVisor or a microVM runtime) for one untrusted workload and measure the overhead; add policy checks to a CI pipeline so non-compliant manifests never reach the cluster; run a cost comparison of the hardened and unhardened clusters.

**What it proves to an employer.** You can walk into a fast-moving platform, raise its security floor with policy and code rather than documents, and leave the delivery teams able to keep shipping.

### P3 · Full cloud assessment with fixes as code (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** A cloud security review for a client whose product runs on managed services, containers and a pipeline. The report that gets acted on is the one that arrives as pull requests.

**What to build.** A complete, staged assessment of an unfamiliar cloud environment: swap environments with a classmate (each of you deploys a realistic, deliberately flawed environment from code and authorises the other in writing), or build and hand over a reference environment under your instructor's direction.

Deliverables:

1. **Engagement pack:** written authorisation from the account owner, the provider policy clauses that permit each planned activity, scope annex naming accounts, regions and services, rules of engagement with prohibited actions, cost limits, and an activity log.
2. **Staged plan:** stage 1 read-only review, stage 2 application and workload testing in scope, stage 3 any narrowly agreed behavioural check, each with its own approval.
3. **Execution:** identity review with an escalation graph; exposure and configuration audit against the CIS Foundations Benchmark; pipeline, secrets and supply-chain review; container and Kubernetes assessment; serverless and managed-service review; tenancy isolation validation; logging and detection posture review.
4. **Findings:** each with the control it breaks, CWE where applicable, severity using CVSS v4.0 with environmental metrics plus identity reach and internet exposure, evidence (read-only wherever possible), blast radius, and the fix.
5. **Fixes as code:** at least ten findings delivered as Terraform, Kubernetes manifest, pipeline or policy-as-code pull requests, each with a test or policy rule that prevents recurrence.
6. **Detection gap analysis:** your activity log against the environment's audit logs and native detections, the gap table mapped to ATT&CK, and at least five new detections deployed and validated.
7. **Guardrail recommendations:** the organisation-level, admission-level and pipeline-level controls that would have prevented the largest group of findings, with the trade-offs.
8. **Report, debrief and retest:** a report a platform lead can plan a quarter from; a debrief where two severities are challenged and defended; a retest and closure report after the owner's fixes.
9. **Portfolio version:** sanitised public write-up, dual-use reviewed.

**Acceptance criteria**
- At least 25 findings across identity, exposure, data protection, supply chain, container, orchestration, serverless, tenancy and monitoring.
- Every finding reproducible by the owner from the report; at least 80% of the evidence obtained read-only.
- Ten or more fixes merged or formally accepted, each with a preventive rule or test.
- The escalation graph is complete enough that the owner can name their own worst-case blast radius from it.
- At least one claimed isolation boundary (tenant, namespace, network or account) proven or disproven with per-case evidence.
- Detection gap table accounts for every stage of your activity; five detections validated.
- Guardrail recommendations are costed and name what they will break.
- Retest closes at least 70% of findings; every open one is explained.
- No activity outside the provider's policy or the written scope; the activity log and the audit log agree.

**Stretch goals.** Add a multi-account or multi-subscription landing-zone review with organisation guardrails; add an AI-assisted arm (an agent performing the read-only audit) and report precision, recall, cost and the mistakes it made against your manual work; produce a one-page security baseline the client can apply to their next account on day one.

**What it proves to an employer.** You can assess a modern cloud estate end to end, stay inside the provider's rules and the law, and deliver fixes the platform team merges rather than a spreadsheet they ignore.

## Feeds into

- [OFF305 Reporting, Remediation and Bug Bounty Practice](../OFF305_reporting_remediation_and_bug_bounty_practice/README.md): the P3 report and retest become the professional reporting and remediation workflow.
- [OFF402 Mobile and API Security Testing](../../year_4/OFF402_mobile_and_api_security_testing/README.md): the token, federation and tenancy work extends to mobile backends and public APIs.
- [OFF404 Vulnerability Research, Secure Code Review and Responsible Disclosure](../../year_4/OFF404_vulnerability_research_secure_code_review/README.md): the supply-chain and provenance work becomes dependency research and disclosure.
- [OFF403 AI and LLM Red Teaming](../../year_4/OFF403_ai_and_llm_red_teaming/README.md): the agent-with-credentials threat model in Lab 13 is the starting point for agent security.
- [SAR401 Cloud Security Architecture](../../../security_architecture/year_4/SAR401_cloud_security_architecture/README.md): the guardrails you recommend, designed properly from the start.
- [OPS301 CI/CD Engineering](../../../devops_sre_platform_engineering/year_3/OPS301_ci_cd_engineering/README.md) and [SAR305 Secure SDLC and DevSecOps Architecture](../../../security_architecture/year_3/SAR305_secure_sdlc_and_devsecops_architecture/README.md): where the pipeline controls from Chapter 4 live permanently.

_Last reviewed: 2026-10_
