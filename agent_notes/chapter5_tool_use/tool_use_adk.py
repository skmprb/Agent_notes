"""
Tool Use Pattern Example - Chapter 5 (Google ADK)
Demonstrates multiple pre-built tools: Google Search, Code Execution, and Vertex AI Search
"""

import os
import asyncio
import nest_asyncio
from google.adk.agents import Agent as ADKAgent, LlmAgent, VSearchAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.tools import google_search
from google.adk.code_executors import BuiltInCodeExecutor
from google.genai import types

# --- Example 1: Google Search Tool ---

APP_NAME_SEARCH = "Google_Search_agent"
USER_ID = "user1234"
SESSION_ID_SEARCH = "session_search"

# Define Agent with Google Search tool
search_agent = ADKAgent(
    name="basic_search_agent",
    model="gemini-2.0-flash-exp",
    description="Agent to answer questions using Google Search.",
    instruction="I can answer your questions by searching the internet. Just ask me anything!",
    tools=[google_search]
)

async def call_search_agent(query):
    """Helper function to call the search agent with a query."""
    session_service = InMemorySessionService()
    session = await session_service.create_session(
        app_name=APP_NAME_SEARCH, user_id=USER_ID, session_id=SESSION_ID_SEARCH
    )
    runner = Runner(agent=search_agent, app_name=APP_NAME_SEARCH, session_service=session_service)
    
    content = types.Content(role='user', parts=[types.Part(text=query)])
    events = runner.run(user_id=USER_ID, session_id=SESSION_ID_SEARCH, new_message=content)
    
    for event in events:
        if event.is_final_response():
            final_response = event.content.parts[0].text
            print("Agent Response:", final_response)

# --- Example 2: Code Execution Tool ---

APP_NAME_CODE = "calculator"
SESSION_ID_CODE = "session_code_exec"

# Define Agent with Code Execution
code_agent = LlmAgent(
    name="calculator_agent",
    model="gemini-2.0-flash",
    code_executor=BuiltInCodeExecutor(),
    instruction="""You are a calculator agent.
    When given a mathematical expression, write and execute Python code to calculate the result.
    Return only the final numerical result as plain text, without markdown or code blocks.
    """,
    description="Executes Python code to perform calculations.",
)

async def call_code_agent(query):
    """Helper function to call the code execution agent."""
    session_service = InMemorySessionService()
    session = await session_service.create_session(
        app_name=APP_NAME_CODE, user_id=USER_ID, session_id=SESSION_ID_CODE
    )
    runner = Runner(agent=code_agent, app_name=APP_NAME_CODE, session_service=session_service)
    
    content = types.Content(role='user', parts=[types.Part(text=query)])
    print(f"\n--- Running Query: {query} ---")
    
    try:
        async for event in runner.run_async(user_id=USER_ID, session_id=SESSION_ID_CODE, new_message=content):
            if event.content and event.content.parts and event.is_final_response():
                for part in event.content.parts:
                    if part.executable_code:
                        print(f"  Generated code:\n```python\n{part.executable_code.code}\n```")
                    elif part.code_execution_result:
                        print(f"  Execution Result: {part.code_execution_result.outcome}")
                        print(f"  Output: {part.code_execution_result.output}")
                    elif part.text and not part.text.isspace():
                        print(f"  Final Answer: {part.text.strip()}")
    except Exception as e:
        print(f"ERROR during agent run: {e}")

# --- Example 3: Vertex AI Search Tool ---

DATASTORE_ID = os.environ.get("DATASTORE_ID")
APP_NAME_VSEARCH = "vsearch_app"
SESSION_ID_VSEARCH = "session_vsearch"

if DATASTORE_ID:
    vsearch_agent = VSearchAgent(
        name="q2_strategy_vsearch_agent",
        description="Answers questions about Q2 strategy documents using Vertex AI Search.",
        model="gemini-2.0-flash-exp",
        datastore_id=DATASTORE_ID,
        model_parameters={"temperature": 0.0}
    )

    async def call_vsearch_agent(query: str):
        """Helper function to call the Vertex AI Search agent."""
        print(f"\nUser: {query}")
        print("Agent: ", end="", flush=True)
        
        try:
            session_service = InMemorySessionService()
            await session_service.create_session(
                app_name=APP_NAME_VSEARCH, user_id=USER_ID, session_id=SESSION_ID_VSEARCH
            )
            runner = Runner(agent=vsearch_agent, app_name=APP_NAME_VSEARCH, session_service=session_service)
            
            content = types.Content(role='user', parts=[types.Part(text=query)])
            
            async for event in runner.run_async(user_id=USER_ID, session_id=SESSION_ID_VSEARCH, new_message=content):
                if hasattr(event, 'content_part_delta') and event.content_part_delta:
                    print(event.content_part_delta.text, end="", flush=True)
                
                if event.is_final_response():
                    print()
                    if event.grounding_metadata:
                        print(f"  (Source Attributions: {len(event.grounding_metadata.grounding_attributions)} sources)")
                    print("-" * 30)
        except Exception as e:
            print(f"\nError: {e}")

# --- Main Execution ---

async def main():
    """Run examples of all three tool types."""
    print("=== Example 1: Google Search Tool ===")
    await call_search_agent("what's the latest ai news?")
    
    print("\n=== Example 2: Code Execution Tool ===")
    await call_code_agent("Calculate the value of (5 + 7) * 3")
    await call_code_agent("What is 10 factorial?")
    
    if DATASTORE_ID:
        print("\n=== Example 3: Vertex AI Search Tool ===")
        await call_vsearch_agent("Summarize the main points about the Q2 strategy document.")
    else:
        print("\n=== Example 3: Vertex AI Search Tool ===")
        print("Skipped: DATASTORE_ID environment variable not set.")

if __name__ == "__main__":
    nest_asyncio.apply()
    asyncio.run(main())
