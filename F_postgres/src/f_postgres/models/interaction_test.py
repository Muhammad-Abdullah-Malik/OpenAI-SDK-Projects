"""
Tests for OpenAI interaction models
"""
import sys
from pathlib import Path

# Add src directory to Python path
src_dir = str(Path(__file__).parent.parent.parent.parent)
if src_dir not in sys.path:
    sys.path.append(src_dir)

from datetime import datetime, timezone
import uuid

import pytest
import pytest_asyncio
from sqlalchemy import select, text
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from src.f_postgres.models.interaction import Interaction
from src.f_postgres.models import base as models_base  # This imports the models
from src.config.database import Base
from src.config.settings import Settings

# Initialize settings
settings = Settings()

# Test database URL - use settings object database URL for testing
TEST_DATABASE_URL = settings.DATABASE_URL

@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    import asyncio
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@pytest_asyncio.fixture(scope="function")
async def db_session():
    """Create database session and tables."""
    
    # Create async engine
    engine = create_async_engine(TEST_DATABASE_URL, echo=True)
    
# Import all models to register with metadata
from src.config.database import Base
from src.f_postgres.models.interaction import Interaction    try:
        # Create test session
        async_session = sessionmaker(
            bind=engine,
            class_=AsyncSession,
            expire_on_commit=False
        )
        
        # Create all tables
        async with engine.begin() as conn:
            # Drop existing tables
            await conn.run_sync(Base.metadata.drop_all)
            
            # Log table creation
            tables = Base.metadata.tables
            print(f"Tables to create: {list(tables.keys())}")
            
            # Create tables
            await conn.run_sync(Base.metadata.create_all)
            
            # Verify tables exist
            result = await conn.execute(
                text("SELECT tablename FROM pg_catalog.pg_tables WHERE schemaname = 'public';")
            )
            rows = await result.fetchall()
            tables_in_db = [r[0] for r in rows]
            print(f"Tables in database: {tables_in_db}")
        
        # Create session for test
        session = async_session()
        
        try:
            yield session
        finally:
            # Clean up session
            await session.close()
            
    finally:
        # Clean up engine
        await engine.dispose()

@pytest.mark.asyncio
async def test_create_interaction(db_session: AsyncSession):
    """Test creating an interaction record"""
    # Arrange
    request_id = str(uuid.uuid4())
    now = datetime.now(timezone.utc)
    
    interaction = Interaction(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant"},
            {"role": "user", "content": "Hello!"}
        ],
        temperature=0.7,
        max_tokens=150,
        stream=False,
        completion_tokens=10,
        prompt_tokens=20,
        total_tokens=30,
        finish_reason="stop",
        response_text="Hello! How can I help you today?",
        request_id=request_id,
        request_timestamp=now,
        response_timestamp=now
    )
    
    try:
        # Act
        db_session.add(interaction)
        await db_session.commit()
        await db_session.refresh(interaction)
        
        # Assert
        result = await db_session.execute(
            select(Interaction).where(Interaction.request_id == request_id)
        )
        saved_interaction = result.scalar_one()
        
        assert saved_interaction.model == "gpt-3.5-turbo"
        assert len(saved_interaction.messages) == 2
        assert saved_interaction.temperature == 0.7
        assert saved_interaction.max_tokens == 150
        assert saved_interaction.stream is False
        assert saved_interaction.completion_tokens == 10
        assert saved_interaction.prompt_tokens == 20
        assert saved_interaction.total_tokens == 30
        assert saved_interaction.finish_reason == "stop"
        assert saved_interaction.response_text == "Hello! How can I help you today?"
        assert saved_interaction.request_id == request_id
        assert saved_interaction.request_timestamp == now
        assert saved_interaction.response_timestamp == now
    except Exception:
        await db_session.rollback()
        raise

@pytest.mark.asyncio
async def test_create_interaction_with_error(db_session: AsyncSession):
    """Test creating an interaction record with error"""
    # Arrange
    request_id = str(uuid.uuid4())
    now = datetime.now(timezone.utc)
    
    # Test an error case with only required fields for error
    interaction = Interaction(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": "Hello!"}
        ],
        temperature=1.0,
        stream=False,
        error_type="rate_limit_exceeded",
        error_message="You have exceeded your current quota",
        request_id=request_id,
        request_timestamp=now
    )
    
    try:
        # Act
        db_session.add(interaction)
        await db_session.commit()
        await db_session.refresh(interaction)
        
        # Assert
        result = await db_session.execute(
            select(Interaction).where(Interaction.request_id == request_id)
        )
        saved_interaction = result.scalar_one()
        
        # Required fields should be set
        assert saved_interaction.model == "gpt-3.5-turbo"
        assert len(saved_interaction.messages) == 1
        assert saved_interaction.messages[0]["role"] == "user"
        assert saved_interaction.messages[0]["content"] == "Hello!"
        assert saved_interaction.temperature == 1.0
        assert saved_interaction.stream is False
        
        # Optional fields should be None
        assert saved_interaction.max_tokens is None
        assert saved_interaction.completion_tokens is None
        assert saved_interaction.prompt_tokens is None
        assert saved_interaction.total_tokens is None
        assert saved_interaction.finish_reason is None
        assert saved_interaction.response_text is None
        assert saved_interaction.response_timestamp is None
        
        # Error fields should be set
        assert saved_interaction.error_type == "rate_limit_exceeded"
        assert saved_interaction.error_message == "You have exceeded your current quota"
        
        # Metadata fields should be correct
        assert saved_interaction.request_id == request_id
        assert saved_interaction.request_timestamp == now
    except Exception:
        await db_session.rollback()
        raise
        assert saved_interaction.error_type == "rate_limit_exceeded"
        assert saved_interaction.error_message == "You have exceeded your current quota"
        assert saved_interaction.request_id == request_id
        assert saved_interaction.request_timestamp == now
        
        # Fields that should be None in error case
        assert saved_interaction.response_timestamp is None
        assert saved_interaction.max_tokens is None 
        assert saved_interaction.completion_tokens is None
        assert saved_interaction.prompt_tokens is None
        assert saved_interaction.total_tokens is None
        assert saved_interaction.finish_reason is None
        assert saved_interaction.response_text is None
        assert saved_interaction.deleted_at is None
    except Exception:
        await db_session.rollback()
        raise
    finally:
        await db_session.close()