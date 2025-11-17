"""
OpenAI Agents SDK examples demonstrating key features:
1. Basic agent creation and conversation
2. Session management
3. Tool usage
4. Tracing

Usage:
    python examples/sdk_examples.py

Make sure you have set OPENAI_API_KEY in your .env file first.
"""
import os
from pathlib import Path
from typing import Any
from dotenv import load_dotenv
from agents import Agent, Runner, Tool
from agents.tracing import trace

# Load environment variables from .env file in the project root
env_path = Path(__file__).parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

def calculate_fibonacci(n: int) -> int:
    """Calculate the nth Fibonacci number."""
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b

def demonstrate_basic_agent():
    """Demonstrate basic agent creation and conversation."""
    print("\n1. Basic Agent Creation and Conversation")
    print("----------------------------------------")
    
    agent = Agent(
        name="MathAssistant",
        instructions="You are a helpful assistant that specializes in mathematics."
    )
    
    result = Runner.run_sync(
        agent, 
        "What is the sum of the first 5 prime numbers?"
    )
    
    print("Question: What is the sum of the first 5 prime numbers?")
    print(f"Answer: {result.final_output}\n")

def demonstrate_tool_usage():
    """Demonstrate using a function as a tool."""
    print("\n2. Tool Usage")
    print("-------------")
    
    # Create a tool from our Fibonacci function
    fib_tool = Tool.from_function(
        calculate_fibonacci,
        name="calculate_fibonacci",
        description="Calculate the nth Fibonacci number (n starts from 0)."
    )
    
    # Create an agent with the tool
    agent = Agent(
        name="MathAssistant",
        instructions="You are a helpful assistant that can calculate Fibonacci numbers.",
        tools=[fib_tool]
    )
    
    result = Runner.run_sync(
        agent,
        "Calculate the 10th Fibonacci number and explain the result."
    )
    
    print("Question: Calculate the 10th Fibonacci number and explain the result.")
    print(f"Answer: {result.final_output}\n")

def demonstrate_tracing():
    """Demonstrate tracing functionality."""
    print("\n3. Tracing")
    print("----------")
    
    with trace("example_trace") as trace_ctx:
        agent = Agent(
            name="TracedAgent",
            instructions="You are a helpful assistant."
        )
        
        result = Runner.run_sync(
            agent,
            "Write a haiku about Python programming."
        )
        
        trace_ctx.set_attributes({
            "response_length": len(result.final_output),
            "completion_tokens": result.usage.completion_tokens if result.usage else 0
        })
    
    print("Traced agent response:")
    print(result.final_output)
    print("\nCheck the logs for trace information.\n")

def main():
    """Run all examples."""
    if not os.getenv('OPENAI_API_KEY'):
        print("Error: OPENAI_API_KEY not found in environment variables.")
        print("Please set it in your .env file first.")
        return
    
    try:
        demonstrate_basic_agent()
        demonstrate_tool_usage()
        demonstrate_tracing()
        
        print("\nAll examples completed successfully!")
        
    except Exception as e:
        print(f"\nError occurred while running examples:")
        print(f"{type(e).__name__}: {str(e)}")
        print("\nPlease verify your API key and internet connection.")

if __name__ == "__main__":
    main()