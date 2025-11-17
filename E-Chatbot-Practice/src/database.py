from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from config import Config

config = Config()
engine = create_async_engine(config.database_url, echo=False, pool_pre_ping=True)
AsyncSessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False)

async def get_async_session():
    async with AsyncSessionLocal() as session:
        yield session
