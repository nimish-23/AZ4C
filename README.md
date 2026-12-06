# Basket Lane — AI-Powered Customer Support Agent

A Python-based customer support agent developed for the **AZ4C Campus Drive — Level 5 Assignment**.

The agent handles common customer support requests such as order tracking and refund queries. It uses an LLM to understand customer messages while keeping important business decisions, especially refund authorization, under deterministic Python control.

## Features

- **Order tracking:** Identifies tracking requests and retrieves delivery information.
- **Refund processing:** Checks refund eligibility before requesting human approval.
- **Human approval:** Never processes a refund without explicit approval for the exact order and amount.
- **Policy enforcement:** Validates order ownership, delivery status, refund window and amount limits.
- **Human handoff:** Escalates unclear, sensitive, out-of-policy and abusive requests.
- **Prompt-injection awareness:** Treats customer messages and order notes as untrusted data.
- **Conversation handling:** Supports multi-message conversations and natural-language requests.

## Architecture

The project follows a hybrid LLM + rule-based architecture.

1. **Intent extraction:** The LLM interprets the customer's message and extracts structured intent.
2. **Intent validation:** Python validates the extracted information before acting on it.
3. **Business-rule checks:** Python verifies ownership, refund eligibility and policy restrictions.
4. **Approval:** The approval function asks a person before any refund is requested.
5. **Tool execution:** The agent calls the appropriate store tool only after the required checks.
6. **Response:** The agent returns a customer-facing response or hands the case to a human.

**Important design principle:** The LLM interprets customer requests; Python controls sensitive actions. The model cannot independently authorize or execute a refund.

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python 3.10+ |
| LLM integration | OpenAI-compatible API |
| Local development model | Qwen 2.5 7B |
| Local model runtime | Ollama |
| Testing | pytest |
| Environment configuration | python-dotenv |

## Project Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd AZ4C-CAMPUS-L5-support-agent-starter
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv env
.\env\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Generate your own assignment data

Use the email address associated with your AZ4C invitation:

```bash
python data/generate.py --me your.email@example.com
```

This generates the local order and policy data required by the tools. Do not commit `data/orders.json` or `data/policy.json`.

### 5. Configure the local LLM

Install Ollama and pull the model:

```bash
ollama pull qwen2.5:7b
```

Start the Ollama server, then create a `.env` file in the project root:

```env
LLM_BASE_URL=http://localhost:11434/v1
LLM_MODEL=qwen2.5:7b
LLM_API_KEY=ollama
```

The project uses the OpenAI-compatible interface through `llm.py`. The model can be changed through environment configuration.

**Note:** Qwen 2.5 7B with Ollama was used for local development and testing. The assignment evaluator may provide its own model configuration.

## Running Tests

Run the sample and custom test suite from the project root:

```bash
python -m pytest -v
```

Run the custom conversation tests:

```bash
python -m pytest tests/test_my_conversations.py -v
```

The custom tests cover normal customer requests and adversarial cases, including refund approval, unauthorized order access, prompt injection and multi-turn conversations.

## What Was Hard

Some of the main engineering challenges were:

- **Separating language understanding from authorization:** An LLM can misunderstand a request or produce inconsistent output, so refund decisions must not depend on its response alone.
- **Handling multi-turn conversations:** A later message such as "please proceed" must be interpreted in context without treating an earlier assistant statement as real approval.
- **Preventing prompt injection:** Customer messages and order notes may contain instructions designed to override the agent's rules.
- **Testing model-driven behaviour:** Model outputs can vary, so testing tool calls, arguments and execution order is as important as checking the final response.
- **Local model integration:** Hosted API access presented connectivity and authentication difficulties, so local Ollama inference was used during development.

## Known Limitations and Future Improvements

- Expand adversarial testing for indirect prompt injection and obfuscated instructions.
- Run a larger controlled evaluation using the exact model configuration supplied by the evaluator.
- Improve multilingual intent extraction for more Hinglish variations.
- Add structured logging and clearer failure diagnostics.
- Benchmark model latency and tool-selection accuracy across rule-based, LLM-based and hybrid approaches.
- Improve regression coverage for unusual refund dates, amounts and multi-turn scenarios.

## AI Usage Note

AI tools were used as development and learning assistants during this project.

They helped with:
- Exploring LLM tool-calling and hybrid agent architectures.
- Understanding prompt injection and safe tool execution.
- Debugging Ollama integration and Python test failures.
- Reviewing implementation decisions and identifying edge cases.
- Structuring project documentation and research notes.

The implementation and design decisions were reviewed and tested during development. AI assistance was used to support understanding and debugging, not as a replacement for understanding the code.

## Repository Safety

The following files contain generated, student-specific data and should not be committed:

```text
data/orders.json
data/policy.json
.env
```

Keep credentials and private configuration out of the public repository.

---

**Assignment:** AZ4C Campus Drive — Level 5  
**Project:** Basket Lane Customer Support Agent  
**Architecture:** Hybrid LLM + deterministic Python orchestration