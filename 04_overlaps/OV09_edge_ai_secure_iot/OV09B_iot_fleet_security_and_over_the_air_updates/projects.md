# OV09B · Labs and projects

Everything here runs on hardware you own and cloud accounts you own. Never probe, update, or "test" a device, network or tenant belonging to anyone else, and never connect a lab device to a network you do not administer. Budget alarms and a teardown script from Lab 1 onwards.

**Hardware for the course.** The labs are written for a small bench: three to five boards of the same family (ESP32-S3 development boards, Raspberry Pi Pico 2, or an nRF52840 kit), at least one Linux-class board (Raspberry Pi 4 or 5, or a BeagleBone), a secure element or TPM breakout, a USB logic analyser, and a bench supply or USB power meter you can cut on command. A relay or a programmable USB hub makes power-cut testing repeatable. Everything else is open source or a free developer tier. Students without hardware can complete Labs 4, 6, 8 and parts of 7 with QEMU and Renode plus a simulated fleet, and should pair with a classmate for the hardware labs — the mastery gate requires physical devices.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Bench, threat model, case file | Build the bench with scripted power cuts; threat-model the update path only (STRIDE); write the one-decision analysis for Mirai, Ripple20 and the 2015 Fiat Chrysler recall | Wiring photo, teardown script, STRIDE table for the update path, three one-page case notes | 4 h |
| 2 · Identity and provisioning | On-device key generation, a test CA, DevID-style certificates; a provisioning station script that enrols 20 devices (real or simulated) with unique keys and an audit log | Provisioning script, 20 certificates, audit log, proof that a private key cannot be exported | 5 h |
| 3 · Secure boot and signing infrastructure | Verified boot with MCUboot (or vendor equivalent); move signing behind a KMS or HSM with an approval step; rotate a signing key across the bench fleet | Boot log showing unsigned, modified and revoked images refused; signing service design note; rotation evidence with no stranded device | 6 h |
| 4 · Manifests and a compromise-resilient repository | A manifest binding version, hardware compatibility, dependencies and digests; stand up a TUF repository with role separation and expiring metadata | Manifest, parser test suite, demonstration that stale-metadata replay and a wrong-hardware image are both refused | 6 h |
| 5 · Power-fail-safe A/B update | Dual-slot update with confirm-after-health-check, watchdog revert, redundant checksummed boot state, anti-rollback counter | State machine diagram, 25 randomised power-cut results (bricked count must be zero), refusal of a downgrade, documented service override | 8 h |
| 6 · Staged rollout with automatic halt | Campaign model as data; cohorts and rings; five health signals with thresholds set in advance; ship a deliberately bad build | Campaign definition, halt event log with elapsed time and exposed-device count, abort path demonstration | 6 h |
| 7 · Fleet inventory, telemetry budget and attestation | A fleet database keyed by device identity; a health report that fits 200 bytes per device per day; boot-measurement attestation with a verifier that refuses stale evidence | Schema, the one-minute "which devices run model v3 on hardware rev B" query, measured telemetry bytes, attestation verifier tests | 5 h |
| 8 · SBOM and vulnerability triage | Signed SBOM per release in CI (SPDX or CycloneDX) including RTOS and vendor SDK; triage five real published advisories against it; publish two VEX statements | SBOM artefacts and diff between releases, triage table with exploitability reasoning, two VEX statements with justifications | 5 h |
| 9 · Signed model updates | Sign the model separately, bind its version to firmware and manifest, verify at load; roll a worse model to 1% and halt on an accuracy proxy | Refusal of a tampered model at load, campaign log with the halt, honest model-confidentiality threat statement | 5 h |
| 10 · Fleet incident game day | A classmate injects one of: leaked signing key, wormable vendor-stack flaw, bad build at 40%, bricked cohort. You run the playbook | Timeline, decisions with reasons, hour-one notification draft, blameless after-action review with dated actions | 5 h |
| 11 · AI-drafted update code under test | Have an assistant write an update state machine and a manifest parser; fuzz the parser and run 50 randomised power cuts against the state machine | Failure table (failure, interruption point, root cause), the fix, and the prompt-and-review notes | 4 h |

## Projects

### P1 · Unbrickable update on one device (L1, ~6 hours)

**Real-world inspiration.** Field engineers measure an OTA system by one number: devices bricked per thousand updates. Android's A/B (seamless) update design and MCUboot's swap modes are public references for how the industry reaches zero.

**What to build.** A complete, power-fail-safe update path on one microcontroller board: dual slots, signed images with a manifest, verified boot, confirm-after-health-check with watchdog revert, redundant boot state, and an anti-rollback counter.

**Acceptance criteria**

- An unsigned image, an image with one flipped byte, an image signed with a revoked key, and an image for the wrong hardware revision are each refused, with the refusal visible in the boot log.
- 25 power cuts at pseudo-randomly chosen times during the update produce zero bricked devices; for each cut you state which mechanism recovered the device.
- A build that fails the health check reverts automatically within a stated watchdog budget, and the device reports the revert.
- A downgrade to an older version is refused by the counter; the documented field-service override requires a signed authorisation and is recorded in the device log.
- The update's flash and RAM cost, wall-clock duration and energy are measured, not estimated.

**Stretch goals.** Add delta updates and compare bytes and energy against full images. Port the same design to the Linux-class board with RAUC or SWUpdate and dm-verity.

**What it proves to an employer.** You can be trusted with the code path that can turn a product into a paperweight.

### P2 · Fleet management plane for 1,000 devices (L2, ~15 hours)

**Real-world inspiration.** Google IoT Core's shutdown on 16 August 2023 left customers migrating fleets they did not control, which is why teams insist on understanding the management plane even when they buy one. AWS IoT jobs, Azure Device Update for IoT Hub and the open-source stacks all expose the same concepts: identity, inventory, campaigns, health.

**What to build.** The cloud side of a fleet: device registry keyed by per-device identity, firmware and model inventory, campaign engine with cohorts and rings, health ingestion, automatic halt, and a dashboard. At least five devices are real; the rest are simulated clients that implement the same protocol, including offline behaviour.

**Acceptance criteria**

- 1,000 devices (≥ 5 real, the rest simulated) enrol with unique identities; no shared secrets anywhere; the enrolment audit log is complete.
- A campaign runs bench → internal → 1 device → 20% → 100% with halt conditions defined before the run; a deliberately bad build halts the campaign within the stated health budget, and the report names the exposed device count.
- 20% of simulated devices are offline for the campaign window; the completion curve and peak bandwidth are plotted, and jitter keeps peak concurrent downloads under a stated cap.
- Abort and resume both work mid-campaign and are logged with the operator identity.
- "Which devices run model v3 on hardware rev B, and when did each last check in" is answered by one query in under a minute, with the query shown.
- Telemetry stays within the per-device byte budget; the measured monthly cost per device is reported.
- Attestation: the verifier refuses evidence older than its freshness window, and a device whose boot measurement does not match policy is marked non-compliant rather than being silently updated.

**Stretch goals.** Run the same campaign through one managed service and your own stack, and write the build-versus-buy memo with measured numbers. Add anomaly detection that flags a cohort whose reboot rate triples.

**What it proves to an employer.** You can operate a fleet, not just flash a board — and you can answer the questions support and compliance teams ask.

### P3 · Secure, updatable edge-AI product dossier (L3, portfolio-grade, ~30 hours)

**Real-world inspiration.** UK PSTI (effective 29 April 2024) requires a published support period; the EU Cyber Resilience Act requires reporting of actively exploited vulnerabilities from 11 September 2026 and security updates across the support lifetime; ETSI EN 303 645 and NIST IR 8259A are the baselines customers audit against. The scenario below is illustrative and runs entirely on your own hardware.

**Scenario (illustrative).** A cold-storage operator deploys door-left-open and compressor-fault detection in warehouses. Devices must never send raw audio or video, must run for a stated battery life, and must be updatable for seven years. This is the OV09 overlap capstone scenario; P3 is the security, update and compliance half of it, and the model and measurement half comes from [OV09A](../OV09A_deploying_models_on_edge_devices/projects.md).

**What to build.**

1. A pilot fleet of at least five devices running the OV09A model, with per-device identity, verified boot, signed firmware and signed model updates bound to each other.
2. The management plane from P2, hardened: scoped operator roles, approvals for campaign control, and an audit log of every fleet action.
3. A product-security programme: threat model, signed SBOM per release, vulnerability-disclosure policy, triage process with VEX, support-period statement, and end-of-life plan.
4. A compliance file: the design mapped to all 13 provisions of ETSI EN 303 645 and to NIST IR 8259A, with evidence per line (a test, a log, a code reference — never a claim alone).
5. A rehearsed incident playbook and one recorded game day.

**Acceptance criteria**

- **Identity and boot:** every device has a unique key generated on-device or injected under audit; secure boot refuses unsigned and revoked images, demonstrated on video or in logs.
- **Update safety:** signed A/B updates for firmware and model; 10 power cuts at random points across the fleet brick nothing; anti-rollback refuses an older vulnerable build.
- **Rollout safety:** a staged campaign halts automatically on a deliberately bad build; the halt and the exposed population are reported.
- **Model integrity:** a tampered model is refused at load; model version is visible in the fleet inventory and bound to a firmware compatibility range.
- **Privacy:** a 24-hour network capture shows only declared telemetry fields; no raw audio or video leaves any device.
- **Transparency:** SBOMs are signed and diffable between releases; at least three real advisories are triaged with published VEX statements and reasoning.
- **Compliance evidence:** every EN 303 645 provision is marked met, partially met with a plan, or not applicable with a reason; each "met" line points to evidence a third party could re-run.
- **Operations:** the game day contains the injected incident within a stated budget, and the after-action review lists at least five dated improvement actions.
- **Honesty:** a residual-risk section states plainly what an attacker with physical possession can still do, including what model encryption does not prevent.

**Stretch goals.** Add remote attestation with a hardware root of trust and make campaign eligibility depend on it. Publish the dossier (with keys and account identifiers removed) as a portfolio repository. Add an AI assistant that drafts advisory triage and measure its precision and recall against your manual triage over 20 advisories.

**What it proves to an employer.** You can ship a connected product that a security reviewer, a regulator and a support team can all live with for years. This dossier is the single strongest artefact for device-security and OTA interviews.

## Feeds into

- The [OV09 capstone](../README.md): P3 is the security, update and compliance half of the secure edge-AI fleet brief; OV09A supplies the model and the measurements.
- [EMB501 Frontier Seminar: Autonomous Systems and Physical AI](../../../03_majors/embedded_systems_iot/year_5/EMB501_frontier_seminar_autonomous_systems_and_physical/README.md): fleet attestation, on-device learning and update safety for safety-critical systems are seminar topics.
- [SEC501 Frontier Seminar: Threat Intelligence and Security Research](../../../03_majors/cybersecurity_defense/year_5/SEC501_frontier_seminar_threat_intelligence/README.md): your advisory triage data and firmware component inventory are research material.
- [THS501 Thesis or Capstone I](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) and [THS502](../../../05_shared_years_3_to_5/THS502_thesis_or_capstone_ii/README.md): update safety verification, attestation on constrained devices, and model confidentiality at the edge are thesis-sized questions.

_Last reviewed: 2026-10_
