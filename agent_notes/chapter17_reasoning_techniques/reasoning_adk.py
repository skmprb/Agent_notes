"""
Chapter 17: Reasoning Techniques - Google ADK Implementation
Minimal examples using Google ADK for reasoning patterns.
"""

from google.adk.agents import Agent
from google.adk.tools import agent_tool, google_search
from google.adk.code_executors import BuiltInCodeExecutor

# Example 1: Chain-of-Thought with ADK
def cot_adk_example():
    """CoT reasoning using ADK agent."""
    
    cot_agent = Agent(
        model='gemini-2.0-flash',
        name='CoTAgent',
        instruction="""
You are a reasoning agent. For every problem, think step-by-step:

1. Analyze the problem
2. Break into sub-problems
3. Solve each sub-problem
4. Synthesize final answer

Always show your reasoning process.
"""
    )
    
    problem = "If a car travels 60 mph for 2 hours, then 40 mph for 1 hour, what's the average speed?"
    
    print("=== ADK Chain-of-Thought Example ===")
    print(f"Problem: {problem}")
    
    response = cot_agent.run(problem)
    print(f"Response: {response}")


# Example 2: Program-Aided Language Model (PALMs) with Code Execution
def palms_adk_example():
    """PALMs pattern using ADK code executor."""
    
    coding_agent = Agent(
        model='gemini-2.0-flash',
        name='CodingAgent',
        instruction="""
You are a coding agent. For mathematical or computational problems:
1. Generate Python code to solve the problem
2. Execute the code
3. Explain the result

Always use code for precise calculations.
""",
        code_executor=BuiltInCodeExecutor
    )
    
    print("\n=== ADK PALMs Example ===")
    
    # Example 1: Factorial
    problem1 = "Calculate factorial of 8"
    print(f"Problem: {problem1}")
    response1 = coding_agent.run(problem1)
    print(f"Response: {response1}")
    
    # Example 2: Statistical calculation
    problem2 = "Calculate mean and standard deviation of [10, 20, 30, 40, 50]"
    print(f"\nProblem: {problem2}")
    response2 = coding_agent.run(problem2)
    print(f"Response: {response2}")


# Example 3: ReAct Pattern with Search Tool
def react_adk_example():
    """ReAct pattern using ADK with search tool."""
    
    search_agent = Agent(
        model='gemini-2.0-flash',
        name='SearchAgent',
        instruction="""
You are a research agent using ReAct pattern:

For each query:
- Thought: Reason about what information you need
- Action: Use search tool to find information
- Observation: Analyze search results
- Repeat if needed
- Final Answer: Synthesize findings

Always show your thought process.
""",
        tools=[google_search]
    )
    
    print("\n=== ADK ReAct Example ===")
    
    query = "What are the latest developments in quantum computing?"
    print(f"Query: {query}")
    
    response = search_agent.run(query)
    print(f"Response: {response}")


# Example 4: Multi-Agent Reasoning System
def multi_agent_reasoning_example():
    """Multi-agent system for collaborative reasoning."""
    
    # Specialist agents
    search_agent = Agent(
        model='gemini-2.0-flash',
        name='SearchAgent',
        instruction='You specialize in finding information using search.',
        tools=[google_search]
    )
    
    coding_agent = Agent(
        model='gemini-2.0-flash',
        name='CodingAgent',
        instruction='You specialize in solving problems with code.',
        code_executor=BuiltInCodeExecutor
    )
    
    # Coordinator agent
    coordinator = Agent(
        model='gemini-2.0-flash',
        name='Coordinator',
        instruction="""
You coordinate between specialist agents:
- Use SearchAgent for information retrieval
- Use CodingAgent for computational tasks
- Synthesize their outputs into final answer

Think step-by-step about which agent to use.
""",
        tools=[
            agent_tool.AgentTool(agent=search_agent),
            agent_tool.AgentTool(agent=coding_agent)
        ]
    )
    
    print("\n=== Multi-Agent Reasoning Example ===")
    
    task = "Find the current population of Tokyo and calculate what 15% of that is"
    print(f"Task: {task}")
    
    response = coordinator.run(task)
    print(f"Response: {response}")


# Example 5: Self-Correction with ADK
def self_correction_adk_example():
    """Self-correction pattern using ADK."""
    
    correction_agent = Agent(
        model='gemini-2.0-flash',
        name='CorrectionAgent',
        instruction="""
You are a self-correcting agent. For each task:

1. Generate initial solution
2. Review your solution critically:
   - Check for errors
   - Identify weaknesses
   - Consider improvements
3. Generate corrected version
4. Verify correction is better

Always show both versions and explain improvements.
"""
    )
    
    print("\n=== ADK Self-Correction Example ===")
    
    task = "Write a concise explanation of neural networks"
    print(f"Task: {task}")
    
    response = correction_agent.run(task)
    print(f"Response: {response}")


# Example 6: Hierarchical Reasoning (Planning + Execution)
def hierarchical_reasoning_example():
    """Hierarchical reasoning with planner and executor agents."""
    
    planner_agent = Agent(
        model='gemini-2.0-flash-thinking',  # Use thinking model for planning
        name='PlannerAgent',
        instruction="""
You are a planning agent. For complex tasks:
1. Break down into sub-tasks
2. Determine order of execution
3. Identify required tools/resources
4. Create step-by-step plan

Provide detailed reasoning for your plan.
"""
    )
    
    executor_agent = Agent(
        model='gemini-2.0-flash',
        name='ExecutorAgent',
        instruction='You execute plans step-by-step. Follow instructions precisely.',
        code_executor=BuiltInCodeExecutor,
        tools=[google_search]
    )
    
    root_agent = Agent(
        model='gemini-2.0-flash',
        name='RootAgent',
        instruction="""
You coordinate planning and execution:
1. Use PlannerAgent to create plan
2. Use ExecutorAgent to execute plan
3. Synthesize results

Show the complete reasoning process.
""",
        tools=[
            agent_tool.AgentTool(agent=planner_agent),
            agent_tool.AgentTool(agent=executor_agent)
        ]
    )
    
    print("\n=== Hierarchical Reasoning Example ===")
    
    task = "Research Python web frameworks and create comparison table"
    print(f"Task: {task}")
    
    response = root_agent.run(task)
    print(f"Response: {response}")


# Example 7: Reasoning with Extended Thinking Time
def extended_thinking_example():
    """Demonstrate extended thinking with thinking model."""
    
    # Standard model
    standard_agent = Agent(
        model='gemini-2.0-flash',
        name='StandardAgent',
        instruction='Solve the problem directly.'
    )
    
    # Thinking model (extended reasoning)
    thinking_agent = Agent(
        model='gemini-2.0-flash-thinking',
        name='ThinkingAgent',
        instruction='Take time to think deeply. Explore multiple approaches.'
    )
    
    print("\n=== Extended Thinking Example ===")
    
    problem = "Design an efficient algorithm to find the longest palindromic substring"
    
    print(f"Problem: {problem}")
    print("\nStandard model response:")
    response1 = standard_agent.run(problem)
    print(response1)
    
    print("\nThinking model response (extended reasoning):")
    response2 = thinking_agent.run(problem)
    print(response2)


# Main execution
if __name__ == "__main__":
    print("Note: Set GOOGLE_API_KEY environment variable before running")
    print("Examples demonstrate ADK reasoning patterns\n")
    
    # Uncomment to run with valid API key:
    # cot_adk_example()
    # palms_adk_example()
    # react_adk_example()
    # multi_agent_reasoning_example()
    # self_correction_adk_example()
    # hierarchical_reasoning_example()
    # extended_thinking_example()
    
    print("Examples defined. Set API key and uncomment to execute.")
