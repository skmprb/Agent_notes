# Exception Handling and Recovery - Google ADK Example
# Minimal implementation using sequential agents with fallback pattern

from google import genai
from google.genai import types
import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Example 1: Sequential Agent with Primary-Fallback-Recovery Pattern

# Define tools (simulated)
def precise_location_tool(address: str) -> dict:
    """Primary tool - may fail for invalid addresses."""
    # Simulated failure
    raise ValueError("Address not found in database")

def general_area_tool(city: str) -> dict:
    """Fallback tool - provides general information."""
    return {"city": city, "info": "General area information available"}

# Agent 1: Primary handler
primary_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""
    Your job is to get precise location information.
    Use the provided address to look up details.
    If the lookup fails, set state['primary_failed'] = True.
    """
)

# Agent 2: Fallback handler
fallback_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""
    Check if state['primary_failed'] is True.
    If yes, extract the city from the user's query and provide general area information.
    If no, do nothing.
    Store result in state['location_result'].
    """
)

# Agent 3: Response agent
response_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""
    Review state['location_result'].
    If available, present the information clearly.
    If not available, apologize and explain the service is temporarily unavailable.
    """
)

# Sequential agent combines all three
robust_location_agent = client.agentic.agents.create_sequential(
    name="robust_location_system",
    sub_agents=[primary_agent, fallback_agent, response_agent]
)

print("Example 1: Primary-Fallback-Recovery Pattern")
response = robust_location_agent.generate_content(
    "Get location info for 123 Invalid Street, Seattle"
)
print(response.text)

# Example 2: Agent with Retry Logic
retry_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""
    You are a resilient agent with retry capability.
    
    When a tool fails:
    1. Log the error
    2. Retry up to 3 times with slight variations
    3. If still failing, use fallback approach
    4. If no fallback, inform user gracefully
    
    Never crash or give up without informing the user.
    """
)

print("\nExample 2: Retry Logic")
response = retry_agent.generate_content(
    "Fetch data from unreliable API endpoint"
)
print(response.text)

# Example 3: Agent with Graceful Degradation
degradation_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""
    You provide weather information with graceful degradation.
    
    Priority levels:
    1. Live API data (most accurate)
    2. Cached data from last hour (slightly outdated)
    3. General climate information (least specific)
    
    If higher priority fails, automatically fall back to next level.
    Always inform user which data source was used.
    """
)

print("\nExample 3: Graceful Degradation")
response = degradation_agent.generate_content(
    "What's the weather in Tokyo?"
)
print(response.text)

# Example 4: Agent with Escalation
escalation_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""
    You handle customer support with escalation.
    
    Escalation criteria:
    - If issue cannot be resolved after 3 attempts, escalate to human
    - If issue involves sensitive data, escalate immediately
    - If issue is critical (security, payment), escalate immediately
    
    When escalating, provide:
    1. Summary of issue
    2. What was attempted
    3. Why escalation is needed
    """
)

print("\nExample 4: Escalation Logic")
response = escalation_agent.generate_content(
    "I need to update my payment information but the form keeps failing"
)
print(response.text)
