# CSG404 · Labs and projects

One repository holds everything: the language implementation (OCaml, Haskell, Rust or TypeScript — pick one and stay with it), a mechanized development (Lean 4 or Rocq), and two test corpora that grow every week: `must_accept/` and `must_reject/`, each program annotated with the rule or lemma it exercises. CI runs the implementation tests, the mechanized proofs from a clean checkout with pinned tool versions, and fails on `sorry`, `admit`, `Admitted` or an unexpected axiom. Every paper proof is written by you without AI and reviewed by a classmate before any mechanization starts.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Normalizer and binding | Implement capture-avoiding substitution with named variables and with de Bruijn indices; differential-test them on 1,000 random terms | Both normalizers, the generator, and the first disagreement you found (or proof you found none) | 4 h |
| 2 · STLC checker and safety by hand | A type checker for STLC with booleans and arithmetic; paper proofs of progress and preservation; one deliberately unsound rule and its stuck term | Checker, test corpus, 4-page proof (AI off), the counterexample | 5 h |
| 3 · A real language | Add products, sums with exhaustiveness checking, records, references and exceptions; extend the soundness statement to the store | Implementation, store-typing rules, corpus entries per feature | 6 h |
| 4 · Subtyping and variance | Algorithmic subtyping with records and functions; reproduce Java's covariant-array hole and TypeScript's method bivariance | Implementation, two counterexample programs with explanations, variance table for 6 generic APIs | 5 h |
| 5 · System F and free theorems | Hand-type 5 System F terms; derive 3 free theorems from types and test them against real library functions | Derivations (AI off), property tests, one function whose type permits less than you expected | 4 h |
| 6 · Hindley–Milner inference | Unification with occurs check; Algorithm W with let-generalization; then a constraint-based rewrite; add the value restriction | Both inference engines, inferred schemes for 20 programs, the exponential blow-up example, an unsound program the value restriction rejects | 7 h |
| 7 · Abstraction three ways | An abstract data type as an existential, as an ML-style functor and as a type class or trait; desugar three type-class uses to dictionaries by hand | Three implementations, the hand desugaring, a one-page comparison of what each forbids | 5 h |
| 8 · Dependent and refinement types | A length-indexed vector with a total `head` in Lean 4, Agda or Idris 2; a verified safe-index function in Liquid Haskell, Dafny or Verus | Both artifacts, the specifications, and the error message each tool gives for the misuse | 6 h |
| 9 · Effects and handlers | Three monads with law-checking property tests; an effect annotation in your checker; cooperative concurrency with handlers in OCaml 5 | Code, property tests, a rejected function that under-declares its effects | 5 h |
| 10 · Borrow checker study | 10 Rust programs the borrow checker rejects, classified as real bug or limitation with the standard restructuring; Miri on `unsafe` code | The 10 programs with classifications and fixes, Miri output, a short note on what Stacked Borrows forbids | 5 h |
| 11 · Types versus generated code | For 20 tasks, collect AI-generated TypeScript and Rust; measure first-attempt type-check and borrow-check pass rates, escape-hatch usage and well-typed-but-wrong answers | The task set, raw results, the failure classification, and 3 examples where types caught a real bug | 5 h |

## Projects

### P1 · A typed language with a soundness proof (L1, ~6 hours)

**Real-world inspiration.** Every language team starts a feature the same way: write the rules, then argue they are safe. Rust RFCs, Python PEPs and TypeScript design notes all contain this argument, in less formal prose.

**What to build.** Take your Lab 2–3 implementation and turn it into a documented language: a one-page grammar, a full table of typing and evaluation rules in the repository's README, the checker and interpreter, and the paper proof of progress and preservation for the whole language including references.

**Acceptance criteria**
- Every rule in the written table is implemented, and every implemented rule appears in the table (a script checks the rule names used in the code against the table).
- `must_accept/` has at least 40 programs and `must_reject/` at least 40, each tagged with the rule or lemma it exercises; CI runs both corpora.
- The proof covers references (store typing) and is reviewed by a classmate who signs off on the statement, not just the proof.
- One deliberately unsound variant exists on a branch, with the stuck term that exposes it and the lemma that fails.

**Stretch goals.** Add exhaustiveness and redundancy warnings with precise source spans; add a `--explain` flag that prints the derivation tree for a typing error.

**What it proves to an employer.** You can specify a language precisely and defend its safety, which is the entry requirement for compiler, static-analysis and verification teams.

### P2 · Inference, subtyping and abstraction in one language (L2, ~15 hours)

**Real-world inspiration.** The interesting languages combine features that fight each other: inference with subtyping, generics with variance, modules with type classes. TypeScript, Scala and Rust each resolve the conflicts differently, and each resolution has a cost that shows up in error messages and compile time.

**What to build.** Extend P1 into a language with: Hindley–Milner inference, records with subtyping, parametric polymorphism with bounded type parameters, existential types or a module system, and one abstraction mechanism for ad-hoc polymorphism (type classes with dictionary passing, or traits with monomorphization). Choose and document how inference and subtyping coexist in your design.

**Acceptance criteria**
- Inference reports a principal type scheme for every program in `must_accept/`, or a precise reason when none exists; 20 of those programs have hand-computed expected schemes that CI compares against.
- Error messages name a source span, the two conflicting types and the rule involved; 10 error cases are golden-tested.
- A written design note (3–4 pages) explains the interaction you chose between inference and subtyping, with the example that forced the decision, and compares your choice with how one real language does it.
- The value restriction (or an equivalent) is implemented, with the unsound program it rejects in `must_reject/`.
- Check time on a 5,000-line generated program is reported, with the dominant cost identified from a profile.

**Stretch goals.** Add row polymorphism for extensible records; add a gradual `dyn` type with blame tracking and measure where blame lands on 10 planted errors; implement bidirectional checking for higher-rank annotations.

**What it proves to an employer.** You can build the part of a compiler that users feel every day: inference, subtyping and the error messages that come out of them.

### P3 · A mechanized type system, or a language feature proposal (L3, portfolio-grade, ~30 hours)

Choose one track and agree the main theorem or the proposal scope with the instructor in week 10.

**Track A — mechanized metatheory.** Mechanize your P2 language (or a defined subset) in Lean 4 or Rocq: syntax with a chosen binding representation, typing and evaluation relations, substitution lemma, progress and preservation. Then add one of: a logical-relations proof of strong normalization for the pure fragment, a parametricity result for the polymorphic fragment, or mechanized soundness of your subtyping algorithm against the declarative rules.

**Track B — ownership or effects.** Design and implement a substructural feature: affine or linear types with a borrow-like discipline, or a row-based effect system. Prove soundness on paper, mechanize the core calculus (even if the full language stays on paper), and show the class of bug your feature rejects, with a benchmark of programs from `must_reject/`.

**Track C — a feature proposal for a real language.** Pick an open design problem in a language with a public process (a Rust RFC topic, a TypeScript issue, a Python typing PEP area, a Go proposal). Write the proposal to that community's template: motivation with real code, precise rules, a soundness argument, migration and tooling impact, alternatives considered, and an implementation sketch or prototype in a fork or a plugin. Engage with the existing discussion honestly: cite what has already been said.

**Acceptance criteria (all tracks)**
- The main claim is stated in one readable place in English first, then formally, and matches the statement approved in week 10; a reviewer signs this off.
- Tracks A and B: CI builds the mechanized development from scratch with pinned versions; no `sorry`, `admit` or `Admitted`; the axiom report lists only the prover's standard axioms, or each extra axiom is justified.
- At least one negative result: a broken variant of the system (one rule weakened) that is shown to fail, with the counterexample.
- Track C: a prototype or a precise implementation plan, plus a survey of the existing discussion with at least five cited sources from the community's own archive.
- An AI-assistance log: every lemma, rule or paragraph an assistant contributed, how you audited it, and the measured success rate. Every statement remains yours.
- A 6–8 page report: definitions, main result, proof or design architecture, what is *not* covered, effort in hours, and what you would do next.

**Stretch goals.** Extract an executable checker from the mechanized development and run it on your P2 corpus; submit the Track C proposal or the prototype upstream; contribute a lemma to a public development (Software Foundations exercises, PLFA, a language's own proof repository).

**What it proves to an employer or a lab.** Track A and B are thesis-grade evidence that you can prove things about real systems, the skill verification and language teams hire for. Track C is evidence that you can work inside a public design process, which is how language features actually land.

## Feeds into

- [CSG501 Frontier Seminar: AI for Mathematics, Science and Theory](../../year_5/CSG501_frontier_seminar_ai_for_mathematics_science/README.md): mechanized reasoning and autoformalization at research scale.
- [CSG401 Formal Methods and Program Verification](../CSG401_formal_methods_and_program_verification/README.md): the same proof assistants, applied to programs rather than languages; take them in either order and share the proof CI set-up.
- [CSG302 Compiler Construction](../../year_3/CSG302_compiler_construction/README.md): P2's checker is the front end of a compiler; CSG302's IR and passes are what comes after.
- [THS501 Thesis or Capstone I](../../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) and the [CSG flagship industry project](../../../../06_career_and_market_readiness/05_industry_projects/CSG_computer_science_general.md): P3 Track A or B is a specified-and-verified component of the flagship.
- [QAE501 Frontier Seminar: Property-Based Testing, Fuzzing and Verification at Scale](../../../software_quality_test_engineering/year_5/QAE501_frontier_seminar_property_based_testing_fuzzing/README.md): your `must_accept`/`must_reject` corpora and differential tests are the testing side of the same problem.

_Last reviewed: 2026-10_
