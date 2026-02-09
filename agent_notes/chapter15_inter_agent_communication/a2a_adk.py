# Inter-Agent Communication (A2A) - Google ADK Example
# Minimal implementation showing ADK agent as A2A server

from google import genai
import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Example 1: Creating ADK Agent for A2A
print("Example 1: ADK Agent for A2A")

# Define agent with clear capabilities
weather_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    name="weather_agent",
    instruction="""
    You are a weather information agent.
    
    Capabilities:
    - Provide current weather for any location
    - Give 5-day forecasts
    - Answer weather-related questions
    
    When asked about weather:
    1. Identify the location
    2. Provide relevant weather information
    3. Be concise and accurate
    """
)

print(f"Created agent: {weather_agent.name}")

# Example 2: Agent Card Definition (Conceptual)
print("\n" + "="*50)
print("Example 2: Agent Card for ADK Agent")

agent_card_definition = {
    "name": "WeatherAgent",
    "description": "ADK-based weather information agent",
    "url": "http://localhost:8000/a2a",
    "version": "1.0.0",
    "capabilities": {
        "streaming": True,  # ADK supports streaming
        "pushNotifications": False
    },
    "authentication": {
        "schemes": ["apiKey"]
    },
    "defaultInputModes": ["text"],
    "defaultOutputModes": ["text"],
    "skills": [
        {
            "id": "get_weather",
            "name": "Get Weather Information",
            "description": "Provides current weather and forecasts",
            "examples": [
                "What's the weather in Paris?",
                "5-day forecast for Tokyo"
            ],
            "tags": ["weather", "forecast"]
        }
    ]
}

print("Agent Card:")
import json
print(json.dumps(agent_card_definition, indent=2))

# Example 3: Processing A2A Task with ADK Agent
print("\n" + "="*50)
print("Example 3: Processing A2A Task")

def process_a2a_task(agent, message: str) -> str:
    """Process A2A task using ADK agent."""
    response = agent.generate_content(message)
    return response.text

# Simulate A2A task
task_message = "What's the weather like in London today?"
result = process_a2a_task(weather_agent, task_message)

print(f"Task: {task_message}")
print(f"Result: {result}")

# Example 4: Multi-Agent A2A System with ADK
print("\n" + "="*50)
print("Example 4: Multi-Agent System")

# Create multiple specialized agents
research_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    name="research_agent",
    instruction="You are a research agent. Provide factual information on topics."
)

analysis_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    name="analysis_agent",
    instruction="You are an analysis agent. Analyze data and provide insights."
)

# Coordinator agent
coordinator_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    name="coordinator",
    instruction="""
    You are a coordinator agent managing multiple specialized agents.
    
    Available agents:
    - research_agent: Provides factual information
    - analysis_agent: Analyzes data and provides insights
    - weather_agent: Provides weather information
    
    When given a task:
    1. Determine which agent(s) should handle it
    2. Delegate appropriately
    3. Synthesize results if multiple agents involved
    """
)

# Simulate coordination
user_query = "I need weather info for Paris and analysis of travel conditions"
coordination_result = coordinator_agent.generate_content(user_query)

print(f"User Query: {user_query}")
print(f"Coordinator Response: {coordination_result.text}")

# Example 5: A2A Server Setup Pattern (Conceptual)
print("\n" + "="*50)
print("Example 5: A2A Server Setup Pattern")

print("""
Conceptual A2A Server Setup with ADK:

1. Create ADK Agent:
   agent = create_adk_agent(...)

2. Define Agent Card:
   agent_card = AgentCard(
       name='MyAgent',
       skills=[...],
       url='http://localhost:8000/'
   )

3. Create Agent Executor:
   executor = ADKAgentExecutor(agent, agent_card)

4. Setup A2A Application:
   a2a_app = A2AStarletteApplication(
       agent_card=agent_card,
       http_handler=DefaultRequestHandler(executor)
   )

5. Run Server:
   uvicorn.run(app, host='0.0.0.0', port=8000)

This exposes the ADK agent via A2A protocol at:
- Agent Card: http://localhost:8000/.well-known/agent.json
- Task Endpoint: http://localhost:8000/tasks/send
""")

# Example 6: Client Discovering and Using ADK A2A Agent
print("\n" + "="*50)
print("Example 6: Client Usage Pattern")

print("""
Client discovering and using ADK A2A agent:

1. Discover Agent:
   import requests
   agent_card = requests.get(
       'http://localhost:8000/.well-known/agent.json'
   ).json()

2. Send Task:
   response = requests.post(
       f"{agent_card['url']}/tasks/send",
       json={
           "jsonrpc": "2.0",
           "method": "sendTask",
           "params": {
               "id": "task-123",
               "message": {
                   "role": "user",
                   "parts": [{"type": "text", "text": "Hello"}]
               }
           }
       }
   )

3. Get Result:
   result = response.json()['result']
   print(result['artifacts'][0]['parts'][0]['text'])
""")

# Example 7: Streaming with ADK A2A
print("\n" + "="*50)
print("Example 7: Streaming Support")

print("""
ADK agents support streaming, which maps to A2A streaming:

1. Client subscribes:
   POST /tasks/sendSubscribe
   
2. Server streams updates via SSE:
   data: {"state": "working", "progress": 0.2}
   data: {"state": "working", "progress": 0.5}
   data: {"state": "completed", "artifacts": [...]}

3. ADK streaming naturally maps to A2A streaming:
   for chunk in agent.generate_content_stream(message):
       # Send SSE update with chunk
       send_sse_update(chunk)
""")

print("\nNote: Full A2A server implementation requires:")
print("- FastAPI/Starlette web framework")
print("- A2A protocol library")
print("- Agent executor wrapper")
print("- See: https://github.com/google-a2a/a2a-samples")
