"""
SQLAlchemy models for OpenAI Agent SDK sessions, runs and tools.
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, JSON
from sqlalchemy.orm import relationship

from h_fastapi.core.database import Base
from h_fastapi.models.base import BaseMixin, TimestampMixin


class AgentSession(Base, BaseMixin, TimestampMixin):
    """Represents an Agent session / thread."""

    assistant_id = Column(String(255), nullable=False)
    thread_id = Column(String(255), nullable=False, unique=True)
    status = Column(String(50), default="active", nullable=False)
    session_metadata = Column(JSON, default={})

    runs = relationship("AgentRun", back_populates="session", cascade="all, delete-orphan")


class AgentRun(Base, BaseMixin, TimestampMixin):
    """Represents a single run/execution within an Agent session."""

    session_id = Column(Integer, ForeignKey("agentsession.id"), nullable=False)
    run_id = Column(String(255), nullable=False, unique=True)
    status = Column(String(50), nullable=False, default="pending")
    input_content = Column(Text)
    output_content = Column(Text)
    started_at = Column(DateTime)
    completed_at = Column(DateTime)
    run_metadata = Column(JSON, default={})

    session = relationship("AgentSession", back_populates="runs")


class ToolRecord(Base, BaseMixin, TimestampMixin):
    """Stores registered tool metadata for audit/debugging."""

    name = Column(String(255), nullable=False, unique=True)
    description = Column(Text)
    parameters = Column(JSON, default={})
