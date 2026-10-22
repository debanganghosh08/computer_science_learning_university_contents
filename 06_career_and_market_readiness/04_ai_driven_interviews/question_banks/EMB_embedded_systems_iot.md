# EMB · Embedded Systems and IoT: interview question bank

| Role and market | Levels | Practise with | Score with |
|---|---|---|---|
| [EMB role page](../../01_market_map/roles/EMB_embedded_systems_iot.md) · [Embedded Systems and IoT major](../../../03_majors/embedded_systems_iot/README.md) | NG → Mid → Sr | [Mock kit 4.1](../how_to_run_a_mock_with_any_llm.md#41-coding-ai-off-45-minutes) · [Mock kit 4.3](../how_to_run_a_mock_with_any_llm.md#43-system-design-60-minutes) · [Mock kit 4.2](../how_to_run_a_mock_with_any_llm.md#42-ai-assisted-coding-60-minutes) (review variant) | [Rubrics](../rubrics.md), especially sections 2, 3, 6 and 7 |

Embedded interviews test whether you can be trusted with code that runs where nobody can reach it. They are unusually concrete: write a ring buffer by hand, say what `volatile` changes, explain why an interrupt service routine must not block, read a schematic fragment, and plan how you would *measure* a bug rather than guess at it. Loops vary more by company than in most fields — a semiconductor vendor, an automotive supplier, a consumer-device startup and an industrial IoT firm will ask different halves of this bank — but the shared skill is the same: hypothesis, measurement, evidence.

## 1. The typical loop

| Round | Duration | What it tests | AI policy you may meet | Mock brief |
|---|---|---|---|---|
| Phone or online screen | 45–60 min | C fundamentals, bit manipulation, pointers, basic RTOS vocabulary | AI-off, often with a plain editor or on paper | Kit 4.1 |
| C and data-structure round | 45–60 min | Write `memcpy`, a ring buffer, a fixed-point filter, a CRC, a state machine, by hand | AI-off | Kit 4.1 |
| Embedded and real-time concepts | 45–60 min | Interrupts, DMA, scheduling, priority inversion, stack sizing, watchdogs, power modes | AI-off | Kit 4.1 with a concepts QUESTION |
| Debugging scenario | 45 min | "It resets in the field once a week": a structured measurement plan | AI-off | Kit 4.9 framing, device context |
| Electronics and interfacing | 30–45 min | Schematic reading, pull-ups, logic levels, bus behaviour, instrument choice | AI-off | Kit 4.1 with a hardware QUESTION |
| Device or fleet system design | 60 min | A smart meter, a wearable, an OTA system: power, connectivity, storage, security, failure modes | AI-off | Kit 4.3 |
| Take-home or lab exercise | Hours | A small board task, sometimes with a logic analyser or a simulator; increasingly AI-allowed with questions about how you verified it | Read the rules; expect to defend every line | Kit 4.2 |
| Project deep dive and behavioural | 45 min | The hardest bug you found; working with hardware, test and manufacturing teams | AI-off | Kit 4.11, 4.12 |

**Level differences.** NG: C, bit manipulation, one peripheral you can explain end to end, and a debugging method. Mid: RTOS design, power budgets, connectivity, and the lab round decide the level. Sr: fleet architecture, secure boot and update design, hardware-software partitioning, field-failure leadership, and safety or certification evidence where the domain demands it.

**No certification is widely required** for embedded roles; employers judge a board you brought up, a trace you can explain and a repository they can read ([major, section 7](../../../03_majors/embedded_systems_iot/README.md#7-certifications-optional-never-required)). Functional-safety training matters once you work on safety projects.

## 2. How to use this bank

Answer aloud with a timer, then open the guide. Write the code questions by hand, on paper, with no autocomplete: that is how they are asked. For debugging questions, name the instrument and the measurement, not just the suspicion. Simulators cover most practice ([Wokwi](https://docs.wokwi.com/), [Renode](https://antmicro.com/platforms/renode/), QEMU), but power, analogue behaviour and radio need real hardware — the major's section 9 lists a budget kit. Tags show the lowest level at which a question is common.

## 3. Questions

### C for devices

**Q1 · NG · `volatile`, `const` and `static`: where is each required in firmware, and what breaks without it?**

<details><summary>Answer guide</summary>

- **Testing:** the definitive screening question for embedded C.
- **Strong answer:** `volatile` tells the compiler the object can change outside the current flow of control, so it must not cache the value in a register or reorder accesses: required for memory-mapped peripheral registers, for variables shared between an interrupt service routine and the main loop, and for variables modified by DMA. Without it, a wait loop on a status flag can be optimised into an infinite loop at `-O2` that worked at `-O0`. `const volatile` is right for a read-only status register. `static` at file scope gives internal linkage (the main tool for module privacy in C); on a local variable it gives static storage duration, which is a hidden shared state and a reentrancy bug waiting to happen in an ISR-called function. `const` documents intent, allows placement in flash rather than RAM, and catches accidental writes. Say the limit clearly: `volatile` is not atomicity and not a memory barrier between cores — multi-byte shared data still needs a critical section, an atomic type, or a lock-free structure, and multi-core work needs real barriers.
- **Common mistakes:** claiming `volatile` makes access atomic or thread-safe; adding it everywhere instead of where it is needed.
- **Follow-ups:** an ISR writes a 32-bit counter on an 8-bit core and the main loop reads it. What do you do?
</details>

**Q2 · NG · Write a single-producer, single-consumer ring buffer for an ISR-to-task hand-off. What are the traps?**

<details><summary>Answer guide</summary>

- **Testing:** the most common hand-written code question in this field.
- **Strong answer:** a fixed-size array with separate head and tail indices, the producer only writing head and the consumer only writing tail, so no lock is needed if each index is written atomically on this architecture and ordering is enforced. Decide the full/empty distinction explicitly: either keep one slot free (full when `(head + 1) % size == tail`) or carry a count or a wrap flag. Traps to name: making the indices `volatile` but not atomic on a narrow core; needing a compiler or memory barrier so the data write is visible before the index update; a power-of-two size so the modulo becomes a mask; what happens on overflow (drop newest, drop oldest, or raise an error — decide and document it, because silent loss costs days of debugging later); using the buffer from two producers, which breaks the assumption; and sizing it from the worst-case burst and the consumer's worst-case latency, not from a guess. Mention that an RTOS queue already does this, with blocking semantics and an ISR-safe variant, and that the hand-rolled version earns its place only in the interrupt path or without an RTOS.
- **Common mistakes:** `head == tail` meaning both full and empty; no barrier; writing it with a single `count` variable updated by both sides.
- **Follow-ups:** the consumer is starved for 50 ms. How big must the buffer be?
</details>

**Q3 · NG · You must parse a 9-byte sensor frame arriving over UART from a big-endian device. Why is casting the buffer to a struct a bad idea?**

<details><summary>Answer guide</summary>

- **Testing:** alignment, padding and endianness — a frequent source of bugs that only appear on some hardware.
- **Strong answer:** three independent problems. Padding: the compiler inserts bytes to satisfy alignment, so `sizeof(struct)` is not the wire size and field offsets do not match the frame. Alignment: the buffer may not be aligned for the struct's widest member, and unaligned access faults on some Arm configurations and is slow on others. Endianness: multi-byte fields in the frame are big-endian while the core is usually little-endian. Packing attributes fix padding but make unaligned access likely and are not portable. The reliable answer is explicit serialisation: read bytes and assemble values (`value = (uint16_t)buf[4] << 8 | buf[5]`), using fixed-width types from `<stdint.h>`, with the offsets named as constants and a unit test over a captured frame. Add validation at the same time: length, a sync or start byte, a CRC check, and range checks on each field, because a sensor that returns garbage is normal and a parser that trusts it is not.
- **Common mistakes:** `memcpy` into a packed struct and calling it portable; forgetting the CRC.
- **Follow-ups:** the same firmware must run on a big-endian core. What changes?
</details>

**Q4 · NG · Why do many firmware projects forbid dynamic allocation, and what do they do instead?**

<details><summary>Answer guide</summary>

- **Testing:** memory discipline.
- **Strong answer:** heap use in long-running firmware brings fragmentation (an allocation fails after weeks even though total free memory is sufficient), non-deterministic timing, allocation failures in paths that have no sensible recovery, and a memory footprint you cannot bound at build time — all unacceptable when the device must run for years without a reboot and cannot be inspected. Alternatives: static allocation of everything at compile time; fixed-size pools for objects of one size, which cannot fragment; stack allocation with known bounds; and arena allocation reset per cycle where the pattern allows. If the heap is used, confine it to initialisation only, and prove it: static analysis of the worst-case footprint, linker map review, and a build that fails if RAM use grows past a budget. Safety-critical standards and coding guidelines (MISRA C:2012, and sector standards such as ISO 26262) push the same way.
- **Common mistakes:** "we have 512 KB so it is fine"; using the heap in an ISR.
- **Follow-ups:** a third-party library you must use allocates internally. What do you do?
</details>

**Q5 · Mid · Name three kinds of undefined behaviour that actually bite on microcontrollers, and what you do about them.**

<details><summary>Answer guide</summary>

- **Testing:** depth beyond syntax; strong candidates have been burned by these.
- **Strong answer:** signed integer overflow, which the compiler may assume cannot happen and therefore optimise a bounds check away — so use unsigned types for wrapping counters and check before the operation, not after. Strict aliasing: reading memory through an incompatible pointer type (the classic cast of a byte buffer to a `float *`) can be miscompiled at higher optimisation levels; use `memcpy` or a union. Unaligned access through a cast, as in Q3. Others worth naming: use of an uninitialised variable, shifting by more than the width, reading past an array end, and relying on evaluation order. What you do: fixed-width types, `-Wall -Wextra -Werror` and sanitiser or static-analysis runs in CI, a coding standard (MISRA C:2012) where the domain requires it, and — crucially — testing the release build, because bugs that hide at `-O0` appear at `-Os`. Keep unit tests for pure logic on the host so they run fast, and keep a hardware-in-the-loop test for anything timing-dependent.
- **Common mistakes:** believing the compiler will "do the obvious thing"; only ever testing debug builds.
- **Follow-ups:** the bug disappears when you add a print statement. What does that tell you?
</details>

### Registers and peripherals

**Q6 · NG · Set bit 5, clear bits 2–3 and leave the rest of a control register untouched. Then say what goes wrong if an ISR touches the same register.**

<details><summary>Answer guide</summary>

- **Testing:** register manipulation and the read-modify-write hazard.
- **Strong answer:** `REG |= (1u << 5);` and `REG &= ~(3u << 2);`, or combined as `REG = (REG & ~(3u << 2)) | (1u << 5);` — with unsigned literals, named masks rather than magic numbers, and the register declared `volatile uint32_t *`. The hazard: that sequence is read, modify, write, so an interrupt landing between the read and the write loses whichever change the other context made. Fixes in order of preference: use the hardware's atomic facility if it exists (separate set/clear registers, bit-banding, or an atomic read-modify-write instruction); otherwise mask the specific interrupt or enter a short critical section, keeping it as short as possible; or arrange that only one context ever touches that register, which is the cleanest design. Also mention write-only and write-1-to-clear registers, where reading back does not work and read-modify-write actively corrupts state, and registers that must be written in a particular order or with a key sequence.
- **Common mistakes:** `REG = (1 << 5);`, which clears every other bit; a critical section around a long operation.
- **Follow-ups:** the datasheet says a bit is "write 1 to clear". How does that change your code?
</details>

**Q7 · Mid · You have an unfamiliar I2C sensor and its reference manual. What is your order of work to get a reading?**

<details><summary>Answer guide</summary>

- **Testing:** bring-up method, which is what the job is on a new board.
- **Strong answer:** read before typing: the electrical section (supply, logic levels, pull-up values, maximum bus speed), the address (and address-select pins, which is the usual first mistake), the register map, the required start-up sequence and its timings, the data format and scaling, and the errata. Then bring it up in layers, confirming each with an instrument rather than a print: power and clock present; a bus scan or a read of the known device-ID register, which proves addressing and wiring; the logic analyser trace of that transaction compared with the timing diagram in the manual; configuration writes read back; one raw sample; then the conversion to engineering units checked against a reference (ice water and body temperature, a known weight, a known distance). Only then wrap it in a driver, with return codes, timeouts, a bus mutex and a self-test. Say the trap explicitly: a value that looks plausible is not a verified reading — the EmbedBench results show generated code is weakest exactly here, on vendor-specific SDKs and circuit-plus-code tasks ([arXiv 2506.11003](https://arxiv.org/abs/2506.11003)).
- **Common mistakes:** writing the whole driver before the first successful register read; trusting the first number that appears.
- **Follow-ups:** the device-ID read returns 0xFF. What are your first three measurements?
</details>

### Interrupts, DMA and timing

**Q8 · NG · What must never happen inside an interrupt service routine, and why?**

<details><summary>Answer guide</summary>

- **Testing:** interrupt discipline.
- **Strong answer:** no blocking or waiting (no mutex take, no delay, no busy-wait on another peripheral), because the ISR runs with interrupts of equal or lower priority masked and holds up everything behind it; no long work, no floating-point on cores without a saved FPU context or with lazy stacking misconfigured, no dynamic allocation, no printing over a slow link, and no calls to non-reentrant library functions. Use only the ISR-safe variants of RTOS calls, and defer the real work: the ISR reads or writes the peripheral, pushes to a queue or sets a flag, and wakes a task. Say why it matters in numbers: an ISR that takes 300 µs on a system that must respond to another source within 100 µs is a design fault even though the code is correct. Mention the related rules: clear the interrupt flag (and know whether your hardware needs a read-back to avoid a spurious re-entry), keep the shared data access atomic, and give every interrupt a priority you chose deliberately.
- **Common mistakes:** `printf` in an ISR; taking a mutex "briefly".
- **Follow-ups:** two interrupts share a buffer. How do you make that safe?
</details>

**Q9 · Mid · Interrupt latency and jitter: define them, and measure them on real hardware.**

<details><summary>Answer guide</summary>

- **Testing:** real-time reasoning with instruments, which separates mid from new grad.
- **Strong answer:** latency is the time from the hardware event to the first instruction of your handler (vector fetch, context save, any higher-priority or critical-section masking in progress); jitter is the variation in that time across many events. Measure, do not calculate: toggle a GPIO as the very first and last statements of the handler and look at the signal against the triggering edge on an oscilloscope or logic analyser, over thousands of events, recording minimum, maximum and distribution — the maximum is what matters, and you have to run the system under its worst load to see it. Contributors to name: critical sections and interrupt masking in other code (the usual culprit), higher-priority ISRs, flash wait states and whether the handler runs from flash or RAM, cache or prefetch behaviour, FPU context stacking, and the RTOS's own masked regions. Then design against it: keep masked regions short and bounded, raise priority for the deadline-critical source, move the handler to RAM, or use a hardware path (timer-triggered DMA) that removes the CPU from the loop entirely.
- **Common mistakes:** quoting a datasheet cycle count as the real latency; measuring with a print or a timestamp taken inside the handler.
- **Follow-ups:** the worst case happens once an hour. How do you catch it?
</details>

**Q10 · Mid · A DMA transfer delivers correct data on a Cortex-M0 and corrupt data on a Cortex-M7. Explain.**

<details><summary>Answer guide</summary>

- **Testing:** memory, cache and buffer ownership — a bug that only appears on bigger parts.
- **Strong answer:** the M7 has caches and a more complex bus matrix. Two classic faults: the CPU wrote to the buffer and the data is still in the write-back data cache when DMA reads from main memory, so DMA sends stale bytes; or DMA wrote to memory and the CPU reads a cached copy, so the application sees stale bytes. Fixes: place DMA buffers in a non-cached region (MPU-configured), or clean the cache before a DMA read and invalidate after a DMA write, with buffers and lengths aligned to cache-line size so neighbouring data is not collateral damage. Third fault to mention: the buffer is in a memory the DMA controller cannot reach (some tightly coupled memories are not on the DMA's bus). Fourth: ownership — nobody wrote down who may touch the buffer while a transfer is in flight, so the application modifies it mid-transfer. Make ownership explicit in the driver with a state machine and a completion callback, and keep the invalidate-after-receive step in the driver, not in application code where it will be forgotten.
- **Common mistakes:** sprinkling `volatile` on the buffer, which does nothing for cache coherency; disabling the cache to "fix" it and losing the performance you bought the part for.
- **Follow-ups:** only the first 32 bytes are correct. What does that hint at?
</details>

### Real-time systems

**Q11 · NG · Mutex, binary semaphore, counting semaphore, queue and event group: when do you use each?**

<details><summary>Answer guide</summary>

- **Testing:** RTOS vocabulary used correctly.
- **Strong answer:** a mutex protects a shared resource and has an owner, so it supports priority inheritance and must be released by the taker; never take one in an ISR. A binary semaphore signals an event from one context to another (including from an ISR) and has no owner, so it does not solve priority inversion. A counting semaphore manages a pool of N identical resources or counts occurrences. A queue passes data and decouples producer and consumer, which is usually the right default for ISR-to-task hand-off because it carries the payload and the signal together. An event group waits for a combination of conditions. Name the trade-offs: queues copy data (cost, but ownership is clear), mutexes risk deadlock if two are taken in different orders, and any blocking call needs a timeout and a defined behaviour on timeout. Say what you reach for first: a queue for data, a mutex for a bus or a peripheral, a notification or binary semaphore for a simple wake-up ([FreeRTOS documentation](https://www.freertos.org/), [Zephyr documentation](https://docs.zephyrproject.org/latest/)).
- **Common mistakes:** using a mutex as a signal; blocking forever with no timeout.
- **Follow-ups:** two tasks take the same two mutexes in different orders. What happens, and how do you prevent it structurally?
</details>

**Q12 · Mid · Explain priority inversion, how priority inheritance fixes it, and how you would find it in a trace.**

<details><summary>Answer guide</summary>

- **Testing:** the canonical real-time failure, and whether you can diagnose it rather than recite it.
- **Strong answer:** a low-priority task holds a mutex that a high-priority task needs; a medium-priority task preempts the low-priority holder and runs, so the high-priority task waits on work that is not even running — unbounded blocking, which is a missed deadline, not merely slowness. Priority inheritance temporarily raises the holder to the priority of the highest waiter so it can finish and release; priority ceiling protocols raise it on acquisition. Find it in a trace (an RTOS-aware tracer such as Tracealyzer, SystemView, or Zephyr's tracing): look for the high-priority task in a blocked state on a mutex while a lower-priority task is running, and a long gap between its ready time and its run time. Also check the watchdog and reset path, because the field symptom is often a watchdog reset rather than a visible delay. The 1997 Mars Pathfinder resets are the standard worked example, diagnosed and fixed in flight by enabling priority inheritance (described afterwards by the mission's software lead). Design against it: short critical sections, inheritance enabled, no mutex shared between tasks far apart in priority, and deadline monitoring in the system itself.
- **Common mistakes:** confusing it with priority inversion of interrupt priorities; assuming inheritance is on by default.
- **Follow-ups:** inheritance is on and the deadline is still missed. What else could it be?
</details>

**Q13 · Mid · Three periodic tasks: 2 ms every 10 ms, 3 ms every 20 ms, 10 ms every 50 ms. Schedulable? What have you not been told?**

<details><summary>Answer guide</summary>

- **Testing:** real-time analysis, not just intuition.
- **Strong answer:** total utilisation is 0.2 + 0.15 + 0.2 = 0.55. Under rate-monotonic priority assignment the sufficient bound for three tasks is about 0.78, so this set is schedulable by that test with margin; for the exact answer use a response-time analysis per task, which accounts for interference from higher-priority tasks. Then name what the numbers hide, which is the real content of the answer: those execution times must be **worst-case**, measured on the final hardware at the final optimisation level with caches and flash wait states as they will be, including the worst path through every branch; interrupt handlers consume CPU above all tasks and must be in the budget; blocking on shared resources adds to the response time; and any unbounded operation (a flash erase, a radio retry loop, a `printf` over UART) breaks the model entirely. Deadlines may be shorter than periods. Say how you would verify in practice: instrument task start and end on GPIO or in a trace, run the system at worst-case load for hours, and record the maximum response time rather than trusting the arithmetic.
- **Common mistakes:** using average execution times; forgetting interrupts.
- **Follow-ups:** a fourth task needs 8 ms every 25 ms. What now?
</details>

**Q14 · Mid · How do you size task stacks, and how do you detect an overflow before a customer does?**

<details><summary>Answer guide</summary>

- **Testing:** a question whose answer is "measure", and a frequent cause of field resets.
- **Strong answer:** estimate from the call tree, the worst-case nesting, local buffer sizes and the context pushed by interrupts and the FPU — tools can compute worst-case stack depth from the binary, and the linker map gives static use. Then measure: fill each stack with a known pattern at start-up and report the high-water mark in telemetry over long runs and worst-case paths. Add safety nets: a guard region or MPU region after each stack so an overflow faults immediately and deterministically rather than silently corrupting the neighbouring task's data; the RTOS's stack-overflow hook enabled in development; and a fault handler that records the faulting task, program counter and stack pointer to non-volatile memory for post-mortem. Avoid the common cause: large local buffers and recursion; move them to static or pool storage. Report the high-water mark in field telemetry, so you see the margin shrinking across releases instead of discovering it from a reset.
- **Common mistakes:** doubling the stack until it stops crashing; no guard region, so the symptom appears in an unrelated task.
- **Follow-ups:** the crash happens only when the radio and the display are both active. Why would that be?
</details>

**Q15 · Mid · Design a watchdog that actually catches a hung task, not just a hung main loop.**

<details><summary>Answer guide</summary>

- **Testing:** failure containment design.
- **Strong answer:** a single kick from the idle loop proves almost nothing: it will keep kicking while a critical task is blocked forever. Use a supervised scheme — each monitored task reports progress to a watchdog manager task (setting its flag or incrementing a counter at a rate derived from its period), and the manager kicks the hardware watchdog only if every task has reported within its own deadline. Choose the hardware watchdog deliberately: independent clock source so it survives a PLL failure, a window mode where kicking too early is also a fault, and a timeout short enough to meet the product's safety or availability requirement. Then make the reset useful: record the reason (watchdog versus power-on versus brown-out), which task failed to report, and a minimal context, into non-volatile storage; count resets in telemetry; and enter a safe or degraded mode after repeated resets rather than looping forever. Test it: deliberately hang each task in a test build and confirm the reset happens, the reason is recorded, and the device recovers — including mid-write to flash.
- **Common mistakes:** kicking the watchdog from a timer interrupt, which keeps running while everything else is dead; a watchdog disabled in production "because it was resetting".
- **Follow-ups:** the device resets in a loop in the field. How do you ship a recovery?
</details>

### Power

**Q16 · Mid · A sensor must run five years on a coin cell, waking to measure every minute and send over BLE every 15 minutes. How do you budget and prove it?**

<details><summary>Answer guide</summary>

- **Testing:** power engineering, the skill that is hardest to fake and hardest to automate.
- **Strong answer:** build an energy ledger per cycle rather than a current figure: for each state (deep sleep, wake and measure, radio transmit, flash write) record measured current and duration, multiply, sum over an hour, and compare with the usable battery capacity after derating for self-discharge, temperature and the cell's inability to deliver peak radio current (coin cells sag badly, which is why a bulk capacitor is often required). Then find where the energy really goes: usually sleep current, because 20 µA of leakage over five years dwarfs the radio bursts, and the leak is typically a peripheral left clocked, a pull-up fighting a driven pin, a sensor not put into standby, a floating input, or a debug interface left enabled. Measure with an instrument that resolves microamps and microseconds (a source-measure unit or a dedicated power analyser), not a multimeter, and measure the shipping configuration, not the debug build. Reduce by design: longer sleep, lower transmit power and fewer connection events, batching samples, a lower clock while active, DMA so the core sleeps during transfers, and no logging over UART. The published evidence supports measurement-led work: model-suggested changes cut one nRF52 program's current by over 740× to 12.2 µA, but only because the authors measured ([arXiv 2307.03817](https://arxiv.org/abs/2307.03817)). Finally, prove it empirically with a multi-week run and extrapolate from measured consumption, and state the temperature assumption.
- **Common mistakes:** a budget built from datasheet typicals; measuring with the debugger attached.
- **Follow-ups:** the device dies after 14 months in the field. Where do you look first?
</details>

### Electronics and interfacing

**Q17 · NG · From a schematic fragment: why does this I2C bus need pull-ups, why can this GPIO not drive the motor, and what are the small capacitors near the chip for?**

<details><summary>Answer guide</summary>

- **Testing:** enough electronics to debug the boundary between code and board.
- **Strong answer:** I2C drivers are open-drain: a device can pull the line low but not drive it high, so pull-up resistors provide the high level, and their value trades rise time (with bus capacitance) against current — too large and the edges are slow at 400 kHz, too small and devices cannot pull low enough. A GPIO can source only a few milliamps at the logic supply, while a motor needs orders of magnitude more and generates inductive kickback that would destroy the pin, so you need a driver stage (transistor or MOSFET with a gate resistor, or a motor driver IC), a flyback path for the inductive energy, and usually a separate supply with grounds joined at one point. The small capacitors are decoupling: they supply the instantaneous current the chip draws when it switches, close to the pin, because the supply trace's inductance cannot. Add the adjacent facts that cause real bugs: logic-level mismatch between a 3.3 V core and a 5 V sensor needs a level shifter or an open-drain arrangement; floating inputs cause spurious interrupts and leakage; and a long I2C run needs lower speed or a different bus.
- **Common mistakes:** adding software delays to fix an electrical problem; sharing a ground plane carelessly and blaming noise on the firmware.
- **Follow-ups:** the bus works at 100 kHz and fails at 400 kHz. What would you measure?
</details>

**Q18 · Mid · The I2C bus occasionally locks up and stays locked until a power cycle. Explain and fix.**

<details><summary>Answer guide</summary>

- **Testing:** a real, common field failure with a known mechanism.
- **Strong answer:** the usual mechanism: the master is reset or interrupted mid-transaction while a slave is driving the data line low for an acknowledge or a data bit; after the reset the master sees the line held low and cannot generate a start condition, so the bus is stuck. Diagnose with a logic analyser on both lines plus the reset signal, and check whether the line is held by a slave or by a board fault. Recovery in firmware: detect the stuck condition at initialisation and after errors, then release the slave by clocking up to nine pulses on the clock line with the data line released, followed by a stop condition, re-initialising the peripheral, and — if that fails — power-cycling the sensor through a load switch, which is why a controllable supply pin to each sensor is worth a board revision. Prevent recurrence with timeouts on every transaction (never an unbounded wait on a hardware flag), a defined error path in the driver, a bus mutex so two tasks cannot interleave transactions, watchdog-resettable state, and telemetry counting bus errors so the fleet tells you how often it happens. Note the other causes to rule out: clock stretching the master does not support, a slave with an address conflict, marginal pull-ups, and noise on a long run.
- **Common mistakes:** a retry loop with no bus recovery; treating a 0xFF read as a sensor failure and replacing hardware.
- **Follow-ups:** how would you reproduce this on the bench?
</details>

### Connectivity and fleets

**Q19 · Mid · Choose the radio for 20,000 cold-chain loggers in trucks and warehouses across India, and justify it.**

<details><summary>Answer guide</summary>

- **Testing:** connectivity trade-offs tied to a real deployment.
- **Strong answer:** start from requirements: how fresh the data must be (a temperature excursion that matters in minutes rules out daily batch upload), payload size, battery life, whether the device moves between unknown sites, who owns the gateway, and the cost per device per year. Then compare honestly — cellular LPWAN (LTE-M or NB-IoT) gives wide coverage and no gateway to own, at the cost of a SIM, data plan and higher transmit energy; LoRaWAN is excellent for low-rate, long-range telemetry in a site you control, but needs gateways and has duty-cycle and payload limits; BLE is cheapest per device but needs a phone or gateway in range, which suits warehouse scanning and not a moving truck; Wi-Fi suits mains-powered warehouse units and is unusable on a battery in transit. For this case a realistic answer is hybrid: cellular LPWAN on the truck units with store-and-forward through an outage, BLE for the dense in-warehouse pallet tags backhauled by mains-powered gateways. Then design for the real constraint — intermittent connectivity — with local buffering sized for the longest expected outage, timestamped records, deduplication on reconnect, and an explicit answer for the device whose radio module is not certified for the market. Say what you would prototype and measure before committing: coverage on the actual routes, energy per message, and the failure behaviour.
- **Common mistakes:** choosing by datasheet range figures; no store-and-forward.
- **Follow-ups:** a truck spends six hours in a metal warehouse with no signal. What does the device do?
</details>

**Q20 · Mid · Design the telemetry path for 50,000 devices with intermittent connectivity.**

<details><summary>Answer guide</summary>

- **Testing:** IoT system design, device and cloud together.
- **Strong answer:** on the device: a local ring buffer or file in non-volatile storage holding records with device-side timestamps and a monotonic sequence number, so loss and duplication are both detectable; batching sized to the radio's energy profile; compact encoding (CBOR or a binary schema, not verbose JSON) because bytes are energy; back-off with jitter on reconnect, because 50,000 devices reconnecting after an outage is a self-inflicted denial of service. On the wire: MQTT over TLS with mutual authentication and per-device credentials ([OASIS MQTT v5.0](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html)), chosen quality-of-service level matched to the data (telemetry can be at-most-once; alarms cannot), a topic design that namespaces by tenant and device, and a separate channel for commands with acknowledgement; CoAP over DTLS ([RFC 7252](https://www.rfc-editor.org/rfc/rfc7252.html)) or LwM2M where the constraint is tighter and device management matters. In the cloud: idempotent ingestion keyed on device plus sequence number, a device registry with per-device identity and revocation, last-will messages and heartbeat-based liveness, a shadow or desired-state document for configuration, and dead-letter handling. Operations: fleet-level dashboards (connection rate, battery distribution, reset reasons, firmware version spread), staged configuration rollout, and a hard rule that a cloud outage must never brick or spin a device.
- **Common mistakes:** cloud timestamps as the record time; per-sample publishes that flatten the battery; one shared credential for the fleet.
- **Follow-ups:** devices report temperatures from 1970. What happened, and how do you handle it?
</details>

**Q21 · Mid · Design an over-the-air update that survives a power cut in the middle of the update.**

<details><summary>Answer guide</summary>

- **Testing:** the single most important design question for connected devices.
- **Strong answer:** never write over the running image. Use two slots (A/B) or a staging area: download to the inactive slot, verify the whole image before it is eligible (length, hash, and a signature checked against a public key in immutable storage), then flip a boot pointer in an atomic, power-fail-safe way; the bootloader validates the signature on every boot and falls back to the previous slot if validation or the post-boot health check fails. Add anti-rollback with a monotonic version counter so an attacker cannot install an older, vulnerable image, and confirmation from the application ("I booted and connected") before the new image is marked good, with automatic revert otherwise. Then the fleet layer: staged rollout with a canary cohort, a halt condition driven by crash and connectivity telemetry, resumable downloads with range requests, delta updates if bandwidth is metered, a rule never to update a device that is on low battery or mid-operation, and a documented recovery path for a device that bricks. Standards and law to name: the SUIT firmware-update architecture ([RFC 9019](https://www.rfc-editor.org/rfc/rfc9019.html)), the ETSI EN 303 645 consumer-IoT baseline ([ETSI](https://www.etsi.org/deliver/etsi_en/303600_303699/303645/)), India's TEC Code of Practice for Securing Consumer IoT, and the EU Cyber Resilience Act, whose reporting obligations apply from 11 September 2026 and main obligations from 11 December 2027 ([European Commission](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act)).
- **Common mistakes:** verifying the signature after flashing over the running image; no rollback-protection counter; no canary cohort.
- **Follow-ups:** 300 devices fail to come back after an update. What is your first action?
</details>

### Embedded Linux

**Q22 · Mid · Walk the boot chain of a custom Linux board and say where each stage usually fails.**

<details><summary>Answer guide</summary>

- **Testing:** systems knowledge for BSP and Linux device roles.
- **Strong answer:** boot ROM selects a boot source from strapping pins and loads a first-stage loader; the loader initialises DRAM and clocks and loads U-Boot (or equivalent); U-Boot initialises storage and network, loads the kernel, the device tree and any initramfs, and passes the kernel command line; the kernel probes drivers from the device tree, mounts the root filesystem and starts init. Failure points in order: wrong boot straps or a corrupt loader (symptom: nothing on the serial console at all, which is why a serial console is the first thing you solder); DRAM timing (symptom: random early crashes); device-tree errors, which are the most common cause of a board that boots to a kernel but has no working peripheral; a root filesystem that is not found or has the wrong type; and a kernel that panics in a driver probe. Debug with the serial console as the primary instrument, early kernel printing, a JTAG probe for the pre-console stages, and bisecting the device tree. For production, mention a verified boot chain, read-only root with an overlay for mutable data, A/B root filesystem updates, Yocto or Buildroot for reproducible images, and boot-time budgeting if the product must be usable in a second.
- **Common mistakes:** debugging a device-tree problem by changing driver code; no serial console designed into the board.
- **Follow-ups:** the board boots from SD but not from eMMC. What do you check?
</details>

### Edge AI

**Q23 · Mid · Fit a keyword-spotting model into a microcontroller with 256 KB RAM. What do you measure?**

<details><summary>Answer guide</summary>

- **Testing:** on-device ML as a firmware discipline.
- **Strong answer:** start from the device budget, not the model: flash for weights, RAM for the activation arena plus your audio buffers and the rest of the firmware, cycles per inference against the audio frame rate, and energy per inference against the battery budget. Then work the model down: a small architecture designed for the task, 8-bit integer quantisation (post-training with a representative calibration set, or quantisation-aware training if accuracy drops too far), operator set restricted to what the runtime supports — LiteRT for Microcontrollers fits its core in 16 KB on a Cortex-M3 ([Google](https://developers.google.com/edge/litert/microcontrollers/overview)) — and a static arena sized and checked at build time. Measure four things on the real device, not in a notebook: accuracy on held-out data recorded through the actual microphone and enclosure (not on clean public audio), the operating point (false accepts per hour versus misses, which is the metric a product owner cares about), latency and cycles per inference, and current. Keep the pipeline honest: the feature extraction (windowing, spectrogram) must be bit-identical between training and firmware, which is where most accuracy collapses. Compare against MLPerf Tiny tasks for sanity ([MLCommons](https://mlcommons.org/benchmarks/inference-tiny/)), and keep a plan for updating the model like firmware (Q21).
- **Common mistakes:** reporting notebook accuracy; quantising without re-measuring the operating point; forgetting the arena is RAM the rest of the firmware also needs.
- **Follow-ups:** accuracy is fine in the lab and poor in the customer's factory. What do you investigate?
</details>

### Device security

**Q24 · Mid · Design the trust chain for a device that must stay secure for ten years.**

<details><summary>Answer guide</summary>

- **Testing:** device security architecture, defensively.
- **Strong answer:** an immutable root of trust in ROM or write-protected flash verifies the bootloader's signature; the bootloader verifies the application; keys live in protected storage or a secure element, never in a repository or a shared image; each device gets a unique identity provisioned in manufacturing (ideally a key generated on the device so the private key never exists elsewhere), with the provisioning station itself treated as a high-value system. Then the lifecycle: signed updates with rollback protection (Q21), debug interfaces locked in production with a documented, authenticated re-enable path for returns, no default or shared credentials, encrypted and authenticated communications with certificate validation that actually checks the chain, and a defined response when a key or a firmware version must be revoked across the fleet. Over ten years you also need crypto agility (algorithms configurable, room for larger keys and signatures), a vulnerability-handling process with a published contact and disclosure policy, and compliance evidence: ETSI EN 303 645 as the consumer baseline, India's TEC 31318:2021 Code of Practice aligned to it, and the EU Cyber Resilience Act's obligations. Close with the honest part: name what you are *not* defending against (an attacker with the device on a bench and unlimited time) and what the architecture contains instead — one compromised device must not compromise the fleet, so no shared secrets and no fleet-wide keys.
- **Common mistakes:** one signing key and one shared device credential for the whole product line; leaving debug access open "for field support".
- **Follow-ups:** a signing key may have been exposed. What is your plan?
</details>

### Debugging scenarios

**Q25 · Mid · "Devices reset in the field roughly once a week." You cannot reproduce it on the bench. Plan.**

<details><summary>Answer guide</summary>

- **Testing:** the field-failure round, where senior candidates separate themselves.
- **Strong answer:** make the device tell you. First, record and report the reset reason the hardware already knows (power-on, brown-out, watchdog, software, fault) plus a fault record (faulting program counter, stack pointer, task name, uptime, stack high-water marks, peak current if measurable) in non-volatile storage, and get it into telemetry. The distribution of reset reasons immediately splits the hypothesis space: brown-out points at power or battery under load; watchdog at a hung task or a deadlock; hard fault at a memory bug; power-on at an external supply or a physical connection. Then correlate with what differs from the bench: time of day, temperature, radio activity, firmware version, hardware revision, site, battery age. Build a reproduction attempt from the correlation rather than guessing — stress the suspected path (continuous radio transmission with a weak battery, temperature chamber cycles, deliberately noisy supply), and run a soak fleet with instrumentation. Keep an evidence log, and say what you would do if telemetry is impossible: a logging build on a small cohort, a GPIO heartbeat to a data logger, or returning a failed unit for bench analysis with the state preserved. Finish with the discipline point: once per week over 20,000 devices is thousands of events, so the data exists; the job is to capture it.
- **Common mistakes:** changing code and shipping it as a hypothesis; disabling the watchdog so resets stop.
- **Follow-ups:** all resets are brown-out, concentrated at 06:00 local time. What is your next question?
</details>

**Q26 · Mid · "The I2C sensor starts returning 0xFF after a few hours of running." Plan.**

<details><summary>Answer guide</summary>

- **Testing:** narrowing a drift-over-time fault to a layer.
- **Strong answer:** 0xFF usually means "nothing drove the bus", so first decide whether the problem is electrical, protocol or firmware state. Instrument: a logic analyser capture around the failing read, triggered on the error, to see whether the transaction happens at all, whether the slave acknowledges, and whether the lines are stuck (Q18). In parallel, bisect by time and by activity: does it fail after a fixed time, a fixed number of reads, or after another subsystem does something (radio transmit, flash write, display refresh)? Check the firmware-state hypotheses: a counter or index overflowing, a buffer growing, a mutex leaked so a timeout path never releases the bus, an interrupt lost, stack creeping (Q14), or a self-heating sensor going out of range. Check the electrical ones: supply sag during radio bursts, temperature drift, marginal pull-ups, a connector. Then confirm with a controlled experiment that *changes one thing* — run with the radio disabled, or with the read rate halved — rather than applying a fix. When you find it, add the two deliverables that stop it coming back: a driver that returns errors with timeouts and bus recovery instead of returning 0xFF as data, and a telemetry counter so the fleet reports bus errors.
- **Common mistakes:** treating 0xFF as a valid reading; replacing the sensor; fixing it with a periodic reinitialisation and never finding the cause.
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

- **Testing:** finding what a plausible-looking generated driver gets wrong, which is exactly how AI-on rounds are scored here.
- **Strong answer:** (1) No return value is checked on any I2C call: a failed transaction returns stale or uninitialised bytes as a temperature. (2) No timeout anywhere, so a stuck bus blocks this task forever (Q18) — and if this runs in an ISR it blocks the system. (3) The sensor value is signed and typically 12 or 13 bits left-aligned in the register pair; the code treats the bytes as unsigned, so every negative temperature reads as a large positive number. The sign must be extended into an `int16_t` before scaling, and division of a negative integer truncates towards zero, which also biases the result. (4) The shift and scale are magic numbers with no comment and no reference to the datasheet's format, and the function returns whole degrees, silently discarding the resolution the sensor provides. (5) `rx` is a shared global, so two tasks calling this corrupt each other; it should be a local, and the bus needs a mutex. (6) `volatile` on `rx` is the wrong tool and does nothing useful unless DMA writes it, in which case cache and ownership handling are missing (Q10). (7) Many sensors need a repeated start rather than stop-then-start between the register write and the read; a stop here can abort the read on some parts. (8) No initialisation check, no device-ID verification, no range or plausibility check on the result. Rewrite: a function returning a status code with the value through an out-parameter, local buffer, bus mutex, per-transaction timeout with bus recovery, explicit sign extension and fixed-point scaling in milli-degrees, named register and format constants, and unit tests over captured frames including the negative-temperature and NACK cases.
- **Common mistakes:** commenting on style and missing the sign-extension bug and the missing error handling, which are the two that reach the field.
- **Follow-ups:** write the test that proves the negative-temperature path is correct without the sensor attached.
</details>

**Q28 · Mid · Tell me about the hardest bug you found, and how you worked with the hardware team.**

<details><summary>Answer guide</summary>

- **Testing:** evidence-led collaboration across the software–hardware line, which is most of the job.
- **Strong answer:** the symptom and why it was hard (intermittent, field-only, or spanning both domains); how you bounded it before accusing anyone — the measurement that proved the bug was in the code, the clock, the supply or the board, which is the skill the question is really about; what instrument gave you the answer (oscilloscope, logic analyser, power analyser, trace, a bisect); how you presented it to the hardware or test team (a captured waveform and a reproducible procedure, not an opinion); the fix, including whether it was a board change, a firmware workaround or both, and what the trade-off was; and what you added so the next occurrence is detected automatically (a telemetry counter, a production test, a driver error path). Strong candidates also say what they got wrong on the way and how much time the wrong hypothesis cost.
- **Common mistakes:** a story that ends at "it was a hardware issue"; no measurement, only reasoning.
- **Follow-ups:** the hardware team disagrees with your diagnosis. What do you do next?
</details>

## Sources

Checked October 2026.

- Evidence on AI tools in embedded work: Xu et al., *EmbedAgent: Benchmarking Large Language Models in Embedded System Development* (arXiv 2506.11003; ICSE 2026) https://arxiv.org/abs/2506.11003 ; Englhardt et al., *Exploring and Characterizing Large Language Models for Embedded System Development and Debugging* (arXiv 2307.03817, 2023) https://arxiv.org/abs/2307.03817
- RTOS and runtime documentation: FreeRTOS https://www.freertos.org/ ; Zephyr Project https://docs.zephyrproject.org/latest/ ; LiteRT for Microcontrollers https://developers.google.com/edge/litert/microcontrollers/overview ; MLCommons MLPerf Tiny https://mlcommons.org/benchmarks/inference-tiny/
- Protocols: OASIS *MQTT Version 5.0* https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html ; [RFC 7252](https://www.rfc-editor.org/rfc/rfc7252.html) CoAP; [RFC 9019](https://www.rfc-editor.org/rfc/rfc9019.html) *A Firmware Update Architecture for Internet of Things* (SUIT).
- Device security and regulation: ETSI EN 303 645 (consumer IoT baseline, v3.1.3, Sep 2024) https://www.etsi.org/deliver/etsi_en/303600_303699/303645/ ; European Commission, Cyber Resilience Act https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act ; TEC (India), Code of Practice for Securing Consumer IoT, TEC 31318:2021, presented at the ETSI Security Conference 2023 https://docbox.etsi.org/Workshop/2023/10_ETSISECURITYCONFERENCE/D13_REGULATION/TEC_Kumar.pdf
- Standards and guidelines cited by title: MISRA C:2012 (coding guidelines for critical systems); ISO 26262 (road-vehicle functional safety); IEC 61508 (functional safety of electrical/electronic systems); IEC 62304 (medical device software).
- Simulation and lab tooling: Wokwi https://docs.wokwi.com/ ; Antmicro Renode https://antmicro.com/platforms/renode/ ; QEMU https://www.qemu.org/docs/master/
- Reference reading: Elecia White, *Making Embedded Systems* (2nd edition, O'Reilly, 2024); Jack Ganssle, *The Art of Designing Embedded Systems* (2nd edition, Newnes, 2008). The 1997 Mars Pathfinder priority-inversion incident is cited from the account published by the mission's flight-software lead (no stable URL given deliberately).
- Loop structure: [EMB role page](../../01_market_map/roles/EMB_embedded_systems_iot.md) and [Embedded Systems and IoT major, section 8](../../../03_majors/embedded_systems_iot/README.md#8-the-interview-loop); company AI policies: [section README](../README.md#6-company-policies-allowed-required-or-banned).

_Last reviewed: 2026-10_
