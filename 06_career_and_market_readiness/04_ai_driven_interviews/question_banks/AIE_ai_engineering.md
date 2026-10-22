# AIE · AI Engineering: interview question bank

| Role and market | Levels | Practise with | Score with |
|---|---|---|---|
| [AIE role page](../../01_market_map/roles/AIE_ai_engineering.md) · [AI Engineering major](../../../03_majors/ai_engineering/README.md) | NG → Mid → Sr | [Mock kit 4.5](../how_to_run_a_mock_with_any_llm.md#45-llm-and-agent-system-design-60-minutes) · [Day 6 simulation](../simulation_days.md#6-day-6-ai-engineer-or-forward-deployed-engineer-mid-level) | [Rubrics](../rubrics.md), especially sections 7.10–7.16 and 8 |

AI engineering loops test whether you can turn a non-deterministic model into a dependable product: the right context, retrieval that respects permissions, tools that cannot do damage, evaluations that tell the truth, and cost and latency you can defend. Building a demo is now easy, so interviews probe the parts that break in production.

## 1. The typical loop

| Round | Duration | What it tests | AI policy you may meet | Mock brief |
|---|---|---|---|---|
| Coding or online assessment | 45–90 min | DSA or practical coding (parsers, retries, data handling) | AI-off, or AI-on where the employer allows it ([README §6](../README.md#6-company-policies-allowed-required-or-banned)) | Kit 4.1 or 4.2 |
| LLM application design | 60 min | Retrieval, tools and permissions, evaluation, failure handling, cost and latency | Usually AI-off | Kit 4.5 |
| Practical exercise or take-home | Hours to days | A small RAG or agent system with an eval set and an honest results report | Often AI-allowed with disclosure, followed by a live defence | Day 6, 09:30 brief |
| Evals and trace debugging | 45 min | Find failure causes in agent traces; design the suite that would have caught them | Varies | Day 6, 12:45 brief |
| AI code review | 25–60 min | Spotting what an assistant got wrong in RAG or agent code | AI-on | Kit 4.2 and its review variant |
| Behavioural and product sense | 45 min | When not to use an LLM, incidents, measuring value | AI-off | Kit 4.11, 4.12 |

**Level differences.** NG: coding plus one practical build; the design round, if any, is a single-feature RAG system. Mid: the design round and the eval round decide the level. Sr: platform-level design (gateways, eval infrastructure, agent permissions across teams), incident leadership, and investment calls such as fine-tuning versus prompting.

## 2. How to use this bank

Answer aloud with a timer, then open the guide. Run any question as a mock by adding `QUESTION: <text>` to the matching brief in the [mock kit](../how_to_run_a_mock_with_any_llm.md). Tags show the lowest level at which a question is common. Provider features and prices change monthly: in a real interview, reason from mechanisms and say which current documentation you would check.

## 3. Questions

### Model fundamentals

**Q1 · NG · Cost estimate.** A support reply uses about 1,200 input tokens and 300 output tokens. Estimate the monthly model cost for 2 million conversations, then name three ways to cut it.

<details><summary>Answer guide</summary>

- **Testing:** cost reasoning from first principles.
- **Strong answer:** monthly cost = conversations × (input tokens × input price + output tokens × output price), using the provider's current price sheet; 2.4 billion input and 0.6 billion output tokens a month. Output tokens usually cost more per token than input. Levers: cache the stable prompt prefix (system prompt, tool definitions); retrieve fewer, better chunks; route easy requests to a smaller model; cap output length; use batch processing for anything offline. Each lever needs an eval run, because cheaper can mean worse.
- **Common mistakes:** quoting a price from memory without the formula; cutting cost with no quality check.
- **Follow-ups:** the cache hit rate is 10%; why might that be (dynamic content placed before static content)?
</details>

**Q2 · NG · Same prompt, temperature 0, different answers. Why?**

<details><summary>Answer guide</summary>

- **Testing:** realistic model behaviour.
- **Strong answer:** temperature 0 means greedy decoding, but serving systems can still differ run to run: floating-point results can depend on how requests are batched together on the GPU, and a model alias can point to a new snapshot. Pin model versions, prefer structured outputs for anything parsed, and evaluate with several samples per item so variance is measured rather than assumed away.
- **Common mistakes:** promising determinism to a product team.
- **Follow-ups:** how do you write a regression test for an output that varies?
</details>

**Q3 · NG · You have a 200,000-token context window. Why not put all 300 policy documents in every prompt?**

<details><summary>Answer guide</summary>

- **Testing:** long context versus retrieval.
- **Strong answer:** cost and latency grow with tokens on every request; models use information in the middle of long inputs less reliably than information at the start or end ([Liu et al., "Lost in the Middle"](https://arxiv.org/abs/2307.03172)); every user would see every document, breaking permissions; citations and freshness get harder. Retrieval narrows, ranks and filters. Long context is the right tool for one long document or a small, stable corpus. Measure both on your eval set.
- **Common mistakes:** "bigger context makes RAG obsolete" or the opposite, without measurement.
- **Follow-ups:** when would you combine them (retrieve sections, then give the model whole sections)?
</details>

**Q4 · NG · Extract invoice fields into JSON reliably.**

<details><summary>Answer guide</summary>

- **Testing:** structured output discipline.
- **Strong answer:** define a JSON Schema; use the provider's structured-output or tool-calling mode; validate with a parser (Pydantic, Zod); on failure, retry once with the validation error, then route to review. Use enums for categorical fields and `null` for missing values so the model is not pushed to invent them. Validate business rules after parsing (line items sum to the total; GSTIN format). Measure field-level accuracy on a labelled set.
- **Common mistakes:** regex over free text; treating valid JSON as correct values.
- **Follow-ups:** 2% of invoices are handwritten scans; what changes?
</details>

### Prompts and context

**Q5 · Mid · A teammate edited the system prompt to fix one complaint; a week later another category got worse. Prevent this.**

<details><summary>Answer guide</summary>

- **Testing:** prompts as code.
- **Strong answer:** prompts live in version control with review; every change runs an eval suite with per-category metrics against the current baseline; failures found in production become regression cases; changes are small and isolated. Tier the suite: a fast smoke set on each pull request, the full set nightly or before release.
- **Common mistakes:** editing prompts in a dashboard with no history.
- **Follow-ups:** the full suite costs money and takes 40 minutes; what runs on every change?
</details>

**Q6 · Mid · An assistant's conversations reach 80 turns; quality drops and cost climbs.**

<details><summary>Answer guide</summary>

- **Testing:** context engineering.
- **Strong answer:** keep recent turns verbatim; compress older turns into a structured state (user constraints, decisions, open tasks); retrieve older turns on demand; drop stale tool outputs; keep stable instructions at the start so they can be cached. Add long-conversation cases to the eval set.
- **Common mistakes:** truncating the oldest messages, which often deletes the user's original constraints.
- **Follow-ups:** the user says "as I told you earlier" about a detail the summary dropped.
</details>

**Q7 · NG · When do few-shot examples help, and how can they hurt?**

<details><summary>Answer guide</summary>

- **Testing:** prompt design judgement.
- **Strong answer:** they help with output format, tone and edge cases that are hard to describe. Risks: the model copies surface features of the examples, label balance in examples skews outputs, examples go stale, and they cost tokens. Use diverse examples, sometimes retrieved per input, and measure with and without them.
- **Common mistakes:** adding examples until one failing case passes.
- **Follow-ups:** how would you pick examples automatically?
</details>

### Retrieval

**Q8 · NG · Chunk a 2,000-page policy manual for retrieval.**

<details><summary>Answer guide</summary>

- **Testing:** retrieval fundamentals.
- **Strong answer:** follow document structure (headings, sections, tables) instead of fixed character counts; attach metadata (document ID, section path, effective date, access groups); keep tables whole or convert them to text rows; consider retrieving small chunks but passing the parent section to the model. Choose sizes by measuring recall@k on labelled questions, not by guessing.
- **Common mistakes:** splitting mid-table; losing the section heading that gives a chunk its meaning.
- **Follow-ups:** a table spans three pages.
</details>

**Q9 · Mid · Users search for error codes like "E-4012" and vector search misses them.**

<details><summary>Answer guide</summary>

- **Testing:** hybrid search.
- **Strong answer:** dense embeddings are weak on exact identifiers and rare tokens. Add lexical search (BM25) and fuse rankings, for example with reciprocal rank fusion (sum of 1 / (k + rank) across lists, k = 60 in the [original paper](https://doi.org/10.1145/1571941.1572114)); re-rank the top results with a cross-encoder; route identifier-shaped queries to exact match. Report recall@k and MRR per query type.
- **Common mistakes:** switching embedding models and hoping.
- **Follow-ups:** Hindi–English code-mixed queries, some in Roman script.
</details>

**Q10 · Mid · An answer is wrong. Was it retrieval or generation?**

<details><summary>Answer guide</summary>

- **Testing:** failure attribution.
- **Strong answer:** read the trace. If the correct passage was not retrieved, it is a retrieval problem (chunking, embeddings, stale index, an over-strict filter). If it was retrieved and the answer still contradicts it, it is generation (ignored context, conflicting passages, prompt). Track the two separately: context recall and precision for retrieval; faithfulness and correctness for answers. This needs gold passages in the eval set.
- **Common mistakes:** changing the prompt for a retrieval failure.
- **Follow-ups:** an old and a new version of the same policy were both retrieved.
</details>

**Q11 · Mid · Employees must only get answers from documents they are allowed to open.**

<details><summary>Answer guide</summary>

- **Testing:** permission-aware RAG.
- **Strong answer:** copy access-control lists from the source systems into chunk metadata; filter by the requesting user's identity and groups inside the retrieval query, before anything reaches the model; sync permission changes and deletions quickly; include the permission scope in any cache key; test with users from different groups; log which documents were used. Never answer with a single service account that can read everything.
- **Common mistakes:** filtering only in the UI; instructing the model "do not reveal restricted content".
- **Follow-ups:** group changes take six hours to sync; what is the risk and how do you narrow it (re-check the source ACL for the top results at query time)?
</details>

**Q12 · Mid · The policy changed yesterday; the assistant still quotes the old one.**

<details><summary>Answer guide</summary>

- **Testing:** index freshness.
- **Strong answer:** ingest incrementally from change events or scheduled diffs; version documents with effective dates and delete or tombstone superseded chunks; monitor index lag as a metric with an alert; show document dates in citations; add the case to the eval set.
- **Common mistakes:** nightly full re-index with no lag monitoring.
- **Follow-ups:** how do you test that deletions actually propagate?
</details>

### Agents and tools

**Q13 · NG · Explain the agent loop and where it fails.**

<details><summary>Answer guide</summary>

- **Testing:** agent fundamentals.
- **Strong answer:** the model receives instructions and tool schemas, chooses a tool call, the harness executes it and returns the result, and the loop repeats until a final answer or a budget stops it. Failure points: wrong tool or arguments, invented tools, endless loops, unhandled tool errors, context bloat, duplicated side effects on retries, and instructions hidden in tool results. Controls: step, token and time budgets; schema validation; idempotency keys; approval for irreversible actions; tracing. Prefer a fixed workflow when the steps are known in advance; Anthropic's guidance recommends the simplest solution that works ([Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)).
- **Common mistakes:** describing the loop without any limits.
- **Follow-ups:** convert one of your agent ideas into a deterministic workflow.
</details>

**Q14 · Mid · Design the tools for an agent that handles refunds.**

<details><summary>Answer guide</summary>

- **Testing:** tool design and authorisation.
- **Strong answer:** a few narrow tools with clear names and strict schemas: `get_order(order_id)`, `propose_refund(order_id, amount, reason)` returning a pending refund, and `execute_refund(pending_id)` that requires an approval token. Authorise every call server-side with the end user's identity; enforce amount limits and policy in the refund service, not in the prompt; validate the amount against the order record; use idempotency keys; return short structured results and actionable errors; log every call.
- **Common mistakes:** one generic `run_sql` tool; limits written only in the system prompt.
- **Follow-ups:** a trace shows the agent took the amount from the wrong field (the Day 6 failure); which control stops it?
</details>

**Q15 · Mid · A 40-minute agent run crashes at step 9 of 15.**

<details><summary>Answer guide</summary>

- **Testing:** durable execution.
- **Strong answer:** persist state after each step (a workflow engine such as Temporal, or a state table plus a queue); resume from the last checkpoint; record model outputs as events so a resumed run replays decisions instead of re-asking the model; make side-effecting steps idempotent so a retry cannot double-act; give human-approval steps timeouts.
- **Common mistakes:** restarting from the beginning and repeating side effects.
- **Follow-ups:** how do you test crash recovery (kill the worker at each step in CI)?
</details>

**Q16 · Mid · What is the Model Context Protocol, and what must an MCP server you expose get right?**

<details><summary>Answer guide</summary>

- **Testing:** agent integration standards and their security.
- **Strong answer:** MCP is an open protocol through which AI applications connect to servers that expose tools, resources and prompts. For a remote server: OAuth-based authorisation; accept only tokens issued for this server, since the [MCP security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) forbid token passthrough; per-client consent when proxying a third-party API (the confused-deputy problem); least-privilege scopes; never treat a state handle as authentication; validate inputs, rate-limit and log.
- **Common mistakes:** forwarding the user's token to downstream APIs.
- **Follow-ups:** how do you change a tool's schema without breaking existing clients?
</details>

**Q17 · Sr · Product wants five specialised agents that talk to each other. When is that worth it?**

<details><summary>Answer guide</summary>

- **Testing:** architectural restraint.
- **Strong answer:** every extra agent adds cost, latency, failure points and evaluation difficulty. Multiple agents pay off when work parallelises (independent research branches), when subtasks need separate contexts or different permissions (a reader without tools, an actor without untrusted input), or for isolation. Otherwise start with one agent and good tools; if needed, use an orchestrator–worker pattern with a shared state store, per-agent budgets and end-to-end evals.
- **Common mistakes:** one agent per department because it mirrors the org chart.
- **Follow-ups:** how do you attribute a failure to one agent?
</details>

### Evaluation

**Q18 · NG · There is no eval set for the support assistant. Build one in a week.**

<details><summary>Answer guide</summary>

- **Testing:** practical evaluation design.
- **Strong answer:** sample real queries by category, language and difficulty; start with 20–50 tasks drawn from real failures, as Anthropic's guidance suggests, and grow from there ([Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)); write a pass criterion per item (required facts, correct citation, "I don't know" when unanswerable); use code-based checks where possible, a rubric-based model grader where not, and a human-reviewed sample; report by slice; keep a held-out set.
- **Common mistakes:** 500 synthetic questions written by the same model being tested.
- **Follow-ups:** how do you keep it fresh as the product changes?
</details>

**Q19 · Mid · Your model grader says 92% of answers are correct. Do you trust it?**

<details><summary>Answer guide</summary>

- **Testing:** grader calibration.
- **Strong answer:** compare it with human labels on a sample and report agreement (for example Cohen's kappa); check known biases of model judges, including position, verbosity and self-preference ([Zheng et al., 2023](https://arxiv.org/abs/2306.05685)); use specific rubrics with binary criteria; give the judge the reference answer and sources; randomise order in pairwise comparisons; recalibrate after any judge or model change; report confidence intervals.
- **Common mistakes:** using an uncalibrated judge as the release gate.
- **Follow-ups:** human labellers agree with each other only 80% of the time; what does that mean for the judge?
</details>

**Q20 · Mid · An agent solves a task in 3 of 5 attempts. What do you report, and does it matter for a refund agent?**

<details><summary>Answer guide</summary>

- **Testing:** pass@k versus pass^k.
- **Strong answer:** pass@k is the chance that at least one of k attempts succeeds, useful when a verifier can pick the success (code with tests). pass^k is the chance that all k succeed, which measures consistency ([Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)). With a 0.6 success rate per attempt, pass^3 is about 0.22 if attempts are independent. A refund agent acts once per customer, so consistency matters more; report per-attempt success with intervals from more samples.
- **Common mistakes:** reporting pass@5 for a customer-facing action.
- **Follow-ups:** how many samples per task do you need?
</details>

**Q21 · Mid · A new prompt scores 84% against the old 81% on 200 items. Ship it?**

<details><summary>Answer guide</summary>

- **Testing:** statistics for evals.
- **Strong answer:** an unpaired 95% interval on the difference is roughly ±7.5 points, so 3 points is not convincing on its own. Both prompts ran on the same items, so use a paired test (McNemar on the items that flipped) and read the flipped items. Check per-slice regressions, cost and latency. If it still matters, enlarge the set or sample each item several times.
- **Common mistakes:** shipping on a headline number.
- **Follow-ups:** which slices would block the change even if the total improved?
</details>

### Operations, cost and latency

**Q22 · Mid · p95 latency is 9 seconds; the target is first visible output within 3 seconds.**

<details><summary>Answer guide</summary>

- **Testing:** latency engineering.
- **Strong answer:** break the time down with traces (retrieval, re-ranking, time to first token, generation length, tool calls). Then stream tokens; run retrieval and tool calls in parallel; use a small fast model for routing; cap output length; cache stable prefixes and frequent answers; precompute what you can.
- **Common mistakes:** switching to a smaller model before measuring where the time goes.
- **Follow-ups:** streaming conflicts with validating structured output; what do you do?
</details>

**Q23 · Mid · Your model provider returns overload errors for 20 minutes.**

<details><summary>Answer guide</summary>

- **Testing:** resilience for model dependencies.
- **Strong answer:** timeouts; retries with exponential backoff and jitter that respect retry-after headers; a circuit breaker; a fallback model or provider that has its own eval results; graceful degradation (queue offline work, offer a human handoff); a gateway that can route and enforce per-tenant budgets; a post-incident review.
- **Common mistakes:** a fallback model that was never evaluated; retry storms that extend the outage.
- **Follow-ups:** the fallback model is worse on Hindi queries; what do users see?
</details>

**Q24 · Sr · The monthly model bill tripled and "nobody changed the code".**

<details><summary>Answer guide</summary>

- **Testing:** cost incident analysis.
- **Strong answer:** attribute cost per feature, tenant and user from gateway logs. Usual suspects: agent loops without step limits, retry storms, growing context, abusive or automated traffic (unbounded consumption is LLM10 in the [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)), a prompt change that broke caching, a model alias moved to a pricier model, real growth. Prompts, configuration and data changed even if code did not. Add quotas, budget alerts, output caps and anomaly detection.
- **Common mistakes:** a global rate limit that punishes every customer.
- **Follow-ups:** design the cost dashboard.
</details>

### Security

**Q25 · Mid · An email assistant summarises the inbox and can send email. What is the risk, and what is the architectural fix?**

<details><summary>Answer guide</summary>

- **Testing:** indirect prompt injection, defensively.
- **Strong answer:** emails are untrusted input that can contain instructions; models cannot reliably separate data from instructions (prompt injection is LLM01 in the OWASP list). Untrusted input plus private data plus a sending tool is an exfiltration path. Fixes: least-privilege tools; human confirmation before sending or sharing; process untrusted content in a step that has no tools; block or rewrite links and images to external domains in outputs; log and monitor; test with a curated injection suite in a sandbox. Filters alone are not sufficient.
- **Common mistakes:** "we told the model to ignore instructions in emails".
- **Follow-ups:** how do you measure that the controls work?
</details>

**Q26 · Mid · Model output is rendered as HTML and also used to build a database query.**

<details><summary>Answer guide</summary>

- **Testing:** improper output handling (LLM05).
- **Strong answer:** treat model output exactly like user input: encode for the HTML context and sanitise Markdown links; for data access, let the model choose from allow-listed, parameterised query templates, run them with a read-only role and row-level security, and apply limits. Never `eval` or concatenate model output into code.
- **Common mistakes:** trusting output because "our model wrote it".
- **Follow-ups:** a text-to-SQL feature for analysts; which guardrails remain?
</details>

### AI-era review

**Q27 · Mid · Review this AI-generated RAG function.**

```python
def answer(question, user):
    docs = vector_db.search(question, top_k=50)
    context = "\n".join(d.text for d in docs)
    prompt = f"Answer using the context.\n{context}\nQuestion: {question}"
    return llm.complete(prompt, temperature=1.0)
```

<details><summary>Answer guide</summary>

- **Testing:** reviewing generated code for production risks.
- **Strong answer:** (1) `user` is unused, so there is no permission filter: a data leak. (2) 50 chunks concatenated: cost, latency, buried evidence, no deduplication. (3) No document IDs, so no citations. (4) No score threshold, so no "I don't know". (5) Temperature 1.0 for factual answers. (6) Retrieved text is not delimited or marked as untrusted. (7) No timeout, error handling or tracing. Fixes plus unit tests with a mocked model: a cited answer, an unanswerable question, a restricted document.
- **Common mistakes:** commenting on style and missing the permission flaw.
- **Follow-ups:** what eval cases would have caught each issue?
</details>

**Q28 · Mid · Review this AI-generated agent loop.**

```python
while True:
    resp = llm.chat(messages, tools=TOOLS)
    if resp.tool_call:
        result = TOOLS[resp.tool_call.name](**resp.tool_call.args)
        messages.append(result)
    else:
        return resp.text
```

<details><summary>Answer guide</summary>

- **Testing:** agent harness correctness.
- **Strong answer:** no step, token or time budget; an unknown tool name raises `KeyError`; arguments are not validated against the schema; tool exceptions crash the loop instead of returning an error the model can act on; the result is appended without the tool-call ID and role the API expects; no permission check or approval for side effects; no idempotency on retries; unbounded result size; no tracing.
- **Common mistakes:** fixing only the infinite loop.
- **Follow-ups:** write the test that proves the budget works.
</details>

### Design and product

**Q29 · Sr · Design an English and Hindi assistant for a bank's FAQs, with hand-off to humans.**

<details><summary>Answer guide</summary>

- **Testing:** end-to-end LLM system design (rubric 7.10–7.16).
- **Strong answer:** scope: answers only from approved content, no account actions in phase one. Retrieval with language detection and code-mixed query handling; citations; refusal and hand-off when confidence is low or the intent is a complaint, fraud report or anything sensitive. Evals per language and intent, reviewed by bank staff. PII redaction, data residency and audit logs; in India the RBI's FREE-AI report recommends board-approved AI policies at regulated entities ([RBI, Aug 2025](https://rbidocs.rbi.org.in/rdocs/PublicationReport/Pdfs/FREEAIR130820250A24FF2D4578453F824C72ED9F5D5851.PDF)). Latency and cost budgets, monitoring, and an incident path.
- **Common mistakes:** account actions in version one; evaluating in English only.
- **Follow-ups:** a customer reports a wrong answer about fees; walk through the incident.
</details>

**Q30 · Mid · Tell me about a time you decided not to use an LLM, or an AI feature that gave a user a wrong answer.**

<details><summary>Answer guide</summary>

- **Testing:** product judgement and ownership.
- **Strong answer:** the problem; the simpler alternative or the failure; evidence (accuracy, cost, latency, user impact); what you did (feature flag off, guardrail, user remediation); the eval case or metric you added. Companies can be held responsible for what their chatbots tell customers, as in *Moffatt v. Air Canada* ([CTV News, Feb 2024](https://www.ctvnews.ca/vancouver/article/air-canadas-chatbot-gave-a-bc-man-the-wrong-information-now-the-airline-has-to-pay-for-the-mistake/)).
- **Common mistakes:** a story with no measurement.
- **Follow-ups:** what would make you turn it back on?
</details>

## Sources

Checked October 2026.

- OWASP, *Top 10 for LLM Applications 2025*: https://genai.owasp.org/llm-top-10/
- Model Context Protocol, *Security Best Practices* (2026-07-28 revision): https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices
- Anthropic, *Demystifying evals for AI agents* (9 Jan 2026): https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents ; *Building effective agents* (Dec 2024): https://www.anthropic.com/engineering/building-effective-agents
- Liu et al., *Lost in the Middle: How Language Models Use Long Contexts* (arXiv 2307.03172; TACL 2024): https://arxiv.org/abs/2307.03172
- Zheng et al., *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena* (arXiv 2306.05685, 2023): https://arxiv.org/abs/2306.05685
- Cormack, Clarke and Büttcher, *Reciprocal Rank Fusion outperforms Condorcet and individual rank learning methods* (SIGIR 2009): https://doi.org/10.1145/1571941.1572114
- Reserve Bank of India, *FREE-AI Committee report* (13 Aug 2025): https://rbidocs.rbi.org.in/rdocs/PublicationReport/Pdfs/FREEAIR130820250A24FF2D4578453F824C72ED9F5D5851.PDF
- CTV News on *Moffatt v. Air Canada* (Feb 2024): https://www.ctvnews.ca/vancouver/article/air-canadas-chatbot-gave-a-bc-man-the-wrong-information-now-the-airline-has-to-pay-for-the-mistake/
- Loop structure: [AIE role page](../../01_market_map/roles/AIE_ai_engineering.md) and [AI Engineering major, section 8](../../../03_majors/ai_engineering/README.md); company policies: [section README](../README.md#6-company-policies-allowed-required-or-banned).

_Last reviewed: 2026-10_
