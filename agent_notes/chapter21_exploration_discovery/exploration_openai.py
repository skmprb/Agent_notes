"""
Chapter 21: Exploration and Discovery - OpenAI Implementation
Minimal examples using OpenAI API for discovery with reasoning models.
"""

from openai import OpenAI
import json
from typing import List, Dict
import random

client = OpenAI()

# ============================================================================
# Example 1: O1 Reasoning Model for Hypothesis Generation
# ============================================================================

def generate_hypotheses_with_reasoning(research_goal: str, n: int = 5) -> List[Dict]:
    """Use O1 model for deep reasoning in hypothesis generation."""
    
    prompt = f"""Research Goal: {research_goal}

Generate {n} novel, testable hypotheses that could advance this research area.

For each hypothesis:
1. State the hypothesis clearly
2. Explain the reasoning behind it
3. Identify what makes it novel
4. Describe how it could be tested
5. Assess potential impact

Think deeply about unexplored directions and non-obvious connections."""

    response = client.chat.completions.create(
        model="o1-preview",  # Reasoning model
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    return {
        "research_goal": research_goal,
        "hypotheses": response.choices[0].message.content,
        "reasoning_tokens": response.usage.completion_tokens
    }

# Usage
result = generate_hypotheses_with_reasoning(
    "Novel approaches to reversing cellular aging"
)
print("Hypotheses with Deep Reasoning:")
print(result["hypotheses"])
print(f"\nReasoning tokens used: {result['reasoning_tokens']}")


# ============================================================================
# Example 2: Multi-Round Discovery with GPT-4
# ============================================================================

class DiscoveryAgent:
    """Iterative discovery using GPT-4."""
    
    def __init__(self, model="gpt-4-turbo-preview"):
        self.model = model
        self.history = []
        
    def discovery_round(self, goal: str, previous_findings: List[str] = None) -> str:
        """Single round of discovery."""
        
        context = ""
        if previous_findings:
            context = "Previous findings:\n" + "\n".join(
                f"- Round {i+1}: {finding}" 
                for i, finding in enumerate(previous_findings)
            ) + "\n\n"
        
        prompt = f"""{context}Research Goal: {goal}

Generate new insights, hypotheses, or research directions.
Focus on areas not yet explored in previous rounds.
Be specific and actionable."""

        response = client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a creative research scientist exploring novel directions."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.8
        )
        
        finding = response.choices[0].message.content
        self.history.append(finding)
        return finding
    
    def run_discovery(self, goal: str, rounds: int = 3) -> List[str]:
        """Run multiple discovery rounds."""
        findings = []
        
        for i in range(rounds):
            print(f"\n{'='*60}")
            print(f"Discovery Round {i+1}")
            print('='*60)
            
            finding = self.discovery_round(goal, findings)
            findings.append(finding)
            print(finding)
        
        return findings
    
    def synthesize(self) -> str:
        """Synthesize all discoveries."""
        all_findings = "\n\n".join(
            f"Round {i+1}:\n{finding}"
            for i, finding in enumerate(self.history)
        )
        
        prompt = f"""Synthesize these research findings:

{all_findings}

Provide:
1. Top 3 most promising directions
2. Novel connections discovered
3. Recommended next steps
4. Potential breakthroughs identified"""

        response = client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a research synthesizer identifying key insights."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )
        
        return response.choices[0].message.content

# Usage
agent = DiscoveryAgent()
findings = agent.run_discovery(
    "Breakthrough methods for carbon capture and storage",
    rounds=3
)

print("\n" + "="*60)
print("SYNTHESIS")
print("="*60)
synthesis = agent.synthesize()
print(synthesis)


# ============================================================================
# Example 3: Structured Hypothesis Evaluation
# ============================================================================

def evaluate_hypothesis_structured(hypothesis: str) -> Dict:
    """Evaluate hypothesis with structured output."""
    
    prompt = f"""Evaluate this research hypothesis:

Hypothesis: {hypothesis}

Provide structured evaluation with scores (0-10) for:
- Novelty: How original and new is this idea?
- Feasibility: How practical is it to test?
- Impact: What's the potential significance?
- Clarity: How well-defined is it?
- Risk: What are the risks and challenges?

Also provide:
- Key strengths (3 points)
- Key weaknesses (3 points)
- Recommended next steps

Return as JSON."""

    response = client.chat.completions.create(
        model="gpt-4-turbo-preview",
        messages=[
            {"role": "system", "content": "You are a rigorous research evaluator. Return valid JSON."},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"},
        temperature=0.3
    )
    
    return json.loads(response.choices[0].message.content)

# Usage
hypothesis = "Use CRISPR gene editing to enhance photosynthesis efficiency in crops"
evaluation = evaluate_hypothesis_structured(hypothesis)

print("Hypothesis Evaluation:")
print(json.dumps(evaluation, indent=2))


# ============================================================================
# Example 4: Novelty Detection with Embeddings
# ============================================================================

class NoveltyDetector:
    """Detect novel hypotheses using embeddings."""
    
    def __init__(self):
        self.known_embeddings = []
        self.known_hypotheses = []
        
    def get_embedding(self, text: str) -> List[float]:
        """Get embedding for text."""
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return response.data[0].embedding
    
    def cosine_similarity(self, a: List[float], b: List[float]) -> float:
        """Compute cosine similarity."""
        dot_product = sum(x * y for x, y in zip(a, b))
        magnitude_a = sum(x * x for x in a) ** 0.5
        magnitude_b = sum(x * x for x in b) ** 0.5
        return dot_product / (magnitude_a * magnitude_b)
    
    def assess_novelty(self, hypothesis: str, threshold: float = 0.8) -> Dict:
        """Assess if hypothesis is novel."""
        
        if not self.known_embeddings:
            return {
                "is_novel": True,
                "novelty_score": 1.0,
                "most_similar": None,
                "similarity": 0.0
            }
        
        # Get embedding for new hypothesis
        new_embedding = self.get_embedding(hypothesis)
        
        # Compare to known hypotheses
        similarities = [
            self.cosine_similarity(new_embedding, known_emb)
            for known_emb in self.known_embeddings
        ]
        
        max_similarity = max(similarities)
        max_idx = similarities.index(max_similarity)
        
        is_novel = max_similarity < threshold
        
        return {
            "is_novel": is_novel,
            "novelty_score": 1.0 - max_similarity,
            "most_similar": self.known_hypotheses[max_idx],
            "similarity": max_similarity
        }
    
    def add_hypothesis(self, hypothesis: str):
        """Add hypothesis to knowledge base."""
        embedding = self.get_embedding(hypothesis)
        self.known_embeddings.append(embedding)
        self.known_hypotheses.append(hypothesis)

# Usage
detector = NoveltyDetector()

hypotheses = [
    "Use machine learning to predict protein structures",
    "Apply deep neural networks to protein folding prediction",  # Similar
    "Leverage quantum computing for drug molecule simulation",  # Novel
    "Use reinforcement learning for protein structure prediction"  # Somewhat similar
]

for h in hypotheses:
    result = detector.assess_novelty(h, threshold=0.85)
    print(f"\nHypothesis: {h}")
    print(f"Novel: {result['is_novel']}")
    print(f"Novelty Score: {result['novelty_score']:.3f}")
    if result['most_similar']:
        print(f"Most Similar: {result['most_similar']}")
        print(f"Similarity: {result['similarity']:.3f}")
    
    if result['is_novel']:
        detector.add_hypothesis(h)


# ============================================================================
# Example 5: Exploration Strategy with Function Calling
# ============================================================================

def select_exploration_strategy(context: Dict) -> str:
    """Select best exploration strategy using function calling."""
    
    tools = [
        {
            "type": "function",
            "function": {
                "name": "select_strategy",
                "description": "Select the best exploration strategy",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "strategy": {
                            "type": "string",
                            "enum": ["broad", "deep", "random", "guided"],
                            "description": "The exploration strategy to use"
                        },
                        "reasoning": {
                            "type": "string",
                            "description": "Explanation for why this strategy is best"
                        },
                        "expected_outcomes": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Expected outcomes from this strategy"
                        }
                    },
                    "required": ["strategy", "reasoning", "expected_outcomes"]
                }
            }
        }
    ]
    
    prompt = f"""Given this research context, select the best exploration strategy:

Goal: {context['goal']}
Stage: {context['stage']}
Resources: {context['resources']}
Time: {context['time']}
Risk Tolerance: {context['risk_tolerance']}

Strategies:
- broad: Explore widely across many possibilities
- deep: Dive deep into specific direction
- random: Random exploration for serendipity
- guided: Follow promising leads systematically"""

    response = client.chat.completions.create(
        model="gpt-4-turbo-preview",
        messages=[{"role": "user", "content": prompt}],
        tools=tools,
        tool_choice={"type": "function", "function": {"name": "select_strategy"}}
    )
    
    tool_call = response.choices[0].message.tool_calls[0]
    return json.loads(tool_call.function.arguments)

# Usage
context = {
    "goal": "Novel quantum algorithms for optimization",
    "stage": "early exploration",
    "resources": "moderate",
    "time": "6 months",
    "risk_tolerance": "high"
}

strategy = select_exploration_strategy(context)
print("\nSelected Exploration Strategy:")
print(f"Strategy: {strategy['strategy']}")
print(f"Reasoning: {strategy['reasoning']}")
print(f"Expected Outcomes:")
for outcome in strategy['expected_outcomes']:
    print(f"  - {outcome}")


# ============================================================================
# Example 6: Competitive Hypothesis Debate
# ============================================================================

def hypothesis_debate(hypothesis_a: str, hypothesis_b: str, research_goal: str) -> Dict:
    """Simulate debate between two hypotheses."""
    
    # Advocate for hypothesis A
    advocate_a_response = client.chat.completions.create(
        model="gpt-4-turbo-preview",
        messages=[
            {"role": "system", "content": "You are advocating for hypothesis A. Present strong arguments."},
            {"role": "user", "content": f"""Research Goal: {research_goal}

Hypothesis A: {hypothesis_a}
Hypothesis B: {hypothesis_b}

Argue why Hypothesis A is superior. Be specific and compelling."""}
        ],
        temperature=0.7
    )
    
    # Advocate for hypothesis B
    advocate_b_response = client.chat.completions.create(
        model="gpt-4-turbo-preview",
        messages=[
            {"role": "system", "content": "You are advocating for hypothesis B. Present strong arguments."},
            {"role": "user", "content": f"""Research Goal: {research_goal}

Hypothesis A: {hypothesis_a}
Hypothesis B: {hypothesis_b}

Argue why Hypothesis B is superior. Be specific and compelling."""}
        ],
        temperature=0.7
    )
    
    # Judge the debate
    judge_response = client.chat.completions.create(
        model="gpt-4-turbo-preview",
        messages=[
            {"role": "system", "content": "You are an impartial judge evaluating research hypotheses."},
            {"role": "user", "content": f"""Research Goal: {research_goal}

Hypothesis A: {hypothesis_a}
Advocate A's argument: {advocate_a_response.choices[0].message.content}

Hypothesis B: {hypothesis_b}
Advocate B's argument: {advocate_b_response.choices[0].message.content}

Evaluate both hypotheses objectively. Which is more promising and why?
Consider: novelty, feasibility, impact, and scientific merit.
Provide a clear verdict and recommendation."""}
        ],
        temperature=0.3
    )
    
    return {
        "hypothesis_a": hypothesis_a,
        "hypothesis_b": hypothesis_b,
        "advocate_a": advocate_a_response.choices[0].message.content,
        "advocate_b": advocate_b_response.choices[0].message.content,
        "verdict": judge_response.choices[0].message.content
    }

# Usage
debate_result = hypothesis_debate(
    hypothesis_a="Use gene therapy to enhance mitochondrial function for longevity",
    hypothesis_b="Use senolytics to clear senescent cells for healthy aging",
    research_goal="Extend healthy human lifespan"
)

print("\n" + "="*60)
print("HYPOTHESIS DEBATE")
print("="*60)
print(f"\nHypothesis A: {debate_result['hypothesis_a']}")
print(f"\nHypothesis B: {debate_result['hypothesis_b']}")
print(f"\n--- Advocate A ---\n{debate_result['advocate_a']}")
print(f"\n--- Advocate B ---\n{debate_result['advocate_b']}")
print(f"\n--- VERDICT ---\n{debate_result['verdict']}")


# ============================================================================
# Example 7: Curiosity-Driven Exploration
# ============================================================================

class CuriosityDrivenExplorer:
    """Explore based on curiosity and surprise."""
    
    def __init__(self, model="gpt-4-turbo-preview"):
        self.model = model
        self.explored_areas = []
        
    def compute_curiosity(self, direction: str) -> float:
        """Compute curiosity score for a direction."""
        
        explored_context = "\n".join(
            f"- {area}" for area in self.explored_areas
        ) if self.explored_areas else "None yet"
        
        prompt = f"""Already explored:
{explored_context}

New direction: {direction}

Rate the curiosity/novelty of this new direction (0.0-1.0).
Higher scores for directions that:
- Explore completely new areas
- Challenge existing assumptions
- Offer surprising insights

Return only a number between 0.0 and 1.0."""

        response = client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=10
        )
        
        try:
            score = float(response.choices[0].message.content.strip())
            return max(0.0, min(1.0, score))
        except:
            return 0.5
    
    def explore_curious_direction(self, goal: str) -> str:
        """Explore in a curiosity-driven direction."""
        
        explored_context = "\n".join(
            f"- {area}" for area in self.explored_areas
        ) if self.explored_areas else "None yet"
        
        prompt = f"""Research Goal: {goal}

Already explored:
{explored_context}

Generate a NEW research direction that:
1. Explores uncharted territory
2. Offers surprising or counterintuitive insights
3. Challenges conventional thinking

Be creative and bold."""

        response = client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.9  # High temperature for creativity
        )
        
        direction = response.choices[0].message.content
        self.explored_areas.append(direction)
        
        return direction

# Usage
explorer = CuriosityDrivenExplorer()

for i in range(3):
    print(f"\n{'='*60}")
    print(f"Exploration Round {i+1}")
    print('='*60)
    
    direction = explorer.explore_curious_direction(
        "Revolutionary approaches to artificial general intelligence"
    )
    
    curiosity = explorer.compute_curiosity(direction)
    
    print(f"Direction: {direction}")
    print(f"Curiosity Score: {curiosity:.2f}")
