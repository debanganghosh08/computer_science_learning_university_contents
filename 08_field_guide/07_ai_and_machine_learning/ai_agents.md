# AI agents and tool use

> A language model in a loop: it chooses an action, your code runs it, the model reads the result and chooses again.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 22 minutes | [Large language models](large_language_models.md), [Prompt and context engineering](prompt_and_context_engineering.md) | [AIE304](../../03_majors/ai_engineering/year_3/AIE304_tool_use_and_ai_agents_loops_harnesses_memory/README.md), [AIE401](../../03_majors/ai_engineering/year_4/AIE401_multi_agent_systems_mcp_and_orchestration/README.md), [OV12A](../../04_overlaps/OV12_agent_infrastructure_platform/OV12A_running_agents_in_production_sandboxes_durable/README.md) |

## What it is and why it exists

A customer writes, "Where is my order?" A plain language model can only write text. It cannot look into your database. Now suppose you tell the model: "If you need order data, reply with a request called `get_order` and the order number." Your program sees that request, runs a real query, and sends the result back. The model then writes the answer using real data.

That request is a **tool call**. A **tool** is a function you offer to the model: a name, a description and a list of parameters. The model never runs anything. It only asks, and your code decides.

An **agent** is this repeated in a loop until the task is finished. The model may search, read a file, run a test, notice the failure, edit and run again. The surrounding program, often called the **harness**, holds the tools, the history, the limits and the permissions.

It helps to separate two designs:

| | Workflow | Agent |
|---|---|---|
| Who chooses the next step | Your code | The model |
| Number of steps | Known in advance | Unknown |
| Testing and cost | Easier to predict | Harder |
| Use when | The path is the same each time | The path depends on what is found |

Anthropic's guide "Building effective agents" gives sensible advice: use the simplest design that works, and add model control only when you need it.

## How it works

```mermaid
sequenceDiagram
    participant U as User
    participant H as Harness
    participant M as Model
    participant T as Tools
    U->>H: Task
    loop until an answer or a limit
        H->>M: instructions, tool list, history
        M-->>H: tool request
        H->>H: check allow-list, arguments, permission
        H->>T: run the tool
        T-->>H: result or error
    end
    H->>M: history with all results
    M-->>H: final answer
    H-->>U: answer
```

**Tools.** The description is part of the prompt, so write it as you would for a new colleague: what the tool does, when to use it, what each parameter means, what comes back. A few clear tools work better than many overlapping ones. Return short, useful results, and make error messages say how to fix the problem, because the model will read them and try again.

**Memory.** The model remembers nothing between calls. What it "knows" about the task is whatever you send again. **Short-term memory** is the history in the context window. When that grows too large, the harness summarises old steps or drops large results. **Long-term memory** is anything stored outside, such as a notes file or a database, that the agent reads back when needed.

**Planning.** For longer tasks, have the agent write a task list and update it as it works. The list survives summarising, and a person can read it and correct it early.

**MCP.** Without a standard, every application writes its own connector for every service. The **Model Context Protocol** (MCP) is an open protocol for this. An MCP **server** offers tools, data ("resources") and prompt templates. A **host** application, such as a chat app or code editor, connects to servers through MCP **clients**. Messages use JSON-RPC, a simple format for calling a method with parameters.

```mermaid
flowchart LR
    subgraph HOST["Host application"]
        A["Agent loop"] --> C1["MCP client"]
        A --> C2["MCP client"]
    end
    C1 -->|"stdio, same machine"| S1["MCP server: files"]
    C2 -->|"Streamable HTTP"| S2["MCP server: ticket system"]
    S2 --> API["Company API"]
```

The current specification at the time of writing is dated **2026-07-28**. That version made the protocol stateless: the opening `initialize` handshake is gone, and each request states its own protocol version and client capabilities. Older tutorials describe the handshake, so check the date of what you read. A tool call looks like this:

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "get_order",
    "arguments": {"order_id": "A17"},
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientInfo": {"name": "example-client", "version": "1.0.0"},
      "io.modelcontextprotocol/clientCapabilities": {}
    }
  }
}
```

**More than one agent.** A lead agent can split a task and give parts to helpers, each with its own fresh context. This suits wide research where the parts do not depend on each other. It suits tightly linked work, such as most code changes, much less, because helpers cannot see each other's decisions. Anthropic has reported that in its data, agents used about 4 times the tokens of chat, and multi-agent systems about 15 times.

## Worked example

A complete agent loop. The model is replaced by a script so that you can run it without any account. The script misbehaves on purpose: it asks for a tool that does not exist, sends an amount as text, and tries to spend money.

```python
# The "model" is a script, so the run is repeatable. A real agent calls a language model here.
ORDERS = {"A17": {"item": "keyboard", "status": "delayed", "paid": 1499}}

def get_order(order_id):
    return ORDERS.get(order_id) or f"no order {order_id}"

def refund(order_id, amount):
    return f"refunded {amount} on {order_id}"

TOOLS = {  # name: (function, expected argument types, needs a person's approval)
    "get_order": (get_order, {"order_id": str}, False),
    "refund":    (refund, {"order_id": str, "amount": int}, True),
}

SCRIPT = [
    {"tool": "get_order", "args": {"order_id": "A17"}},
    {"tool": "run_shell", "args": {"command": "ls"}},
    {"tool": "refund",    "args": {"order_id": "A17", "amount": "1499"}},
    {"tool": "refund",    "args": {"order_id": "A17", "amount": 1499}},
    {"answer": "Order A17 is delayed. The refund needs a person to approve it."},
]

def mock_model(history):
    return SCRIPT[min(len(history), len(SCRIPT) - 1)]

def run_tool(call, approve):
    """Code, not the model, decides what is allowed to run."""
    if call["tool"] not in TOOLS:
        return "error: tool not on the allow-list"
    function, schema, risky = TOOLS[call["tool"]]
    args = call["args"]
    if set(args) != set(schema) or any(not isinstance(args[k], t) for k, t in schema.items()):
        return "error: arguments do not match the schema"
    if risky and not approve(call):
        return "error: a person did not approve this action"
    return function(**args)

def agent(task, model, approve, max_steps):
    history = []                                   # the agent's memory for this task
    for step in range(1, max_steps + 1):
        action = model(history)
        if "answer" in action:
            return f"done in {step} steps: {action['answer']}"
        result = run_tool(action, approve)
        print(f"step {step}: {action['tool']} -> {result}")
        history.append((action, result))           # the model sees this on its next turn
    return "stopped: step budget used up"

deny = lambda call: False                          # stands in for a person pressing "No"
print(agent("Where is order A17?", mock_model, deny, max_steps=8))
print("--- same run, budget of 2 ---")
print(agent("Where is order A17?", mock_model, deny, max_steps=2))
```

Output:

```text
step 1: get_order -> {'item': 'keyboard', 'status': 'delayed', 'paid': 1499}
step 2: run_shell -> error: tool not on the allow-list
step 3: refund -> error: arguments do not match the schema
step 4: refund -> error: a person did not approve this action
done in 5 steps: Order A17 is delayed. The refund needs a person to approve it.
--- same run, budget of 2 ---
step 1: get_order -> {'item': 'keyboard', 'status': 'delayed', 'paid': 1499}
step 2: run_shell -> error: tool not on the allow-list
stopped: step budget used up
```

Every protection is ordinary code. None of them depends on the model behaving well.

**Why long runs are costly and fragile.** Each turn sends the whole history again. The numbers below are examples: 3,000 tokens of instructions and tool list, and 800 tokens added per step.

```python
def run_cost(steps, fixed=3000, per_step=800, output=200):
    """Input tokens: every turn sends the instructions plus everything that happened so far."""
    total_in = sum(fixed + per_step * s for s in range(steps))
    return total_in, output * steps

print("steps  input tokens  output tokens  success if each step is 98% reliable")
for steps in [1, 5, 10, 20, 40]:
    tokens_in, tokens_out = run_cost(steps)
    print(f"{steps:5}  {tokens_in:12,}  {tokens_out:13,}  {0.98 ** steps:10.0%}")
```

Output:

```text
steps  input tokens  output tokens  success if each step is 98% reliable
    1         3,000            200         98%
    5        23,000          1,000         90%
   10        66,000          2,000         82%
   20       212,000          4,000         67%
   40       744,000          8,000         45%
```

Input tokens grow with the square of the number of steps. **Prompt caching**, where the provider charges less for a repeated beginning, lowers the price but not the growth of the context. The last column assumes each step fails independently and nothing recovers. Real agents do recover, which is why tests, checks and retries matter so much.

## Permissions, sandboxes and prompt injection

An agent reads things other people wrote: web pages, emails, issue reports, tool results. A model cannot reliably tell those apart from instructions. **Prompt injection** is text planted so that the agent follows it. No prompt wording fully prevents this, so limit what a fooled agent can do.

Be most careful when one agent has all three of these: access to private data, exposure to untrusted content, and a way to send data out. Remove at least one.

- **Least privilege:** give only the tools and data this task needs, with short-lived credentials.
- **Sandbox:** run code in an isolated container or virtual machine with no secrets in it and network access blocked unless listed.
- **Approval:** ask a person before actions that spend, delete, publish or send. Show exactly what will happen.
- **Audit log:** record every tool call, its arguments and who approved it.

The [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications/) lists the main risks, starting with an attacker redirecting the agent's goal. Testing an agent that is not yours needs written permission. Practise attacks only on systems built for it, such as the PortSwigger Web Security Academy or OWASP Juice Shop. See also [Responsible AI](responsible_ai.md).

## Where it is used

- **Coding assistants** that read a repository, edit files and run tests. See [Building with AI agents](../04_software_engineering/building_with_ai_agents.md).
- **Customer support** that looks up accounts and drafts or performs limited actions.
- **Research assistants** that run many searches and write a cited summary.
- **Operations**, where an agent gathers logs and metrics during an incident and suggests a cause.

The idea is older than language models. NASA flew an autonomous planning system, the Remote Agent, on Deep Space 1 in 1999, and it hit a deadlock in flight, in a part closely related to one that engineers had formally checked before launch.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Fixed workflow | Predictable cost and behaviour | Cannot handle surprises |
| Single agent | Flexibility with one shared context | The context fills up on long tasks |
| Several agents | Parallel work and clean contexts | Many more tokens, lost details at each hand-off |
| Narrow tools such as `refund` | Easy to check and permit | More tools to write |
| One broad tool such as a shell | Can do almost anything | Can do almost anything, so it needs a strong sandbox |
| Human approval on actions | Safety | Delay, and people click "yes" when asked too often |

Do not build an agent for a task that a script or a single model call already does well.

## Common mistakes

1. **No limits.** Set a maximum number of steps, a token budget and a time limit, or a stuck agent repeats itself until the bill arrives.
2. **Trusting the model's report.** "I fixed it" is a claim. Check with a test or by reading the state the tool changed.
3. **Huge tool results.** Returning a 5,000-line log fills the context with noise. Return the matching lines and a way to ask for more.
4. **Retrying actions that are not safe to repeat.** A timeout does not tell you whether the payment happened. Make actions **idempotent**: sending the same request twice has the effect of once, often by using a request id.
5. **Rules only in the prompt.** "Never delete the database" is a request. Removing the permission is a rule.

## What strong engineers know

- **The harness matters as much as the model.** Good error messages, a way to verify work and sensible context handling turn the same model from unreliable into useful.
- **Give the agent a way to check itself.** A failing test, a type checker or a schema validator lets it correct mistakes without a person. Tasks without a check are much harder to automate.
- **Design tools for the reader.** If people on your team could not choose correctly between two tools from their descriptions, the model cannot either.
- **Read the transcripts.** Reading twenty full runs shows problems that no summary metric shows, such as looping, ignored errors or a guessed file path.
- **Save state outside the process.** Long runs get interrupted. If each finished step is recorded, you can resume instead of paying again and repeating side effects.

## Practice

1. **Add a rule (30 min).** Make `refund` reject any amount above what was paid, inside the tool, even with approval. *Done when* a test with 999999 fails safely.
2. **Loop detection (1 hour).** Stop the agent when the same tool is called with the same arguments three times. *Done when* a script that repeats itself stops with a clear message.
3. **Write an MCP server (2 hours).** Follow the official quickstart and expose one read-only tool over your own notes. *Done when* a host application can list and call it.
4. **Resume after a crash (half a day).** Save `history` to a file after every step. *Done when* killing the program and restarting it does not repeat a completed action.

## Check yourself

<details><summary>1. Who actually executes a tool call?</summary>

Your program. The model only returns a name and arguments. That is why checks and permissions belong in your code.
</details>

<details><summary>2. An agent works well for 5 steps and badly at 40. Give two reasons.</summary>

Small error rates multiply across steps, and the context fills with old and irrelevant results that distract the model.
</details>

<details><summary>3. An agent reads incoming email and can send email. What is the risk and one fix?</summary>

A planted instruction in an email could make it forward private data. Require approval for sending, or restrict recipients, or separate the reading agent from the one with private data.
</details>

<details><summary>4. When is a workflow better than an agent?</summary>

When the steps are known, such as extract, validate, then store. It is cheaper, easier to test and fails in predictable places.
</details>

<details><summary>5. What does MCP standardise, and what does it not do?</summary>

It standardises how applications discover and call tools and read resources. It does not make a server trustworthy or decide what your agent is allowed to do.
</details>

## Watch and read

- [Software Is Changing (Again)](https://www.youtube.com/watch?v=LCEmiRjPEtQ), Andrej Karpathy. Why partial autonomy with fast human checking beats full autonomy today.
- [The Remote Agent Experiment](https://www.youtube.com/watch?v=_gZK0tW8EhQ), Ron Garret, Google Tech Talk. An autonomous system in space and the bug that got through.
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), Anthropic. Common patterns and when to use each.
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification/2026-07-28). The primary source.

## Sources

Checked December 2026.

- [MCP specification 2026-07-28: key changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (stateless protocol, removed handshake)
- [MCP specification: tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) (message format and security considerations)
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (workflows and agents)
- [Anthropic: How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) (token use)
- [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications/) (risk list)
- [NASA Ames: formal analysis of the Remote Agent](https://ntrs.nasa.gov/api/citations/20000055731/downloads/20000055731.pdf) (the 1999 in-flight deadlock)

_Last reviewed: 2026-12_
