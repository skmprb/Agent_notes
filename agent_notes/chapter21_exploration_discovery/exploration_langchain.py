"""
Chapter 21: Exploration and Discovery - LangChain Implementation
Minimal examples using LangChain for research and discovery agents.
"""

from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.schema import HumanMessage, SystemMessage
from typing import List, Dict
import random

# ============================================================================
# Example 1: Research Discovery Agent with Tools
# ============================================================================

def literature_search_tool(query: str) -> str:
    """Search academic literature for relevant papers."""
    # Simulated literature search
    papers = [
        f"Paper 1: Novel approaches to {query}",
        f"Paper 2: Recent advances in {query}",
        f"Paper 3: Systematic review of {query}"
    ]
    return "\n".join(papers)

def hypothesis_generator_tool(context: str) -> str:
    """Generate novel hypotheses based on context."""
    # Simulated hypothesis generation
    hypotheses = [
        f"H1: Apply transfer learning to {context}",
        f"H2: Combine multi-modal approaches for {context}",
        f"H3: Use ensemble methods to improve {context}"
    ]
    return "\n".join(hypotheses)

def novelty_checker_tool(hypothesis: str) -> str:
    """Check if hypothesis is novel."""
    # Simulated novelty check
    novelty_score = random.uniform(0.5, 1.0)
    return f"Novelty score: {novelty_score:.2f} - {'Novel' if novelty_score > 0.7 else 'Not novel'}"

def experiment_designer_tool(hypothesis: str) -> str:
    """Design experiment to test hypothesis."""
    return f"""Experimental Design for: {hypothesis}
    
1. Dataset: Collect relevant data
2. Methodology: Implement proposed approach
3. Baseline: Compare against existing methods
4. Metrics: Accuracy, efficiency, robustness
5. Validation: Cross-validation and testing"""

# Create tools
tools = [
    Tool(
        name="LiteratureSearch",
        func=literature_search_tool,
        description="Search academic literature for papers on a topic"
    ),
    Tool(
        name="HypothesisGenerator",
        func=hypothesis_generator_tool,
        description="Generate novel hypotheses based on research context"
    ),
    Tool(
        name="NoveltyChecker",
        func=novelty_checker_tool,
        description="Check if a hypothesis is novel and not already explored"
    ),
    Tool(
        name="ExperimentDesigner",
        func=experiment_designer_tool,
        description="Design an experiment to test a hypothesis"
    )
]

# Create prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a research discovery agent. Your goal is to:
1. Search literature to understand the current state
2. Generate novel hypotheses
3. Check novelty of hypotheses
4. Design experiments for promising hypotheses

Be systematic and thorough in your exploration."""),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad")
])

# Create agent
llm = ChatOpenAI(model="gpt-4", temperature=0.7)
agent = create_openai_functions_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# Usage
result = agent_executor.invoke({
    "input": "Discover novel approaches to protein structure prediction"
})
print(f"\nDiscovery Result:\n{result['output']}")


# ============================================================================
# Example 2: Multi-Hypothesis Explorer
# ============================================================================

class HypothesisExplorer:
    """Explore multiple hypotheses in parallel."""
    
    def __init__(self, llm):
        self.llm = llm
        self.explored = []
        
    def generate_hypotheses(self, research_goal: str, n: int = 5) -> List[str]:
        """Generate multiple hypotheses for a research goal."""
        prompt = f"""Generate {n} novel, testable hypotheses for:
Research Goal: {research_goal}

Each hypothesis should be:
- Specific and concrete
- Testable through experimentation
- Novel (not obvious from existing work)

Return as numbered list."""
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        
        # Parse hypotheses (simplified)
        lines = response.content.split('\n')
        hypotheses = [line.strip() for line in lines if line.strip() and line[0].isdigit()]
        
        return hypotheses[:n]
    
    def evaluate_hypothesis(self, hypothesis: str) -> Dict[str, float]:
        """Evaluate a single hypothesis."""
        prompt = f"""Evaluate this hypothesis on a scale of 0-1:
Hypothesis: {hypothesis}

Provide scores for:
1. Novelty (how new/original)
2. Feasibility (can it be tested)
3. Impact (potential significance)
4. Clarity (how well-defined)

Return as: novelty=X, feasibility=Y, impact=Z, clarity=W"""
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        
        # Parse scores (simplified)
        scores = {
            "novelty": random.uniform(0.5, 1.0),
            "feasibility": random.uniform(0.5, 1.0),
            "impact": random.uniform(0.5, 1.0),
            "clarity": random.uniform(0.5, 1.0)
        }
        
        return scores
    
    def explore(self, research_goal: str) -> List[Dict]:
        """Full exploration cycle."""
        print(f"Exploring: {research_goal}\n")
        
        # Generate hypotheses
        hypotheses = self.generate_hypotheses(research_goal, n=3)
        print(f"Generated {len(hypotheses)} hypotheses:\n")
        
        # Evaluate each
        results = []
        for i, h in enumerate(hypotheses, 1):
            print(f"{i}. {h}")
            scores = self.evaluate_hypothesis(h)
            avg_score = sum(scores.values()) / len(scores)
            
            results.append({
                "hypothesis": h,
                "scores": scores,
                "average": avg_score
            })
            
            print(f"   Average Score: {avg_score:.2f}\n")
        
        # Sort by average score
        results.sort(key=lambda x: x["average"], reverse=True)
        
        return results

# Usage
llm = ChatOpenAI(model="gpt-4", temperature=0.8)
explorer = HypothesisExplorer(llm)
results = explorer.explore("Novel cancer immunotherapy approaches")

print("\nTop Hypothesis:")
print(f"{results[0]['hypothesis']}")
print(f"Score: {results[0]['average']:.2f}")


# ============================================================================
# Example 3: Iterative Discovery with Refinement
# ============================================================================

class IterativeDiscoveryAgent:
    """Iteratively refine discoveries through multiple rounds."""
    
    def __init__(self, llm, max_iterations=3):
        self.llm = llm
        self.max_iterations = max_iterations
        self.history = []
        
    def discovery_round(self, goal: str, previous_findings: str = "") -> str:
        """Single round of discovery."""
        context = f"Previous findings:\n{previous_findings}\n\n" if previous_findings else ""
        
        prompt = f"""{context}Research Goal: {goal}

Based on the above, generate:
1. New insights or hypotheses
2. Unexplored directions
3. Potential breakthroughs

Focus on areas not yet covered."""
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        return response.content
    
    def run_discovery(self, goal: str) -> List[str]:
        """Run iterative discovery process."""
        findings = ""
        
        for i in range(self.max_iterations):
            print(f"\n{'='*60}")
            print(f"Discovery Round {i+1}")
            print('='*60)
            
            new_findings = self.discovery_round(goal, findings)
            self.history.append(new_findings)
            
            print(new_findings)
            
            # Accumulate findings
            findings += f"\n\nRound {i+1}:\n{new_findings}"
        
        return self.history
    
    def synthesize(self) -> str:
        """Synthesize all discoveries."""
        all_findings = "\n\n".join(self.history)
        
        prompt = f"""Synthesize these research findings into key insights:

{all_findings}

Provide:
1. Top 3 most promising directions
2. Novel connections discovered
3. Recommended next steps"""
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        return response.content

# Usage
llm = ChatOpenAI(model="gpt-4", temperature=0.7)
discovery_agent = IterativeDiscoveryAgent(llm, max_iterations=3)

findings = discovery_agent.run_discovery("Quantum computing applications in drug discovery")

print("\n" + "="*60)
print("SYNTHESIS")
print("="*60)
synthesis = discovery_agent.synthesize()
print(synthesis)


# ============================================================================
# Example 4: Exploration Strategy Selector
# ============================================================================

class ExplorationStrategySelector:
    """Select exploration strategy based on context."""
    
    def __init__(self, llm):
        self.llm = llm
        self.strategies = {
            "broad": "Explore widely across many possibilities",
            "deep": "Dive deep into a specific direction",
            "random": "Random exploration for serendipity",
            "guided": "Follow promising leads systematically"
        }
    
    def select_strategy(self, context: Dict) -> str:
        """Select best exploration strategy."""
        prompt = f"""Given this research context:
- Goal: {context.get('goal', 'Unknown')}
- Stage: {context.get('stage', 'early')}
- Resources: {context.get('resources', 'limited')}
- Time: {context.get('time', 'moderate')}

Which exploration strategy is best?
Options: {', '.join(self.strategies.keys())}

Respond with just the strategy name."""
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        strategy = response.content.strip().lower()
        
        # Default to broad if unclear
        if strategy not in self.strategies:
            strategy = "broad"
        
        return strategy
    
    def execute_strategy(self, strategy: str, goal: str) -> str:
        """Execute selected exploration strategy."""
        strategy_desc = self.strategies[strategy]
        
        prompt = f"""Using a {strategy} exploration strategy ({strategy_desc}):

Research Goal: {goal}

Generate exploration plan and initial findings."""
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        return response.content

# Usage
llm = ChatOpenAI(model="gpt-4", temperature=0.7)
selector = ExplorationStrategySelector(llm)

context = {
    "goal": "Novel materials for energy storage",
    "stage": "early",
    "resources": "moderate",
    "time": "6 months"
}

strategy = selector.select_strategy(context)
print(f"Selected Strategy: {strategy}")
print(f"Description: {selector.strategies[strategy]}\n")

results = selector.execute_strategy(strategy, context["goal"])
print(f"Exploration Results:\n{results}")


# ============================================================================
# Example 5: Collaborative Discovery Team (LangGraph)
# ============================================================================

from langgraph.graph import Graph, END

class DiscoveryTeam:
    """Multi-agent discovery team using LangGraph."""
    
    def __init__(self, llm):
        self.llm = llm
        self.graph = self.build_graph()
        
    def generator_node(self, state: Dict) -> Dict:
        """Generate hypotheses."""
        prompt = f"Generate 3 hypotheses for: {state['goal']}"
        response = self.llm.invoke([HumanMessage(content=prompt)])
        state['hypotheses'] = response.content
        return state
    
    def critic_node(self, state: Dict) -> Dict:
        """Critique hypotheses."""
        prompt = f"Critically evaluate these hypotheses:\n{state['hypotheses']}"
        response = self.llm.invoke([HumanMessage(content=prompt)])
        state['critique'] = response.content
        return state
    
    def refiner_node(self, state: Dict) -> Dict:
        """Refine based on critique."""
        prompt = f"""Original hypotheses:\n{state['hypotheses']}

Critique:\n{state['critique']}

Refine the hypotheses based on the critique."""
        response = self.llm.invoke([HumanMessage(content=prompt)])
        state['refined'] = response.content
        return state
    
    def build_graph(self) -> Graph:
        """Build discovery workflow graph."""
        workflow = Graph()
        
        workflow.add_node("generator", self.generator_node)
        workflow.add_node("critic", self.critic_node)
        workflow.add_node("refiner", self.refiner_node)
        
        workflow.add_edge("generator", "critic")
        workflow.add_edge("critic", "refiner")
        workflow.add_edge("refiner", END)
        
        workflow.set_entry_point("generator")
        
        return workflow.compile()
    
    def discover(self, goal: str) -> Dict:
        """Run discovery workflow."""
        initial_state = {"goal": goal}
        final_state = self.graph.invoke(initial_state)
        return final_state

# Usage (requires langgraph)
# llm = ChatOpenAI(model="gpt-4", temperature=0.7)
# team = DiscoveryTeam(llm)
# result = team.discover("Breakthrough approaches to climate change mitigation")
# print(f"Refined Hypotheses:\n{result['refined']}")


# ============================================================================
# Example 6: Novelty-Driven Explorer
# ============================================================================

class NoveltyDrivenExplorer:
    """Prioritize exploration of novel directions."""
    
    def __init__(self, llm):
        self.llm = llm
        self.explored_concepts = set()
        
    def extract_concepts(self, text: str) -> List[str]:
        """Extract key concepts from text."""
        prompt = f"""Extract 3-5 key concepts from this text:

{text}

Return as comma-separated list."""
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        concepts = [c.strip() for c in response.content.split(',')]
        return concepts
    
    def compute_novelty(self, concepts: List[str]) -> float:
        """Compute novelty score based on unexplored concepts."""
        if not self.explored_concepts:
            return 1.0
        
        new_concepts = set(concepts) - self.explored_concepts
        return len(new_concepts) / len(concepts) if concepts else 0.0
    
    def explore_novel_direction(self, goal: str, avoid_concepts: List[str] = None) -> str:
        """Explore in novel direction."""
        avoid_str = f"\nAvoid these already-explored concepts: {', '.join(avoid_concepts)}" if avoid_concepts else ""
        
        prompt = f"""Research Goal: {goal}{avoid_str}

Generate a novel research direction that explores new concepts and approaches."""
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        
        # Track explored concepts
        new_concepts = self.extract_concepts(response.content)
        self.explored_concepts.update(new_concepts)
        
        return response.content
    
    def multi_round_exploration(self, goal: str, rounds: int = 3) -> List[Dict]:
        """Multiple rounds of novelty-driven exploration."""
        results = []
        
        for i in range(rounds):
            print(f"\nRound {i+1}:")
            
            direction = self.explore_novel_direction(
                goal,
                avoid_concepts=list(self.explored_concepts)
            )
            
            concepts = self.extract_concepts(direction)
            novelty = self.compute_novelty(concepts)
            
            results.append({
                "round": i+1,
                "direction": direction,
                "concepts": concepts,
                "novelty": novelty
            })
            
            print(f"Novelty Score: {novelty:.2f}")
            print(f"New Concepts: {', '.join(concepts)}")
        
        return results

# Usage
llm = ChatOpenAI(model="gpt-4", temperature=0.9)  # Higher temp for creativity
explorer = NoveltyDrivenExplorer(llm)

results = explorer.multi_round_exploration(
    "Artificial general intelligence architectures",
    rounds=3
)

print("\n" + "="*60)
print("EXPLORATION SUMMARY")
print("="*60)
for r in results:
    print(f"\nRound {r['round']} (Novelty: {r['novelty']:.2f}):")
    print(f"Concepts: {', '.join(r['concepts'])}")
