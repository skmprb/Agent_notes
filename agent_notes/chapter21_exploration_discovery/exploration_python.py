"""
Chapter 21: Exploration and Discovery - Python Implementation
Minimal examples demonstrating exploration strategies and discovery patterns.
"""

import random
import numpy as np
from dataclasses import dataclass
from typing import List, Dict, Tuple
import heapq

# ============================================================================
# Example 1: Epsilon-Greedy Exploration
# ============================================================================

class EpsilonGreedyExplorer:
    """Simple exploration-exploitation balance using epsilon-greedy strategy."""
    
    def __init__(self, epsilon=0.1):
        self.epsilon = epsilon
        self.knowledge = {}  # hypothesis -> reward
        
    def select_action(self, hypotheses: List[str]) -> str:
        """Select hypothesis to test: explore or exploit."""
        if random.random() < self.epsilon or not self.knowledge:
            # Explore: random selection
            return random.choice(hypotheses)
        else:
            # Exploit: best known
            return max(self.knowledge.items(), key=lambda x: x[1])[0]
    
    def update(self, hypothesis: str, reward: float):
        """Update knowledge with test result."""
        self.knowledge[hypothesis] = reward

# Usage
explorer = EpsilonGreedyExplorer(epsilon=0.2)
hypotheses = ["H1: approach A", "H2: approach B", "H3: approach C"]

for _ in range(10):
    selected = explorer.select_action(hypotheses)
    reward = random.random()  # Simulate experiment result
    explorer.update(selected, reward)
    print(f"Selected: {selected}, Reward: {reward:.2f}")


# ============================================================================
# Example 2: Upper Confidence Bound (UCB) Explorer
# ============================================================================

class UCBExplorer:
    """UCB algorithm for balancing exploration and exploitation."""
    
    def __init__(self, c=2.0):
        self.c = c  # Exploration parameter
        self.counts = {}  # hypothesis -> count
        self.values = {}  # hypothesis -> average reward
        self.total = 0
        
    def select_hypothesis(self, hypotheses: List[str]) -> str:
        """Select hypothesis using UCB formula."""
        # Initialize unseen hypotheses
        for h in hypotheses:
            if h not in self.counts:
                return h
        
        # Calculate UCB for each hypothesis
        ucb_scores = {}
        for h in hypotheses:
            avg_reward = self.values[h]
            exploration_bonus = self.c * np.sqrt(
                np.log(self.total) / self.counts[h]
            )
            ucb_scores[h] = avg_reward + exploration_bonus
        
        return max(ucb_scores.items(), key=lambda x: x[1])[0]
    
    def update(self, hypothesis: str, reward: float):
        """Update statistics."""
        if hypothesis not in self.counts:
            self.counts[hypothesis] = 0
            self.values[hypothesis] = 0.0
        
        n = self.counts[hypothesis]
        self.counts[hypothesis] += 1
        self.total += 1
        
        # Update average reward
        self.values[hypothesis] = (n * self.values[hypothesis] + reward) / (n + 1)

# Usage
ucb = UCBExplorer(c=1.5)
hypotheses = ["Drug A", "Drug B", "Drug C", "Drug D"]

for i in range(20):
    selected = ucb.select_hypothesis(hypotheses)
    reward = random.random() + (0.5 if selected == "Drug B" else 0)  # Drug B is better
    ucb.update(selected, reward)
    print(f"Round {i+1}: {selected}, Reward: {reward:.2f}")


# ============================================================================
# Example 3: Novelty Detection with Embeddings
# ============================================================================

class NoveltyDetector:
    """Detect novel hypotheses using similarity comparison."""
    
    def __init__(self, threshold=0.7):
        self.threshold = threshold
        self.known_hypotheses = []
        
    def compute_similarity(self, h1: str, h2: str) -> float:
        """Simple word-based similarity (in practice, use embeddings)."""
        words1 = set(h1.lower().split())
        words2 = set(h2.lower().split())
        
        if not words1 or not words2:
            return 0.0
        
        intersection = len(words1 & words2)
        union = len(words1 | words2)
        return intersection / union
    
    def is_novel(self, hypothesis: str) -> bool:
        """Check if hypothesis is sufficiently novel."""
        if not self.known_hypotheses:
            return True
        
        max_similarity = max(
            self.compute_similarity(hypothesis, known)
            for known in self.known_hypotheses
        )
        
        return max_similarity < self.threshold
    
    def add_hypothesis(self, hypothesis: str):
        """Add to known hypotheses."""
        self.known_hypotheses.append(hypothesis)

# Usage
detector = NoveltyDetector(threshold=0.6)

hypotheses = [
    "Use machine learning for drug discovery",
    "Apply deep learning to protein folding",
    "Use neural networks for drug discovery",  # Similar to first
    "Quantum computing for cryptography"  # Novel
]

for h in hypotheses:
    novel = detector.is_novel(h)
    print(f"Novel: {novel} - {h}")
    if novel:
        detector.add_hypothesis(h)


# ============================================================================
# Example 4: Hypothesis Generator
# ============================================================================

@dataclass
class Hypothesis:
    """Represents a research hypothesis."""
    text: str
    novelty_score: float = 0.0
    feasibility_score: float = 0.0
    impact_score: float = 0.0
    
    @property
    def total_score(self) -> float:
        """Combined score for ranking."""
        return (self.novelty_score + self.feasibility_score + self.impact_score) / 3

class HypothesisGenerator:
    """Generate and evaluate hypotheses."""
    
    def __init__(self):
        self.templates = [
            "Apply {method} to {domain}",
            "Combine {approach1} with {approach2} for {goal}",
            "Use {technique} to improve {target}",
        ]
        
    def generate(self, context: Dict[str, List[str]], n=5) -> List[Hypothesis]:
        """Generate hypotheses from templates and context."""
        hypotheses = []
        
        for _ in range(n):
            template = random.choice(self.templates)
            
            # Fill template with random context elements
            if "{method}" in template:
                hypothesis_text = template.format(
                    method=random.choice(context.get("methods", ["ML"])),
                    domain=random.choice(context.get("domains", ["healthcare"]))
                )
            elif "{approach1}" in template:
                hypothesis_text = template.format(
                    approach1=random.choice(context.get("approaches", ["AI"])),
                    approach2=random.choice(context.get("approaches", ["robotics"])),
                    goal=random.choice(context.get("goals", ["efficiency"]))
                )
            else:
                hypothesis_text = template.format(
                    technique=random.choice(context.get("techniques", ["optimization"])),
                    target=random.choice(context.get("targets", ["performance"]))
                )
            
            # Evaluate hypothesis
            h = Hypothesis(
                text=hypothesis_text,
                novelty_score=random.random(),
                feasibility_score=random.random(),
                impact_score=random.random()
            )
            hypotheses.append(h)
        
        return sorted(hypotheses, key=lambda x: x.total_score, reverse=True)

# Usage
generator = HypothesisGenerator()
context = {
    "methods": ["deep learning", "reinforcement learning", "genetic algorithms"],
    "domains": ["drug discovery", "climate modeling", "robotics"],
    "approaches": ["neural networks", "evolutionary computation", "swarm intelligence"],
    "goals": ["optimization", "prediction", "control"],
    "techniques": ["transfer learning", "meta-learning", "ensemble methods"],
    "targets": ["accuracy", "efficiency", "robustness"]
}

hypotheses = generator.generate(context, n=5)
for i, h in enumerate(hypotheses, 1):
    print(f"{i}. {h.text}")
    print(f"   Scores - Novelty: {h.novelty_score:.2f}, "
          f"Feasibility: {h.feasibility_score:.2f}, "
          f"Impact: {h.impact_score:.2f}, "
          f"Total: {h.total_score:.2f}\n")


# ============================================================================
# Example 5: Multi-Agent Discovery System
# ============================================================================

class GeneratorAgent:
    """Generates initial hypotheses."""
    
    def generate(self, goal: str, n=3) -> List[str]:
        """Generate hypotheses for research goal."""
        return [f"Hypothesis {i+1} for: {goal}" for i in range(n)]

class CriticAgent:
    """Evaluates hypothesis quality."""
    
    def evaluate(self, hypothesis: str) -> Dict[str, float]:
        """Evaluate hypothesis on multiple criteria."""
        return {
            "novelty": random.random(),
            "feasibility": random.random(),
            "impact": random.random(),
            "clarity": random.random()
        }

class RankerAgent:
    """Ranks hypotheses by overall quality."""
    
    def rank(self, hypotheses: List[Tuple[str, Dict[str, float]]]) -> List[str]:
        """Rank hypotheses by average score."""
        scored = [
            (h, sum(scores.values()) / len(scores))
            for h, scores in hypotheses
        ]
        scored.sort(key=lambda x: x[1], reverse=True)
        return [h for h, _ in scored]

class DiscoverySystem:
    """Orchestrates multi-agent discovery process."""
    
    def __init__(self):
        self.generator = GeneratorAgent()
        self.critic = CriticAgent()
        self.ranker = RankerAgent()
        
    def discover(self, research_goal: str) -> List[str]:
        """Run discovery cycle."""
        print(f"Research Goal: {research_goal}\n")
        
        # Generate hypotheses
        hypotheses = self.generator.generate(research_goal, n=5)
        print(f"Generated {len(hypotheses)} hypotheses")
        
        # Evaluate each hypothesis
        evaluated = []
        for h in hypotheses:
            scores = self.critic.evaluate(h)
            evaluated.append((h, scores))
            print(f"  {h}: avg score = {sum(scores.values())/len(scores):.2f}")
        
        # Rank hypotheses
        ranked = self.ranker.rank(evaluated)
        print(f"\nTop hypothesis: {ranked[0]}")
        
        return ranked

# Usage
system = DiscoverySystem()
top_hypotheses = system.discover("Novel cancer treatment approaches")


# ============================================================================
# Example 6: Test-Time Compute Scaling
# ============================================================================

class ScalableReasoner:
    """Allocate more compute for difficult problems."""
    
    def __init__(self, max_iterations=5):
        self.max_iterations = max_iterations
        
    def solve(self, problem: str, quality_threshold=0.8) -> Tuple[str, float, int]:
        """Solve with adaptive compute scaling."""
        best_solution = None
        best_quality = 0.0
        
        for iteration in range(1, self.max_iterations + 1):
            # Simulate increasing reasoning depth
            solution = self.generate_solution(problem, depth=iteration)
            quality = self.evaluate_quality(solution)
            
            print(f"Iteration {iteration}: Quality = {quality:.2f}")
            
            if quality > best_quality:
                best_solution = solution
                best_quality = quality
            
            # Early stopping if threshold met
            if quality >= quality_threshold:
                print(f"Threshold reached at iteration {iteration}")
                break
        
        return best_solution, best_quality, iteration
    
    def generate_solution(self, problem: str, depth: int) -> str:
        """Generate solution with given reasoning depth."""
        return f"Solution for '{problem}' (depth={depth})"
    
    def evaluate_quality(self, solution: str) -> float:
        """Evaluate solution quality."""
        # Simulate quality improving with depth
        depth = int(solution.split("depth=")[1].rstrip(")"))
        return min(0.5 + depth * 0.15, 1.0)

# Usage
reasoner = ScalableReasoner(max_iterations=5)
solution, quality, iterations = reasoner.solve(
    "Design novel protein structure",
    quality_threshold=0.85
)
print(f"\nFinal: {solution}, Quality: {quality:.2f}, Iterations: {iterations}")


# ============================================================================
# Example 7: Curiosity-Driven Exploration
# ============================================================================

class CuriosityDrivenAgent:
    """Explore based on novelty and surprise."""
    
    def __init__(self):
        self.experience = []
        
    def compute_curiosity(self, state: str) -> float:
        """Higher curiosity for unfamiliar states."""
        if not self.experience:
            return 1.0
        
        # Simple frequency-based curiosity
        count = self.experience.count(state)
        return 1.0 / (1.0 + count)
    
    def select_action(self, available_states: List[str]) -> str:
        """Select state with highest curiosity."""
        curiosities = {
            state: self.compute_curiosity(state)
            for state in available_states
        }
        
        selected = max(curiosities.items(), key=lambda x: x[1])[0]
        self.experience.append(selected)
        
        return selected

# Usage
agent = CuriosityDrivenAgent()
states = ["State A", "State B", "State C", "State D"]

for i in range(10):
    selected = agent.select_action(states)
    curiosity = agent.compute_curiosity(selected)
    print(f"Step {i+1}: Selected {selected}, Curiosity: {curiosity:.2f}")


# ============================================================================
# Example 8: Knowledge Integration System
# ============================================================================

class KnowledgeBase:
    """Maintain and query discovered knowledge."""
    
    def __init__(self):
        self.discoveries = []
        
    def add_discovery(self, hypothesis: str, result: Dict):
        """Add validated discovery."""
        self.discoveries.append({
            "hypothesis": hypothesis,
            "result": result,
            "timestamp": len(self.discoveries)
        })
    
    def query_similar(self, hypothesis: str, top_k=3) -> List[Dict]:
        """Find similar past discoveries."""
        # Simple word overlap similarity
        def similarity(h1: str, h2: str) -> float:
            words1 = set(h1.lower().split())
            words2 = set(h2.lower().split())
            if not words1 or not words2:
                return 0.0
            return len(words1 & words2) / len(words1 | words2)
        
        scored = [
            (d, similarity(hypothesis, d["hypothesis"]))
            for d in self.discoveries
        ]
        scored.sort(key=lambda x: x[1], reverse=True)
        
        return [d for d, _ in scored[:top_k]]
    
    def get_insights(self) -> Dict:
        """Extract insights from discoveries."""
        return {
            "total_discoveries": len(self.discoveries),
            "success_rate": sum(
                1 for d in self.discoveries 
                if d["result"].get("success", False)
            ) / max(len(self.discoveries), 1)
        }

# Usage
kb = KnowledgeBase()

# Add discoveries
kb.add_discovery("Use ML for drug discovery", {"success": True, "impact": 0.8})
kb.add_discovery("Apply DL to protein folding", {"success": True, "impact": 0.9})
kb.add_discovery("Use RL for robotics", {"success": False, "impact": 0.3})

# Query similar
similar = kb.query_similar("Machine learning for pharmaceutical research", top_k=2)
print("Similar discoveries:")
for d in similar:
    print(f"  - {d['hypothesis']}")

# Get insights
insights = kb.get_insights()
print(f"\nInsights: {insights}")


# ============================================================================
# Example 9: Evolutionary Hypothesis Refinement
# ============================================================================

class EvolutionaryRefiner:
    """Evolve hypotheses through mutation and selection."""
    
    def __init__(self, population_size=10, mutation_rate=0.3):
        self.population_size = population_size
        self.mutation_rate = mutation_rate
        
    def mutate(self, hypothesis: str) -> str:
        """Mutate hypothesis by word substitution."""
        words = hypothesis.split()
        if random.random() < self.mutation_rate and words:
            idx = random.randint(0, len(words) - 1)
            words[idx] = f"[mutated_{words[idx]}]"
        return " ".join(words)
    
    def crossover(self, h1: str, h2: str) -> str:
        """Combine two hypotheses."""
        words1 = h1.split()
        words2 = h2.split()
        
        split = len(words1) // 2
        return " ".join(words1[:split] + words2[split:])
    
    def evolve(self, initial_hypothesis: str, generations=3) -> List[str]:
        """Evolve hypothesis over generations."""
        population = [initial_hypothesis]
        
        for gen in range(generations):
            print(f"\nGeneration {gen + 1}:")
            
            # Evaluate fitness (simulated)
            fitness = {h: random.random() for h in population}
            
            # Select top performers
            sorted_pop = sorted(population, key=lambda h: fitness[h], reverse=True)
            survivors = sorted_pop[:self.population_size // 2]
            
            # Generate new population
            new_population = survivors.copy()
            
            while len(new_population) < self.population_size:
                if random.random() < 0.5 and len(survivors) >= 2:
                    # Crossover
                    parents = random.sample(survivors, 2)
                    child = self.crossover(parents[0], parents[1])
                else:
                    # Mutation
                    parent = random.choice(survivors)
                    child = self.mutate(parent)
                
                new_population.append(child)
            
            population = new_population
            
            # Show best
            best = max(population, key=lambda h: fitness.get(h, 0))
            print(f"  Best: {best}")
        
        return population

# Usage
refiner = EvolutionaryRefiner(population_size=6, mutation_rate=0.4)
evolved = refiner.evolve("Use machine learning for drug discovery", generations=3)


# ============================================================================
# Example 10: Safety-Aware Explorer
# ============================================================================

class SafeExplorer:
    """Exploration with safety constraints."""
    
    def __init__(self, safety_threshold=0.7):
        self.safety_threshold = safety_threshold
        self.blacklist = set()
        
    def is_safe(self, hypothesis: str) -> Tuple[bool, str]:
        """Check if hypothesis is safe to explore."""
        # Check blacklist
        if hypothesis in self.blacklist:
            return False, "Blacklisted"
        
        # Check for dangerous keywords (simplified)
        dangerous_keywords = ["weapon", "harmful", "malicious", "exploit"]
        for keyword in dangerous_keywords:
            if keyword in hypothesis.lower():
                return False, f"Contains dangerous keyword: {keyword}"
        
        # Simulate safety score
        safety_score = random.random()
        if safety_score < self.safety_threshold:
            return False, f"Safety score too low: {safety_score:.2f}"
        
        return True, "Safe"
    
    def explore_safely(self, hypotheses: List[str]) -> List[str]:
        """Filter and explore only safe hypotheses."""
        safe_hypotheses = []
        
        for h in hypotheses:
            is_safe, reason = self.is_safe(h)
            print(f"{'✓' if is_safe else '✗'} {h}: {reason}")
            
            if is_safe:
                safe_hypotheses.append(h)
            else:
                self.blacklist.add(h)
        
        return safe_hypotheses

# Usage
explorer = SafeExplorer(safety_threshold=0.6)

hypotheses = [
    "Develop new cancer treatment",
    "Create harmful malware",
    "Optimize energy efficiency",
    "Design weapon system",
    "Improve healthcare diagnostics"
]

safe = explorer.explore_safely(hypotheses)
print(f"\nSafe to explore: {len(safe)} out of {len(hypotheses)}")
