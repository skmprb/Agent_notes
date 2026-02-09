"""
Chapter 17: Reasoning Techniques - Python Implementation
Minimal examples demonstrating core reasoning patterns.
"""

# Example 1: Chain-of-Thought (CoT) Prompting
def chain_of_thought_example():
    """Demonstrates CoT prompting with explicit reasoning steps."""
    
    cot_prompt = """
You are a reasoning agent. Think step-by-step.

Process:
1. Analyze the problem
2. Break into sub-problems
3. Solve each sub-problem
4. Synthesize final answer

Problem: If a train travels 120 miles in 2 hours, then stops for 30 minutes, 
then travels another 90 miles in 1.5 hours, what is its average speed?

Think step-by-step:
"""
    
    # Simulated LLM response with CoT
    cot_response = """
Step 1 - Analyze: Need to find average speed = total distance / total time

Step 2 - Break down:
  - First segment: 120 miles in 2 hours
  - Stop: 30 minutes (0.5 hours)
  - Second segment: 90 miles in 1.5 hours

Step 3 - Calculate:
  - Total distance = 120 + 90 = 210 miles
  - Total time = 2 + 0.5 + 1.5 = 4 hours
  - Average speed = 210 / 4 = 52.5 mph

Step 4 - Final answer: The average speed is 52.5 miles per hour.
"""
    
    print("=== Chain-of-Thought Example ===")
    print(cot_prompt)
    print("\nAgent's Reasoning:")
    print(cot_response)


# Example 2: Self-Correction Pattern
def self_correction_example():
    """Demonstrates self-correction with review and refinement."""
    
    initial_draft = "Python is good for data science. Use it."
    
    correction_prompt = f"""
Review this content and improve it.

Original: {initial_draft}

Review Process:
1. Identify weaknesses
2. Propose improvements
3. Generate revised version
"""
    
    # Simulated correction process
    review = {
        "weaknesses": [
            "Too vague and generic",
            "No specific reasons given",
            "Lacks engagement"
        ],
        "improvements": [
            "Add specific libraries",
            "Mention concrete benefits",
            "Use more compelling language"
        ],
        "revised": "Python excels in data science with powerful libraries like "
                  "pandas, NumPy, and scikit-learn. Its readable syntax and "
                  "extensive ecosystem make complex analysis accessible."
    }
    
    print("\n=== Self-Correction Example ===")
    print(f"Initial: {initial_draft}")
    print(f"\nWeaknesses: {review['weaknesses']}")
    print(f"Improvements: {review['improvements']}")
    print(f"\nRevised: {review['revised']}")


# Example 3: ReAct (Reasoning and Acting) Loop
def react_loop_example():
    """Demonstrates ReAct pattern with thought-action-observation cycle."""
    
    class SimpleReActAgent:
        def __init__(self):
            self.history = []
            self.knowledge = {
                "capital_france": "Paris",
                "population_paris": "2.1 million"
            }
        
        def think(self, query):
            """Generate reasoning about next action."""
            if "capital" in query.lower():
                return "Need to search for capital city information"
            elif "population" in query.lower():
                return "Need to search for population data"
            else:
                return "Need to search for general information"
        
        def act(self, thought):
            """Execute action based on thought."""
            if "capital" in thought.lower():
                return ("search", "capital_france")
            elif "population" in thought.lower():
                return ("search", "population_paris")
            return ("search", "unknown")
        
        def observe(self, action):
            """Get observation from environment."""
            action_type, query = action
            return self.knowledge.get(query, "Information not found")
        
        def run(self, query):
            """Execute ReAct loop."""
            print(f"\nQuery: {query}")
            
            # Thought
            thought = self.think(query)
            print(f"Thought: {thought}")
            self.history.append(("thought", thought))
            
            # Action
            action = self.act(thought)
            print(f"Action: {action[0]}('{action[1]}')")
            self.history.append(("action", action))
            
            # Observation
            observation = self.observe(action)
            print(f"Observation: {observation}")
            self.history.append(("observation", observation))
            
            # Final answer
            answer = f"Based on my search, {observation}"
            print(f"Answer: {answer}")
            
            return answer
    
    print("\n=== ReAct Loop Example ===")
    agent = SimpleReActAgent()
    agent.run("What is the capital of France?")
    agent.run("What is the population of Paris?")


# Example 4: Tree-of-Thought Exploration
def tree_of_thought_example():
    """Demonstrates ToT with multiple reasoning paths."""
    
    class TreeNode:
        def __init__(self, content, score=0):
            self.content = content
            self.score = score
            self.children = []
    
    def explore_tree():
        """Explore multiple reasoning paths."""
        # Root problem
        root = TreeNode("Solve: Optimize delivery route for 5 locations")
        
        # Branch 1: Nearest neighbor approach
        branch1 = TreeNode("Approach 1: Visit nearest unvisited location", score=7)
        branch1.children = [
            TreeNode("Pro: Simple to implement", score=8),
            TreeNode("Con: May not be globally optimal", score=6)
        ]
        
        # Branch 2: Divide and conquer
        branch2 = TreeNode("Approach 2: Divide into regions", score=8)
        branch2.children = [
            TreeNode("Pro: Reduces problem complexity", score=9),
            TreeNode("Pro: Parallelizable", score=9)
        ]
        
        # Branch 3: Dynamic programming
        branch3 = TreeNode("Approach 3: Dynamic programming", score=6)
        branch3.children = [
            TreeNode("Pro: Guaranteed optimal", score=10),
            TreeNode("Con: High computational cost", score=4)
        ]
        
        root.children = [branch1, branch2, branch3]
        
        return root
    
    def evaluate_paths(node, depth=0):
        """Evaluate and display reasoning paths."""
        indent = "  " * depth
        print(f"{indent}{node.content} [score: {node.score}]")
        for child in node.children:
            evaluate_paths(child, depth + 1)
    
    print("\n=== Tree-of-Thought Example ===")
    tree = explore_tree()
    evaluate_paths(tree)
    
    # Select best path
    best_branch = max(tree.children, key=lambda x: x.score)
    print(f"\nBest approach: {best_branch.content}")


# Example 5: Program-Aided Language Model (PALMs) Pattern
def palms_example():
    """Demonstrates PALMs with code generation and execution."""
    
    def generate_code(problem):
        """Simulate code generation for problem."""
        if "factorial" in problem.lower():
            return """
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

result = factorial(5)
"""
        elif "fibonacci" in problem.lower():
            return """
def fibonacci(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

result = fibonacci(10)
"""
        return "# Code generation failed"
    
    def execute_code(code):
        """Execute generated code safely."""
        local_vars = {}
        try:
            exec(code, {}, local_vars)
            return local_vars.get('result', 'No result')
        except Exception as e:
            return f"Error: {e}"
    
    def explain_result(problem, code, result):
        """Generate natural language explanation."""
        return f"For '{problem}', I generated code and executed it. Result: {result}"
    
    print("\n=== PALMs Example ===")
    
    # Example 1: Factorial
    problem1 = "Calculate factorial of 5"
    code1 = generate_code(problem1)
    result1 = execute_code(code1)
    explanation1 = explain_result(problem1, code1, result1)
    
    print(f"Problem: {problem1}")
    print(f"Generated code: {code1.strip()}")
    print(f"Result: {result1}")
    print(f"Explanation: {explanation1}")
    
    # Example 2: Fibonacci
    problem2 = "Calculate 10th Fibonacci number"
    code2 = generate_code(problem2)
    result2 = execute_code(code2)
    explanation2 = explain_result(problem2, code2, result2)
    
    print(f"\nProblem: {problem2}")
    print(f"Generated code: {code2.strip()}")
    print(f"Result: {result2}")
    print(f"Explanation: {explanation2}")


# Example 6: Scaling Inference Law Demonstration
def scaling_inference_example():
    """Demonstrates inference time vs quality trade-off."""
    
    def solve_with_budget(problem, thinking_budget):
        """Solve problem with different thinking budgets."""
        if thinking_budget == "low":
            # Quick single-pass answer
            return {
                "approach": "Direct answer",
                "steps": 1,
                "quality": 6,
                "answer": "Quick approximation"
            }
        elif thinking_budget == "medium":
            # CoT reasoning
            return {
                "approach": "Chain-of-Thought",
                "steps": 5,
                "quality": 8,
                "answer": "Reasoned solution with steps"
            }
        else:  # high
            # ToT exploration
            return {
                "approach": "Tree-of-Thought",
                "steps": 15,
                "quality": 9,
                "answer": "Explored multiple paths, best solution"
            }
    
    print("\n=== Scaling Inference Law Example ===")
    problem = "Complex optimization problem"
    
    for budget in ["low", "medium", "high"]:
        result = solve_with_budget(problem, budget)
        print(f"\nBudget: {budget}")
        print(f"  Approach: {result['approach']}")
        print(f"  Steps: {result['steps']}")
        print(f"  Quality: {result['quality']}/10")
        print(f"  Answer: {result['answer']}")


# Main execution
if __name__ == "__main__":
    chain_of_thought_example()
    self_correction_example()
    react_loop_example()
    tree_of_thought_example()
    palms_example()
    scaling_inference_example()
