import os
from dotenv import load_dotenv
from agents import AsyncOpenAI,OpenAIChatCompletionsModel


# Load environment variables from .env file
load_dotenv()


class Config:
    openai_api_key = os.getenv("OPENAI_API_KEY", "")
    database_url = os.getenv("DATABASE_URL", "")
    openai_chat_model = os.getenv("OPENAI_CHAT_MODEL", "gpt-4o-mini")

openai_client = AsyncOpenAI(api_key=Config.openai_api_key)
chat_model = OpenAIChatCompletionsModel(
    Config.openai_chat_model,
    openai_client
)