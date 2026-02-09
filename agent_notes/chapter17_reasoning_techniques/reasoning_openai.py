"""
Chapter 17: Reasoning Techniques - OpenAI Implementation
Minimal examples using OpenAI API for reasoning patterns.
"""

from openai import OpenAI

client = OpenAI()

# Example 1: Chain-of-Thought with GPT-4
def cot_openai_example():
    """CoT prompting using OpenAI."""
    
    messages = [
        {
            "role": "system",
            "content": """You are a reasoning assistant. Always think step-by-step:
1. Analyze the problem
2. Break into sub-steps
3. Solve each step
4. Provide final answer"""
        },
        {
            "role": "user",
            "content": "A bakery makes 120 cookies. They sell 40% in the morning and 30% in the afternoon. How many cookies remain?"
        }
    ]
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=messages,
        temperature=0
    )
    
    print("=== OpenAI Chain-of-Thought Example ===")
    print(f"Response:\n{response.choices[0].message.content}")


# Example 2: ReAct Pattern with Function Calling
def react_openai_example():
    """ReAct pattern using OpenAI function calling."""
    
    # Define tools
    tools = [
        {
            "type": "function",
            "function": {
                "name": "search",
                "description": "Search for information",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {"type": "string", "description": "Search query"}
                    },
                    "required": ["query"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "calculate",
                "description": "Perform calculation",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "expression": {"type": "string", "description": "Math expression"}
                    },
                    "required": ["expression"]
                }
            }
        }
    ]
    
    def search(query):
        """Simulated search function."""
        knowledge = {
            "python": "Python is a high-level programming language created by Guido van Rossum",
            "ai": "Artificial Intelligence is the simulation of human intelligence by machines"
        }
        return knowledge.get(query.lower(), "No information found")
    
    def calculate(expression):
        """Calculator function."""
        try:
            return str(eval(expression))
        except:
            return "Invalid expression"
    
    # ReAct loop
    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant. Use tools to answer questions. Think step-by-step."
        },
        {
            "role": "user",
            "content": "What is Python and what is 15 * 8?"
        }
    ]
    
    print("\n=== OpenAI ReAct Example ===")
    
    # First call - agent decides to use tools
    response = client.chat.completions.create(
        model="gpt-4",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )
    
    response_message = response.choices[0].message
    tool_calls = response_message.tool_calls
    
    if tool_calls:
        messages.append(response_message)
        
        # Execute tool calls
        for tool_call in tool_calls:
            function_name = tool_call.function.name
            function_args = eval(tool_call.function.arguments)
            
            print(f"Thought: Need to use {function_name}")
            print(f"Action: {function_name}({function_args})")
            
            if function_name == "search":
                result = search(function_args["query"])
            elif function_name == "calculate":
                result = calculate(function_args["expression"])
            
            print(f"Observation: {result}")
            
            messages.append({
                "tool_call_id": tool_call.id,
                "role": "tool",
                "name": function_name,
                "content": result
            })
        
        # Get final response
        final_response = client.chat.completions.create(
            model="gpt-4",
            messages=messages
        )
        
        print(f"\nFinal Answer: {final_response.choices[0].message.content}")


# Example 3: Self-Correction Pattern
def self_correction_openai_example():
    """Self-correction using OpenAI."""
    
    # Generate initial content
    initial_messages = [
        {
            "role": "system",
            "content": "Generate a brief explanation."
        },
        {
            "role": "user",
            "content": "Explain quantum computing"
        }
    ]
    
    initial_response = client.chat.completions.create(
        model="gpt-4",
        messages=initial_messages,
        temperature=0.7
    )
    
    initial_content = initial_response.choices[0].message.content
    
    # Self-correct
    correction_messages = [
        {
            "role": "system",
            "content": """Review and improve content. Identify weaknesses and provide better version."""
        },
        {
            "role": "user",
            "content": f"Review and improve:\n\n{initial_content}"
        }
    ]
    
    corrected_response = client.chat.completions.create(
        model="gpt-4",
        messages=correction_messages,
        temperature=0.3
    )
    
    print("\n=== OpenAI Self-Correction Example ===")
    print(f"Initial:\n{initial_content}")
    print(f"\nCorrected:\n{corrected_response.choices[0].message.content}")


# Example 4: O1 Reasoning Model (Extended Thinking)
def o1_reasoning_example():
    """Use O1 model for extended reasoning."""
    
    messages = [
        {
            "role": "user",
            "content": """Design an efficient caching strategy for a high-traffic web application.
Consider: cache invalidation, consistency, scalability, and cost."""
        }
    ]
    
    print("\n=== O1 Reasoning Model Example ===")
    
    # O1 model does extended internal reasoning
    response = client.chat.completions.create(
        model="o1-preview",  # or "o1-mini"
        messages=messages
    )
    
    print(f"Response:\n{response.choices[0].message.content}")
    print(f"\nReasoning tokens used: {response.usage.completion_tokens_details}")


# Example 5: Tree-of-Thought Simulation
def tot_openai_example():
    """Simulate ToT by generating multiple reasoning paths."""
    
    messages = [
        {
            "role": "system",
            "content": "Generate 3 different approaches to solve the problem. For each, provide pros, cons, and score (1-10)."
        },
        {
            "role": "user",
            "content": "How to reduce customer churn for a SaaS product?"
        }
    ]
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=messages,
        temperature=0.8,
        n=1  # Generate multiple completions for true ToT
    )
    
    print("\n=== Tree-of-Thought Simulation Example ===")
    print(f"Multiple approaches:\n{response.choices[0].message.content}")


# Example 6: Multi-Step Reasoning with Verification
def multi_step_verification_example():
    """Multi-step reasoning with verification step."""
    
    # Step 1: Generate solution
    solution_messages = [
        {
            "role": "system",
            "content": "Solve the problem step-by-step."
        },
        {
            "role": "user",
            "content": "A train leaves Station A at 60 mph. Another train leaves Station B (300 miles away) at 40 mph toward Station A. When do they meet?"
        }
    ]
    
    solution_response = client.chat.completions.create(
        model="gpt-4",
        messages=solution_messages,
        temperature=0
    )
    
    solution = solution_response.choices[0].message.content
    
    # Step 2: Verify solution
    verification_messages = [
        {
            "role": "system",
            "content": "Verify this solution. Check for errors and confirm correctness."
        },
        {
            "role": "user",
            "content": f"Verify this solution:\n\n{solution}"
        }
    ]
    
    verification_response = client.chat.completions.create(
        model="gpt-4",
        messages=verification_messages,
        temperature=0
    )
    
    print("\n=== Multi-Step Verification Example ===")
    print(f"Solution:\n{solution}")
    print(f"\nVerification:\n{verification_response.choices[0].message.content}")


# Example 7: Scaling Inference Law Demonstration
def scaling_inference_demo():
    """Demonstrate inference time vs quality trade-off."""
    
    problem = "Develop a comprehensive marketing strategy for a new mobile app"
    
    print("\n=== Scaling Inference Law Demo ===")
    
    # Low budget: Quick response
    print("\n1. Low inference budget (GPT-3.5, direct):")
    response1 = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": problem}],
        max_tokens=150
    )
    print(response1.choices[0].message.content)
    
    # Medium budget: GPT-4 with CoT
    print("\n2. Medium inference budget (GPT-4, CoT):")
    response2 = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "Think step-by-step and provide detailed reasoning."},
            {"role": "user", "content": problem}
        ],
        max_tokens=500
    )
    print(response2.choices[0].message.content)
    
    # High budget: O1 with extended reasoning
    print("\n3. High inference budget (O1, extended reasoning):")
    response3 = client.chat.completions.create(
        model="o1-preview",
        messages=[{"role": "user", "content": problem}]
    )
    print(response3.choices[0].message.content)


# Main execution
if __name__ == "__main__":
    print("Note: Set OPENAI_API_KEY environment variable before running")
    print("Examples demonstrate OpenAI reasoning patterns\n")
    
    # Uncomment to run with valid API key:
    # cot_openai_example()
    # react_openai_example()
    # self_correction_openai_example()
    # o1_reasoning_example()
    # tot_openai_example()
    # multi_step_verification_example()
    # scaling_inference_demo()
    
    print("Examples defined. Set API key and uncomment to execute.")
