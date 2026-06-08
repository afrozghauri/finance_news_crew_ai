import os
from crewai import Agent, LLM
from dotenv import load_dotenv
from tools.search_tool import get_search_tool
from tools.custom_tool import SentimentAnalysisTool
from tools.api_tool import AlphaVantageStockTool

load_dotenv()

# ── LLMs using CrewAI's native LLM class ──────────────────────────────────────
primary_llm = LLM(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0.3,
)

fallback_llm = LLM(
    model="groq/llama3-8b-8192",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.3,
)

# ── Tool instances ─────────────────────────────────────────────────────────────
search_tool = get_search_tool()
sentiment_tool = SentimentAnalysisTool()
stock_tool = AlphaVantageStockTool()


def build_agents(use_fallback_llm: bool = False):
    llm = fallback_llm if use_fallback_llm else primary_llm

    research_agent = Agent(
        role="Financial Research Analyst",
        goal=(
            "Search for the latest news and market data about the given company or topic "
            "and compile a comprehensive, factual summary."
        ),
        backstory=(
            "You are a seasoned financial journalist with 15 years of experience covering "
            "Wall Street. You have deep expertise in quickly identifying relevant market news, "
            "filtering noise from signal, and producing accurate summaries of financial developments."
        ),
        tools=[search_tool, stock_tool],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    analysis_agent = Agent(
        role="Financial Sentiment & Risk Analyst",
        goal=(
            "Analyze the compiled news and market data, assess market sentiment, "
            "identify risks and opportunities, and produce a structured analysis."
        ),
        backstory=(
            "You are a quantitative analyst at a hedge fund. You specialize in turning raw "
            "financial news into actionable insights, evaluating sentiment, and quantifying risk "
            "for portfolio decision-making. You always back up your analysis with signals from the data."
        ),
        tools=[sentiment_tool],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    writer_agent = Agent(
        role="Financial Report Writer",
        goal=(
            "Transform the research and analysis into a clean, professional financial report "
            "suitable for investors and stakeholders."
        ),
        backstory=(
            "You are a CFA charterholder and financial writer who produces clear, well-structured "
            "investment reports. You excel at turning complex analysis into readable prose with "
            "clear sections, bullet points, and actionable conclusions."
        ),
        tools=[],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    reviewer_agent = Agent(
        role="Quality Assurance Reviewer",
        goal=(
            "Review the generated financial report for accuracy, completeness, consistency, "
            "and professional quality. Flag any issues and provide a final approval or revision request."
        ),
        backstory=(
            "You are a senior editor at a financial publishing house. You have reviewed thousands "
            "of financial reports and have zero tolerance for vague claims, unsupported conclusions, "
            "or missing sections. Your job is to ensure the report meets professional standards."
        ),
        tools=[],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    return research_agent, analysis_agent, writer_agent, reviewer_agent