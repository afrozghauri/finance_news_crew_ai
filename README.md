# 📈 Finance & News Analysis Assistant

A multi-agent AI application built with **CrewAI** that researches, analyzes,
writes, and reviews financial news reports — with fallback LLM switching and
full observability via **Langfuse**.

---

## 🚀 Features

- ✅ 4 specialized CrewAI agents (Research, Analysis, Writer, Reviewer)
- ✅ 4 tasks in a sequential workflow
- ✅ 3 tools: Web Search (Serper), Stock Price (Alpha Vantage API), Custom Sentiment Analyzer
- ✅ Fallback: automatic switch from OpenAI → Groq/LLaMA3 on failure
- ✅ Output validation (min length check, empty response guard)
- ✅ Full observability with Langfuse (traces, spans, inputs/outputs)
- ✅ Streamlit UI with download button

---

## 🗂 Project Structure
finance-news-crew/
├── app.py                  # Streamlit UI entry point
├── crew.py                 # Crew orchestration + fallback + Langfuse tracing
├── agents.py               # Agent definitions with tools and LLMs
├── tasks.py                # Task definitions with context chaining
├── tools/
│   ├── search_tool.py      # Serper web search tool
│   ├── custom_tool.py      # Custom sentiment analysis tool (required)
│   └── api_tool.py         # Alpha Vantage stock price tool
├── fallback/
│   └── fallback_handler.py # Retry logic, fallback execution, output validation
├── monitoring/
│   └── langfuse_config.py  # Langfuse trace/span helpers
├── data/
│   └── sample_input.txt    # Sample topics for testing
├── outputs/                # Generated reports saved here
├── requirements.txt
├── .env.example
└── README.md

---

## ⚙️ Setup Instructions

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/finance-news-crew.git
cd finance-news-crew
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
cp .env.example .env
# Edit .env and fill in your API keys
```

### 5. Required API Keys
| Key | Where to get it |
|-----|----------------|
| `OPENAI_API_KEY` | https://platform.openai.com |
| `GROQ_API_KEY` | https://console.groq.com |
| `SERPER_API_KEY` | https://serper.dev |
| `ALPHA_VANTAGE_API_KEY` | https://www.alphavantage.co/support/#api-key |
| `LANGFUSE_SECRET_KEY` | https://cloud.langfuse.com |
| `LANGFUSE_PUBLIC_KEY` | https://cloud.langfuse.com |

### 6. Run the app
```bash
streamlit run app.py
```

Or run via CLI (no UI):
```bash
python -c "from crew import run_crew; print(run_crew('Apple Inc.'))"
```

---

## 🤖 Agent Roles

| Agent | Role | Tools Used |
|-------|------|-----------|
| Research Agent | Gathers news & stock data | Search Tool, Stock Price Tool |
| Analysis Agent | Sentiment & risk analysis | Custom Sentiment Tool |
| Writer Agent | Generates professional report | None (uses context) |
| Reviewer Agent | QA check & approval | None (uses context) |

---

## 🔁 Fallback Logic

1. Primary LLM: `gpt-4o-mini` (OpenAI)
2. On failure → retried up to 2 times with a 2-second delay
3. If still failing → switches to `llama3-8b-8192` (Groq) automatically
4. Tool failures → graceful fallback values (no crash)
5. Output validation → warns if report is too short or empty

**To test fallback manually:** set an invalid `OPENAI_API_KEY` in `.env` and run the app. It will automatically switch to Groq.

---

## 📊 Langfuse Observability

Each run creates:
- A **trace** named `finance-news-crew-run`
- **Spans** for crew kickoff and completion
- Inputs and output previews logged per span

View traces at: https://cloud.langfuse.com

---

## 🔌 MCP Awareness

**What is MCP (Model Context Protocol)?**
MCP is a standard protocol that allows AI agents to connect to external tools and data sources in a consistent, discoverable way — similar to how USB standardizes device connections.

**How this project would benefit from MCP:**

1. **Search Tool** — Instead of a hardcoded Serper API call, an MCP server could expose a `web_search` capability that any agent can discover and use without custom integration code.
2. **Stock Price Tool** — An MCP server wrapping Alpha Vantage (or Bloomberg) would let agents dynamically query financial data without per-tool API key management.
3. **Sentiment Tool** — The custom sentiment analyzer could be exposed as an MCP tool server, making it reusable across different CrewAI projects without copy-pasting code.
4. **Scalability** — With MCP, adding a new data source (e.g., SEC filings, earnings call transcripts) would only require registering a new MCP server — no changes to agent code needed.
5. **Standardization** — All tools would share a common schema for inputs/outputs, making the system easier to maintain, test, and extend.

In summary, MCP would turn this project's ad-hoc tool integrations into a plug-and-play tool ecosystem where agents discover and use tools dynamically.

---

## 📝 Example Output
Finance News Report: Apple Inc. AAPL
Executive Summary
Apple reported record-breaking Q2 revenues driven by strong iPhone 15 sales and
services growth. Market sentiment is broadly Bullish with a confidence of 0.73.
Market Overview & Recent News
...
Sentiment Analysis
Sentiment: Bullish | Confidence: 0.73
...

---

## 🏫 Assessment Compliance

| Requirement | Status |
|-------------|--------|
| ≥ 3 agents | ✅ 4 agents |
| ≥ 3 tasks | ✅ 4 tasks |
| ≥ 3 tools | ✅ 3 tools |
| 1 custom tool | ✅ SentimentAnalysisTool |
| Fallback logic | ✅ LLM + tool fallback |
| Langfuse observability | ✅ traces + spans |
| MCP discussion | ✅ in README |
| Sequential workflow | ✅ |
| GitHub-ready structure | ✅ |