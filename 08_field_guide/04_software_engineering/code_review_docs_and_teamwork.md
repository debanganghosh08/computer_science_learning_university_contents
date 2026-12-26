# Code review, documentation and working in a team

> The habits that let several people change one system without surprising each other.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Git from the inside](../02_programming/git.md), [Readable code and refactoring](../02_programming/clean_code_and_refactoring.md) | [CS205](../../02_year_2_core_computer_science/semester_3/CS205_software_engineering_i_design_testing/README.md), [FND106](../../01_year_1_foundations/semester_1/FND106_technical_communication_and_professional_skills/README.md), [SWE404](../../03_majors/software_engineering/year_4/SWE404_engineering_leadership_and_technical_strategy/README.md) |

## What it is and why it exists

You spend two weeks on a feature and open a **pull request** (a proposal to merge your changes) with 3,000 lines. It waits four days. The reviewer skims it, writes "looks good", and a bug ships. Meanwhile a teammate rebuilt the same helper, because nobody wrote down that it existed.

Nothing here is a coding problem. It is a problem of moving knowledge between people.

- **Code review:** someone else reads a change before it is merged.
- **Documentation:** knowledge written down for a reader who cannot ask you.
- **Teamwork:** agreeing what to do, saying how it is going, and learning when it goes wrong.

Review finds defects, but it also spreads knowledge. After a year of good reviews, no part of the system has only one person who understands it.

## How it works

### The review loop

```mermaid
sequenceDiagram
    participant A as Author
    participant C as Automated checks
    participant R as Reviewer
    A->>A: Read your own diff
    A->>C: Open a small pull request with a description
    C-->>A: Tests, linter and formatter results
    A->>R: Ask for review
    R-->>A: Questions and requested changes
    A->>R: Update and reply
    R-->>A: Approve
    A->>A: Merge and watch it in production
```

**Keep changes small.** Google's review guide says about 100 lines is usually reasonable and 1,000 usually too large. Small changes are reviewed sooner and more carefully, and are easier to undo.

**Write the description for a stranger:** what changes, why, how you checked it, and what you are unsure about.

**Answer quickly.** The same guide sets one business day as the longest wait for a first response.

**Approve improvement, not perfection.** Its standard is that a change should be approved once it clearly improves the health of the codebase, even if the reviewer would have written it differently.

### What to look at

| Area | Ask |
|---|---|
| Design | Does this belong here? Does it fit the rest of the system? |
| Behaviour | Does it do what the description says? What about empty, huge or repeated input? |
| Failure | What happens when a call fails or times out? |
| Security and data | Is input checked? Are permissions enforced? Is anything secret logged? |
| Tests | Would they fail if the code were wrong? |
| Readability | Will someone understand this in a year? |

Let tools handle formatting. Prefix optional remarks with "Nit:" so the author knows they can be skipped.

### Four kinds of documentation

**Diátaxis** is a simple framework: readers come with one of four needs, and one page should serve one of them.

```mermaid
flowchart TD
    Q{"What does the reader need?"}
    Q -->|"To learn by doing"| T["Tutorial: a safe first lesson"]
    Q -->|"To get a task done"| H["How-to guide: numbered steps"]
    Q -->|"To look up a fact"| R["Reference: complete and dry"]
    Q -->|"To understand why"| E["Explanation: background and trade-offs"]
```

A README usually points to all four. Keep documents next to the code, so that a change and its documentation are reviewed together.

### Design documents and decision records

Before building something with real choices in it, write a **design document**: context, goals and **non-goals**, the design, alternatives you rejected, and concerns such as security and monitoring. It is far cheaper to disagree with two pages than with two thousand lines. Skip it when the solution is obvious.

An **architecture decision record** (ADR) is shorter: one decision, its context and its consequences. It answers "why on earth is it like this?" years later. See [Architecture styles](architecture_styles.md).

## Worked example

**Warn the author before the reviewer has to.** This reads the line counts that `git diff --numstat` produces, ignores generated files and gives advice.

```python
# What "git diff --numstat main" prints: lines added, lines deleted, path
NUMSTAT = """\
38\t4\tshop/coupons.py
0\t0\tshop/__init__.py
2140\t1985\tpackage-lock.json
210\t160\tshop/reports.py
95\t12\tshop/checkout.py
"""

GENERATED = ("package-lock.json", "poetry.lock", ".min.js", "_pb2.py")

def review_notes(numstat):
    counted, skipped, has_tests = [], [], False
    for row in numstat.splitlines():
        added, deleted, path = row.split("\t")
        if path.endswith(GENERATED):
            skipped.append(path)
        else:
            counted.append((int(added) + int(deleted), path))
            has_tests = has_tests or "test" in path
    total = sum(lines for lines, _ in counted)
    yield f"{total} changed lines in {len(counted)} files (skipped: {', '.join(skipped) or 'none'})"
    if total > 400:                                     # example limit: choose your own
        lines, path = max(counted)
        yield f"Large change. Can it be split? Biggest file: {path} ({lines} lines)"
    if total and not has_tests:
        yield "No test file changed. Say in the description how you checked it."

for note in review_notes(NUMSTAT):
    print(note)
```

Output:

```text
519 changed lines in 4 files (skipped: package-lock.json)
Large change. Can it be split? Biggest file: shop/reports.py (370 lines)
No test file changed. Say in the description how you checked it.
```

It advises and does not block, because a rule that is sometimes wrong and always enforced gets worked around.

**Estimate with a range.** Dividing the backlog by the average speed gives one number that sounds certain. Replaying past weeks at random gives odds.

```python
import random

finished_per_week = [3, 5, 2, 6, 4, 0, 5, 3]        # example: the team's last eight weeks
backlog = 30                                        # items still to do, of roughly similar size
rng = random.Random(3)

def weeks_needed():
    left, weeks = backlog, 0
    while left > 0:
        left -= rng.choice(finished_per_week)       # next week looks like some past week
        weeks += 1
    return weeks

runs = sorted(weeks_needed() for _ in range(10_000))
average = sum(finished_per_week) / len(finished_per_week)
print(f"backlog / average speed: {backlog / average:.1f} weeks")
for percent in (50, 85, 95):
    print(f"{percent}% of simulations finished within {runs[percent * len(runs) // 100 - 1]} weeks")
```

Output:

```text
backlog / average speed: 8.6 weeks
50% of simulations finished within 9 weeks
85% of simulations finished within 11 weeks
95% of simulations finished within 12 weeks
```

"Probably 9 weeks, very likely by 12" is more honest than "8.6". It assumes the past resembles the future and ignores new work being added.

## Where it is used

- **Companies** commonly require an approved review and passing checks before merging.
- **Open source** depends on it: most contributors have never met the maintainers.
- **Regulated work** such as banking and medical software keeps reviews as a record of who checked what.
- **Operations.** After an outage, teams write a **blameless postmortem**: the impact, what was done, the causes and the follow-up actions, without hunting for someone to punish.

## Choices and trade-offs

| Way of working | Gives you | Costs you |
|---|---|---|
| Review every change | Shared knowledge, fewer surprises | Waiting, unless changes are small and replies fast |
| Pair programming instead | Review happens while writing | Two people's time at once; tiring |
| Long-lived feature branches | Isolation while building | Painful merges, late discovery of problems |
| Small merges behind a feature flag | Early integration, easy rollback | Flags to manage and remove |
| Written, asynchronous discussion | A record, time to think, works across time zones | Slower, and tone is easy to misread |
| A meeting | Fast resolution of a tangle | Absent people miss it unless someone writes it up |

## Common mistakes

1. **The giant pull request.** It receives the weakest review exactly when it needs the strongest.
2. **Reviewing only style.** Twenty comments on naming and none on the race condition.
3. **Commenting on the person.** "You forgot" reads as blame. "This path has no timeout" is about the code.
4. **Vague status.** "Almost done" for a week. Say what works, what remains, what blocks you and when you will next report.
5. **Documentation that nobody owns.** It drifts, and wrong instructions are worse than none.
6. **Silence when stuck.** Ask after a reasonable effort, with what you tried, what you expected and what happened.

## What strong engineers know

- **Explain the why.** Code shows what happens. The reason, the rejected alternative and the constraint are what disappear, and only writing keeps them.
- **A review comment is a teaching moment in both directions.** A question such as "what happens if this runs twice?" finds more bugs and causes less friction than a command.
- **Make the change easy, then make the easy change.** Separate the refactoring from the behaviour change. Reviewers can then check each quickly.
- **Surface bad news early.** A date that slips is manageable when said in week two and a crisis when said on the last day.
- **Estimates are not promises.** State what is included, what is unknown and how confident you are. Break a large item down until the unknown part is visible, then investigate that part first.

## Practice

1. **Review your own change (20 min).** Before asking anyone, read the diff as a stranger. *Done when* you have found and fixed at least one thing and written a description with "how I checked".
2. **Sort your docs (45 min).** Label each section of a README as tutorial, how-to, reference or explanation. *Done when* you have split one mixed section.
3. **Write a short design doc (2 hours).** Pick a feature with at least two possible designs. *Done when* it lists non-goals and one rejected alternative, and someone else has commented.

## Check yourself

<details><summary>1. A change is 1,500 lines, mostly a rename plus one bug fix. What do you ask?</summary>

Split it: one change that only renames, which is quick to verify, and one small change with the fix and its test.
</details>

<details><summary>2. You would have designed it differently, but the code is clear and correct. Do you block it?</summary>

No. Approve if it improves the codebase. Mention your idea as optional, or discuss design earlier next time.
</details>

<details><summary>3. Which of the four documentation kinds is "How to rotate the API key"?</summary>

A how-to guide. The reader has a task and wants steps, not a lesson or background.
</details>

<details><summary>4. A postmortem concludes "the engineer should have been more careful". What is wrong?</summary>

It names no system cause, so it will happen again. Ask why the mistake was possible and easy, and what check would have caught it.
</details>

<details><summary>5. Your manager wants a single date. You have a range. What do you say?</summary>

Give the date you are very likely to meet, say how likely, and say what would move it. Offer to reduce scope if an earlier date matters more.
</details>

## Watch and read

- [What nobody tells you about documentation](https://www.youtube.com/watch?v=t4vKPhjcMZg), Daniele Procida, PyCon AU 2017. The four kinds, explained by their author.
- [The Myth of the Genius Programmer](https://www.youtube.com/watch?v=0SARbwvhupQ), Brian Fitzpatrick and Ben Collins-Sussman, Google I/O 2009. Why sharing work early matters.
- [#NoEstimates](https://www.youtube.com/watch?v=QVBlnCTu9Ms), Allen Holub. A strong argument against estimates, worth weighing.
- [Google's code review guide](https://google.github.io/eng-practices/), for authors and reviewers.

## Sources

Checked December 2026.

- [Google Engineering Practices: Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html)
- [Google Engineering Practices: The standard of code review](https://google.github.io/eng-practices/review/reviewer/standard.html)
- [Google Engineering Practices: What to look for](https://google.github.io/eng-practices/review/reviewer/looking-for.html)
- [Google Engineering Practices: Speed of code reviews](https://google.github.io/eng-practices/review/reviewer/speed.html)
- [Diátaxis](https://diataxis.fr/)
- [Design Docs at Google, Industrial Empathy](https://www.industrialempathy.com/posts/design-docs-at-google/)
- [Google SRE Book: Postmortem culture](https://sre.google/sre-book/postmortem-culture/)

_Last reviewed: 2026-12_
