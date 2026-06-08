import os
import requests
from dotenv import load_dotenv
from crewai.tools import BaseTool
from fallback.fallback_handler import safe_tool_call

load_dotenv()


class AlphaVantageStockTool(BaseTool):
    name: str = "Stock Price Fetcher"
    description: str = (
        "Fetches the latest stock quote for a given ticker symbol using Alpha Vantage API. "
        "Input should be a stock ticker symbol (e.g. AAPL, TSLA, MSFT)."
    )

    def _run(self, ticker: str) -> str:
        def primary():
            api_key = os.getenv("ALPHA_VANTAGE_API_KEY")
            if not api_key:
                raise ValueError("ALPHA_VANTAGE_API_KEY not set.")
            url = (
                f"https://www.alphavantage.co/query"
                f"?function=GLOBAL_QUOTE&symbol={ticker}&apikey={api_key}"
            )
            resp = requests.get(url, timeout=10)
            resp.raise_for_status()
            data = resp.json().get("Global Quote", {})
            if not data:
                raise ValueError("Empty response from Alpha Vantage.")
            return (
                f"Ticker: {data.get('01. symbol')}\n"
                f"Price: ${data.get('05. price')}\n"
                f"Change: {data.get('09. change')} ({data.get('10. change percent')})\n"
                f"Volume: {data.get('06. volume')}\n"
                f"Latest Trading Day: {data.get('07. latest trading day')}\n"
            )

        def fallback():
            return (
                f"⚠️ Live data unavailable for {ticker}. "
                f"Using cached placeholder: Price ~$150.00 | Change: N/A"
            )

        return safe_tool_call(primary, fallback_value=fallback())


def get_stock_data():
    return AlphaVantageStockTool()