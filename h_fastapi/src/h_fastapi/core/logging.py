"""
Logging configuration and utilities.
"""
import sys
from typing import Any, Dict, Optional
import structlog
from structlog.types import Processor

from h_fastapi.core.config import settings

# Configure structlog processors
processors: list[Processor] = [
    structlog.processors.dict_tracebacks,
    structlog.processors.TimeStamper(fmt="iso"),
    structlog.processors.StackInfoRenderer(),
    structlog.processors.format_exc_info,
]

# Add pretty printing for development
if settings.DEBUG:
    processors.extend([
        structlog.dev.ConsoleRenderer()
    ])
else:
    processors.extend([
        structlog.processors.JSONRenderer()
    ])

def setup_logging() -> None:
    """Configure structured logging."""
    structlog.configure(
        processors=processors,
        context_class=dict,
        logger_factory=structlog.PrintLoggerFactory(),
        wrapper_class=structlog.make_filtering_bound_logger(settings.LOG_LEVEL),
        cache_logger_on_first_use=True,
    )

def get_logger(name: Optional[str] = None) -> structlog.BoundLogger:
    """Get a structured logger instance."""
    return structlog.get_logger(name)

# Initialize logging on module import
setup_logging()

# Create a default logger instance
logger = get_logger(__name__)