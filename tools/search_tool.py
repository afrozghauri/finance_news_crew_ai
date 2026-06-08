import os
import requests
from dotenv import load_dotenv
from crewai.tools import BaseTool

load_dotenv()


class SerperSearchTool(BaseTool):
    name: str = "Financial News Search"
    description: str = (
        "Searches the web for the latest financial news and market updates "
        "using Serper API. Input should be a search query string."
    )

    def _run(self, query: str) -> str:
        api_key = os.getenv("SERPER_API_KEY")
        if not api_key:
            raise ValueError("SERPER_API_KEY not set in environment.")

        headers = {
            "X-API-KEY": api_key,
            "Content-Type": "application/json",
        }
        payload = {"q": query, "num": 5}

        response = requests.post(
            "https://google.serper.dev/news",
            headers=headers,
            json=payload,
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()

        results = []
        for item in data.get("news", []):
            results.append(
                f"**{item.get('title')}**\n"
                f"Source: {item.get('source')} | Date: {item.get('date')}\n"
                f"Snippet: {item.get('snippet')}\n"
                f"Link: {item.get('link')}\n"
            )

        return "\n---\n".join(results) if results else "No news articles found."


def get_search_tool():
    return SerperSearchTool()