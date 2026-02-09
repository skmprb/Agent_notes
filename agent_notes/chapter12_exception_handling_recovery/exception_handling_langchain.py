# Exception Handling and Recovery - LangChain Example
# Minimal implementation of error handling in agent tool calls

from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_react_agent
from langchain.prompts import PromptTemplate
import os

# Initialize LLM
llm = ChatOpenAI(model="gpt-4", temperature=0, api_key=os.getenv("OPENAI_API_KEY"))

# Example 1: Tool with built-in error handling
def safe_calculator(expression: str) -> str:
    """Calculator with exception handling."""
    try:
        result = eval(expression)
        return f"Result: {result}"
    except ZeroDivisionError:
        return "Error: Division by zero"
    except SyntaxError:
        return "Error: Invalid expression syntax"
    except Exception as e:
        return f"Error: {str(e)}"

calculator_tool = Tool(
    name="calculator",
    func=safe_calculator,
    description="Calculate mathematical expressions. Handles errors gracefully."
)

# Example 2: Tool with retry logic
def search_with_retry(query: str) -> str:
    """Search with automatic retry on failure."""
    max_retries = 3
    for attempt in range(max_retries):
        try:
            # Simulated search (replace with actual API)
            if attempt < 2:  # Simulate failures
                raise ConnectionError("API timeout")
            return f"Search results for: {query}"
        except Exception as e:
            if attempt == max_retries - 1:
                return f"Search unavailable after {max_retries} attempts. Please try again later."
            print(f"Attempt {attempt + 1} failed, retrying...")
    return "Search failed"

search_tool = Tool(
    name="search",
    func=search_with_retry,
    description="Search with automatic retry on failure"
)

# Example 3: Tool with fallback
def weather_with_fallback(location: str) -> str:
    """Weather lookup with fallback to cached data."""
    try:
        # Primary: Live API (simulated failure)
        raise TimeoutError("Weather API timeout")
    except Exception:
        # Fallback: Cached data
        return f"Weather for {location}: Partly cloudy, 72°F (cached data - live API unavailable)"

weather_tool = Tool(
    name="weather",
    func=weather_with_fallback,
    description="Get weather with fallback to cached data"
)

# Create agent with error-handling tools
tools = [calculator_tool, search_tool, weather_tool]

prompt = PromptTemplate.from_template("""Answer the following question using available tools.
If a tool fails, acknowledge the error and try an alternative approach.

Tools: {tools}
Tool Names: {tool_names}

Question: {input}
{agent_scratchpad}""")

agent = create_react_agent(llm, tools, prompt)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True,  # Handle LLM parsing errors
    max_iterations=5
)

# Test error handling
print("Example 1: Division by zero")
result = agent_executor.invoke({"input": "Calculate 10 / 0"})
print(f"Result: {result['output']}\n")

print("Example 2: Search with retry")
result = agent_executor.invoke({"input": "Search for AI agents"})
print(f"Result: {result['output']}\n")

print("Example 3: Weather with fallback")
result = agent_executor.invoke({"input": "What's the weather in Seattle?"})
print(f"Result: {result['output']}")
