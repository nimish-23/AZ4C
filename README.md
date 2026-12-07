# Basket Lane — AI-Powered Customer Support Agent

A Python-based AI customer support agent developed for the **AZ4C Campus Drive — Level 5 Assignment**.

Basket Lane uses a hybrid LLM + deterministic Python architecture to handle customer support requests such as order tracking, refund queries, and human handoffs.

The project also includes a separate terminal-based chatbot interface that makes the support agent accessible through a conversational experience.

## Features

- **Order tracking:** Identifies tracking requests and retrieves delivery information.
- **Refund processing:** Checks refund eligibility before requesting human approval.
- **Human approval:** Requires explicit approval for the exact order and refund amount before processing.
- **Policy enforcement:** Validates order ownership, delivery status, refund window, and amount limits.
- **Human handoff:** Escalates requests that require human intervention.
- **Prompt-injection awareness:** Treats customer messages and order notes as untrusted data.
- **Conversation handling:** Supports multi-message conversations and natural-language requests.
- **Interactive chatbot:** Provides a separate terminal-based interface for interacting with the support agent.
- **LLM response rewriting:** Uses Ollama to make agent responses more natural while retaining the original agent decision and using retrieved tool information.

## Architecture

The project follows a hybrid LLM + rule-based architecture.

![Basket Lane System Architecture](architecture.png)

### Core support agent

1. **Intent extraction:** The LLM interprets the customer's message and extracts structured intent.
2. **Intent validation:** Python validates the extracted information before acting on it.
3. **Business-rule checks:** Python verifies ownership, refund eligibility, and policy restrictions.
4. **Approval:** The approval function requests human authorization before a refund.
5. **Tool execution:** The agent invokes the appropriate store tool after the required checks.
6. **Response generation:** The agent returns a customer-facing response or initiates a human handoff.

**Important design principle:** The LLM interprets customer requests; Python controls sensitive actions. The model cannot independently authorize or execute a refund.

### Chatbot interface

The additional `app.py` module provides a separate conversational interface.

Its workflow is:

1. Accepts a customer email and initializes the corresponding customer session.
2. Collects customer messages through a terminal-based chat loop.
3. Passes the conversation to the existing support agent.
4. Captures the tool calls and results generated during the current turn.
5. Uses Ollama through an OpenAI-compatible API to rewrite the original response into more natural language.
6. Displays the final response to the customer.

The chatbot does not replace the core agent or independently authorize refunds. The original agent remains responsible for business decisions and tool execution.

The response rewriter is a presentation layer, not a security boundary. Its output should not be treated as proof that an action was authorized or completed.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.10+ |
| LLM integration | OpenAI-compatible API |
| Local LLM | Qwen 2.5 7B |
| Model runtime | Ollama |
| Backend orchestration | Python |
| Testing | pytest |
| Environment configuration | python-dotenv |
| Chatbot interface | Python terminal application |

## Project Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd AZ4C-CAMPUS-L5-support-agent-starter
```

Replace the repository URL with your actual GitHub repository URL.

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

### 4. Generate your assignment data

Use the email address associated with your AZ4C invitation:

```bash
python data/generate.py --me your.email@example.com
```

This generates the local order and policy data required by the tools.

Do not commit the generated files:

```text
data/orders.json
data/policy.json
```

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

The project uses an OpenAI-compatible interface to communicate with the local model.

The model configuration can be changed through environment variables.

**Note:** Qwen 2.5 7B with Ollama was used for local development and testing. The assignment evaluator may provide its own model configuration.

## Running the Application

### Run the original support agent

Follow the execution instructions provided in the assignment starter project.

### Run the additional chatbot interface

From the project root:

```bash
python app.py
```

The chatbot initializes a customer-specific session and accepts messages through the terminal.

The interface uses the existing support agent and tools. Ollama is used to rewrite the agent's response before displaying it.

**Requirements:** The generated customer data must exist, and the Ollama server must be running with the configured model.

## Running Tests

Run the test suite from the project root:

```bash
python -m pytest -v
```

Run the custom conversation tests:

```bash
python -m pytest tests/test_my_conversations.py -v
```

The tests cover customer requests and adversarial scenarios, including:

- Intent extraction and validation.
- Refund eligibility and processing.
- Human approval requirements.
- Unauthorized order access.
- Prompt injection.
- Tool execution and multi-turn conversations.

Model-driven behaviour can vary depending on the model and its configuration. Test results should therefore be evaluated using tool calls, arguments, execution order, and final responses rather than response wording alone.

## What Was Hard

Some of the main engineering challenges were:

- **Separating language understanding from authorization:** An LLM can misunderstand a request or produce inconsistent output, so refund decisions must not depend on its response alone.
- **Handling multi-turn conversations:** A message such as "please proceed" must be interpreted in context without treating an earlier assistant statement as actual approval.
- **Preventing prompt injection:** Customer messages and order notes may contain instructions designed to override the agent's rules.
- **Testing model-driven behaviour:** Model outputs can vary, making it important to test tool calls, arguments, and execution order.
- **Local model integration:** Hosted API connectivity and authentication difficulties led to using local Ollama inference during development.
- **Response consistency:** The chatbot required an additional response-rewriting layer to make tool-driven responses more conversational without transferring business decisions to the LLM.

## Known Limitations and Future Improvements

- Improve intent classification for ambiguous and varied customer questions.
- Reduce unnecessary tool calls and human handoffs.
- Expand adversarial testing for indirect prompt injection and obfuscated instructions.
- Improve multilingual intent extraction, including Hinglish variations.
- Add deterministic validation of rewritten responses to prevent unsupported claims.
- Improve currency and structured-data formatting in customer-facing responses.
- Run a larger controlled evaluation using the exact model configuration supplied by the evaluator.
- Add structured logging and clearer failure diagnostics.
- Benchmark model latency and tool-selection accuracy across rule-based, LLM-based, and hybrid approaches.

## AI Usage Note

AI tools were used as development and learning assistants during this project.

They helped with:

- Exploring LLM tool-calling and hybrid agent architectures.
- Understanding prompt injection and safe tool execution.
- Debugging Ollama integration and Python test failures.
- Reviewing implementation decisions and identifying edge cases.
- Structuring project documentation and research notes.

Implementation decisions and behaviour were reviewed during development. AI assistance supported understanding, debugging, and documentation.

## Repository Safety

The following files contain generated, student-specific data or private configuration and must not be committed:

```text
.env
data/orders.json
data/policy.json
```

The repository's `.gitignore` excludes these files.

Never publish API keys, credentials, or private customer data.

---

**Assignment:** AZ4C Campus Drive — Level 5  
**Project:** Basket Lane Customer Support Agent  
**Architecture:** Hybrid LLM + Deterministic Python Orchestration  
**Additional Interface:** Terminal-Based Chatbot with Ollama Response Rewriting