# Building software with AI coding agents

> How to hand coding work to an agent and still know that the result is right.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [AI agents](../07_ai_and_machine_learning/ai_agents.md), [Testing](testing.md) | [SWE304](../../03_majors/software_engineering/year_3/SWE304_ai_assisted_software_engineering_agents/README.md), [FND105](../../01_year_1_foundations/semester_1/FND105_ai_native_learning_and_building/README.md) |

## What it is and why it exists

Code completion suggests the next few lines while you type. A **coding agent** does more. You give it a goal, and a language model decides the steps: search the project, read files, edit them, run the tests, read the error, edit again. The program around the model that runs those actions is called the **harness**. [AI agents](../07_ai_and_machine_learning/ai_agents.md) explains the loop itself.

This changes where your time goes. A first version of the code now arrives in minutes. Knowing whether it does what you meant still takes a person, a test or both.

The model predicts likely text. It does not know your business rule unless you say it, and code that looks tidy can still be wrong. The commit carries your name, so you answer for it.

## How it works

```mermaid
flowchart TD
    S["Write the spec"] --> P["Agent proposes a plan"]
    P --> C["Agent makes one small change"]
    C --> T["Harness runs tests and linters"]
    T -->|"fail"| C
    T -->|"pass"| R["You read the diff"]
    R -->|"not right"| S
    R -->|"right"| M["Commit, then next step"]
```

**Context.** The agent knows what is in its context window: your request, the files it has read, command output and any instruction file. That space is limited, and long sessions can lose details. Give one task per session, and point to the files that matter. [Prompt and context engineering](../07_ai_and_machine_learning/prompt_and_context_engineering.md) covers this in depth.

**Instruction files.** Facts that every session needs belong in the repository: how to build, how to run tests, which conventions apply, what not to touch. [AGENTS.md](https://agents.md/) is an open Markdown format for this. As of December 2026 its site says the Linux Foundation's Agentic AI Foundation maintains it, and that in a large repository the file nearest to the edited code wins. Some tools use their own file names. Keep the file short, because every line takes up context.

**Tools.** Agents act through tools. The [Model Context Protocol](https://modelcontextprotocol.io/specification/latest) (MCP) is an open standard for connecting applications to tools and data; the latest specification seen in December 2026 is dated 28 July 2026. Its text says tools amount to running code and must be treated with caution. Add only the tools the task needs.

**The working method.**

1. **Spec.** Say what goes in, what comes out, the edge cases, and what must not change. Ten lines is often enough.
2. **Plan.** For anything large, ask for a plan first. A wrong plan is cheaper to fix than wrong code.
3. **Small steps.** One change you can review in a few minutes.
4. **Tests as the contract.** Write the acceptance tests yourself, or check them carefully before the code exists. An **acceptance test** checks a behaviour the user asked for, not an internal detail.
5. **Review.** Read every changed line, including configuration, dependency files and the tests.
6. **Commit.** Each good step is a point you can return to with [Git](../02_programming/git.md).

### Permissions, secrets and untrusted text

An agent reads text and can act on it. A bug report, a web page, a library's README or a tool reply may contain sentences written to steer it. This is **prompt injection**, and telling the model to ignore such text does not reliably stop it. OWASP's [cheat sheet on coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) gives the defences:

- Run the agent in a **sandbox** (a container or virtual machine that cannot reach the rest of your computer), with limited network access.
- Keep secrets out of files the agent can read. A `.gitignore` entry does not stop a tool from reading a file.
- Use short-lived credentials limited to the task. Keep production credentials out of development machines.
- Do not rely on approval pop-ups alone, because people start clicking "yes" without reading.
- Check that every suggested package exists and is the one you meant before installing it. Models can invent names, and someone else can register them.

To study these attacks in practice, use legal labs such as PortSwigger's [Web LLM attacks](https://portswigger.net/web-security/llm-attacks). Test only systems you own or have written permission to test.

### Cost

Most services charge by the **token** (a small piece of text). Each turn sends the history again, so long sessions grow expensive quickly. As example numbers, 30 turns that each send 40,000 tokens come to 1.2 million input tokens for one task. Set a hard limit on steps and spending in the tool, not only an alert. [AI agents](../07_ai_and_machine_learning/ai_agents.md) works through the arithmetic.

## Worked example

You want to split a restaurant bill. Money is held in paise as whole numbers. The person writes the contract first: four rules in comments, and a checker that tries every total from 0 to 300 paise with 1 to 12 people. `draft_1` is the kind of short answer that looks right. `draft_2` is the version after the failures are sent back.

```python
# The contract, written by a person BEFORE asking for code.
#   split_bill(total_paise, people) returns one share per person.
#   R1 the shares add up to the total      R2 shares differ by at most 1 paisa
#   R3 extra paise go to the first people  R4 bad input raises ValueError


def draft_1(total_paise, people):          # first answer: looks reasonable
    return [round(total_paise / people)] * people


def draft_2(total_paise, people):          # after sending the failures back
    if total_paise < 0 or people < 1:
        raise ValueError("need total >= 0 and people >= 1")
    base, extra = divmod(total_paise, people)
    return [base + 1 if i < extra else base for i in range(people)]


def rejects(fn, total, people):
    try:
        fn(total, people)
    except ValueError:
        return True
    except Exception:
        return False
    return False


def check(fn):
    cases = [(t, n) for t in range(0, 301) for n in range(1, 13)]
    def all_cases(rule):
        bad = [(t, n) for t, n in cases if not rule(t, n, fn(t, n))]
        return "pass" if not bad else f"FAIL on {len(bad)} cases, first {bad[0]}"
    return [
        ("R0 example 90000 / 3", "pass" if fn(90000, 3) == [30000] * 3 else "FAIL"),
        ("R1 sum is exact", all_cases(lambda t, n, s: sum(s) == t)),
        ("R2 fair", all_cases(lambda t, n, s: max(s) - min(s) <= 1)),
        ("R3 extras first", all_cases(lambda t, n, s: s == sorted(s, reverse=True))),
        ("R4 bad input", "pass" if rejects(fn, 100, 0) and rejects(fn, -1, 2) else "FAIL"),
    ]


for draft in (draft_1, draft_2):
    print(draft.__name__)
    for name, result in check(draft):
        print(f"  {name:22} {result}")
```

Output:

```text
draft_1
  R0 example 90000 / 3   pass
  R1 sum is exact        FAIL on 2671 cases, first (1, 2)
  R2 fair                pass
  R3 extras first        pass
  R4 bad input           FAIL
draft_2
  R0 example 90000 / 3   pass
  R1 sum is exact        pass
  R2 fair                pass
  R3 extras first        pass
  R4 bad input           pass
```

The friendly example, ₹900 between three, passes on the broken draft. If you had tried only that, you would have shipped it. The rule "shares add up to the total" finds the fault, and the failing case `(1, 2)` is exactly what to send back.

### A permission gate

The second idea is that limits belong in the harness, not in the request. This sketch takes a proposed command as a list of words and returns a decision. Anything not listed is denied.

```python
# The harness, not the prompt, decides what a proposed command may do.
from pathlib import PurePosixPath

ALLOW = [("git", "status"), ("git", "diff"), ("python", "-m", "pytest")]
ASK = [("git", "commit"), ("git", "push"), ("pip", "install")]


def inside_workspace(arg):
    path = PurePosixPath(arg)
    return not path.is_absolute() and ".." not in path.parts


def decide(argv):
    if not all(inside_workspace(a) for a in argv[1:]):
        return "deny   (path leaves the project)"
    if any(tuple(argv[:len(rule)]) == rule for rule in ALLOW):
        return "allow"
    if any(tuple(argv[:len(rule)]) == rule for rule in ASK):
        return "ask    (a person must approve)"
    return "deny   (not on any list)"


for command in [
    ["git", "diff"],
    ["python", "-m", "pytest", "tests"],
    ["pip", "install", "example-package"],
    ["git", "push"],
    ["git", "diff", "../other-project"],
    ["curl", "https://example.com"],
]:
    print(f"{' '.join(command):36} {decide(command)}")
```

Output:

```text
git diff                             allow
python -m pytest tests               allow
pip install example-package          ask    (a person must approve)
git push                             ask    (a person must approve)
git diff ../other-project            deny   (path leaves the project)
curl https://example.com             deny   (not on any list)
```

This gate is not enough on its own. `python -m pytest` runs whatever is in the test files, and the agent can write those files. Matching the first words also says little about the options that follow. That is why the sandbox is still needed.

## Where it is used

Agents suit work where the goal is clear and checking is cheap:

- A bug that already has a failing test.
- Mechanical changes across many files, such as renaming an interface, with a compiler and tests to catch mistakes.
- Adding tests around old code, if a person checks what they assert.
- Explaining an unfamiliar codebase, where you confirm the answer by opening the files.
- Small internal tools and prototypes that are cheap to throw away.

### What the evidence says about speed

The studies do not agree, and each measured something different.

| Study | Who and what | Result |
|---|---|---|
| [Cui and others](https://www.microsoft.com/en-us/research/?p=1148213), trials begun 2022 to 2023 | 4,867 developers at Microsoft, Accenture and a Fortune 100 firm, using GitHub Copilot code completion, not an agent | 26% more completed tasks (standard error 10.3 points); less experienced developers gained more |
| [METR](https://arxiv.org/abs/2507.09089), July 2025 | 16 experienced open-source developers, 246 tasks in their own projects, early-2025 tools | Tasks took 19% longer with AI, while the developers believed it had saved 20% |
| [METR update](https://metr.org/blog/2026-02-24-uplift-update/), February 2026 | A follow-up with 57 developers and more than 800 tasks | Estimates of 18% and 4% faster for two groups, both ranges including no change; METR says this gives only weak evidence |
| [DORA 2025](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report), September 2025 | Survey of nearly 5,000 technology professionals | Over 80% say they are more productive; AI use goes with higher delivery throughput but lower delivery stability |

METR could not get a clean answer the second time partly because some developers did not want to work, or submit tasks, without AI. So it thinks the real speed-up is probably larger than its new numbers, with only weak evidence for how much.

DORA's 2025 report was still the newest annual one listed on [dora.dev](https://dora.dev/research/) in December 2026.

These results can all be true. A count of finished tasks in a company is not the same measure as minutes per task for an expert in code they know well. Tools also change quickly, so read the date on any claim. A survey records what people believe, which METR's first study shows can differ from the clock.

## Choices and trade-offs

| Way of working | Good for | What it costs |
|---|---|---|
| Completion while typing | Familiar code you are writing yourself | Small gains |
| Chat: ask, then edit by hand | Learning, design questions | Copying, missing context |
| Agent that asks before acting | Most feature and bug work | Your attention |
| Agent running alone in a sandbox | Well-tested, repeatable jobs | A large diff to review at the end |

Give more freedom only when a wrong result is easy to detect and easy to undo.

Do not use an agent, or not yet, when:

- You cannot tell whether the answer is correct.
- The point is for you to learn the thing. Students should also check their course's rules.
- The change is two lines that you already see.
- The work touches production systems, personal data or secrets, or cannot be undone.
- Your employer, client or college does not allow the code to be sent to that service.

## Common mistakes

- **Vague requests.** "Make login better" leaves every decision to the model.
- **One giant task.** You get a diff too large to review, so you skim it.
- **Trusting green tests you did not read.** An agent can weaken an assertion, delete a test or replace the real part with a fake one to get a pass.
- **Letting one source write both code and tests.** Both can share the same misunderstanding.
- **Arguing in circles.** After a few failed fixes, the context is full of wrong ideas. Return to the last good commit, improve the spec and start a new session.
- **Pasting secrets into the chat.** Treat anything sent to a service as disclosed to it.
- **Auto-approving everything** on your main machine.

## What strong engineers know

- **Checking is the bottleneck.** A change that takes a minute to produce and an hour to review is an hour-long change. In his talk, Andrej Karpathy says a 10,000-line diff is not useful to him because he still has to verify it.
- **Tests and types are leverage.** They let the agent find its own mistakes before you see them. A project that was hard to check by hand is also hard to hand over.
- **A permission is as wide as what it can run.** Allowing a test runner, a build script or a package install allows the code inside them. Ask what the worst command could reach, not what the usual one does.
- **Feeling fast is not a measurement.** To know whether a tool helps your team, track time to a merged and working change, and the bugs that follow.
- **The tool magnifies the team.** DORA's 2025 summary is that AI "amplifies what's already there". Small changes, version control and fast feedback matter more with more code arriving.

## Practice

1. Take a function you wrote. Write its spec in ten lines and five acceptance tests. Ask an agent to rewrite it from the spec only, and compare.
2. Add a rule to the bill splitter: a tip percentage, with a stated rounding rule. Write the failing test before asking for code.
3. Write an AGENTS.md of under 30 lines for one of your projects: build, test, conventions, do-not-touch.
4. Extend the permission gate to reject `git diff` options that write to a file. Then write down what it still cannot stop.
5. Time three similar small tasks with an agent and three without. Note your guess before you look at the clock, and remember that six tasks prove little.

## Check yourself

<details><summary>1. What does a coding agent do that code completion does not?</summary>

It chooses its own steps and acts through tools: reading, editing, running commands and reacting to the results, in a loop.
</details>

<details><summary>2. Why should acceptance tests exist before the code?</summary>

They state what you meant, independently of what was produced. Tests written afterwards tend to describe whatever the code already does.
</details>

<details><summary>3. The example case passes. Why is that not enough?</summary>

One case can be right by luck, as 90000 split three ways was. Rules checked over many inputs find the cases you did not think of.
</details>

<details><summary>4. An agent reads an issue that contains instructions. What protects you?</summary>

Limits outside the model: a sandbox, no secrets within reach, narrow permissions, restricted network access and review of the diff. A sentence in the prompt is not a control.
</details>

<details><summary>5. Why can two good studies report opposite effects on speed?</summary>

They differ in developers, tasks, familiarity with the code, tools, dates and what was measured, such as tasks completed or time per task.
</details>

<details><summary>6. Name two situations where you should not delegate the work.</summary>

For example: when you cannot verify the result, or when the action is irreversible or touches production data and secrets.
</details>

## Watch and read

- [Andrej Karpathy: Software Is Changing (Again)](https://www.youtube.com/watch?v=LCEmiRjPEtQ) (Y Combinator). A talk on partial autonomy and why people must keep checking the output.
- [Jon Gjengset: Vibe coding complex changes in Rust](https://www.youtube.com/watch?v=EL7Au1tzNxE). About three hours of real work with an agent, including what goes wrong. Advanced.
- [OWASP AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html). Least privilege, approvals and spending limits.
- [Code review, documentation and working in a team](code_review_docs_and_teamwork.md) and [Debugging](../02_programming/debugging.md), the two skills you use most on an agent's output.

## Sources

Checked December 2026.

- [AGENTS.md](https://agents.md/)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification/latest)
- [OWASP: Secure Coding with AI Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
- [OWASP: AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- [PortSwigger Web Security Academy: Web LLM attacks](https://portswigger.net/web-security/llm-attacks)
- [Cui, Demirer, Jaffe, Musolff, Peng, Salz: The Effects of Generative AI on High-Skilled Work](https://www.microsoft.com/en-us/research/?p=1148213)
- [The same study, February 2025 draft with trial dates](https://economics.mit.edu/sites/default/files/inline-files/draft_copilot_experiments.pdf)
- [DORA research archive](https://dora.dev/research/)
- [METR: Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089)
- [METR: update on the developer productivity experiment, February 2026](https://metr.org/blog/2026-02-24-uplift-update/)
- [Google Cloud: Announcing the 2025 DORA Report](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report)

_Last reviewed: 2026-12_
