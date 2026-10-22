# CSG · Computer Science (Theory, Systems, Research): interview question bank

| Role and market | Levels | Practise with | Score with |
|---|---|---|---|
| [CSG role page](../../01_market_map/roles/CSG_computer_science_general.md) · [Computer Science major](../../../03_majors/computer_science_general/README.md) | NG → Mid → Sr | [Mock kit 4.1](../how_to_run_a_mock_with_any_llm.md#41-coding-ai-off-45-minutes) · [Kit 4.3 system design](../how_to_run_a_mock_with_any_llm.md#43-system-design-60-minutes) · [Day 2 simulation](../simulation_days.md#2-day-2-backend-engineer-sde-2-mid-level) | [Rubrics](../rubrics.md), especially sections 2, 4, 7 and 8 |

This bank covers the loops that hire for depth rather than for a product stack: research engineer and research scientist in industry labs, compiler and ML-compiler engineer, distributed-systems and database-kernel engineer, formal-methods and verification engineer, graphics engineer, quantum software engineer, cryptography engineer, HCI researcher, and graduate-school interviews. The common thread is that the interviewer will push until you reach the edge of what you can justify, and then watch what you do there.

Two facts shape these loops in 2026. Machines are now genuinely useful at exploration — FunSearch produced new mathematical constructions by searching programs against an automatic scorer ([*Nature*, Dec 2023](https://www.nature.com/articles/s41586-023-06924-6)), and AlphaProof reached one point below gold at IMO 2024 with proofs checked in Lean ([*Nature*, Nov 2025](https://www.nature.com/articles/s41586-025-09833-y)). They remain weak at the parts that require stating the problem correctly: the best of 30 language models wrote semantically correct TLA+ specifications from natural language 8.6% of the time ([arXiv 2606.05792](https://arxiv.org/abs/2606.05792)), and on 77 classical algorithms with identical contracts the best verified-code rates were 40.3% in Dafny, 24.7% in Verus and 7.8% in Lean ([AlgoVeri, arXiv 2602.09464](https://arxiv.org/abs/2602.09464)). Interviews now test specification, measurement and checking more than they test code you could have generated.

## 1. The typical loop

| Round | Duration | What it tests | AI policy you may meet | Mock brief |
|---|---|---|---|---|
| Evidence screen | 30–45 min | A paper, reproduction, merged contribution or competition result you can defend in detail | AI-off conversation | Kit 4.12 |
| Coding | 45–60 min | Algorithms with proofs of correctness and complexity; clean code | AI-off, frequently on paper or a whiteboard ([README §7](../README.md#7-the-return-of-in-person-rounds)) | Kit 4.1 |
| Theory depth | 45–60 min | Reductions, hardness, randomisation, approximation, information-theoretic arguments | AI-off | Kit 4.1 with a theory question |
| Systems deep dive | 45–60 min | Consensus under partition, isolation levels, SSA and optimisation, memory models, GPU pipelines | AI-off | Kit 4.3 |
| Design or specification round | 45–60 min | Design a protocol, a compiler pass or a storage component and state its invariants | AI-off | Kit 4.3 |
| Research talk or job talk | 45–60 min | Problem selection, method, honest limitations, next steps | AI-off | Kit 4.12 |
| Behavioural and team matching | 45 min | Collaboration, negative results, giving and taking review | AI-off | Kit 4.11 |

**Level differences.** NG and research intern: coding plus one depth area; a public reproduction or a merged pull request carries the screen. Mid: the systems or theory deep dive plus a specification or design round. Sr and staff: setting a direction others follow, reviewing proofs and designs, and deciding which claims to trust.

**Graduate-school route.** In India, GATE is the main entrance to MTech, MS (Research) and many PhD programmes at the IITs and IISc, with department-run written tests and interviews on top; TIFR and CMI run their own examinations; PMRF offers a direct PhD route ([Computer Science major, section 9](../../../03_majors/computer_science_general/README.md)). Admission interviews resemble the theory and systems rounds below, plus a discussion of your undergraduate project.

## 2. How to use this bank

Answer aloud with a timer and, for the coding and proof questions, on paper — in-person rounds with no autocomplete are back at several large employers ([README §7](../README.md#7-the-return-of-in-person-rounds)). Run any question as a mock by adding `QUESTION: <text>` to the matching brief in the [mock kit](../how_to_run_a_mock_with_any_llm.md). Tags show the lowest level at which a question is common. Where the curriculum prepares each cluster:

| Cluster | Courses |
|---|---|
| Algorithms, randomisation, approximation, hardness | [CSG301](../../../03_majors/computer_science_general/year_3/CSG301_advanced_algorithms/README.md) |
| Compilers, IRs, optimisation, code generation | [CSG302](../../../03_majors/computer_science_general/year_3/CSG302_compiler_construction/README.md) |
| Consensus, replication, consistency, transactions | [CSG303](../../../03_majors/computer_science_general/year_3/CSG303_distributed_systems_ii_consensus_replication/README.md) |
| Graphics and rendering | [CSG304](../../../03_majors/computer_science_general/year_3/CSG304_computer_graphics/README.md) |
| Human–computer interaction and user studies | [CSG305](../../../03_majors/computer_science_general/year_3/CSG305_human_computer_interaction/README.md) |
| Formal methods, model checking, verification | [CSG401](../../../03_majors/computer_science_general/year_4/CSG401_formal_methods_and_program_verification/README.md) |
| Complexity and theoretical cryptography | [CSG402](../../../03_majors/computer_science_general/year_4/CSG402_complexity_theory_and_theoretical_cryptography/README.md) |
| Quantum algorithms and error correction | [CSG403](../../../03_majors/computer_science_general/year_4/CSG403_quantum_computing_for_computer_scientists/README.md) |
| Type systems and language theory | [CSG404](../../../03_majors/computer_science_general/year_4/CSG404_programming_language_theory_and_type_systems/README.md) |
| Research practice, AI for mathematics and science | [CSG501](../../../03_majors/computer_science_general/year_5/CSG501_frontier_seminar_ai_for_mathematics_science/README.md) |

## 3. Questions

### Algorithms with proofs

**Q1 · NG · Prove it, then code it.** Given `n` intervals, find the minimum number of points that stab every interval.

<details><summary>Answer guide</summary>

- **Testing:** a greedy algorithm *with* an exchange argument, which is what separates this loop from a product coding round.
- **Strong answer:** sort by right endpoint; sweep, and whenever the current interval is not yet stabbed, place a point at its right endpoint. O(n log n). Prove optimality by exchange: any optimal solution's first point can be moved to the first interval's right endpoint without stabbing fewer intervals, then induct on the remaining intervals. State the invariant you maintain in the loop. Test degenerate cases: identical intervals, zero-length intervals, nesting, and whether endpoints are closed.
- **Common mistakes:** sorting by left endpoint or by length; asserting greedy correctness without an argument; no invariant.
- **Follow-ups:** each interval needs two points; does the greedy generalise? Give a weighted version and say why greedy fails.
</details>

**Q2 · Mid · Randomisation.** Estimate the number of distinct elements in a stream of 10 billion items using kilobytes of memory, and bound the error.

<details><summary>Answer guide</summary>

- **Testing:** sketching plus an analysis you can actually carry out.
- **Strong answer:** hash each item to a uniform value and track an order statistic — the classic idea is to use the position of the leftmost one-bit and average across registers with a harmonic mean, which is HyperLogLog, giving relative error on the order of 1/√m with m registers ([Flajolet et al., 2007](https://dmtcs.episciences.org/3545)). Show where the estimate comes from: with `d` distinct values uniformly hashed, the expected maximum rank behaves like log₂ d. Discuss the bias correction for small cardinalities, the mergeability of sketches (which is why distributed counting uses them), and the fact that the guarantee is probabilistic, so a single run can be off.
- **Common mistakes:** describing a Bloom filter; claiming a deterministic bound; ignoring hash quality.
- **Follow-ups:** you also need the count over the last hour only; what changes? How would you test a sketch implementation?
</details>

**Q3 · Mid · Hardness.** Show that a scheduling problem you have not seen before is NP-hard, and say what you do next in practice.

<details><summary>Answer guide</summary>

- **Testing:** the reduction skill, and the engineering judgement that follows it.
- **Strong answer:** pick a known hard problem whose structure matches (3-SAT, vertex cover, partition, 3-dimensional matching), build a polynomial-time mapping, and prove both directions of the equivalence — most candidates forget the "only if". State the decision version first. Then move to practice: approximation with a proved ratio, a fixed-parameter-tractable algorithm when a parameter is small, integer programming or SAT/SMT solvers which are routinely fast on structured instances, or a heuristic with measured quality against an exact solver on small cases. Say which you would try first and how you would measure it.
- **Common mistakes:** reducing in the wrong direction; a mapping that is not polynomial; stopping at "it is NP-hard, so nothing can be done".
- **Follow-ups:** prove a 2-approximation for a variant. What makes real instances easy?
</details>

**Q4 · Mid · Amortised analysis.** Explain why a dynamic array's push is O(1) amortised, and give a case where amortised bounds are the wrong guarantee.

<details><summary>Answer guide</summary>

- **Testing:** precise complexity vocabulary.
- **Strong answer:** with doubling, the total copying work over n pushes is a geometric series bounded by 2n, so the average per operation is constant; present it with the accounting or potential method rather than hand-waving. Growth by a constant *amount* instead of a factor gives O(n) amortised. Where it is the wrong guarantee: latency-sensitive systems, where a single O(n) resize blows a p99 budget, and real-time systems with hard deadlines — hence incremental or deamortised structures, and why garbage-collector pauses are the same problem in another dress. Mention that amortised is not expected: the former is worst-case over a sequence, the latter is over randomness.
- **Common mistakes:** conflating amortised with average-case; no argument, just the result.
- **Follow-ups:** how would you deamortise the resize? What does shrinking do to the bound?
</details>

### Compilers and languages

**Q5 · Mid · SSA.** What is static single assignment, and why does it make optimisations easier?

<details><summary>Answer guide</summary>

- **Testing:** compiler fundamentals, asked in every compiler loop.
- **Strong answer:** every variable is assigned exactly once, so each use has a unique definition and def-use chains are explicit; φ-nodes at control-flow merges select the value from the incoming edge. This makes constant propagation, dead-code elimination, global value numbering and sparse conditional constant propagation local and cheap, because the data-flow problem no longer needs to track which assignment reached a use. Construction uses dominance frontiers to place φ-nodes minimally ([Cytron et al., TOPLAS 1991](https://doi.org/10.1145/115372.115320)), and leaving SSA requires φ-elimination with care about parallel copies and the lost-copy problem. Mention that memory is usually not in SSA form, which is why alias analysis still matters.
- **Common mistakes:** "it renames variables" with no consequence stated; no mention of dominance or φ-elimination.
- **Follow-ups:** show how SSA makes constant propagation across a loop easy. What breaks with exceptions?
</details>

**Q6 · Mid · Register allocation.** You have 16 registers and a function needing 40 live values. What happens?

<details><summary>Answer guide</summary>

- **Testing:** depth on a classic NP-hard compiler problem.
- **Strong answer:** build the interference graph from live ranges and colour it; graph colouring is NP-hard in general, so compilers use Chaitin-style simplify/spill heuristics or linear-scan allocation when compile time matters (JITs). When colouring fails, spill: choose the victim by a cost model (spill cost divided by degree), insert loads and stores, split live ranges to reduce interference, and rematerialise cheap values instead of spilling them. Pre-coloured nodes handle calling conventions and fixed registers; coalescing removes copies but can make the graph harder to colour, so conservative coalescing is used. Mention that spilling in a loop body is far more expensive than outside, so loop depth belongs in the cost model.
- **Common mistakes:** "it spills to the stack" with no mechanism; forgetting calling conventions.
- **Follow-ups:** how do you test an allocator? Why might a JIT prefer linear scan despite worse code?
</details>

**Q7 · Mid · Test a compiler.** How would you find bugs in an optimiser you did not write?

<details><summary>Answer guide</summary>

- **Testing:** verification thinking applied to tools.
- **Strong answer:** differential and metamorphic testing: generate random programs with no undefined behaviour and compare outputs across optimisation levels and against another compiler — the approach that found hundreds of bugs in production C compilers ([Yang et al., *Finding and Understanding Bugs in C Compilers*, PLDI 2011](https://doi.org/10.1145/1993498.1993532)). Add equivalence-modulo-inputs testing (mutate dead code paths, which must not change behaviour), translation validation on individual passes, sanitisers, and automatic test-case reduction so a failure becomes a minimal reproducer. Beyond testing, a formally verified compiler is possible for a realistic language ([Leroy, *Formal verification of a realistic compiler*, CACM 2009](https://doi.org/10.1145/1538788.1538814)), which is the strongest form of the answer and worth naming.
- **Common mistakes:** "write more unit tests"; generating programs with undefined behaviour and reporting false bugs.
- **Follow-ups:** your generator finds a miscompilation; how do you reduce it to 20 lines automatically?
</details>

**Q8 · Mid · Type soundness.** What does "well-typed programs do not go wrong" mean, and how is it proved?

<details><summary>Answer guide</summary>

- **Testing:** language-theory literacy (CSG404 territory).
- **Strong answer:** soundness is usually proved as progress (a well-typed term is either a value or can take a step) plus preservation (a step keeps the type), giving by induction that evaluation never reaches a stuck state. Define "wrong" precisely: stuck states excluding intended runtime errors such as division by zero, which are modelled explicitly. Mention substitution and canonical-forms lemmas as the working parts, what changes with mutable references (a store typing) and with polymorphism (the value restriction), and that the theorem says nothing about termination or about behaviour outside the modelled language, which is why `unsafe` escapes and foreign calls void the guarantee. Mechanising such a proof is a standard exercise in Lean or Rocq.
- **Common mistakes:** quoting the slogan with no theorem; claiming types prevent all errors.
- **Follow-ups:** add exceptions to the language; what must you change in the proof?
</details>

### Distributed systems

**Q9 · Mid · Raft under partition.** A five-node cluster splits 3–2. What happens, and what can the minority serve?

<details><summary>Answer guide</summary>

- **Testing:** consensus mechanics, not slogans.
- **Strong answer:** the majority side elects or keeps a leader and continues committing, since commitment requires a quorum; the minority cannot elect a leader and cannot commit, and its stale leader must step down once it fails to reach a quorum on heartbeats, so writes fail. Reads are the subtle part: a stale leader can serve a stale read unless reads go through a quorum, a read-index with a confirmed heartbeat, or leader leases. On healing, the minority's uncommitted entries are overwritten by the leader's log, using the term and index checks in the append-entries consistency rule ([Ongaro and Ousterhout, *In Search of an Understandable Consensus Algorithm*, USENIX ATC 2014](https://raft.github.io/raft.pdf)). Name the impossibility behind it: no deterministic consensus protocol can guarantee termination in an asynchronous system with even one faulty process ([Fischer, Lynch and Paterson, JACM 1985](https://doi.org/10.1145/3149.214121)), which is why Raft guarantees safety always and liveness only when a quorum can communicate.
- **Common mistakes:** "it just works"; letting the minority serve linearizable reads; invoking CAP as the whole answer.
- **Follow-ups:** a client's request was committed but the response was lost; what must the client do, and what must the server support?
</details>

**Q10 · Mid · Isolation levels.** Explain snapshot isolation and the anomaly it still allows.

<details><summary>Answer guide</summary>

- **Testing:** transactional precision, a database-kernel staple.
- **Strong answer:** each transaction reads a consistent snapshot as of its start and commits only if no concurrent transaction wrote the same rows, so it avoids dirty reads, non-repeatable reads and lost updates, and readers never block writers. It still permits write skew: two transactions read an overlapping set, each updates a *different* row, and together they break a constraint neither violated alone (the classic on-call example — both doctors sign out because each sees the other on duty). Fixes: serializable snapshot isolation, which aborts dangerous read-write dependency cycles, explicit predicate locking or `SELECT ... FOR UPDATE`, or materialising the conflict into a row. Note that "serializable" in different engines means different things, so you must read the documentation rather than the name.
- **Common mistakes:** calling snapshot isolation serializable; describing phantom reads as write skew.
- **Follow-ups:** your application is on snapshot isolation and relies on an invariant across two tables; how do you make it safe without going serializable?
</details>

**Q11 · Mid · Linearizability versus eventual consistency.** Define both, and say how you would test a store's claim.

<details><summary>Answer guide</summary>

- **Testing:** consistency models and how you verify them.
- **Strong answer:** linearizability is a single-object correctness condition: every operation appears to take effect atomically at some point between its invocation and its response, consistent with real time ([Herlihy and Wing, TOPLAS 1990](https://doi.org/10.1145/78969.78972)). Eventual consistency promises only convergence in the absence of new writes, with no bound. Testing: generate concurrent histories with a client that records invocation and response times, inject faults (partitions, pauses, clock skew, node kills), then check each history against a sequential specification with a linearizability checker; a violation is a concrete counterexample, which is why this style of testing is persuasive. Mention that checking is expensive, so histories must be short and targeted, and that passing tests is evidence, not proof.
- **Common mistakes:** confusing linearizability with serializability; "we tested it and it worked" with no fault injection.
- **Follow-ups:** your checker finds a violation only with clock skew; what does that tell you about the implementation?
</details>

**Q12 · Sr · Design a replicated log** that survives a zone failure, and state its invariants.

<details><summary>Answer guide</summary>

- **Testing:** design plus specification (rubrics 7.1–7.9).
- **Strong answer:** requirements first: durability target, read and write latency, throughput, failure domains, and the consistency contract you are promising. Then: quorum replication across at least three zones with a leader per partition, synchronous commit to a quorum before acknowledgement, fencing tokens or epochs so a deposed leader cannot write, snapshots plus log truncation, and a membership-change protocol that is itself safe (joint consensus). State the invariants explicitly — committed entries are never lost or reordered; two entries with the same index and term are identical; a leader's log contains all committed entries — and say how you would check them: a TLA+ or P model plus fault-injection tests against the real implementation. Discuss cross-zone latency and cost, and what degraded mode looks like when one zone is unreachable.
- **Common mistakes:** boxes and arrows with no invariants; asynchronous replication presented as durable.
- **Follow-ups:** write the key safety invariant in temporal-logic form. What is your recovery-point objective if a whole region fails?
</details>

### Formal methods and verification

**Q13 · Mid · Specify it.** Write the specification for a lock service, and say what a model checker will and will not tell you.

<details><summary>Answer guide</summary>

- **Testing:** the specification skill this major is built around.
- **Strong answer:** separate safety (at most one client holds the lock; a lock is released only by its holder) from liveness (under fairness assumptions, a waiting client eventually acquires it), and state the environment assumptions — message loss, crashes, clock behaviour. Express it as invariants plus temporal properties and model-check the state space for small configurations ([Lamport, *Specifying Systems*](https://lamport.azurewebsites.net/tla/book.html)). What it tells you: a concrete counterexample trace for a violated property at the modelled abstraction level and configuration size. What it does not: that your *code* matches the model, that larger configurations are safe (unless you prove an inductive invariant), or that your assumptions hold in production. Amazon's published experience is the standard industrial reference for the value and the limits ([Newcombe et al., CACM 2015](https://doi.org/10.1145/2699417)).
- **Common mistakes:** only safety properties; a model so detailed it cannot be checked; claiming verification of the implementation.
- **Follow-ups:** the checker finds a 14-step counterexample; how do you turn it into a regression test for the real system?
</details>

**Q14 · Mid · Inductive invariant.** Why is finding one the hard part of a proof, and what makes a candidate fail?

<details><summary>Answer guide</summary>

- **Testing:** the real difficulty of verification work.
- **Strong answer:** the property you care about is usually not inductive: it holds in all reachable states but is not preserved by every step from every state satisfying it, so you must strengthen it until it is, without making it false. Failures come in two shapes: too weak (a step leaves the invariant), which the prover reports as an unprovable obligation and you repair by adding the missing conjunct, usually something about message histories or ghost state; and too strong (false in some reachable state), which you find by model-checking the candidate or by a counterexample to induction. Mention useful tactics: auxiliary history variables, relating a protocol to an abstract specification by refinement, and small-configuration checking to prune bad candidates before attempting a proof.
- **Common mistakes:** confusing "invariant" with "inductive invariant"; no method for diagnosing which failure mode you are in.
- **Follow-ups:** an AI assistant suggests an invariant; how do you check it, given the measured weakness of generated specifications ([arXiv 2606.05792](https://arxiv.org/abs/2606.05792))?
</details>

### Complexity, cryptography and quantum

**Q15 · Mid · P, NP, co-NP.** What would it mean if NP = co-NP, and why do we believe it is false?

<details><summary>Answer guide</summary>

- **Testing:** complexity fluency without hand-waving.
- **Strong answer:** NP problems have short certificates for yes-instances, co-NP for no-instances; NP = co-NP would give short certificates for unsatisfiability, collapsing much of what we expect about proof complexity, and it would follow from P = NP but is not known to be equivalent. The belief in separation rests on the absence of any short proof system for unsatisfiability despite decades of lower-bound work. Say what you can prove and what you cannot, and name the standard texts ([Sipser, *Introduction to the Theory of Computation*, 3rd ed., 2012](https://www.cengage.com/c/introduction-to-the-theory-of-computation-3e-sipser/); [Arora and Barak, *Computational Complexity: A Modern Approach*, 2009](https://theory.cs.princeton.edu/complexity/)). An honest "this is open, and here is the evidence" scores far better than a confident wrong claim.
- **Common mistakes:** "NP means non-polynomial"; asserting a separation as proved.
- **Follow-ups:** where does the polynomial hierarchy fit? What does it mean for a problem to be NP-intermediate?
</details>

**Q16 · Mid · Security reduction.** Explain what a proof of security actually proves, using a scheme you choose.

<details><summary>Answer guide</summary>

- **Testing:** cryptographic reasoning, which is reduction reasoning.
- **Strong answer:** pick the game-based definition (for example IND-CPA for encryption), then show that any adversary winning the game with non-negligible advantage can be turned into an algorithm solving an assumed-hard problem with related advantage and running time; the scheme is secure *relative to that assumption*, *in that model*, *against that adversary class*. Discuss what the proof excludes: side channels, implementation bugs, misuse (nonce reuse), chosen-ciphertext attacks if you only proved CPA, and anything outside the model (random oracles, generic groups). Standard text: [Katz and Lindell, *Introduction to Modern Cryptography*](https://www.cs.umd.edu/~jkatz/imc.html). Mention tightness, because a loose reduction changes real parameter choices.
- **Common mistakes:** "it is provably secure" with no assumption, model or adversary class named.
- **Follow-ups:** what breaks if the hash is modelled as a random oracle and instantiated with a real hash function?
</details>

**Q17 · Mid · Post-quantum migration.** A company asks what quantum computing means for its cryptography. Answer carefully.

<details><summary>Answer guide</summary>

- **Testing:** separating real risk from hype (and section 6 of this README's integrity standard: no overclaiming).
- **Strong answer:** Shor's algorithm breaks integer factoring and discrete logarithms in polynomial time on a sufficiently large fault-tolerant quantum computer, which would defeat RSA and elliptic-curve key exchange and signatures; Grover's gives a quadratic speed-up against generic search, which is handled by doubling symmetric key sizes. No such machine exists today, and resource estimates for breaking real parameters are far beyond current hardware, so the practical risk is "harvest now, decrypt later" for data with a long confidentiality lifetime. The concrete action is migration to standardised post-quantum algorithms — NIST published FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) and FIPS 205 (SLH-DSA) in August 2024 ([NIST CSRC](https://csrc.nist.gov/pubs/fips/203/final)) — starting with hybrid key exchange in transport security, then an inventory of long-lived signatures and certificates. State honestly what is unknown: timelines.
- **Common mistakes:** "quantum computers break all encryption"; recommending a migration with no data-lifetime analysis.
- **Follow-ups:** which of your systems would you migrate first, and why would hybrid mode be the first step?
</details>

**Q18 · Mid · Quantum algorithm.** Explain Grover's algorithm and the exact nature of its speed-up.

<details><summary>Answer guide</summary>

- **Testing:** real understanding rather than vocabulary.
- **Strong answer:** for an unstructured search over N items with a black-box checker, Grover's algorithm finds a marked item in O(√N) queries by repeatedly applying a phase oracle and a diffusion operator that rotates the state towards the marked subspace; the number of iterations is about (π/4)√N, and overshooting *reduces* the success probability, which is a good detail to include. The speed-up is quadratic, not exponential, and it is in *query* complexity for an unstructured problem — real problems with structure are often better served by classical algorithms, and the overhead of error correction is large. Standard reference: [Nielsen and Chuang, *Quantum Computation and Quantum Information*](https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE).
- **Common mistakes:** claiming Grover solves NP-complete problems efficiently; forgetting the iteration count matters.
- **Follow-ups:** what does the quadratic speed-up mean for a 128-bit symmetric key in practice?
</details>

### Graphics and HCI

**Q19 · Mid · Rendering equation.** What does a path tracer compute, and why is it noisy?

<details><summary>Answer guide</summary>

- **Testing:** graphics fundamentals with the mathematics attached.
- **Strong answer:** it estimates the light-transport integral — outgoing radiance as emitted radiance plus the integral over the hemisphere of incoming radiance times the BRDF times the cosine term — by Monte Carlo sampling of paths. Noise is the variance of that estimator, falling as 1/√n in samples, which is why halving noise costs four times the samples. Variance-reduction techniques are the craft: importance sampling of the BRDF and of lights, multiple importance sampling to combine them, next-event estimation, Russian roulette for path termination, stratified or low-discrepancy sequences, and denoising as a post-process. Standard free reference: [*Physically Based Rendering*](https://pbr-book.org/).
- **Common mistakes:** describing rasterisation; "add more samples" as the only answer.
- **Follow-ups:** a scene lit through a small window converges terribly; which technique helps most and why?
</details>

**Q20 · Mid · Design a user study** to decide whether an AI code-review feature helps developers.

<details><summary>Answer guide</summary>

- **Testing:** empirical method in HCI, which is increasingly asked of any researcher evaluating AI features.
- **Strong answer:** state the construct and the measurable outcome: not "satisfaction" alone but defect-detection rate on seeded bugs, time to review, false-positive acceptance, and a validated workload instrument. Choose a design — within-subjects with counterbalanced task order to control for individual variation, or between-subjects if learning effects contaminate — power it with a pilot estimate of variance, pre-register the primary measure and the analysis, and randomise task–condition assignment. Control learning and ordering effects, report effect sizes with intervals rather than p-values alone, and collect qualitative data to explain the numbers. Note the ethics: consent, anonymity, the right to withdraw, and care with productivity data that could affect a participant's standing.
- **Common mistakes:** a satisfaction survey presented as evidence of effectiveness; no power consideration; measuring only speed.
- **Follow-ups:** the study shows faster reviews and more missed bugs; what do you recommend?
</details>

### Research practice

**Q21 · Mid · Reproduce a result.** A paper's headline number does not reproduce with the authors' code. What do you do?

<details><summary>Answer guide</summary>

- **Testing:** reproduction discipline, the clearest hiring signal for research roles.
- **Strong answer:** separate the possibilities before contacting anyone: your environment (versions, hardware, seeds, data version), an unstated hyperparameter or preprocessing step, an evaluation-protocol difference, a genuine error, or the number being within noise that the paper reported as a single run. Pin everything, reproduce the *baseline* first, re-read the paper for what the code does differently, and quantify the gap with uncertainty. Then write to the authors with specifics and offer your script; publish your attempt either way, stating exactly where you deviated. Artifact badging exists precisely to make this checkable ([ACM artifact review and badging](https://www.acm.org/publications/policies/artifact-review-and-badging-current)).
- **Common mistakes:** a public accusation before checking your own setup; abandoning the reproduction silently.
- **Follow-ups:** the gap is inside seed variance; is the paper's claim wrong?
</details>

**Q22 · Mid · Reading the literature.** How do you convince yourself a result is new?

<details><summary>Answer guide</summary>

- **Testing:** scholarship, which is now the dominant failure mode in AI-assisted research.
- **Strong answer:** search by the problem's several names, not only yours; follow citations backwards from the closest work and forwards through citing papers; check surveys, textbooks and older literature, which full-text search often misses; look in adjacent fields where the same object has a different name; and ask a person who has worked on it. The cautionary case is concrete: a claimed AI solution to Erdős problem #333 was retracted when a 1977 solution by Erdős himself turned up, because nobody had checked the older paper ([Quanta, Aug 2026](https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/)). Treat an assistant's literature summary as a lead list, never as a negative result.
- **Common mistakes:** one search engine and one phrasing; trusting a generated related-work section.
- **Follow-ups:** you find a 1983 paper with your result in different notation. What do you do with your draft?
</details>

**Q23 · Sr · Pick a problem.** You have a year, a small team and modest compute. Choose a research problem and defend it.

<details><summary>Answer guide</summary>

- **Testing:** taste and scoping (the hardest thing to fake in these loops).
- **Strong answer:** name a question whose answer changes what someone does, is checkable at your scale, and is not already settled; state the cheapest experiment or proof attempt that would distinguish the hypotheses, the success criterion, the baseline, and the result that would make you stop. Show awareness of the economics: exploration is now cheap and checking is not, so the leverage is in turning the question into something a machine can check — a Lean statement, a model-checkable invariant, a benchmark with a held-out set, a pre-registered analysis. Finish with the deliverable and its artifact.
- **Common mistakes:** a problem that needs frontier-scale compute; no falsification criterion; a topic chosen because it is fashionable.
- **Follow-ups:** six months in, another group publishes it. What do you do?
</details>

**Q24 · Mid · Using AI in research.** Where do you use it, and where do you refuse?

<details><summary>Answer guide</summary>

- **Testing:** the AI-collaboration dimension (rubric 8) with this field's integrity standard.
- **Strong answer:** useful for routine proof steps in a proof assistant (`simp`, `omega`, tactic search), boilerplate experiment code, plotting, LaTeX, translating code between languages, generating test programs for a compiler, and exploring counterexamples and constructions against an automatic scorer — the mechanism behind FunSearch and AlphaEvolve-style results ([*Nature*, Dec 2023](https://www.nature.com/articles/s41586-023-06924-6); [arXiv 2506.13131](https://arxiv.org/abs/2506.13131)). Refuse or verify hard: the statement being proved, the specification, the benchmark and its held-out set, the literature search, and any claim you would sign. The checkable-output rule is the practical line: if a machine can verify it (Lean compiles the proof, the model checker accepts the invariant, the test suite passes, the measurement replicates), generated work is fine; if the only check is plausibility, do it yourself. Disclose tool use in the write-up.
- **Common mistakes:** "I use it for everything"; submitting generated prose nobody has read, which is exactly the complaint practitioners raise about AI-generated papers.
- **Follow-ups:** an assistant produces a Lean proof you cannot follow. Is that acceptable, and under what conditions?
</details>

### Reviewing AI-generated code and proofs

**Q25 · Mid · Review this AI-generated concurrent queue.**

```java
class Queue<T> {
    private final Object[] buf; private int head = 0, tail = 0;
    Queue(int n) { buf = new Object[n]; }
    boolean offer(T x) { if ((tail + 1) % buf.length == head) return false;
                         buf[tail] = x; tail = (tail + 1) % buf.length; return true; }
    @SuppressWarnings("unchecked")
    T poll() { if (head == tail) return null;
               T x = (T) buf[head]; head = (head + 1) % buf.length; return x; }
}
```

<details><summary>Answer guide</summary>

- **Testing:** memory models and review depth (rubric 8.3, 8.4).
- **Strong answer:** it is correct only for a single producer and a single consumer *and* only if the indices and the array slots are published safely — none of the fields are `volatile`, so under the Java memory model a consumer may see a stale `tail` or a null slot even after the producer wrote it; the fix is to make the indices volatile (or atomic) and to order the slot write before the index publication. The element is also never nulled on `poll`, so the queue retains references and leaks memory. `null` doubles as "empty", so a queue of nullable elements is ambiguous. With more than one producer or consumer it is simply broken: the check-then-act in both methods is a race. Also note the wasted slot in the full test and the cost of `%` versus a power-of-two mask. Testing: a concurrent stress test asserting that the multiset of polled items equals the offered items, plus a tool that explores interleavings.
- **Common mistakes:** "add `synchronized`" with no discussion of contention or of what the memory model requires; missing the leak.
- **Follow-ups:** make it multi-producer. How would you test for the visibility bug rather than reason about it?
</details>

**Q26 · Mid · Review a generated proof obligation.** An assistant produces a Dafny method with a loop invariant that verifies, but the postcondition is weaker than the specification you wanted.

<details><summary>Answer guide</summary>

- **Testing:** the distinctive modern risk — verified code that proves the wrong thing.
- **Strong answer:** verification is relative to the specification, so a weak or vacuous postcondition passes trivially; check the specification before the proof. Look for the standard traps: a precondition so strong that no caller can satisfy it; a postcondition that omits the interesting conjunct (sortedness but not permutation, for sorting); `assume` statements or axioms introduced to close the proof; a loop invariant that only restates the loop guard; and vacuity, which you test by asserting `false` at the end and confirming it fails, or by checking that the method is callable from a realistic client. Then confirm the specification against the English requirement with a reviewer. The measured context matters: generated verified code is far weaker on real algorithms than on easy specifications ([vericoding, arXiv 2509.22908](https://arxiv.org/abs/2509.22908); [AlgoVeri, arXiv 2602.09464](https://arxiv.org/abs/2602.09464)).
- **Common mistakes:** trusting the green checkmark; not looking for `assume`.
- **Follow-ups:** write the client that would have exposed the weak postcondition.
</details>

### Behavioural

**Q27 · Mid · A negative result.** Tell me about something you believed, tested and abandoned.

<details><summary>Answer guide</summary>

- **Testing:** intellectual honesty (rubric 11), weighted heavily in research loops.
- **Strong answer:** the hypothesis and why it was plausible; the design that could falsify it; the result with its uncertainty; the checks you ran before accepting the negative (implementation validated against a known result, baseline tuned equally, enough seeds or configurations); the stopping criterion you had set in advance; and how you recorded it so colleagues did not repeat the work. The point is that you designed the experiment to be able to lose.
- **Common mistakes:** a story where it secretly worked; no stopping rule; a negative result accepted without validating the implementation.
- **Follow-ups:** how long do you give an idea, and who decides?
</details>

**Q28 · Mid · Review and disagreement.** A reviewer or senior colleague says your proof or design is wrong. Walk me through what you did.

<details><summary>Answer guide</summary>

- **Testing:** how you behave at the edge of your knowledge.
- **Strong answer:** separate the claim from the person: ask for the specific step or state where it fails and try to construct the counterexample yourself; if you can, they are right and you say so plainly and fix it; if you cannot, present the step with its justification and ask which assumption they reject, which usually exposes a difference in the model rather than an error. Then write down the resolution so the next reader does not relitigate it. Mention that in verification work the arbiter can be mechanical — put the disputed property to a model checker or a proof assistant — which is the cleanest way to end a disagreement.
- **Common mistakes:** defending by authority or by volume; conceding without understanding, which loses the chance to learn.
- **Follow-ups:** the disagreement was about a definition. How do you stop that recurring?
</details>

## Sources

Checked October 2026.

- Cormen, Leiserson, Rivest and Stein, *Introduction to Algorithms*, 4th ed. (MIT Press, 2022); Sipser, *Introduction to the Theory of Computation*, 3rd ed. (2012): https://www.cengage.com/c/introduction-to-the-theory-of-computation-3e-sipser/ ; Arora and Barak, *Computational Complexity: A Modern Approach* (Cambridge, 2009): https://theory.cs.princeton.edu/complexity/
- Flajolet, Fusy, Gandouet and Meunier, *HyperLogLog* (AofA 2007): https://dmtcs.episciences.org/3545
- Cytron et al., *Efficiently computing static single assignment form and the control dependence graph*, TOPLAS 13(4), 1991: https://doi.org/10.1145/115372.115320
- Yang, Chen, Eide and Regehr, *Finding and Understanding Bugs in C Compilers* (PLDI 2011): https://doi.org/10.1145/1993498.1993532 ; Leroy, *Formal verification of a realistic compiler*, CACM 52(7), 2009: https://doi.org/10.1145/1538788.1538814
- Ongaro and Ousterhout, *In Search of an Understandable Consensus Algorithm* (USENIX ATC 2014): https://raft.github.io/raft.pdf ; Fischer, Lynch and Paterson, *Impossibility of Distributed Consensus with One Faulty Process*, JACM 32(2), 1985: https://doi.org/10.1145/3149.214121 ; Herlihy and Wing, *Linearizability*, TOPLAS 12(3), 1990: https://doi.org/10.1145/78969.78972 ; Lamport, *Time, Clocks, and the Ordering of Events in a Distributed System*, CACM 21(7), 1978: https://doi.org/10.1145/359545.359563
- Kleppmann, *Designing Data-Intensive Applications* (O'Reilly, 2017), for isolation levels and write skew
- Lamport, *Specifying Systems* (Addison-Wesley, 2002; free PDF): https://lamport.azurewebsites.net/tla/book.html ; Newcombe et al., *How Amazon Web Services Uses Formal Methods*, CACM 58(4), 2015: https://doi.org/10.1145/2699417
- Katz and Lindell, *Introduction to Modern Cryptography*: https://www.cs.umd.edu/~jkatz/imc.html ; NIST, FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA), Aug 2024: https://csrc.nist.gov/pubs/fips/203/final
- Nielsen and Chuang, *Quantum Computation and Quantum Information* (Cambridge): https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE
- Pharr, Jakob and Humphreys, *Physically Based Rendering*, 4th ed. (free online): https://pbr-book.org/
- Romera-Paredes et al., *Mathematical discoveries from program search with large language models* (FunSearch), *Nature*, Dec 2023: https://www.nature.com/articles/s41586-023-06924-6 ; Hubert et al., *Olympiad-level formal mathematical reasoning with reinforcement learning* (AlphaProof), *Nature*, 12 Nov 2025: https://www.nature.com/articles/s41586-025-09833-y ; Novikov et al., *AlphaEvolve* (arXiv 2506.13131): https://arxiv.org/abs/2506.13131
- *A benchmark for vericoding* (arXiv 2509.22908): https://arxiv.org/abs/2509.22908 ; *AlgoVeri* (arXiv 2602.09464): https://arxiv.org/abs/2602.09464 ; *Can LLMs Write Correct TLA+ Specifications?* (arXiv 2606.05792): https://arxiv.org/abs/2606.05792
- Quanta Magazine, *Why the Legendary Erdős Problems Are Falling to AI* (3 Aug 2026): https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/
- ACM, *Artifact Review and Badging*: https://www.acm.org/publications/policies/artifact-review-and-badging-current
- Loop structure, graduate routes and AI policies: [CSG role page](../../01_market_map/roles/CSG_computer_science_general.md), [Computer Science major, sections 8–9](../../../03_majors/computer_science_general/README.md), and [section README §6](../README.md#6-company-policies-allowed-required-or-banned)

_Last reviewed: 2026-10_
