"""
Core application settings and configuration.
"""
from typing import Optional
from functools import lru_cache
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Application settings managed by pydantic."""
    
    # FastAPI settings
    APP_NAME: str = "h_fastapi"
    DEBUG: bool = True
    API_PREFIX: str = "/api/v1"
    
    # OpenAI settings
    OPENAI_API_KEY: str
    DEFAULT_MODEL: str = "gpt-4-1106-preview"
    DEFAULT_AGENT_INSTRUCTIONS: str = "You are a helpful assistant that provides accurate and concise responses."
    MAX_TOKENS: int = 4096
    TEMPERATURE: float = 0.7
    
    # Database settings
    DATABASE_URL: str = "sqlite:///./app.db"
    
    # Agent settings
    ENABLE_AGENT_TRACING: bool = True
    SESSION_STORAGE: str = "sqlalchemy"  # Options: sqlalchemy, sqlite, encrypted
    SESSION_ENCRYPTION_KEY: Optional[str] = None
    
    # Monitoring
    ENABLE_METRICS: bool = True
    LOG_LEVEL: str = "INFO"
    
    class Config:
        """Pydantic config."""
        env_file = ".env"
        case_sensitive = True

@lru_cache
def get_settings() -> Settings:
    """Create cached settings instance."""
    return Settings()

settings = get_settings()