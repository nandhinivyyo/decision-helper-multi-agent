# Decision Helper AI

A Python CLI application that uses a **multi-agent debate pipeline** powered by the Groq API to analyze tough decisions from both sides and deliver an impartial, structured recommendation.

---

## Overview

When facing a choice between two options, it is easy to overlook trade-offs or lean toward confirmation bias. **Decision Helper AI** takes a user's decision prompt and runs a structured, five-stage multi-agent debate to weigh both sides objectively before delivering a final recommendation.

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
- Bases the evaluation strictly on the user's stated context without assuming unprovided details.
- Delivers a structured verdict with a recommendation, key reasons, trade-off, confidence score, and relevant uncertainty.

---

## Architecture & Workflow

```text
User Decision Input (main.py)
        │
        ▼
1. Pros Agent          ──► Supports Option A
        │
        ▼
2. Cons Agent          ──► Supports Option B
        │
        ▼
3. Pros Rebuttal Agent ──► Defends Option A
        │
        ▼
4. Cons Rebuttal Agent ──► Defends Option B
        │
        ▼
5. Judge Agent         ──► Final Verdict
```

---

## Tech Stack

- **Language:** Python 3
- **LLM Provider:** [Groq](https://groq.com/) (`groq` Python SDK)
- **Model:** `openai/gpt-oss-120b` (`temperature=0.4`, `max_completion_tokens=1000`)
- **Configuration:** `python-dotenv` for loading environment variables from `.env`

---

## Project Structure

```text
Decision_Helper/
├── main.py             # CLI entry point that prompts the user and starts the pipeline
├── agents.py           # Multi-agent prompts and sequential debate orchestration
├── groq_client.py      # Groq API client setup and shared run_agent() helper
├── requirements.txt    # Python dependencies (groq, python-dotenv)
├── .env.example        # Environment variable template (GROQ_API_KEY)
├── .gitignore          # Excludes .env, .venv/, __pycache__/, and *.pyc
└── README.md           # Project documentation
```

---

## Getting Started

### Prerequisites

- Python 3 installed
- A valid [Groq API key](https://console.groq.com/)

### 1. Clone the Repository

```bash
git clone <your-github-repo-url>
cd Decision_Helper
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

### 4. Configure Environment Variables

Copy `.env.example` to `.env` and add your Groq API key:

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
## Real-Time Usage Examples

The following examples demonstrate how Decision Helper AI processes different decisions through its five-agent workflow.

### Example 1: Python vs Java

**User Input:**
```text
Should I use Python or Java?
```

**1. Pros Agent – Python**
```text
Python offers concise syntax, speeding up development and reducing code verbosity.
Its extensive libraries simplify tasks like data analysis, web development, and machine learning.
Python's community provides abundant resources and support for beginners and professionals alike.
```

**2. Cons Agent – Java**
```text
Java's strong static typing catches errors at compile time, enhancing code reliability.
Its mature ecosystem offers robust frameworks for enterprise, mobile, and web applications.
Java's performance and scalability make it ideal for large, high-traffic systems.
```

**3. Pros Rebuttal**
```text
Python's dynamic typing accelerates prototyping, reducing development time compared to Java's verbose compile cycle.
Vast Python libraries enable rapid implementation of AI and data tasks, outpacing Java's limited ecosystem.
```

**4. Cons Rebuttal**
```text
Python's concise syntax reduces code size, accelerating development and easing maintenance versus Java's verbosity.
Rich scientific libraries (NumPy, Pandas, TensorFlow) give Python unmatched AI and data-analysis capabilities over Java.
```

**5. Judge Agent – Final Verdict**
```text
RECOMMENDATION: Choose Python because it generally speeds development and offers richer AI/data libraries.

REASONS:
Concise syntax reduces code size and development time.
Extensive scientific and AI libraries accelerate implementation.

TRADE-OFF: You may lose some runtime performance and compile-time type safety.

CONFIDENCE: 7/10

UNCERTAINTY: The decision depends on the specific performance, scalability and platform requirements of your project.
```

### Example 2: Higher Studies vs Starting Work

**User Input:**
```text
Should I pursue higher studies or start working?
```

**1. Pros Agent – Higher Studies**
```text
Advanced degrees unlock higher earning potential and career advancement opportunities.
Specialized knowledge deepens expertise, making you more competitive in the job market.
Graduate studies expand professional networks, connecting you with mentors and industry leaders.
```

**2. Cons Agent – Starting Work**
```text
Immediate income provides financial independence and reduces student debt.
Real-world experience builds practical skills that employers value more than theoretical knowledge.
Early career start accelerates professional networking and advancement opportunities.
```

**3. Pros Rebuttal**
```text
Immediate earnings lack long-term salary growth that advanced degrees guarantee.
Early job experience can't replace specialized expertise and research opportunities only graduate programs provide.
```

**4. Cons Rebuttal**
```text
Advanced degrees unlock higher earning potential and leadership roles unattainable without specialized credentials.
Graduate research cultivates critical thinking and innovation, giving a competitive edge over purely experiential learning.
```

**5. Judge Agent – Final Verdict**
```text
RECOMMENDATION: Choose A.

REASONS:
Higher studies provide credentials that unlock higher-earning roles.
Starting work yields immediate income and practical experience.

TRADE-OFF: You trade early earnings for potential long-term salary growth.

CONFIDENCE: 6/10

UNCERTAINTY: Your financial situation and field-specific degree value are unknown.
```

### Observations

- Both examples demonstrate all five agents working in sequence.
- Each agent contributes a different perspective.
- The Judge Agent considers arguments from both sides.
- The final output includes a recommendation, reasons, trade-off, confidence score, and uncertainty.

## Error Handling

- **Empty input:** If no decision text is entered, `main.py` exits gracefully with a validation prompt.
- **Missing API key:** `groq_client.py` raises a `ValueError` on startup if `GROQ_API_KEY` is missing from `.env`.
- **API failures:** `run_agent()` catches Groq API exceptions, prints the error, and halts downstream stages cleanly if a prior stage returns `None`.
