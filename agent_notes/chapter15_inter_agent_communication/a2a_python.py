# Inter-Agent Communication (A2A) - Python Example
# Minimal implementation of A2A protocol concepts

import json
from typing import Dict, Any
from datetime import datetime

# Example 1: Agent Card Definition
def create_agent_card() -> Dict[str, Any]:
    """Create a simple Agent Card."""
    return {
        "name": "WeatherBot",
        "description": "Provides weather forecasts and data",
        "url": "http://localhost:8000/a2a",
        "version": "1.0.0",
        "capabilities": {
            "streaming": False,
            "pushNotifications": False
        },
        "authentication": {
            "schemes": ["apiKey"]
        },
        "defaultInputModes": ["text"],
        "defaultOutputModes": ["text"],
        "skills": [
            {
                "id": "get_current_weather",
                "name": "Get Current Weather",
                "description": "Retrieve real-time weather for location",
                "examples": [
                    "What's the weather in Paris?",
                    "Current conditions in Tokyo"
                ],
                "tags": ["weather", "current"]
            },
            {
                "id": "get_forecast",
                "name": "Get Forecast",
                "description": "Get 5-day weather predictions",
                "examples": [
                    "5-day forecast for New York",
                    "Will it rain this weekend?"
                ],
                "tags": ["weather", "forecast"]
            }
        ]
    }

print("Example 1: Agent Card")
agent_card = create_agent_card()
print(json.dumps(agent_card, indent=2))

# Example 2: Task Request/Response
class A2ATask:
    """Represents an A2A task."""
    def __init__(self, task_id: str, message: str):
        self.id = task_id
        self.message = message
        self.state = "submitted"
        self.result = None
    
    def process(self):
        """Simulate task processing."""
        self.state = "working"
        # Simulated processing
        self.result = f"Processed: {self.message}"
        self.state = "completed"
        return self.result

def create_task_request(task_id: str, message: str) -> Dict:
    """Create JSON-RPC task request."""
    return {
        "jsonrpc": "2.0",
        "id": "1",
        "method": "sendTask",
        "params": {
            "id": task_id,
            "sessionId": "session-001",
            "message": {
                "role": "user",
                "parts": [
                    {
                        "type": "text",
                        "text": message
                    }
                ]
            },
            "acceptedOutputModes": ["text/plain"]
        }
    }

def create_task_response(task_id: str, result: str) -> Dict:
    """Create JSON-RPC task response."""
    return {
        "jsonrpc": "2.0",
        "id": "1",
        "result": {
            "taskId": task_id,
            "state": "completed",
            "artifacts": [
                {
                    "parts": [
                        {
                            "type": "text",
                            "text": result
                        }
                    ]
                }
            ]
        }
    }

print("\n" + "="*50)
print("Example 2: Task Request/Response")

request = create_task_request("task-001", "What's the weather in Paris?")
print("\nRequest:")
print(json.dumps(request, indent=2))

task = A2ATask("task-001", "What's the weather in Paris?")
result = task.process()

response = create_task_response(task.id, result)
print("\nResponse:")
print(json.dumps(response, indent=2))

# Example 3: Simple A2A Server (Conceptual)
class SimpleA2AServer:
    """Minimal A2A server implementation."""
    def __init__(self, agent_card: Dict):
        self.agent_card = agent_card
        self.tasks = {}
    
    def get_agent_card(self) -> Dict:
        """Return agent card for discovery."""
        return self.agent_card
    
    def send_task(self, task_request: Dict) -> Dict:
        """Process synchronous task."""
        params = task_request["params"]
        task_id = params["id"]
        message = params["message"]["parts"][0]["text"]
        
        # Create and process task
        task = A2ATask(task_id, message)
        result = task.process()
        
        # Store task
        self.tasks[task_id] = task
        
        # Return response
        return create_task_response(task_id, result)
    
    def get_task_status(self, task_id: str) -> Dict:
        """Get task status (for polling)."""
        task = self.tasks.get(task_id)
        if not task:
            return {"error": "Task not found"}
        
        return {
            "taskId": task_id,
            "state": task.state,
            "result": task.result if task.state == "completed" else None
        }

print("\n" + "="*50)
print("Example 3: Simple A2A Server")

server = SimpleA2AServer(agent_card)
print(f"Server initialized with agent: {server.agent_card['name']}")

# Process task
request = create_task_request("task-002", "Get forecast for London")
response = server.send_task(request)
print(f"\nTask processed: {response['result']['state']}")
print(f"Result: {response['result']['artifacts'][0]['parts'][0]['text']}")

# Example 4: Simple A2A Client
class SimpleA2AClient:
    """Minimal A2A client implementation."""
    def __init__(self):
        self.known_agents = {}
    
    def discover_agent(self, agent_card: Dict):
        """Register discovered agent."""
        self.known_agents[agent_card['name']] = agent_card
        print(f"Discovered agent: {agent_card['name']}")
        print(f"  Skills: {[s['name'] for s in agent_card['skills']]}")
    
    def send_task_to_agent(self, agent_name: str, message: str, server: SimpleA2AServer) -> str:
        """Send task to agent."""
        if agent_name not in self.known_agents:
            return "Agent not found"
        
        task_id = f"task-{datetime.now().timestamp()}"
        request = create_task_request(task_id, message)
        
        # Send to server (in real implementation, use HTTP)
        response = server.send_task(request)
        
        return response['result']['artifacts'][0]['parts'][0]['text']

print("\n" + "="*50)
print("Example 4: Simple A2A Client")

client = SimpleA2AClient()
client.discover_agent(agent_card)

result = client.send_task_to_agent("WeatherBot", "Weather in NYC?", server)
print(f"\nClient received: {result}")

# Example 5: Multi-Agent Coordination
class CoordinatorAgent:
    """Coordinates multiple agents."""
    def __init__(self):
        self.agents = {}
    
    def register_agent(self, agent_card: Dict, server: SimpleA2AServer):
        """Register agent with coordinator."""
        self.agents[agent_card['name']] = {
            'card': agent_card,
            'server': server
        }
    
    def delegate_task(self, task: str) -> str:
        """Delegate task to appropriate agent."""
        # Simple routing based on keywords
        if 'weather' in task.lower():
            agent_name = 'WeatherBot'
        else:
            return "No suitable agent found"
        
        if agent_name not in self.agents:
            return f"Agent {agent_name} not available"
        
        # Send task to agent
        agent_server = self.agents[agent_name]['server']
        task_id = f"task-coord-{datetime.now().timestamp()}"
        request = create_task_request(task_id, task)
        response = agent_server.send_task(request)
        
        return response['result']['artifacts'][0]['parts'][0]['text']

print("\n" + "="*50)
print("Example 5: Multi-Agent Coordination")

coordinator = CoordinatorAgent()
coordinator.register_agent(agent_card, server)

tasks = [
    "What's the weather in Berlin?",
    "Get forecast for Tokyo"
]

for task in tasks:
    result = coordinator.delegate_task(task)
    print(f"\nTask: {task}")
    print(f"Result: {result}")
