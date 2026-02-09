"""
Chapter 20: Prioritization - LangChain Implementation
Minimal example of project manager agent with task prioritization.
"""

from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_react_agent, Tool
from langchain.prompts import ChatPromptTemplate
from langchain.memory import ConversationBufferMemory
from pydantic import BaseModel, Field
from typing import List, Optional, Dict

# Example 1: Task Management System
class Task(BaseModel):
    """Represents a task."""
    id: str
    description: str
    priority: Optional[str] = None  # P0, P1, P2
    assigned_to: Optional[str] = None


class TaskManager:
    """Simple in-memory task manager."""
    
    def __init__(self):
        self.tasks: Dict[str, Task] = {}
        self.next_id = 1
    
    def create_task(self, description: str) -> Task:
        """Create new task."""
        task_id = f"TASK-{self.next_id:03d}"
        task = Task(id=task_id, description=description)
        self.tasks[task_id] = task
        self.next_id += 1
        return task
    
    def update_task(self, task_id: str, **kwargs) -> Optional[Task]:
        """Update task attributes."""
        task = self.tasks.get(task_id)
        if task:
            updated = task.model_copy(update=kwargs)
            self.tasks[task_id] = updated
            return updated
        return None
    
    def list_tasks(self) -> str:
        """List all tasks."""
        if not self.tasks:
            return "No tasks."
        
        lines = ["Current Tasks:"]
        for task in self.tasks.values():
            lines.append(
                f"  {task.id}: {task.description} "
                f"[P:{task.priority or 'N/A'}, Assigned:{task.assigned_to or 'N/A'}]"
            )
        return "\n".join(lines)


# Global task manager instance
task_manager = TaskManager()


# Example 2: Tool Definitions
class CreateTaskArgs(BaseModel):
    """Arguments for create_task tool."""
    description: str = Field(description="Task description")


class SetPriorityArgs(BaseModel):
    """Arguments for set_priority tool."""
    task_id: str = Field(description="Task ID (e.g., 'TASK-001')")
    priority: str = Field(description="Priority: 'P0', 'P1', or 'P2'")


class AssignTaskArgs(BaseModel):
    """Arguments for assign_task tool."""
    task_id: str = Field(description="Task ID (e.g., 'TASK-001')")
    worker: str = Field(description="Worker name")


def create_task_tool(description: str) -> str:
    """Create new task."""
    task = task_manager.create_task(description)
    return f"Created {task.id}: '{task.description}'"


def set_priority_tool(task_id: str, priority: str) -> str:
    """Set task priority."""
    if priority not in ["P0", "P1", "P2"]:
        return "Invalid priority. Use P0, P1, or P2."
    
    task = task_manager.update_task(task_id, priority=priority)
    if task:
        return f"Set {task.id} priority to {priority}"
    return f"Task {task_id} not found"


def assign_task_tool(task_id: str, worker: str) -> str:
    """Assign task to worker."""
    task = task_manager.update_task(task_id, assigned_to=worker)
    if task:
        return f"Assigned {task.id} to {worker}"
    return f"Task {task_id} not found"


def list_tasks_tool() -> str:
    """List all tasks."""
    return task_manager.list_tasks()


# Example 3: Create Tools
tools = [
    Tool(
        name="create_task",
        func=create_task_tool,
        description="Create a new task. Use this first to get task ID.",
        args_schema=CreateTaskArgs
    ),
    Tool(
        name="set_priority",
        func=set_priority_tool,
        description="Set task priority (P0=highest, P1=medium, P2=lowest).",
        args_schema=SetPriorityArgs
    ),
    Tool(
        name="assign_task",
        func=assign_task_tool,
        description="Assign task to a worker.",
        args_schema=AssignTaskArgs
    ),
    Tool(
        name="list_tasks",
        func=list_tasks_tool,
        description="List all current tasks."
    )
]


# Example 4: Project Manager Agent
def create_pm_agent():
    """Create project manager agent with prioritization."""
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.5)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a Project Manager AI agent.

When you receive a task request:
1. Create the task using create_task tool
2. Analyze urgency and importance:
   - Urgent/critical → P0
   - Important → P1
   - Normal → P2
3. Assign to appropriate worker if mentioned
4. If no worker mentioned, assign to 'Worker A'
5. Show final task list

Available workers: Worker A, Worker B, Review Team
Priority levels: P0 (highest), P1 (medium), P2 (lowest)
"""),
        ("placeholder", "{chat_history}"),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ])
    
    agent = create_react_agent(llm, tools, prompt)
    
    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True,
        memory=ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
    )


# Example 5: Usage Scenarios
def run_scenarios():
    """Run example scenarios."""
    
    agent = create_pm_agent()
    
    print("=== Scenario 1: Urgent Task ===")
    result1 = agent.invoke({
        "input": "Create urgent task: Fix production bug. Assign to Worker B."
    })
    print(f"Result: {result1['output']}\n")
    
    print("=== Scenario 2: Normal Task ===")
    result2 = agent.invoke({
        "input": "Create task: Update documentation."
    })
    print(f"Result: {result2['output']}\n")
    
    print("=== Scenario 3: Important Feature ===")
    result3 = agent.invoke({
        "input": "Important: Implement new login system for Review Team."
    })
    print(f"Result: {result3['output']}\n")


# Example 6: Simple Prioritization Logic
class SimplePrioritizer:
    """Simple rule-based prioritizer."""
    
    @staticmethod
    def determine_priority(description: str) -> str:
        """Determine priority from description."""
        desc_lower = description.lower()
        
        # P0: Urgent/critical keywords
        if any(word in desc_lower for word in ['urgent', 'critical', 'emergency', 'asap', 'bug', 'fix']):
            return 'P0'
        
        # P1: Important keywords
        if any(word in desc_lower for word in ['important', 'feature', 'implement', 'new']):
            return 'P1'
        
        # P2: Default
        return 'P2'
    
    @staticmethod
    def determine_worker(description: str) -> str:
        """Determine worker from description."""
        desc_lower = description.lower()
        
        if 'bug' in desc_lower or 'fix' in desc_lower:
            return 'Worker B'
        elif 'review' in desc_lower or 'documentation' in desc_lower:
            return 'Review Team'
        else:
            return 'Worker A'


# Example 7: Batch Task Processing
def process_task_batch(tasks: List[Dict[str, str]]):
    """Process multiple tasks with prioritization."""
    
    prioritizer = SimplePrioritizer()
    
    print("=== Batch Task Processing ===")
    
    for task_desc in tasks:
        # Create task
        task = task_manager.create_task(task_desc['description'])
        
        # Determine priority and worker
        priority = prioritizer.determine_priority(task_desc['description'])
        worker = prioritizer.determine_worker(task_desc['description'])
        
        # Update task
        task_manager.update_task(task.id, priority=priority, assigned_to=worker)
        
        print(f"  {task.id}: {task.description}")
        print(f"    Priority: {priority}, Assigned: {worker}")
    
    print(f"\n{task_manager.list_tasks()}")


# Main execution
if __name__ == "__main__":
    print("Note: Set OPENAI_API_KEY environment variable before running")
    print("Examples demonstrate LangChain prioritization patterns\n")
    
    # Example: Batch processing without LLM
    print("1. Batch Processing (Rule-Based):")
    batch_tasks = [
        {"description": "Fix critical production bug"},
        {"description": "Implement new feature"},
        {"description": "Update documentation"},
        {"description": "Emergency: Server down"}
    ]
    process_task_batch(batch_tasks)
    
    # Uncomment to run with valid API key:
    # print("\n2. LangChain Agent Scenarios:")
    # run_scenarios()
    
    print("\nExamples defined. Set API key and uncomment to execute agent scenarios.")
