# Goal Setting and Monitoring - Google ADK Example
# Minimal implementation using agent instructions and state management

from google import genai
from google.genai import types
import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Example 1: Goal-driven agent with explicit success criteria
agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""You are a code generation agent with clear goals.

GOAL: Generate Python code that is:
1. Simple and readable
2. Functionally correct
3. Handles edge cases

MONITORING: After generating code, evaluate it against all 3 goals.
If any goal is not met, refine the code.

SUCCESS CRITERIA: All 3 goals must be satisfied.

Stop when success criteria met or after 5 iterations."""
)

response = agent.generate_content("Write a function to check if a string is a palindrome")
print("Example 1 - Goal-Driven Code Generation:")
print(response.text)

# Example 2: Multi-goal agent with state tracking
agent_with_state = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""You are a research agent with specific goals.

GOAL: Find 3 key facts about the topic.

MONITORING: Track how many facts you've found.
State format: {"facts_found": N, "goal_met": boolean}

SUCCESS CRITERIA: facts_found >= 3

Report your state after each search."""
)

response = agent_with_state.generate_content("Research quantum computing applications")
print("\n" + "="*50)
print("Example 2 - State-Based Monitoring:")
print(response.text)

# Example 3: Agent with escalation logic
agent_with_escalation = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""You are a problem-solving agent with escalation.

GOAL: Solve the given problem.

MONITORING: Track your attempts and progress.

ESCALATION: If you cannot solve after 3 attempts, explain why and 
suggest what additional information or capabilities you need.

SUCCESS CRITERIA: Problem solved OR escalation triggered."""
)

response = agent_with_escalation.generate_content(
    "Calculate the exact number of atoms in the observable universe"
)
print("\n" + "="*50)
print("Example 3 - Escalation Logic:")
print(response.text)
