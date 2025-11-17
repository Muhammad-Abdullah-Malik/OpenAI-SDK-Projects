from config import Config,chat_model
from agents import Agent,Runner
from agents.extensions.memory import SQLAlchemySession
import asyncio
async def agent():
    session = SQLAlchemySession.from_url(
        "user-123",
        url=Config.database_url,
        create_tables=True
    )
    agent=Agent(
        "Helpful Assistant",
        model=chat_model,
        instructions="You are a helpful assistant."
    )
    response=await Runner.run(
        starting_agent=agent,
        session=session,
        input="What is my name"
    )
    print(response.final_output)

def main():
    asyncio.run(agent())