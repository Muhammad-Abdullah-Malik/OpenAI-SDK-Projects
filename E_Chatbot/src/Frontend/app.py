import chainlit as cl
from agent import create_agent
from typing import cast
from agents import Agent,Runner
from rich import print
from openai.types.responses import ResponseTextDeltaEvent

@cl.set_starters
async def set_starters():
    return [
        cl.Starter(
            label="Morning routine ideation",
            message="Can you help me create a personalized morning routine that would help increase my productivity throughout the day? Start by asking me about my current habits and what activities energize me in the morning.",
            icon="/public/logo.png",
        ),

        cl.Starter(
            label="Explain superconductors",
            message="Explain superconductors like I'm five years old.",
            icon="/public/logo.png",
        ),
        cl.Starter(
            label="Python script for daily email reports",
            message="Write a script to automate sending daily email reports in Python, and walk me through how I would set it up.",
            icon="/public/logo.png",
            command="code",
        ),
        cl.Starter(
            label="Text inviting friend to wedding",
            message="Write a text asking a friend to be my plus-one at a wedding next month. I want to keep it super short and casual, and offer an out.",
           icon="/public/logo.png",
        )
    ]
# ...


@cl.on_chat_start
async def chat_start():
    agent=create_agent()
    cl.user_session.set("agent",agent)
    cl.user_session.set("chat_history",[])
@cl.on_message
async def on_message(msg:cl.Message):
    message=cl.Message(content="Thinking...")
    await message.send()
    agent=cast(Agent,cl.user_session.get("agent"))

    chat_history=cast(list,cl.user_session.get("chat_history",[]))
    chat_history.append({
        "role":"user",
        "content":msg.content
    })

    
    # res=Runner.run_sync(
    #     starting_agent=agent,
    #     input=chat_history
    # )
    res=Runner.run_streamed(
        starting_agent=agent,
        input=chat_history
    )
    async for event in res.stream_events():
        if event.type=="raw_response_event" and isinstance(event.data,ResponseTextDeltaEvent):
            if message.content=="Thinking...":
                message.content=""
                await message.update()
            await message.stream_token(event.data.delta)
    message.content=res.final_output
    # cl.user_session.set("chat_history",res.to_input_list())
    # message.content=res.final_output
    await message.update()




    # message=cl.Message(content=res.final_output)
    # await message.send()
    # print(res.final_output)
    # print(chat_history)
    # message=cl.Message(content=res.final_output)
    # await message.send()