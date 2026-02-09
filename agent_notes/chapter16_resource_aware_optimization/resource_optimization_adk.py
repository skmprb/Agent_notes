# Resource-Aware Optimization - Google ADK Example
# Minimal implementation with Gemini models and routing

from google import genai
import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Example 1: Different Agents with Different Models
print("Example 1: Model-Specific Agents")

# Fast, cheap agent
flash_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    name="flash_agent",
    instruction="You are a fast assistant for simple queries. Be concise."
)

# Powerful, expensive agent
pro_agent = client.agentic.agents.create(
    model="gemini-2.5-pro",  # Placeholder - use actual model name
    name="pro_agent",
    instruction="You are an expert assistant for complex analysis. Be thorough."
)

print(f"Flash Agent: {flash_agent.name} (model: gemini-2.0-flash-exp)")
print(f"Pro Agent: {pro_agent.name} (model: gemini-2.5-pro)")

# Example 2: Router Agent Pattern
print("\n" + "="*50)
print("Example 2: Router Agent")

router_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",  # Use fast model for routing
    name="router",
    instruction="""You are a router that classifies queries.

Classify as:
- simple: Direct factual questions
- complex: Analysis, reasoning, multi-step problems

Respond with only: simple or complex"""
)

def route_query(query: str) -> str:
    """Route query to appropriate agent."""
    # Classify
    classification = router_agent.generate_content(query).text.strip().lower()
    
    # Route
    if "simple" in classification:
        agent = flash_agent
        model_type = "Flash (cheap/fast)"
    else:
        agent = pro_agent
        model_type = "Pro (expensive/powerful)"
    
    print(f"\nQuery: {query}")
    print(f"Classification: {classification}")
    print(f"Routed to: {model_type}")
    
    # Execute
    response = agent.generate_content(query)
    return response.text

# Test routing
queries = [
    "What is 2+2?",
    "Analyze the economic implications of AI on global markets"
]

for query in queries:
    result = route_query(query)
    print(f"Response: {result[:100]}...\n")

# Example 3: Budget-Aware Agent (Conceptual)
print("="*50)
print("Example 3: Budget-Aware Pattern")

budget_aware_pattern = """
Conceptual Budget-Aware Agent:

class BudgetAwareADKAgent:
    def __init__(self, budget: float):
        self.budget = budget
        self.spent = 0.0
        self.flash_cost = 0.001  # per request
        self.pro_cost = 0.03     # per request
        
        self.flash_agent = create_agent(model="gemini-2.0-flash-exp")
        self.pro_agent = create_agent(model="gemini-2.5-pro")
    
    def execute(self, query: str):
        # Check budget
        if self.spent >= self.budget:
            return "Budget exceeded"
        
        # Classify complexity
        complexity = classify(query)
        
        # Select model based on budget
        if complexity == "simple" or (self.budget - self.spent) < self.pro_cost:
            agent = self.flash_agent
            cost = self.flash_cost
        else:
            agent = self.pro_agent
            cost = self.pro_cost
        
        # Execute
        response = agent.generate_content(query)
        self.spent += cost
        
        return response.text
"""

print(budget_aware_pattern)

# Example 4: Fallback Pattern with ADK
print("\n" + "="*50)
print("Example 4: Fallback Pattern")

def execute_with_fallback(query: str) -> dict:
    """Try pro agent, fallback to flash if needed."""
    try:
        print("Trying Pro agent...")
        response = pro_agent.generate_content(query)
        return {
            "model": "Pro",
            "response": response.text,
            "fallback_used": False
        }
    except Exception as e:
        print(f"Pro failed: {e}")
        print("Falling back to Flash agent...")
        response = flash_agent.generate_content(query)
        return {
            "model": "Flash",
            "response": response.text,
            "fallback_used": True
        }

result = execute_with_fallback("What is machine learning?")
print(f"\nModel used: {result['model']}")
print(f"Fallback used: {result['fallback_used']}")
print(f"Response: {result['response'][:100]}...")

# Example 5: Critique Agent for ADK
print("\n" + "="*50)
print("Example 5: Critique Agent")

critique_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    name="critic",
    instruction="""You are a quality evaluator.

Evaluate responses for:
1. Accuracy
2. Completeness
3. Appropriateness of model used

Format:
QUALITY: [1-5]
MODEL_APPROPRIATE: [yes/no]
FEEDBACK: [brief feedback]"""
)

def evaluate_response(query: str, response: str, model_used: str) -> str:
    """Evaluate response quality."""
    eval_prompt = f"""Query: {query}
Model: {model_used}
Response: {response}

Evaluate this response."""
    
    critique = critique_agent.generate_content(eval_prompt)
    return critique.text

# Test critique
query = "What is 2+2?"
response = "The answer is 4."
model = "Pro"  # Expensive model for simple query

critique = evaluate_response(query, response, model)
print(f"\nQuery: {query}")
print(f"Model: {model}")
print(f"Critique:\n{critique}")

# Example 6: Multi-Agent Hierarchical Pattern
print("\n" + "="*50)
print("Example 6: Hierarchical Resource Optimization")

hierarchical_pattern = """
Hierarchical Pattern for Travel Planner:

1. High-Level Planning (Pro Model):
   - Understand complex user request
   - Break down into multi-step itinerary
   - Make logical decisions
   - Requires deep reasoning

2. Task Execution (Flash Model):
   - Look up flight prices
   - Check hotel availability
   - Find restaurant reviews
   - Simple, repetitive queries

Example:
User: "Plan a 3-day trip to Paris with museums and fine dining"

Pro Agent (Planning):
- Day 1: Louvre + dinner at Le Jules Verne
- Day 2: Musée d'Orsay + dinner at L'Ambroisie
- Day 3: Versailles + dinner at Le Cinq

Flash Agent (Execution):
- Query: "Louvre opening hours" → Fast lookup
- Query: "Le Jules Verne reservations" → Fast lookup
- Query: "Versailles ticket prices" → Fast lookup

Result: Complex planning with Pro, simple lookups with Flash
Cost Savings: 70% compared to using Pro for everything
"""

print(hierarchical_pattern)

# Example 7: Resource Monitoring Pattern
print("\n" + "="*50)
print("Example 7: Resource Monitoring")

monitoring_pattern = """
Resource Monitoring for ADK Agents:

class ADKResourceMonitor:
    def __init__(self):
        self.flash_calls = 0
        self.pro_calls = 0
        self.flash_cost = 0.0
        self.pro_cost = 0.0
    
    def record_call(self, model: str, cost: float):
        if "flash" in model.lower():
            self.flash_calls += 1
            self.flash_cost += cost
        else:
            self.pro_calls += 1
            self.pro_cost += cost
    
    def report(self):
        total_calls = self.flash_calls + self.pro_calls
        total_cost = self.flash_cost + self.pro_cost
        
        print(f"Total Calls: {total_calls}")
        print(f"Flash: {self.flash_calls} ({self.flash_calls/total_calls*100:.1f}%)")
        print(f"Pro: {self.pro_calls} ({self.pro_calls/total_calls*100:.1f}%)")
        print(f"Total Cost: ${total_cost:.4f}")
        print(f"Avg Cost: ${total_cost/total_calls:.4f}")

Usage:
monitor = ADKResourceMonitor()

for query in queries:
    model, cost = execute_with_monitoring(query)
    monitor.record_call(model, cost)

monitor.report()
"""

print(monitoring_pattern)
