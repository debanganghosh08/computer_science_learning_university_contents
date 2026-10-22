# OV09A · Deploying Models on Edge Devices

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 7 | 4 (≈ 120 hours) | L3 → L4 | [EMB301](../../../03_majors/embedded_systems_iot/year_3/EMB301_microcontrollers_and_embedded_c/README.md), [MLE305](../../../03_majors/machine_learning_engineering/year_3/MLE305_applied_ml_tabular_vision_and_text/README.md); corequisite [EMB401](../../../03_majors/embedded_systems_iot/year_4/EMB401_edge_ai_and_tinyml/README.md); recommended [MLE404](../../../03_majors/machine_learning_engineering/year_4/MLE404_efficient_inference_quantization_distillation/README.md) | [OV09B](../OV09B_iot_fleet_security_and_over_the_air_updates/README.md), [EMB501](../../../03_majors/embedded_systems_iot/year_5/EMB501_frontier_seminar_autonomous_systems_and_physical/README.md), [THS501](../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) |

Part of the [OV09 Edge AI and Secure IoT overlap](../README.md), which joins the [Embedded Systems and IoT major](../../../03_majors/embedded_systems_iot/README.md) and the [Machine Learning Engineering major](../../../03_majors/machine_learning_engineering/README.md).

**What this course assumes from each side.** From the embedded side: [EMB301](../../../03_majors/embedded_systems_iot/year_3/EMB301_microcontrollers_and_embedded_c/README.md) (you can write and debug embedded C on a microcontroller, read a datasheet and use a logic analyser) and, alongside, [EMB401](../../../03_majors/embedded_systems_iot/year_4/EMB401_edge_ai_and_tinyml/README.md), which fits models into kilobytes on microcontrollers. [EMB305](../../../03_majors/embedded_systems_iot/year_3/EMB305_embedded_linux/README.md) helps for the Linux-class targets in Chapter 8 and [EMB304](../../../03_majors/embedded_systems_iot/year_3/EMB304_iot_protocols_and_cloud_connectivity/README.md) for telemetry in Chapter 11. From the ML side: [MLE305](../../../03_majors/machine_learning_engineering/year_3/MLE305_applied_ml_tabular_vision_and_text/README.md) (you can train and evaluate vision, audio and tabular models) with [MLE304](../../../03_majors/machine_learning_engineering/year_3/MLE304_model_evaluation_fairness_and_robustness/README.md) for evaluation discipline; [MLE404](../../../03_majors/machine_learning_engineering/year_4/MLE404_efficient_inference_quantization_distillation/README.md) is the theory of quantisation, distillation and compilers.

**Where the boundaries are.** EMB401 is microcontroller-first; MLE404 is technique-first and runs on workstations. This course is the **deployment engineering** across the whole edge spectrum — microcontroller, Linux board with an accelerator, and phone — where the model meets a real sensor, a power budget and a thermal limit. Security, device identity, signed updates and fleet operations are [OV09B](../OV09B_iot_fleet_security_and_over_the_air_updates/README.md) next semester; this course stops at a device that is correct, fast enough, within budget, and observable.

## Why this course matters now

A model that reaches 94% on a laptop and 88% on the device it was built for has failed, and the gap is almost never the model's fault: it is a resize that used a different interpolation, an int8 calibration set that did not look like the camera's own images, a microphone window that was 20 ms out, or a board that throttles after four minutes in a warm room. Connected devices reached 18.5 billion in 2024 and are forecast to reach 39 billion by 2030 ([IoT Analytics, Oct 2025](https://iot-analytics.com/number-connected-iot-devices/)), and Internet of Things specialists are among the fastest-growing roles employers expect to 2030 ([WEF 2025](https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf)). The toolchains are mature and free — LiteRT, ExecuTorch, ONNX Runtime, OpenVINO, TensorRT, Core ML — and AI assistants write conversion scripts and preprocessing code quickly. What they cannot do is measure. They cannot tell you that your energy-per-inference figure came from a datasheet rather than a shunt resistor, that your accuracy was measured on clean internet images instead of the device's own sensor, or that your latency number was the first inference after a cold start. This course is about producing numbers you would sign your name to.

## Learning outcomes

By the end you can:

1. **Choose** edge hardware from a written specification: memory, compute, latency, energy, thermal, connectivity, cost and availability, with the rejected options and the reasons recorded.
2. **Convert** a trained model through a named toolchain to a device artifact, **diagnose** unsupported operators and fallbacks, and **verify** numerical agreement step by step.
3. **Compress** a model for a target (quantisation, pruning, distillation) and **prove** on-device accuracy against a parity test set captured with the device's own sensors.
4. **Build** a sensor-to-decision pipeline whose preprocessing on the device matches training exactly, and **test** that equivalence automatically.
5. **Measure** latency percentiles, energy per inference, memory high-water mark and thermal behaviour on real hardware, and **report** the method with the number.
6. **Deploy** on a microcontroller with static memory, real-time constraints and no operating system to hide behind.
7. **Deploy** on a Linux-class board with an accelerator, including runtime and driver versioning, delegate selection and a video pipeline.
8. **Run** a small language, speech or multimodal model on a device, with a measured tokens-per-second and memory figure and an honest cloud-fallback policy.
9. **Build** hardware-in-the-loop CI: real boards flashed from a pipeline, recorded sensor data replayed, and accuracy, latency and energy regression gates.
10. **Monitor** a model in the field within a tiny telemetry budget, and **detect** degradation without labels.
11. **Package** firmware and model versions reproducibly, and **document** an edge model so another engineer can rebuild it.
12. **Verify** AI-written conversion, preprocessing and benchmarking code against measurements rather than plausibility.

## Chapters and lessons

### Chapter 1 · The edge spectrum and choosing hardware (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Four classes of target | Microcontrollers (hundreds of kilobytes of RAM), Linux boards with an NPU or TPU, phones, and edge GPU modules; what each class can and cannot run | Place five illustrative products on the spectrum and justify each |
| 1.2 The budget sheet | Memory (flash and RAM), compute, latency, average and peak power, thermal envelope, connectivity, unit cost, supply availability, lifetime | Write the budget sheet for the course project before touching a model |
| 1.3 Reading the datasheet honestly | Claimed TOPS versus achievable throughput, operator support, memory bandwidth, duty-cycle assumptions behind battery claims | Compare one accelerator's claimed and measured throughput on one model |
| 1.4 Build versus buy | Development kits, modules and reference designs; certification and availability as engineering constraints | Shortlist two boards with a written comparison and a decision record |
| 1.5 The course rig | Your hardware: a microcontroller board with a sensor, optionally a Linux board or phone; a power measurement path; a teardown and safety note | Assemble and photograph the rig; verify you can measure current |

**Check your understanding:** Why is RAM, not compute, usually the binding constraint on a microcontroller? What does "4 TOPS" fail to tell you about your model? Which budget on your sheet will you discover you got wrong, and how would you find out early?

### Chapter 2 · From trained model to device artifact (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Graph export | Exporting from PyTorch or TensorFlow to a portable graph (ONNX, `torch.export`), static versus dynamic shapes, control flow that does not export | Export one model; fix two export failures and document their causes |
| 2.2 The toolchains | [LiteRT](https://ai.google.dev/edge/litert) (formerly TensorFlow Lite), [ExecuTorch](https://pytorch.org/executorch/), [ONNX Runtime](https://onnxruntime.ai/docs/), [OpenVINO](https://docs.openvino.ai/), TensorRT, [Core ML](https://developer.apple.com/documentation/coreml); what each targets | Convert the same model with two toolchains; compare size and operator coverage |
| 2.3 Operators and fallbacks | Unsupported operators, partitioning between accelerator and CPU, the cost of a single fallback in the middle of a graph, replacing an operator in the model instead | Find a fallback in your converted model; remove it by changing the model |
| 2.4 Numerical verification | Layer-by-layer comparison between the original and converted model on the same inputs; tolerances; where differences legitimately appear | Build the verification script; report the largest per-layer deviation |
| 2.5 Memory planning | Tensor arena and workspace sizing, static allocation, peak memory versus model size, in-place operations | Report flash, static RAM and peak working memory for your artifact |

**Check your understanding:** Why can one unsupported operator cost more than the rest of the network? What is the difference between model size and peak memory? When is a conversion difference a bug rather than expected numerics?

### Chapter 3 · Making the model fit (week 3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Integer quantisation | Post-training int8 with a representative dataset, per-tensor versus per-channel scales, symmetric and asymmetric schemes ([Jacob et al., 2018](https://arxiv.org/abs/1712.05877); [Krishnamoorthi, 2018](https://arxiv.org/abs/1806.08342)) | Quantise with two different representative sets; report the accuracy difference |
| 3.2 When post-training is not enough | Quantisation-aware training, sensitive layers kept at higher precision, mixed precision, int4 and its limits | Recover accuracy on a model that lost more than 2 points to post-training quantisation |
| 3.3 Pruning and architecture choice | Structured versus unstructured sparsity and what hardware actually accelerates; picking an efficient architecture instead of shrinking a large one | Compare a pruned large model with a smaller architecture at equal size |
| 3.4 Distillation | Training a small student from a larger teacher ([Hinton et al., 2015](https://arxiv.org/abs/1503.02531)); when it beats quantisation alone | Distil one model; report accuracy, size and latency against the quantised teacher |
| 3.5 The size/accuracy/energy frontier | Plotting the frontier for your task and choosing a point against the budget sheet | Publish the frontier plot and mark your chosen point with the reason |

**Check your understanding:** Why does the representative dataset matter more than the quantisation algorithm? When is unstructured pruning useless in practice? Which point on your frontier would you choose if battery life doubled in importance?

### Chapter 4 · Accuracy parity on the device (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 The parity test set | Capturing a held-out set with the device's own sensors in the real environment; labelling it; why internet data flatters you | Capture and label at least 300 samples with your own device |
| 4.2 Measuring parity | Float-on-workstation versus int8-on-device on the same set, per-class deltas, confidence intervals, sample size needed to detect a 2-point drop | Report parity with intervals; name the classes that lost the most |
| 4.3 The domain gap | Lighting, lens, microphone response, mounting angle, background noise; distinguishing a conversion problem from a data problem | Diagnose one failure as conversion or domain and prove which |
| 4.4 Calibration and thresholds | Confidence calibration after quantisation, choosing an operating threshold from the device's own curve, precision/recall at the product's cost ratio | Set the threshold from the device data and justify it in product terms |
| 4.5 Robustness checks | Degraded sensors, partial occlusion, temperature effects on sensors, failure behaviour that is safe | Test three degraded conditions and define the safe fallback behaviour |

**Check your understanding:** Why must the parity set come from the device and not from the training data distribution? How many samples do you need to claim a 2-point difference is real? What should your product do when confidence is low on every frame for a minute?

### Chapter 5 · Sensors to decision (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 Preprocessing parity | The most common edge bug: resize interpolation, colour conversion, normalisation constants, windowing, FFT scaling differing between training and device | Build an automated equivalence test between training and device preprocessing |
| 5.2 Sampling and buffering | Sample rates, ring buffers, frame dropping policy, timestamping, jitter, synchronising two sensors | Implement a ring buffer with a measured worst-case jitter |
| 5.3 Signal features on constrained hardware | Windowing, spectrograms and MFCC-style features for audio and vibration; fixed-point implementations; cost in cycles | Implement a feature front end on the device; compare its output with the Python version |
| 5.4 Vision pipelines | Camera ISP effects, auto-exposure, rolling shutter, cropping strategy, resolution choice as a latency lever | Measure accuracy and latency at three input resolutions |
| 5.5 Decision logic | Temporal smoothing, hysteresis, debouncing, event definition; why single-frame accuracy is the wrong product metric | Define the event metric for your product and measure it end to end |

**Check your understanding:** Why does an interpolation mismatch show up as a mysterious accuracy drop? What is the right metric for a door-left-open detector: per-frame accuracy or per-event precision? Which preprocessing step costs the most cycles in your pipeline?

### Chapter 6 · Latency, power and heat, measured (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Latency properly | Cold versus warm inference, percentiles not averages, timer resolution, measuring from sensor event to decision rather than model call | Report p50, p95 and worst case for the whole pipeline |
| 6.2 Energy | Measuring current with a shunt and a power monitor, energy per inference, sleep current, duty cycling, why datasheet figures are not measurements | Measure energy per inference and build a battery-life estimate from it |
| 6.3 Thermal behaviour | Sustained versus burst throughput, dynamic frequency scaling, throttling onset, enclosure effects | Run a 30-minute sustained test; plot throughput and temperature |
| 6.4 Memory and stack | Peak RAM, stack high-water mark, fragmentation, flash wear from logging | Report high-water marks and prove no allocation failure under load |
| 6.5 The measurement report | Stating hardware, build flags, runtime versions, input distribution and method with every number; reproducibility by a classmate | Publish the report; a classmate reproduces one number within 10% |

**Check your understanding:** Why does an average latency figure hide the bug that matters? How can a device meet its latency budget for four minutes and fail at five? What must a measurement report contain for someone else to reproduce it?

### Chapter 7 · Microcontroller deployment (week 7)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 The runtime | LiteRT for microcontrollers and similar interpreters ([David et al., 2021](https://arxiv.org/abs/2010.08678)), operator resolvers, tensor arena sizing, no dynamic allocation | Deploy your model with a minimal operator set; report the arena size you need |
| 7.2 Optimised kernels | CMSIS-NN and vendor kernel libraries, SIMD and DSP instructions, aligning tensors, compiler flags that matter | Measure the speed-up from optimised kernels and name what produced it |
| 7.3 Real-time constraints | Interrupt-driven sampling, inference inside a scheduler, watchdogs, worst-case execution time, what to drop under overload | Prove your system never misses a sample deadline under load |
| 7.4 Model and architecture limits | What fits in 256 KB of RAM, memory-efficient architectures and patch-based execution ([MCUNet, Lin et al., 2020](https://arxiv.org/abs/2007.10319)) | Fit a model into a stated RAM budget and record what you gave up |
| 7.5 Benchmarks for the class | MLPerf Tiny as a reference for honest reporting ([Banbury et al., 2021](https://arxiv.org/abs/2106.07597)) | Report your model in MLPerf-Tiny-style terms (latency, energy, accuracy) |

**Check your understanding:** Why is the tensor arena the number that decides whether your model ships? What does a watchdog protect against in an inference loop? Which would you rather have on an MCU: twice the compute or twice the RAM, and why?

### Chapter 8 · Linux-class devices and accelerators (week 8)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Accelerator landscape | NPUs and TPUs on single-board computers, integrated GPUs, edge GPU modules; delegate and execution-provider selection | Benchmark one model on CPU and on the accelerator; report the speed-up and the cost |
| 8.2 The version minefield | Driver, runtime, converter and model format versions that must agree; pinning them; reproducible device images | Pin a working stack and document every version; break one deliberately to see the error |
| 8.3 Video and audio pipelines | Zero-copy buffers, hardware decode, pipeline frameworks, keeping the accelerator fed, backpressure | Build a pipeline that holds a stated frames-per-second without growing latency |
| 8.4 Multi-model scheduling | Two models on one accelerator, priorities, memory limits, model switching cost | Run two models concurrently; report the latency effect on each |
| 8.5 Packaging for devices | Containers or system images on a device, read-only root filesystems, model files as versioned artifacts, start-up time | Package your application; measure cold start to first inference |

**Check your understanding:** Why is version pinning a correctness issue and not just a convenience? What breaks first when an accelerator is starved by the input pipeline? When is a container the wrong packaging for a device?

### Chapter 9 · Language, speech and multimodal models on device (week 9)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 What fits | Small models in the 0.5–4 billion parameter range quantised to 4 or 8 bits; weights versus KV-cache memory; what a phone or a 8 GB board can hold | Compute the memory budget for one model and context length, then verify on device |
| 9.2 Runtimes | [llama.cpp](https://github.com/ggml-org/llama.cpp), ExecuTorch and LiteRT for generative models, Core ML and vendor NPU paths | Run one model with two runtimes; report tokens per second and memory |
| 9.3 The user-facing numbers | Time to first token and inter-token latency on a device, thermal sustainability of a long generation, battery cost per request | Measure a 10-minute session; report latency drift and battery used |
| 9.4 Speech and vision on device | On-device speech recognition ([Whisper, Radford et al., 2022](https://arxiv.org/abs/2212.04356)) and small vision-language models; wake words and streaming | Deploy a speech task on device; measure word error rate against the cloud version |
| 9.5 On-device or cloud | The honest decision: privacy, offline capability, cost and latency against quality; a fallback policy the user can understand | Write the decision record and implement the fallback with a visible indicator |

**Check your understanding:** Why does context length cost memory even when the model is small? What makes a long generation on a phone a thermal problem? When is "on device for privacy" the wrong engineering answer?

### Chapter 10 · Hardware-in-the-loop CI (weeks 10–11)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Why simulation is not enough | What only real hardware reveals: timing, numerics, thermal, driver behaviour, sensor quirks | List five failures your simulator cannot catch, from your own experience this term |
| 10.2 A small device farm | Two to five boards connected to a runner, power switching, flashing from CI, serial capture, recovery from a bricked board | Build the farm; flash and test automatically from a pull request |
| 10.3 Recorded data replay | Capturing sensor recordings as test fixtures, feeding them through the real device path, golden outputs with tolerances | Replay 50 recordings on device in CI with pass/fail per case |
| 10.4 Regression gates | Accuracy, latency, energy and memory thresholds; blocking a merge on regression; variance from hardware and how to handle it | Add the gates; prove they block a planted regression and tolerate normal variance |
| 10.5 Flakiness and hygiene | Distinguishing a flaky board from a real failure, retries that do not hide bugs, board health monitoring, artifact and version tracking | Run the suite 20 times; report flake rate and what you fixed |

**Check your understanding:** Why is an energy regression gate as important as an accuracy gate? How do you tell a flaky board from an intermittent firmware bug? What artifacts must CI keep so a field failure can be reproduced in six months?

### Chapter 11 · Monitoring a model in the field (week 12)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 The telemetry budget | Bytes per device per day on a constrained link; choosing what to send; aggregation on device | Design telemetry that fits a stated daily byte budget |
| 11.2 Signals without labels | Confidence histograms, class-distribution shift, input statistics, event rates, rejection rate, latency and temperature | Implement three signals; show one detecting a simulated degradation |
| 11.3 Selective data return | Uploading only hard or uncertain cases, consent and privacy, on-device anonymisation, what must never leave the device | Implement uncertain-case upload with a privacy note and a size cap |
| 11.4 Model version accountability | Every device reporting its model and firmware version; answering "which devices run model v3?" (fleet mechanics in [OV09B](../OV09B_iot_fleet_security_and_over_the_air_updates/README.md)) | Report version coverage for your rig in under one minute |
| 11.5 Closing the loop | Field data into retraining, the labelling bottleneck, when to retrain and when to fix the pipeline instead | Write the retraining trigger policy with thresholds and owners |

**Check your understanding:** How would you detect that a camera lens got dirty, using telemetry alone? Why is "upload everything and decide later" both a privacy and a cost failure? What evidence would justify a retrain rather than a preprocessing fix?

### Chapter 12 · Packaging, lifecycle and AI in the work (weeks 13–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 12.1 Reproducible builds | Pinned toolchains, containerised conversion, recorded converter versions and flags, rebuilding a two-year-old artifact | Rebuild last month's artifact from its record; compare hashes and outputs |
| 12.2 Versioning firmware and models | Independent or coupled versions, compatibility matrices, model slots on device (update mechanics in OV09B) | Publish the compatibility matrix for your product |
| 12.3 Documenting an edge model | A model card for a device model: data, parity results on device, latency and energy, limits, failure behaviour ([Mitchell et al., 2019](https://arxiv.org/abs/1810.03993)) | Publish the model card with your measured numbers |
| 12.4 Unit economics | Bill of materials, accelerator cost, energy cost, cloud-fallback cost per device per year | Compute cost per device per year for two hardware options |
| 12.5 AI assistance and its failures | Where assistants help (conversion scripts, kernel flags, preprocessing code, log reading) and how they fail here | Publish your dated failure log with a test per entry |

**Check your understanding:** Why must a conversion be reproducible years later? What belongs in an edge model card that a cloud model card would not need? Which AI-suggested optimisation did you reject this term, and how did you know?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Budget sheet, hardware decision and rig | Budget sheet, decision record, current-measurement proof |
| 2 | 2 | Lab 2 · Conversion and numerical verification | Per-layer deviation report, memory figures |
| 3 | 3 | Lab 3 · Quantisation, distillation and the frontier | Frontier plot with the chosen point |
| 4 | 4 | Lab 4 · Parity test set and parity report | **P1 due** (model on device with parity) |
| 5 | 5 | Lab 5 · Preprocessing equivalence and pipeline | Automated equivalence test |
| 6 | 6 | Lab 6 · Latency, energy and thermal measurement | Measurement report reproduced by a classmate |
| 7 | 7 | Lab 7 · Microcontroller deployment | Arena size, deadline proof, MLPerf-Tiny-style report |
| 8 | 8 | Lab 8 · Accelerator, versions and pipeline | Mid-term (AI off): conversion and measurement debugging |
| 9 | 9 | Lab 9 · Small language or speech model on device | Tokens/s, memory, battery and fallback policy |
| 10 | 10 | Lab 10 · Device farm and automated flashing | — |
| 11 | 10 | Lab 11 · Replay suite and regression gates | **P2 due** (hardware-in-the-loop CI) |
| 12 | 11 | Lab 12 · Field telemetry and drift signals | Telemetry within the byte budget |
| 13 | 12 | Lab 13 · Reproducible rebuild and model card | Model card with measured numbers |
| 14 | 12 | Lab 14 · Cost model and failure log | **P3 due** |
| 15 | Review | Live bring-up exercise and oral defence of P3 | Final exam |

## Working with AI in this course

- **Use AI for:** conversion and export scripts, preprocessing code in two languages (and the test that proves they agree), interpreting cryptic converter and driver errors, drafting benchmark harnesses, reading datasheets faster, and generating boilerplate for the device farm.
- **Do without AI (drills):** diagnosing an accuracy drop between workstation and device; sizing the tensor arena; reading a current trace to find a wake-up that should not happen; the mid-term and the final bring-up exercise are AI-off.
- **Verify AI output by:** measuring instead of trusting — every latency, energy and accuracy claim is re-measured on hardware; comparing generated preprocessing against the training code numerically, not by reading it; checking operator and flag names against the toolchain's own documentation and version; running any suggested optimisation through the regression gates.
- **Where AI still fails here:** keep a dated log with artifacts. Expect invented converter flags and API names, normalisation constants quietly changed, confident energy figures taken from datasheets instead of measurements, advice that ignores RAM limits entirely, and "optimisations" that improve average latency while making the worst case miss a deadline.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (14, each with measured numbers and the method) | 25% |
| Projects P1–P3 | 35% |
| Mid-term (AI off): conversion and measurement debugging on real hardware | 10% |
| Final: live device bring-up (AI off) + oral defence of P3 | 30% |

**Mastery gate.** You pass when you can, with AI tools off: (1) take an unseen trained model and a target board and get it running correctly on the device within three hours, with per-layer verification; (2) produce an accuracy-parity report on device-captured data with intervals, and explain any drop as conversion, quantisation or domain; (3) measure energy per inference with a shunt and derive a battery-life estimate whose method a classmate can reproduce within 10%; (4) diagnose a planted preprocessing mismatch from the symptoms alone.

## Industry reality

The work is visible in public toolchains and benchmarks. LiteRT, ExecuTorch, ONNX Runtime, OpenVINO, TensorRT and Core ML are all documented and free to learn; MLPerf Tiny ([Banbury et al., 2021](https://arxiv.org/abs/2106.07597)) sets the reporting standard for microcontroller-class results, including energy; TinyML research such as MCUNet ([Lin et al., 2020](https://arxiv.org/abs/2007.10319)) shows what the memory constraint really dictates. The market is physical and growing: 18.5 billion connected devices in 2024, forecast 39 billion by 2030 ([IoT Analytics](https://iot-analytics.com/number-connected-iot-devices/)). Titles: Edge AI Engineer, Embedded ML Engineer, On-Device ML Engineer, Model Optimisation Engineer. Teams hire on evidence: a parity report, an energy measurement with the rig photographed, and a CI pipeline that tests on real boards. In India, the volume cases are cameras for traffic and retail, smart meters, agricultural and industrial sensing, and on-device speech for low-bandwidth users — all of which fail in exactly the ways this course measures.

**Interview questions from this course**

1. *Your model is 94% on your laptop and 88% on the device. Find out why.* Strong answer: verify the converted graph numerically layer by layer, compare preprocessing numerically between training and device, check the quantisation calibration set against real sensor data, then separate conversion loss from domain gap by evaluating the float model on device-captured data.
2. *How would you measure energy per inference?* Strong answer: a shunt or power monitor on the supply rail, baseline sleep current, many inferences for a stable average, duty-cycle model, stated firmware build and clock settings, and a battery estimate from the measurement rather than the datasheet.
3. *Your board meets latency for four minutes and then misses it. Explain.* Strong answer: thermal throttling and frequency scaling; proposes a sustained test with temperature logging, then mitigations: duty cycling, lower resolution, enclosure and heat-sinking, a smaller model, or accepting a lower sustained rate.
4. *You have 256 KB of RAM. Walk me through fitting a vision model.* Strong answer: budget arena against buffers, choose a memory-efficient architecture rather than shrinking a large one, reduce input resolution, int8 quantisation with per-channel scales, patch-based execution if needed, and measure the parity cost of each decision.
5. *How do you know a field device's model is still working?* Strong answer: label-free signals (confidence distribution, class mix, event rate, input statistics), version reporting from every device, uncertain-case upload under consent and a byte budget, thresholds that trigger investigation, and a policy separating retraining from pipeline fixes.

## Resources (free first)

- **Toolchains:** LiteRT (Google AI Edge) — https://ai.google.dev/edge/litert ; ExecuTorch — https://pytorch.org/executorch/ ; ONNX Runtime — https://onnxruntime.ai/docs/ ; OpenVINO — https://docs.openvino.ai/ ; Core ML — https://developer.apple.com/documentation/coreml ; NVIDIA TensorRT documentation — https://docs.nvidia.com/deeplearning/tensorrt/ ; llama.cpp — https://github.com/ggml-org/llama.cpp
- **Kernels and embedded ML:** CMSIS-NN — https://github.com/ARM-software/CMSIS-NN ; David et al., "TensorFlow Lite Micro: Embedded Machine Learning on TinyML Systems" (MLSys 2021) — https://arxiv.org/abs/2010.08678 ; Lin et al., "MCUNet: Tiny Deep Learning on IoT Devices" (NeurIPS 2020) — https://arxiv.org/abs/2007.10319 ; Banbury et al., "MLPerf Tiny Benchmark" (2021) — https://arxiv.org/abs/2106.07597
- **Compression:** Jacob et al., "Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference" (CVPR 2018) — https://arxiv.org/abs/1712.05877 ; Krishnamoorthi, "Quantizing deep convolutional networks for efficient inference: A whitepaper" (2018) — https://arxiv.org/abs/1806.08342 ; Hinton, Vinyals and Dean, "Distilling the Knowledge in a Neural Network" (2015) — https://arxiv.org/abs/1503.02531
- **On-device speech and generative models:** Radford et al., "Robust Speech Recognition via Large-Scale Weak Supervision" (Whisper, 2022) — https://arxiv.org/abs/2212.04356
- **Books:** Pete Warden and Daniel Situnayake, *TinyML* (O'Reilly, 2019); Daniel Situnayake and Jenny Plunkett, *AI at the Edge* (O'Reilly, 2023)
- **Platforms and tutorials:** Edge Impulse documentation — https://docs.edgeimpulse.com/ ; Raspberry Pi documentation — https://www.raspberrypi.com/documentation/ ; ESP-IDF programming guide — https://docs.espressif.com/projects/esp-idf/en/latest/
- **Documentation practice:** Mitchell et al., "Model Cards for Model Reporting" (2019) — https://arxiv.org/abs/1810.03993
- **Hardware (kept deliberately cheap):** an ESP32-S3 board with a microphone or camera, or a Raspberry Pi Pico 2, covers every microcontroller lab; a USB current meter or a shunt with a multimeter is enough for energy work; a phone you already own covers Chapter 9. Linux-class and accelerator labs can be done on a shared board or borrowed lab hardware, and the chapter says what to measure if you have none.

## Sources

All checked October 2026.

- IoT Analytics, "Number of connected IoT devices" (28 Oct 2025) — https://iot-analytics.com/number-connected-iot-devices/
- World Economic Forum, *Future of Jobs Report 2025* — https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf
- R. David et al., "TensorFlow Lite Micro: Embedded Machine Learning on TinyML Systems", MLSys 2021 — https://arxiv.org/abs/2010.08678
- J. Lin et al., "MCUNet: Tiny Deep Learning on IoT Devices", NeurIPS 2020 — https://arxiv.org/abs/2007.10319
- C. Banbury et al., "MLPerf Tiny Benchmark" (2021) — https://arxiv.org/abs/2106.07597
- B. Jacob et al., "Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference", CVPR 2018 — https://arxiv.org/abs/1712.05877
- R. Krishnamoorthi, "Quantizing deep convolutional networks for efficient inference: A whitepaper" (2018) — https://arxiv.org/abs/1806.08342
- G. Hinton, O. Vinyals and J. Dean, "Distilling the Knowledge in a Neural Network" (2015) — https://arxiv.org/abs/1503.02531
- A. Radford et al., "Robust Speech Recognition via Large-Scale Weak Supervision" (2022) — https://arxiv.org/abs/2212.04356
- M. Mitchell et al., "Model Cards for Model Reporting" (2019) — https://arxiv.org/abs/1810.03993
- Google AI Edge, LiteRT documentation — https://ai.google.dev/edge/litert ; PyTorch, ExecuTorch documentation — https://pytorch.org/executorch/ ; ONNX Runtime documentation — https://onnxruntime.ai/docs/ ; OpenVINO documentation — https://docs.openvino.ai/
- P. Warden and D. Situnayake, *TinyML* (O'Reilly, 2019); D. Situnayake and J. Plunkett, *AI at the Edge* (O'Reilly, 2023) — books cited by title, author and year

_Last reviewed: 2026-10_
