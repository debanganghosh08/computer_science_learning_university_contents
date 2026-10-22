# EMB · Embedded Systems and IoT: interview question bank

| Role and market | Levels | Practise with | Score with |
|---|---|---|---|
| [EMB role page](../../01_market_map/roles/EMB_embedded_systems_iot.md) · [Embedded Systems and IoT major](../../../03_majors/embedded_systems_iot/README.md) | NG → Mid → Sr | [Mock kit 4.1](../how_to_run_a_mock_with_any_llm.md#41-coding-ai-off-45-minutes) · [Mock kit 4.3](../how_to_run_a_mock_with_any_llm.md#43-system-design-60-minutes) · [Mock kit 4.2](../how_to_run_a_mock_with_any_llm.md#42-ai-assisted-coding-60-minutes) (review variant) | [Rubrics](../rubrics.md), especially sections 2, 3, 6 and 7 |

Embedded interviews test whether you can be trusted with code that runs where nobody can reach it. They are unusually concrete: write a ring buffer by hand, say what `volatile` changes, explain why an interrupt service routine must not block, read a schematic fragment, and plan how you would *measure* a bug rather than guess at it. Loops vary more by company than in most fields — a semiconductor vendor, an automotive supplier, a consumer-device startup and an industrial IoT firm each ask a different half of this bank — but the shared skill is the same: hypothesis, measurement, evidence.

## 1. The typical loop

| Round | Duration | What it tests | AI policy you may meet | Mock brief |
|---|---|---|---|---|
| Phone or online screen | 45–60 min | C fundamentals, bit manipulation, pointers, RTOS vocabulary | AI-off, often on paper or in a plain editor | Kit 4.1 |
| C and data-structure round | 45–60 min | Write `memcpy`, a ring buffer, a fixed-point filter, a CRC, a state machine, by hand | AI-off | Kit 4.1 |
| Embedded and real-time concepts | 45–60 min | Interrupts, DMA, scheduling, priority inversion, stack sizing, watchdogs, power modes | AI-off | Kit 4.1 with a concepts QUESTION |
| Debugging scenario | 45 min | "It resets in the field once a week": a structured measurement plan | AI-off | Kit 4.9 framing, device context |
| Electronics and interfacing | 30–45 min | Schematic reading, pull-ups, logic levels, bus behaviour, instrument choice | AI-off | Kit 4.1 with a hardware QUESTION |
| Device or fleet system design | 60 min | A smart meter, a wearable, an OTA system: power, connectivity, storage, security, failure modes | AI-off | Kit 4.3 |
| Take-home or lab exercise | Hours | A small board task, sometimes with a logic analyser or a simulator; increasingly AI-allowed | Read the rules; expect to defend every line | Kit 4.2 |
| Project deep dive and behavioural | 45 min | The hardest bug you found; working with hardware, test and manufacturing teams | AI-off | Kit 4.11, 4.12 |

**Level differences.** NG: C, bit manipulation, one peripheral you can explain end to end, and a debugging method. Mid: RTOS design, power budgets, connectivity, and the lab round decide the level. Sr: fleet architecture, secure boot and update design, hardware-software partitioning, field-failure leadership, and certification evidence where the domain demands it.

**No certification is widely required** for embedded roles; employers judge a board you brought up, a trace you can explain and a repository they can read ([major, section 7](../../../03_majors/embedded_systems_iot/README.md#7-certifications-optional-never-required)). Functional-safety training matters once you work on safety projects.

## 2. How to use this bank

Answer aloud with a timer, then open the guide. Write the code questions by hand, on paper, with no autocomplete: that is how they are asked. For debugging questions, name the instrument and the measurement, not just the suspicion. Simulators cover most practice ([Wokwi](https://docs.wokwi.com/), [Renode](https://antmicro.com/platforms/renode/), QEMU), but power, analogue behaviour and radio need real hardware — the major's section 9 lists a budget kit. Tags show the lowest level at which a question is common.

## 3. Questions

### C for devices

**Q1 · NG · `volatile`, `const` and `static`: where is each required in firmware, and what breaks without it?**

<details><summary>Answer guide</summary>

- **Testing:** the definitive screening question for embedded C.
- **Strong answer:** `volatile` tells the compiler the object can change outside the current flow of control, so it must not cache the value in a register or reorder accesses: required for memory-mapped registers, for variables shared between an ISR and the main loop, and for variables written by DMA. Without it a wait loop on a status flag can be optimised into an infinite loop at `-O2` that worked at `-O0`. `const volatile` suits a read-only status register. `static` at file scope gives internal linkage (module privacy in C); on a local variable it gives static storage duration, a hidden shared state and a reentrancy bug waiting to happen. `const` documents intent, allows placement in flash, and catches accidental writes. State the limit: `volatile` is not atomicity and not a memory barrier between cores, so multi-byte shared data still needs a critical section, an atomic type or a lock-free structure.
- **Common mistakes:** claiming `volatile` makes access atomic or thread-safe; adding it everywhere.
- **Follow-ups:** an ISR writes a 32-bit counter on an 8-bit core and the main loop reads it. What do you do?
</details>

**Q2 · NG · Write a single-producer, single-consumer ring buffer for an ISR-to-task hand-off. What are the traps?**

<details><summary>Answer guide</summary>

- **Testing:** the most common hand-written code question in this field.
- **Strong answer:** a fixed-size array with head and tail indices, the producer writing only head and the consumer only tail, so no lock is needed if each index is written atomically on this architecture and ordering is enforced. Decide the full/empty distinction explicitly: keep one slot free, or carry a count or wrap flag. Traps to name: indices marked `volatile` but not atomic on a narrow core; needing a compiler or memory barrier so the data write is visible before the index update; a power-of-two size so modulo becomes a mask; the overflow policy (drop newest, drop oldest, or raise an error — decide and document it, because silent loss costs days later); two producers, which breaks the assumption; and sizing from the worst-case burst and the consumer's worst-case latency rather than a guess. An RTOS queue already does this with blocking semantics and an ISR-safe variant; the hand-rolled version earns its place only in the interrupt path or without an RTOS.
- **Common mistakes:** `head == tail` meaning both full and empty; no barrier; one `count` variable written by both sides.
- **Follow-ups:** the consumer is starved for 50 ms. How big must the buffer be?
</details>

**Q3 · NG · A 9-byte sensor frame arrives over UART from a big-endian device. Why is casting the buffer to a struct a bad idea?**

<details><summary>Answer guide</summary>

- **Testing:** alignment, padding and endianness — bugs that appear only on some hardware.
- **Strong answer:** three independent problems. Padding: the compiler inserts bytes for alignment, so `sizeof(struct)` is not the wire size and field offsets do not match the frame. Alignment: the buffer may not be aligned for the struct's widest member, and unaligned access faults on some Arm configurations and is slow on others. Endianness: multi-byte wire fields are big-endian while the core is usually little-endian. Packing attributes fix padding but invite unaligned access and are not portable. The reliable answer is explicit serialisation — read bytes and assemble values (`value = (uint16_t)buf[4] << 8 | buf[5]`) with fixed-width types from `<stdint.h>`, named offset constants, and a unit test over a captured frame. Validate at the same time: length, sync byte, CRC and per-field range checks, because a sensor returning garbage is normal and a parser that trusts it is not.
- **Common mistakes:** `memcpy` into a packed struct and calling it portable; skipping the CRC.
- **Follow-ups:** the same firmware must run on a big-endian core. What changes?
</details>

**Q4 · NG · Why do many firmware projects forbid dynamic allocation, and what do they do instead?**

<details><summary>Answer guide</summary>

- **Testing:** memory discipline.
- **Strong answer:** heap use in long-running firmware brings fragmentation (an allocation fails after weeks although total free memory suffices), non-deterministic timing, allocation failures in paths with no sensible recovery, and a footprint you cannot bound at build time — unacceptable when the device must run for years without a reboot and cannot be inspected. Instead: static allocation at compile time; fixed-size pools for same-size objects, which cannot fragment; stack allocation with known bounds; arena allocation reset per cycle where the pattern allows. If the heap is used, confine it to initialisation, and prove the bound: static analysis of worst-case footprint, linker map review, and a build that fails if RAM use grows past budget. Coding guidelines and safety standards (MISRA C:2012, ISO 26262) push the same way.
- **Common mistakes:** "we have 512 KB so it is fine"; using the heap in an ISR.
- **Follow-ups:** a third-party library you must use allocates internally. What do you do?
</details>

**Q5 · Mid · Name three kinds of undefined behaviour that actually bite on microcontrollers, and what you do about them.**

<details><summary>Answer guide</summary>

- **Testing:** depth beyond syntax; strong candidates have been burned by these.
- **Strong answer:** signed integer overflow, which the compiler may assume cannot happen and so optimise a bounds check away — use unsigned types for wrapping counters and check before the operation. Strict aliasing: reading memory through an incompatible pointer type (casting a byte buffer to a `float *`) can be miscompiled at higher optimisation levels, so use `memcpy` or a union. Unaligned access through a cast, as in Q3. Others worth naming: uninitialised variables, shifting by more than the width, reading past an array end, relying on evaluation order. What you do: fixed-width types, `-Wall -Wextra -Werror` plus sanitiser or static-analysis runs in CI, a coding standard such as MISRA C:2012 where the domain requires it, and — crucially — testing the release build, because bugs that hide at `-O0` appear at `-Os`. Keep host-side unit tests for pure logic and hardware-in-the-loop tests for anything timing-dependent.
- **Common mistakes:** believing the compiler will "do the obvious thing"; only ever testing debug builds.
- **Follow-ups:** the bug disappears when you add a print statement. What does that tell you?
</details>

### Registers and peripherals

**Q6 · NG · Set bit 5, clear bits 2–3 and leave the rest of a control register untouched. Then say what goes wrong if an ISR touches the same register.**

<details><summary>Answer guide</summary>

- **Testing:** register manipulation and the read-modify-write hazard.
- **Strong answer:** `REG = (REG & ~(3u << 2)) | (1u << 5);` with unsigned literals, named masks rather than magic numbers, and the register declared `volatile uint32_t *`. The hazard: that sequence is read, modify, write, so an interrupt landing between read and write loses whichever change the other context made. Fixes in order of preference: the hardware's atomic facility if it exists (separate set and clear registers, bit-banding, an atomic read-modify-write instruction); otherwise mask the specific interrupt or use a short critical section; or arrange that only one context ever touches that register, which is cleanest. Also mention write-only and write-1-to-clear registers, where reading back does not work and read-modify-write actively corrupts state, and registers that must be written in order or with a key sequence.
- **Common mistakes:** `REG = (1 << 5);`, which clears every other bit; a critical section around a long operation.
- **Follow-ups:** the datasheet says a bit is "write 1 to clear". How does that change your code?
</details>

**Q7 · Mid · You have an unfamiliar I2C sensor and its reference manual. What is your order of work to get a reading?**

<details><summary>Answer guide</summary>

- **Testing:** bring-up method, which is the job on a new board.
- **Strong answer:** read before typing: the electrical section (supply, logic levels, pull-up values, maximum bus speed), the address and its address-select pins (the usual first mistake), the register map, the start-up sequence and its timings, the data format and scaling, and the errata. Then bring it up in layers, confirming each with an instrument rather than a print: power and clock present; a bus scan or a read of the device-ID register, which proves addressing and wiring; a logic-analyser trace of that transaction compared with the manual's timing diagram; configuration writes read back; one raw sample; then conversion to engineering units checked against a reference (ice water, a known weight, a known distance). Only then wrap it in a driver with return codes, timeouts, a bus mutex and a self-test. The trap: a plausible-looking value is not a verified reading, and EmbedBench shows generated code is weakest exactly here, on vendor SDKs and circuit-plus-code tasks ([arXiv 2506.11003](https://arxiv.org/abs/2506.11003)).
- **Common mistakes:** writing the whole driver before the first successful register read; trusting the first number that appears.
- **Follow-ups:** the device-ID read returns 0xFF. What are your first three measurements?
</details>

### Interrupts, DMA and timing

**Q8 · NG · What must never happen inside an interrupt service routine, and why?**

<details><summary>Answer guide</summary>

- **Testing:** interrupt discipline.
- **Strong answer:** no blocking or waiting (no mutex take, no delay, no busy-wait on another peripheral), because the ISR runs with equal or lower priority interrupts masked and holds up everything behind it; no long work; no floating point on cores without saved FPU context; no dynamic allocation; no printing over a slow link; no non-reentrant library calls. Use only the ISR-safe RTOS variants, and defer the real work: the ISR touches the peripheral, pushes to a queue or sets a flag, and wakes a task. Say why in numbers: a 300 µs ISR on a system that must respond to another source within 100 µs is a design fault even if the code is correct. Related rules: clear the interrupt flag and know whether the hardware needs a read-back to avoid spurious re-entry, keep shared-data access atomic, and give every interrupt a priority you chose deliberately.
- **Common mistakes:** `printf` in an ISR; taking a mutex "briefly".
- **Follow-ups:** two interrupts share a buffer. How do you make that safe?
</details>

**Q9 · Mid · Interrupt latency and jitter: define them, and measure them on real hardware.**

<details><summary>Answer guide</summary>

- **Testing:** real-time reasoning with instruments, which separates mid from new grad.
- **Strong answer:** latency is the time from the hardware event to the first instruction of your handler (vector fetch, context save, any masking in progress); jitter is the variation across events. Measure rather than calculate: toggle a GPIO as the first and last statements of the handler and compare against the triggering edge on an oscilloscope or logic analyser over thousands of events, recording minimum, maximum and distribution — the maximum matters, and you must run the system under worst-case load to see it. Contributors: critical sections and interrupt masking elsewhere (the usual culprit), higher-priority ISRs, flash wait states and whether the handler runs from flash or RAM, cache and prefetch behaviour, FPU context stacking, and the RTOS's own masked regions. Then design against it: keep masked regions short and bounded, raise priority for the deadline-critical source, move the handler to RAM, or use a hardware path (timer-triggered DMA) that removes the CPU entirely.
- **Common mistakes:** quoting a datasheet cycle count as real latency; timestamping inside the handler.
- **Follow-ups:** the worst case happens once an hour. How do you catch it?
</details>

**Q10 · Mid · A DMA transfer delivers correct data on a Cortex-M0 and corrupt data on a Cortex-M7. Explain.**

<details><summary>Answer guide</summary>

- **Testing:** memory, cache and buffer ownership — a bug that appears only on bigger parts.
- **Strong answer:** the M7 has caches and a more complex bus matrix. Two classic faults: the CPU wrote the buffer and the data still sits in the write-back cache when DMA reads main memory, so DMA sends stale bytes; or DMA wrote memory and the CPU reads a cached copy. Fixes: place DMA buffers in a non-cached region (MPU-configured), or clean the cache before a DMA read and invalidate after a DMA write, with buffers and lengths aligned to cache-line size so neighbouring data is not collateral damage. Third fault: the buffer sits in a memory the DMA controller cannot reach (some tightly coupled memories are not on its bus). Fourth: ownership — nobody wrote down who may touch the buffer while a transfer is in flight. Make ownership explicit in the driver with a state machine and a completion callback, and keep the invalidate-after-receive step in the driver, not in application code where it will be forgotten.
- **Common mistakes:** adding `volatile`, which does nothing for cache coherency; disabling the cache and losing the performance you bought the part for.
- **Follow-ups:** only the first 32 bytes are correct. What does that hint at?
</details>

### Real-time systems

**Q11 · NG · Mutex, binary semaphore, counting semaphore, queue and event group: when do you use each?**

<details><summary>Answer guide</summary>

- **Testing:** RTOS vocabulary used correctly.
- **Strong answer:** a mutex protects a shared resource and has an owner, so it supports priority inheritance and must be released by the taker; never take one in an ISR. A binary semaphore signals an event between contexts (including from an ISR) and has no owner, so it does not solve priority inversion. A counting semaphore manages a pool of N identical resources or counts occurrences. A queue passes data and decouples producer from consumer, usually the right default for ISR-to-task hand-off because it carries payload and signal together. An event group waits for a combination of conditions. Trade-offs: queues copy data (cost, but clear ownership), mutexes risk deadlock if taken in different orders, and any blocking call needs a timeout and a defined behaviour on timeout. Reach first for a queue for data, a mutex for a bus, a notification or binary semaphore for a simple wake-up ([FreeRTOS](https://www.freertos.org/), [Zephyr](https://docs.zephyrproject.org/latest/)).
- **Common mistakes:** using a mutex as a signal; blocking forever with no timeout.
- **Follow-ups:** two tasks take the same two mutexes in different orders. What happens, and how do you prevent it structurally?
</details>

**Q12 · Mid · Explain priority inversion, how priority inheritance fixes it, and how you would find it in a trace.**

<details><summary>Answer guide</summary>

- **Testing:** the canonical real-time failure, and whether you can diagnose rather than recite it.
- **Strong answer:** a low-priority task holds a mutex a high-priority task needs; a medium-priority task preempts the holder, so the high-priority task waits on work that is not even running — unbounded blocking, which is a missed deadline, not merely slowness. Priority inheritance temporarily raises the holder to the highest waiter's priority; ceiling protocols raise it on acquisition. In a trace (an RTOS-aware tracer such as Tracealyzer, SystemView or Zephyr tracing) look for the high-priority task blocked on a mutex while a lower-priority task runs, and a long gap between ready time and run time. Check the watchdog and reset path too, because the field symptom is often a watchdog reset rather than a visible delay. The 1997 Mars Pathfinder resets are the standard worked example, diagnosed and fixed in flight by enabling priority inheritance. Design against it: short critical sections, inheritance enabled, no mutex shared between tasks far apart in priority, and deadline monitoring in the system itself.
- **Common mistakes:** confusing it with interrupt-priority inversion; assuming inheritance is on by default.
- **Follow-ups:** inheritance is on and the deadline is still missed. What else could it be?
</details>

**Q13 · Mid · Three periodic tasks: 2 ms every 10 ms, 3 ms every 20 ms, 10 ms every 50 ms. Schedulable? What have you not been told?**

<details><summary>Answer guide</summary>

- **Testing:** real-time analysis, not intuition.
- **Strong answer:** utilisation is 0.2 + 0.15 + 0.2 = 0.55; under rate-monotonic priorities the sufficient bound for three tasks is about 0.78, so the set passes that test with margin, and a response-time analysis per task gives the exact answer by accounting for interference from higher-priority tasks. Then name what the numbers hide, which is the real content: those execution times must be **worst-case**, measured on the final hardware at the final optimisation level with caches and flash wait states as shipped, including the worst path through every branch; interrupt handlers consume CPU above all tasks and must be in the budget; blocking on shared resources adds to response time; and any unbounded operation (a flash erase, a radio retry loop, a `printf` over UART) breaks the model entirely. Deadlines may also be shorter than periods. Verify by instrumenting task start and end on GPIO or in a trace, running at worst-case load for hours, and recording the maximum response time rather than trusting the arithmetic.
- **Common mistakes:** using average execution times; forgetting interrupts.
- **Follow-ups:** a fourth task needs 8 ms every 25 ms. What now?
</details>

**Q14 · Mid · How do you size task stacks, and how do you detect an overflow before a customer does?**

<details><summary>Answer guide</summary>

- **Testing:** a question whose answer is "measure"; a frequent cause of field resets.
- **Strong answer:** estimate from the call tree, worst-case nesting, local buffer sizes and the context pushed by interrupts and the FPU — tools can compute worst-case stack depth from the binary, and the linker map gives static use. Then measure: fill each stack with a known pattern at start-up and report the high-water mark in telemetry over long runs and worst-case paths. Add safety nets: a guard region or MPU region after each stack so an overflow faults immediately rather than silently corrupting a neighbouring task's data; the RTOS stack-overflow hook in development; and a fault handler that records the faulting task, program counter and stack pointer to non-volatile memory for post-mortem. Avoid the common cause — large locals and recursion — by moving them to static or pool storage. Report the high-water mark in field telemetry so you see margin shrinking across releases instead of learning from a reset.
- **Common mistakes:** doubling the stack until it stops crashing; no guard region, so the symptom appears in an unrelated task.
- **Follow-ups:** the crash happens only when the radio and the display are both active. Why would that be?
</details>

**Q15 · Mid · Design a watchdog that actually catches a hung task, not just a hung main loop.**

<details><summary>Answer guide</summary>

- **Testing:** failure containment design.
- **Strong answer:** a single kick from the idle loop proves almost nothing: it keeps kicking while a critical task is blocked forever. Use a supervised scheme — each monitored task reports progress to a watchdog manager at a rate derived from its period, and the manager kicks the hardware watchdog only if every task reported within its own deadline. Choose the hardware watchdog deliberately: an independent clock source so it survives a PLL failure, a window mode where kicking too early is also a fault, and a timeout short enough for the product's safety or availability requirement. Then make the reset useful: record the reason (watchdog, power-on, brown-out), which task failed to report, and minimal context, into non-volatile storage; count resets in telemetry; and enter a safe or degraded mode after repeated resets rather than looping. Test it by deliberately hanging each task in a test build and confirming the reset, the recorded reason and recovery — including mid-write to flash.
- **Common mistakes:** kicking from a timer interrupt, which keeps running while everything else is dead; a watchdog disabled in production "because it was resetting".
- **Follow-ups:** the device resets in a loop in the field. How do you ship a recovery?
</details>

### Power

**Q16 · Mid · A sensor must run five years on a coin cell, measuring every minute and sending over BLE every 15 minutes. How do you budget and prove it?**

<details><summary>Answer guide</summary>

- **Testing:** power engineering, the hardest skill here to fake or automate.
- **Strong answer:** build an energy ledger per cycle rather than a current figure: for each state (deep sleep, wake and measure, radio transmit, flash write) record measured current and duration, multiply, sum over an hour, and compare with usable battery capacity after derating for self-discharge, temperature and the cell's inability to deliver peak radio current — coin cells sag badly, which is why a bulk capacitor is often required. Then find where the energy really goes: usually sleep current, because 20 µA of leakage over five years dwarfs the radio bursts, and the leak is typically a peripheral left clocked, a pull-up fighting a driven pin, a sensor not in standby, a floating input, or a debug interface left enabled. Measure with an instrument that resolves microamps and microseconds, not a multimeter, and measure the shipping configuration. Reduce by design: longer sleep, lower transmit power, fewer connection events, batched samples, a lower active clock, DMA so the core sleeps during transfers, no UART logging. Measurement-led work pays: model-suggested changes cut one nRF52 program's current by over 740× to 12.2 µA, but only because the authors measured ([arXiv 2307.03817](https://arxiv.org/abs/2307.03817)). Prove it with a multi-week run, and state the temperature assumption.
- **Common mistakes:** a budget built from datasheet typicals; measuring with the debugger attached.
- **Follow-ups:** the device dies after 14 months in the field. Where do you look first?
</details>

### Electronics and interfacing

**Q17 · NG · From a schematic fragment: why does this I2C bus need pull-ups, why can this GPIO not drive the motor, and what are the small capacitors near the chip for?**

<details><summary>Answer guide</summary>

- **Testing:** enough electronics to debug the boundary between code and board.
- **Strong answer:** I2C drivers are open-drain — a device can pull the line low but not drive it high — so pull-ups provide the high level, and their value trades rise time against current: too large and edges are slow at 400 kHz, too small and devices cannot pull low enough. A GPIO sources only a few milliamps at logic level, while a motor needs orders of magnitude more and generates inductive kickback that would destroy the pin, so you need a driver stage (transistor or MOSFET with a gate resistor, or a motor driver IC), a flyback path, and usually a separate supply with grounds joined at one point. The small capacitors are decoupling: they supply the instantaneous current the chip draws when it switches, close to the pin, because the supply trace's inductance cannot. Adjacent facts that cause real bugs: logic-level mismatch between a 3.3 V core and a 5 V sensor needs a level shifter or an open-drain arrangement; floating inputs cause spurious interrupts and leakage; a long I2C run needs lower speed.
- **Common mistakes:** adding software delays to fix an electrical problem; blaming noise on the firmware.
- **Follow-ups:** the bus works at 100 kHz and fails at 400 kHz. What would you measure?
</details>

**Q18 · Mid · The I2C bus occasionally locks up and stays locked until a power cycle. Explain and fix.**

<details><summary>Answer guide</summary>

- **Testing:** a real, common field failure with a known mechanism.
- **Strong answer:** the usual mechanism: the master is reset or interrupted mid-transaction while a slave drives the data line low for an acknowledge or data bit; after the reset the master sees the line held low and cannot generate a start condition, so the bus is stuck. Diagnose with a logic analyser on both lines plus the reset signal, and check whether the line is held by a slave or by a board fault. Recovery in firmware: detect the stuck condition at initialisation and after errors, release the slave by clocking up to nine pulses on the clock line with data released, then a stop condition and peripheral re-initialisation; if that fails, power-cycle the sensor through a load switch — which is why a controllable supply pin per sensor is worth a board revision. Prevent recurrence with timeouts on every transaction, a defined error path, a bus mutex, watchdog-resettable state, and telemetry counting bus errors so the fleet tells you how often it happens. Rule out the other causes: clock stretching the master does not support, an address conflict, marginal pull-ups, noise on a long run.
- **Common mistakes:** a retry loop with no bus recovery; treating a 0xFF read as a sensor failure and replacing hardware.
- **Follow-ups:** how would you reproduce this on the bench?
</details>

### Connectivity and fleets

**Q19 · Mid · Choose the radio for 20,000 cold-chain loggers in trucks and warehouses across India, and justify it.**

<details><summary>Answer guide</summary>

- **Testing:** connectivity trade-offs tied to a real deployment.
- **Strong answer:** start from requirements: how fresh the data must be (a temperature excursion that matters in minutes rules out daily upload), payload size, battery life, whether the device moves between unknown sites, who owns the gateway, and cost per device per year. Then compare honestly — cellular LPWAN (LTE-M or NB-IoT) gives wide coverage and no gateway to own, at the cost of a SIM, data plan and higher transmit energy; LoRaWAN suits low-rate long-range telemetry in a site you control but needs gateways and has duty-cycle and payload limits; BLE is cheapest per device but needs a phone or gateway in range, which suits warehouse scanning and not a moving truck; Wi-Fi suits mains-powered warehouse units and is unusable on a battery in transit. A realistic answer here is hybrid: cellular LPWAN on truck units with store-and-forward through an outage, BLE for dense in-warehouse tags backhauled by mains-powered gateways. Then design for the real constraint, intermittent connectivity: local buffering sized for the longest expected outage, timestamped records, deduplication on reconnect, and an answer for a module not certified for the market. Say what you would prototype and measure first: coverage on the actual routes, energy per message, failure behaviour.
- **Common mistakes:** choosing by datasheet range figures; no store-and-forward.
- **Follow-ups:** a truck spends six hours in a metal warehouse with no signal. What does the device do?
</details>

**Q20 · Mid · Design the telemetry path for 50,000 devices with intermittent connectivity.**

<details><summary>Answer guide</summary>

- **Testing:** IoT system design, device and cloud together.
- **Strong answer:** on the device: a ring buffer or file in non-volatile storage holding records with device-side timestamps and a monotonic sequence number, so loss and duplication are both detectable; batching sized to the radio's energy profile; compact encoding (CBOR or a binary schema, not verbose JSON) because bytes are energy; back-off with jitter on reconnect, because 50,000 devices reconnecting after an outage is a self-inflicted denial of service. On the wire: MQTT over TLS with mutual authentication and per-device credentials ([OASIS MQTT v5.0](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html)), quality-of-service matched to the data (telemetry can be at-most-once; alarms cannot), a topic design namespaced by tenant and device, and a separate acknowledged command channel; CoAP over DTLS ([RFC 7252](https://www.rfc-editor.org/rfc/rfc7252.html)) or LwM2M where the constraint is tighter. In the cloud: idempotent ingestion keyed on device plus sequence number, a device registry with per-device identity and revocation, last-will messages and heartbeat liveness, a desired-state document for configuration, and dead-letter handling. Operations: fleet dashboards (connection rate, battery distribution, reset reasons, firmware spread), staged configuration rollout, and a hard rule that a cloud outage must never brick or spin a device.
- **Common mistakes:** cloud timestamps as the record time; per-sample publishes that flatten the battery; one shared credential for the fleet.
- **Follow-ups:** devices report temperatures from 1970. What happened, and how do you handle it?
</details>

**Q21 · Mid · Design an over-the-air update that survives a power cut in the middle of the update.**

<details><summary>Answer guide</summary>

- **Testing:** the most important design question for connected devices.
- **Strong answer:** never write over the running image. Use two slots (A/B) or a staging area: download to the inactive slot, verify the whole image before it is eligible (length, hash and a signature checked against a public key in immutable storage), then flip a boot pointer atomically and power-fail-safely; the bootloader validates the signature on every boot and falls back to the previous slot if validation or a post-boot health check fails. Add anti-rollback with a monotonic version counter so an older vulnerable image cannot be installed, and require confirmation from the application ("I booted and connected") before marking the new image good, with automatic revert otherwise. Then the fleet layer: staged rollout with a canary cohort, a halt condition driven by crash and connectivity telemetry, resumable downloads, delta updates if bandwidth is metered, a rule never to update a device on low battery or mid-operation, and a documented recovery path for a bricked device. Standards and law: the SUIT firmware-update architecture ([RFC 9019](https://www.rfc-editor.org/rfc/rfc9019.html)), ETSI EN 303 645 ([ETSI](https://www.etsi.org/deliver/etsi_en/303600_303699/303645/)), India's TEC Code of Practice for consumer IoT, and the EU Cyber Resilience Act, whose reporting obligations apply from 11 September 2026 and main obligations from 11 December 2027 ([European Commission](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act)).
- **Common mistakes:** verifying the signature after flashing over the running image; no rollback-protection counter; no canary cohort.
- **Follow-ups:** 300 devices fail to come back after an update. What is your first action?
</details>

### Embedded Linux

**Q22 · Mid · Walk the boot chain of a custom Linux board and say where each stage usually fails.**

<details><summary>Answer guide</summary>

- **Testing:** systems knowledge for BSP and Linux device roles.
- **Strong answer:** boot ROM selects a source from strapping pins and loads a first-stage loader; that initialises DRAM and clocks and loads U-Boot; U-Boot initialises storage and network, loads the kernel, device tree and any initramfs, and passes the command line; the kernel probes drivers from the device tree, mounts the root filesystem and starts init. Failure points in order: wrong boot straps or a corrupt loader (symptom: nothing on the serial console at all, which is why the console is the first thing you solder); DRAM timing (random early crashes); device-tree errors, the most common cause of a board that reaches a kernel with no working peripheral; a root filesystem not found or of the wrong type; a panic in a driver probe. Debug with the serial console as primary instrument, early kernel printing, a JTAG probe for pre-console stages, and bisecting the device tree. For production: a verified boot chain, read-only root with an overlay for mutable data, A/B root filesystem updates, Yocto or Buildroot for reproducible images, and a boot-time budget if the product must be usable in a second.
- **Common mistakes:** debugging a device-tree problem by changing driver code; no serial console designed into the board.
- **Follow-ups:** the board boots from SD but not from eMMC. What do you check?
</details>

### Edge AI

**Q23 · Mid · Fit a keyword-spotting model into a microcontroller with 256 KB RAM. What do you measure?**

<details><summary>Answer guide</summary>

- **Testing:** on-device ML as a firmware discipline.
- **Strong answer:** start from the device budget, not the model: flash for weights, RAM for the activation arena plus audio buffers and the rest of the firmware, cycles per inference against the audio frame rate, and energy per inference against the battery budget. Then work the model down: a small architecture for the task, 8-bit integer quantisation (post-training with a representative calibration set, or quantisation-aware training if accuracy drops too far), an operator set restricted to what the runtime supports — LiteRT for Microcontrollers fits its core in 16 KB on a Cortex-M3 ([Google](https://developers.google.com/edge/litert/microcontrollers/overview)) — and a static arena sized and checked at build time. Measure four things on the real device: accuracy on held-out data recorded through the actual microphone and enclosure, not clean public audio; the operating point (false accepts per hour versus misses, the metric a product owner cares about); latency and cycles per inference; and current. Keep the pipeline honest — feature extraction must be bit-identical between training and firmware, which is where most accuracy collapses. Compare against MLPerf Tiny tasks for sanity ([MLCommons](https://mlcommons.org/benchmarks/inference-tiny/)), and plan to update the model like firmware (Q21).
- **Common mistakes:** reporting notebook accuracy; quantising without re-measuring the operating point; forgetting the arena is RAM the firmware also needs.
- **Follow-ups:** accuracy is fine in the lab and poor in the customer's factory. What do you investigate?
</details>

### Device security

**Q24 · Mid · Design the trust chain for a device that must stay secure for ten years.**

<details><summary>Answer guide</summary>

- **Testing:** device security architecture, defensively.
- **Strong answer:** an immutable root of trust in ROM or write-protected flash verifies the bootloader's signature, which verifies the application; keys live in protected storage or a secure element, never in a repository or a shared image; each device gets a unique identity provisioned in manufacturing, ideally with the key generated on the device so the private key never exists elsewhere, and the provisioning station treated as a high-value system. Then the lifecycle: signed updates with rollback protection (Q21); debug interfaces locked in production with a documented authenticated re-enable path for returns; no default or shared credentials; authenticated communications with a certificate chain that is actually validated; and a defined response when a key or firmware version must be revoked across the fleet. Over ten years you also need crypto agility (configurable algorithms, room for larger keys and signatures), a vulnerability-handling process with a published contact, and compliance evidence: ETSI EN 303 645, India's TEC 31318:2021 aligned to it, and the EU Cyber Resilience Act. Close honestly: name what you are *not* defending against (an attacker with the device on a bench and unlimited time) and what the architecture contains instead — one compromised device must not compromise the fleet, so no shared secrets.
- **Common mistakes:** one signing key and one shared device credential for the product line; debug access left open "for field support".
- **Follow-ups:** a signing key may have been exposed. What is your plan?
</details>

### Debugging scenarios

**Q25 · Mid · "Devices reset in the field roughly once a week." You cannot reproduce it on the bench. Plan.**

<details><summary>Answer guide</summary>

- **Testing:** the field-failure round, where senior candidates separate themselves.
- **Strong answer:** make the device tell you. Record and report the reset reason the hardware already knows (power-on, brown-out, watchdog, software, fault) plus a fault record (faulting program counter, stack pointer, task name, uptime, stack high-water marks) in non-volatile storage, and get it into telemetry. The distribution of reset reasons splits the hypothesis space immediately: brown-out points at power or battery under load; watchdog at a hung task or deadlock; hard fault at a memory bug; power-on at an external supply or a physical connection. Then correlate with what differs from the bench — time of day, temperature, radio activity, firmware version, hardware revision, site, battery age — and build a reproduction attempt from the correlation rather than a guess: stress the suspected path (continuous transmission on a weak battery, temperature cycles, a noisy supply), and run an instrumented soak fleet. Keep an evidence log. If telemetry is impossible: a logging build on a small cohort, a GPIO heartbeat to a data logger, or a failed unit returned with state preserved. Once a week across 20,000 devices is thousands of events, so the data exists; the job is to capture it.
- **Common mistakes:** shipping a code change as a hypothesis; disabling the watchdog so resets stop.
- **Follow-ups:** all resets are brown-out, concentrated at 06:00 local time. What is your next question?
</details>

**Q26 · Mid · "The I2C sensor starts returning 0xFF after a few hours." Plan.**

<details><summary>Answer guide</summary>

- **Testing:** narrowing a drift-over-time fault to a layer.
- **Strong answer:** 0xFF usually means nothing drove the bus, so first decide whether the problem is electrical, protocol or firmware state. Instrument with a logic-analyser capture triggered on the error, to see whether the transaction happens at all, whether the slave acknowledges, and whether the lines are stuck (Q18). In parallel, bisect by time and activity: does it fail after a fixed time, a fixed number of reads, or after another subsystem acts (radio transmit, flash write, display refresh)? Firmware-state hypotheses: a counter or index overflowing, a buffer growing, a mutex leaked so a timeout path never releases the bus, a lost interrupt, stack creep (Q14), a self-heating sensor out of range. Electrical ones: supply sag during radio bursts, temperature drift, marginal pull-ups, a connector. Then confirm with a controlled experiment that changes *one* thing — radio disabled, or read rate halved — rather than applying a fix. When you find it, add two deliverables: a driver that returns errors with timeouts and bus recovery instead of returning 0xFF as data, and a telemetry counter so the fleet reports bus errors.
- **Common mistakes:** treating 0xFF as a valid reading; replacing the sensor; a periodic reinitialisation that hides the cause.
- **Follow-ups:** it only happens on boards from one manufacturing batch. What now?
</details>

### AI-era review

**Q27 · Mid · Review this AI-generated sensor driver.**

```c
volatile uint8_t rx[4];

int read_temp_c(void) {
    i2c_start(SENSOR_ADDR);
    i2c_write(REG_TEMP);
    i2c_read(rx, 2);
    i2c_stop();
    return (rx[0] << 8 | rx[1]) / 16;
}
```

<details><summary>Answer guide</summary>

- **Testing:** finding what a plausible-looking generated driver gets wrong — how AI-on rounds are scored here.
- **Strong answer:** (1) no return value is checked on any I2C call, so a failed transaction returns stale or uninitialised bytes as a temperature. (2) No timeout anywhere, so a stuck bus blocks this task forever (Q18), or the system if this runs in an ISR. (3) The sensor value is signed and typically 12 or 13 bits left-aligned across the register pair; treating the bytes as unsigned makes every negative temperature read as a large positive number, so the sign must be extended into an `int16_t` before scaling, and integer division of a negative value truncates towards zero, biasing the result. (4) The shift and scale are magic numbers with no reference to the datasheet format, and the function returns whole degrees, discarding the resolution the sensor provides. (5) `rx` is a shared global, so two tasks calling this corrupt each other; it should be local, and the bus needs a mutex. (6) `volatile` on `rx` is the wrong tool unless DMA writes it, in which case cache and ownership handling are missing (Q10). (7) Many sensors need a repeated start rather than stop-then-start between the register write and the read. (8) No initialisation check, no device-ID verification, no plausibility check. Rewrite: a status code with the value through an out-parameter, local buffer, bus mutex, per-transaction timeout with recovery, explicit sign extension and fixed-point scaling in milli-degrees, named constants, and unit tests over captured frames including negative-temperature and NACK cases.
- **Common mistakes:** commenting on style and missing the sign-extension bug and the absent error handling, the two that reach the field.
- **Follow-ups:** write the test that proves the negative-temperature path is correct with no sensor attached.
</details>

**Q28 · Mid · Tell me about the hardest bug you found, and how you worked with the hardware team.**

<details><summary>Answer guide</summary>

- **Testing:** evidence-led collaboration across the software–hardware line, which is most of the job.
- **Strong answer:** the symptom and why it was hard (intermittent, field-only, or spanning both domains); how you bounded it before accusing anyone — the measurement that proved the bug was in the code, the clock, the supply or the board, which is the skill the question is really about; which instrument gave the answer (oscilloscope, logic analyser, power analyser, trace, a bisect); how you presented it to the hardware or test team (a captured waveform and a reproducible procedure, not an opinion); the fix and its trade-off, whether a board change, a firmware workaround or both; and what you added so the next occurrence is detected automatically (a telemetry counter, a production test, a driver error path). Strong candidates also say what they got wrong on the way and what the wrong hypothesis cost.
- **Common mistakes:** a story that ends at "it was a hardware issue"; reasoning with no measurement.
- **Follow-ups:** the hardware team disagrees with your diagnosis. What do you do next?
</details>

## Sources

Checked October 2026.

- Evidence on AI tools in embedded work: Xu et al., *EmbedAgent: Benchmarking Large Language Models in Embedded System Development* (arXiv 2506.11003; ICSE 2026) https://arxiv.org/abs/2506.11003 ; Englhardt et al., *Exploring and Characterizing Large Language Models for Embedded System Development and Debugging* (arXiv 2307.03817, 2023) https://arxiv.org/abs/2307.03817
- RTOS and runtime documentation: FreeRTOS https://www.freertos.org/ ; Zephyr Project https://docs.zephyrproject.org/latest/ ; LiteRT for Microcontrollers https://developers.google.com/edge/litert/microcontrollers/overview ; MLCommons MLPerf Tiny https://mlcommons.org/benchmarks/inference-tiny/
- Protocols: OASIS *MQTT Version 5.0* https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html ; [RFC 7252](https://www.rfc-editor.org/rfc/rfc7252.html) CoAP; [RFC 9019](https://www.rfc-editor.org/rfc/rfc9019.html) *A Firmware Update Architecture for Internet of Things* (SUIT).
- Device security and regulation: ETSI EN 303 645 (consumer IoT baseline, v3.1.3, Sep 2024) https://www.etsi.org/deliver/etsi_en/303600_303699/303645/ ; European Commission, Cyber Resilience Act https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act ; TEC (India), Code of Practice for Securing Consumer IoT, TEC 31318:2021, presented at the ETSI Security Conference 2023 https://docbox.etsi.org/Workshop/2023/10_ETSISECURITYCONFERENCE/D13_REGULATION/TEC_Kumar.pdf
- Standards cited by title: MISRA C:2012; ISO 26262 (road-vehicle functional safety); IEC 61508; IEC 62304 (medical device software).
- Simulation and lab tooling: Wokwi https://docs.wokwi.com/ ; Antmicro Renode https://antmicro.com/platforms/renode/ ; QEMU https://www.qemu.org/docs/master/
- Reference reading: Elecia White, *Making Embedded Systems* (2nd edition, O'Reilly, 2024); Jack Ganssle, *The Art of Designing Embedded Systems* (2nd edition, Newnes, 2008). The 1997 Mars Pathfinder priority-inversion incident is cited from the account published by the mission's flight-software lead (deliberately given without a URL).
- Loop structure: [EMB role page](../../01_market_map/roles/EMB_embedded_systems_iot.md) and [Embedded Systems and IoT major, section 8](../../../03_majors/embedded_systems_iot/README.md#8-the-interview-loop); company AI policies: [section README](../README.md#6-company-policies-allowed-required-or-banned).

_Last reviewed: 2026-10_
