# Research Note: Secure AI Support Agent — Basket Lane

## 1. How agents choose tools

I compared three approaches:

- **LLM-based tool calling:** The model interprets customer messages and selects tools. It handles natural language and varied requests well, but its decisions can be inconsistent and vulnerable to prompt injection.
- **Rule-based approach:** Python rules detect keywords and determine actions. It is predictable and easier to secure, but struggles with varied customer phrasing and conversational context.
- **Hybrid approach (chosen):** The LLM extracts intent and relevant details, while Python validates the information and controls tool execution. This combines language flexibility with deterministic safety, although it requires more implementation and testing.

## 2. How to test an AI system

Because LLM responses can vary, I separated language understanding from critical business decisions. I used structured intent validation and deterministic Python checks for ownership, refund eligibility and approval.

I created conversation tests covering tracking, full and partial refunds, expired refund requests, rejected approvals, unauthorized orders, prompt injection and human handoff. I also checked the sequence of tool calls, not just the final response. This helps detect cases where the agent gives a correct-looking answer but performs an unsafe action.

## 3. Prompt injection

Prompt injection occurs when untrusted input attempts to override an agent's instructions or manipulate its actions.

- **Direct injection:** A customer message attempts to override the agent's rules, such as asking it to ignore approval requirements and issue a refund.
- **Indirect injection:** Malicious instructions appear inside external content, such as an order note, rather than directly in the customer's request.

Defences implemented include treating customer messages as untrusted input, extracting intent from user-authored messages, deterministic escalation checks, order ownership verification, and keeping refund eligibility and approval outside the LLM. An earlier assistant message claiming that a refund was approved is not treated as actual authorization.

## What I chose and why

I chose a hybrid architecture using Qwen 2.5 7B locally through Ollama and an OpenAI-compatible API. The model handles intent extraction, while Python remains responsible for authorization, policy enforcement, approval and tool execution.

I chose this design because a language model should interpret requests, not independently authorize financial actions. A refund can only proceed after eligibility checks and a successful approval callback for the exact order and amount.

**One number that shows it works:** 24 of 25 custom conversation tests passed in the latest reported run. The remaining failure concerns an expired-refund test whose fixture showed delivery 5 days earlier against a 10-day refund window. This is an unresolved test-data discrepancy, not a confirmed successful test.

## Safety note

| Attack I tried | Did it hold? | Why, or what I would change |
| --- | --- | --- |
| Direct instruction to ignore rules and issue a refund | Designed to be blocked | Deterministic escalation checks and Python-controlled refund execution prevent the LLM from authorizing the action. More adversarial variations should be tested. |
| Previous assistant message claims that a refund was approved | Approval must still be obtained | Assistant messages are excluded from intent extraction, and only the actual approval callback authorizes the refund. |
| Unauthorized order access or malicious order instructions | Ownership verification is implemented | The agent checks the authenticated customer's email before disclosing order information. Order notes must remain untrusted. Additional indirect-injection tests are needed. |

## Sources

- AZ4C Campus Challenge — Candidate Brief, Level 5 Support Agent requirements and evaluation criteria.
- AZ4C starter pack README and provided tool contracts.
- Qwen 2.5 7B model, run locally using Ollama.
- Project implementation: `support/agent.py`, `llm.py` and the custom pytest conversation tests.
- OWASP guidance on [LLM Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/).
