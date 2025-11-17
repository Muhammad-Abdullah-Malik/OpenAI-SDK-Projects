from agents import (
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    set_default_openai_client,
    Agent,
    Runner,
    set_tracing_disabled
)
from openai.types.responses import ResponseTextDeltaEvent
import asyncio
from dotenv import load_dotenv
from rich import print
import os
load_dotenv()

external_client: AsyncOpenAI = AsyncOpenAI(
    api_key=os.getenv('GEMINI_API_KEY'),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
set_tracing_disabled(disabled=True)

set_default_openai_client(external_client)
model=OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)
agent=Agent(
    name="Assistant",
    instructions="You are a helpful Assistant.",
    model=model
    )

async def main_fun():
    response=Runner.run_streamed(starting_agent=agent,input="Write a note of 500 words")
    async for event in response.stream_events():
        if event.type=="raw_response_event" and isinstance(event.data,ResponseTextDeltaEvent):
            print(event.data.delta,end="")

def main():
    asyncio.run(main_fun())