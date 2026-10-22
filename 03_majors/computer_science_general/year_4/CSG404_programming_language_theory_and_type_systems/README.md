# CSG404 · Programming Language Theory and Type Systems

| Year · Semester | Credits | Level | Prerequisites | Leads to |
|---|---|---|---|---|
| 4 · 8 | 4 (≈ 120 hours) | L2 → L4 | [CSG304](../../year_3/CSG304_computer_graphics/README.md) (catalog prerequisite); the material builds on [CS216](../../../../02_year_2_core_computer_science/semester_4/CS216_programming_languages_compilers_and_interpreters/README.md), [CSG302](../../year_3/CSG302_compiler_construction/README.md) and [FND103](../../../../01_year_1_foundations/semester_1/FND103_discrete_mathematics_for_computing/README.md) | [CSG501](../../year_5/CSG501_frontier_seminar_ai_for_mathematics_science/README.md); pairs with [CSG401](../CSG401_formal_methods_and_program_verification/README.md); supports [THS501](../../../../05_shared_years_3_to_5/THS501_thesis_or_capstone_i/README.md) |

Part of the [Computer Science (Theory, Systems and Research) major](../../README.md). CS216 built an interpreter and a type checker; CSG302 built a compiler. This course asks the question underneath both: what does a program *mean*, and what does a type system *guarantee*? You will write operational semantics, prove type safety on paper and then mechanize the same proof, build type inference, and read the type systems of the languages people are paid to work in: TypeScript, Rust, Java, Scala, Kotlin, Go, Python and Haskell.

## Why this course matters now

Type systems are the cheapest formal method that ships. They run on every save in every editor, they are the only verification most code ever gets, and they are now the main automatic check on code that a machine wrote. Microsoft rewrote the TypeScript compiler in Go for TypeScript 7 because editor latency on large codebases had become the limiting factor for the language ([Microsoft, Jul 2026](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/)). Rust's ownership and borrowing rules — a linear type discipline with lifetimes — were given a machine-checked semantic foundation by RustBelt ([Jung et al., POPL 2018](https://plv.mpi-sws.org/rustbelt/popl18/)), and the same ideas now appear in verification tools such as Verus. Python gained standardized type hints (PEP 484) and then dedicated generic syntax (PEP 695, Python 3.12); Go gained type parameters in Go 1.18. The practical consequence: when an AI assistant produces 200 lines of unfamiliar code, the type checker and the borrow checker are the first reviewers, and the person who understands *why* they accept or reject a program is the one who can extend the language, fix the compiler bug, design an API that makes misuse impossible, or write the specification that a verifier will check. Knowing the theory also protects you from the opposite error: a type checker that passes proves only what its soundness theorem says, and languages such as TypeScript deliberately trade soundness for usability.

## Learning outcomes

By the end you can:

1. **Write** small-step and big-step operational semantics for a language and **prove** properties by induction on derivations.
2. **State and prove** type safety as progress plus preservation, and **explain** what the theorem does and does not promise.
3. **Extend** a typed language with products, sums, records, references, exceptions and recursion, and **derive** the typing and evaluation rules yourself.
4. **Reason** about subtyping and variance, and **predict** which real-language rules are unsound and why they were accepted.
5. **Implement** Hindley–Milner type inference with unification, generalization and the value restriction, and **explain** its limits.
6. **Use** existential types, modules and type classes or traits to enforce abstraction boundaries.
7. **Explain** recursive, dependent and refinement types, and **write** specifications in a refinement or dependent type system.
8. **Analyse** effects, monads and effect handlers, and **reason** about linear and affine types, ownership, borrowing and lifetimes.
9. **Mechanize** a type-soundness proof in Lean 4 or Rocq and **use** logical relations for at least one result (strong normalization or parametricity).
10. **Read** a production language's specification, **find** its unsound corners, and **design** a type-system feature with a written proposal.

## Chapters and lessons

### Chapter 1 · Meaning: operational semantics and the lambda calculus (week 1)
| Lesson | What you learn | Practice |
|---|---|---|
| 1.1 Why semantics | Why "the compiler decides" is not an answer; specification vs implementation; the three styles (operational, denotational, axiomatic) | Find two programs whose behaviour differs between two implementations of the same language |
| 1.2 Small-step and big-step | Inference rules, evaluation contexts, call-by-value vs call-by-name, stuck terms | Write both semantics for arithmetic with booleans; prove determinism of small-step |
| 1.3 Untyped lambda calculus | Variables, abstraction, application; α-equivalence, capture-avoiding substitution, de Bruijn indices; Church encodings | Implement a normalizer with de Bruijn indices; test against a named-variable version |
| 1.4 Confluence and divergence | β-reduction strategies, normal forms, the Church–Rosser theorem (statement), Ω and non-termination, fixed-point combinators | Show two reduction orders reaching the same normal form, and one term where only one order terminates |
| 1.5 Induction on derivations | Structural induction, rule induction, inversion; why these proofs are mechanizable | Prove by rule induction that evaluation preserves the set of free variables |

**Check your understanding:** (1) Why is capture-avoiding substitution the first thing a naive implementation gets wrong? (2) What does confluence buy a language designer? (3) Why is induction on the *derivation* often easier than induction on the *term*?

### Chapter 2 · The simply typed lambda calculus and type safety (week 2)
| Lesson | What you learn | Practice |
|---|---|---|
| 2.1 Typing judgements | Contexts, the three STLC rules, derivation trees, uniqueness of types | Build derivation trees for 10 terms; find the 3 that have no type |
| 2.2 Progress and preservation | Wright and Felleisen's syntactic approach; canonical forms lemmas; what "well-typed programs do not go wrong" means | Prove progress and preservation for STLC with booleans on paper |
| 2.3 Breaking soundness on purpose | Add one unsound rule; find the counterexample; see which lemma fails | Write the stuck term your broken rule allows, and name the failing lemma |
| 2.4 Normalization and expressiveness | STLC terminates: so it cannot express a loop; adding `fix` and what it costs | Show that `fix` breaks the normalization proof but not safety |
| 2.5 Erasure and type-directed compilation | Types erased at runtime vs reified; what the compiler keeps and why (link to CSG302) | Compile two typed terms to your CS216 bytecode with and without type information |

**Check your understanding:** (1) Which failure modes does type safety *not* rule out? (2) Why is the canonical forms lemma the bridge between typing and evaluation? (3) Why does a language with `fix` still have a soundness theorem?

### Chapter 3 · Building a real language out of rules (week 3)
| Lesson | What you learn | Practice |
|---|---|---|
| 3.1 Products, sums and pattern matching | Pairs, tagged unions, exhaustiveness and redundancy checking, equi-recursive data | Add sums with exhaustiveness checking; report a non-exhaustive match |
| 3.2 Records and variants | Width and depth rules, row variables, extensible records | Add records; decide field-order sensitivity and justify it |
| 3.3 References and the store | Typing a heap, store typing, soundness with mutable state, aliasing | Extend progress and preservation to references; find where the store typing is needed |
| 3.4 Exceptions and control | Typing `throw`/`try`, checked vs unchecked exceptions, continuations (idea), `panic` vs `Result` | Add exceptions; show what the type system now promises about failure |
| 3.5 Null and option | Hoare's "billion dollar mistake"; `Option`/`Maybe` vs nullable types with flow analysis (Kotlin, TypeScript, C#) | Convert a nullable API to an option-typed one; count the bugs the types now reject |

**Check your understanding:** (1) Why does mutable state force a new typing judgement rather than a new rule? (2) What does an exhaustiveness checker buy that tests do not? (3) Why do flow-sensitive nullability checks need more than the typing rules of Chapter 2?

### Chapter 4 · Subtyping, variance and objects (week 4)
| Lesson | What you learn | Practice |
|---|---|---|
| 4.1 Subtyping basics | The subsumption rule, record subtyping, top and bottom types, algorithmic subtyping | Add subtyping to your checker; prove transitivity is admissible |
| 4.2 Variance | Covariance, contravariance, invariance; function subtyping; mutable containers must be invariant | Derive the function rule from first principles; explain Java's `List<? extends T>` |
| 4.3 Unsound corners in real languages | Java's covariant arrays and `ArrayStoreException`; TypeScript's deliberate method bivariance and `strictFunctionTypes`; `any` as an escape hatch | Reproduce the Java array hole and the TypeScript one; write the counterexample programs |
| 4.4 Nominal vs structural | Java and C# (nominal) vs TypeScript, Go interfaces and OCaml objects (structural); behavioural subtyping (Liskov and Wing) | Model the same API both ways; list what each forbids |
| 4.5 Objects as records of functions | Encoding objects, `self`, inheritance vs composition, binary-method problem; DOT and Scala 3 | Encode a small class hierarchy in your language; show why binary methods are hard |

**Check your understanding:** (1) Why must a mutable array be invariant in its element type? (2) Why did TypeScript's designers accept known unsoundness? (3) What does structural typing make easy that nominal typing makes safe?

### Chapter 5 · Parametric polymorphism and parametricity (week 5)
| Lesson | What you learn | Practice |
|---|---|---|
| 5.1 System F | Type abstraction and application, rank-1 vs higher-rank polymorphism, undecidability of full inference (Wells, 1999) | Write and type-check 5 System F terms by hand, including a polymorphic identity and a Church-encoded list |
| 5.2 Parametricity | Reynolds's abstraction theorem; Wadler's "theorems for free!": what the type alone tells you about a function | Derive the free theorem for `forall a. [a] -> [a]` and test it on a real implementation |
| 5.3 Generics in industry | Java erasure and its consequences; C# reified generics; Go's type parameters and type sets; Rust monomorphization; code size vs speed | Measure binary size and dispatch cost for a generic function in two of these languages |
| 5.4 Bounded quantification | `F-sub`, bounded type parameters, where-clauses and trait bounds; the interaction with variance | Write a bounded-generic API in Java or Rust that rejects a misuse you can name |
| 5.5 Higher-kinded types | Type constructors, kinds, `Functor`/`Monad` as abstractions over kinds; what languages without them do instead | Express a `map`-like abstraction in Haskell or Scala, then approximate it in TypeScript |

**Check your understanding:** (1) What can you conclude about a function from its type `forall a. a -> a` alone? (2) Why does erasure stop you writing `new T[]` in Java? (3) Why is type inference for System F undecidable while ML's inference is not?

### Chapter 6 · Type inference (week 6)
| Lesson | What you learn | Practice |
|---|---|---|
| 6.1 Unification | First-order unification, occurs check, most general unifier, union-find implementation | Implement unification with path compression; make the occurs check reject `a = a -> a` |
| 6.2 Algorithm W | Damas–Milner inference, let-generalization, principal types, type schemes | Implement HM inference for your language; print inferred schemes for 20 programs |
| 6.3 Constraint-based inference | Generating then solving constraints; better error messages; level-based generalization | Rewrite your inference as constraint generation plus solving; compare error quality |
| 6.4 Limits and workarounds | ML typability is complete for deterministic exponential time (Mairson, 1990) yet fast in practice; the value restriction and mutable references; annotations for higher-rank types; bidirectional type checking | Build the exponential blow-up example; then show the value restriction rejecting an unsound program |
| 6.5 Gradual typing | Siek and Taha's gradual typing; blame (Wadler and Findler); the performance cost of sound gradual typing (Takikawa et al., POPL 2016); `mypy`, `pyright`, TypeScript, Sorbet in practice | Add a dynamic type and casts to your checker; measure where blame lands on a planted error |

**Check your understanding:** (1) Why does inference need the occurs check? (2) Why is `let` the place where polymorphism is introduced in ML? (3) What does "sound gradual typing" cost, and what do unsound gradual systems give up instead?

### Chapter 7 · Abstraction: existentials, modules and type classes (week 7)
| Lesson | What you learn | Practice |
|---|---|---|
| 7.1 Existential types | "Abstract types have existential type" (Mitchell and Plotkin, 1988); packing and unpacking; information hiding as a theorem | Implement an abstract stack as an existential; show that no client can inspect its representation |
| 7.2 Modules and functors | ML signatures, structures, functors, sealing, the double-vision problem (idea); Rust modules and visibility | Build a functor parameterised over an ordering; instantiate it twice |
| 7.3 Type classes | Wadler and Blott (1989); dictionary-passing translation; coherence and orphan instances | Desugar three type-class uses into explicit dictionaries by hand |
| 7.4 Traits, interfaces, implicits | Rust traits, associated types, `dyn` as an existential; Scala given/using; Go interfaces; comparison of dispatch strategies | Express the same abstraction as a type class, a trait object and an interface; compare what each forbids |
| 7.5 Abstraction leaks | Type-class coherence failures, equality of abstract types, serialization and reflection as abstraction holes | Break your own abstraction using reflection; propose a language rule that would stop it |

**Check your understanding:** (1) Why is information hiding an existential quantifier? (2) What problem do orphan instances cause that a compiler cannot see in one file? (3) Why does `dyn Trait` cost a pointer indirection while a generic does not?

### Chapter 8 · Recursive, dependent and refinement types (week 8)
| Lesson | What you learn | Practice |
|---|---|---|
| 8.1 Recursive types | μ-types, equi-recursive vs iso-recursive (`fold`/`unfold`), subtyping of recursive types, encoding lists and trees | Add iso-recursive types; type-check a list library |
| 8.2 GADTs and indexed types | Generalized algebraic data types, type-level indices, a length-indexed vector, type equality evidence | Write a tagless interpreter with a GADT; show the type error it prevents |
| 8.3 Dependent types | Π and Σ types, propositions as types, totality, universes (overview); Lean 4, Agda, Idris 2 and quantitative type theory (Brady, 2021) | Write a dependently typed `head` that cannot be applied to an empty vector |
| 8.4 Refinement types | Subset types, SMT-checked predicates, Liquid Haskell, F*, refinement in Dafny and Verus (link to CSG401) | Specify and verify a safe array indexing function in a refinement type system |
| 8.5 How much type is too much | Error messages, compile times, maintainability, inference loss; where industry draws the line | Take one over-typed library API and simplify it; defend the trade-off in writing |

**Check your understanding:** (1) What is the difference between a GADT and a dependent type in what it can express? (2) Why do refinement types need an SMT solver while STLC does not? (3) What usually fails first when a type system becomes very expressive?

### Chapter 9 · Effects: monads, handlers and effect systems (week 9)
| Lesson | What you learn | Practice |
|---|---|---|
| 9.1 Effects in the type | Pure vs effectful functions; monads as a programming interface; `IO`, `State`, `Either`; do-notation as sugar | Implement three monads and their laws as property tests |
| 9.2 Effect systems | Effect annotations, row-based effects, Koka's effect types, Java's checked exceptions as an effect system | Add an effect annotation to your language; reject a function that lies about its effects |
| 9.3 Algebraic effects and handlers | Plotkin and Pretnar's handlers; OCaml 5's effect handlers (Sivaramakrishnan et al., PLDI 2021); handlers vs monad transformers | Implement cooperative concurrency with handlers in OCaml 5 or a simulator |
| 9.4 Async as a type-system problem | Futures and promises, `async`/`await` colouring, cancellation, structured concurrency | Show a colouring problem in two languages and a type-level mitigation |
| 9.5 Determinism and purity as guarantees | What purity gives testing (link to [QAE501](../../../software_quality_test_engineering/year_5/QAE501_frontier_seminar_property_based_testing_fuzzing/README.md)), memoization, parallelization | Parallelize a pure pipeline; show the same transformation breaking an impure one |

**Check your understanding:** (1) What does a monadic type tell a reader that a comment cannot? (2) Why are handlers more composable than stacked monad transformers? (3) Why is function colouring a type-system consequence rather than a syntax annoyance?

### Chapter 10 · Linear types, ownership and lifetimes (week 10)
| Lesson | What you learn | Practice |
|---|---|---|
| 10.1 Substructural type systems | Linear, affine, relevant and ordinary types; "use exactly once" as a resource discipline | Add affine types to your language; reject a double-free program |
| 10.2 Rust's model | Ownership, moves, borrows, the aliasing XOR mutability rule, lifetimes as regions, non-lexical lifetimes, `Send`/`Sync` | Write 10 programs the borrow checker rejects; classify each rejection as a real bug or a limitation |
| 10.3 Foundations | Region-based memory management (Tofte and Talpin); RustBelt (Jung et al., POPL 2018); Stacked Borrows (Jung et al., POPL 2020) and Miri | Run Miri on code using `unsafe`; explain any aliasing violation it reports |
| 10.4 Beyond Rust | Linear Haskell, Swift's ownership features, C++ move semantics compared, session types for protocols | Specify a two-party protocol with session types; show a type error for a protocol violation |
| 10.5 Types and concurrency safety | Data-race freedom from types, memory models as a separate concern (link to SWE305), what `unsafe` is for | Make a shared counter type-safe in Rust three ways; compare cost |

**Check your understanding:** (1) Why does "aliasing XOR mutability" prevent data races without a runtime check? (2) What does RustBelt prove, and what does it assume about `unsafe` code? (3) Why are lifetimes not garbage collection?

### Chapter 11 · Mechanized metatheory and logical relations (weeks 11–12)
| Lesson | What you learn | Practice |
|---|---|---|
| 11.1 Why mechanize | Paper proofs of large systems go wrong; the PoplMark challenge (Aydemir et al., 2005) and what it changed | Read the PoplMark challenge; list the three hardest parts for your Chapter 3 language |
| 11.2 Binding in a proof assistant | Named, de Bruijn and locally nameless representations; cofinite quantification; Autosubst-style automation | Represent your language's syntax two ways in Lean 4 or Rocq; compare proof pain |
| 11.3 Mechanized type safety | Inductive relations, inversion lemmas, substitution lemma, progress and preservation in Lean 4 or Rocq (Software Foundations volume 2 style) | Mechanize STLC safety, then extend the proof to records and references |
| 11.4 Logical relations | Unary relations for strong normalization; binary relations for parametricity and program equivalence | Prove strong normalization for STLC on paper, then mechanize the key lemma |
| 11.5 Proof engineering for languages | Keeping proofs alive as the language grows; proof CI; what breaks when you add a rule | Add one feature to your mechanized language and repair every broken proof; report the cost |

**Check your understanding:** (1) Why is variable binding the hardest part of mechanized metatheory? (2) Why can type safety be proved by induction while normalization needs a logical relation? (3) What does proof CI protect you from?

### Chapter 12 · Type systems in production, and types as the check on generated code (weeks 13–14)
| Lesson | What you learn | Practice |
|---|---|---|
| 12.1 Reading a language specification | How to read the Java Language Specification, the Rust Reference, the TypeScript handbook and an ECMAScript proposal; what is specified and what is "implementation-defined" | Find and document one under-specified corner in a language you use |
| 12.2 Designing a feature | Writing a proposal: motivation, rules, soundness argument, migration, error messages, tooling cost; how RFC processes work (Rust RFCs, Python PEPs, TypeScript design notes) | Write a 3-page proposal for one feature in your own language |
| 12.3 Types as tooling | Type-directed completion, go-to-definition, refactoring safety, incremental checking; why TypeScript 7 was ported to Go for speed | Measure check time on a large repository; find what dominates it |
| 12.4 Types as the reviewer of generated code | Type and borrow checkers as the first automatic filter on AI-written code; compile-error feedback loops; what the checker cannot catch (wrong-but-well-typed code, unsound escapes such as `any`, `unwrap`, `unsafe`) | Lab 11: measure first-attempt type-check and borrow-check pass rates for AI-generated TypeScript and Rust tasks, and classify every failure |
| 12.5 Type-directed synthesis | Programs from types and refinements (Synquid, Polikarpova et al., PLDI 2016); specification-first generation; why a stronger type is a better prompt | Give an assistant a weak and a strong signature for the same function; compare the code you get |

**Check your understanding:** (1) Which classes of AI-generated defect does a strong type system catch for free, and which does it hide? (2) Why does a stronger type make generation *and* review cheaper? (3) What would you require before accepting a new rule into a language you maintain?

## Weekly rhythm

| Week | Chapter | Lab | Deliverable |
|---|---|---|---|
| 1 | 1 | Lab 1 · Normalizer with de Bruijn indices | Semantics write-up (AI off) |
| 2 | 2 | Lab 2 · STLC checker and safety proof on paper | Paper proof set 1 |
| 3 | 3 | Lab 3 · Sums, records, references, exceptions | **P1 due** |
| 4 | 4 | Lab 4 · Subtyping, variance and two unsoundness demos | — |
| 5 | 5 | Lab 5 · System F by hand and free theorems | Paper proof set 2 (AI off) |
| 6 | 6 | Lab 6 · Hindley–Milner inference | **P2 starts** |
| 7 | 7 | Lab 7 · Existentials, modules and dictionaries | Mid-term (AI off) |
| 8 | 8 | Lab 8 · GADTs, dependent and refinement types | — |
| 9 | 9 | Lab 9 · Effects and handlers | **P2 due** |
| 10 | 10 | Lab 10 · Borrow-checker study and Miri | P3 proposal |
| 11 | 11 | Mechanization in Lean 4 or Rocq | — |
| 12 | 11 | Logical relations | P3 midpoint |
| 13 | 12 | Lab 11 · Types vs generated code | Measurement report |
| 14 | 12 | Feature proposal workshop | **P3 due** |
| 15 | Review | Live extension oral | Final exam (AI off): rules, proofs, inference |

## Working with AI in this course

- **Use AI for:** explaining an unfamiliar notation or a goal state in Lean or Rocq; suggesting lemma names and tactics; generating test programs (valid and invalid) for your checker, with expected results you verify; boilerplate (pretty-printers, parsers, CLI flags); translating an example between Haskell, OCaml, Rust and TypeScript; summarising a long language specification section that you then read yourself.
- **Do without AI (drills):** every typing derivation and paper proof; the progress and preservation proofs; unification and Algorithm W; the variance rules; the first mechanization of each judgement; the mid-term, final and oral. These are the skills the course certifies.
- **Verify AI output by:** running your own test corpus (programs that must be accepted and programs that must be rejected) after every change; checking that no proof uses `sorry`, `admit` or a changed definition (`#print axioms` in Lean, `Print Assumptions` in Rocq, as in [CSG401](../CSG401_formal_methods_and_program_verification/README.md)); re-deriving any rule an assistant proposes and looking for the counterexample it ignored; compiling every code sample it gives you.
- **Where AI still fails here (show it):** Lab 11 is a measurement, not an opinion. Take 20 small tasks, ask two assistants for TypeScript and for Rust solutions, and record: first-attempt type-check and borrow-check pass rates, how often `any`, `as`, `unwrap`, `clone` or `unsafe` are used to silence the checker rather than fix the problem, and how often a well-typed answer is still wrong. Also ask for typing rules for an unusual feature (say, a covariant mutable container) and check the soundness argument yourself: a plausible rule with a missing side condition is the typical failure. Published results support the pattern of confident-but-wrong formal output: the best of 30 models wrote semantically correct TLA+ specifications 8.6% of the time ([arXiv 2606.05792](https://arxiv.org/abs/2606.05792)), and verified-program success collapses on real algorithms ([AlgoVeri](https://arxiv.org/abs/2602.09464)). Keep the log; it is part of P3's report.

## Assessment and mastery gate

| Component | Weight |
|---|---|
| Labs (11) | 20% |
| Projects P1 / P2 / P3 | 5% / 15% / 25% |
| Paper proof sets (AI off) | 10% |
| Mid-term (AI off) | 10% |
| Final exam (AI off) + live extension oral | 15% |

**Mastery gate.** You pass when you can, with AI off: (1) given an unseen language feature in English, write its typing and evaluation rules and prove preservation for them in 90 minutes; (2) run Algorithm W by hand on an unseen program and report the principal type scheme, or explain precisely why it has none; (3) in a 2-hour live session, add a feature (for example, option types with exhaustiveness checking, or mutable references) to your own type checker and interpreter, with tests for acceptance and rejection; and (4) mechanize preservation for one new rule in Lean 4 or Rocq from a provided development in 60 minutes.

## Industry reality

Language and type-system work is hired by compiler and runtime teams (Rust, Swift, Kotlin, Scala, Go, TypeScript, Java, OCaml), by companies that build their own internal languages and DSLs (query languages, policy languages, configuration languages, smart-contract languages), by static-analysis and developer-tools vendors, by verification teams (AWS's Cedar policy language is specified and proved in Lean; Dafny and Verus are type-system-heavy tools), and increasingly by AI-tooling teams that need checkers strong enough to validate generated code. Public artefacts you can study and contribute to: the Rust RFC process, Python PEPs, TypeScript's public design notes and issues, Scala 3's DOT-based foundations, OCaml 5's effect handlers, and the Software Foundations and PLFA textbooks' open repositories. In India this work appears mainly at global capability centres of language and cloud vendors, in research groups at the IITs, IISc, CMI and TIFR, and in verification or blockchain startups (analysis; no reliable public headcount exists).

**Interview questions from this course**

1. *What does a type system guarantee, and what does it not?* Strong answer: progress plus preservation relative to a stated semantics; no stuck states of the kinds the theorem covers; says nothing about termination, resource use, functional correctness beyond the types, or anything behind an escape hatch (`any`, `unsafe`, reflection, FFI).
2. *Why must a mutable list be invariant in its element type?* Strong answer: reads want covariance, writes want contravariance, so a mutable cell must be invariant; demonstrates with Java's covariant arrays and `ArrayStoreException`; relates to `List<? extends T>` being read-only in practice.
3. *Explain Hindley–Milner inference and where it stops.* Strong answer: constraints and unification with the occurs check, generalization at `let`, principal types; stops at higher-rank and impredicative polymorphism (undecidable in System F), needs the value restriction with mutable references, and loses principality with subtyping or type classes without care.
4. *The borrow checker rejects my program. Walk me through what it is protecting.* Strong answer: aliasing XOR mutability prevents data races and use-after-free without a runtime; lifetimes relate references to the regions in which data is valid; explains a false rejection and the standard restructurings (splitting borrows, interior mutability, indices) and why `unsafe` moves the obligation to the programmer.
5. *When would you add types to a dynamic codebase, and how?* Strong answer: gradual typing at module boundaries first, strictest settings on new code, blame and runtime-check costs, measurement of error reduction, tooling and CI gates, the honest limits of unsound gradual systems.

## Resources (free first)

- **Textbooks:** Pierce, *Types and Programming Languages* (MIT Press, 2002) — the course's main reference; Harper, *Practical Foundations for Programming Languages* (2nd ed., Cambridge, 2016), [draft page](https://www.cs.cmu.edu/~rwh/pfpl/); Pierce et al., [Software Foundations volume 2: Programming Language Foundations](https://softwarefoundations.cis.upenn.edu/plf-current/) (free, Rocq); Wadler, Kokke and Siek, [Programming Language Foundations in Agda](https://plfa.github.io/) (free).
- **Courses:** [CMU 15-814 Types and Programming Languages](https://www.cs.cmu.edu/~rwh/courses/typesys/); [Cornell CS 4110 Programming Languages and Logics](https://www.cs.cornell.edu/courses/cs4110/2021fa/); [Penn CIS 5000 Software Foundations](https://www.cis.upenn.edu/~bcpierce/courses/670Fall12/) (materials vary by year); the [Oregon Programming Languages Summer School](https://www.cs.uoregon.edu/research/summerschool/) lecture archive (free video and notes). NPTEL's *Principles of Programming Languages* course is a free option in India (check the current offering on nptel.ac.in).
- **Papers (classics):** Milner, "A Theory of Type Polymorphism in Programming" (JCSS, 1978); Damas and Milner, "Principal type-schemes for functional programs" (POPL 1982); Reynolds, "Types, Abstraction and Parametric Polymorphism" (1983); Cardelli and Wegner, "On Understanding Types, Data Abstraction, and Polymorphism" (ACM Computing Surveys, 1985); Mitchell and Plotkin, "Abstract types have existential type" (TOPLAS, 1988); Wadler and Blott, "How to make ad-hoc polymorphism less ad hoc" (POPL 1989); Wadler, ["Theorems for free!"](https://homepages.inf.ed.ac.uk/wadler/topics/parametricity.html) (FPCA 1989); Wright and Felleisen, "A Syntactic Approach to Type Soundness" (Information and Computation, 1994); Mairson, "Deciding ML typability is complete for deterministic exponential time" (POPL 1990); Wells, "Typability and type checking in System F are equivalent and undecidable" (APAL, 1999).
- **Papers (modern):** Siek and Taha, "Gradual Typing for Functional Languages" (Scheme Workshop 2006); Wadler and Findler, "Well-typed programs can't be blamed" (ESOP 2009); Takikawa et al., "Is Sound Gradual Typing Dead?" (POPL 2016); Aydemir et al., "Mechanized Metatheory for the Masses: The PoplMark Challenge" (TPHOLs 2005); Jung et al., ["RustBelt"](https://plv.mpi-sws.org/rustbelt/popl18/) (POPL 2018) and ["Stacked Borrows"](https://plv.mpi-sws.org/rustbelt/stacked-borrows/) (POPL 2020); Plotkin and Pretnar, "Handlers of Algebraic Effects" (ESOP 2009); Sivaramakrishnan et al., "Retrofitting Effect Handlers onto OCaml" (PLDI 2021); Vazou et al., "Refinement Types for Haskell" (ICFP 2014) and Jhala and Vazou, ["Refinement Types: A Tutorial"](https://arxiv.org/abs/2010.07763) (2021); Brady, ["Idris 2: Quantitative Type Theory in Practice"](https://arxiv.org/abs/2104.00480) (ECOOP 2021); Polikarpova, Kuraj and Solar-Lezama, "Program Synthesis from Polymorphic Refinement Types" (PLDI 2016); Amin et al., "The Essence of Dependent Object Types" (2016).
- **Language documentation:** [The Rust Reference](https://doc.rust-lang.org/reference/) and [Rust RFCs](https://rust-lang.github.io/rfcs/); [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html); [Java Language Specification](https://docs.oracle.com/javase/specs/); [PEP 484](https://peps.python.org/pep-0484/) and [PEP 695](https://peps.python.org/pep-0695/); [Go type parameters proposal](https://go.googlesource.com/proposal/+/refs/heads/master/design/43651-type-parameters.md); [Scala 3 reference](https://docs.scala-lang.org/scala3/reference/); [Koka](https://koka-lang.github.io/koka/doc/index.html); [Liquid Haskell](https://ucsd-progsys.github.io/liquidhaskell/); [Idris 2](https://idris2.readthedocs.io/); [Agda](https://agda.readthedocs.io/); [Lean 4](https://lean-lang.org/); [Rocq](https://rocq-prover.org/); [Miri](https://github.com/rust-lang/miri).
- **Paid, worth it:** Nielson and Nielson, *Semantics with Applications*; Krishnamurthi, *Programming Languages: Application and Interpretation* (free online, also in print).

## Sources

All checked October 2026.

- Microsoft, "Announcing TypeScript 7.0" (8 Jul 2026) — https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/
- Jung, Jourdan, Krebbers and Dreyer, "RustBelt: Securing the Foundations of the Rust Programming Language" (POPL 2018) — https://plv.mpi-sws.org/rustbelt/popl18/ ; "Stacked Borrows: An Aliasing Model for Rust" (POPL 2020) — https://plv.mpi-sws.org/rustbelt/stacked-borrows/
- PEP 484, "Type Hints" — https://peps.python.org/pep-0484/ ; PEP 695, "Type Parameter Syntax" (Python 3.12) — https://peps.python.org/pep-0695/
- Go, "Type Parameters Proposal" (accepted; shipped in Go 1.18) — https://go.googlesource.com/proposal/+/refs/heads/master/design/43651-type-parameters.md
- TypeScript handbook, type compatibility and `strictFunctionTypes` — https://www.typescriptlang.org/docs/handbook/intro.html ; tsconfig reference — https://www.typescriptlang.org/tsconfig/
- "Can LLMs Write Correct TLA+ Specifications?" (arXiv 2606.05792, Jun 2026) — https://arxiv.org/abs/2606.05792 ; AlgoVeri (arXiv 2602.09464, Feb 2026) — https://arxiv.org/abs/2602.09464
- Jhala and Vazou, "Refinement Types: A Tutorial" (arXiv 2010.07763) — https://arxiv.org/abs/2010.07763
- Brady, "Idris 2: Quantitative Type Theory in Practice" (arXiv 2104.00480; ECOOP 2021) — https://arxiv.org/abs/2104.00480
- Software Foundations volume 2, *Programming Language Foundations* — https://softwarefoundations.cis.upenn.edu/plf-current/ ; *Programming Language Foundations in Agda* — https://plfa.github.io/

Cited by title, author and year without a URL because no single stable canonical link exists: Pierce, *Types and Programming Languages* (2002); Hoare's talk "Null References: The Billion Dollar Mistake" (QCon London, 2009); and the classic papers listed under **Papers (classics)** that are behind publisher paywalls.

_Last reviewed: 2026-10_
