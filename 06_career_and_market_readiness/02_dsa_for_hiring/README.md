# DSA for hiring: patterns, practice and proof

| Covers | Pages | Practice volume | Use with |
|---|---|---|---|
| The 21 patterns coding rounds actually test, with templates, complexity, bug lists, problem sets and AI-era drills | 21 pattern pages in [`patterns/`](#3-the-21-patterns) | ≈ 191 hours · 279 problems · 94 marked ★ as the must-do core | [CAR301](../../05_shared_years_3_to_5/CAR301_career_lab_i_dsa_mastery_portfolio_and_open/README.md) (Year 3) · [CAR401](../../05_shared_years_3_to_5/CAR401_career_lab_ii_interviews_system_design_and_ai/README.md) (Year 4) · [System design](../03_system_design/README.md) · [AI-driven interviews](../04_ai_driven_interviews/README.md) |

This section is the **interview-and-practice layer** on top of the algorithms courses. It does not re-teach data structures: [FND112](../../01_year_1_foundations/semester_2/FND112_data_structures_and_algorithms_i/README.md) and [CS201](../../02_year_2_core_computer_science/semester_3/CS201_algorithms_and_complexity/README.md) do that, with proofs. What this section adds is the thing a course cannot give you: the ability to **recognise which of about twenty ideas a problem wants within two minutes**, write it correctly from a blank file in under thirty, state its complexity without thinking, and do all of that while a stranger watches and no assistant is allowed.

That skill is still the first gate in most hiring loops, and it is now also the one most affected by AI tools — in both directions. Assistants solve standard problems instantly, so solving them is no longer evidence; but several employers now hand you generated code and ask what is wrong with it, which is a different skill that these pages drill explicitly.

| You need first | Where it is taught |
|---|---|
| Arrays, hash tables, linked lists, stacks, queues, trees, heaps, graphs, recursion | [FND112 · Data Structures and Algorithms I](../../01_year_1_foundations/semester_2/FND112_data_structures_and_algorithms_i/README.md) |
| Complexity analysis, invariants, divide and conquer, greedy proofs, dynamic programming, graph algorithms, NP-hardness | [CS201 · Algorithms and Complexity](../../02_year_2_core_computer_science/semester_3/CS201_algorithms_and_complexity/README.md) |
| Fluent Python, and one typed language for interviews that require it | [FND101](../../01_year_1_foundations/semester_1/FND101_programming_i_computational_thinking_with_python/README.md), [FND111](../../01_year_1_foundations/semester_2/FND111_programming_ii_object_oriented_and_typed/README.md) |
| SQL, which many online assessments test alongside algorithms | [FND115 · Databases I](../../01_year_1_foundations/semester_2/FND115_databases_i_data_modeling_and_sql/README.md) |

If you have not done FND112 and CS201, do not start here. Pattern practice without the underlying structures produces someone who can recite a template and cannot debug it.

## What is in this folder

Every pattern page has the same seven parts, so you always know where to look:

| Part | What it gives you |
|---|---|
| **Recognise it** | A table of problem phrasings → the idea they signal. This is the part that wins timed rounds |
| **Core templates** | Two to five code templates with the invariant stated, written to be typed from memory |
| **Complexity** | Time and extra space per template, so the answer is automatic when asked |
| **Common bugs** | The specific failures that cost people offers: off-by-one, insert-before-check, non-canonical keys, language traps (Java `Integer` identity, Python mutable defaults, late-bound indices) |
| **Problems (easy → hard)** | A curated set with what each one teaches, and which public list it belongs to (**B75** Blind 75 · **N150** NeetCode 150 · **N250** NeetCode 250). ★ marks the must-do core |
| **AI-era exercises** | Generated solutions that pass the sample and are wrong. You find the bug, give the input family that exposes it, and prove the real complexity by measurement |
| **You own this pattern when** | The exit condition, in terms of what you can do under a clock, not how many problems you have done |

## 1. How coding rounds are tested now

### 1.1 The shape of the round

| Format | Typical shape | What it measures |
|---|---|---|
| Online assessment (OA) | 2–4 auto-graded problems in 60–120 minutes, usually proctored. CodeSignal's General Coding Assessment is 4 questions in 70 minutes by default, and its rules page states that AI use is not allowed ([CodeSignal](https://support.codesignal.com/hc/en-us/articles/360051960134-General-Coding-Assessment-GCA-Rules-and-Setup)) | Speed, hidden-test correctness, nerve |
| Live coding | 45–60 minutes, one or two problems, interviewer present | Problem framing, communication, debugging, complexity reasoning |
| Debugging / code review round | Fix failing code, or find the defects in code you are given | Reading unfamiliar code, which is growing as a counter to generated solutions (**analysis**) |
| Aptitude or centre-based test | Common in Indian campus hiring. TCS iON's National Qualifier Test runs only in authorised exam centres, and the score is valid for two years across participating companies ([TCS iON](https://www.tcsion.com/hub/national-qualifier-test/)) | Eligibility filtering before any technical round |
| Pair-programming or take-home | Longer, realistic task, sometimes AI-allowed | Working style, tests, verification |

### 1.2 AI policies differ per employer, so read the instructions

- **Expected.** Canva says it "now expect[s] Backend, Machine Learning and Frontend engineering candidates to use AI tools" and assesses whether candidates can "identify and fix issues in AI-generated code" ([Canva Engineering, Jun 2025](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/)).
- **Allowed in one round.** Meta told employees it would let some coding candidates use an AI assistant, as "more representative of the developer environment that our future employees will work in" ([404 Media, Jul 2025](https://www.404media.co/meta-is-going-to-let-job-candidates-use-ai-during-coding-tests/)).
- **Banned unless stated.** Anthropic's candidate guidance says live interviews are "all you–no AI assistance unless we indicate otherwise" ([Anthropic](https://www.anthropic.com/candidate-ai-guidance)). Amazon's guidance asks candidates not to use generative AI tools during interviews unless explicitly permitted, with disqualification as the stated consequence (reported Feb–Mar 2025).
- **Banned, with a reason given.** Goldman Sachs prohibits "any external sources, including ChatGPT" in campus interviews: "We want to hear from our applicants in their own voice" ([Fortune, Jun 2025](https://www.yahoo.com/news/goldman-sachs-wants-students-stop-210747496.html)).
- **Some rounds are moving back in person.** CNBC reported that Google's chief executive suggested in a February 2025 town hall that "some fraction of the interviews" be in person, in a story about AI tools used to cheat remotely ([CNBC, Mar 2025](https://www.cnbc.com/2025/03/09/google-ai-interview-coder-cheat.html)).

The full picture, with more employers and the proctoring details, is in [04 AI-driven interviews](../04_ai_driven_interviews/README.md).

**What follows from this (analysis).** Train two separate abilities and keep them separate.

1. **AI-off solving.** Every must-do problem, timed, from a blank file. This is what the banned-AI rounds measure, and it is the only version that builds the recognition speed the allowed-AI rounds also depend on.
2. **Verification.** Reading a generated solution and finding what is wrong with it: the missing edge case, the wrong traversal for the question asked, the complexity claim that is false. That is what the **AI-era exercises** on every pattern page are for, and it is the fastest-growing part of these rounds.

## 2. The method: patterns, not problem counts

**Problem count is the wrong metric.** Three hundred problems solved by reading the editorial teaches less than eighty solved cold, logged honestly and re-solved on a schedule. Use this loop:

1. **Read and restate.** Say the problem back in one sentence, name the constraints, and state the brute force with its complexity. If you cannot, you have misread it — the single most common failure in the error taxonomy.
2. **Name the pattern before typing.** Use the **Recognise it** table. Give yourself two minutes. If no pattern fits, say which two are closest and why neither works; that is the thinking an interviewer is scoring.
3. **State the invariant, then write.** "The window always contains at most k distinct characters." "`lo` is always a feasible answer." Code written after the invariant is usually correct the first time.
4. **Test before you claim.** Empty input, one element, duplicates, maximum size, and the adversarial case for your pattern.
5. **Log the failure type, not the problem.** Misread · wrong pattern · off-by-one · wrong complexity · missed edge case · too slow to type. After twenty problems the log tells you which drill to repeat; a list of problem names tells you nothing.
6. **Re-solve, do not re-read.** Spaced repetition at 1, 7 and 30 days, with flashcards in the form *trigger → pattern*. Re-reading a solution feels like learning and transfers badly.
7. **Then, and only then, bring in an assistant.** After you have an accepted solution, ask for a critique and a second approach; verify every claim it makes about complexity by timing with doubling inputs.

## 3. The 21 patterns

Work top to bottom. The three tiers are a dependency order, not a difficulty order: later patterns reuse the earlier ones' invariants.

### Tier 1 · Linear and sequential thinking (weeks 1–5)

| # | Pattern | Theory first | Time | Problems (★ must-do) |
|---|---|---|---|---|
| 01 | [Arrays and hashing](patterns/01_arrays_and_hashing.md) | FND112 ch. 3, 6 | ~8 h | 15 (6) |
| 02 | [Two pointers](patterns/02_two_pointers.md) | FND112 4.1, 4.2, 4.5 | ~8 h | 15 (5) |
| 03 | [Sliding window](patterns/03_sliding_window.md) | FND112 4.3, 4.4 | ~10 h | 13 (6) |
| 04 | [Prefix sums and difference arrays](patterns/04_prefix_sums.md) | FND112 3.3 | ~8 h | 13 (4) |
| 05 | [Binary search, including search on the answer](patterns/05_binary_search.md) | FND112 7.5, 7.6; CS201 1.2 | ~10 h | 15 (5) |
| 06 | [Stack and monotonic stack](patterns/06_stack_and_monotonic_stack.md) | FND112 5.3 | ~10 h | 15 (5) |
| 07 | [Linked lists](patterns/07_linked_lists.md) | FND112 5.1, 5.2 | ~8 h | 15 (6) |

### Tier 2 · Trees, ordering and graphs (weeks 6–11)

| # | Pattern | Theory first | Time | Problems (★ must-do) |
|---|---|---|---|---|
| 08 | [Binary trees: DFS and BFS](patterns/08_trees_dfs_bfs.md) | FND112 8.1, 8.2, 8.5 | ~12 h | 15 (8) |
| 09 | [Binary search trees and ordered maps](patterns/09_binary_search_trees.md) | FND112 8.3 | ~7 h | 12 (3) |
| 10 | [Heaps, top-k and two heaps](patterns/10_heaps_and_top_k.md) | FND112 ch. 9 | ~8 h | 12 (4) |
| 11 | [Intervals and sweep line](patterns/11_intervals.md) | CS201 4.1, 4.2 | ~7 h | 12 (4) |
| 12 | [Greedy](patterns/12_greedy.md) | CS201 ch. 4 | ~8 h | 12 (4) |
| 13 | [Backtracking](patterns/13_backtracking.md) | FND112 2.5 | ~10 h | 15 (5) |
| 14 | [Graphs: BFS, DFS and grids](patterns/14_graphs_bfs_dfs.md) | FND112 ch. 10; CS201 ch. 6 | ~12 h | 15 (5) |
| 15 | [Topological sort and DAGs](patterns/15_topological_sort.md) | FND112 10.3, 10.4; CS201 6.3 | ~7 h | 11 (3) |
| 16 | [Union-find (disjoint set union)](patterns/16_union_find.md) | CS201 3.4, 7.4 | ~7 h | 13 (3) |
| 17 | [Weighted shortest paths](patterns/17_shortest_paths.md) | CS201 ch. 7 | ~9 h | 10 (2) |
| 18 | [Tries (prefix trees)](patterns/18_tries.md) | FND112 8.4; CS201 9.3 | ~6 h | 11 (3) |

### Tier 3 · Dynamic programming (weeks 12–16)

| # | Pattern | Theory first | Time | Problems (★ must-do) |
|---|---|---|---|---|
| 19 | [Dynamic programming in one dimension](patterns/19_dp_1d.md) | FND112 2.4; CS201 ch. 5 | ~14 h | 15 (6) |
| 20 | [Grid, interval and game DP](patterns/20_dp_2d_grid.md) | CS201 5.1, 5.4 | ~10 h | 12 (3) |
| 21 | [DP on subsequences, strings and knapsack](patterns/21_dp_subsequences_knapsack.md) | CS201 5.2, 5.3 | ~12 h | 13 (4) |

**Total: ≈ 191 hours, 279 problems, 94 marked ★.** At 12 hours a week that is one 16-week semester, which is exactly how [CAR301](../../05_shared_years_3_to_5/CAR301_career_lab_i_dsa_mastery_portfolio_and_open/README.md) schedules it. If you have less time, do the 94 ★ problems and all 21 **Recognise it** tables; skip the long tail, not the recognition work.

## 4. The 16-week plan

About 12 hours a week: roughly 8 on new patterns, 3 on timed re-solving, 1 on the AI-era exercises. "AI-off" means no assistant until the problem is accepted.

| Week | Patterns | Timed work (AI-off) | Deliverable |
|---|---|---|---|
| 1 | Baseline, then 01 | One 90-minute diagnostic set before you start anything | Baseline score and the error ledger, created |
| 2 | 02, 03 | 3 timed problems | 15 *trigger → pattern* flashcards |
| 3 | 03, 04 | 3 timed problems; re-solve week 1 | Error ledger reviewed: name your top failure type |
| 4 | 05 | 3 timed problems, one of them "search on the answer" | Write the binary-search template from memory, twice, correctly |
| 5 | 06, 07 | 3 timed problems; first mock OA (2 problems, 70 minutes) | OA score and a note on what the clock cost you |
| 6 | 08 | 4 timed problems | Implement iterative DFS and level-order BFS from memory |
| 7 | 09, 10 | 3 timed problems; re-solve weeks 2–3 | 40 flashcards total |
| 8 | 11, 12 | 3 timed problems, one greedy with a counterexample written out | A one-page note: when greedy fails and how you check |
| 9 | 13 | 3 timed problems | A backtracking skeleton you can type in under five minutes |
| 10 | 14 | 10 **modelling-only** drills: name the nodes and edges, write no code | Graph-modelling sheet; 3 timed graph problems |
| 11 | 15, 16, 17, 18 | 4 timed problems across the four patterns | Implement union-find with both optimisations, and Dijkstra, from memory |
| 12 | 19 | Write the recurrence before any code, for 10 problems | Recurrence sheet (state, transition, base case, order) |
| 13 | 19, 20 | 3 timed DP problems | Convert one top-down solution to a tabulation and reduce its space |
| 14 | 21 | 3 timed problems; second mock OA (3 problems, 90 minutes) | OA score compared with week 5 |
| 15 | Mixed | 4 unseen problems at 35–45 minutes each, thinking aloud, recorded | Self-score with the [interview rubrics](../04_ai_driven_interviews/rubrics.md) |
| 16 | Mixed | Two peer mocks and one LLM mock using the [mock kit](../04_ai_driven_interviews/how_to_run_a_mock_with_any_llm.md) | Final ledger: patterns owned, three weakest, the drill for each |

**Mastery gate for this section.** You are ready when, with AI off, you can take an unseen medium problem and in 35 minutes state the constraints and brute force, name the pattern and the invariant, write a correct solution from a blank file, give its time and space complexity unprompted, and test it on empty, single, duplicate, maximum and adversarial inputs — and when, for any of the 21 patterns, you can type its main template from memory and explain one of its common bugs. Hard problems should take 45 minutes with a hint. Separately, given a generated solution to a problem you know, you can find its defect and name the input family that exposes it.

## 5. How this connects to the courses

### CAR301 · Career Lab I (Year 3, semester 6)

[CAR301](../../05_shared_years_3_to_5/CAR301_career_lab_i_dsa_mastery_portfolio_and_open/README.md) is the course that **runs this track for credit**. It does not contain DSA content — this folder is the content. CAR301 supplies the schedule, the practice method and the assessment:

- its Chapter 2 runs the Tier 1 patterns plus the first tree, heap and interval work on a faster clock (weeks 1–5), Chapter 3 covers graphs, dynamic programming and the advanced structures (weeks 6–10), and Chapter 4 covers speed, communication and contest conditions (weeks 11–14); if you are not taking the course, use the gentler 16-week plan in section 4 instead;
- it requires the **error ledger** (problem, time, pattern, error type) and the spaced-repetition schedule described in section 2 above;
- its gate is the AI-off one: unseen medium and hard problems in 35–45 minutes with constraints, complexity and tests stated aloud;
- it runs in parallel with a first merged open-source contribution and the portfolio work in [06 Portfolio, resume and GitHub](../06_portfolio_resume_github/README.md), because an algorithm log alone has never been enough evidence.

Do the diagnostic in week 1 of CAR301 and keep the ledger from day one; the course assesses the data, not just the final score.

### CAR401 · Career Lab II (Year 4, semester 8)

[CAR401](../../05_shared_years_3_to_5/CAR401_career_lab_ii_interviews_system_design_and_ai/README.md) assumes this track is **done** and shifts to full loops: [system design](../03_system_design/README.md), the role-specific rounds in [04 AI-driven interviews](../04_ai_driven_interviews/README.md), behavioural rounds, and simulation days. Coding does not disappear — it becomes maintenance:

- keep the ★ problems alive with spaced repetition rather than new volume, so a screen never fails you while you are preparing design rounds;
- the AI-era exercises here are the same skill CAR401 tests at larger scale, where you critique a generated *design* instead of a generated function;
- by CAR401 your evidence should be a timed-performance log plus shipped projects, which is what the [job search pipeline](../07_job_search_offers_negotiation/applications_pipeline.md) schedules around.

If an application pipeline shows responses but failed online assessments, the diagnosis is almost always here: pattern recognition speed or accuracy under the clock. Go back to section 4 and re-run the timed weeks.

## Resources (free first)

- **Problem platforms:** [LeetCode](https://leetcode.com/) · [CSES Problem Set](https://cses.fi/problemset/) (excellent, free, no editorial crutch) · [Codeforces](https://codeforces.com/) · [CodeChef](https://www.codechef.com/) · [AtCoder](https://atcoder.jp/) · [HackerRank](https://www.hackerrank.com/)
- **Curated lists and guides:** [NeetCode roadmap](https://neetcode.io/roadmap) · [Tech Interview Handbook](https://www.techinterviewhandbook.org/coding-interview-prep/) · [USACO Guide](https://usaco.guide/) (free, strongest explanations of DP and graphs)
- **Theory:** [MIT 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) · [CS201](../../02_year_2_core_computer_science/semester_3/CS201_algorithms_and_complexity/README.md) and [FND112](../../01_year_1_foundations/semester_2/FND112_data_structures_and_algorithms_i/README.md) in this curriculum · Erickson, *Algorithms* (free textbook) — https://jeffe.cs.illinois.edu/teaching/algorithms/
- **Spaced repetition:** [Anki](https://apps.ankiweb.net/)
- **Mocks:** [the mock kit for any LLM](../04_ai_driven_interviews/how_to_run_a_mock_with_any_llm.md) · [rubrics](../04_ai_driven_interviews/rubrics.md) · a peer, which is still better than either
- Paid and optional: *Cracking the Coding Interview* and similar books are useful for prompt lists only; their complexity claims should be checked against the pattern pages here.

## Sources

All checked October 2026.

- CodeSignal, General Coding Assessment rules and setup (4 questions in 70 minutes by default; AI use not allowed) — https://support.codesignal.com/hc/en-us/articles/360051960134-General-Coding-Assessment-GCA-Rules-and-Setup
- TCS iON, National Qualifier Test (authorised exam centres; score valid two years) — https://www.tcsion.com/hub/national-qualifier-test/
- Canva Engineering, "Yes, You Can Use AI in Our Interviews" (11 Jun 2025) — https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/
- 404 Media, "Meta Is Going to Let Job Candidates Use AI During Coding Tests" (29 Jul 2025) — https://www.404media.co/meta-is-going-to-let-job-candidates-use-ai-during-coding-tests/
- Anthropic, candidate AI guidance — https://www.anthropic.com/candidate-ai-guidance
- Amazon candidate guidance on generative AI in interviews, as reported by Business Insider (Feb 2025) via ITPro (Mar 2025) — https://itpro.com/business/careers-and-training/amazon-bans-ai-tools-during-job-interviews
- Fortune, Goldman Sachs campus interview policy (Jun 2025) — https://www.yahoo.com/news/goldman-sachs-wants-students-stop-210747496.html
- CNBC, on AI tools used to cheat in remote interviews and the shift back to in-person rounds (9 Mar 2025) — https://www.cnbc.com/2025/03/09/google-ai-interview-coder-cheat.html
- Employer-by-employer AI policies, proctoring and loop structure: [04 AI-driven interviews](../04_ai_driven_interviews/README.md) and its sources
- Problem-list memberships (Blind 75, NeetCode 150 and 250) are recorded per problem on each pattern page.

_Last reviewed: 2026-10_
