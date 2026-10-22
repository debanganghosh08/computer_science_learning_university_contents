# OV09A · Labs and projects

**Hardware.** Everything is designed around cheap hardware you keep: an ESP32-S3 board with a microphone or camera (or a Raspberry Pi Pico 2) for microcontroller work, a phone you already own for Chapter 9, and a USB current meter or a shunt resistor with a multimeter for energy work. Linux-class and accelerator labs use a Raspberry Pi with an accelerator, a Jetson-class module, or shared lab hardware; where you have none, each lab states the reduced version and what you must still measure. No lab needs a paid service.

**The measurement rule.** Every number in every submission states the hardware, the firmware or runtime build, the clock and power settings, the input distribution and the method. Datasheet figures are never accepted as measurements, averages are never accepted without percentiles, and a classmate must be able to reproduce any headline number within 10%.

**Safety and data.** Follow the electrical-safety notes from [EMB301](../../../03_majors/embedded_systems_iot/year_3/EMB301_microcontrollers_and_embedded_c/README.md) when working with shunts and batteries. Record audio and video only of yourself, of consenting classmates, or of objects — never of other people in public, and never of anything identifying. Keep captured datasets local and listed in the submission.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Budget sheet, hardware choice and rig | Write the budget sheet (memory, latency, power, thermal, cost); shortlist two boards with a decision record; assemble the rig and prove you can measure current | Budget sheet, decision record with rejected options, rig photograph, a current trace showing idle and active states | 5 h |
| 2 · Conversion and numerical verification | Export and convert one model with two toolchains; find and remove one accelerator fallback; verify layer by layer | Both artifacts with sizes, operator-coverage notes, per-layer deviation table with the largest value, flash/static/peak memory figures | 6 h |
| 3 · Quantisation, distillation and the frontier | Post-training int8 with two representative sets; quantisation-aware training or distillation to recover accuracy; plot the frontier | Accuracy table per method, the frontier plot (size, accuracy, latency, energy) with your chosen point and reason | 7 h |
| 4 · Parity test set and parity report | Capture and label ≥ 300 samples with your own device in the real environment; measure float-on-workstation against int8-on-device | Dataset description and labelling rules, parity report with confidence intervals and per-class deltas, one failure diagnosed as conversion or domain | 7 h |
| 5 · Preprocessing equivalence and pipeline | Automated equivalence test between training and device preprocessing; ring buffer with measured jitter; feature front end on device | Equivalence test (numerical, not visual), worst-case jitter figure, device-versus-Python feature comparison, accuracy and latency at three resolutions | 6 h |
| 6 · Latency, energy and thermal measurement | Full-pipeline latency percentiles; energy per inference with a shunt; a 30-minute sustained thermal test; memory high-water marks | Measurement report with method, p50/p95/worst latency, energy per inference and battery estimate, throughput-versus-temperature plot, a classmate's reproduction of one number | 6 h |
| 7 · Microcontroller deployment | Minimal operator set, arena sizing, optimised kernels, interrupt-driven sampling with deadlines | Arena size, kernel speed-up with the cause named, proof of no missed sample deadline under load, MLPerf-Tiny-style result line | 7 h |
| 8 · Accelerator, versions and pipeline | CPU-versus-accelerator benchmark; a pinned and documented stack; a video or audio pipeline holding a stated rate; two models sharing one accelerator | Benchmark with cost, version manifest and the error a deliberate mismatch produces, sustained-rate evidence with latency stability, concurrency effect per model | 6 h |
| 9 · Small language or speech model on device | Memory budget computed then verified; two runtimes compared; a 10-minute session measured; cloud-fallback policy implemented | Tokens per second and memory per runtime, time to first token, latency drift and battery used over 10 minutes, word error rate against the cloud version for speech, fallback demonstration | 7 h |
| 10 · Device farm and automated flashing | Two or more boards on a runner, power switching, flash and test from a pull request, recovery from a bricked board | Farm description and photograph, CI run flashing and testing automatically, bricked-board recovery evidence | 6 h |
| 11 · Replay suite and regression gates | 50 recorded sensor cases replayed through the real device path with golden outputs; accuracy, latency, energy and memory gates | Replay suite with per-case pass/fail, gate configuration, a planted regression blocked, flake rate over 20 runs and what you fixed | 7 h |
| 12 · Field telemetry and drift signals | Telemetry inside a stated daily byte budget; three label-free signals; uncertain-case upload with privacy limits | Telemetry schema with byte accounting, a simulated degradation detected by a signal, upload implementation with size cap and privacy note, version-coverage answer in under a minute | 5 h |
| 13 · Reproducible rebuild and model card | Rebuild last month's artifact from its record; publish the compatibility matrix and the model card | Hash and output comparison of the rebuild, compatibility matrix, model card with measured parity, latency, energy and failure behaviour | 4 h |
| 14 · Cost model and failure log | Cost per device per year for two hardware options; the dated AI failure log with a test per entry | Cost model with assumptions, failure log with artifacts and tests | 4 h |

## Projects

### P1 · One model, one device, proven (L1, ~6 hours)

**Real-world inspiration.** The first honest edge deployment is the one where the device's own numbers are written down. MLPerf Tiny exists because the field needed comparable reporting of latency, energy and accuracy together ([Banbury et al., 2021](https://arxiv.org/abs/2106.07597)).

**What to build.** One model running on your device, doing one useful task (keyword spotting, anomaly detection on vibration, person or object presence, gesture recognition), with a full evidence pack.

**Acceptance criteria**
- The model runs on the device from a reproducible build: pinned toolchain, recorded converter version and flags, one command to rebuild.
- Accuracy parity: on a held-out set of at least 300 samples captured with the device's own sensors, the on-device model is within 2 percentage points of the float model on the same set, reported with a confidence interval; if it is not, the gap is explained and localised.
- Preprocessing equivalence between training and device is proven numerically by an automated test, not by inspection.
- Latency is reported as p50, p95 and worst case for the whole sensor-to-decision path, with the method stated.
- Energy per inference is measured (not calculated from a datasheet) and turned into a battery-life estimate with its duty-cycle assumptions written down.
- Flash, static RAM and peak working memory are reported, with the arena or workspace figure named.
- The product metric is event-level (for example per-event precision and recall), not per-frame accuracy, and is justified in one paragraph.

**Stretch goals.** Repeat the whole pack on a second hardware class and compare; add a degraded-sensor test with a defined safe fallback.

**What it proves to an employer.** You can get a model onto real hardware and defend its accuracy, speed, memory and power with measurements — the first thing an edge-AI interviewer asks for.

### P2 · Hardware-in-the-loop CI (L2, ~15 hours)

**Real-world inspiration.** Edge teams break things in ways no unit test sees: a converter upgrade changes numerics, a kernel flag improves the average and ruins the worst case, a driver update halves accelerator throughput. The only reliable guard is real boards in the pipeline.

**What to build.** A continuous-integration system that builds, flashes, tests and measures on real hardware for every change, with gates.

**Acceptance criteria**
- At least two devices are connected to a runner with remote power control; a pull request triggers build, flash, test and report without human intervention.
- A replay suite of at least 50 recorded sensor cases runs through the real device path with golden outputs and per-case tolerances; results are published as an artifact.
- Four regression gates — accuracy, latency (p95), energy per inference and peak memory — block a merge when breached; each is proven by a planted regression and shown not to fire on a benign change.
- Hardware variance is handled explicitly: thresholds account for measured board-to-board and run-to-run variance, and the measurement of that variance is part of the submission.
- Flake rate over 20 consecutive runs is under 5%, with the causes of earlier flakes documented and fixed rather than retried away.
- A bricked board recovers automatically or raises a clear alert; board health is monitored.
- Every run stores the artifacts needed to reproduce it later: model, firmware image, converter version, flags, test data version.

**Stretch goals.** Add a nightly long-run thermal test with its own gate; add a second hardware class to the farm and report which failures only one class catches.

**What it proves to an employer.** You can keep an edge product correct over months of changes — the capability that separates a demonstration from a product.

### P3 · A sensor-to-decision product with field feedback (L3, portfolio-grade, ~30 hours)

**Real-world inspiration (illustrative).** A cold-storage operator wants door-left-open and compressor-fault detection in warehouses without sending audio or video to the cloud — the scenario the [OV09 capstone](../README.md) builds on. This project is the model-and-device half: the fleet security and update half is [OV09B](../OV09B_iot_fleet_security_and_over_the_air_updates/README.md).

**What to build.** A complete edge-AI product on at least two devices: data capture, model, conversion, on-device pipeline, measured budgets, hardware-in-the-loop CI, field telemetry, documentation and a cost model.

**Acceptance criteria**
1. **Specification first.** A written specification with the budget sheet (accuracy, event metric, latency, energy, memory, cost) agreed before the model is built; every later number is reported against it.
2. **Data.** A dataset captured with the product's own sensors in realistic conditions, with labelling rules, class balance stated, and a holdout never used for tuning; privacy rules followed and documented.
3. **Accuracy.** On-device event-level precision and recall meet the specification on the holdout, with confidence intervals; the quantised model is within 2 points of the float model on device-captured data, or the gap is explained and accepted in writing.
4. **Latency and energy.** p95 sensor-to-decision latency within budget; energy per inference and per day measured; a battery-life or power-budget estimate from measurements with stated duty cycles.
5. **Thermal and sustained operation.** A one-hour sustained run shows throughput and temperature; any throttling is characterised and the mitigation is stated.
6. **Robustness.** Three degraded conditions tested (dirty lens or blocked microphone, low light or loud background, sensor disconnect) with defined safe behaviour and a visible device state.
7. **CI.** P2's pipeline covers this product: replay suite, four gates, variance-aware thresholds, artifacts retained.
8. **Field feedback.** Telemetry within a stated byte budget; three label-free degradation signals with thresholds; uncertain-case upload with a size cap, consent note and on-device anonymisation; every device reports its model and firmware version, and version coverage is answerable in under a minute.
9. **Documentation.** A model card with measured parity, latency, energy, limits and failure behaviour; a compatibility matrix; a reproducible rebuild proven from the record.
10. **Economics and honesty.** Cost per device per year for two hardware options; a one-page statement of what the product cannot do, the three largest risks, and what you would fix first with another month.

**Stretch goals.** Add a second model class on the same device (for example an on-device keyword spotter next to the vision model) and report the scheduling effect; run a one-week deployment in a real but harmless setting (your own room, a classmate's workshop) and report what field data revealed that lab data did not.

**What it proves to an employer.** You can take an edge-AI product from a specification to measured, documented, continuously tested hardware — and say honestly where it fails. This is the portfolio piece that edge-AI and embedded-ML teams hire from.

## Feeds into

- [OV09B · IoT Fleet Security and Over-the-Air Updates](../OV09B_iot_fleet_security_and_over_the_air_updates/README.md): P3's devices, model slots and telemetry become the fleet that course provisions, secures and updates.
- The [OV09 capstone](../README.md): P3 is the model-and-device half of the secure, updatable edge-AI fleet.
- [EMB401 Edge AI and TinyML](../../../03_majors/embedded_systems_iot/year_4/EMB401_edge_ai_and_tinyml/README.md) and [MLE404 Efficient Inference](../../../03_majors/machine_learning_engineering/year_4/MLE404_efficient_inference_quantization_distillation/README.md): the parity and energy measurements test those courses' techniques on real hardware.
- [EMB501 Frontier Seminar: Autonomous Systems and Physical AI](../../../03_majors/embedded_systems_iot/year_5/EMB501_frontier_seminar_autonomous_systems_and_physical/README.md): on-device learning, robustness and physical AI start from this evidence base.
- [THS501 Thesis or Capstone I](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md): label-free drift detection on constrained devices and quantisation parity under domain shift are open, publishable questions.

_Last reviewed: 2026-10_
