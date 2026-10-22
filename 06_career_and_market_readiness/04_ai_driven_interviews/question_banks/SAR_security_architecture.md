# SAR · Security Architecture: interview question bank

| Role and market | Levels | Practise with | Score with |
|---|---|---|---|
| [SAR role page](../../01_market_map/roles/SAR_security_architecture.md) · [Security Architecture major](../../../03_majors/security_architecture/README.md) | Mid → Sr → Staff | [Mock kit 4.3](../how_to_run_a_mock_with_any_llm.md#43-system-design-60-minutes) · [Mock kit 4.8](../how_to_run_a_mock_with_any_llm.md#48-security-scenario-defensive-45-minutes) | [Rubrics](../rubrics.md), especially sections 7, 10 and 11 |

Security architecture interviews test whether you can look at a design you have never seen, find the flaw that matters, propose a control engineers will actually build, and defend the residual risk to someone who signs for it. Almost every round is a conversation about a system, and the panel is listening for how you reason about trust boundaries, blast radius, cost and evidence. Architecture is rarely an entry-level job, so level tags here start at Mid; the [major](../../../03_majors/security_architecture/README.md) describes the usual routes in.

**Scope of this bank.** Concepts, defensive design, architecture, standards and law only: no exploitation procedures, payloads or evasion techniques, which is also how these interviews run. Build attacker intuition only in legal environments and under written authorisation, as [OFF](OFF_ethical_hacking_offensive_security.md) describes.

## 1. The typical loop

| Round | Duration | What it tests | AI policy you may meet | Mock brief |
|---|---|---|---|---|
| Recruiter and experience screen | 30–45 min | Which architectures you owned, what you decided, what went wrong | AI-off | Kit 4.12 |
| Architecture deep dive | 60 min | One system you designed, interrogated to the bottom: why this boundary, this key custody, this identity model | AI-off | Kit 4.12 with a design QUESTION |
| Design review exercise | 45–60 min | A design handed to you (payments service, AI agent with tools, hospital network); risks and controls | AI-off; some allow documentation | Kit 4.3, security framing |
| Live threat modelling | 45–60 min | Running a session with "engineers" without taking over or stalling | AI-off | Kit 4.8 with a design QUESTION |
| Domain depth | 45 min | Identity, cryptography and PKI, cloud, or AI systems, by role | AI-off | Kit 4.8 |
| Risk communication role-play | 30–45 min | One risk and one recommendation, to a non-technical executive | AI-off | Kit 4.12 |
| Behavioural | 45 min | Influence without authority, pushback from delivery teams, a control you got wrong | AI-off | Kit 4.11 |

**Level differences.** Mid: you can threat-model a service, specify controls and justify them against a standard. Sr: you drive the review, find the hard part early, and name what you would accept as risk. Staff and head-of: standards, reference architectures and the review board, so questions move to multi-year sequencing, budget and board communication.

**Certifications** (CISSP, CISSP-ISSAP, CCSP, SABSA, cloud security specialities) are résumé filters, especially in consulting, government and regulated sectors; the [major's section 7](../../../03_majors/security_architecture/README.md#7-certifications-worth-having-optional-never-required) has honest notes. A design review pack you can defend counts for more in the room.

## 2. How to use this bank

Answer aloud with a timer, then open the guide. Run any question as a mock by adding `QUESTION: <text>` to brief 4.3 or 4.8 in the [mock kit](../how_to_run_a_mock_with_any_llm.md); brief 4.8 plays the environment and gives details only when you ask. Tags show the lowest level at which a question is common. Standards and cloud features change: reason from mechanisms and say which current document you would check before writing a standard.

## 3. Questions

### Principles and frameworks

**Q1 · Mid · Least privilege, defence in depth and secure defaults: one design example each. Which is faked most often?**

<details><summary>Answer guide</summary>

- **Testing:** whether the principles are operational or decorative.
- **Strong answer:** least privilege: a role that reads one bucket prefix and writes one queue, no `*` actions. Defence in depth: a payment endpoint with network policy, authenticated service identity, server-side object authorisation, an amount limit in the service, and an alert on breaches. Secure defaults: the paved-road template creates private subnets, encryption and logging unasked, and insecure settings need an exception. Defence in depth is faked most often — four controls that all depend on one identity provider are one control drawn four times. Test it by removing a layer on paper and asking what still holds.
- **Common mistakes:** quoting principles with no example; counting products as layers.
- **Follow-ups:** show me two "layers" in your last design that would fail together.
</details>

**Q2 · Mid · What is a trust boundary, and how do you find them in a diagram handed to you?**

<details><summary>Answer guide</summary>

- **Testing:** the core skill under threat modelling and review.
- **Strong answer:** any place where data or a request crosses between parties with different privileges or trustworthiness, so something must be authenticated, authorised and validated. Find them by following the data: network hops; process and container edges; tenant and customer edges; third-party connectors; human role changes (user → support → admin); build-time to run-time hand-offs; and every point where content authored outside your control is read inside it (uploads, email, webhooks, documents an AI assistant retrieves). At each, ask who asserts identity, who decides authorisation, and what validates the data.
- **Common mistakes:** treating the network perimeter as the only boundary; drawing boundaries around components instead of across flows.
- **Follow-ups:** where is the boundary in a monolith with two tenants in one database?
</details>

**Q3 · Mid · A team wants an exception: a public endpoint with an API key instead of your mandated identity flow. How do you decide, and what do you record?**

<details><summary>Answer guide</summary>

- **Testing:** governance that does not stall delivery.
- **Strong answer:** ask what the standard protects against and whether that threat applies here; offer the cheapest compliant option first (a short-lived token, a gateway that terminates identity). If an exception is still right, bound it: scope, expiry, compensating controls (IP allow-list, per-key rate limit, monitoring, no write access), a named accountable owner, a follow-up ticket. Record it as a risk acceptance with the alternatives considered and a review date, in the register the board sees. Track exception volume per standard: if everyone needs one, the standard is wrong.
- **Common mistakes:** saying no with no alternative; approving verbally with nothing written.
- **Follow-ups:** the expiry passes and nothing has changed. What happens?
</details>

**Q4 · Mid · Reference architecture, standard, guardrail, guideline: the difference, and why it matters.**

<details><summary>Answer guide</summary>

- **Testing:** how you change engineer behaviour at scale.
- **Strong answer:** a guideline advises; a standard is mandatory and testable ("service-to-service calls use mutually authenticated TLS with short-lived certificates"); a guardrail is a standard the platform enforces, so violating it fails (a policy denying public object access, a gate on unsigned images); a reference architecture is a worked, buildable example teams copy. Order matters because documents do not change behaviour at scale — adoption comes from paved roads and guardrails, and the standard exists so the guardrail can be justified and audited. Write each clause so a machine or reviewer can test it, linked to the threat it addresses.
- **Common mistakes:** a 60-page standard with no enforcement path; guardrails with no rationale, which teams route around.
- **Follow-ups:** how do you roll out a new guardrail without breaking 300 existing services?
</details>

**Q5 · Mid · NIST CSF 2.0, ISO/IEC 27001, SABSA and a cloud provider's security pillar: what is each for, and how do you avoid doing all four?**

<details><summary>Answer guide</summary>

- **Testing:** framework literacy without framework worship.
- **Strong answer:** CSF 2.0 (2024, which added Govern) organises and communicates outcomes, for profiles and board reporting ([NIST](https://www.nist.gov/cyberframework)). ISO/IEC 27001:2022 certifies a management system — a risk process plus Annex A controls — for customers who demand certification. SABSA derives architecture from business attributes and is the only widely used framework specific to security architecture. A provider's security pillar is prescriptive design guidance for that platform ([AWS](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html)). Avoid duplication: one control set as the source of truth, mapped once to each framework, evidence collected automatically from the systems.
- **Common mistakes:** calling CSF a certification; four spreadsheets of the same controls.
- **Follow-ups:** a customer asks for a control that contradicts your standard. What do you do?
</details>

### Threat modelling

**Q6 · Mid · Threat-model a one-to-one video consultation feature for a telehealth app, in 20 minutes.**

<details><summary>Answer guide</summary>

- **Testing:** structured threat modelling under time pressure.
- **Strong answer:** use the four questions of the [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/): what are we building, what can go wrong, what will we do, did we do a good job. Sketch the flow (patient app, doctor app, signalling, media relay, records, notifications, recording store), name assets and boundaries, then walk STRIDE per flow: joining the wrong consultation when the link is the only authenticator; prescription integrity; attendance audit; recordings, metadata and a notification body on a lock screen; unavailability as a clinical risk; support-staff access to records. Rank the top three, one control each, and say what you are not covering. Name DPDP Act 2023 duties for health data, consent and retention.
- **Common mistakes:** threats with no ranking; skipping the human roles where most real incidents live.
- **Follow-ups:** product wants a shareable join link with no login. What do you require in exchange?
</details>

**Q7 · Mid · Engineers say threat modelling takes too long. Make it fit a two-week sprint.**

<details><summary>Answer guide</summary>

- **Testing:** making a method survive contact with delivery.
- **Strong answer:** tier it. Most changes get a five-minute checklist in the pull-request template (new boundary, data class, dependency, privilege or untrusted input — any yes triggers review). Significant features get a 60-minute session with an agenda and a diagram prepared in advance, output as tickets in the team's backlog with acceptance criteria, not a document in your drive. High-risk designs get the full session plus a written review. Keep per-pattern models (public API, file upload, webhook receiver, agent with tools) so teams start from 80%. Measure adoption and whether findings were fixed, not how many models exist.
- **Common mistakes:** one heavyweight process for everything; output that lands nowhere a developer looks.
- **Follow-ups:** which findings would you let the team close without you?
</details>

**Q8 · Mid · A tool produced 42 candidate threats from our design document. What do you do with them?**

<details><summary>Answer guide</summary>

- **Testing:** verification of machine-generated security work.
- **Strong answer:** treat the list as a prompt for thinking, not a result: deduplicate, group, drop what does not apply, then check what a generator cannot see — business logic, the authorisation model, human roles, platform trust assumptions — and ask what it missed. Measured reliability justifies caution: five models classifying 5G threats with STRIDE reached at most 72% accuracy, and a follow-up found gains from larger or domain-adapted models "neither consistent nor sufficient for reliable threat modelling" ([arXiv 2505.04101](https://arxiv.org/abs/2505.04101); [arXiv 2605.10808](https://arxiv.org/abs/2605.10808)). Vendor tools draft from design documents or code ([AWS](https://aws.amazon.com/about-aws/whats-new/2026/06/aws-security-agent-threat-modeling/)): good for breadth, useless for judgement. Record what you rejected and why; that record is the evidence a reviewer existed.
- **Common mistakes:** pasting output into a ticket queue; dismissing the tool instead of using it for breadth.
- **Follow-ups:** how would you evaluate such a tool before adopting it across 40 teams?
</details>

**Q9 · Sr · A payments platform launches in three weeks with eleven open findings. What ships?**

<details><summary>Answer guide</summary>

- **Testing:** risk decisions with a date attached.
- **Strong answer:** classify by what an attacker gains and how reversible it is. Unauthorised movement of money, cross-tenant data access and loss of audit integrity block the launch; findings that only raise effort or noise ship with compensating controls and a dated fix. For each of those write the control (limits, monitoring, manual review of the first N transactions, a kill switch), the detection that shows it was exercised, the owner and the deadline. Acceptance comes from the person accountable for the business outcome: security advises, the business accepts. Add the regulatory layer (RBI requirements, PCI DSS scope, CERT-In reporting) and record the decision where an auditor finds it.
- **Common mistakes:** accepting risk on the business's behalf; a blanket "all highs block launch" that gets you excluded from the next launch.
- **Follow-ups:** one accepted finding is exploited after launch. What do you say in the review?
</details>

### Identity and authorisation

**Q10 · Mid · Design authorisation for a multi-tenant SaaS where customers share individual records with named users.**

<details><summary>Answer guide</summary>

- **Testing:** the most common architecture failure class in SaaS.
- **Strong answer:** separate decision from enforcement — a policy decision point with an explicit model (roles for coarse access, relationship- or attribute-based rules for per-record sharing), enforced server-side on every object access, never in the UI and never only at the gateway. Take tenant identity from the authenticated token, never a client-controlled parameter. Prefer a query that *cannot* return another tenant's rows (tenant predicate in the data layer, or row-level security) over a check a developer must remember. Log subject, object, action, decision and the rule that fired. Generate cross-tenant tests in CI from the route table so new endpoints fail the build until covered. Broken object-level authorisation tops the [OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0x11-t10/): invisible to scanners, obvious to a motivated user.
- **Common mistakes:** `if user.role == admin` through handlers; a service account that reads everything.
- **Follow-ups:** a customer wants their own identity provider and admin roles. What changes?
</details>

**Q11 · Mid · How do services authenticate to each other without long-lived secrets?**

<details><summary>Answer guide</summary>

- **Testing:** workload identity, the backbone of zero trust between services.
- **Strong answer:** each workload gets a cryptographic identity issued by the platform and attested by where it runs (orchestrator, instance metadata, hardware root), with short-lived credentials rotated automatically — SPIFFE/SPIRE for portability, or the cloud provider's workload identity federation. Authenticate with mutually authenticated TLS, or bind tokens to the client's key ([RFC 8705](https://www.rfc-editor.org/rfc/rfc8705.html)) so a stolen token is not enough; authorise on the workload identity plus the end user's context where the call acts for a user. Keep a break-glass path with a vaulted secret, tight scope and monitoring. You gain revocation by expiry, no secrets in repositories or images, and a real inventory of who calls whom.
- **Common mistakes:** one static API key shared by twelve services; mutual TLS with a ten-year certificate.
- **Follow-ups:** how do you authorise a call crossing into a partner's network?
</details>

**Q12 · Mid · Roll out phishing-resistant authentication to 30,000 staff, including shared shop-floor devices and field staff with low-end phones.**

<details><summary>Answer guide</summary>

- **Testing:** identity architecture that survives real users.
- **Strong answer:** target FIDO2/WebAuthn credentials, bound to the relying party's origin so a look-alike site cannot use them ([W3C](https://www.w3.org/TR/webauthn-3/)); NIST SP 800-63 (Revision 4) gives the assurance levels to aim at. Sequence by risk — administrators and finance, then everyone — and handle the hard cases deliberately: shared devices get per-user hardware keys or kiosk sign-in with short sessions; field staff get platform passkeys plus an offline fallback; contractors get issued keys. The hardest part is **recovery**: a help-desk reset that accepts a phone call and a date of birth undoes the programme, so design identity-proofed recovery and measure its use. Finish by disabling legacy authentication that bypasses the new factor, where the residual risk sits.
- **Common mistakes:** stopping at "we enabled MFA"; SMS or push approval as a universal fallback.
- **Follow-ups:** a plant allows no mobile phones on the floor. Now what?
</details>

**Q13 · Sr · An AI agent must act for a user across three internal systems. Design its identity and permissions.**

<details><summary>Answer guide</summary>

- **Testing:** identity for non-human actors, the fastest-growing part of this job.
- **Strong answer:** the agent gets its own workload identity, and acting for a user is an explicit delegation carrying the user's identity in the request context, so every downstream decision sees both principals. Permissions are the intersection of what the agent may do and what the user may do — never a service account exceeding every user. Scope per tool rather than per agent; require a separate approval token for irreversible actions; apply budgets (rate, amount, step count). Do not forward the user's token downstream: the [MCP security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) forbid token passthrough and describe the confused-deputy problem. Log every tool call with principal, agent, inputs and decision, with seconds-fast revocation. CISA and partners' 2026 agentic-AI guidance advises limited privileges and human approval for decision steps ([CISA](https://www.cisa.gov/news-events/news/cisa-us-and-international-partners-release-guide-secure-adoption-agentic-ai)).
- **Common mistakes:** one admin service account "because the agent needs to do everything a human can"; permissions described only in the system prompt.
- **Follow-ups:** the agent runs scheduled work at night with no user present. Whose authority does it use?
</details>

### Cryptography and PKI

**Q14 · Mid · Where does encryption at rest actually help, and what does it not protect against?**

<details><summary>Answer guide</summary>

- **Testing:** honesty about an over-sold control.
- **Strong answer:** it protects against loss of the medium and paths that bypass the application — a stolen disk or backup, a decommissioned drive, a snapshot copied to the wrong account, an operator reading raw files. It does not protect against anything going through the application or database with valid credentials, which is how most data loss happens: a compromised service with its key attached decrypts transparently. What changes the answer is key custody and separation: keys in a managed service or HSM, envelope encryption with per-tenant or per-record data keys, key use logged and alertable, and the key access path authorised separately from the data path. Stronger claims need application-layer encryption, tokenisation, or not storing the field.
- **Common mistakes:** presenting disk encryption as protection against application compromise; claiming a compliance control as a security outcome.
- **Follow-ups:** a regulator asks you to prove a record is unreadable to your own staff. What gives you that?
</details>

**Q15 · Mid · Design key management for a platform storing card data and national identifiers.**

<details><summary>Answer guide</summary>

- **Testing:** key architecture plus data minimisation.
- **Strong answer:** first reduce the problem — tokenise card numbers so a processor holds the number and you hold a token, shrinking PCI DSS scope; store only the identifier fragments the business needs, keyed-hashed where you only need matching. Then a managed key service or HSM as root of trust; envelope encryption (data keys wrapped by key-encryption keys); separate keys per environment and data class; no key material in code or configuration; rotation without re-encrypting everything (rotate the wrapping key, re-wrap data keys); policies separating "use the key" from "manage the key"; dual control for destructive operations. Log key use, alert on unusual decrypt volume, and write down the recovery story, because key management is where availability dies. Map to PCI DSS, the DPDP Act 2023 and RBI's rules.
- **Common mistakes:** rotation requiring a full data migration; one key for the whole estate.
- **Follow-ups:** how do you prove to an auditor that a rotated key's old version can no longer be used?
</details>

**Q16 · Mid · An expired certificate took an internal service down for two hours. Architect the problem away.**

<details><summary>Answer guide</summary>

- **Testing:** PKI as an operational system, not a one-off issuance.
- **Strong answer:** automation and inventory, not a calendar reminder: issue from an internal CA with an automated protocol (ACME or the platform's own issuance), make lifetimes short enough that renewal must be automated, and have workloads fetch identities from the platform rather than carry files. Keep a discovered inventory — certificate transparency for public certificates, scanning plus issuance records internally — with alerts at a horizon long enough to act, and a weekly canary that fails a renewal in staging so you learn the automation is broken before production does. Then handle what automation misses: hardware appliances, partner-pinned certificates, long-lived code-signing keys. The outage's real lesson was a dependency nobody owned.
- **Common mistakes:** buying longer certificates; a spreadsheet maintained by one person.
- **Follow-ups:** a partner pins your certificate. How do you rotate without breaking them?
</details>

**Q17 · Sr · Post-quantum migration: what do you do in the next twelve months?**

<details><summary>Answer guide</summary>

- **Testing:** programme thinking on a long-horizon change.
- **Strong answer:** the standards exist — NIST published ML-KEM, ML-DSA and SLH-DSA as FIPS 203, 204 and 205 in August 2024 ([NIST](https://csrc.nist.gov/pubs/fips/203/final)) — and draft NIST IR 8547 sets out a transition deprecating today's RSA and elliptic-curve parameters around 2030 and disallowing them around 2035 (check the draft's status before quoting dates). Year one is inventory and agility, not replacement: find where cryptography is used (TLS terminators, service identity, code and document signing, databases, VPNs, hardware, vendor products) with algorithm, key length, lifetime and owner; move first the data whose confidentiality must outlast the transition, the harvest-now-decrypt-later exposure; make algorithms configurable rather than compiled in; enable hybrid key exchange where supported and measure the handshake cost; put readiness questions into procurement. Treat signatures separately: their sizes and verification costs hit firmware and certificate chains hardest.
- **Common mistakes:** starting with a product purchase; treating it as cryptography rather than inventory and suppliers.
- **Follow-ups:** which systems would you move last, and why is that acceptable?
</details>

### Secure delivery and supply chain

**Q18 · Mid · Design the delivery pipeline controls for a 200-engineer company. What is mandatory, and what is advisory?**

<details><summary>Answer guide</summary>

- **Testing:** secure SDLC architecture, framed as guardrails.
- **Strong answer:** mandatory and enforced: review by someone other than the author; blocking secret scanning with rotation of anything found; dependency scanning with a policy on known-exploited vulnerabilities; builds in ephemeral isolated runners using workload identity federation instead of long-lived cloud credentials; provenance for every artefact and signatures verified at deploy, so what runs is what the pipeline built ([SLSA](https://slsa.dev/), [Sigstore](https://www.sigstore.dev/)); an SBOM per release; infrastructure changes through policy-checked code. Advisory and measured: remaining SAST findings, coverage, container hardening. Align the programme to NIST SP 800-218 ([SSDF](https://csrc.nist.gov/pubs/sp/800/218/final)). Pipeline controls are standards that enforce themselves, and the paved road must be the fastest route to production.
- **Common mistakes:** 14 blocking gates teams bypass with an emergency flag; scanning with no owner for findings.
- **Follow-ups:** a critical hotfix must ship in 20 minutes. Which gates survive?
</details>

**Q19 · Mid · A critical vulnerability sits in a transitive dependency three levels deep and the vendor has no fix. The architectural answer?**

<details><summary>Answer guide</summary>

- **Testing:** reasoning about exposure rather than reacting to a score.
- **Strong answer:** establish where it runs (SBOM and dependency graph, including vendor products and base images), then whether the vulnerable path is reachable from untrusted input in your usage — most transitive findings are not. For genuinely exposed services, buy time with architecture: block the input shape at the edge, disable the module, isolate the service (own account, own credentials, no egress, no secrets), add detection for exploitation attempts and hunt backwards in logs from before the announcement. In parallel push the vendor, pin or vendor-patch if the licence allows, and set an exit plan with a date. Prioritise with exploitation evidence, not severity alone ([CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), [EPSS](https://www.first.org/epss/)); Log4Shell (CVE-2021-44228) is the worked example of inventory beating scanning speed.
- **Common mistakes:** a company-wide freeze over an unreachable dependency; waiting for the vendor with no compensating control.
- **Follow-ups:** you have no SBOMs. How do you find it this week?
</details>

**Q20 · Mid · In one 2025 study, models chose the insecure implementation in 45% of security-relevant coding tasks. What changes in your SDLC?**

<details><summary>Answer guide</summary>

- **Testing:** adapting architecture to how code is now written.
- **Strong answer:** the finding ([Veracode, Jul 2025](https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/)) means volume rises and per-line scrutiny falls, so move controls where they scale: make the secure thing the default by shipping hardened frameworks (parameterised data access, an authorisation helper that fails closed, an output-encoding template layer) so generated code inherits safety; keep blocking checks fast and specific (secrets, injection patterns, authorisation tests, dependency policy), because slow gates get bypassed; require tests for the security property, not only the feature, including adversarial cases for the authorisation model; keep human review mandatory on named security-relevant paths (authentication, authorisation, crypto, file handling, deserialisation, payments). Govern the tools too: what context they receive, what they may commit, whether changes are attributable.
- **Common mistakes:** banning assistants, which pushes use underground; trusting a scanner to catch design-level authorisation flaws.
- **Follow-ups:** how would you measure whether this is working over two quarters?
</details>

### Cloud, network and segmentation

**Q21 · Mid · Design a multi-account cloud foundation. What is mandatory in every account on day one?**

<details><summary>Answer guide</summary>

- **Testing:** cloud security architecture as guardrails rather than findings.
- **Strong answer:** accounts as the blast-radius boundary, grouped by environment and sensitivity, created only by an automated factory. From creation: centralised tamper-resistant audit logging to a separate security account; organisation policies denying the few things nobody may do (disable logging, make storage public, leave approved regions, create long-lived access keys); no human long-lived credentials, so federated sign-on with short-lived roles and just-in-time elevation; a baseline network (private subnets, no default open ingress, controlled egress); customer-managed keys for sensitive data classes; a data perimeter so your resources are reachable only by your identities and vice versa; tagging that makes ownership discoverable; drift detection against the benchmark ([CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)). Everything else is a paved-road module teams opt into.
- **Common mistakes:** one account for everything with IAM as the only boundary; 4,000 findings instead of policies that prevent them.
- **Follow-ups:** a team needs a region you do not allow, for a customer's data residency. How do you handle it?
</details>

**Q22 · Mid · Leadership bought "a zero trust platform". What does zero trust require, and how do you sequence it?**

<details><summary>Answer guide</summary>

- **Testing:** architecture beyond vendor language.
- **Strong answer:** no implicit trust from network location: every access decision made per request from identity, device state and context, with least privilege and continuous verification. It is a programme, not a product ([NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final)). Sequence by what unblocks the rest: strong identity first (single sign-on, phishing-resistant factors, privileged access), then device inventory and health signals, then per-application access proxies replacing broad network access for high-value applications, then service-to-service identity, then segmentation of the crown jewels, with decision logging throughout. Keep a measurable target per phase ("share of internal applications reachable only through the proxy"). Name the hard residue: legacy applications that cannot do modern authentication, machine-to-machine traffic, third-party connections.
- **Common mistakes:** starting with microsegmentation; declaring success when the VPN is replaced.
- **Follow-ups:** what do you do about the 1990s application that speaks only a proprietary protocol?
</details>

**Q23 · Mid · Segment a hospital network containing medical devices that cannot be patched or run agents.**

<details><summary>Answer guide</summary>

- **Testing:** architecture where the usual controls are unavailable.
- **Strong answer:** you cannot harden the devices, so change their environment. Inventory passively (traffic and device fingerprinting), because active scanning can disturb clinical equipment. Group devices into zones by function and criticality, with conduits carrying only the protocols and destinations each needs and default-deny elsewhere — the zones-and-conduits model of IEC 62443 is the right vocabulary. Deny general internet egress; allow vendor remote support only through a brokered, logged, time-bound path. Monitor where you can (span ports, flow records, DNS), since the endpoint cannot report. Bind it to clinical risk: changes go through clinical engineering, and failure modes default to the device still working. Add procurement controls so the next generation can be updated, plus a documented risk acceptance for the remainder.
- **Common mistakes:** proposing endpoint agents or forced patching; VLANs with an any-any rule between them.
- **Follow-ups:** an infusion pump needs a cloud service for firmware updates. Design that path.
</details>

### Securing AI systems

**Q24 · Mid · Design the security architecture for an internal agent that reads support tickets and updates CRM records.**

<details><summary>Answer guide</summary>

- **Testing:** the round that now appears in most AI-adjacent architecture loops.
- **Strong answer:** ticket content is untrusted input and the model cannot reliably separate data from instructions, so the architecture, not the prompt, contains the damage: process untrusted content in a step with no tools; give the acting step narrow, schema-validated tools (`get_customer(id)`, `propose_update(...)`, `apply_update(pending_id)` with an approval token) rather than a generic write or query tool; authorise every call server-side with the end user's and the agent's identity, with limits in the service and not the prompt; require human confirmation for irreversible or externally visible actions; strip or rewrite outbound links and images in output to close the exfiltration path; cap steps, tokens and time; log every call and keep traces. Retrieval must enforce the requesting user's permissions in the query. Frame risks with [OWASP's LLM Top 10](https://genai.owasp.org/llm-top-10/) and its [agentic companion](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), and test with a curated injection suite in a sandbox.
- **Common mistakes:** "we instruct the model to ignore instructions in tickets"; one service account that can write any record.
- **Follow-ups:** how do you detect a ticket containing content aimed at the agent, and what then?
</details>

**Q25 · Sr · Review this AI-drafted guardrail. Stated intent: "the data-processing service may read customer uploads and write results."**

```json
{ "Version": "2012-10-17",
  "Statement": [
    { "Effect": "Allow", "Action": "s3:*", "Resource": "*" },
    { "Effect": "Allow", "Action": "kms:Decrypt", "Resource": "*" },
    { "Effect": "Allow", "Action": "sts:AssumeRole", "Resource": "*" },
    { "Effect": "Allow", "Action": ["logs:CreateLogGroup", "logs:PutLogEvents"], "Resource": "*" } ],
  "Trust": { "Principal": { "Service": "*" }, "Action": "sts:AssumeRole" } }
```

<details><summary>Answer guide</summary>

- **Testing:** reading generated policy for principle-level flaws — the AI-era design review round.
- **Strong answer:** (1) the intent is one prefix read and one written; `s3:*` on `*` grants delete, policy changes and access to every bucket, including logs and backups. (2) `kms:Decrypt` on `*` decrypts any data in the account, breaking separation between data classes. (3) `sts:AssumeRole` on `*` makes least privilege meaningless: the role can become other roles, so its effective permissions are unbounded and unauditable. (4) The trust policy allows any service, with no external-identifier or source-account condition — the confused-deputy pattern. (5) No conditions at all: no account, VPC endpoint, region or encryption context. (6) Log permissions can create groups anywhere. Rewrite: specific actions on specific prefixes; `kms:Decrypt` limited to one key with an encryption-context condition; no `sts:AssumeRole`; a trust policy naming the exact principal with a source-account condition; an organisation-level deny for the destructive actions. Then the real fix: generate these from a reviewed module, and a policy test that fails the build on wildcard resources.
- **Common mistakes:** fixing `s3:*` and leaving `sts:AssumeRole` and the trust policy, the two worst lines.
- **Follow-ups:** write the automated check that would have blocked this at pull-request time.
</details>

### Resilience and strategy

**Q26 · Sr · Design recovery for a ransomware event that reached the backup catalogue.**

<details><summary>Answer guide</summary>

- **Testing:** recovery architecture, where most programmes are weakest.
- **Strong answer:** assume the production identity plane is compromised, so recovery cannot depend on it: immutable or write-once backup copies with retention locks production administrators cannot shorten; at least one copy logically and credentially isolated (separate account, identity, keys, automation); an isolated recovery environment where restores are validated and scanned before rejoining the network; backups of what people forget (identity directory, certificate authorities and key material, pipeline configuration, the runbooks themselves, offline); and a restoration order derived from a minimum-viable-business definition, not an asset list. Prove it with a timed restore test at least yearly against stated recovery time and point objectives, including a full identity-platform rebuild. Add governance: who declares the disaster, who authorises a rebuild, notification duties (CERT-In's 6-hour reporting, DPDP Act obligations), and a written ransom position decided in advance. Frame the lifecycle with NIST SP 800-61 and the CSF Recover function.
- **Common mistakes:** backups in the same account with the same admin credentials; recovery plans never timed.
- **Follow-ups:** your identity provider is the compromised system. What is the first hour?
</details>

**Q27 · Mid · You have five minutes with the board. Present one risk and one recommendation.**

<details><summary>Answer guide</summary>

- **Testing:** risk communication, which decides senior architecture hires.
- **Strong answer:** lead with the business consequence, not the technical cause: what could stop, for how long, affecting whom, with what regulatory and financial exposure, and how likely in plain terms with the evidence behind the estimate. Then two or three options with cost, time and residual risk, your recommendation, and exactly what you need from them (money, a mandate, a deadline, acceptance). State assumptions and what would change your view; close with what you will report back and when. One page, no jargon, no vendor names, no fear without a decision attached. If they accept the risk instead, record the acceptance and the review date and thank them: a recorded decision is a successful outcome.
- **Common mistakes:** a threat briefing with no decision requested; severity words that mean nothing to a board.
- **Follow-ups:** they ask for the single number that shows whether security is improving. What do you give them?
</details>

**Q28 · Mid · Tell me about a time a delivery team overruled your security requirement.**

<details><summary>Answer guide</summary>

- **Testing:** influence without authority, and honesty.
- **Strong answer:** the context and the requirement; why they objected (usually cost, date, or a requirement you had not justified); what you did — re-derived the requirement from the threat, offered a cheaper equivalent, escalated with a written risk rather than an argument, or accepted that they were right and changed the standard; the outcome, including what happened later; and the systemic change so the next team does not have the same fight (a paved-road component, a clearer standard, an earlier review point). The strongest versions include a case where you were wrong and the standard changed.
- **Common mistakes:** a story where you won only by escalation; blaming the team's "security culture".
- **Follow-ups:** how do you know your standards are not just slowing people down?
</details>

## Sources

Checked October 2026.

- NIST: Cybersecurity Framework 2.0 https://www.nist.gov/cyberframework ; SP 800-207 *Zero Trust Architecture* https://csrc.nist.gov/pubs/sp/800/207/final ; SP 800-218 *SSDF* https://csrc.nist.gov/pubs/sp/800/218/final ; SP 800-61 *Incident handling* (Rev. 3, 2025) https://csrc.nist.gov/pubs/sp/800/61/r3/final ; FIPS 203 *ML-KEM* (13 Aug 2024) https://csrc.nist.gov/pubs/fips/203/final (FIPS 204 and 205 published the same day); SP 800-63-4 *Digital Identity Guidelines* and draft NIST IR 8547 *Transition to Post-Quantum Cryptography Standards* (cited by title; check current status).
- OWASP: *Top 10 for LLM Applications* https://genai.owasp.org/llm-top-10/ ; *Top 10 for Agentic Applications* (9 Dec 2025) https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ ; *API Security Top 10 (2023)* https://owasp.org/API-Security/editions/2023/en/0x11-t10/ ; *ASVS* https://owasp.org/www-project-application-security-verification-standard/
- Threat Modeling Manifesto https://www.threatmodelingmanifesto.org/ ; Adam Shostack, *Threat Modeling: Designing for Security* (Wiley, 2014); Evan Gilman and Doug Barth, *Zero Trust Networks* (O'Reilly, 2017).
- Model Context Protocol, *Security Best Practices* (2026-07-28) https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices ; CISA and partners, *Careful adoption of agentic AI services* (1 May 2026) https://www.cisa.gov/news-events/news/cisa-us-and-international-partners-release-guide-secure-adoption-agentic-ai
- AbdulGhaffar and Matrawy (arXiv 2505.04101, 2025) https://arxiv.org/abs/2505.04101 ; Pourhanifeh et al. (arXiv 2605.10808, May 2026) https://arxiv.org/abs/2605.10808 ; AWS Security Agent threat modeling (17 Jun 2026) https://aws.amazon.com/about-aws/whats-new/2026/06/aws-security-agent-threat-modeling/
- Veracode, *2025 GenAI Code Security Report* (30 Jul 2025) https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
- Supply chain and cloud baselines: SLSA https://slsa.dev/ ; Sigstore https://www.sigstore.dev/ ; CIS Benchmarks https://www.cisecurity.org/cis-benchmarks ; AWS Well-Architected security pillar https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html ; CISA KEV https://www.cisa.gov/known-exploited-vulnerabilities-catalog ; FIRST EPSS https://www.first.org/epss/
- Identity standards: W3C *Web Authentication Level 3* https://www.w3.org/TR/webauthn-3/ ; [RFC 8705](https://www.rfc-editor.org/rfc/rfc8705.html) ; [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) ; SPIFFE https://spiffe.io/
- India: CERT-In *Directions under section 70B(6)* (28 Apr 2022) https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf ; DPDP Act 2023 with Rules notified 14 Nov 2025 https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014 ; RBI *FREE-AI Committee report* (13 Aug 2025) https://rbidocs.rbi.org.in/rdocs/PublicationReport/Pdfs/FREEAIR130820250A24FF2D4578453F824C72ED9F5D5851.PDF
- Cited by title: ISO/IEC 27001:2022; IEC 62443; PCI DSS v4.0.1; SABSA (https://sabsa.org/).
- Loop structure: [SAR role page](../../01_market_map/roles/SAR_security_architecture.md) and [Security Architecture major, section 8](../../../03_majors/security_architecture/README.md#8-the-interview-loop-for-security-architecture-roles); company AI policies: [section README](../README.md#6-company-policies-allowed-required-or-banned).

_Last reviewed: 2026-10_
