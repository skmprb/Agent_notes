# Goal Setting and Monitoring - LangChain Example
# Minimal implementation of goal-oriented agent with iterative refinement

from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage
import os

# Initialize LLM
llm = ChatOpenAI(model="gpt-4", temperature=0.3, api_key=os.getenv("OPENAI_API_KEY"))

def goal_oriented_code_agent(task: str, goals: list[str], max_iterations: int = 5):
    """
    Agent that generates code iteratively until goals are met.
    
    Args:
        task: Coding problem to solve
        goals: List of quality goals (e.g., "simple", "correct", "handles edge cases")
        max_iterations: Maximum refinement attempts
    
    Returns:
        dict with final code and success status
    """
    code = ""
    
    for iteration in range(max_iterations):
        # Generate or refine code
        gen_prompt = f"""Task: {task}
Goals: {', '.join(goals)}
{"Previous code: " + code if code else ""}

Generate Python code meeting all goals. Return only code, no explanations."""
        
        code = llm.invoke([HumanMessage(content=gen_prompt)]).content.strip()
        
        # Evaluate against goals
        eval_prompt = f"""Goals: {', '.join(goals)}
Code:
{code}

Do all goals meet? Answer only: True or False"""
        
        success = llm.invoke([HumanMessage(content=eval_prompt)]).content.strip().lower() == "true"
        
        print(f"Iteration {iteration + 1}: {'✓ Goals met' if success else '✗ Refining...'}")
        
        if success:
            return {"code": code, "success": True, "iterations": iteration + 1}
    
    return {"code": code, "success": False, "iterations": max_iterations}

# Example 1: Simple factorial function
result = goal_oriented_code_agent(
    task="Write a function to calculate factorial",
    goals=["simple", "correct", "handles edge cases"]
)
print(f"\n{'='*50}\nFinal Code:\n{result['code']}\n{'='*50}")

# Example 2: Binary gap finder
result = goal_oriented_code_agent(
    task="Find the longest sequence of zeros in binary representation",
    goals=["simple", "efficient", "documented"]
)
print(f"\n{'='*50}\nFinal Code:\n{result['code']}\n{'='*50}")
