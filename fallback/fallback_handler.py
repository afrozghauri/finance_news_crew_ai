import os
import time
from dotenv import load_dotenv

load_dotenv()


def with_fallback(primary_fn, fallback_fn, retries: int = 2, delay: float = 1.5):
    """
    Try primary_fn; on failure, retry up to `retries` times,
    then call fallback_fn. Returns (result, used_fallback: bool).
    """
    last_error = None
    for attempt in range(retries):
        try:
            result = primary_fn()
            return result, False
        except Exception as e:
            last_error = e
            print(f"[FallbackHandler] Attempt {attempt + 1} failed: {e}. Retrying in {delay}s...")
            time.sleep(delay)

    print(f"[FallbackHandler] All retries exhausted. Switching to fallback. Last error: {last_error}")
    try:
        result = fallback_fn()
        return result, True
    except Exception as e:
        print(f"[FallbackHandler] Fallback also failed: {e}")
        return "⚠️ Both primary and fallback sources failed. Please try again later.", True


def validate_output(output: str, min_length: int = 50) -> bool:
    """Check that the agent output meets minimum quality standards."""
    if not output or not output.strip():
        return False
    if len(output.strip()) < min_length:
        return False
    return True


def safe_tool_call(tool_fn, fallback_value: str = "No data available at this time."):
    """Wrap a tool call with a safe fallback value on exception."""
    try:
        return tool_fn()
    except Exception as e:
        print(f"[FallbackHandler] Tool call failed: {e}. Using fallback value.")
        return fallback_value