"""
Tracing configuration and utilities that integrate with OpenAI Agents SDK tracing.
"""
from contextlib import contextmanager
from typing import Any, Generator, Optional
import agents.tracing as agent_tracing
from agents.tracing.traces import Trace
from agents.tracing.processors import ConsoleSpanExporter, TracingProcessor

from h_fastapi.core.config import settings
from h_fastapi.core.logging import logger

class FastAPISpanProcessor(TracingProcessor):
    """Custom span processor that integrates with our logging system."""

    def on_trace_start(self, trace: Any) -> None:
        """Called when a trace starts."""
        pass

    def on_trace_end(self, trace: Any) -> None:
        """Called when a trace ends."""
        pass

    def on_span_start(self, span: Any) -> None:
        """Log when a span starts."""
        logger.info(
            "agent.span.start",
            span_id=span.id,
            span_name=span.name,
            trace_id=span.trace_id,
        )

    def on_span_end(self, span: Any) -> None:
        """Log when a span ends."""
        logger.info(
            "agent.span.end",
            span_id=span.id,
            span_name=span.name,
            trace_id=span.trace_id,
            duration=span.duration,
        )

    def force_flush(self, timeout: Optional[float] = None) -> bool:
        """Force flush any buffered data."""
        return True

    def shutdown(self) -> None:
        """Shutdown the processor."""
        pass

def setup_tracing() -> None:
    """Configure tracing for the application."""
    if not settings.ENABLE_AGENT_TRACING:
        return

    # Add our custom processor
    agent_tracing.add_trace_processor(FastAPISpanProcessor())

    # Add console processor in debug mode
    if settings.DEBUG:
        agent_tracing.add_trace_processor(ConsoleSpanExporter())

@contextmanager
def trace_operation(
    name: str,
    attributes: Optional[dict] = None,
) -> Generator[Trace, None, None]:
    """Context manager for tracing operations.
    
    Args:
        name: Name of the operation to trace
        attributes: Optional attributes to add to the span
    
    Example:
        with trace_operation("process_request", {"user_id": "123"}):
            # Do something
    """
    trace = agent_tracing.trace(name)
    if attributes:
        trace.set_attributes(attributes)
    try:
        yield trace
    finally:
        trace.end()

# Initialize tracing on module import
setup_tracing()