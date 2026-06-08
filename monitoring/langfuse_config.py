import os
from langfuse import Langfuse
from dotenv import load_dotenv

load_dotenv()

langfuse = Langfuse(
    secret_key=os.getenv("LANGFUSE_SECRET_KEY"),
    public_key=os.getenv("LANGFUSE_PUBLIC_KEY"),
    host=os.getenv("LANGFUSE_HOST", "https://us.cloud.langfuse.com"),
)


def get_langfuse():
    return langfuse


def start_trace(name: str, input_data: dict):
    """Start a new Langfuse trace for a crew run."""
    trace = langfuse.trace(
        name=name,
        input=input_data,
    )
    return trace


def log_span(trace, name: str, input_data: dict, output_data: dict, level: str = "DEFAULT"):
    """Log a span inside an existing trace."""
    try:
        span = trace.span(
            name=name,
            input=input_data,
            output=output_data,
        )
        span.end()
        return span
    except Exception as e:
        print(f"[Langfuse] Could not log span '{name}': {e}")
        return None


def end_trace(trace, output_data: dict):
    """Finalize and flush a trace."""
    try:
        trace.update(output=output_data)
        langfuse.flush()
    except Exception as e:
        print(f"[Langfuse] Could not end trace: {e}")