from agents import (
    OpenAIChatCompletionsModel,
    AsyncOpenAI,
    Agent,
    set_tracing_disabled
)
from Config import Config

def create_agent():
    config=Config()
    client=AsyncOpenAI(
        base_url=config.gemini_url,
        api_key=config.gemini_api
    )
    set_tracing_disabled(True)
    model=OpenAIChatCompletionsModel(
        model=config.gemini_model,
        openai_client=client
    )
    agent=Agent(
        "Assistant",
        instructions="You are a helpful assistant. And you are developed by Abdullah.",
        model=model
    )
    return agent
