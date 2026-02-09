"""
Multi-Agent Collaboration Pattern Example - Chapter 7 (Google ADK)
Demonstrates hierarchical, sequential, parallel, loop, and agent-as-tool patterns
"""

import asyncio
from typing import AsyncGenerator
from google.adk.agents import (
    LlmAgent, BaseAgent, SequentialAgent, 
    ParallelAgent, LoopAgent, Agent
)
from google.adk.agents.invocation_context import InvocationContext
from google.adk.events import Event, EventActions
from google.adk.tools import agent_tool
from google.genai import types

# ============================================================================
# Example 1: Hierarchical Agent Structure (Parent-Child Relationship)
# ============================================================================

class TaskExecutor(BaseAgent):
    """A specialized agent with custom, non-LLM behavior."""
    name: str = "TaskExecutor"
    description: str = "Executes a predefined task."

    async def _run_async_impl(self, context: InvocationContext) -> AsyncGenerator[Event, None]:
        """Custom implementation logic for the task."""
        yield Event(author=self.name, content="Task finished successfully.")

# Define individual agents
greeter = LlmAgent(
    name="Greeter",
    model="gemini-2.0-flash-exp",
    instruction="You are a friendly greeter."
)
task_doer = TaskExecutor()

# Create a parent agent and assign its sub-agents
coordinator = LlmAgent(
    name="Coordinator",
    model="gemini-2.0-flash-exp",
    description="A coordinator that can greet users and execute tasks.",
    instruction="When asked to greet, delegate to the Greeter. When asked to perform a task, delegate to the TaskExecutor.",
    sub_agents=[greeter, task_doer]
)

# The ADK framework automatically establishes parent-child relationships
assert greeter.parent_agent == coordinator
assert task_doer.parent_agent == coordinator
print("✅ Example 1: Agent hierarchy created successfully.")

# ============================================================================
# Example 2: Loop Agent (Iterative Workflows)
# ============================================================================

class ConditionChecker(BaseAgent):
    """A custom agent that checks for a 'completed' status in the session state."""
    name: str = "ConditionChecker"
    description: str = "Checks if a process is complete and signals the loop to stop."

    async def _run_async_impl(self, context: InvocationContext) -> AsyncGenerator[Event, None]:
        """Checks state and yields an event to either continue or stop the loop."""
        status = context.session.state.get("status", "pending")
        is_done = (status == "completed")

        if is_done:
            yield Event(author=self.name, actions=EventActions(escalate=True))
        else:
            yield Event(author=self.name, content="Condition not met, continuing loop.")

process_step = LlmAgent(
    name="ProcessingStep",
    model="gemini-2.0-flash-exp",
    instruction="You are a step in a longer process. Perform your task. If you are the final step, update session state by setting 'status' to 'completed'."
)

# The LoopAgent orchestrates the workflow
poller = LoopAgent(
    name="StatusPoller",
    max_iterations=10,
    sub_agents=[process_step, ConditionChecker()]
)
print("✅ Example 2: Loop agent created successfully.")

# ============================================================================
# Example 3: Sequential Agent Pipeline
# ============================================================================

# This agent's output will be saved to session.state["data"]
step1 = Agent(name="Step1_Fetch", output_key="data")

# This agent will use the data from the previous step
step2 = Agent(
    name="Step2_Process",
    instruction="Analyze the information found in state['data'] and provide a summary."
)

pipeline = SequentialAgent(
    name="MyPipeline",
    sub_agents=[step1, step2]
)
print("✅ Example 3: Sequential pipeline created successfully.")

# ============================================================================
# Example 4: Parallel Agent Execution
# ============================================================================

weather_fetcher = Agent(
    name="weather_fetcher",
    model="gemini-2.0-flash-exp",
    instruction="Fetch the weather for the given location and return only the weather report.",
    output_key="weather_data"
)

news_fetcher = Agent(
    name="news_fetcher",
    model="gemini-2.0-flash-exp",
    instruction="Fetch the top news story for the given topic and return only that story.",
    output_key="news_data"
)

# Create the ParallelAgent to orchestrate the sub-agents
data_gatherer = ParallelAgent(
    name="data_gatherer",
    sub_agents=[weather_fetcher, news_fetcher]
)
print("✅ Example 4: Parallel agent created successfully.")

# ============================================================================
# Example 5: Agent as a Tool
# ============================================================================

def generate_image(prompt: str) -> dict:
    """
    Generates an image based on a textual prompt.
    
    Args:
        prompt: A detailed description of the image to generate.
    
    Returns:
        A dictionary with the status and the generated image bytes.
    """
    print(f"TOOL: Generating image for prompt: '{prompt}'")
    mock_image_bytes = b"mock_image_data_for_a_cat_wearing_a_hat"
    return {
        "status": "success",
        "image_bytes": mock_image_bytes,
        "mime_type": "image/png"
    }

image_generator_agent = LlmAgent(
    name="ImageGen",
    model="gemini-2.0-flash",
    description="Generates an image based on a detailed text prompt.",
    instruction=(
        "You are an image generation specialist. Your task is to take the user's request "
        "and use the `generate_image` tool to create the image. "
        "The user's entire request should be used as the 'prompt' argument for the tool. "
        "After the tool returns the image bytes, you MUST output the image."
    ),
    tools=[generate_image]
)

# Wrap the agent in an AgentTool
image_tool = agent_tool.AgentTool(
    agent=image_generator_agent,
    description="Use this tool to generate an image. The input should be a descriptive prompt of the desired image."
)

# The parent agent uses the image generator as a tool
artist_agent = LlmAgent(
    name="Artist",
    model="gemini-2.0-flash",
    instruction=(
        "You are a creative artist. First, invent a creative and descriptive prompt for an image. "
        "Then, use the `ImageGen` tool to generate the image using your prompt."
    ),
    tools=[image_tool]
)
print("✅ Example 5: Agent-as-tool pattern created successfully.")

# ============================================================================
# Summary
# ============================================================================

print("\n" + "="*60)
print("All multi-agent collaboration patterns created successfully!")
print("="*60)
print("\nPatterns demonstrated:")
print("1. Hierarchical: Parent coordinator with sub-agents")
print("2. Loop: Iterative processing with condition checking")
print("3. Sequential: Pipeline with state passing")
print("4. Parallel: Concurrent execution of multiple agents")
print("5. Agent-as-Tool: One agent using another as a tool")
