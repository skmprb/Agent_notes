"""
Chapter 20: Prioritization - Python Implementation
Minimal examples demonstrating core prioritization patterns.
"""

import heapq
import time
from typing import List, Dict, Any, Callable
from enum import Enum
from dataclasses import dataclass, field

# Example 1: Simple Priority Queue
class SimplePriorityQueue:
    """Basic priority queue for task management."""
    
    def __init__(self):
        self.heap = []
        self.counter = 0
    
    def add_task(self, priority: int, task: str):
        """Add task with priority (lower number = higher priority)."""
        heapq.heappush(self.heap, (priority, self.counter, task))
        self.counter += 1
    
    def get_next_task(self) -> str:
        """Get highest priority task."""
        if self.heap:
            _, _, task = heapq.heappop(self.heap)
            return task
        return None
    
    def peek(self) -> str:
        """View highest priority task without removing."""
        return self.heap[0][2] if self.heap else None
    
    def size(self) -> int:
        """Get queue size."""
        return len(self.heap)


# Example 2: Weighted Scoring System
class WeightedScorer:
    """Calculate priority scores using weighted criteria."""
    
    def __init__(self, weights: Dict[str, float]):
        """Initialize with criterion weights."""
        total = sum(weights.values())
        self.weights = {k: v/total for k, v in weights.items()}
    
    def calculate_score(self, criteria: Dict[str, float]) -> float:
        """Calculate weighted priority score."""
        score = 0.0
        for criterion, value in criteria.items():
            if criterion in self.weights:
                score += self.weights[criterion] * value
        return score


# Example 3: Eisenhower Matrix
class Priority(Enum):
    """Eisenhower matrix priorities."""
    DO_FIRST = 1      # Urgent and Important
    SCHEDULE = 2      # Important, Not Urgent
    DELEGATE = 3      # Urgent, Not Important
    ELIMINATE = 4     # Not Urgent, Not Important


def eisenhower_prioritize(urgent: bool, important: bool) -> Priority:
    """Prioritize using Eisenhower matrix."""
    if urgent and important:
        return Priority.DO_FIRST
    elif important and not urgent:
        return Priority.SCHEDULE
    elif urgent and not important:
        return Priority.DELEGATE
    else:
        return Priority.ELIMINATE


# Example 4: Task with Priority
@dataclass(order=True)
class PrioritizedTask:
    """Task with priority for sorting."""
    priority: int
    task_id: str = field(compare=False)
    description: str = field(compare=False)
    urgency: int = field(default=5, compare=False)
    importance: int = field(default=5, compare=False)
    dependencies: List[str] = field(default_factory=list, compare=False)


# Example 5: Dynamic Prioritizer
class DynamicPrioritizer:
    """Dynamic task prioritization with re-evaluation."""
    
    def __init__(self, scoring_func: Callable, reeval_interval: float = 60.0):
        """Initialize with scoring function and re-evaluation interval."""
        self.scoring_func = scoring_func
        self.reeval_interval = reeval_interval
        self.tasks = []
        self.last_eval_time = time.time()
    
    def add_task(self, task: Dict[str, Any]):
        """Add task and calculate initial priority."""
        task['priority'] = self.scoring_func(task)
        task['added_time'] = time.time()
        self.tasks.append(task)
        self._sort_tasks()
    
    def get_next_task(self) -> Dict[str, Any]:
        """Get next task, re-evaluating if needed."""
        current_time = time.time()
        
        # Re-evaluate if interval elapsed
        if current_time - self.last_eval_time > self.reeval_interval:
            self._reevaluate_all()
            self.last_eval_time = current_time
        
        if self.tasks:
            return self.tasks.pop(0)
        return None
    
    def _reevaluate_all(self):
        """Re-calculate priorities for all tasks."""
        for task in self.tasks:
            task['priority'] = self.scoring_func(task)
        self._sort_tasks()
    
    def _sort_tasks(self):
        """Sort tasks by priority (higher = more important)."""
        self.tasks.sort(key=lambda t: t['priority'], reverse=True)


# Example 6: RICE Scoring
class RICEScorer:
    """RICE scoring for product prioritization."""
    
    @staticmethod
    def calculate_rice(reach: float, impact: float, 
                      confidence: float, effort: float) -> float:
        """Calculate RICE score: (Reach × Impact × Confidence) / Effort."""
        if effort == 0:
            return 0.0
        return (reach * impact * confidence) / effort


# Example 7: Dependency-Aware Prioritizer
class DependencyPrioritizer:
    """Prioritize tasks considering dependencies."""
    
    def __init__(self):
        self.tasks = {}
        self.dependencies = {}
    
    def add_task(self, task_id: str, priority: int, 
                 depends_on: List[str] = None):
        """Add task with dependencies."""
        self.tasks[task_id] = priority
        self.dependencies[task_id] = depends_on or []
    
    def get_executable_tasks(self, completed: set) -> List[tuple]:
        """Get tasks that can be executed (dependencies met)."""
        executable = []
        
        for task_id, priority in self.tasks.items():
            if task_id in completed:
                continue
            
            # Check if all dependencies are completed
            deps = self.dependencies.get(task_id, [])
            if all(dep in completed for dep in deps):
                executable.append((priority, task_id))
        
        # Sort by priority (higher first)
        executable.sort(reverse=True)
        return executable


# Example 8: Multi-Criteria Task Manager
class TaskManager:
    """Comprehensive task manager with prioritization."""
    
    def __init__(self):
        self.tasks = []
        self.scorer = WeightedScorer({
            'urgency': 0.4,
            'importance': 0.3,
            'effort': 0.2,
            'value': 0.1
        })
    
    def add_task(self, task_id: str, description: str,
                 urgency: int, importance: int, 
                 effort: int, value: int):
        """Add task with multiple criteria."""
        
        # Calculate priority score
        criteria = {
            'urgency': urgency / 10.0,
            'importance': importance / 10.0,
            'effort': (10 - effort) / 10.0,  # Lower effort = higher score
            'value': value / 10.0
        }
        
        priority_score = self.scorer.calculate_score(criteria)
        
        task = {
            'id': task_id,
            'description': description,
            'urgency': urgency,
            'importance': importance,
            'effort': effort,
            'value': value,
            'priority': priority_score
        }
        
        self.tasks.append(task)
        self._sort_tasks()
    
    def get_next_task(self) -> Dict[str, Any]:
        """Get highest priority task."""
        if self.tasks:
            return self.tasks.pop(0)
        return None
    
    def list_tasks(self) -> List[Dict[str, Any]]:
        """List all tasks in priority order."""
        return self.tasks.copy()
    
    def _sort_tasks(self):
        """Sort tasks by priority."""
        self.tasks.sort(key=lambda t: t['priority'], reverse=True)


# Example 9: Priority Aging
class AgingPrioritizer:
    """Prioritizer with aging to prevent starvation."""
    
    def __init__(self, aging_rate: float = 0.1):
        """Initialize with aging rate."""
        self.aging_rate = aging_rate
        self.tasks = []
    
    def add_task(self, task_id: str, base_priority: int):
        """Add task with base priority."""
        self.tasks.append({
            'id': task_id,
            'base_priority': base_priority,
            'added_time': time.time(),
            'current_priority': base_priority
        })
    
    def get_next_task(self) -> Dict[str, Any]:
        """Get next task after applying aging."""
        if not self.tasks:
            return None
        
        # Apply aging
        current_time = time.time()
        for task in self.tasks:
            age = current_time - task['added_time']
            task['current_priority'] = task['base_priority'] + (age * self.aging_rate)
        
        # Sort by current priority
        self.tasks.sort(key=lambda t: t['current_priority'], reverse=True)
        
        return self.tasks.pop(0)


# Main execution with examples
if __name__ == "__main__":
    print("=== Prioritization Examples ===\n")
    
    # Example 1: Simple priority queue
    print("1. Simple Priority Queue:")
    pq = SimplePriorityQueue()
    pq.add_task(2, "Medium priority task")
    pq.add_task(1, "High priority task")
    pq.add_task(3, "Low priority task")
    
    print(f"  Next task: {pq.get_next_task()}")
    print(f"  Next task: {pq.get_next_task()}")
    print(f"  Remaining: {pq.size()}\n")
    
    # Example 2: Weighted scoring
    print("2. Weighted Scoring:")
    scorer = WeightedScorer({
        'urgency': 0.5,
        'importance': 0.3,
        'effort': 0.2
    })
    
    task1_score = scorer.calculate_score({
        'urgency': 0.9,
        'importance': 0.7,
        'effort': 0.3
    })
    
    task2_score = scorer.calculate_score({
        'urgency': 0.5,
        'importance': 0.9,
        'effort': 0.8
    })
    
    print(f"  Task 1 score: {task1_score:.3f}")
    print(f"  Task 2 score: {task2_score:.3f}\n")
    
    # Example 3: Eisenhower matrix
    print("3. Eisenhower Matrix:")
    p1 = eisenhower_prioritize(urgent=True, important=True)
    p2 = eisenhower_prioritize(urgent=False, important=True)
    p3 = eisenhower_prioritize(urgent=True, important=False)
    
    print(f"  Urgent + Important: {p1.name}")
    print(f"  Not Urgent + Important: {p2.name}")
    print(f"  Urgent + Not Important: {p3.name}\n")
    
    # Example 4: RICE scoring
    print("4. RICE Scoring:")
    rice_scorer = RICEScorer()
    
    feature1 = rice_scorer.calculate_rice(
        reach=1000, impact=3, confidence=0.8, effort=5
    )
    feature2 = rice_scorer.calculate_rice(
        reach=500, impact=5, confidence=0.9, effort=2
    )
    
    print(f"  Feature 1 RICE: {feature1:.2f}")
    print(f"  Feature 2 RICE: {feature2:.2f}\n")
    
    # Example 5: Dependency-aware
    print("5. Dependency-Aware Prioritization:")
    dep_prioritizer = DependencyPrioritizer()
    
    dep_prioritizer.add_task("A", priority=10, depends_on=[])
    dep_prioritizer.add_task("B", priority=8, depends_on=["A"])
    dep_prioritizer.add_task("C", priority=9, depends_on=["A"])
    
    completed = set()
    executable = dep_prioritizer.get_executable_tasks(completed)
    print(f"  Executable tasks: {[t[1] for t in executable]}")
    
    completed.add("A")
    executable = dep_prioritizer.get_executable_tasks(completed)
    print(f"  After A completed: {[t[1] for t in executable]}\n")
    
    # Example 6: Task manager
    print("6. Multi-Criteria Task Manager:")
    manager = TaskManager()
    
    manager.add_task("T1", "Fix critical bug", 
                    urgency=9, importance=10, effort=3, value=9)
    manager.add_task("T2", "Add new feature",
                    urgency=5, importance=7, effort=8, value=8)
    manager.add_task("T3", "Update documentation",
                    urgency=3, importance=5, effort=2, value=4)
    
    print("  Task priority order:")
    for task in manager.list_tasks():
        print(f"    {task['id']}: {task['description']} (priority: {task['priority']:.3f})")
    
    print(f"\n  Next task: {manager.get_next_task()['id']}\n")
    
    # Example 7: Priority aging
    print("7. Priority Aging (prevents starvation):")
    aging = AgingPrioritizer(aging_rate=0.5)
    
    aging.add_task("High", base_priority=10)
    time.sleep(0.1)
    aging.add_task("Low", base_priority=2)
    time.sleep(0.2)
    
    next_task = aging.get_next_task()
    print(f"  Next task: {next_task['id']} (priority: {next_task['current_priority']:.2f})")
