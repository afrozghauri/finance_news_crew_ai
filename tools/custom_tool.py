from typing import ClassVar, List
from crewai.tools import BaseTool


class SentimentAnalysisTool(BaseTool):
    """
    Custom-built tool: Performs rule-based sentiment analysis on financial text.
    This is the required custom tool for the assignment.
    """

    name: str = "Financial Sentiment Analyzer"
    description: str = (
        "Analyzes the sentiment of financial text and returns a sentiment label "
        "(Bullish / Bearish / Neutral) along with a confidence score and key signals. "
        "Input should be a block of financial news text."
    )

    BULLISH_KEYWORDS: ClassVar[List[str]] = [
        "surge", "rally", "gain", "profit", "beat", "record", "growth",
        "outperform", "upgrade", "buy", "strong", "positive", "rise", "boom",
        "revenue", "exceed", "bullish", "all-time high", "increase",
    ]

    BEARISH_KEYWORDS: ClassVar[List[str]] = [
        "crash", "drop", "loss", "miss", "decline", "downgrade", "sell",
        "weak", "negative", "fall", "recession", "bearish", "cut", "risk",
        "concern", "layoff", "bankruptcy", "lawsuit", "plunge", "slump",
    ]

    def _run(self, text: str) -> str:
        text_lower = text.lower()

        bullish_hits = [w for w in self.BULLISH_KEYWORDS if w in text_lower]
        bearish_hits = [w for w in self.BEARISH_KEYWORDS if w in text_lower]

        bull_score = len(bullish_hits)
        bear_score = len(bearish_hits)
        total = bull_score + bear_score

        if total == 0:
            sentiment = "Neutral"
            confidence = 0.5
        elif bull_score > bear_score:
            sentiment = "Bullish"
            confidence = round(bull_score / total, 2)
        elif bear_score > bull_score:
            sentiment = "Bearish"
            confidence = round(bear_score / total, 2)
        else:
            sentiment = "Neutral"
            confidence = 0.5

        return (
            f"Sentiment: {sentiment}\n"
            f"Confidence: {confidence}\n"
            f"Bullish signals: {bullish_hits}\n"
            f"Bearish signals: {bearish_hits}\n"
        )