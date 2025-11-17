"""
Environment and configuration settings
"""
import os
from functools import lru_cache
from typing import Optional
from pathlib import Path

from dotenv import load_dotenv
from pydantic import BaseSettings, Field

# Load .env file
dotenv_path = Path(__file__).parent.parent.parent / '.env'
load_dotenv(dotenv_path=dotenv_path)

class Settings(BaseSettings):
    """
    Application settings loaded from environment variables
    """
    # OpenAI settings
    OPENAI_API_KEY: str = Field(default=..., env='OPENAI_API_KEY')
    OPENAI_CHAT_MODEL: str = Field(default='gpt-4-turbo-preview', env='OPENAI_CHAT_MODEL')
    
    # Database settings
    DATABASE_URL: str = Field(default=..., env='DATABASE_URL')

@lru_cache()
def get_settings() -> Settings:
    """
    Create cached instance of settings
    
    Returns:
        Settings: Application settings instance
    """
    return Settings()