import asyncio
from agents.extensions.memory import SQLAlchemySession
from sqlalchemy.ext.asyncio import create_async_engine
from config import Config

async def init_db():
    engine = create_async_engine(Config().database_url)
    memory = SQLAlchemySession(engine=engine, session_id="init")  # ✅ added session_id
    await memory.create_memory_table()
    await engine.dispose()

asyncio.run(init_db())
