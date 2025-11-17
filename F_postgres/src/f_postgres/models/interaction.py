"""
Database models for storing OpenAI interactions
"""
from datetime import datetime
from typing import Dict, List, Optional

from sqlalchemy import JSON, Boolean, Column, DateTime, Float, Integer, String, Text, func

from f_postgres.models.base import BaseModel

class Interaction(BaseModel):
    """
    Model for storing OpenAI API interactions
    """
    __tablename__ = 'interactions'
    
    # Request data
    model = Column(String(100), nullable=False, index=True)
    messages = Column(JSON, nullable=False)
    temperature = Column(Float, nullable=False, default=1.0)
    max_tokens = Column(Integer, nullable=True)
    stream = Column(Boolean, nullable=False, default=False)
    
    # Response data
    completion_tokens = Column(Integer, nullable=True)
    prompt_tokens = Column(Integer, nullable=True)
    total_tokens = Column(Integer, nullable=True)
    finish_reason = Column(String(50), nullable=True)
    response_text = Column(Text, nullable=True)
    
    # Error handling
    error_type = Column(String(100), nullable=True)
    error_message = Column(Text, nullable=True)
    
    # Request metadata  
    request_id = Column(String(100), nullable=False, unique=True, index=True)
    request_timestamp = Column(DateTime(timezone=True), nullable=False, index=True)
    response_timestamp = Column(DateTime(timezone=True), nullable=True)
    
    class Config:
        """Pydantic config"""
        orm_mode = True
        orm_mode = True