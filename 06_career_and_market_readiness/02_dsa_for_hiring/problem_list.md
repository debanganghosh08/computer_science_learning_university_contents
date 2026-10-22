# The must-do core: the problem list

| What this is | Size | Time | Read with |
|---|---|---|---|
| Every problem marked ★ on the 21 pattern pages, in one list, in learning order | **94 problems** (14 easy · 67 medium · 13 hard) across 21 patterns | ≈ 60–75 hours of cold solving, plus the review schedule | [Section overview](README.md) · the [pattern pages](README.md#3-the-21-patterns) · [CAR301](../../05_shared_years_3_to_5/CAR301_career_lab_i_dsa_mastery_portfolio_and_open/README.md) · [rubrics](../04_ai_driven_interviews/rubrics.md) |

This page is an **index, not new content**. Each pattern page in [`patterns/`](README.md#3-the-21-patterns) marks a few of its problems ★; those marks are the editorial judgement, and this page collects all of them so you can see the core as one list, work it in order, and track it. The "must-do 100" is the round number this list is known by in the pattern pages; the actual count, as of this review, is **94**. If a pattern page's ★ marks change, this page changes with it — the pattern pages are the source of truth.

**What a ★ means.** Not "famous". A problem is starred when it carries a template, an invariant or a failure mode that the pattern's other problems reuse. Starred problems are the ones you should be able to re-derive from a blank file at any point in a job search, for years, not the ones you have seen once. 58 of the 94 are also in Blind 75, which is a sign that the public lists and these pages converge on the same core, not a reason to swap one for the other: this list is ordered by the dependency order of the 21 patterns, and Blind 75 is not ordered at all.

**What this list is not.** It is not a sufficient amount of practice on its own. The pattern pages hold 279 problems; the extra 185 are the repetition that makes recognition automatic, and the hard ones at the end of each page are where the interesting failures live. The order of priority inside each pattern is: read **Recognise it** → type the **Core templates** from memory → do the ★ problems cold → do the rest → do the **AI-era exercises**. If you have to cut something, cut the long tail, never the Recognise-it tables.

---

## 1. How to work the list

The loop is the one in [section 2 of the overview](README.md#2-the-method-patterns-not-problem-counts). In the specific form it takes on this list:

1. **Go in order.** Patterns 01 → 21, and inside a pattern, top to bottom. The order is a dependency order: the monotonic deque in Sliding Window Maximum (#17) is the stack idea from pattern 06 applied to a window; Word Search II (#81) is pattern 13's backtracking guided by pattern 18's trie; Burst Balloons (#90) only makes sense once one-dimensional DP (#82–87) is automatic. Jumping ahead to the famous hard problems is the most common way to waste a month.
2. **Open the pattern page first, not the problem.** Read **Recognise it**, type the main template from memory once, and only then open problem one. A starred problem solved before its template is memorised teaches you that problem; solved after, it teaches you the pattern.
3. **Solve cold, AI off, with a clock.** 20 minutes for an easy, 30 for a medium, 45 for a hard. No editorial, no hints, no assistant until the judge accepts your code.
4. **When the clock runs out, stop and read the pattern page** — not the editorial. Nine times in ten the thing you were missing is on it, under **Common bugs**. Then re-solve from blank, and mark the attempt as a failure in the ledger even though it now passes. That is what makes the 7-day review catch it.
5. **Write the complexity down before you submit**, time and extra space, including the cost of the sort or the heap you used. Saying it out loud under pressure is a separate skill from knowing it, and it is scored ([rubrics §2](../04_ai_driven_interviews/rubrics.md#2-problem-solving)).
6. **Test before you claim**, every time: empty, one element, all-equal, maximum size, and the adversarial case for the pattern (duplicates for rotated binary search, a single enormous element for a window, a cycle for a DAG).
7. **Log the error type, not the problem.** Section 2.
8. **Then bring in an assistant.** Ask for a critique and a second approach, and verify every complexity claim it makes by timing on doubling inputs. The pattern page's **AI-era exercises** drill the same skill deliberately.

**The two-minute rule.** Before typing anything, name the pattern. If you cannot in two minutes, write down the two patterns that are closest and one sentence on why each fails, *then* look. Interviewers score that sentence; a correct answer that arrived with no visible reasoning scores worse than a wrong one that showed it.

---

## 2. The practice method: spaced repetition and the error ledger

Solving 94 problems once produces someone who has solved 94 problems once. The two mechanisms below are what turn them into recall, and both are required by [CAR301](../../05_shared_years_3_to_5/CAR301_career_lab_i_dsa_mastery_portfolio_and_open/README.md) (lesson 1.4, the evidence ledger, and 2.1, the error taxonomy).

### 2.1 Re-solve, do not re-read

Each problem is reviewed at **+1 day, +7 days and +30 days** after the first accepted solution. A review is a *re-solve from a blank file*, not a read of your old answer:

| Review | Time budget | Pass condition |
|---|---|---|
| **+1 day** | Half the original budget | Correct, from blank, with the invariant stated aloud first |
| **+7 days** | Half again | Correct first try, complexity given unprompted |
| **+30 days** | 10 minutes for easy, 15 for medium, 20 for hard | Correct first try, and you can name one common bug of the pattern |

**Failure rule.** A failed review resets that problem to +1 day. A problem failed twice at the same interval is not a problem you need to re-solve, it is a *template you have not memorised*: go back to the pattern page's **Core templates**, type it five times, and resume.

**Retirement rule.** After a clean +30-day review, the problem leaves the schedule. It comes back only in mixed timed sets (weeks 15–16 of the plan) or if a problem from the same pattern fails. Keeping all 94 in permanent rotation is how people spend a year on preparation; the point of the ledger is to stop reviewing what is already automatic.

Why re-solving and not re-reading: re-reading a solution produces strong recognition and almost no recall, which is exactly the wrong way round for a timed round where nothing is in front of you. Use [Anki](https://apps.ankiweb.net/) or any spaced-repetition tool for the flashcards in 2.3, and a plain spreadsheet for the problems.

### 2.2 The error ledger and its six error types

The ledger records **why** an attempt failed, in one of six categories (CAR301's taxonomy). The categories exist because each one has a different drill:

| Error type | What it means | The drill that fixes it |
|---|---|---|
| **Misread** | You solved a different problem: missed a constraint, a "non-empty", a "sorted", a "return the index not the value" | Before coding, restate the problem in one sentence and read the constraints aloud. Ten restatements, no coding, is a 20-minute drill |
| **Wrong pattern** | You reached for the wrong idea and had to restart | Recognise-it drills: 20 problem statements, name the pattern only, no code (10 minutes) |
| **Off-by-one** | Boundaries: `lo <= hi` versus `lo < hi`, inclusive versus exclusive window ends, `n - 1` | Re-type the pattern's template from memory with the invariant written as a comment above the loop; then test on arrays of length 0, 1 and 2 |
| **Wrong complexity** | You stated it wrongly, or did not notice the hidden `O(n)` inside a loop (string slicing, `list.pop(0)`, `in` on a list) | Write the complexity before submitting, then verify by timing on doubling inputs |
| **Missed edge case** | Accepted locally, failed on hidden tests: empty, duplicates, negatives, overflow, single node, cycle | Keep one standing checklist per pattern and run it before every submit |
| **Too slow to type** | The approach was right and the clock beat you | Template typing against a stopwatch. The target is on the pattern page's exit condition |

One row per *attempt*, not per problem. The value of the ledger is the distribution: after twenty problems, one of the six types will own a third of your failures, and that tells you the drill for next week. A list of problem names tells you nothing.

### 2.3 Flashcards: trigger → pattern

The cards are not "how do I solve Coin Change". They are one-way, **trigger → pattern**, taken from the **Recognise it** tables:

```
Front: "longest / shortest subarray with at most k distinct"
Back:  variable-size sliding window; invariant: window always valid after the shrink loop

Front: "minimise the maximum" / "smallest capacity such that it fits in D days"
Back:  binary search on the answer + an O(n) greedy feasibility check; lo is never feasible, hi always is

Front: "count the ways" with no ordering constraint
Back:  knapsack-style DP; items in the outer loop → combinations, amount outer → permutations
```

Target: about 15 cards by week 2, 40 by week 7, and roughly 100 by the end — two to six per pattern. Cards are cheap to make while the failure is fresh; make them at the moment of the mistake, never in a batch at the end.

### 2.4 The ledger template

Copy this into a spreadsheet (one row per attempt) or keep it as a markdown table in your notes:

```markdown
| # | Problem | Pattern | Date | Cold or review | Minutes | Outcome | Error type | Note / the fix | Next review |
|---|---|---|---|---|---|---|---|---|---|
| 13 | Longest Substring Without Repeating | 03 | 2026-10-14 | cold | 31 | failed, then passed | off-by-one | shrank before recording the answer | 2026-10-15 |
| 13 | Longest Substring Without Repeating | 03 | 2026-10-15 | +1 d | 9 | passed | — | invariant stated first, correct first try | 2026-10-22 |
| 85 | Coin Change | 19 | 2026-10-16 | cold | 34 | passed | wrong complexity | claimed O(n), it is O(amount x coins) | 2026-10-17 |
```

Four columns do the work: **error type** tells you the drill, **minutes** tells you whether you are getting faster, **cold or review** stops you from flattering yourself with reviews, and **next review** is the schedule. Keep it from day one: CAR301 assesses the data in this ledger, not only the final score, and in a real job search it is the only honest answer to "what am I weakest at".

---

## 3. The list

94 problems in learning order. Columns: **Level** is the judge's own difficulty label; **Lists** records membership of the public lists (**B75** Blind 75 · **N150** NeetCode 150 · **N250** NeetCode 250), blank where a problem is on none of them and is starred here anyway; **Why it is on the list** is what you lose by skipping it.

Three problems are behind LeetCode's paywall; a free mirror is given for each, and neither version is required — the pattern matters, not the judge.

### Tier 1 · Linear and sequential thinking (#1–37)

#### [01 · Arrays and hashing](patterns/01_arrays_and_hashing.md) — 6 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 1 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | B75 · N150 · N250 | The cheapest possible example of trading memory for time, and the first place to practise saying "or I sort it in O(n log n) and use no extra space" |
| 2 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | B75 · N150 · N250 | Counting as a data structure. Also the first follow-up you will be asked: what changes when the input is not 26 lower-case letters |
| 3 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | B75 · N150 · N250 | Complement lookup, and the insert-after-check ordering whose reversal is the single most common hash-map bug |
| 4 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | B75 · N150 · N250 | Canonical keys: the idea that you can hash a *property* rather than a value. Reused in union-find (#76) and in autocomplete-style grouping |
| 5 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium | B75 · N150 · N250 | Two correct answers with different complexities (bucket by frequency, or a size-k heap), which is the shape of a good interview conversation |
| 6 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | B75 · N150 · N250 | Counting only from run starts. The amortised argument for why the nested loop is still O(n) is the kind of reasoning that distinguishes a hire |

#### [02 · Two pointers](patterns/02_two_pointers.md) — 5 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 7 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | B75 · N150 · N250 | Two pointers in their simplest form, and the discipline of skipping characters in place instead of building a cleaned copy |
| 8 | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium | N150 · N250 | The discard argument in its purest form: why moving a pointer can never lose the answer. Be able to prove this one |
| 9 | [3Sum](https://leetcode.com/problems/3sum/) | Medium | B75 · N150 · N250 | Fix one element, two-point the rest, and skip duplicates correctly. Duplicate skipping is where most submissions die |
| 10 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | B75 · N150 · N250 | An exchange argument you can state in one sentence: moving the taller side can never help |
| 11 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Hard | N150 · N250 | Three correct solutions (prefix maxima, two pointers, monotonic stack) at three space costs. The best single problem for practising "here are my options, here is what I would pick and why" |

#### [03 · Sliding window](patterns/03_sliding_window.md) — 6 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 12 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | B75 · N150 · N250 | A one-pass scan that keeps the best left end so far: the smallest version of the window idea, and the base case of several DP problems later |
| 13 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | B75 · N150 · N250 | The canonical variable window. Both the shrink-loop and the last-seen-jump forms, and the invariant written down |
| 14 | [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | Medium | B75 · N150 · N250 | Budget windows (at most k changes), and the subtle argument for why never decreasing the running max is still correct |
| 15 | [Permutation in String](https://leetcode.com/problems/permutation-in-string/) | Medium | N150 · N250 | Fixed-size window of counts, with an O(1) validity check. The template behind every "find all anagrams" variant |
| 16 | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Hard | B75 · N150 · N250 | The `formed` counter that makes validity O(1) instead of O(alphabet) per step. The hard window problem that actually appears in loops |
| 17 | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Hard | N150 · N250 | The monotonic deque: pattern 06's idea inside a window. Also the clearest "why is this amortised O(n)" explanation you will be asked for |

#### [04 · Prefix sums and difference arrays](patterns/04_prefix_sums.md) — 4 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 18 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | B75 · N150 · N250 | Prefix and suffix passes with no division, which is the constraint that makes the pattern visible. Then do it in O(1) extra space |
| 19 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | N250 | Prefix sums plus a hash map of *counts* — and the reason a sliding window is wrong here the moment negatives are allowed. Know that distinction cold |
| 20 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium | B75 · N150 · N250 | Kadane's algorithm, best understood as "best prefix difference so far". It is also the first DP recurrence most people meet without noticing |
| 21 | [Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | Hard | | A monotonic deque over prefix sums: the hardest honest use of this pattern, and proof you understand why negatives break the window argument |

#### [05 · Binary search](patterns/05_binary_search.md) — 5 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 22 | [Binary Search](https://leetcode.com/problems/binary-search/) | Easy | N150 · N250 | One template, one invariant, written down. Everyone can "do binary search" and most people cannot write a correct one from blank under a clock |
| 23 | [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Medium | | Lower and upper bound from the same template. If you can derive both, you never again guess at `<` versus `<=` |
| 24 | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Medium | B75 · N150 · N250 | Binary search on a predicate instead of a value, by comparing with the right end |
| 25 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Medium | B75 · N150 · N250 | "Which half is sorted" — plus the follow-up on duplicates, where the argument fails and the worst case becomes O(n). Say that unprompted |
| 26 | [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Medium | N150 · N250 | Search on the *answer*: the highest-value idea in this pattern, and the one candidates most often fail to recognise. Also integer ceilings without floats |

#### [06 · Stack and monotonic stack](patterns/06_stack_and_monotonic_stack.md) — 5 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 27 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | B75 · N150 · N250 | A stack as a model of nesting, and *both* failure modes: a wrong closer, and a non-empty stack at the end. People forget the second |
| 28 | [Min Stack](https://leetcode.com/problems/min-stack/) | Medium | N150 · N250 | Carrying an aggregate alongside each element — the design idea that makes O(1) queries possible. A design-flavoured problem you may also get as LLD |
| 29 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium | N150 · N250 | An operand stack, and truncating division toward zero, which differs between Python and Java and has cost people offers |
| 30 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Medium | N150 · N250 | Next greater element, phrased as distances. The monotonic stack template you should be able to type in under three minutes |
| 31 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Hard | N150 · N250 | Both boundaries of every bar from one pass. The hardest stack idea in interviews, and the base for maximal-rectangle variants (see #89) |

#### [07 · Linked lists](patterns/07_linked_lists.md) — 6 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 32 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy | B75 · N150 · N250 | The three-pointer reversal, iteratively and recursively. A component of #36 and of half the list problems that follow |
| 33 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy | B75 · N150 · N250 | The dummy-head plus tail idiom, which removes almost every special case in list code |
| 34 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Easy | B75 · N150 · N250 | Floyd's two-speed pointers in O(1) space, against the obvious visited-set answer. Know both and the trade |
| 35 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | B75 · N150 · N250 | Gap pointers started at a dummy, which is what makes "remove the head" stop being a special case |
| 36 | [Reorder List](https://leetcode.com/problems/reorder-list/) | Medium | B75 · N150 · N250 | Composition: find the middle, reverse the second half, weave. Interviewers like it because it tests whether your primitives are actually reusable |
| 37 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | B75 · N150 · N250 | Two O(N log k) solutions — a heap of heads, or pairwise divide and conquer — and the complexity argument for each. Bridges to pattern 10 |

### Tier 2 · Trees, ordering and graphs (#38–81)

#### [08 · Binary trees: DFS and BFS](patterns/08_trees_dfs_bfs.md) — 8 problems

The largest starred set in the list, because almost every tree problem in a real loop is one of these eight wearing a different hat.

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 38 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | B75 · N150 · N250 | The two shapes side by side: DFS that returns a value, BFS that counts levels. Write both |
| 39 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Easy | B75 · N150 · N250 | Pre-order transformation, and the smallest possible example of recursion that mutates structure |
| 40 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Easy | N150 · N250 | Return one thing (height) while updating another (the best answer so far). This split is the single most transferable trick in tree problems |
| 41 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium | B75 · N150 · N250 | BFS with an explicit level boundary. The template behind right-side view, level averages, zigzag and minimum depth |
| 42 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium | | Returning "found" signals upward and reading the two returns to decide. The general-tree version, which is much harder than the BST one (#46) |
| 43 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium | B75 · N150 · N250 | An index map to avoid O(n²), and the reason the problem requires distinct values. Tests whether you understand traversals rather than recite them |
| 44 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | B75 · N150 · N250 | #40's idea with negatives: the downward gain you return is not the answer you record. Clamping at zero is the step people miss |
| 45 | [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | Hard | B75 · N150 · N250 | You design the format, which makes it half a design question. Pre-order with null markers, and why the obvious comma-separated scheme breaks on string payloads |

#### [09 · Binary search trees and ordered maps](patterns/09_binary_search_trees.md) — 3 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 46 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Medium | B75 · N150 · N250 | The split point, in O(h) and with no recursion at all. Contrast with #42 and you have understood what the BST property buys |
| 47 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | Medium | B75 · N150 · N250 | Inherited bounds versus the local check that looks right and is wrong. The in-order-strictly-increasing alternative. A classic one-line bug |
| 48 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Medium | B75 · N150 · N250 | Early-exit in-order traversal, plus the follow-up that matters: subtree sizes when the query is frequent and the tree changes |

#### [10 · Heaps, top-k and two heaps](patterns/10_heaps_and_top_k.md) — 4 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 49 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium | N150 · N250 | Heap in O(n log k) against quickselect in O(n) expected, with the worst case stated honestly. The clearest heap-versus-selection conversation |
| 50 | [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Medium | N150 · N250 | A max-heap of size k, and comparing squared distances instead of calling a square root — a small decision that interviewers notice |
| 51 | [Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Medium | N150 · N250 | A heap with a cooldown queue, and the closed-form count that makes the heap unnecessary. Two very different correct answers |
| 52 | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Hard | B75 · N150 · N250 | Two heaps and the size-and-order invariant between them. The standard "streaming statistic" design question |

#### [11 · Intervals and sweep line](patterns/11_intervals.md) — 4 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 53 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Medium | B75 · N150 · N250 | Sort by start, extend the open interval with `max`. The base template for every calendar problem |
| 54 | [Insert Interval](https://leetcode.com/problems/insert-interval/) | Medium | B75 · N150 · N250 | Three phases in a single O(n) pass over already-sorted input. Resorting here is the lazy answer and is visibly worse |
| 55 | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Medium | B75 · N150 · N250 | Earliest-end-first greedy, with the exchange argument for its optimality. One of the few greedy choices you should be able to prove on a whiteboard |
| 56 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) (LeetCode Premium; free mirror [LintCode 919](https://www.lintcode.com/problem/919/)) | Medium | B75 · N150 · N250 | Sweep line over `+1/−1` events versus a heap of end times. Maximum concurrency is the shape of real capacity questions, which is why it is asked so often |

#### [12 · Greedy](patterns/12_greedy.md) — 4 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 57 | [Jump Game](https://leetcode.com/problems/jump-game/) | Medium | B75 · N150 · N250 | Farthest reach in one pass, after the DP solution has taught you why the greedy one is safe. Do it both ways |
| 58 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Medium | N150 · N250 | Greedy as implicit BFS layers. Seeing the same algorithm from two patterns is the point of starring it |
| 59 | [Gas Station](https://leetcode.com/problems/gas-station/) | Medium | N150 · N250 | Restart after a deficit, plus the argument that no skipped start could have worked. Without that argument it is a guess that happens to pass |
| 60 | [Partition Labels](https://leetcode.com/problems/partition-labels/) | Medium | N150 · N250 | Last-occurrence as the thing that decides the cut: a greedy whose correctness is obvious once you state the invariant, and opaque otherwise |

#### [13 · Backtracking](patterns/13_backtracking.md) — 5 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 61 | [Subsets](https://leetcode.com/problems/subsets/) | Medium | N150 · N250 | The choose / explore / unchoose skeleton at its smallest, and the 2ⁿ complexity argument |
| 62 | [Permutations](https://leetcode.com/problems/permutations/) | Medium | N150 · N250 | The `used` array, and n! leaves. Together with #61 it covers "which index do I recurse on" — the question behind every variant |
| 63 | [Combination Sum](https://leetcode.com/problems/combination-sum/) | Medium | B75 · N150 · N250 | Recursing on `i` rather than `i + 1` to allow reuse. One character separates this from Combination Sum II, which is the lesson |
| 64 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | N150 · N250 | Pruning by generating only valid prefixes instead of filtering at the leaves. The cheapest demonstration of why pruning matters |
| 65 | [Word Search](https://leetcode.com/problems/word-search/) | Medium | B75 · N150 · N250 | Grid DFS with mark and unmark, where forgetting the unmark produces a plausible wrong answer. Prerequisite for #81 |

#### [14 · Graphs: BFS, DFS and grids](patterns/14_graphs_bfs_dfs.md) — 5 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 66 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | B75 · N150 · N250 | Connected components on an implicit graph. The most-asked graph problem there is, and the one to have fully automatic |
| 67 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | Medium | B75 · N150 · N250 | An old-to-new map maintained during traversal, which is also how you handle cycles in serialization and in deep copies generally |
| 68 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | N150 · N250 | Multi-source BFS by layers, where the layer count *is* the answer. Also the unreachable-cell case people forget to check |
| 69 | [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Medium | B75 · N150 · N250 | Reversing the search direction to start from the targets — the reframing that turns an O(n²·mn) idea into a linear one |
| 70 | [Word Ladder](https://leetcode.com/problems/word-ladder/) | Hard | N150 · N250 | Building the graph is the problem, not traversing it. Wildcard buckets, and why BFS and not DFS. The best modelling drill in the list |

#### [15 · Topological sort and DAGs](patterns/15_topological_sort.md) — 3 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 71 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | B75 · N150 · N250 | Cycle detection, by Kahn's indegree count or by three-colour DFS. Know both, and which one you would write under pressure |
| 72 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium | N150 · N250 | Returning the order itself, which forces you to be precise about where you append and why the result can be empty |
| 73 | [Alien Dictionary](https://leetcode.com/problems/alien-dictionary/) (LeetCode Premium; free mirror [LintCode 892](https://www.lintcode.com/problem/892/)) | Hard | B75 · N150 · N250 | Deriving the edges from the input, including the invalid-prefix case that most solutions miss. Modelling plus topological sort in one problem |

#### [16 · Union-find](patterns/16_union_find.md) — 3 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 74 | [Redundant Connection](https://leetcode.com/problems/redundant-connection/) | Medium | N150 · N250 | The union that *fails* is the edge that closes a cycle. The cleanest reason to own this structure |
| 75 | [Number of Connected Components in an Undirected Graph](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/) (Premium; free mirror [LintCode 3651](https://www.lintcode.com/problem/3651/)) | Medium | B75 · N150 · N250 | Components counted as `n − successful unions`, with both optimisations (path compression, union by size) written from memory |
| 76 | [Accounts Merge](https://leetcode.com/problems/accounts-merge/) | Medium | N250 | Union on shared keys, where the elements are strings and the grouping is the output. The version of this pattern that looks like real data work |

#### [17 · Weighted shortest paths](patterns/17_shortest_paths.md) — 2 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 77 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Medium | N150 · N250 | Textbook Dijkstra with a lazy heap, including the stale-entry skip. If you can type this, you can type every weighted-path problem that appears in a loop |
| 78 | [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | Medium | N150 · N250 | Bellman-Ford limited to k+1 rounds, and the explanation of why plain Dijkstra is *wrong* here. Knowing when the famous algorithm does not apply is the skill |

#### [18 · Tries (prefix trees)](patterns/18_tries.md) — 3 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 79 | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | Medium | B75 · N150 · N250 | Nodes, children and the end-of-word flag, from blank. Also the structure behind the autocomplete [system design case study](../03_system_design/case_studies/11_search_autocomplete.md) |
| 80 | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Medium | B75 · N150 · N250 | DFS at the wildcards: the trie plus recursion combination, and the complexity statement that is easy to get wrong |
| 81 | [Word Search II](https://leetcode.com/problems/word-search-ii/) | Hard | B75 · N150 · N250 | Trie-guided backtracking with pruning of exhausted branches. The payoff problem for patterns 13 and 18 together, and a genuine hard-round question |

### Tier 3 · Dynamic programming (#82–94)

#### [19 · Dynamic programming in one dimension](patterns/19_dp_1d.md) — 6 problems

For every one of these, write the five parts — state, recurrence, base cases, evaluation order, answer — *before* any code. That habit is what the pattern page's exit condition measures.

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 82 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | B75 · N150 · N250 | The five parts of a DP answer on the smallest possible example, then the O(1)-space rolling version |
| 83 | [House Robber](https://leetcode.com/problems/house-robber/) | Medium | B75 · N150 · N250 | Take-or-skip, with two rolling variables. House Robber II and Delete and Earn both reduce to it, which is why it is starred |
| 84 | [Decode Ways](https://leetcode.com/problems/decode-ways/) | Medium | B75 · N150 · N250 | Validity conditions inside the recurrence (leading zeros, the 10–26 range). The leading-zero case is the standard hidden-test failure |
| 85 | [Coin Change](https://leetcode.com/problems/coin-change/) | Medium | B75 · N150 · N250 | DP over amounts, and a concrete coin set where greedy fails. Being able to produce that counterexample is the point |
| 86 | [Word Break](https://leetcode.com/problems/word-break/) | Medium | B75 · N150 · N250 | Prefix DP with dictionary lookups, and the complexity statement including the cost of the substring. Pairs well with #79 |
| 87 | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | Medium | B75 · N150 · N250 | The O(n²) DP first, then the O(n log n) patience-sorting version — and the honest caveat that the latter's array is not the subsequence |

#### [20 · Grid, interval and game DP](patterns/20_dp_2d_grid.md) — 3 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 88 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium | B75 · N150 · N250 | Grid counting, the one-row space reduction, and the closed form C(m + n − 2, m − 1). Three answers to one question |
| 89 | [Maximal Square](https://leetcode.com/problems/maximal-square/) | Medium | | The min-of-three recurrence, which is not guessable and must be understood. Compare with the stack solution to maximal rectangle (#31) |
| 90 | [Burst Balloons](https://leetcode.com/problems/burst-balloons/) | Hard | N150 · N250 | Interval DP, and the reframing that makes it work: choose the balloon burst *last*, not first. The hardest idea in the DP tier |

#### [21 · DP on subsequences, strings and knapsack](patterns/21_dp_subsequences_knapsack.md) — 4 problems

| # | Problem | Level | Lists | Why it is on the list |
|---|---|---|---|---|
| 91 | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | Medium | N150 · N250 | 0/1 knapsack in one dimension, where the downward loop is the whole trick and an upward loop silently solves a different problem |
| 92 | [Coin Change II](https://leetcode.com/problems/coin-change-ii/) | Medium | N150 · N250 | Combinations versus permutations decided purely by loop order. Be able to say which loop order gives which, and why |
| 93 | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Medium | B75 · N150 · N250 | The canonical two-sequence table. Diffs, Levenshtein, and several interview string problems are this with one change |
| 94 | [Edit Distance](https://leetcode.com/problems/edit-distance/) | Medium | N150 · N250 | Three operations, three neighbours, and a base row and column that have to be right. The best single test of whether you can build a DP table deliberately |

---

## 4. If you have less than the full time (analysis)

With four weeks rather than sixteen, do not sample randomly: random sampling leaves patterns with zero coverage, and a pattern you have never seen costs you the whole question. Work the **28 problems below, in this order** — one or two per pattern, so all 21 patterns are represented — and read all 21 **Recognise it** tables. This selection is editorial judgement, not a published list:

#3 Two Sum · #4 Group Anagrams · #9 3Sum · #13 Longest Substring Without Repeating Characters · #14 Longest Repeating Character Replacement · #18 Product of Array Except Self · #20 Maximum Subarray · #22 Binary Search · #26 Koko Eating Bananas · #30 Daily Temperatures · #32 Reverse Linked List · #35 Remove Nth Node From End of List · #40 Diameter of Binary Tree · #41 Binary Tree Level Order Traversal · #47 Validate Binary Search Tree · #49 Kth Largest Element in an Array · #53 Merge Intervals · #57 Jump Game · #61 Subsets · #63 Combination Sum · #66 Number of Islands · #71 Course Schedule · #75 Number of Connected Components · #77 Network Delay Time · #79 Implement Trie · #85 Coin Change · #88 Unique Paths · #93 Longest Common Subsequence

Seven patterns get two problems (01, 03, 04, 05, 07, 08, 13) because their templates are reused the most; every other pattern gets one, and none gets zero. Everything cut here comes back the moment you have time — start with the hard problems of patterns 03, 06, 08 and 18, which is where real loops separate candidates.

---

## 5. Progress tracker

Copy this table into your notes or a spreadsheet and fill the four right-hand columns with dates. **Cold** is the first AI-off solve from a blank file; the three review columns follow the schedule in section 2.1; **Error** is the error type of the *worst* attempt, so the column tells you at a glance which pattern to drill. A pattern is finished when every one of its rows has a date in **+30 d**.

| # | Problem | Pattern | Cold | +1 d | +7 d | +30 d | Error |
|---|---|---|---|---|---|---|---|
| 1 | Contains Duplicate | [01](patterns/01_arrays_and_hashing.md) | | | | | |
| 2 | Valid Anagram | [01](patterns/01_arrays_and_hashing.md) | | | | | |
| 3 | Two Sum | [01](patterns/01_arrays_and_hashing.md) | | | | | |
| 4 | Group Anagrams | [01](patterns/01_arrays_and_hashing.md) | | | | | |
| 5 | Top K Frequent Elements | [01](patterns/01_arrays_and_hashing.md) | | | | | |
| 6 | Longest Consecutive Sequence | [01](patterns/01_arrays_and_hashing.md) | | | | | |
| 7 | Valid Palindrome | [02](patterns/02_two_pointers.md) | | | | | |
| 8 | Two Sum II (sorted) | [02](patterns/02_two_pointers.md) | | | | | |
| 9 | 3Sum | [02](patterns/02_two_pointers.md) | | | | | |
| 10 | Container With Most Water | [02](patterns/02_two_pointers.md) | | | | | |
| 11 | Trapping Rain Water | [02](patterns/02_two_pointers.md) | | | | | |
| 12 | Best Time to Buy and Sell Stock | [03](patterns/03_sliding_window.md) | | | | | |
| 13 | Longest Substring Without Repeating | [03](patterns/03_sliding_window.md) | | | | | |
| 14 | Longest Repeating Character Replacement | [03](patterns/03_sliding_window.md) | | | | | |
| 15 | Permutation in String | [03](patterns/03_sliding_window.md) | | | | | |
| 16 | Minimum Window Substring | [03](patterns/03_sliding_window.md) | | | | | |
| 17 | Sliding Window Maximum | [03](patterns/03_sliding_window.md) | | | | | |
| 18 | Product of Array Except Self | [04](patterns/04_prefix_sums.md) | | | | | |
| 19 | Subarray Sum Equals K | [04](patterns/04_prefix_sums.md) | | | | | |
| 20 | Maximum Subarray | [04](patterns/04_prefix_sums.md) | | | | | |
| 21 | Shortest Subarray with Sum at Least K | [04](patterns/04_prefix_sums.md) | | | | | |
| 22 | Binary Search | [05](patterns/05_binary_search.md) | | | | | |
| 23 | Find First and Last Position | [05](patterns/05_binary_search.md) | | | | | |
| 24 | Find Minimum in Rotated Sorted Array | [05](patterns/05_binary_search.md) | | | | | |
| 25 | Search in Rotated Sorted Array | [05](patterns/05_binary_search.md) | | | | | |
| 26 | Koko Eating Bananas | [05](patterns/05_binary_search.md) | | | | | |
| 27 | Valid Parentheses | [06](patterns/06_stack_and_monotonic_stack.md) | | | | | |
| 28 | Min Stack | [06](patterns/06_stack_and_monotonic_stack.md) | | | | | |
| 29 | Evaluate Reverse Polish Notation | [06](patterns/06_stack_and_monotonic_stack.md) | | | | | |
| 30 | Daily Temperatures | [06](patterns/06_stack_and_monotonic_stack.md) | | | | | |
| 31 | Largest Rectangle in Histogram | [06](patterns/06_stack_and_monotonic_stack.md) | | | | | |
| 32 | Reverse Linked List | [07](patterns/07_linked_lists.md) | | | | | |
| 33 | Merge Two Sorted Lists | [07](patterns/07_linked_lists.md) | | | | | |
| 34 | Linked List Cycle | [07](patterns/07_linked_lists.md) | | | | | |
| 35 | Remove Nth Node From End of List | [07](patterns/07_linked_lists.md) | | | | | |
| 36 | Reorder List | [07](patterns/07_linked_lists.md) | | | | | |
| 37 | Merge k Sorted Lists | [07](patterns/07_linked_lists.md) | | | | | |
| 38 | Maximum Depth of Binary Tree | [08](patterns/08_trees_dfs_bfs.md) | | | | | |
| 39 | Invert Binary Tree | [08](patterns/08_trees_dfs_bfs.md) | | | | | |
| 40 | Diameter of Binary Tree | [08](patterns/08_trees_dfs_bfs.md) | | | | | |
| 41 | Binary Tree Level Order Traversal | [08](patterns/08_trees_dfs_bfs.md) | | | | | |
| 42 | Lowest Common Ancestor (binary tree) | [08](patterns/08_trees_dfs_bfs.md) | | | | | |
| 43 | Construct Tree from Preorder + Inorder | [08](patterns/08_trees_dfs_bfs.md) | | | | | |
| 44 | Binary Tree Maximum Path Sum | [08](patterns/08_trees_dfs_bfs.md) | | | | | |
| 45 | Serialize and Deserialize Binary Tree | [08](patterns/08_trees_dfs_bfs.md) | | | | | |
| 46 | Lowest Common Ancestor (BST) | [09](patterns/09_binary_search_trees.md) | | | | | |
| 47 | Validate Binary Search Tree | [09](patterns/09_binary_search_trees.md) | | | | | |
| 48 | Kth Smallest Element in a BST | [09](patterns/09_binary_search_trees.md) | | | | | |
| 49 | Kth Largest Element in an Array | [10](patterns/10_heaps_and_top_k.md) | | | | | |
| 50 | K Closest Points to Origin | [10](patterns/10_heaps_and_top_k.md) | | | | | |
| 51 | Task Scheduler | [10](patterns/10_heaps_and_top_k.md) | | | | | |
| 52 | Find Median from Data Stream | [10](patterns/10_heaps_and_top_k.md) | | | | | |
| 53 | Merge Intervals | [11](patterns/11_intervals.md) | | | | | |
| 54 | Insert Interval | [11](patterns/11_intervals.md) | | | | | |
| 55 | Non-overlapping Intervals | [11](patterns/11_intervals.md) | | | | | |
| 56 | Meeting Rooms II | [11](patterns/11_intervals.md) | | | | | |
| 57 | Jump Game | [12](patterns/12_greedy.md) | | | | | |
| 58 | Jump Game II | [12](patterns/12_greedy.md) | | | | | |
| 59 | Gas Station | [12](patterns/12_greedy.md) | | | | | |
| 60 | Partition Labels | [12](patterns/12_greedy.md) | | | | | |
| 61 | Subsets | [13](patterns/13_backtracking.md) | | | | | |
| 62 | Permutations | [13](patterns/13_backtracking.md) | | | | | |
| 63 | Combination Sum | [13](patterns/13_backtracking.md) | | | | | |
| 64 | Generate Parentheses | [13](patterns/13_backtracking.md) | | | | | |
| 65 | Word Search | [13](patterns/13_backtracking.md) | | | | | |
| 66 | Number of Islands | [14](patterns/14_graphs_bfs_dfs.md) | | | | | |
| 67 | Clone Graph | [14](patterns/14_graphs_bfs_dfs.md) | | | | | |
| 68 | Rotting Oranges | [14](patterns/14_graphs_bfs_dfs.md) | | | | | |
| 69 | Pacific Atlantic Water Flow | [14](patterns/14_graphs_bfs_dfs.md) | | | | | |
| 70 | Word Ladder | [14](patterns/14_graphs_bfs_dfs.md) | | | | | |
| 71 | Course Schedule | [15](patterns/15_topological_sort.md) | | | | | |
| 72 | Course Schedule II | [15](patterns/15_topological_sort.md) | | | | | |
| 73 | Alien Dictionary | [15](patterns/15_topological_sort.md) | | | | | |
| 74 | Redundant Connection | [16](patterns/16_union_find.md) | | | | | |
| 75 | Number of Connected Components | [16](patterns/16_union_find.md) | | | | | |
| 76 | Accounts Merge | [16](patterns/16_union_find.md) | | | | | |
| 77 | Network Delay Time | [17](patterns/17_shortest_paths.md) | | | | | |
| 78 | Cheapest Flights Within K Stops | [17](patterns/17_shortest_paths.md) | | | | | |
| 79 | Implement Trie | [18](patterns/18_tries.md) | | | | | |
| 80 | Add and Search Words (wildcards) | [18](patterns/18_tries.md) | | | | | |
| 81 | Word Search II | [18](patterns/18_tries.md) | | | | | |
| 82 | Climbing Stairs | [19](patterns/19_dp_1d.md) | | | | | |
| 83 | House Robber | [19](patterns/19_dp_1d.md) | | | | | |
| 84 | Decode Ways | [19](patterns/19_dp_1d.md) | | | | | |
| 85 | Coin Change | [19](patterns/19_dp_1d.md) | | | | | |
| 86 | Word Break | [19](patterns/19_dp_1d.md) | | | | | |
| 87 | Longest Increasing Subsequence | [19](patterns/19_dp_1d.md) | | | | | |
| 88 | Unique Paths | [20](patterns/20_dp_2d_grid.md) | | | | | |
| 89 | Maximal Square | [20](patterns/20_dp_2d_grid.md) | | | | | |
| 90 | Burst Balloons | [20](patterns/20_dp_2d_grid.md) | | | | | |
| 91 | Partition Equal Subset Sum | [21](patterns/21_dp_subsequences_knapsack.md) | | | | | |
| 92 | Coin Change II | [21](patterns/21_dp_subsequences_knapsack.md) | | | | | |
| 93 | Longest Common Subsequence | [21](patterns/21_dp_subsequences_knapsack.md) | | | | | |
| 94 | Edit Distance | [21](patterns/21_dp_subsequences_knapsack.md) | | | | | |

**Two numbers to keep next to the tracker**, because they are the ones that predict an offer: the **median minutes for a cold medium** (target: under 30, falling week on week) and the **share of reviews passed first try** (target: above 80%). Both come out of the ledger. Problems ticked is not one of them.

---

## 6. When this list is done

Finishing the tracker is not the gate. The gate is the one in the [section overview](README.md#4-the-16-week-plan), and it is about what you can do rather than what you have done:

- An unseen medium, AI off, in 35 minutes: constraints and brute force stated, pattern and invariant named, correct code from a blank file, complexity given unprompted, tested on empty, single, duplicate, maximum and adversarial inputs.
- For any of the 21 patterns, its main template typed from memory, plus one of its common bugs explained.
- Given a generated solution to a problem you know: the defect found, and the input family that exposes it.

Then the maintenance regime: once this list is at +30 days clean, keep it alive with a handful of reviews a week rather than new volume, and move your effort to [system design](../03_system_design/README.md), the role-specific rounds in [AI-driven interviews](../04_ai_driven_interviews/README.md), and the evidence in [portfolio, resume and GitHub](../06_portfolio_resume_github/README.md). An algorithm log has never been enough on its own.

If an application pipeline shows interviews reached but online assessments failed, come back here and re-run the timed weeks with the ledger open. The diagnosis is almost always recognition speed on three or four specific patterns, and the ledger names them.

## Sources

- The ★ selection, difficulty labels and list memberships on this page are collected from the 21 pattern pages in [`patterns/`](README.md#3-the-21-patterns); those pages carry the per-problem reasoning and their own sources. Public-list membership is recorded as **B75** (Blind 75), **N150** and **N250** (NeetCode 150 and 250).
- Practice platforms and the lists themselves: [LeetCode](https://leetcode.com/) · [NeetCode roadmap](https://neetcode.io/roadmap) · [LintCode](https://www.lintcode.com/) (free mirrors of the three paywalled problems) · [CSES Problem Set](https://cses.fi/problemset/) · [Tech Interview Handbook](https://www.techinterviewhandbook.org/coding-interview-prep/) · [USACO Guide](https://usaco.guide/)
- Spaced repetition: [Anki](https://apps.ankiweb.net/)
- The error taxonomy and the evidence ledger are the ones assessed by [CAR301](../../05_shared_years_3_to_5/CAR301_career_lab_i_dsa_mastery_portfolio_and_open/README.md) (lessons 1.4 and 2.1); the scoring dimensions referenced are in [rubrics.md](../04_ai_driven_interviews/rubrics.md).
- Section 4's short list and the review time budgets in 2.1 are editorial judgement (**analysis**), not a published standard.

_Last reviewed: 2026-10_
