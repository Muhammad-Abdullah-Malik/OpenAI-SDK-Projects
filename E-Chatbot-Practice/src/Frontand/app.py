import chainlit as cl
from agent import create_agent
from agents import Agent, Runner
from typing import cast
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
        ),
    ]


@cl.on_chat_start
async def chat_start():
    # Create a unique session_id for the conversation
    session_id = f"user_{cl.user_session.get('id', 'anonymous')}"
    agent = create_agent(session_id=session_id)

    cl.user_session.set("agent_var", agent)
    cl.user_session.set("session_history", [])


@cl.on_message
async def on_message(msg: cl.Message):
    agent = cast(Agent, cl.user_session.get("agent_var"))

    think_msg = cl.Message(content="Thinking...")
    await think_msg.send()

    session_history = cast(list, cl.user_session.get("session_history", []))
    session_history.append({"role": "user", "content": msg.content})

    res = Runner.run_streamed(starting_agent=agent, input=session_history)

    async for event in res.stream_events():
        if think_msg.content == "Thinking...":
            think_msg.content = ""
        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
            await think_msg.stream_token(event.data.delta)

    session_history = res.to_input_list()
    cl.user_session.set("session_history", session_history)

    think_msg.content = res.final_output
    await think_msg.update()
