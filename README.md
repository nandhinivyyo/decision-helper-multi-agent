# Decision Helper AI

A Python CLI application that uses **LangGraph** and the **Groq API** to run a five-agent debate, analyze a decision from both sides, and deliver an impartial, structured recommendation.

---

## Overview

When facing a choice between two options, it is easy to overlook trade-offs or lean toward confirmation bias. **Decision Helper AI** takes a user's decision prompt and runs a structured, five-stage multi-agent debate. LangGraph manages the workflow and passes each agent's results through a shared state before the Judge delivers a final recommendation.

---

## Agents

**1. Pros Agent**
- Analyzes the user's decision prompt.
- Generates focused arguments supporting **Option A**.
- Sets up the initial case for the first choice.

**2. Cons Agent**
- Reviews the decision prompt alongside the Pros Agent's arguments.
- Builds the opposing case supporting **Option B**.
- Surfaces key drawbacks and alternative benefits.

**3. Pros Rebuttal Agent**
- Evaluates both the Pros and Cons arguments.
- Defends **Option A** with direct counterarguments against Option B.

**4. Cons Rebuttal Agent**
- Reviews the Cons arguments and the Pros Rebuttal.
- Defends **Option B** with counterarguments addressing Option A's defense.

**5. Judge Agent**
- Acts as an impartial judge comparing the full debate and rebuttals.
- Bases the evaluation on the user's stated context without assuming unprovided details.
- Delivers a structured verdict with a recommendation, key reasons, trade-off, confidence score, and relevant uncertainty.

---

## Architecture & Workflow

LangGraph represents each agent as a node. Edges define the order in which the agents execute, while shared state carries the decision and each agent's response through the workflow.

```text
User Decision Input
        |
        v
   Shared State
        |
        v
1. Pros Agent          ---> Supports Option A
        |
        v
2. Cons Agent          ---> Supports Option B
        |
        v
3. Pros Rebuttal Agent ---> Defends Option A
        |
        v
4. Cons Rebuttal Agent ---> Defends Option B
        |
        v
5. Judge Agent         ---> Final Verdict
        |
        v
       END
```

---

## Tech Stack

- **Language:** Python 3
- **Agentic Framework:** [LangGraph](https://www.langchain.com/langgraph)
- **LLM Provider:** [Groq](https://groq.com/) (`groq` Python SDK)
- **Model:** `openai/gpt-oss-120b`
- **Configuration:** `python-dotenv` for loading environment variables from `.env`

---

## Project Structure

```text
Decision_Helper/
├── main.py             # CLI, agent definitions, and LangGraph workflow
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template (GROQ_API_KEY)
├── .gitignore          # Excludes .env, virtual environments, and Python cache files
└── README.md           # Project documentation
```

---

## Getting Started

### Prerequisites

- Python 3 installed
- A valid [Groq API key](https://console.groq.com/)

### 1. Clone the Repository

```bash
git clone https://github.com/nandhinivyyo/decision-helper-multi-agent.git
cd decision-helper-multi-agent
```

### 2. Create and Activate a Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If LangGraph is not already listed in `requirements.txt`, install it with:

```bash
pip install langgraph groq python-dotenv
```

### 4. Configure Environment Variables

Copy `.env.example` to `.env` and add your Groq API key.

**Windows (PowerShell):**
```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**
```bash
cp .env.example .env
```

Update `.env`:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> **Note:** `.env` is listed in `.gitignore` so your API key is not committed to GitHub.

### 5. Run the Application

```bash
python main.py
```

---

## Usage Example

Run `python main.py` and enter a decision when prompted:

```text
======= DECISION HELPER AI =======

What decision are you struggling with?
> Should I pursue higher studies or start working?

========== PROS AGENT ==========
Deepen expertise, increasing long-term career opportunities.
Higher qualifications often lead to higher earning potential.
Academic networks provide valuable mentorship and professional connections.

========== CONS AGENT ==========
- Earn income immediately, gaining financial independence.
- Build practical experience, making you market-ready faster.
- Expand professional network through real-world collaborations.

========== PROS REBUTTAL ==========
Advanced degrees unlock senior roles faster than entry-level jobs, accelerating long-term salary growth.
Academic research builds specialized expertise that employers value more than generic early-career experience.

========== CONS REBUTTAL ==========
- Immediate earnings reduce debt, providing financial stability early.
- Real-world experience builds practical skills faster than theoretical coursework.

========== JUDGE AGENT ==========
RECOMMENDATION: Choose A (pursue higher studies).
REASONS: 1) It deepens expertise and unlocks senior roles faster. 2) It typically leads to higher long-term earning potential.
TRADE-OFF: You forgo immediate income and practical experience while studying.
CONFIDENCE: 7/10.
UNCERTAINTY: Your current financial resources and career field requirements are unknown.

========== DECISION COMPLETED ==========
```

---

## Error Handling

- **Empty input:** The application checks whether the user entered a decision before starting the workflow.
- **API failures:** Groq API errors are caught and displayed by the agent execution helper.
- **Workflow execution errors:** Exceptions raised while running the LangGraph workflow are caught and displayed by the CLI.
- **Missing API key:** Set `GROQ_API_KEY` in your `.env` file before running the application.
