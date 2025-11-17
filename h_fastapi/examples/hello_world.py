"""
Simple hello-world example to verify OpenAI Agents SDK setup.
Run this script to test your configuration and SDK installation.

Usage:
    python examples/hello_world.py

Make sure you have set OPENAI_API_KEY in your .env file first.
"""
import os
from pathlib import Path
from dotenv import load_dotenv
from agents import Agent, Runner

# Load environment variables from .env file in the project root
env_path = Path(__file__).parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

def main():
    # Verify OPENAI_API_KEY is set
    if not os.getenv('OPENAI_API_KEY'):
        print("Error: OPENAI_API_KEY not found in environment variables.")
        print("Please set it in your .env file first.")
        return

    print("Initializing OpenAI Agent...")
    
    # Create a simple agent with basic instructions
    agent = Agent(
        name="TestAgent",
        instructions="You are a helpful assistant that provides concise responses."
    )
    
    try:
        # Run a simple test query
        result = Runner.run_sync(
            agent, 
            "Write a haiku about Python programming."
        )
        
        print("\nAgent Response:")
        print("---------------")
        print(result.final_output)
        print("\nSuccess! OpenAI Agents SDK is working correctly.")
        
    except Exception as e:
        print(f"\nError occurred while running the agent:")
        print(f"{type(e).__name__}: {str(e)}")
        print("\nPlease verify your API key and internet connection.")
        return

if __name__ == "__main__":
    main()