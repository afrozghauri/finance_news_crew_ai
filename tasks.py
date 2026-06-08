from crewai import Task


def build_tasks(research_agent, analysis_agent, writer_agent, reviewer_agent, topic: str):

    research_task = Task(
        description=(
            f"Search for the latest financial news and stock data about: **{topic}**.\n"
            "Use the Financial News Search tool to gather at least 3–5 recent news articles.\n"
            "Use the Stock Price Fetcher tool to get current price data if a ticker is relevant.\n"
            "Compile all findings into a structured raw research summary with source references."
        ),
        expected_output=(
            "A structured research summary containing:\n"
            "- Recent news headlines with dates and sources\n"
            "- Key facts and figures mentioned in the articles\n"
            "- Current stock price data (if applicable)\n"
            "- Any notable events or developments"
        ),
        agent=research_agent,
    )

    analysis_task = Task(
        description=(
            "Using the research summary from the previous task, perform a detailed analysis:\n"
            "1. Run the Financial Sentiment Analyzer tool on the combined news text.\n"
            "2. Identify the top 3 risks and top 3 opportunities.\n"
            "3. Assess the likely short-term (1–4 week) market impact.\n"
            "4. Provide a structured analytical report with all findings."
        ),
        expected_output=(
            "A structured analysis report containing:\n"
            "- Sentiment label (Bullish/Bearish/Neutral) with confidence score\n"
            "- Top 3 risks with brief explanations\n"
            "- Top 3 opportunities with brief explanations\n"
            "- Short-term market impact assessment\n"
            "- Key signals and data points supporting the analysis"
        ),
        agent=analysis_agent,
        context=[research_task],
    )

    writing_task = Task(
        description=(
            "Using the research summary and analytical report, write a professional financial report.\n"
            "The report must include the following sections:\n"
            "1. Executive Summary (2–3 sentences)\n"
            "2. Market Overview & Recent News\n"
            "3. Sentiment Analysis\n"
            "4. Risks & Opportunities\n"
            "5. Short-Term Outlook\n"
            "6. Conclusion & Recommendations\n\n"
            "Write in clear, professional language suitable for investors."
        ),
        expected_output=(
            "A complete, professionally written financial report in Markdown format "
            "with all 6 sections clearly labeled and populated with data-backed content. "
            "Minimum 400 words."
        ),
        agent=writer_agent,
        context=[research_task, analysis_task],
    )

    review_task = Task(
        description=(
            "Review the financial report produced by the Writer Agent.\n"
            "Check for:\n"
            "- All 6 required sections are present and populated\n"
            "- Overall tone is professional\n"
            "- Sentiment analysis results are mentioned\n"
            "- Report is at least 400 words\n\n"
            "Be constructive but lenient — this is a news-based report, not a full financial audit. "
            "Financial performance data may not always be publicly available.\n\n"
            "Output the complete final report in Markdown regardless of minor issues. "
            "Prepend with ✅ APPROVED if satisfactory, or ⚠️ MINOR REVISIONS NOTED followed by "
            "a brief note and then the full report anyway."
        ),
        expected_output=(
            "Either:\n"
            "✅ APPROVED — [full final report in Markdown]\n"
            "OR\n"
            "❌ REVISION REQUIRED — [specific list of issues to fix]"
        ),
        agent=reviewer_agent,
        context=[writing_task],
    )

    return [research_task, analysis_task, writing_task, review_task]