# Resource-Aware Optimization - OpenAI Example
# Minimal implementation with OpenAI models and routing

from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Example 1: LLM-Based Query Classification
def classify_query(query: str) -> str:
    """Use LLM to classify query complexity."""
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",  # Use cheap model for classification
        messages=[
            {
                "role": "system",
                "content": """Classify queries as: simple, reasoning, or search.

simple: Direct factual questions
reasoning: Logic, math, multi-step inference
search: Current events, recent data

Respond with only one word."""
            },
            {"role": "user", "content": query}
        ],
        temperature=0
    )
    
    return response.choices[0].message.content.strip().lower()

print("Example 1: LLM-Based Classification")

queries = [
    "What is 2+2?",
    "Explain quantum entanglement and its implications",
    "What happened in tech news today?"
]

for query in queries:
    classification = classify_query(query)
    print(f"\nQuery: {query}")
    print(f"Classification: {classification}")

# Example 2: Resource-Aware Router
class OpenAIRouter:
    """Route queries to appropriate OpenAI models."""
    def __init__(self):
        self.model_map = {
            "simple": "gpt-3.5-turbo",
            "reasoning": "gpt-4",
            "search": "gpt-4"  # Would use with web search tool
        }
        self.costs = {
            "gpt-3.5-turbo": 0.001,
            "gpt-4": 0.03,
            "gpt-4o-mini": 0.01
        }
    
    def route_and_execute(self, query: str) -> dict:
        """Classify and execute with appropriate model."""
        # Classify
        classification = classify_query(query)
        model = self.model_map[classification]
        
        print(f"\nRouting to: {model} (classification: {classification})")
        
        # Execute
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": query}],
            temperature=0.7
        )
        
        return {
            "classification": classification,
            "model": model,
            "response": response.choices[0].message.content,
            "cost": self.costs[model]
        }

print("\n" + "="*50)
print("Example 2: Resource-Aware Router")

router = OpenAIRouter()

query = "What is the capital of France?"
result = router.route_and_execute(query)
print(f"Response: {result['response']}")
print(f"Cost: ${result['cost']:.4f}")

# Example 3: Budget-Aware Execution
class BudgetAwareAgent:
    """Execute queries within budget."""
    def __init__(self, budget: float):
        self.budget = budget
        self.spent = 0.0
        self.router = OpenAIRouter()
    
    def execute(self, query: str) -> dict:
        """Execute with budget check."""
        if self.spent >= self.budget:
            return {
                "error": "Budget exceeded",
                "spent": self.spent,
                "budget": self.budget
            }
        
        # Get routing decision
        classification = classify_query(query)
        model = self.router.model_map[classification]
        cost = self.router.costs[model]
        
        # Check if can afford
        if self.spent + cost > self.budget:
            # Downgrade to cheapest model
            model = "gpt-3.5-turbo"
            cost = self.router.costs[model]
            print(f"⚠️ Budget constraint: downgraded to {model}")
        
        # Execute
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": query}],
            temperature=0.7
        )
        
        self.spent += cost
        
        return {
            "model": model,
            "response": response.choices[0].message.content,
            "cost": cost,
            "spent": self.spent,
            "remaining": self.budget - self.spent
        }

print("\n" + "="*50)
print("Example 3: Budget-Aware Execution")

agent = BudgetAwareAgent(budget=0.05)

test_queries = [
    "Simple question: What is Python?",
    "Complex: Analyze the philosophical implications of AI consciousness",
    "Another complex query about quantum mechanics"
]

for query in test_queries:
    print(f"\nQuery: {query[:50]}...")
    result = agent.execute(query)
    if "error" not in result:
        print(f"Model: {result['model']}, Cost: ${result['cost']:.4f}")
        print(f"Budget: ${result['spent']:.4f}/${agent.budget}")
    else:
        print(f"Error: {result['error']}")

# Example 4: Fallback with OpenAI
def execute_with_fallback(query: str, models: list) -> dict:
    """Try models in order until success."""
    for model in models:
        try:
            print(f"Trying {model}...")
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": query}],
                temperature=0.7,
                timeout=5  # Short timeout
            )
            print(f"✓ Success with {model}")
            return {
                "model": model,
                "response": response.choices[0].message.content
            }
        except Exception as e:
            print(f"✗ {model} failed: {str(e)[:50]}")
            continue
    
    return {"error": "All models failed"}

print("\n" + "="*50)
print("Example 4: Fallback Chain")

fallback_models = ["gpt-4", "gpt-4o-mini", "gpt-3.5-turbo"]
result = execute_with_fallback("What is AI?", fallback_models)

if "error" not in result:
    print(f"\nFinal model: {result['model']}")
    print(f"Response: {result['response'][:100]}...")

# Example 5: Critique Agent
def critique_response(query: str, response: str, model: str) -> dict:
    """Evaluate response quality."""
    critique_prompt = f"""Evaluate this response:

Query: {query}
Model: {model}
Response: {response}

Rate quality (1-5) and suggest if a different model should have been used.
Format: RATING: X, SUGGESTION: model_name or "appropriate"
"""
    
    critique = client.chat.completions.create(
        model="gpt-3.5-turbo",  # Use cheap model for critique
        messages=[{"role": "user", "content": critique_prompt}],
        temperature=0
    )
    
    return {"critique": critique.choices[0].message.content}

print("\n" + "="*50)
print("Example 5: Critique Agent")

query = "What is 2+2?"
response = "The answer is 4."
model = "gpt-4"  # Expensive model for simple query

critique = critique_response(query, response, model)
print(f"\nQuery: {query}")
print(f"Model used: {model}")
print(f"Critique: {critique['critique']}")
