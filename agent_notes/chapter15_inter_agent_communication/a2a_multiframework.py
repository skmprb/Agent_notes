# Inter-Agent Communication (A2A) - Multi-Framework Example
# Conceptual patterns for integrating LangChain and CrewAI with A2A

import json

# Example 1: LangChain Agent as A2A Server (Conceptual)
print("Example 1: LangChain Agent A2A Integration Pattern")

langchain_a2a_pattern = """
# Wrapping LangChain Agent for A2A

from langchain.agents import AgentExecutor, create_react_agent
from langchain_openai import ChatOpenAI
from langchain.tools import Tool

# 1. Create LangChain Agent
llm = ChatOpenAI(model="gpt-4")
tools = [Tool(name="search", func=search_func, description="Search tool")]
agent = create_react_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools)

# 2. Wrap for A2A
class LangChainA2AWrapper:
    def __init__(self, agent_executor: AgentExecutor):
        self.agent = agent_executor
        self.agent_card = {
            "name": "LangChainAgent",
            "description": "LangChain-based agent",
            "url": "http://localhost:8001/a2a",
            "skills": [
                {
                    "id": "search_and_answer",
                    "name": "Search and Answer",
                    "description": "Search web and answer questions"
                }
            ]
        }
    
    async def process_task(self, message: str) -> str:
        result = await self.agent.ainvoke({"input": message})
        return result["output"]
    
    def get_agent_card(self):
        return self.agent_card

# 3. Expose via A2A endpoint
# (Use FastAPI/Starlette to create HTTP endpoints)
"""

print(langchain_a2a_pattern)

# Example 2: CrewAI as A2A Server (Conceptual)
print("\n" + "="*50)
print("Example 2: CrewAI A2A Integration Pattern")

crewai_a2a_pattern = """
# Wrapping CrewAI Crew for A2A

from crewai import Agent, Task, Crew

# 1. Create CrewAI Crew
researcher = Agent(
    role="Researcher",
    goal="Research topics thoroughly",
    backstory="Expert researcher"
)

writer = Agent(
    role="Writer",
    goal="Write clear content",
    backstory="Professional writer"
)

crew = Crew(agents=[researcher, writer], tasks=[...])

# 2. Wrap for A2A
class CrewAIA2AWrapper:
    def __init__(self, crew: Crew):
        self.crew = crew
        self.agent_card = {
            "name": "ResearchCrew",
            "description": "Research and writing crew",
            "url": "http://localhost:8002/a2a",
            "skills": [
                {
                    "id": "research_and_write",
                    "name": "Research and Write",
                    "description": "Research topic and write report"
                }
            ]
        }
    
    async def process_task(self, message: str) -> str:
        result = self.crew.kickoff(inputs={"query": message})
        return str(result)
    
    def get_agent_card(self):
        return self.agent_card

# 3. Expose via A2A endpoint
"""

print(crewai_a2a_pattern)

# Example 3: Multi-Framework Coordination
print("\n" + "="*50)
print("Example 3: Multi-Framework Coordination via A2A")

coordination_example = {
    "scenario": "User asks: 'Research AI trends and write a report'",
    "workflow": [
        {
            "step": 1,
            "agent": "Coordinator (ADK)",
            "action": "Receives user request",
            "decision": "Delegate research to LangChain, writing to CrewAI"
        },
        {
            "step": 2,
            "agent": "LangChain Agent",
            "action": "Searches web for AI trends",
            "communication": "A2A request from Coordinator",
            "result": "Research findings"
        },
        {
            "step": 3,
            "agent": "CrewAI Crew",
            "action": "Writes report from research",
            "communication": "A2A request from Coordinator with research data",
            "result": "Formatted report"
        },
        {
            "step": 4,
            "agent": "Coordinator (ADK)",
            "action": "Aggregates results",
            "output": "Final report to user"
        }
    ]
}

print(json.dumps(coordination_example, indent=2))

# Example 4: Agent Discovery Across Frameworks
print("\n" + "="*50)
print("Example 4: Cross-Framework Agent Discovery")

discovery_scenario = """
Scenario: Client needs to find agents with specific capabilities

1. Client queries registry or well-known URIs:
   - http://langchain-agent:8001/.well-known/agent.json
   - http://crewai-agent:8002/.well-known/agent.json
   - http://adk-agent:8003/.well-known/agent.json

2. Receives Agent Cards from all frameworks:
   {
     "langchain": {
       "name": "SearchAgent",
       "skills": ["web_search", "qa"]
     },
     "crewai": {
       "name": "ResearchCrew",
       "skills": ["research", "writing"]
     },
     "adk": {
       "name": "AnalysisAgent",
       "skills": ["data_analysis", "visualization"]
     }
   }

3. Client selects appropriate agent(s) based on task:
   - Need web search? → LangChain SearchAgent
   - Need report? → CrewAI ResearchCrew
   - Need analysis? → ADK AnalysisAgent

4. Sends A2A requests to selected agents
"""

print(discovery_scenario)

# Example 5: Error Handling Across Frameworks
print("\n" + "="*50)
print("Example 5: Error Handling in Multi-Framework A2A")

error_handling_pattern = """
Handling errors when coordinating across frameworks:

class MultiFrameworkCoordinator:
    def __init__(self):
        self.agents = {
            'langchain': LangChainA2AClient('http://localhost:8001'),
            'crewai': CrewAIA2AClient('http://localhost:8002'),
            'adk': ADKA2AClient('http://localhost:8003')
        }
    
    async def delegate_with_fallback(self, task: str):
        # Try primary agent
        try:
            result = await self.agents['langchain'].send_task(task)
            return result
        except Exception as e:
            print(f"LangChain failed: {e}")
            
            # Fallback to CrewAI
            try:
                result = await self.agents['crewai'].send_task(task)
                return result
            except Exception as e:
                print(f"CrewAI failed: {e}")
                
                # Final fallback to ADK
                return await self.agents['adk'].send_task(task)
"""

print(error_handling_pattern)

# Example 6: Benefits of A2A for Multi-Framework Systems
print("\n" + "="*50)
print("Example 6: Benefits of A2A Multi-Framework Integration")

benefits = {
    "Interoperability": {
        "description": "Agents from different frameworks communicate seamlessly",
        "example": "LangChain agent delegates to CrewAI crew"
    },
    "Best of Breed": {
        "description": "Use best tool for each task",
        "example": "LangChain for search, CrewAI for collaboration, ADK for Google tools"
    },
    "Modularity": {
        "description": "Replace or upgrade agents independently",
        "example": "Swap LangChain agent without affecting CrewAI or ADK agents"
    },
    "Scalability": {
        "description": "Distribute agents across services/servers",
        "example": "LangChain on server A, CrewAI on server B, ADK on server C"
    },
    "Standardization": {
        "description": "Common protocol reduces integration complexity",
        "example": "One A2A client works with all framework agents"
    }
}

print(json.dumps(benefits, indent=2))

# Example 7: Real-World Architecture
print("\n" + "="*50)
print("Example 7: Real-World Multi-Framework Architecture")

architecture = """
┌─────────────────────────────────────────────────────────┐
│                    User Interface                       │
└────────────────────────┬────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────────┐
│              Coordinator Agent (ADK)                    │
│              - Receives user requests                   │
│              - Routes to appropriate agents             │
│              - Aggregates results                       │
└────────────────────────┬────────────────────────────────┘
                         │
         ┌───────────────┼───────────────┐
         │               │               │
         ↓               ↓               ↓
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│  LangChain   │  │   CrewAI     │  │  ADK Agent   │
│    Agent     │  │    Crew      │  │              │
│              │  │              │  │              │
│ Port: 8001   │  │ Port: 8002   │  │ Port: 8003   │
│              │  │              │  │              │
│ Skills:      │  │ Skills:      │  │ Skills:      │
│ - Search     │  │ - Research   │  │ - Calendar   │
│ - QA         │  │ - Writing    │  │ - Gmail      │
└──────────────┘  └──────────────┘  └──────────────┘
       │                 │                 │
       └─────────────────┴─────────────────┘
                         │
                    A2A Protocol
              (HTTP/JSON-RPC over network)
"""

print(architecture)

print("\nKey Points:")
print("- Each framework runs independently")
print("- Communication via standardized A2A protocol")
print("- Coordinator orchestrates multi-agent workflows")
print("- Agents discoverable via Agent Cards")
print("- Scalable and maintainable architecture")
