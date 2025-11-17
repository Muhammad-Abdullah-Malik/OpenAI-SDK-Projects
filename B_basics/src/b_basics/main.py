from agents import (
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    set_default_openai_client,
    Agent,
    ModelSettings,
    Runner,
    function_tool,
    enable_verbose_stdout_logging
)
from dotenv import load_dotenv
import os
load_dotenv()
external_client=AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

@function_tool
def add(a:int,b:int)->int:
    """THis is a tool to add 2 number"""
    return a+b
@function_tool
def multiply(a:int,b:int)->int:
    """THis is a tool to multiply 2 number"""
    return a*b
set_default_openai_client(external_client)
enable_verbose_stdout_logging()
model=OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)
agent=Agent(
    name="Assistant",
    instructions="You area  helpful Assistant.",
    model=model,
    model_settings=ModelSettings(temperature=0.5),
    tools=[add,multiply]
)

def main():
    response=Runner.run_sync(
        starting_agent=agent,
        input="What is the output result of this equation 2 + 3 * 10"
    )
    print(response.final_output)
