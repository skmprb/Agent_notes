# Resource-Aware Optimization - Python Example
# Minimal implementation of router, fallback, and resource tracking

from typing import Dict, List
import time

# Example 1: Simple Rule-Based Router
class SimpleRouter:
    """Route queries based on complexity."""
    def __init__(self):
        self.models = {
            "simple": "gpt-3.5-turbo",
            "medium": "gpt-4o-mini",
            "complex": "gpt-4"
        }
    
    def classify(self, query: str) -> str:
        """Classify query complexity by word count."""
        word_count = len(query.split())
        
        if word_count < 10:
            return "simple"
        elif word_count < 30:
            return "medium"
        else:
            return "complex"
    
    def route(self, query: str) -> str:
        """Route to appropriate model."""
        complexity = self.classify(query)
        model = self.models[complexity]
        print(f"Query complexity: {complexity} → Model: {model}")
        return model

print("Example 1: Simple Rule-Based Router")
router = SimpleRouter()

queries = [
    "What is 2+2?",
    "Explain the concept of machine learning in simple terms",
    "Analyze the economic implications of artificial intelligence on global labor markets and provide recommendations"
]

for query in queries:
    print(f"\nQuery: {query[:50]}...")
    router.route(query)

# Example 2: Resource-Aware Execution with Budget
class ResourceAwareAgent:
    """Execute queries within budget constraints."""
    def __init__(self, budget: float):
        self.budget = budget
        self.spent = 0.0
        self.costs = {
            "gpt-3.5-turbo": 0.001,
            "gpt-4o-mini": 0.01,
            "gpt-4": 0.03
        }
        self.router = SimpleRouter()
    
    def execute(self, query: str) -> Dict:
        """Execute query with budget awareness."""
        # Check budget
        if self.spent >= self.budget:
            return {
                "response": "Budget exceeded",
                "model": "none",
                "cost": 0
            }
        
        # Route to model
        model = self.router.route(query)
        cost = self.costs[model]
        
        # Check if can afford
        if self.spent + cost > self.budget:
            # Downgrade to cheaper model
            model = "gpt-3.5-turbo"
            cost = self.costs[model]
            print(f"⚠️ Downgraded to {model} due to budget")
        
        # Simulate execution
        response = f"Response from {model}"
        self.spent += cost
        
        return {
            "response": response,
            "model": model,
            "cost": cost,
            "spent": self.spent,
            "remaining": self.budget - self.spent
        }

print("\n" + "="*50)
print("Example 2: Resource-Aware Execution")

agent = ResourceAwareAgent(budget=0.05)

for query in queries:
    print(f"\nQuery: {query[:40]}...")
    result = agent.execute(query)
    print(f"Model: {result['model']}, Cost: ${result['cost']:.4f}")
    print(f"Budget: ${result['spent']:.4f}/${agent.budget} (${result['remaining']:.4f} remaining)")

# Example 3: Fallback Chain
class FallbackExecutor:
    """Execute with fallback chain."""
    def __init__(self):
        self.fallback_chain = ["gpt-4", "gpt-4o-mini", "gpt-3.5-turbo"]
        self.failure_rate = {"gpt-4": 0.3, "gpt-4o-mini": 0.1, "gpt-3.5-turbo": 0.0}
    
    def try_model(self, model: str, query: str) -> Dict:
        """Simulate model execution with potential failure."""
        import random
        
        # Simulate failure
        if random.random() < self.failure_rate[model]:
            raise Exception(f"{model} unavailable")
        
        return {"response": f"Success from {model}", "model": model}
    
    def execute_with_fallback(self, query: str) -> Dict:
        """Try models in fallback chain."""
        for model in self.fallback_chain:
            try:
                print(f"Trying {model}...")
                result = self.try_model(model, query)
                print(f"✓ Success with {model}")
                return result
            except Exception as e:
                print(f"✗ {model} failed: {e}")
                continue
        
        return {"response": "All models failed", "model": "none"}

print("\n" + "="*50)
print("Example 3: Fallback Chain")

executor = FallbackExecutor()
result = executor.execute_with_fallback("Test query")
print(f"\nFinal result: {result}")

# Example 4: Context Pruning
class ContextManager:
    """Manage conversation context to reduce costs."""
    def __init__(self, max_tokens: int = 100):
        self.max_tokens = max_tokens
        self.messages = []
    
    def add_message(self, role: str, content: str):
        """Add message to context."""
        self.messages.append({"role": role, "content": content})
        self.prune()
    
    def prune(self):
        """Keep only recent messages within token limit."""
        # Simplified: count words as proxy for tokens
        total_tokens = sum(len(m["content"].split()) for m in self.messages)
        
        while total_tokens > self.max_tokens and len(self.messages) > 1:
            removed = self.messages.pop(0)
            print(f"Pruned message: {removed['content'][:30]}...")
            total_tokens = sum(len(m["content"].split()) for m in self.messages)
    
    def get_context(self) -> List[Dict]:
        """Get current context."""
        return self.messages

print("\n" + "="*50)
print("Example 4: Context Pruning")

context = ContextManager(max_tokens=50)

messages = [
    ("user", "This is a very long message that takes up many tokens in the context window"),
    ("assistant", "Here is a detailed response that also uses many tokens"),
    ("user", "Another long question with lots of words"),
    ("assistant", "Short reply"),
    ("user", "Final question")
]

for role, content in messages:
    print(f"\nAdding: {role}: {content[:40]}...")
    context.add_message(role, content)
    print(f"Context size: {len(context.get_context())} messages")

# Example 5: Resource Monitor
class ResourceMonitor:
    """Monitor resource usage."""
    def __init__(self):
        self.calls = 0
        self.total_cost = 0.0
        self.total_latency = 0.0
        self.model_usage = {}
    
    def record(self, model: str, cost: float, latency: float):
        """Record resource usage."""
        self.calls += 1
        self.total_cost += cost
        self.total_latency += latency
        self.model_usage[model] = self.model_usage.get(model, 0) + 1
    
    def report(self):
        """Generate usage report."""
        avg_latency = self.total_latency / self.calls if self.calls > 0 else 0
        
        print("\n" + "="*50)
        print("RESOURCE USAGE REPORT")
        print("="*50)
        print(f"Total Calls: {self.calls}")
        print(f"Total Cost: ${self.total_cost:.4f}")
        print(f"Avg Latency: {avg_latency:.2f}s")
        print(f"\nModel Usage:")
        for model, count in self.model_usage.items():
            pct = (count / self.calls) * 100
            print(f"  {model}: {count} calls ({pct:.1f}%)")

print("\n" + "="*50)
print("Example 5: Resource Monitor")

monitor = ResourceMonitor()

# Simulate some calls
monitor.record("gpt-3.5-turbo", 0.001, 0.5)
monitor.record("gpt-3.5-turbo", 0.001, 0.6)
monitor.record("gpt-4o-mini", 0.01, 1.2)
monitor.record("gpt-4", 0.03, 2.1)
monitor.record("gpt-3.5-turbo", 0.001, 0.4)

monitor.report()
