"""
Chapter 17: Reasoning Techniques - LangChain Implementation
Minimal examples using LangChain for reasoning patterns.
"""

from langchain_openai import ChatOpenAI
from langchain.agents import create_react_agent, AgentExecutor, Tool
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

# Example 1: Chain-of-Thought with LangChain
def cot_langchain_example():
    """CoT prompting using LangChain."""
    
    llm = ChatOpenAI(model="gpt-4", temperature=0)
    
    cot_template = """
You are a reasoning assistant. Think step-by-step.

Process:
1. Understand the problem
2. Break into sub-steps
3. Solve each step
4. Provide final answer

Problem: {problem}

Let's think step by step:
"""
    
    prompt = PromptTemplate(template=cot_template, input_variables=["problem"])
    chain = LLMChain(llm=llm, prompt=prompt)
    
    problem = "If I have 3 apples and buy 2 more, then give away 1, how many do I have?"
    result = chain.run(problem=problem)
    
    print("=== LangChain CoT Example ===")
    print(f"Problem: {problem}")
    print(f"Reasoning:\n{result}")


# Example 2: ReAct Agent with Tools
def react_agent_example():
    """ReAct agent with search and calculator tools."""
    
    # Define tools
    def search_tool(query: str) -> str:
        """Simulated search tool."""
        knowledge = {
            "python": "Python is a high-level programming language",
            "langchain": "LangChain is a framework for LLM applications"
        }
        return knowledge.get(query.lower(), "No information found")
    
    def calculator_tool(expression: str) -> str:
        """Simple calculator tool."""
        try:
            result = eval(expression)
            return str(result)
        except:
            return "Invalid expression"
    
    tools = [
        Tool(
            name="Search",
            func=search_tool,
            description="Search for information. Input: search query"
        ),
        Tool(
            name="Calculator",
            func=calculator_tool,
            description="Calculate mathematical expressions. Input: expression"
        )
    ]
    
    # ReAct prompt template
    react_template = """
Answer the following question using available tools.

You have access to these tools:
{tools}

Use this format:
Thought: Consider what to do
Action: tool_name
Action Input: input for tool
Observation: tool result
... (repeat Thought/Action/Observation as needed)
Thought: I now know the final answer
Final Answer: the final answer

Question: {input}
Agent scratchpad: {agent_scratchpad}
"""
    
    llm = ChatOpenAI(model="gpt-4", temperature=0)
    prompt = PromptTemplate.from_template(react_template)
    
    agent = create_react_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
    
    print("\n=== LangChain ReAct Agent Example ===")
    result = agent_executor.invoke({"input": "What is 25 * 4?"})
    print(f"Result: {result['output']}")


# Example 3: Self-Correction Chain
def self_correction_example():
    """Self-correction using LangChain."""
    
    llm = ChatOpenAI(model="gpt-4", temperature=0.7)
    
    # Initial generation
    generation_template = """
Write a brief explanation of: {topic}
"""
    
    # Correction template
    correction_template = """
Review and improve this content:

Original: {content}

Identify weaknesses and provide improved version:
"""
    
    gen_prompt = PromptTemplate(template=generation_template, input_variables=["topic"])
    corr_prompt = PromptTemplate(template=correction_template, input_variables=["content"])
    
    gen_chain = LLMChain(llm=llm, prompt=gen_prompt)
    corr_chain = LLMChain(llm=llm, prompt=corr_prompt)
    
    print("\n=== LangChain Self-Correction Example ===")
    
    topic = "machine learning"
    
    # Generate initial content
    initial = gen_chain.run(topic=topic)
    print(f"Initial: {initial}")
    
    # Self-correct
    corrected = corr_chain.run(content=initial)
    print(f"\nCorrected: {corrected}")


# Example 4: Multi-Step Reasoning Chain
def multi_step_reasoning_example():
    """Multi-step reasoning with intermediate steps."""
    
    llm = ChatOpenAI(model="gpt-4", temperature=0)
    
    reasoning_template = """
Solve this problem step-by-step:

Problem: {problem}

Step 1 - Analyze:
Step 2 - Plan:
Step 3 - Execute:
Step 4 - Verify:
Final Answer:
"""
    
    prompt = PromptTemplate(template=reasoning_template, input_variables=["problem"])
    chain = LLMChain(llm=llm, prompt=prompt)
    
    print("\n=== Multi-Step Reasoning Example ===")
    
    problem = "A store has 50 items. 20% are sold in morning, 30% in afternoon. How many remain?"
    result = chain.run(problem=problem)
    print(result)


# Example 5: Tree-of-Thought Simulation
def tot_simulation_example():
    """Simulate ToT by generating multiple reasoning paths."""
    
    llm = ChatOpenAI(model="gpt-4", temperature=0.8)
    
    tot_template = """
Generate {num_paths} different approaches to solve:

Problem: {problem}

For each approach, provide:
- Approach description
- Pros
- Cons
- Estimated effectiveness (1-10)

Approaches:
"""
    
    prompt = PromptTemplate(
        template=tot_template, 
        input_variables=["problem", "num_paths"]
    )
    chain = LLMChain(llm=llm, prompt=prompt)
    
    print("\n=== Tree-of-Thought Simulation Example ===")
    
    problem = "Optimize website load time"
    result = chain.run(problem=problem, num_paths=3)
    print(result)


# Main execution
if __name__ == "__main__":
    print("Note: Set OPENAI_API_KEY environment variable before running")
    print("Examples demonstrate patterns but require API key for execution\n")
    
    # Uncomment to run with valid API key:
    # cot_langchain_example()
    # react_agent_example()
    # self_correction_example()
    # multi_step_reasoning_example()
    # tot_simulation_example()
    
    print("Examples defined. Set API key and uncomment to execute.")
