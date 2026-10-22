# SAR · Security Architecture: interview question bank

| Role and market | Levels | Practise with | Score with |
|---|---|---|---|
| [SAR role page](../../01_market_map/roles/SAR_security_architecture.md) · [Security Architecture major](../../../03_majors/security_architecture/README.md) | Mid → Sr → Staff | [Mock kit 4.3](../how_to_run_a_mock_with_any_llm.md#43-system-design-60-minutes) · [Mock kit 4.8](../how_to_run_a_mock_with_any_llm.md#48-security-scenario-defensive-45-minutes) | [Rubrics](../rubrics.md), especially sections 7, 10 and 11 |

Security architecture interviews test whether you can look at a design you have never seen, find the flaw that matters, propose a control that engineers will actually build, and defend the residual risk to someone who signs for it. Almost every round is a conversation about a system: there is rarely a clean answer, and the interviewer is listening for how you reason about trust boundaries, blast radius, cost and evidence. Architecture is rarely an entry-level job, so the level tags here start at Mid; the [SAR major](../../../03_majors/security_architecture/README.md) explains the usual routes in (security, cloud, identity or backend engineering).

**Scope of this bank.** Concepts, defensive design, architecture, standards and law only. It contains no exploitation procedures, payloads or evasion techniques, which is also how these interviews are conducted: panels ask what you would *build*, not how you would break in. Build attacker intuition only in legal environments and under written authorisation, as [OFF](OFF_ethical_hacking_offensive_security.md) describes.

## 1. The typical loop

| Round | Duration | What it tests | AI policy you may meet | Mock brief |
|---|---|---|---|---|
| Recruiter and experience screen | 30–45 min | Which architectures you owned, what you decided, what went wrong | AI-off | Kit 4.12 |
| Architecture deep dive | 60 min | One system you designed, interrogated to the bottom: why this boundary, this key custody, this identity model | AI-off | Kit 4.12 with a design QUESTION |
| Design review exercise | 45–60 min | You are handed a design (payments service, AI agent with tool access, hospital network) and asked for risks and controls | AI-off; some employers allow documentation | Kit 4.3, security framing |
| Live threat modelling | 45–60 min | Running a session with "engineers" (your interviewers) without taking over or stalling | AI-off | Kit 4.8 with a design QUESTION |
| Domain depth | 45 min | Identity, cryptography and PKI, cloud, or AI systems, depending on the role | AI-off | Kit 4.8 |
| Risk communication role-play | 30–45 min | Explaining one risk and one recommendation to a non-technical executive | AI-off | Kit 4.12 |
| Behavioural | 45 min | Influence without authority, pushback from delivery teams, a control you got wrong | AI-off | Kit 4.11 |

**Level differences.** Mid: you can threat-model a service, specify controls and justify them against a standard. Sr: you drive the review, find the hard part early, and name what you would accept as risk and why. Staff and head-of: you own standards, reference architectures and the review board; questions move to sequencing a multi-year programme, budget and board communication.

**Certifications** (CISSP, CISSP-ISSAP, CCSP, SABSA, cloud security specialities) are used as résumé filters, especially in consulting, government and regulated sectors; the [major's section 7](../../../03_majors/security_architecture/README.md#7-certifications-worth-having-optional-never-required) gives honest notes on each. A written design review pack and a threat model you can defend count for more in the room.

## 2. How to use this bank

Answer aloud with a timer, then open the guide. Run any question as a mock by adding `QUESTION: <text>` to brief 4.3 or 4.8 in the [mock kit](../how_to_run_a_mock_with_any_llm.md); brief 4.8 plays the environment and gives you details only when you ask. Tags show the lowest level at which a question is common. Standards and cloud service features change: reason from mechanisms and say which current document you would check before writing a standard.

## 3. Questions

### Principles and frameworks

**Q1 · Mid · Least privilege, defence in depth and secure defaults: one concrete design example each. Which is faked most often?**

<details><summary>Answer guide</summary>

- **Testing:** whether principles are operational for you or decorative.
- **Strong answer:** least privilege: a service role that may read one bucket prefix and write one queue, with no `*` actions and no console access. Defence in depth: a payment endpoint protected by network policy, authenticated service identity, server-side authorisation on the object, an amount limit in the service, and an alert on limit breaches, so one failure is not fatal. Secure defaults: the paved-road template creates private subnets, encryption and logging without anyone asking, and insecure settings require a documented exception. Defence in depth is faked most often: four controls that all depend on the same identity provider or the same network assumption are one control drawn four times. Test the claim by removing one layer on paper and asking what still holds.
- **Common mistakes:** quoting the principles without an example; counting products as layers.
- **Follow-ups:** show me two "layers" in your last design that would fail together.
</details>

**Q2 · Mid · What is a trust boundary, and how do you find them in a diagram someone hands you?**

<details><summary>Answer guide</summary>

- **Testing:** the core skill under threat modelling and review.
- **Strong answer:** a trust boundary is any place where data or a request crosses between parties with different privileges or different degrees of trustworthiness, so something must be authenticated, authorised and validated. Find them by following the data: every network hop, every process or container edge, every tenant or customer edge, every third party or SaaS connector, every human role change (user → support agent → admin), every build-time to run-time hand-off, and every point where content authored outside your control is read by something inside it (uploads, email, webhooks, documents an AI assistant retrieves). Then ask three questions at each: who is asserting identity, who decides authorisation, and what validation happens to the data.
- **Common mistakes:** treating the network perimeter as the only boundary; drawing boundaries around components instead of across flows.
- **Follow-ups:** where is the boundary in a monolith with two tenants in one database?
</details>

**Q3 · Mid · A delivery team wants an exception to the standard: a public endpoint with an API key instead of your mandated identity flow. How do you decide, and what do you record?**

<details><summary>Answer guide</summary>

- **Testing:** governance that does not stall delivery.
- **Strong answer:** ask what the standard was protecting against and whether that threat applies here (who can reach the endpoint, what the key grants, what the data is worth). Offer the cheapest compliant option first (a short-lived token, a gateway that terminates identity). If an exception is still the right call, bound it: scope, expiry date, compensating controls (IP allow-list, per-key rate limit, monitoring and alerting, no write access), the named accountable owner, and the follow-up ticket. Record it as a risk acceptance with the decision, the alternatives considered and the review date, in the same register the board sees. Track exception volume per standard: if everyone needs one, the standard is wrong.
- **Common mistakes:** saying no with no alternative; approving verbally with nothing written.
- **Follow-ups:** the expiry passes and nothing has changed. What happens?
</details>

**Q4 · Mid · Reference architecture, standard, guardrail, guideline: what is the difference, and why does it matter?**

<details><summary>Answer guide</summary>

- **Testing:** how you actually change engineer behaviour at scale.
- **Strong answer:** a *guideline* advises; a *standard* is mandatory and testable ("all service-to-service calls use mutually authenticated TLS with short-lived certificates"); a *guardrail* is a standard enforced by the platform, so violating it fails or is impossible (a policy that denies public object access, a pipeline gate on unsigned images); a *reference architecture* is a worked, buildable example that satisfies the standards, which teams copy. The order matters because documents do not change behaviour at scale: adoption comes from paved roads and guardrails, and the standard exists so the guardrail can be justified and audited. Write standards so each clause is testable by a machine or a reviewer, and link each to the threat it addresses.
- **Common mistakes:** a 60-page standard with no enforcement path; guardrails with no written rationale, which teams then route around.
- **Follow-ups:** how do you roll out a new guardrail without breaking 300 existing services?
</details>

**Q5 · Mid · NIST CSF 2.0, ISO/IEC 27001, SABSA and a cloud provider's security pillar: what is each for, and how do you avoid doing all four?**

<details><summary>Answer guide</summary>

- **Testing:** framework literacy without framework worship.
- **Strong answer:** CSF 2.0 (2024, which added the Govern function) organises and communicates a programme's outcomes, useful for profiles and board reporting ([NIST](https://www.nist.gov/cyberframework)). ISO/IEC 27001:2022 certifies a management system: a risk process plus Annex A controls, useful when customers demand certification. SABSA is a method for deriving architecture from business attributes and is the only widely used framework specific to security architecture. A cloud provider's security pillar (for example the AWS Well-Architected security pillar) is prescriptive design guidance for that platform ([AWS](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html)). Avoid duplication by keeping one control set as the source of truth, mapping it once to each framework, and generating the rest; collect evidence once, automatically, from the systems themselves.
- **Common mistakes:** calling CSF a certification; maintaining four separate spreadsheets of the same controls.
- **Follow-ups:** a customer asks for a control that contradicts your standard. What do you do?
</details>

### Threat modelling

**Q6 · Mid · Threat-model a one-to-one video consultation feature for a telehealth app. You have 20 minutes.**

<details><summary>Answer guide</summary>

- **Testing:** structured threat modelling under time pressure.
- **Strong answer:** start with the four questions of the [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/): what are we building, what can go wrong, what will we do, did we do a good job. Sketch the flow: patient app, doctor app, signalling service, media relay, scheduling and records service, notification provider, recording store. Name assets (identity of both parties, the consultation content, the record, the prescription) and boundaries. Then walk STRIDE per flow: spoofing (can someone join the wrong consultation; is the join link the only authenticator), tampering (prescription integrity), repudiation (who attended, audit log), information disclosure (recordings, metadata, the notification body on a lock screen, third-party media relay), denial of service (consultation unavailability is a clinical issue, not only an availability one), elevation (support staff access to records). Pick the top three by impact and likelihood, propose a control each, and state what you are explicitly not covering. Name India's DPDP Act 2023 obligations for health data and the need for consent and retention rules.
- **Common mistakes:** listing threats with no ranking; skipping the human roles (support, admin, clinician) where most real incidents live.
- **Follow-ups:** the product team wants a shareable join link with no login. What do you require in exchange?
</details>

**Q7 · Mid · Engineers say threat modelling takes too long. Make it fit a two-week sprint.**

<details><summary>Answer guide</summary>

- **Testing:** making a method survive contact with delivery.
- **Strong answer:** tier it. Most changes get a five-minute checklist in the pull-request template (new boundary, new data class, new dependency, new privilege, new untrusted input — any yes triggers a review). Significant features get a 60-minute session with the team, an agenda, a diagram prepared in advance, and output as tickets in their own backlog with acceptance criteria, not a document in your drive. High-risk designs get the full session plus a written review. Keep a library of per-pattern threat models (public API, file upload, webhook receiver, background job, agent with tools) so teams start from 80% instead of blank. Measure adoption and whether findings were fixed, not how many models exist.
- **Common mistakes:** one heavyweight process for everything; output that lands nowhere a developer looks.
- **Follow-ups:** which findings would you let the team close themselves without you?
</details>

**Q8 · Mid · A tool produced 42 candidate threats from our design document. What do you do with them?**

<details><summary>Answer guide</summary>

- **Testing:** verification of machine-generated security work, which is now a standard round.
- **Strong answer:** treat the list as a prompt for thinking, not a result. Deduplicate and group; drop threats that do not apply to this architecture; check for the categories the generator cannot see, which are usually the business logic, the authorisation model, the human roles and the specific trust assumptions of your platform. Then ask the opposite question: what did it miss? Measured reliability is the reason for caution: five models classifying 5G threats with STRIDE reached at most 72% accuracy, and a follow-up study found larger or domain-adapted models gave gains "neither consistent nor sufficient for reliable threat modelling" ([arXiv 2505.04101](https://arxiv.org/abs/2505.04101); [arXiv 2605.10808](https://arxiv.org/abs/2605.10808)). Vendor tools now generate first drafts from design documents or code ([AWS Security Agent](https://aws.amazon.com/about-aws/whats-new/2026/06/aws-security-agent-threat-modeling/)), which is useful for coverage and useless for judgement. Keep a record of what you rejected and why: that record is the evidence a reviewer existed.
- **Common mistakes:** pasting the output into a ticket queue; dismissing the tool entirely instead of using it for breadth.
- **Follow-ups:** how would you evaluate such a tool before adopting it across 40 teams?
</details>

**Q9 · Sr · A payments platform launches in three weeks with eleven open findings. How do you decide what ships?**

<details><summary>Answer guide</summary>

- **Testing:** risk decisions with a date attached.
- **Strong answer:** classify by what an attacker gains and how reversible it is: findings that allow unauthorised movement of money, cross-tenant data access, or loss of audit integrity block the launch; findings that increase effort or noise can ship with compensating controls and a dated fix. For each shipped finding, write the compensating control (limits, monitoring, manual review of the first N transactions, a kill switch), the detection that tells you it was exercised, the owner and the deadline. Get acceptance from the person accountable for the business outcome, not from security; security advises, the business accepts. Add the regulatory layer explicitly (RBI requirements for regulated entities, PCI DSS scope if cards are involved, CERT-In reporting duties if something goes wrong) and record the decision where an auditor can find it.
- **Common mistakes:** accepting risk on the business's behalf; a blanket "all highs block launch" that gets you excluded from the next launch.
- **Follow-ups:** one accepted finding is exploited after launch. What do you say in the review?
</details>

### Identity and authorisation

**Q10 · Mid · Design authorisation for a multi-tenant SaaS where customers can share individual records with named users.**

<details><summary>Answer guide</summary>

- **Testing:** the most common architecture failure class in SaaS.
- **Strong answer:** separate the decision from the enforcement: a policy decision point with an explicit model (roles for coarse access, relationship- or attribute-based rules for per-record sharing), enforced server-side on every object access, never in the UI and never only at the API gateway. Put tenant identity in the authenticated context, derived from the token, never from a request parameter or header the client controls. Prefer a query that cannot return another tenant's rows (tenant predicate pushed into the data layer, or row-level security) over a check the developer must remember. Make decisions auditable: log subject, object, action, decision and the rule that fired. Test it: automated cross-tenant tests in CI for every endpoint, generated from the route table so new endpoints fail the build until covered. Broken object-level authorisation is top of the [OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0x11-t10/) for a reason: it is invisible to scanners and obvious to a motivated user.
- **Common mistakes:** sprinkling `if user.role == admin` through handlers; a shared service account that reads everything.
- **Follow-ups:** a customer wants their own identity provider and their own admin roles. What changes?
</details>

**Q11 · Mid · How do services authenticate to each other without long-lived secrets?**

<details><summary>Answer guide</summary>

- **Testing:** workload identity, the backbone of zero trust between services.
- **Strong answer:** give each workload a cryptographic identity issued by the platform and attested by where it runs (orchestrator, cloud instance metadata, hardware root), with short-lived credentials rotated automatically: SPIFFE/SPIRE for a portable model, or the cloud provider's workload identity federation. Authenticate with mutually authenticated TLS, or bind tokens to the client's key ([RFC 8705](https://www.rfc-editor.org/rfc/rfc8705.html)) so a stolen token is not enough. Authorise on the workload identity plus the end user's context where the call acts for a user. Keep a break-glass path for systems that genuinely cannot do this, with a vaulted secret, tight scope and monitoring. The benefits are revocation by expiry, no secrets in repositories or images, and a real inventory of who calls whom.
- **Common mistakes:** a single static API key shared by twelve services; mutual TLS with a certificate valid for ten years.
- **Follow-ups:** how do you authorise a call that crosses from your cloud into a partner's network?
</details>

**Q12 · Mid · Roll out phishing-resistant authentication to 30,000 staff, including shared shop-floor devices and field staff with low-end phones.**

<details><summary>Answer guide</summary>

- **Testing:** identity architecture that survives real users.
- **Strong answer:** target FIDO2/WebAuthn credentials (passkeys or security keys) because they are bound to the relying party's origin, so a look-alike site cannot use them ([W3C WebAuthn](https://www.w3.org/TR/webauthn-3/)); NIST's digital identity guidelines (SP 800-63, Revision 4) describe the authenticator assurance levels to aim at. Sequence by risk: administrators and finance first, then everyone. Handle the hard cases deliberately — shared devices get per-user hardware keys or kiosk-mode sign-in with short sessions; field staff get platform passkeys on their own phone plus an offline fallback; contractors get issued keys. The hardest part is not enrolment, it is **recovery**: a help-desk reset path that accepts a phone call and a date of birth undoes the whole programme, so design identity-proofed recovery (in person, manager attestation, a second registered key) and measure how often it is used. Finish the job by disabling legacy authentication paths that bypass the new factor, which is where most residual risk sits.
- **Common mistakes:** stopping at "we enabled MFA"; leaving SMS or push-approval as a universal fallback.
- **Follow-ups:** a plant has no mobile phones allowed on the floor. Now what?
</details>

**Q13 · Sr · An AI agent must act on a user's behalf across three internal systems. Design its identity and permissions.**

<details><summary>Answer guide</summary>

- **Testing:** identity for non-human actors, the fastest-growing part of this job.
- **Strong answer:** the agent gets its own workload identity, and acting for a user is an explicit delegation with the user's identity carried in the request context, so every downstream authorisation decision sees both the agent and the principal. Permissions are the intersection of what the agent may do and what the user may do — never a service account that exceeds every user. Scope narrowly per tool rather than per agent, make irreversible actions require a separate approval token, and apply budgets (rate, amount, step count). Do not forward the user's token to downstream APIs: the [MCP security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) forbid token passthrough and describe the confused-deputy problem for proxying connectors. Log every tool call with the principal, the agent, the inputs and the decision, and keep a revocation path that kills an agent's credentials in seconds. CISA and partner agencies' 2026 guidance on agentic AI advises limited privileges and human approval for decision-making steps ([CISA](https://www.cisa.gov/news-events/news/cisa-us-and-international-partners-release-guide-secure-adoption-agentic-ai)).
- **Common mistakes:** one admin service account "because the agent needs to do everything a human can"; permissions described only in the system prompt.
- **Follow-ups:** the agent runs scheduled work at night with no user present. Whose authority does it use?
</details>

### Cryptography and PKI

**Q14 · Mid · Where does encryption at rest actually help, and what does it not protect against?**

<details><summary>Answer guide</summary>

- **Testing:** honesty about a control that is often over-sold.
- **Strong answer:** it protects against loss of the medium and against access paths that bypass the application: a stolen disk or backup tape, a decommissioned drive, a snapshot copied to the wrong account, an operator reading raw files. It does not protect against anything that goes through the application or the database with valid credentials, which is how most data loss happens; a compromised service with its key attached decrypts transparently. What changes the answer is key custody and separation: keys in a managed key service or HSM, envelope encryption with per-tenant or per-record data keys, key use logged and alertable, and the key access path authorised separately from the data access path. For the strongest claims you need application-layer encryption, tokenisation of the sensitive field, or simply not storing it.
- **Common mistakes:** presenting disk encryption as protection against application compromise; claiming a compliance control as a security outcome.
- **Follow-ups:** a regulator asks you to prove a specific record is unreadable to your own staff. What architecture gives you that?
</details>

**Q15 · Mid · Design key management for a platform that stores card data and national identifiers.**

<details><summary>Answer guide</summary>

- **Testing:** key architecture plus data minimisation.
- **Strong answer:** first reduce the problem: tokenise card numbers so the platform holds a token and a processor holds the number, which shrinks PCI DSS scope; store only the identifier fragments the business genuinely needs, and hash with a keyed function where you only need matching. Then: a managed key service or HSM as the root of trust, envelope encryption (data keys wrapped by key-encryption keys), separate keys per environment and per data class, no key material in application code or configuration, rotation that is possible without re-encrypting the world (rotate the wrapping key, re-wrap data keys), key policies that separate "use the key" from "manage the key", and dual control for destructive operations. Log every key use, alert on unusual decrypt volume, and write down the recovery story (what happens if a key is deleted) because that is where key management kills availability. Map it to the applicable regime: PCI DSS for cards, the DPDP Act 2023 for personal data in India, sector rules from RBI.
- **Common mistakes:** designing rotation that requires a full data migration; one key for the whole estate.
- **Follow-ups:** how do you prove to an auditor that a rotated key's old version can no longer be used?
</details>

**Q16 · Mid · An expired certificate took an internal service down for two hours. Architect the problem away.**

<details><summary>Answer guide</summary>

- **Testing:** PKI as an operational system, not a one-off issuance.
- **Strong answer:** the fix is automation and inventory, not a calendar reminder. Issue from an internal CA with an automated protocol (ACME or the platform's own issuance), make lifetimes short enough that renewal must be automated (days, not years), and have workloads fetch identities from the platform rather than carry files. Keep a discovered inventory, from certificate transparency logs for public certificates and from scanning plus issuance records internally, and alert on expiry at a horizon long enough to act. Add a canary that fails a renewal in staging weekly, so you learn the automation is broken before production does. Then handle the parts automation misses: hardware appliances, partner-pinned certificates, code-signing keys with long lifetimes and manual custody. Finally, write the incident's real lesson: the outage was caused by a dependency nobody owned.
- **Common mistakes:** buying longer certificates; a spreadsheet maintained by one person.
- **Follow-ups:** a partner pins your certificate. How do you rotate without breaking them?
</details>

**Q17 · Sr · Post-quantum migration: what do you do in the next twelve months?**

<details><summary>Answer guide</summary>

- **Testing:** programme thinking on a long-horizon change.
- **Strong answer:** the standards exist: NIST published ML-KEM, ML-DSA and SLH-DSA as FIPS 203, 204 and 205 in August 2024 ([NIST](https://csrc.nist.gov/pubs/fips/203/final)), and draft NIST IR 8547 sets out a transition in which today's RSA and elliptic-curve parameters are deprecated around 2030 and disallowed around 2035 (check the current draft status before quoting dates). Year one is inventory and agility, not replacement: find where cryptography is used (TLS terminators, internal service identity, code signing, document signing, databases, VPNs, hardware, vendor products), record algorithm, key length, lifetime and who owns it; identify data with a confidentiality life longer than the transition, which is the "harvest now, decrypt later" exposure and the first thing to move; make algorithms configurable rather than compiled in; turn on hybrid key exchange where your platform supports it and measure the handshake cost; put post-quantum readiness questions into procurement and vendor reviews. Treat signatures separately from key exchange: signature sizes and verification costs hit firmware and certificate chains hardest.
- **Common mistakes:** starting with a product purchase; treating it as a cryptography problem rather than an inventory and supplier problem.
- **Follow-ups:** which systems in your estate would you move last, and why is that acceptable?
</details>

### Secure delivery and supply chain

**Q18 · Mid · Design the delivery pipeline controls for a 200-engineer company. What is mandatory, and what is advisory?**

<details><summary>Answer guide</summary>

- **Testing:** secure SDLC architecture, framed as guardrails.
- **Strong answer:** mandatory and enforced: code review by someone other than the author; secret scanning that blocks (plus rotation of anything found); dependency scanning with a policy on known-exploited vulnerabilities; build in an ephemeral, isolated runner with no long-lived cloud credentials (workload identity federation instead); provenance generated for every artefact and signatures verified at deploy, so what runs is what the pipeline built ([SLSA](https://slsa.dev/), [Sigstore](https://www.sigstore.dev/)); an SBOM stored per release; infrastructure changes through policy-checked code. Advisory and measured: SAST findings beyond a blocking subset, coverage, container hardening. Align the programme to NIST SP 800-218, the Secure Software Development Framework ([NIST](https://csrc.nist.gov/pubs/sp/800/218/final)), so you can show provenance of your own practices. The architectural point: controls that run in the pipeline are standards that enforce themselves, and the paved road must be the fastest route to production or teams will build their own.
- **Common mistakes:** 14 blocking gates that teams bypass with an emergency flag; scanning without an owner for the findings.
- **Follow-ups:** a critical hotfix must ship in 20 minutes. Which gates survive?
</details>

**Q19 · Mid · A critical vulnerability sits in a transitive dependency three levels deep, and the direct vendor has no fix. What is the architectural answer?**

<details><summary>Answer guide</summary>

- **Testing:** reasoning about exposure rather than reacting to a score.
- **Strong answer:** establish where it actually runs (SBOM and dependency graph, including vendor products and container base images), then whether the vulnerable code path is reachable from untrusted input in your usage — most transitive findings are not. For genuinely exposed services, buy time with architecture: block the input shape at the edge, disable the feature or module, isolate the service (own account, own credentials, no egress, no secrets), add detection for exploitation attempts and hunt backwards in logs from before the announcement. In parallel, push the vendor, pin or vendor-patch if the licence allows, and set an exit plan with a date. Afterwards, fix the thing that slowed you down, which is almost always the inventory. Prioritise across the estate with exploitation evidence, not severity alone ([CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), [EPSS](https://www.first.org/epss/)); Log4Shell (CVE-2021-44228) is the standard worked example of why inventory beats scanning speed.
- **Common mistakes:** a company-wide freeze over an unreachable dependency; waiting for the vendor with no compensating control.
- **Follow-ups:** you have no SBOMs. How do you find it this week?
</details>

**Q20 · Mid · In one 2025 study, models chose the insecure implementation in 45% of security-relevant coding tasks. What does that change in your SDLC?**

<details><summary>Answer guide</summary>

- **Testing:** adapting architecture to how code is now written.
- **Strong answer:** the finding ([Veracode, Jul 2025](https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/)) says volume goes up and per-line scrutiny goes down, so move controls to where they scale: make the secure thing the default by shipping hardened frameworks and libraries (parameterised data access, an authorisation helper that fails closed, an output-encoding template layer) so generated code inherits safety; keep blocking checks fast and specific (secrets, injection patterns in data access, authorisation tests, dependency policy) because slow gates get bypassed; require tests for the security property, not only for the feature, and generate adversarial cases for the authorisation model; keep human review mandatory on security-relevant paths and name them explicitly (authentication, authorisation, crypto, file handling, deserialisation, payments). Also govern the tools: what context they may receive, what they may commit, and whether their changes are attributable.
- **Common mistakes:** banning assistants, which pushes use underground; trusting a scanner to catch design-level authorisation flaws.
- **Follow-ups:** how would you measure whether this is working over two quarters?
</details>

### Cloud, network and segmentation

**Q21 · Mid · Design a multi-account cloud foundation. What is mandatory in every account on day one?**

<details><summary>Answer guide</summary>

- **Testing:** cloud security architecture as guardrails rather than findings.
- **Strong answer:** accounts (or subscriptions/projects) as the blast-radius boundary, grouped by environment and sensitivity, created only by an automated factory. In every account from creation: centralised, tamper-resistant audit logging to a separate security account; organisation-level policies that deny the handful of things nobody may do (disable logging, make storage public, leave the approved regions, create long-lived access keys); no human long-lived credentials — federated single sign-on with short-lived roles and just-in-time elevation for privileged actions; a baseline network (private subnets, no default open ingress, controlled egress); encryption with customer-managed keys for sensitive data classes; a data perimeter so your resources can only be reached by your identities and your identities can only reach your resources; tagging that makes ownership discoverable; and configuration drift detection against the benchmark ([CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)). Everything else is a paved-road module teams opt into.
- **Common mistakes:** one account for everything with IAM as the only boundary; a dashboard of 4,000 findings instead of policies that prevent them.
- **Follow-ups:** a team needs a region you do not allow, for a customer's data residency. How do you handle it?
</details>

**Q22 · Mid · Leadership bought "a zero trust platform". What does zero trust actually require, and how do you sequence it?**

<details><summary>Answer guide</summary>

- **Testing:** architecture beyond vendor language.
- **Strong answer:** zero trust means no implicit trust from network location: every access decision is made per request from identity, device state and context, with least privilege and continuous verification, and it is a programme, not a product ([NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final)). Sequence by what unblocks the rest: strong identity first (single sign-on, phishing-resistant factors, privileged access), then device inventory and health signals, then replace broad network access with per-application access proxies for the highest-value applications, then service-to-service identity, then segmentation of the crown jewels, with decision logging throughout so you can see what is actually being allowed. Keep a measurable target per phase ("share of internal applications reachable only through the proxy", "share of admin access that is just-in-time"). Name the hard residue honestly: legacy applications that cannot do modern authentication, machine-to-machine traffic, and third-party connections.
- **Common mistakes:** starting with microsegmentation; declaring success when the VPN is replaced.
- **Follow-ups:** what do you do about the 1990s application that only speaks a proprietary protocol?
</details>

**Q23 · Mid · Segment a hospital network that contains medical devices which cannot be patched or have agents installed.**

<details><summary>Answer guide</summary>

- **Testing:** architecture where the usual controls are unavailable.
- **Strong answer:** you cannot harden the devices, so you change their environment. Inventory first, passively (traffic and device fingerprinting) because active scanning can disturb clinical equipment. Group devices into zones by function and criticality, with defined conduits between zones carrying only the protocols and destinations each needs, default-deny everywhere else — the zones-and-conduits model of IEC 62443, which is the right vocabulary for this answer. Deny general internet egress; allow vendor remote support only through a brokered, logged, time-bound path. Put monitoring where you can (span ports, flow records, DNS) since the endpoint cannot report. Bind it to clinical risk: the control must not delay a treatment, so changes go through the clinical engineering team and failure modes default to the device still working. Add contractual and procurement controls so the next device generation can be updated, and keep a documented risk acceptance for what remains.
- **Common mistakes:** proposing endpoint agents or forced patching; segmenting by VLAN with an any-any rule between VLANs.
- **Follow-ups:** an infusion pump needs a cloud service for firmware updates. Design that path.
</details>

### Securing AI systems

**Q24 · Mid · Design the security architecture for an internal agent that reads support tickets and updates records in the CRM.**

<details><summary>Answer guide</summary>

- **Testing:** the round that now appears in most AI-adjacent architecture loops.
- **Strong answer:** the central fact is that ticket content is untrusted input and the model cannot reliably separate data from instructions, so the architecture, not the prompt, has to contain the damage: process untrusted content in a step with no tools; give the acting step narrow, schema-validated tools (`get_customer(id)`, `propose_update(...)`, `apply_update(pending_id)` with an approval token) rather than a generic write or query tool; authorise every call server-side with the end user's identity and the agent's identity, with limits enforced in the service and not in the prompt; require human confirmation for irreversible or externally visible actions; strip or rewrite outbound links and images in generated output to close the exfiltration path; cap steps, tokens and time; log every call and keep traces for audit. Retrieval must respect the requesting user's existing permissions, enforced in the query. Frame the risks with [OWASP's Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) and its agentic companion ([OWASP, Dec 2025](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)), and test with a curated injection suite in a sandbox before launch.
- **Common mistakes:** "we instruct the model to ignore instructions in tickets"; one service account that can write any record.
- **Follow-ups:** how do you detect that a ticket contains content aimed at the agent, and what do you do when it does?
</details>

**Q25 · Sr · Review this AI-drafted cloud guardrail. The stated intent: "the data-processing service may read customer uploads and write results."**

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

- **Testing:** reading generated policy for principle-level flaws, the AI-era version of the design review round.
- **Strong answer:** (1) the intent is read one prefix and write one prefix; `s3:*` on `*` grants delete, policy changes and access to every bucket in the account, including logs and backups. (2) `kms:Decrypt` on `*` lets this role decrypt any data in the account, breaking the separation between data classes. (3) `sts:AssumeRole` on `*` makes least privilege meaningless: the role can become other roles, so the effective permission set is unbounded and unauditable. (4) The trust policy allows any service to assume the role, and has no external-identifier or source-account condition, which is the confused-deputy pattern. (5) No conditions at all: no account, VPC endpoint, region or encryption-context constraints. (6) Log permissions can create groups anywhere, and nothing prevents log deletion elsewhere. Rewrite: specific actions (`s3:GetObject`, `s3:PutObject`) on specific prefixes, `kms:Decrypt` restricted to one key with an encryption-context condition, no `sts:AssumeRole`, a trust policy naming the exact principal with a source-account condition, and a deny guardrail at the organisation level for the destructive actions. Then make the real fix: generate these from a reviewed module so nobody hand-writes them, and add a policy test that fails the build on wildcard resources.
- **Common mistakes:** fixing `s3:*` and leaving `sts:AssumeRole` and the trust policy, which are the two worst lines.
- **Follow-ups:** write the automated check that would have blocked this at pull-request time.
</details>

### Resilience and strategy

**Q26 · Sr · Design recovery for a ransomware event that reached the backup catalogue.**

<details><summary>Answer guide</summary>

- **Testing:** recovery architecture, where most programmes are weakest.
- **Strong answer:** assume the production identity plane is compromised, which means recovery cannot depend on it. Design for that: immutable or write-once backup copies with retention locks the production administrators cannot shorten; at least one copy logically and credentially isolated (separate account or tenancy, separate identity, separate keys, no shared automation); an isolated recovery environment where restores can be validated and scanned before anything rejoins the network; backups of the things people forget (identity directory, certificate authorities and key material, pipeline configuration, the runbooks themselves — on paper or offline); and an order of restoration derived from a minimum viable business definition, not from an asset list. Prove it: a restore test with a stopwatch, at least yearly, measured against stated recovery time and recovery point objectives, including a full identity-platform rebuild. Add the governance layer: who declares the disaster, who may authorise a rebuild, legal and regulatory notification paths (CERT-In's 6-hour reporting duty in India; DPDP Act notification obligations), and the written position on ransom payment decided before the night it matters. Frame the lifecycle with NIST SP 800-61 and the CSF Recover function.
- **Common mistakes:** backups in the same account with the same admin credentials; recovery plans never timed.
- **Follow-ups:** your identity provider is the compromised system. What is the first hour?
</details>

**Q27 · Mid · You have five minutes with the board. Present one risk and one recommendation.**

<details><summary>Answer guide</summary>

- **Testing:** risk communication, which decides senior architecture hires.
- **Strong answer:** lead with the business consequence, not the technical cause: what could stop, for how long, affecting whom, with what regulatory and financial exposure, and how likely it is in plain terms with the evidence behind that estimate. Then two or three options with cost, time and residual risk, your recommendation, and exactly what you need from them (money, a mandate, a deadline, acceptance). State assumptions and what would change your view. Close the loop: what you will report back, and when. Keep one page, no jargon, no vendor names, no fear without a decision attached. If they accept the risk instead, record the acceptance and the review date and thank them, because a recorded decision is a successful outcome.
- **Common mistakes:** a threat briefing with no decision requested; severity language ("critical") that means nothing to a board.
- **Follow-ups:** they ask for the single number that tells them whether security is improving. What do you give them?
</details>

**Q28 · Mid · Tell me about a time a delivery team overruled your security requirement.**

<details><summary>Answer guide</summary>

- **Testing:** influence without authority, and honesty.
- **Strong answer:** the context and the requirement; why they objected (usually cost, date or a requirement you had not justified); what you did — re-derived the requirement from the threat, offered a cheaper equivalent, escalated with a written risk rather than an argument, or accepted that they were right and changed the standard; the outcome, including what happened later; and the systemic change you made so the next team does not have the same fight (a paved-road component, a clearer standard, an earlier review point). Strong candidates can describe a case where they were wrong and the standard changed.
- **Common mistakes:** a story where you won by escalation only; blaming the team's "security culture".
- **Follow-ups:** how do you know your standards are not just slowing people down?
</details>

## Sources

Checked October 2026.

- NIST: Cybersecurity Framework 2.0 https://www.nist.gov/cyberframework ; SP 800-207 *Zero Trust Architecture* https://csrc.nist.gov/pubs/sp/800/207/final ; SP 800-218 *Secure Software Development Framework* https://csrc.nist.gov/pubs/sp/800/218/final ; SP 800-61 *Incident handling* (Rev. 3, 2025) https://csrc.nist.gov/pubs/sp/800/61/r3/final ; FIPS 203 *ML-KEM* (13 Aug 2024) https://csrc.nist.gov/pubs/fips/203/final (FIPS 204 and 205 published the same day); SP 800-63-4 *Digital Identity Guidelines* and draft NIST IR 8547 *Transition to Post-Quantum Cryptography Standards* (cited by title; check current status).
- OWASP: *Top 10 for LLM Applications* https://genai.owasp.org/llm-top-10/ ; *Top 10 for Agentic Applications* (9 Dec 2025) https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ ; *API Security Top 10 (2023)* https://owasp.org/API-Security/editions/2023/en/0x11-t10/ ; *Application Security Verification Standard* https://owasp.org/www-project-application-security-verification-standard/
- Threat Modeling Manifesto https://www.threatmodelingmanifesto.org/ ; Adam Shostack, *Threat Modeling: Designing for Security* (Wiley, 2014); Evan Gilman and Doug Barth, *Zero Trust Networks* (O'Reilly, 2017).
- Model Context Protocol, *Security Best Practices* (2026-07-28 revision) https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices ; CISA and international partners, *Careful adoption of agentic AI services* (1 May 2026) https://www.cisa.gov/news-events/news/cisa-us-and-international-partners-release-guide-secure-adoption-agentic-ai
- AbdulGhaffar and Matrawy, *LLMs and STRIDE threat classification* (arXiv 2505.04101, 2025) https://arxiv.org/abs/2505.04101 ; Pourhanifeh et al. (arXiv 2605.10808, May 2026) https://arxiv.org/abs/2605.10808 ; AWS Security Agent threat modeling (17 Jun 2026) https://aws.amazon.com/about-aws/whats-new/2026/06/aws-security-agent-threat-modeling/
- Veracode, *2025 GenAI Code Security Report* (30 Jul 2025) https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
- Supply chain and cloud baselines: SLSA https://slsa.dev/ ; Sigstore https://www.sigstore.dev/ ; CIS Benchmarks https://www.cisecurity.org/cis-benchmarks ; AWS Well-Architected security pillar https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html ; CISA *Known Exploited Vulnerabilities* https://www.cisa.gov/known-exploited-vulnerabilities-catalog ; FIRST *EPSS* https://www.first.org/epss/
- Identity standards: W3C *Web Authentication Level 3* https://www.w3.org/TR/webauthn-3/ ; RFC 8705 *OAuth 2.0 Mutual-TLS* https://www.rfc-editor.org/rfc/rfc8705.html ; RFC 9700 *OAuth 2.0 Security Best Current Practice* https://www.rfc-editor.org/rfc/rfc9700.html ; SPIFFE https://spiffe.io/
- India: CERT-In *Directions under section 70B(6)* (28 Apr 2022) https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf ; Digital Personal Data Protection Act, 2023 and the DPDP Rules notified 14 Nov 2025 https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014 ; RBI *FREE-AI Committee report* (13 Aug 2025) https://rbidocs.rbi.org.in/rdocs/PublicationReport/Pdfs/FREEAIR130820250A24FF2D4578453F824C72ED9F5D5851.PDF
- Standards cited by title: ISO/IEC 27001:2022; IEC 62443 (zones and conduits); PCI DSS v4.0.1; SABSA (https://sabsa.org/).
- Loop structure and skills demand: [SAR role page](../../01_market_map/roles/SAR_security_architecture.md) and [Security Architecture major, section 8](../../../03_majors/security_architecture/README.md#8-the-interview-loop-for-security-architecture-roles); ISC2 *2025 Cybersecurity Workforce Study* https://www.isc2.org/Insights/2025/12/2025-ISC2-Cybersecurity-Workforce-Study ; company AI policies: [section README](../README.md#6-company-policies-allowed-required-or-banned).

_Last reviewed: 2026-10_
