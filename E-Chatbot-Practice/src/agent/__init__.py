from agents import (
    AsyncOpenAI,
    set_tracing_disabled,
    OpenAIChatCompletionsModel,
    Agent,
)
from config import Config
from agents.extensions.memory import SQLAlchemySession
from sqlalchemy.ext.asyncio import create_async_engine


def create_agent(session_id: str = "chainlit_default"):
    """
    Create the agent with Gemini model and persistent SQLAlchemy memory.
    Works with Chainlit and Neon PostgreSQL (async).
    """
    config = Config()

    # Create async PostgreSQL engine
    engine = create_async_engine(config.database_url, echo=False, pool_pre_ping=True)

    # Persistent memory
    memory = SQLAlchemySession(engine=engine, session_id=session_id)

    # Gemini client
    client = AsyncOpenAI(
        api_key=config.gemini_api,
        base_url=config.gemini_url,
    )

    set_tracing_disabled(True)

    # Model
    model = OpenAIChatCompletionsModel(
        model=config.gemini_model,
        openai_client=client,
    )

    # ✅ Create agent without memory
    agent = Agent(
        name="Assistant",
        instructions="You are a helpful assistant.",
        model=model,
    )

    # ✅ Attach memory separately
    agent.memory = memory

    return agent
