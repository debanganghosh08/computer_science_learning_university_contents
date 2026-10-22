# OV09B · IoT Fleet Security and Over-the-Air Updates

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 8 | 4 (≈ 120 hours) | L3 → L4 | [EMB301](../../../03_majors/embedded_systems_iot/year_3/EMB301_microcontrollers_and_embedded_c/README.md), [MLE305](../../../03_majors/machine_learning_engineering/year_3/MLE305_applied_ml_tabular_vision_and_text/README.md); corequisites [EMB401](../../../03_majors/embedded_systems_iot/year_4/EMB401_edge_ai_and_tinyml/README.md), [MLE404](../../../03_majors/machine_learning_engineering/year_4/MLE404_efficient_inference_quantization_distillation/README.md); strongly recommended [OV09A](../OV09A_deploying_models_on_edge_devices/README.md) and [EMB402](../../../03_majors/embedded_systems_iot/year_4/EMB402_embedded_and_iot_security/README.md) | [EMB501](../../../03_majors/embedded_systems_iot/year_5/EMB501_frontier_seminar_autonomous_systems_and_physical/README.md), [SEC501](../../../03_majors/cybersecurity_defense/year_5/SEC501_frontier_seminar_threat_intelligence/README.md), [THS501](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) |

Part of the [OV09 Edge AI and Secure IoT overlap](../README.md), and the second of its two courses. [OV09A](../OV09A_deploying_models_on_edge_devices/README.md) gets one model onto one device and proves its accuracy, latency and power on real hardware. This course takes that device and multiplies it by ten thousand: identity for every unit, a signing chain nobody can borrow, updates that survive a power cut, rollouts that stop before they break a region, and a decade of vulnerability handling.

**What it assumes from each parent major**

- From **[embedded systems and IoT](../../../03_majors/embedded_systems_iot/README.md)**: [EMB301](../../../03_majors/embedded_systems_iot/year_3/EMB301_microcontrollers_and_embedded_c/README.md) for C, memory maps, flash and bootloaders; [EMB402](../../../03_majors/embedded_systems_iot/year_4/EMB402_embedded_and_iot_security/README.md) for device threat models, secure boot and the cryptographic primitives a microcontroller can afford. If you have not taken EMB402, read its chapters on secure boot and key storage before week 3 — this course operates those controls at fleet scale rather than re-teaching them.
- From **[machine learning engineering](../../../03_majors/machine_learning_engineering/README.md)**: [MLE305](../../../03_majors/machine_learning_engineering/year_3/MLE305_applied_ml_tabular_vision_and_text/README.md) for training and evaluating the models you will ship, and [MLE404](../../../03_majors/machine_learning_engineering/year_4/MLE404_efficient_inference_quantization_distillation/README.md) (co-requisite) for quantisation and compilation, so that a "model update" has a measurable accuracy contract and not just a new file hash.
- From **OV09A**: the device bring-up, measurement harness and hardware-in-the-loop CI you built there. OV09B adds the fleet, the keys and the law; it does not repeat conversion toolchains or latency benchmarking.

## Why this course matters now

A connected device is a computer you will never touch again. IoT Analytics counted 18.5 billion connected IoT devices in 2024 and forecasts 39 billion by 2030 ([IoT Analytics, Oct 2025](https://iot-analytics.com/number-connected-iot-devices/)), and the industry has already learned what happens when those devices cannot be updated: the Mirai botnet of 2016 recruited hundreds of thousands of cameras and routers using default credentials, and the authors of the USENIX measurement study note the device population simply could not be patched out of existence ([Antonakakis et al., USENIX Security 2017](https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/antonakakis)). When Google shut down its IoT Core service on 16 August 2023, every customer had to migrate device fleets they did not control (Google Cloud, IoT Core retirement notice, announced August 2022). Regulation now treats updatability as a product requirement: the UK's consumer connectable product security regime took effect on 29 April 2024 ([GOV.UK](https://www.gov.uk/government/publications/the-uk-product-security-and-telecommunications-infrastructure-product-security-regime)), and the EU Cyber Resilience Act, Regulation (EU) 2024/2847, requires manufacturers to report actively exploited vulnerabilities from 11 September 2026 with its main obligations from 11 December 2027 ([European Commission](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act)).

AI tools help with the writing: assistants draft OTA state machines, Kconfig fragments, SBOM pipelines and compliance matrices quickly, and vulnerability databases are increasingly enriched automatically. What no tool decides for you is which key lives in which hardware, whether a half-written flash page can be recovered on your specific part, what "safe to roll out" means for a device attached to a compressor, and who answers the regulator at hour six. That judgement, plus the discipline to test it on real hardware, is this course.

## Learning outcomes

By the end you can:

1. **Design** a device identity scheme — per-device keys, certificates and a manufacturing provisioning flow — and **explain** what an attacker gains from one extracted device compared with a shared secret.
2. **Build** a secure boot and firmware signing chain with a root of trust held outside the build machine, including key rotation and revocation, and **demonstrate** rejection of unsigned, modified and revoked images.
3. **Implement** an over-the-air update client with A/B (dual-slot) or delta delivery that is power-fail safe, and **prove** recovery from interruption at randomised points.
4. **Prevent** rollback to older vulnerable versions with monotonic counters or equivalent, and **justify** the exceptions a field-service team will demand.
5. **Compare** update architectures against RFC 9019, the SUIT manifest model (RFC 9124), TUF and Uptane, and **choose** one with a written threat argument.
6. **Operate** a staged rollout: cohorts, health metrics, automatic halt, resume and abort, with evidence from a deliberately bad build.
7. **Monitor** a fleet under bandwidth and power constraints, **attest** device state, and **answer** "which devices run which firmware and model version" in under a minute.
8. **Run** a product-security programme: SBOM per release, vulnerability intake and disclosure policy, triage with VEX, and a mapping of design to ETSI EN 303 645 and NIST IR 8259A with evidence.
9. **Protect** a deployed model as an asset: integrity on device, version binding to firmware, and an honest statement of what cannot be prevented on hardware an attacker owns.
10. **Verify** AI-drafted update logic, policies and compliance claims against hardware behaviour and the actual text of a standard.

## Chapters and lessons

### Chapter 1 · What goes wrong in fleets (week 1)

| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 The case file | Mirai (2016): default credentials and an unpatchable population; Ripple20 (2020): a TCP/IP stack flaw inherited by millions of devices through the supply chain; the 2015 Fiat Chrysler recall of 1.4 million vehicles, where the fix arrived on a posted USB stick because there was no OTA path | For each case write the "one design decision that would have changed the outcome" |
| 1.2 Lifecycle thinking | A device's ten-year timeline: manufacture, provision, deploy, update, vulnerability, end of support, decommission; who owns each stage | Draw the lifecycle for a device you choose; mark where keys are created and destroyed |
| 1.3 Threat model of a fleet | Attacker with physical possession of one device; attacker on the local network; attacker in the update path; malicious insider at the factory; a bug in your own build | Build a STRIDE table for the update path only |
| 1.4 The legal lab | Devices you own, your own cloud sandbox, a bench power supply, a USB logic analyser; never probe or update someone else's device or network | Set up the bench and a teardown script; photograph the wiring for your report |

**Check your understanding:** Why is "the device cannot be updated" a security finding rather than a product limitation? What does an attacker who owns one device learn about the other nine thousand under a shared-secret design? Which stage of the lifecycle is cheapest to fix and most often skipped?

### Chapter 2 · Device identity (week 2)

| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Identity primitives | Per-device key pairs; IEEE 802.1AR DevID (IDevID and LDevID); X.509 for devices; why shared symmetric keys and serial-number-derived secrets fail | Issue a DevID-style certificate for one board from a test CA |
| 2.2 Where the key lives | Microcontroller one-time-programmable fuses, secure elements (for example ATECC608, SE050), TPM 2.0 (ISO/IEC 11889), Arm TrustZone with Trusted Firmware-M, PSA Certified levels | Compare three storage options on cost, extraction resistance and board area |
| 2.3 Keys that are never exported | On-device key generation versus injection; DICE (TCG Device Identifier Composition Engine) layered identities | Generate a key on-chip; show that the private key cannot be read back |
| 2.4 Provisioning at scale | Factory flows: injection station, certificate signing requests, audit logs; zero-touch enrolment and RFC 8995 BRSKI; claiming a device to a customer account | Script a provisioning station that enrols 20 simulated devices with unique certificates and an audit trail |

**Check your understanding:** What exactly is compromised when one device's private key leaks, under a per-device design? Why does the factory need an audit log, and what would you check in it? Which of your storage options survives an attacker with a hot-air station?

### Chapter 3 · Secure boot and the signing chain (week 3)

| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 The chain | Immutable boot ROM → bootloader → application; measured versus verified boot; MCUboot and Trusted Firmware-M as reference implementations; what "root of trust" means in silicon | Enable verified boot on your board; show an unsigned image rejected |
| 3.2 Signing infrastructure | Keys in an HSM or cloud KMS, not on a laptop; separation of build and signing; release approval; signing logs; reproducible builds so a signature means something | Move signing to a KMS-backed service; sign a release through an approval step |
| 3.3 Key rotation and revocation | Multiple trusted keys in a trust store, staged introduction of a new key, revoking a leaked one, what happens to devices offline during rotation | Rotate a signing key across your bench fleet with no device stranded |
| 3.4 When the chain is already broken | Shipping fleets with a leaked key or a disabled check: containment options, network-level mitigation, recall economics | Write the one-page decision memo for a leaked production signing key |

**Check your understanding:** Why does verified boot protect nothing if the signing key sits in CI with no approval? What is the device's behaviour during rotation if it has been powered off for two years? Why is a revocation list on the device a double-edged control?

### Chapter 4 · Update architectures (week 4)

| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 The reference architecture | RFC 9019, *A Firmware Update Architecture for Internet of Things*: author, device, status tracker, firmware server; the manifest as the security boundary | Map your design onto RFC 9019's roles; name what you are missing |
| 4.2 Manifests | RFC 9124, the SUIT manifest information model; the IETF SUIT working group's manifest format over COSE (RFC 9052); what a manifest must bind: version, dependencies, hardware compatibility, digests | Write a manifest for a two-image update and validate it on device |
| 4.3 Compromise-resilient repositories | TUF (The Update Framework): role separation, threshold signing, timestamp and snapshot metadata, freeze-attack protection; Uptane's director and image repositories for vehicles (IEEE-ISTO 6100 standard) | Stand up a TUF repository; demonstrate that a stale-metadata replay is refused |
| 4.4 Delivery mechanics | Full image, A/B slots, delta and block-based updates; bandwidth cost on cellular and LoRaWAN; resumable transfer; MQTT 5.0, CoAP (RFC 7252) with DTLS 1.3 (RFC 9147), LwM2M firmware update object | Measure bytes and energy for full versus delta update of the same build |

**Check your understanding:** Which attacks does a signed image alone not stop that a TUF-style repository does? Why must a manifest state hardware compatibility? When is a delta update the wrong choice despite the bandwidth saving?

### Chapter 5 · Power-fail-safe updates (week 5)

| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Flash reality | Erase blocks, write granularity, partially written pages, wear, bad blocks; why "it worked on my desk" is not a result | Interrupt a write mid-page; read back and describe what you see |
| 5.2 A/B and recovery | Dual-slot layouts, a confirm/commit step, watchdog-driven revert, a minimal recovery image; swap-move versus swap-scratch in MCUboot | Implement commit-after-health-check; show automatic revert on a failing build |
| 5.3 Atomic state | Boot state in redundant, checksummed records; the update state machine with every transition power-safe; filesystem choices (LittleFS, journaled ext4, read-only rootfs with overlay) | Draw the state machine; prove every state is resumable |
| 5.4 Anti-rollback | Monotonic security counters in fuses or the secure element; firmware version policy; the field-service exception and how to bound it | Refuse an older vulnerable image on hardware; document the service override and its audit trail |
| 5.5 Linux-class devices | RAUC, SWUpdate and Mender; Android A/B (seamless) updates as a design reference; dm-verity for a read-only rootfs | Run an A/B update on a Linux board with dm-verity enabled |

**Check your understanding:** Why is a single boot-state byte in flash a bricking bug? What does the commit step buy that signature verification cannot? How do you keep anti-rollback from blocking a legitimate emergency downgrade forever?

### Chapter 6 · Rollouts (week 6)

| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Campaigns | Cohorts and rings (bench, internal, 1 device, 1%, 20%, 100%); device groups by hardware revision, firmware version, geography and customer | Define the campaign model as data, not code |
| 6.2 Health signals | What a device can report cheaply: boot success, crash counts, reset reasons, memory high-water mark, inference latency, battery curve; defining a halt condition before the rollout | Choose five signals and the thresholds that halt a campaign |
| 6.3 Automatic halt and abort | Halt, pause, resume, abort and the difference; the "we cannot roll back this migration" case; schema and protocol compatibility across versions | Ship a deliberately bad build; show the halt firing within your stated budget |
| 6.4 Scheduling reality | Maintenance windows, duty cycles, devices that are offline for weeks, cellular data costs, thundering-herd avoidance with jitter, download windows | Simulate 1,000 devices with 20% offline; report completion curve and peak bandwidth |
| 6.5 Platform options | AWS IoT jobs and software packages, Azure Device Update for IoT Hub, Golioth, Memfault, Balena; build-versus-buy with the lock-in question Google IoT Core made real | Compare one managed service and one self-hosted stack on the same campaign |

**Check your understanding:** Why does a halt condition chosen after the rollout starts not count? What makes a protocol change harder to roll back than a model change? How would you reach a device that only wakes once a week?

### Chapter 7 · Fleet visibility and attestation (week 7)

| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Telemetry under constraints | Byte budgets, batching, compression, sampling, coalescing; event versus metric; cost per device per month | Fit a useful health report into 200 bytes per device per day |
| 7.2 Crash and fault reporting | Coredumps on constrained devices, fault handlers, reset-reason tracking, symbolication; linking a crash to a firmware and model version | Capture and symbolicate a real crash from your board |
| 7.3 The inventory question | A fleet database keyed by device identity with firmware version, model version, hardware revision, last check-in, campaign state | Answer "which devices run model v3 on hardware rev B" in one query |
| 7.4 Remote attestation | RFC 9334 (RATS) architecture: attester, verifier, relying party; evidence, endorsements and appraisal policy; attestation on a microcontroller versus a TPM-equipped board | Implement a simple boot-measurement attestation and a verifier that refuses stale evidence |
| 7.5 Anomaly detection on the fleet | Behavioural baselines (traffic shape, wake frequency, inference rates), detecting a cohort behaving differently; where OV09A's on-device monitoring reports to | Alert on a cohort whose reboot rate triples |

**Check your understanding:** Why is attestation weaker than it looks on a device with no hardware root of trust? What does last-check-in time tell you that a version number does not? Which telemetry field would you drop first if the data plan halved?

### Chapter 8 · Product security programme (weeks 8–9)

| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Baselines | ETSI EN 303 645 and its 13 provisions; NIST IR 8259 and IR 8259A core baseline; IEC 62443-4-1 (process) and 4-2 (component) for industrial devices; India's TEC 31318:2021 code of practice | Score your device against EN 303 645 with evidence per provision |
| 8.2 Regulation | UK PSTI regime (effective 29 Apr 2024) and its three requirements including a stated support period; EU CRA obligations and the 11 Sep 2026 reporting duty; Matter device attestation certificates as a market gate | Write the support-period statement and the compliance file index |
| 8.3 Transparency | SBOM formats: SPDX (ISO/IEC 5962:2021) and CycloneDX (ECMA-424); NTIA minimum elements; generating an SBOM for a firmware build including the RTOS and vendor SDK | Produce a signed SBOM per release in CI; diff two releases |
| 8.4 Vulnerability handling | Intake (security.txt, a disclosure policy per ISO/IEC 29147), triage with CVE/CVSS plus exploitability, VEX statements (CISA minimum requirements) and CSAF 2.0 advisories, coordinated disclosure timelines, end-of-support notices | Triage five real advisories against your SBOM; publish two VEX statements with justifications |
| 8.5 Supply chain | Vendor SDKs you cannot read, binary blobs, long-lived toolchains, provenance for build artefacts, the Ripple20 lesson about inherited stacks | Identify every third-party component in your firmware and its support status |

**Check your understanding:** Why does an SBOM without VEX create work rather than reduce it? What does "support period" commit the company to, legally and operationally? Which EN 303 645 provision is hardest to evidence for your device, and why?

### Chapter 9 · The model as an asset (week 10)

| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Model integrity on device | Signing model artefacts separately from firmware; binding model version to firmware version and to the manifest; verifying the model at load, not just at download | Ship a signed model update; show a tampered model refused at load |
| 9.2 Model update as a campaign | Why model rollouts need the same rings and halts as firmware: accuracy regressions on device sensors, latency and thermal regressions | Roll out a worse model to 1% and halt on an accuracy-proxy metric |
| 9.3 Confidentiality limits | What encryption of a model file does and does not achieve on hardware an attacker owns; secure element decryption, TrustZone-resident inference; extraction through I/O as a residual risk | Write an honest one-page threat statement for model confidentiality on your hardware |
| 9.4 Data and privacy at the edge | Keeping raw audio, video and biometrics on device; declared telemetry fields; federated or on-device learning as a privacy decision with its own update risk | Capture 24 hours of network traffic; prove only declared fields leave |

**Check your understanding:** Why is "the model is encrypted" an incomplete answer to a customer's IP question? What accuracy proxy can a device compute without labels? Why does a model update need a hardware-compatibility field?

### Chapter 10 · Incidents and end of life (week 11)

| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Fleet incident response | Playbooks for a leaked signing key, a wormable flaw in a vendor stack, a bad build already at 40%, and a bricked cohort; who can press abort at 3 a.m. | Write and rehearse one playbook end to end |
| 10.2 Emergency updates | Fast-path campaigns, bandwidth and cost of a forced update, bricking risk versus exploitation risk, customer communication | Run an emergency campaign on the bench and record elapsed time |
| 10.3 Legal clocks | EU CRA actively-exploited reporting, India's CERT-In directions of 28 April 2022 (6-hour incident reporting), sector regulators; what goes in the first notification | Draft the hour-one notification for your scenario |
| 10.4 End of life | Announced support end, final security update, decommissioning, key destruction, data deletion, what the device does when the cloud is gone | Write the EOL plan, including offline-capable behaviour |

**Check your understanding:** When is *not* pushing an emergency update the safer decision? What must the device still do after your servers are switched off? Who in the company signs the end-of-support announcement, and what does it promise?

### Chapter 11 · AI in fleet operations (weeks 12–13)

| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 What the tools do well | Drafting OTA state machines, Kconfig and device-tree fragments, SBOM and VEX tooling, advisory triage summaries, compliance matrices; Memfault-style automated crash grouping | Have an assistant draft an update state machine; find its power-fail hole on hardware |
| 11.2 Verifying against hardware | Power-cut testing, fuzzing the manifest parser, replaying recorded flash traces; never accepting a generated bootloader change without a bench test | Run 50 randomised power cuts against AI-drafted update code; report failures |
| 11.3 Verifying against standards | Checking a generated compliance claim line by line against the published provision text; the common failure of confident but wrong clause numbers | Audit an AI-written EN 303 645 matrix; count and classify the errors |
| 11.4 Agents with fleet rights | Read-only fleet analysis versus campaign control; approvals, blast-radius limits, rate limits, audit; why a halt must be human-reachable | Design the permission model for a rollout assistant |

**Check your understanding:** Which fleet action should never be automatic, and what is your argument? Why is a generated clause number a safety issue and not just a typo? What evidence would make you trust automated crash triage?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Bench, threat model, case file | Update-path STRIDE table |
| 2 | 2 | Lab 2 · Per-device identity and provisioning station | 20 enrolled devices with audit log |
| 3 | 3 | Lab 3 · Secure boot and KMS-backed signing | Key rotation evidence |
| 4 | 4 | Lab 4 · Manifests and a TUF repository | Architecture note against RFC 9019 |
| 5 | 5 | Lab 5 · Power-fail-safe A/B update | **P1 due** |
| 6 | 6 | Lab 6 · Staged rollout with automatic halt | Bad-build halt recording |
| 7 | 7 | Lab 7 · Fleet inventory, telemetry budget, attestation | Fleet query under one minute |
| 8 | 8 | Lab 8 · SBOM and VEX pipeline | Signed SBOM per release |
| 9 | 8 | Lab 8 (cont.) · Advisory triage | Mid-term (AI off): flash, boot and manifest reasoning |
| 10 | 9 | Lab 9 · Signed model updates | **P2 due** |
| 11 | 10 | Lab 10 · Fleet incident game day | Hour-one notification draft |
| 12 | 11 | Lab 11 · AI-drafted update code under power-cut test | Failure table |
| 13 | 11 | Programme review | Compliance file index |
| 14 | — | Integration week | **P3 due** |
| 15 | Review | Live bench exam and oral defence of P3 | Final exam |

## Working with AI in this course

- **Use AI for:** first drafts of update state machines, partition layouts, provisioning scripts, campaign definitions and dashboards; explaining a vendor SDK's bootloader API; summarising advisories against a component list; generating SBOM and VEX tooling; drafting disclosure policies and compliance matrices for you to check.
- **Do without AI (drills):** reading a flash datasheet and deciding erase-block layout; designing the power-fail state machine; evaluating whether a key storage choice resists physical extraction; the mid-term and the final bench exam are AI-off.
- **Verify AI output by:** running every generated update path through randomised power cuts on real hardware; fuzzing any generated parser that touches a manifest; checking every standard or regulation claim against the published text and recording the clause you read; diffing generated SBOMs against a manual component inventory.
- **Where AI still fails here:** collect your own evidence in a log. The recurring failures you will see are confident but wrong register names and fuse semantics for a specific part, update code that is correct on average and unsafe at one interruption point, compliance matrices that cite provision numbers that do not say what the matrix claims, and advice that assumes a Linux-class device when yours is a microcontroller with 320 KB of RAM.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (11, with measured results and bench evidence) | 25% |
| Projects P1–P3 | 35% |
| Mid-term (AI off) | 10% |
| Final: live bench exam (AI off) + oral defence of P3 | 30% |

**Mastery gate.** You pass when you can, with AI tools off: (1) take an unprotected device and bring up verified boot, a signed A/B update and anti-rollback in one working day, with the unsigned, modified, revoked and downgraded images all demonstrably refused; (2) survive 25 randomised power cuts during an update with zero bricked devices and explain the mechanism that saved each one; (3) given a fleet of 1,000 simulated devices and a bad build, halt the campaign within your stated health budget and report the exposed population; (4) given a new advisory and your SBOM, produce a defensible triage decision and a VEX statement in 30 minutes.

## Industry reality

Device fleets are run by small teams with large consequences, and the public record shows what the work looks like. The 2015 Fiat Chrysler recall is the standard example of what it costs to have no update path: a software fix delivered to 1.4 million vehicles by mailed USB stick and dealer visits. Uptane exists because the automotive industry decided one signature was not enough for a safety-critical fleet, and it is now an IEEE-ISTO standard used by suppliers. Android's A/B update design is public and is the most-read reference for commit-and-revert on Linux-class devices. On the regulatory side, UK PSTI forces a public support period and EU CRA forces reporting and security updates for the product's support lifetime, which is turning "who owns OTA" into a named role on hardware teams rather than a side task for whoever wrote the bootloader.

**Interview questions from this course**

1. *A customer cuts power to a device in the middle of an update. Walk me through why it still boots.* Strong answer: dual-slot layout, the new image written only to the inactive slot, a redundant checksummed boot-state record updated atomically, a confirm step after a health check, watchdog-driven revert if confirm never arrives, and the specific flash write granularity that makes each step safe on that part.
2. *Your production signing key leaks. What happens in the next 24 hours?* Strong answer: stop signing, rotate to a pre-staged second trusted key, assess which devices already trust the new key and which are offline, decide on revocation and its stranding risk, network-level mitigations, customer and regulator communication, root cause in the build and approval path, and a plan for devices that may already have accepted a malicious image.
3. *Why is a signed firmware image not enough?* Strong answer: it does not stop rollback to a vulnerable signed version, replay of stale metadata, freeze attacks where a device is kept from learning of updates, mixed-and-matched image sets, or a compromised single key; names anti-rollback counters, manifests that bind versions and dependencies, and TUF-style role separation with thresholds and expiring metadata.
4. *How do you roll out to 100,000 devices without a bad night?* Strong answer: cohorts and rings with a bench and internal ring first, halt conditions and metrics agreed in advance, jitter and download windows for bandwidth, automatic halt plus a human-reachable abort, campaign state stored per device, and a rehearsed plan for the changes that cannot be rolled back.
5. *A new CVE lands in a library you ship. What do you do?* Strong answer: match it against the SBOM for every supported release, decide exploitability in your configuration, publish a VEX statement with the justification, schedule a fix or document why none is needed, check the regulatory reporting duty, and tell customers on the support-period terms you published.

## Resources (free first)

- **Standards and guidance:** RFC 9019, *A Firmware Update Architecture for Internet of Things* — https://www.rfc-editor.org/rfc/rfc9019.html ; RFC 9124, *A Manifest Information Model for Firmware Updates in IoT Devices* — https://www.rfc-editor.org/rfc/rfc9124.html ; IETF SUIT working group — https://datatracker.ietf.org/wg/suit/about/ ; RFC 9334, *Remote ATtestation procedureS (RATS) Architecture* — https://www.rfc-editor.org/rfc/rfc9334.html ; RFC 8995, *BRSKI* — https://www.rfc-editor.org/rfc/rfc8995.html ; ETSI EN 303 645 V3.1.3 — https://www.etsi.org/deliver/etsi_en/303600_303699/303645/03.01.03_60/en_303645v030103p.pdf ; NIST IR 8259 and 8259A — https://csrc.nist.gov/pubs/ir/8259/final and https://csrc.nist.gov/pubs/ir/8259/a/final
- **Update frameworks:** The Update Framework specification — https://theupdateframework.github.io/specification/latest/ ; Uptane — https://uptane.org/ ; MCUboot documentation — https://docs.mcuboot.com/ ; RAUC — https://rauc.readthedocs.io/ ; SWUpdate — https://sbabic.github.io/swupdate/ ; Mender — https://docs.mender.io/ ; Android A/B (seamless) updates — https://source.android.com/docs/core/ota/ab
- **Platforms and device security:** Trusted Firmware-M — https://www.trustedfirmware.org/projects/tf-m/ ; Arm PSA Certified — https://www.psacertified.org/ ; TCG DICE specifications — https://trustedcomputinggroup.org/work-groups/dice-architectures/ ; AWS IoT Device Management jobs — https://docs.aws.amazon.com/iot/latest/developerguide/iot-jobs.html ; Azure Device Update for IoT Hub — https://learn.microsoft.com/en-us/azure/iot-hub-device-update/
- **Transparency and disclosure:** SPDX — https://spdx.dev/ ; CycloneDX — https://cyclonedx.org/ ; CISA VEX minimum requirements — https://www.cisa.gov/resources-tools/resources/minimum-requirements-vulnerability-exploitability-exchange-vex ; OASIS CSAF 2.0 — https://docs.oasis-open.org/csaf/csaf/v2.0/csaf-v2.0.html ; ISO/IEC 29147 vulnerability disclosure (standard, paid; summaries free)
- **Reading:** Antonakakis et al., "Understanding the Mirai Botnet", USENIX Security 2017 — https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/antonakakis ; Samuel, Mathewson, Cappos and Dingledine, "Survivable Key Compromise in Software Update Systems", ACM CCS 2010; Karthik et al., "Uptane: Securing Software Updates for Automobiles", ESCAR Europe 2016
- **Paid, optional:** Memfault, Golioth and Balena hosted tiers (free developer tiers cover the labs); IEC 62443 standard texts. Not required for any lab.

## Sources

All checked October 2026.

- IoT Analytics, "Number of connected IoT devices" (28 Oct 2025) — https://iot-analytics.com/number-connected-iot-devices/
- Antonakakis et al., "Understanding the Mirai Botnet", USENIX Security 2017 — https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/antonakakis
- JSOF, Ripple20 research disclosure (2020), Treck TCP/IP stack vulnerabilities — https://www.jsof-tech.com/disclosures/ripple20/
- Fiat Chrysler Automobiles, recall of approximately 1.4 million vehicles for a software vulnerability (announced 24 Jul 2015); searchable in the NHTSA recalls database — https://www.nhtsa.gov/recalls
- Google Cloud, IoT Core retirement announcement (Aug 2022; service shut down 16 Aug 2023). Cited without a URL: the product documentation was removed after retirement.
- GOV.UK, UK Product Security and Telecommunications Infrastructure (Product Security) regime, effective 29 Apr 2024 — https://www.gov.uk/government/publications/the-uk-product-security-and-telecommunications-infrastructure-product-security-regime
- European Commission, Cyber Resilience Act, Regulation (EU) 2024/2847 (reporting from 11 Sep 2026; main obligations 11 Dec 2027) — https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act
- ETSI EN 303 645 V3.1.3 (2024-09) — https://www.etsi.org/deliver/etsi_en/303600_303699/303645/03.01.03_60/en_303645v030103p.pdf
- NIST IR 8259A, *IoT Device Cybersecurity Capability Core Baseline* (May 2020) — https://csrc.nist.gov/pubs/ir/8259/a/final
- RFC 9019 (Apr 2021), RFC 9124 (Jan 2022), RFC 9334 (Jan 2023), RFC 8995 (May 2021) — https://www.rfc-editor.org/
- IEEE-ISTO 6100.1.0.0, *Uptane Standard for Design and Implementation* — https://uptane.org/
- CERT-In Directions under section 70B (28 Apr 2022), 6-hour incident reporting — https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf
- CISA, *Minimum Requirements for Vulnerability Exploitability eXchange (VEX)* (Apr 2023) — https://www.cisa.gov/resources-tools/resources/minimum-requirements-vulnerability-exploitability-exchange-vex

_Last reviewed: 2026-10_
