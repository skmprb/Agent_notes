"""
Chapter 22: Orchestration & Workflow Patterns - Python Implementation
Minimal examples demonstrating workflow orchestration patterns.
"""

from collections import defaultdict, deque
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Dict, List, Callable, Any
from enum import Enum
import time

# ============================================================================
# Example 1: Sequential Workflow
# ============================================================================

class SequentialWorkflow:
    """Execute tasks in sequence, passing results forward."""
    
    def __init__(self):
        self.tasks = []
        self.results = {}
        
    def add_task(self, name: str, func: Callable):
        """Add task to workflow."""
        self.tasks.append((name, func))
        
    def execute(self, initial_input: Any) -> Any:
        """Execute all tasks sequentially."""
        current_input = initial_input
        
        for name, func in self.tasks:
            print(f"Executing: {name}")
            result = func(current_input)
            self.results[name] = result
            current_input = result
            
        return current_input

# Usage
workflow = SequentialWorkflow()
workflow.add_task("fetch_data", lambda x: f"Data from {x}")
workflow.add_task("process", lambda x: f"Processed: {x}")
workflow.add_task("save", lambda x: f"Saved: {x}")

result = workflow.execute("source")
print(f"Final result: {result}\n")


# ============================================================================
# Example 2: DAG-Based Workflow
# ============================================================================

class DAGWorkflow:
    """Execute tasks based on dependency graph."""
    
    def __init__(self):
        self.tasks = {}
        self.dependencies = defaultdict(list)
        self.results = {}
        
    def add_task(self, name: str, func: Callable, depends_on: List[str] = None):
        """Add task with dependencies."""
        self.tasks[name] = func
        if depends_on:
            self.dependencies[name] = depends_on
    
    def topological_sort(self) -> List[str]:
        """Sort tasks by dependencies."""
        in_degree = {task: len(self.dependencies.get(task, [])) for task in self.tasks}
        queue = deque([task for task, degree in in_degree.items() if degree == 0])
        sorted_tasks = []
        
        while queue:
            task = queue.popleft()
            sorted_tasks.append(task)
            
            # Reduce in-degree for dependent tasks
            for other_task, deps in self.dependencies.items():
                if task in deps:
                    in_degree[other_task] -= 1
                    if in_degree[other_task] == 0:
                        queue.append(other_task)
        
        if len(sorted_tasks) != len(self.tasks):
            raise ValueError("Circular dependency detected")
        
        return sorted_tasks
    
    def execute(self, inputs: Dict[str, Any] = None) -> Dict[str, Any]:
        """Execute tasks in dependency order."""
        execution_order = self.topological_sort()
        inputs = inputs or {}
        
        for task_name in execution_order:
            deps = self.dependencies.get(task_name, [])
            
            # Gather inputs from dependencies
            if deps:
                task_input = {dep: self.results[dep] for dep in deps}
            else:
                task_input = inputs.get(task_name, None)
            
            print(f"Executing: {task_name}")
            self.results[task_name] = self.tasks[task_name](task_input)
        
        return self.results

# Usage
dag = DAGWorkflow()
dag.add_task("A", lambda x: "Result A")
dag.add_task("B", lambda x: f"Result B (needs {x.get('A', '')})", depends_on=["A"])
dag.add_task("C", lambda x: f"Result C (needs {x.get('A', '')})", depends_on=["A"])
dag.add_task("D", lambda x: f"Result D (needs {x.get('B', '')} and {x.get('C', '')})", 
             depends_on=["B", "C"])

results = dag.execute()
print(f"DAG Results: {results}\n")


# ============================================================================
# Example 3: State Machine Workflow
# ============================================================================

class WorkflowState(Enum):
    """Workflow states."""
    IDLE = "idle"
    PROCESSING = "processing"
    SUCCESS = "success"
    FAILED = "failed"
    COMPLETED = "completed"

class StateMachineWorkflow:
    """State machine for workflow control."""
    
    def __init__(self, initial_state: WorkflowState):
        self.state = initial_state
        self.transitions = {}
        self.handlers = {}
        self.history = []
        
    def add_transition(self, from_state: WorkflowState, event: str, to_state: WorkflowState):
        """Define state transition."""
        if from_state not in self.transitions:
            self.transitions[from_state] = {}
        self.transitions[from_state][event] = to_state
    
    def add_handler(self, state: WorkflowState, handler: Callable):
        """Add handler for state."""
        self.handlers[state] = handler
    
    def trigger(self, event: str, context: Any = None) -> Any:
        """Trigger state transition."""
        if self.state not in self.transitions or event not in self.transitions[self.state]:
            raise ValueError(f"No transition for '{event}' from {self.state.value}")
        
        old_state = self.state
        new_state = self.transitions[self.state][event]
        
        print(f"Transition: {old_state.value} --[{event}]--> {new_state.value}")
        
        # Execute handler for new state
        result = None
        if new_state in self.handlers:
            result = self.handlers[new_state](context)
        
        self.state = new_state
        self.history.append((old_state, event, new_state))
        
        return result
    
    def get_current_state(self) -> WorkflowState:
        """Get current state."""
        return self.state

# Usage
sm = StateMachineWorkflow(WorkflowState.IDLE)

# Define transitions
sm.add_transition(WorkflowState.IDLE, "start", WorkflowState.PROCESSING)
sm.add_transition(WorkflowState.PROCESSING, "success", WorkflowState.SUCCESS)
sm.add_transition(WorkflowState.PROCESSING, "fail", WorkflowState.FAILED)
sm.add_transition(WorkflowState.FAILED, "retry", WorkflowState.PROCESSING)
sm.add_transition(WorkflowState.SUCCESS, "complete", WorkflowState.COMPLETED)

# Define handlers
sm.add_handler(WorkflowState.PROCESSING, lambda ctx: f"Processing {ctx}")
sm.add_handler(WorkflowState.SUCCESS, lambda ctx: "Success!")

# Execute workflow
sm.trigger("start", "task1")
sm.trigger("success")
sm.trigger("complete")
print(f"Final state: {sm.get_current_state().value}\n")


# ============================================================================
# Example 4: Conditional Branching Workflow
# ============================================================================

class ConditionalWorkflow:
    """Route execution based on conditions."""
    
    def __init__(self):
        self.branches = []
        self.default_branch = None
        
    def add_branch(self, condition: Callable[[Any], bool], workflow: Callable):
        """Add conditional branch."""
        self.branches.append((condition, workflow))
    
    def set_default(self, workflow: Callable):
        """Set default branch if no conditions match."""
        self.default_branch = workflow
    
    def execute(self, input_data: Any) -> Any:
        """Execute matching branch."""
        for condition, workflow in self.branches:
            if condition(input_data):
                print(f"Executing branch for condition: {condition.__name__}")
                return workflow(input_data)
        
        if self.default_branch:
            print("Executing default branch")
            return self.default_branch(input_data)
        
        raise ValueError("No matching condition and no default branch")

# Usage
workflow = ConditionalWorkflow()

# Define branches
workflow.add_branch(
    lambda x: x > 100,
    lambda x: f"High priority: {x}"
)
workflow.add_branch(
    lambda x: x > 50,
    lambda x: f"Medium priority: {x}"
)
workflow.set_default(lambda x: f"Low priority: {x}")

# Test different inputs
for value in [150, 75, 25]:
    result = workflow.execute(value)
    print(f"Input {value}: {result}")
print()


# ============================================================================
# Example 5: Parallel Execution Workflow
# ============================================================================

class ParallelWorkflow:
    """Execute tasks in parallel."""
    
    def __init__(self, max_workers: int = 4):
        self.tasks = []
        self.max_workers = max_workers
        
    def add_task(self, name: str, func: Callable):
        """Add task for parallel execution."""
        self.tasks.append((name, func))
    
    def execute(self, input_data: Any) -> Dict[str, Any]:
        """Execute all tasks in parallel."""
        results = {}
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # Submit all tasks
            future_to_name = {
                executor.submit(func, input_data): name
                for name, func in self.tasks
            }
            
            # Collect results as they complete
            for future in as_completed(future_to_name):
                name = future_to_name[future]
                try:
                    results[name] = future.result()
                    print(f"Completed: {name}")
                except Exception as e:
                    results[name] = f"Error: {e}"
                    print(f"Failed: {name}")
        
        return results

# Usage
parallel = ParallelWorkflow(max_workers=3)

def task_a(x):
    time.sleep(0.1)
    return f"Task A processed {x}"

def task_b(x):
    time.sleep(0.2)
    return f"Task B processed {x}"

def task_c(x):
    time.sleep(0.15)
    return f"Task C processed {x}"

parallel.add_task("A", task_a)
parallel.add_task("B", task_b)
parallel.add_task("C", task_c)

results = parallel.execute("data")
print(f"Parallel results: {results}\n")


# ============================================================================
# Example 6: Fork-Join Pattern
# ============================================================================

class ForkJoinWorkflow:
    """Fork into parallel tasks, then join results."""
    
    def __init__(self):
        self.parallel_tasks = []
        self.join_func = None
        
    def add_parallel_task(self, name: str, func: Callable):
        """Add task to parallel execution."""
        self.parallel_tasks.append((name, func))
    
    def set_join_function(self, func: Callable):
        """Set function to join results."""
        self.join_func = func
    
    def execute(self, input_data: Any) -> Any:
        """Fork, execute in parallel, then join."""
        # Fork: Execute tasks in parallel
        results = {}
        with ThreadPoolExecutor() as executor:
            future_to_name = {
                executor.submit(func, input_data): name
                for name, func in self.parallel_tasks
            }
            
            for future in as_completed(future_to_name):
                name = future_to_name[future]
                results[name] = future.result()
        
        # Join: Aggregate results
        if self.join_func:
            return self.join_func(results)
        
        return results

# Usage
fork_join = ForkJoinWorkflow()

fork_join.add_parallel_task("sum", lambda x: sum(x))
fork_join.add_parallel_task("avg", lambda x: sum(x) / len(x))
fork_join.add_parallel_task("max", lambda x: max(x))
fork_join.add_parallel_task("min", lambda x: min(x))

# Join function to aggregate
fork_join.set_join_function(lambda results: {
    "summary": f"Sum={results['sum']}, Avg={results['avg']:.2f}, "
               f"Max={results['max']}, Min={results['min']}"
})

result = fork_join.execute([1, 2, 3, 4, 5])
print(f"Fork-Join result: {result}\n")


# ============================================================================
# Example 7: Dynamic Task Generation
# ============================================================================

class DynamicWorkflow:
    """Generate tasks dynamically based on results."""
    
    def __init__(self, max_depth: int = 3):
        self.max_depth = max_depth
        self.results = []
        
    def execute(self, initial_task: Callable, input_data: Any, depth: int = 0):
        """Execute task and generate subtasks dynamically."""
        if depth >= self.max_depth:
            return
        
        print(f"{'  ' * depth}Executing at depth {depth}")
        result = initial_task(input_data)
        self.results.append(result)
        
        # Generate subtasks based on result
        if isinstance(result, dict) and "subtasks" in result:
            for subtask_data in result["subtasks"]:
                self.execute(initial_task, subtask_data, depth + 1)

# Usage
def recursive_task(data):
    """Task that may generate subtasks."""
    if isinstance(data, int) and data > 1:
        return {
            "value": data,
            "subtasks": [data // 2, data // 2]
        }
    return {"value": data}

workflow = DynamicWorkflow(max_depth=3)
workflow.execute(recursive_task, 8)
print(f"Generated {len(workflow.results)} tasks\n")


# ============================================================================
# Example 8: Event-Driven Workflow
# ============================================================================

class EventBus:
    """Simple event bus for event-driven workflows."""
    
    def __init__(self):
        self.handlers = defaultdict(list)
        
    def subscribe(self, event_type: str, handler: Callable):
        """Subscribe handler to event type."""
        self.handlers[event_type].append(handler)
    
    def publish(self, event_type: str, data: Any):
        """Publish event to all subscribers."""
        print(f"Event published: {event_type}")
        for handler in self.handlers[event_type]:
            handler(data)

class EventDrivenWorkflow:
    """Workflow driven by events."""
    
    def __init__(self):
        self.event_bus = EventBus()
        self.state = {}
        
    def register_handler(self, event_type: str, handler: Callable):
        """Register event handler."""
        self.event_bus.subscribe(event_type, handler)
    
    def emit_event(self, event_type: str, data: Any):
        """Emit event to trigger handlers."""
        self.event_bus.publish(event_type, data)
    
    def get_state(self) -> Dict:
        """Get current workflow state."""
        return self.state

# Usage
workflow = EventDrivenWorkflow()

# Register handlers
workflow.register_handler("data_received", 
    lambda data: print(f"  Handler 1: Processing {data}"))
workflow.register_handler("data_received", 
    lambda data: print(f"  Handler 2: Validating {data}"))
workflow.register_handler("processing_complete", 
    lambda data: print(f"  Handler: Saving {data}"))

# Emit events
workflow.emit_event("data_received", "input_data")
workflow.emit_event("processing_complete", "result")
print()


# ============================================================================
# Example 9: Workflow with Retry Logic
# ============================================================================

class RetryWorkflow:
    """Workflow with automatic retry on failure."""
    
    def __init__(self, max_retries: int = 3, backoff: float = 1.0):
        self.max_retries = max_retries
        self.backoff = backoff
        
    def execute_with_retry(self, task: Callable, input_data: Any) -> Any:
        """Execute task with retry logic."""
        for attempt in range(self.max_retries):
            try:
                print(f"Attempt {attempt + 1}/{self.max_retries}")
                result = task(input_data)
                print(f"Success on attempt {attempt + 1}")
                return result
            except Exception as e:
                print(f"Failed: {e}")
                if attempt < self.max_retries - 1:
                    wait_time = self.backoff * (2 ** attempt)
                    print(f"Retrying in {wait_time}s...")
                    time.sleep(wait_time)
                else:
                    print("Max retries reached")
                    raise

# Usage
workflow = RetryWorkflow(max_retries=3, backoff=0.1)

attempt_count = 0
def flaky_task(data):
    global attempt_count
    attempt_count += 1
    if attempt_count < 3:
        raise Exception("Temporary failure")
    return f"Success: {data}"

try:
    result = workflow.execute_with_retry(flaky_task, "test_data")
    print(f"Result: {result}\n")
except Exception as e:
    print(f"Final failure: {e}\n")


# ============================================================================
# Example 10: Workflow Composition
# ============================================================================

class ComposableWorkflow:
    """Compose multiple workflows together."""
    
    def __init__(self, name: str):
        self.name = name
        self.steps = []
        
    def add_step(self, step: Callable):
        """Add step to workflow."""
        self.steps.append(step)
        
    def execute(self, input_data: Any) -> Any:
        """Execute all steps."""
        print(f"Executing workflow: {self.name}")
        current_data = input_data
        
        for i, step in enumerate(self.steps):
            print(f"  Step {i + 1}")
            current_data = step(current_data)
        
        return current_data

class WorkflowComposer:
    """Compose workflows into larger workflows."""
    
    def __init__(self):
        self.workflows = {}
        
    def register_workflow(self, name: str, workflow: ComposableWorkflow):
        """Register a workflow."""
        self.workflows[name] = workflow
    
    def compose_sequential(self, workflow_names: List[str]) -> Callable:
        """Compose workflows sequentially."""
        def composed(input_data):
            current_data = input_data
            for name in workflow_names:
                if name in self.workflows:
                    current_data = self.workflows[name].execute(current_data)
            return current_data
        return composed
    
    def compose_parallel(self, workflow_names: List[str]) -> Callable:
        """Compose workflows in parallel."""
        def composed(input_data):
            results = {}
            with ThreadPoolExecutor() as executor:
                future_to_name = {
                    executor.submit(self.workflows[name].execute, input_data): name
                    for name in workflow_names if name in self.workflows
                }
                
                for future in as_completed(future_to_name):
                    name = future_to_name[future]
                    results[name] = future.result()
            
            return results
        return composed

# Usage
# Create sub-workflows
wf1 = ComposableWorkflow("DataPrep")
wf1.add_step(lambda x: f"Cleaned: {x}")
wf1.add_step(lambda x: f"Validated: {x}")

wf2 = ComposableWorkflow("Analysis")
wf2.add_step(lambda x: f"Analyzed: {x}")
wf2.add_step(lambda x: f"Summarized: {x}")

# Compose workflows
composer = WorkflowComposer()
composer.register_workflow("prep", wf1)
composer.register_workflow("analysis", wf2)

# Sequential composition
sequential = composer.compose_sequential(["prep", "analysis"])
result = sequential("raw_data")
print(f"Sequential result: {result}\n")

# Parallel composition
parallel = composer.compose_parallel(["prep", "analysis"])
results = parallel("raw_data")
print(f"Parallel results: {results}")
