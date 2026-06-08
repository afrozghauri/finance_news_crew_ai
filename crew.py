import os
from crewai import Crew, Process
from dotenv import load_dotenv
from agents import build_agents
from tasks import build_tasks
from monitoring.langfuse_config import start_trace, log_span, end_trace
from fallback.fallback_handler import with_fallback, validate_output

load_dotenv()


def run_crew(topic: str) -> str:
    """
    Run the finance news analysis crew for the given topic.
    Includes Langfuse tracing and fallback LLM switching.
    """
    print(f"\n🚀 Starting Finance News Crew for topic: {topic}\n")

    # ── Start Langfuse trace ───────────────────────────────────────────────────
    trace = start_trace(
        name="finance-news-crew-run",
        input_data={"topic": topic},
    )

    def run_with_primary():
        agents = build_agents(use_fallback_llm=False)
        return _execute_crew(agents, topic, trace, using_fallback=False)

    def run_with_fallback():
        print("🔄 Switching to fallback LLM (Groq / LLaMA3)...")
        agents = build_agents(use_fallback_llm=True)
        return _execute_crew(agents, topic, trace, using_fallback=True)

    result, used_fallback = with_fallback(
        primary_fn=run_with_primary,
        fallback_fn=run_with_fallback,
        retries=2,
        delay=2.0,
    )

    # ── Validate output quality ────────────────────────────────────────────────
    if not validate_output(result, min_length=100):
        result = (
            "⚠️ The generated report did not meet quality standards. "
            "Please re-run with a more specific topic or check your API keys."
        )

    # ── End Langfuse trace ─────────────────────────────────────────────────────
    end_trace(trace, output_data={
        "result": result[:500],  # truncate for trace display
        "used_fallback_llm": used_fallback,
    })

    # ── Save output ────────────────────────────────────────────────────────────
    os.makedirs("outputs", exist_ok=True)
    output_path = "outputs/latest_report.md"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"# Finance News Report: {topic}\n\n")
        f.write(result)
    print(f"\n✅ Report saved to {output_path}")

    return result


def _execute_crew(agents, topic: str, trace, using_fallback: bool) -> str:
    research_agent, analysis_agent, writer_agent, reviewer_agent = agents
    tasks = build_tasks(research_agent, analysis_agent, writer_agent, reviewer_agent, topic)

    crew = Crew(
        agents=[research_agent, analysis_agent, writer_agent, reviewer_agent],
        tasks=tasks,
        process=Process.sequential,
        verbose=True,
    )

    # Log crew start span
    log_span(
        trace,
        name="crew-kickoff",
        input_data={"topic": topic, "using_fallback_llm": using_fallback},
        output_data={"status": "started"},
    )

    result = crew.kickoff()

    # Log crew completion span
    log_span(
        trace,
        name="crew-completed",
        input_data={"topic": topic},
        output_data={"result_preview": str(result)[:300]},
    )

    return str(result)