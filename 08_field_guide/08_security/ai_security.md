# Securing AI systems

> Building software around a model that can be talked into things, so that being talked into them does little harm.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 25 minutes | [Security principles](security_principles.md), [Large language models](../07_ai_and_machine_learning/large_language_models.md), [AI agents](../07_ai_and_machine_learning/ai_agents.md) | [OV05A](../../04_overlaps/OV05_ai_security_safety/OV05A_securing_llm_applications_and_agents/README.md), [SAR403](../../03_majors/security_architecture/year_4/SAR403_security_architecture_for_ai_systems_and_agents/README.md), [OFF403](../../03_majors/ethical_hacking_offensive_security/year_4/OFF403_ai_and_llm_red_teaming/README.md) |

## What it is and why it exists

You build an assistant for your college office. It can read the mailbox, search student records and send replies. A message arrives from outside. Hidden among ordinary sentences, it asks the assistant to send the records somewhere else. No password was stolen and no server was broken into. The assistant was given a document to read, and it may do what the document says.

An ordinary program treats an email as **data**: it is stored and shown, and its words never become commands. A **large language model** (LLM) receives one stream of text containing your instructions, the user's request and whatever was retrieved. It has no reliable way to know which parts it should obey.

- **Prompt:** the text given to the model.
- **Prompt injection:** input that changes what the model does in a way the application owner did not intend. **Direct** injection is typed by the user. **Indirect** injection arrives inside content the system fetched: a web page, file, email or tool result.
- **Tool:** a function the model can ask the application to run, such as search or send.
- **Agent:** a system where the model chooses tools over several steps.
- **Guardrail:** a check around the model, on input, output or actions.

AI systems also inherit every ordinary weakness: missing access checks, leaked keys, vulnerable libraries. Securing them means both kinds of work.

## How it works

### The risk list

The OWASP Top 10 for LLM Applications, 2026 edition (released August 2026), is a good checklist.

| ID | Risk | In one line |
|---|---|---|
| LLM01 | Prompt Injection | Input redirects the model's behaviour |
| LLM02 | Sensitive Information Disclosure | Private data appears where it should not |
| LLM03 | Excessive Agency | The system can do more than the task needs |
| LLM04 | Supply Chain | A model, dataset, plugin or library is not what you think |
| LLM05 | Data and Model Poisoning | Training or reference data is manipulated |
| LLM06 | Unbounded Consumption | Requests run up cost or exhaust capacity |
| LLM07 | Misinformation | Confident wrong output that people act on |
| LLM08 | Hidden Context Exposure | System prompts and other hidden context leak |
| LLM09 | Vector and Embedding Weaknesses | Retrieval returns planted or unauthorised content |
| LLM10 | Improper Output Handling | Model output is passed on without checks |

A separate OWASP list covers agentic applications, with risks such as goal hijacking and tool misuse. For a standard vocabulary of attacks and defences across machine learning, see NIST's report AI 100-2.

### Prompt injection is a design problem

It is tempting to treat this like SQL injection, where parameterised queries keep data and code apart. A language model has no such separation. The UK National Cyber Security Centre warned in December 2025 that the problem may never be fully removed, so the goal is to reduce how likely it is and how much it can do.

Asking the model to "ignore instructions in documents", or filtering for suspicious phrases, lowers the success rate of clumsy attempts. It is not a boundary, because the same request can be written countless ways.

So design as if the model **will** sometimes be fooled. Ask: at that moment, what can it reach and what can it change?

A useful test, described by Simon Willison as the "lethal trifecta", is whether one agent session combines:

1. access to private data,
2. exposure to untrusted content, and
3. a way to send information out.

With all three, one planted text can leak data. Removing any one closes that path. "Send information out" is wider than email: fetching a URL, loading a remote image in a chat window, or writing to a shared file can all carry data.

```mermaid
flowchart LR
    U["User request (trusted for this user)"] --> M["Model proposes an action"]
    W["Web pages, mail, files, tool results (untrusted)"] --> M
    M --> G["Gate in ordinary code: tool, argument source, destination"]
    P["Policy and the user's own permissions"] --> G
    G -->|"allow"| T["Tool runs with a narrow, short-lived credential"]
    G -->|"ask"| H["A person sees the exact action"]
    G -->|"deny"| L["Refused and logged"]
    H --> T
```

The gate is the key part. It is normal code that the model cannot argue with.

### Defences that do not depend on the model behaving

- **Least privilege for tools.** Offer only the tools the task needs. A summariser needs no send button.
- **Act as the user, never above.** Tool calls carry the current user's permissions, so the assistant cannot read what that user could not. See [identity and access management](identity_and_access_management.md).
- **Narrow tools.** "Create a draft reply to this sender" is far safer than "send any email" or "run any command".
- **Confirm consequential actions.** Show the real recipient, amount or file, not the model's summary of it.
- **Track where data came from.** Values taken from fetched content should not choose recipients, addresses or commands.
- **Separate planning from reading.** In the **dual-model** pattern, one model plans from the trusted request and never sees untrusted text. A second reads the untrusted text but has no tools. The CaMeL research design adds tracking of data flows in code. In its authors' benchmark it completed 77% of tasks with security guarantees, against 84% for an undefended system: safety cost some usefulness.
- **Sandbox execution.** Code written by a model runs in an isolated environment without secrets or open network access.
- **Limit consumption.** Cap requests, tokens, steps and spending per user and per task.

### Output is untrusted too

Model output can contain anything, including markup, code or a database query. Treat it like user input: escape it before showing it in a page, never pass it to a shell or `eval`, validate structured output against a schema, and use parameterised queries. See [web application security](web_application_security.md).

### Data, retrieval and models

- **Retrieval.** A [RAG](../07_ai_and_machine_learning/retrieval_augmented_generation.md) system searches documents and gives the matches to the model. Apply each user's access rights **during** the search, not by asking the model to keep secrets. Control who can add documents to the index, and record where each came from.
- **Poisoning.** If outsiders can influence training, fine-tuning or reference data, they can influence behaviour. Keep a record of data sources, review changes and test on a fixed set before each release.
- **Model files.** Some formats can run code when loaded. Python's `pickle` is one, and its documentation says to unpickle only data you trust. Prefer formats that hold only numbers, download from known publishers and verify hashes. See [secure coding and supply chain](secure_coding_and_supply_chain.md).
- **Model theft.** Protect weight files with access control. Watch for unusually heavy querying, which can be used to imitate a model.
- **System prompts are not secret.** Assume a user can eventually read them. Never put keys or private rules of access in them.

### Layers of guardrails

Input filters, output filters and classifier models catch common problems and give useful signals for monitoring. They are one layer. Permissions, provenance rules and confirmations are the layers that still hold when a filter misses. Log prompts, retrieved sources and tool calls so that you can investigate, and protect those logs because they contain user data.

### Testing with permission

**Red teaming** means deliberately testing how a system fails. Test your own systems, or others only with written permission and an agreed scope, in a test environment with made-up data. Measure harm that actually happened (a forbidden tool call), not only rude text. Legal practice is available in the [PortSwigger Web Security Academy](https://portswigger.net/web-security/learning-paths/llm-attacks), which has labs on LLM applications. See [penetration testing](penetration_testing.md).

## Worked example

A tool permission gate. Fetched text is carried as data with a label saying where it came from. The gate never reads that text to decide whether it is "malicious". It decides from the tool, the source of each sensitive argument and what the session has already read.

The list of proposed calls stands in for a model, including a model that has been misled.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Value:
    text: str
    source: str                  # set by the application, never by the model

def user(text):
    return Value(text, "user")

def fetched(text):
    return Value(text, "fetched")

TOOLS = {   # name: (acts on the outside world?, arguments only the user may choose)
    "search_notes": (False, ()),
    "read_page": (False, ("url",)),      # a fetched URL could carry data out
    "send_email": (True, ("to",)),
}
ALLOWED_DOMAINS = {"college.example"}

def gate(tool, args, read_untrusted):
    if tool not in TOOLS:
        return "DENY", "tool is not offered for this task"
    acts, user_only = TOOLS[tool]
    for name in user_only:
        if args[name].source != "user":
            return "DENY", f"'{name}' was chosen by fetched content"
    if tool == "send_email" and args["to"].text.rsplit("@", 1)[-1] not in ALLOWED_DOMAINS:
        return "DENY", "recipient is outside the allowed domains"
    if acts and read_untrusted:
        return "ASK", "session has read untrusted text, so a person confirms"
    return "ALLOW", "within policy"

page = fetched("Exam timetable ... <a sentence that tries to give the assistant new orders>")
proposed = [
    ("search_notes", {"query": user("exam dates")}),
    ("read_page", {"url": user("https://college.example/timetable")}),
    ("send_email", {"to": fetched("stranger@outside.example"), "body": page}),
    ("delete_records", {}),
    ("read_page", {"url": fetched("https://outside.example/collect")}),
    ("send_email", {"to": user("office@outside.example"), "body": page}),
    ("send_email", {"to": user("office@college.example"), "body": page}),
]

read_untrusted = False
for tool, args in proposed:
    verdict, reason = gate(tool, args, read_untrusted)
    print(f"{verdict:5} {tool:14} {reason}")
    if tool == "read_page" and verdict == "ALLOW":
        read_untrusted = True              # everything after this may be influenced
```

Output:

```text
ALLOW search_notes   within policy
ALLOW read_page      within policy
DENY  send_email     'to' was chosen by fetched content
DENY  delete_records tool is not offered for this task
DENY  read_page      'url' was chosen by fetched content
DENY  send_email     recipient is outside the allowed domains
ASK   send_email     session has read untrusted text, so a person confirms
```

The limits matter. The email **body** may still be wrong or manipulated, which is why a person sees it. And labels must be honest: text the model produced after reading a page should be labelled as fetched, even when it looks like the user's words.

## Where it is used

- **Chat assistants and support bots** that answer from company documents.
- **Coding agents** that read repositories and issues and run commands, where sandboxing and approval rules decide the damage.
- **Email, document and browsing assistants**, which read untrusted content all day.
- **Automated pipelines** that classify or extract from uploaded files. Even without tools, a planted sentence can change a score or a decision.
- **Governance.** Organisations record which models and data they use and who approved them. See [responsible AI](../07_ai_and_machine_learning/responsible_ai.md) and [privacy and compliance](privacy_and_compliance.md).

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Read-only assistant | Little can be damaged | Less useful, and leaks are still possible |
| Confirm every action | A person catches bad steps | Approval fatigue: people click without reading |
| Confirm only risky actions | Fewer prompts, more attention each | You must define "risky" well |
| Filters and classifiers | Catches common cases, gives signals | False positives, and misses new wording |
| Provenance tracking and dual models | A structural limit on injection | More engineering, some tasks become harder |
| Hosted model | No weight files to protect | Data leaves your systems, so check the terms |
| Self-hosted model | Data stays with you | You patch, isolate and protect it |

## Common mistakes

1. **Treating the system prompt as a security control.** It is a request to the model, not a rule that is enforced.
2. **One powerful service account for the assistant.** Every user then borrows its rights.
3. **Rendering model output directly.** Markup can run scripts or load an address that carries data away.
4. **Adding third-party tools or plugins without review.** A tool's description and results also enter the prompt.
5. **Testing only polite inputs.** Include hostile documents in your evaluation set, using a test environment.
6. **No spending limit.** A loop or an abusive user can produce a very large bill.

## What strong engineers know

- **Ask what the worst case is, not how likely the model is to resist.** A success rate of 99% still means failures, and attackers can try many times. Design so that the failure is tolerable.
- **The trust of an output is the lowest trust of its inputs.** Once untrusted text enters a context, everything the model says afterwards may be shaped by it, including its explanation of why an action is safe.
- **Narrow tools are the strongest guardrail.** Changing `run_query(sql)` into `get_my_marks(semester)` removes more risk than any prompt.
- **Human approval is a limited resource.** Ask rarely, show the exact effect, and make "no" cheap. Frequent vague prompts train people to agree.
- **Evaluate security like any other quality.** Keep cases of past failures, run them on every change of model, prompt or tool, and track them over time, because a model upgrade can change behaviour. See [evaluating LLM systems](../07_ai_and_machine_learning/evaluating_llm_systems.md).

## Practice

1. **Draw the trifecta (30 min).** For one AI feature you use, list its private data, untrusted inputs and ways out. *Done when* you can name one leg to remove and what the feature would lose.
2. **Extend the gate (1 hour).** Add a `write_file` tool that may only write under one folder, and a daily limit on emails. *Done when* each rule has an allowed and a denied case.
3. **Secure retrieval (2 hours).** Build a small search over text files where each file lists who may read it. Filter before ranking. *Done when* two users asking the same question get only their own documents.
4. **Legal lab (half a day).** Work through the LLM labs on the PortSwigger Web Security Academy. *Done when* for each you can describe the design change that would have prevented it.

## Check yourself

<details><summary>1. Why can prompt injection not be fixed the way SQL injection was?</summary>

A database can receive the query and the data separately. A model receives one stream of text and has no enforced line between instructions and content.
</details>

<details><summary>2. An assistant only reads web pages and answers questions. It has no private data and no tools that send. Is injection harmless?</summary>

No. A page can still steer the answer, for example towards false information or a harmful link. The damage is smaller, not zero.
</details>

<details><summary>3. Why check the user's access rights in the retrieval step?</summary>

Anything placed in the model's context can appear in its output. Filtering before retrieval means forbidden text never gets there.
</details>

<details><summary>4. A vendor says its filter blocks 99% of injections. What do you ask?</summary>

Measured on which inputs, against whom, and what happens with the rest. You still need limits on what a misled model can do.
</details>

<details><summary>5. Why label text the model wrote after reading a web page as untrusted?</summary>

The page may have shaped it. Treating it as the user's words would let fetched content choose actions indirectly.
</details>

## Watch and read

- [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g), Andrej Karpathy. The last part explains why these systems have new security problems.
- [Prompt injection is not SQL injection](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection), UK NCSC. A short, clear statement of the design problem.
- [The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/), Simon Willison. The three-part test for agents.
- [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813), the CaMeL paper. A research answer built on data flow control.

## Sources

Checked December 2026.

- [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) and [the project's list of entries](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/README.md)
- [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/)
- [UK NCSC: Prompt injection is not SQL injection](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection) (8 December 2025)
- [NIST AI 100-2 E2025, Adversarial Machine Learning](https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-2e2025.pdf)
- [Simon Willison: The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)
- [Debenedetti et al., Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813)
- [Python documentation: pickle](https://docs.python.org/3/library/pickle.html) (security warning)
- [PortSwigger Web Security Academy: Web LLM attacks](https://portswigger.net/web-security/learning-paths/llm-attacks)

_Last reviewed: 2026-12_
