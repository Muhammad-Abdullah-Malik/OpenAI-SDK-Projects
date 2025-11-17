"""
Base model with common fields for all models
"""
from datetime import datetime
from typing import Optional

from sqlalchemy import Column, DateTime, Integer, func

from config.database import Base

def initialize_models():
    """
    Import all model modules to register them with SQLAlchemy metadata.
    This must be called before creating tables.
    """
    from src.f_postgres.models import interaction  # noqa: F401

class BaseModel(Base):
    """
    Base model with common fields
    """
    __abstract__ = True
    
    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
    deleted_at = Column(
        DateTime(timezone=True),
        nullable=True,
        default=None
    )