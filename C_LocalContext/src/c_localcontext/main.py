import os

from agents import(
  AsyncOpenAI,
  set_default_openai_client,
  OpenAIChatCompletionsModel,
  Agent,
  ModelSettings,
  Runner,
  function_tool,
  RunContextWrapper,
  set_tracing_disabled
)
from dataclasses import dataclass
from dotenv import load_dotenv
load_dotenv()
external_client=AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
   base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
set_tracing_disabled(True)
set_default_openai_client (external_client)
@dataclass
class User:
    name:str
    age:int
    location:str
@function_tool
def user_info(ctx:RunContextWrapper[User]):
    """This is the tool to get information about user"""
    return f"""
    Name of User:{ctx.context.name}
    Age of User:{ctx.context.age}
    Location of User: {ctx.context.location}
    """
user1=User("Abdullah",24,"Sargodha")
model=OpenAIChatCompletionsModel(
   model="gemini-2.5-flash",
   openai_client=external_client
)

agent=Agent[User](
    name="Assistant",
    instructions="You are helpful assistant",
    model=model,
    model_settings=ModelSettings(temperature=0.5),
    tools=[user_info]
)
def main():
    response=Runner.run_sync(
        starting_agent=agent,
        input="What is my name",
        context=user1
    )
    print(response.final_output)
