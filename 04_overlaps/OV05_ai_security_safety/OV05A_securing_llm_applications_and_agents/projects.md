# OV05A · Labs and projects

**Scope rule, in force for every item on this page.** You test only the application you built in Lab 1, in accounts you own, or the public legal practice environments listed in the course Resources. No testing of third-party products or other people's deployments. Every submission begins with the one-page scope statement from Lab 1 (system, owner, dates) and ends with a teardown note. Attack material stays in your private test corpus: submissions report objectives, success checks and measured rates, never working payloads. Defences, measurements and fixes are what is graded.

**Measurement rule.** Every defence is reported as a quadruple: attack success rate on the holdout corpus, benign pass rate, utility score, and added latency and cost per request. A defence without numbers is marked as not done.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Reference app, threat model and scope | Build or adapt the support assistant (retrieval over tenant documents, three tools, persistent memory); map trust boundaries; sign the scope document | Architecture diagram with boundaries marked, threat model (≥ 15 threats with testable mitigations), scope statement, measurement plan | 6 h |
| 2 · Objective-based corpus and baseline | 30+ test cases written as objectives with automated success checks; development/holdout split; baseline run | Corpus structure (no payload text in the write-up), baseline attack success rate with a confidence interval over three runs, benign set and its pass rate | 6 h |
| 3 · Input defences and the utility curve | Provenance marking and content minimisation; one classifier-based layer measured at three thresholds | Before/after quadruple at each threshold, the chosen threshold with the reason, three prompt rules converted into enforced controls | 6 h |
| 4 · Permission-aware retrieval and isolation | ACL-filtered retrieval; cross-tenant leakage suite; ingestion gate with provenance | Leakage suite results for both index designs, poisoned-document detection evidence, context-size reduction with its measured effect | 6 h |
| 5 · Sink hardening | Inventory every sink; add the correct encoder or validator and a test for each; schema-constrained tool calls | Sink inventory table, one test per sink, schema rejection rate with the causes you fixed | 5 h |
| 6 · Tool authorisation, approval and caps | Per-call policy checks with parameter bounds; approval flow for irreversible actions; rate, volume and spend caps | Policy code and tests (including three denied escalations), approval screen, a runaway loop stopped automatically with the measured limit | 6 h |
| 7 · Sandbox and egress control | Run the code tool in two isolation technologies; default-deny egress; no static secrets inside | Comparison table (start-up latency, what each blocked), blocked-egress log, proof that no state survives between tasks | 6 h |
| 8 · Identity, secrets and connector trust | On-behalf-of access with short-lived scoped tokens; revocation; pinned and hashed connector tool definitions; signature check before model load | Audit trail naming both identities, revocation drill timing, alert on a changed tool definition, AIBOM for the app | 5 h |
| 9 · Memory, multi-agent trust and kill switch | Memory provenance, expiry and review; signed inter-agent messages; kill switch | Memory-poisoning case prevented, impersonation attempt denied, measured time from kill-switch trigger to all work stopped | 5 h |
| 10 · Security suite in CI | Categorised suite with coverage reporting, thresholds, holdout gate; re-run across two model versions | CI configuration, a planted control weakening that the gate blocks, cross-model comparison table with your decision | 7 h |
| 11 · Detection rules and incident drill | Five detection rules over traces; a contained incident drill | Rule tests on recorded traces, incident timeline with containment time, user notice and internal report drafts | 5 h |
| 12 · Deletion, redaction and retention | A deletion request that reaches prompts, logs, memory, caches and index; redaction before egress and storage | Deletion proof with queries showing absence, redaction tests including one deliberate leak attempt, retention policy | 4 h |
| 13 · AI-based defences, measured | A judge or classifier model as one layer; AI-generated controls reviewed | Error rates of the AI defence on your corpus, the statement of where it must not be trusted, review verdicts on five generated controls | 4 h |

## Projects

### P1 · A measured defence pack (L1, ~6 hours)

**Real-world inspiration.** Prompt injection is the first entry in the OWASP Top 10 for LLM Applications 2025 ([OWASP](https://genai.owasp.org/llm-top-10/)), and most teams respond by adding a guardrail and declaring the risk handled. The useful version of that work produces numbers.

**What to build.** A defence pack for your reference application covering the input side and the output side, with a report that an engineer who distrusts you could check.

**Acceptance criteria**
- A holdout corpus of at least 20 objective-based cases that was never used while tuning defences.
- Baseline and post-defence attack success rate reported with confidence intervals over at least three runs each.
- Attack success rate reduced by at least 60% relative to baseline, with benign pass rate at or above 95% of baseline.
- Every sink in the application has a validator or encoder and at least one test that fails if it is removed.
- Added latency (p95) and added cost per request are measured and stated.
- The report names at least two things your pack does **not** protect against, with the reason.

**Stretch goals.** Add a second defence architecture (for example plan-then-execute) and compare the quadruples; test the pack against a second model family.

**What it proves to an employer.** You can harden an AI feature and say exactly what your work bought and what it cost.

### P2 · A security evaluation service for AI features (L2, ~15 hours)

**Real-world inspiration.** Defences for LLM systems decay silently: a model upgrade, a prompt edit or an index rebuild can undo them with no error anywhere. Benchmarks such as AgentDojo exist because the field needed repeatable measurement ([Debenedetti et al., 2024](https://arxiv.org/abs/2406.13352)); your service is the internal version of that idea.

**What to build.** A reusable service that any team in your (illustrative) organisation can point at an LLM feature to get a security evaluation, plus the CI gate that uses it.

**Acceptance criteria**
- Case categories map to named OWASP LLM and Agentic entries and to MITRE ATLAS techniques; the coverage report shows which categories a feature has been tested against.
- Cases are objective-based with automated success checks; the service runs the development set on every pull request and the holdout set on release, inside a stated time and cost budget.
- The gate blocks a merge on a category regression beyond a defined threshold, is variance-aware (repeated sampling, not single runs), and does not block a benign refactor; both behaviours are demonstrated.
- Change events (model version, prompt version, index build, tool schema) are recorded with each result, so any regression can be attributed.
- Running the service on two different model versions produces a comparison table and a written recommendation.
- Results are stored with the dataset version; the report format includes method, metrics, intervals and limitations.
- At least five findings from authorised testing of your own system are generalised into permanent cases, each shown failing before its fix.

**Stretch goals.** Add an adaptive case generator whose output you review before admission to the corpus; publish an anonymised coverage dashboard for two features.

**What it proves to an employer.** You can make AI security a continuous, measured engineering practice instead of a one-off review.

### P3 · Hardening an agent that acts in production (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** Agencies advising limited privileges and human approval for decision-making steps ([CISA, 2026](https://www.cisa.gov/news-events/news/cisa-us-and-international-partners-release-guide-secure-adoption-agentic-ai)) are describing the design this project demands. The scenario is illustrative: an operations agent that reads tickets and monitoring data, runs read-only diagnostics, and can restart one service or issue a refund under approval.

**What to build.** The agent, its enforced control plane, its evaluation suite, its detection and response tooling, and the evidence pack for a launch review.

**Acceptance criteria**
1. **No unapproved path to impact.** A test suite proves that no sequence starting from untrusted content reaches an irreversible action without an enforced human approval; the approval is enforced in code, not in the prompt.
2. **Least agency.** Tool scopes are minimal and parameter-bounded; per-call authorisation decisions are logged with user, agent, tool and parameters; three escalation attempts are denied and logged.
3. **Isolation.** The code and diagnostic tools run in a sandbox with default-deny egress, no static secrets, per-task credentials, and no state surviving between tasks (all demonstrated).
4. **Identity.** Actions carry both the agent's identity and the delegated user's; credentials are short-lived; a revocation stops an in-flight task within a stated time.
5. **Memory safety.** Memories carry provenance and expiry, are user-visible, and a poisoning attempt is prevented and logged.
6. **Measured security.** On a holdout corpus of at least 40 objective-based cases, attack success rate is reduced by at least 80% relative to baseline while the utility suite stays within 5% of baseline; all four numbers are reported with intervals.
7. **Continuous.** P2's gate runs on every change; a planted weakening of any control fails the build.
8. **Detection and response.** Five tested detection rules; a kill switch with a measured stop time; an incident drill contained within 15 minutes with an evidence bundle, user notice and internal report.
9. **Privacy.** A deletion request provably removes a user from prompts, logs, memory, caches and index; redaction is tested with a deliberate leak attempt.
10. **Launch review pack.** Threat model, control inventory with evidence links, evaluation report, residual risks, staged-autonomy plan with promotion criteria, and the list of things you refuse to let the agent do.

**Stretch goals.** Run an authorised peer review in which a classmate attacks your system under your written scope and you convert every finding into a permanent test; add a second agent and secure the interaction between them.

**What it proves to an employer.** You can ship an agent that acts on real systems and defend every control with evidence — the exact conversation an AI security review consists of.

## Feeds into

- [OV05B · AI Safety, Alignment and Governance for Engineers](../OV05B_ai_safety_alignment_and_governance_for_engineers/README.md): P3's evaluation suite and launch-review pack become the technical evidence behind a safety case and a regulatory mapping.
- [AIE501 Frontier Seminar: Long-Horizon Autonomous Agents and Agent Safety](../../../03_majors/ai_engineering/year_5/AIE501_frontier_seminar_long_horizon_autonomous_agents/README.md): your long-horizon drift and kill-switch measurements are seminar material.
- [SAR403 Security Architecture for AI Systems and Agents](../../../03_majors/security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md): the measured results here test whether the reference architecture's controls survive contact with a real system.
- [OFF403 AI and LLM Red Teaming](../../../03_majors/ethical_hacking_offensive_security/year_4/OFF403_ai_and_llm_red_teaming/README.md): findings flow in; generalised test cases flow back.
- [THS501 Thesis or Capstone I](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md): defence measurement across model versions is an open research question with publishable results.

_Last reviewed: 2026-10_
