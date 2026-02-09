"""
Chapter 22: Orchestration & Workflow Patterns - LangGraph Implementation
Minimal examples using LangGraph for agent workflow orchestration.
"""

from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage

# ============================================================================
# Example 1: Sequential Agent Workflow
# ============================================================================

class ResearchState(TypedDict):
    """State for research workflow."""
    topic: str
    literature: str
    hypothesis: str
    experiment: str
    result: str

def literature_review(state: ResearchState) -> ResearchState:
    """Review literature."""
    state["literature"] = f"Literature review on {state['topic']}"
    print(f"Step 1: {state['literature']}")
    return state

def generate_hypothesis(state: ResearchState) -> ResearchState:
    """Generate hypothesis."""
    state["hypothesis"] = f"Hypothesis based on {state['literature']}"
    print(f"Step 2: {state['hypothesis']}")
    return state

def design_experiment(state: ResearchState) -> ResearchState:
    """Design experiment."""
    state["experiment"] = f"Experiment for {state['hypothesis']}"
    print(f"Step 3: {state['experiment']}")
    return state

# Build workflow
workflow = StateGraph(ResearchState)
workflow.add_node("review", literature_review)
workflow.add_node("hypothesis", generate_hypothesis)
workflow.add_node("experiment", design_experiment)

workflow.set_entry_point("review")
workflow.add_edge("review", "hypothesis")
workflow.add_edge("hypothesis", "experiment")
workflow.add_edge("experiment", END)

app = workflow.compile()

# Execute
result = app.invoke({"topic": "quantum computing"})
print(f"\nFinal state: {result}\n")


# ============================================================================
# Example 2: Conditional Routing Workflow
# ============================================================================

class TaskState(TypedDict):
    """State for task workflow."""
    task: str
    priority: str
    assigned: str
    status: str

def classify_priority(state: TaskState) -> TaskState:
    """Classify task priority."""
    if "urgent" in state["task"].lower():
        state["priority"] = "high"
    elif "important" in state["task"].lower():
        state["priority"] = "medium"
    else:
        state["priority"] = "low"
    print(f"Priority: {state['priority']}")
    return state

def route_by_priority(state: TaskState) -> str:
    """Route based on priority."""
    return state["priority"]

def handle_high_priority(state: TaskState) -> TaskState:
    """Handle high priority tasks."""
    state["assigned"] = "Senior Agent"
    state["status"] = "immediate"
    print(f"Routed to: {state['assigned']}")
    return state

def handle_medium_priority(state: TaskState) -> TaskState:
    """Handle medium priority tasks."""
    state["assigned"] = "Regular Agent"
    state["status"] = "scheduled"
    print(f"Routed to: {state['assigned']}")
    return state

def handle_low_priority(state: TaskState) -> TaskState:
    """Handle low priority tasks."""
    state["assigned"] = "Queue"
    state["status"] = "queued"
    print(f"Routed to: {state['assigned']}")
    return state

# Build conditional workflow
workflow = StateGraph(TaskState)
workflow.add_node("classify", classify_priority)
workflow.add_node("high", handle_high_priority)
workflow.add_node("medium", handle_medium_priority)
workflow.add_node("low", handle_low_priority)

workflow.set_entry_point("classify")
workflow.add_conditional_edges(
    "classify",
    route_by_priority,
    {
        "high": "high",
        "medium": "medium",
        "low": "low"
    }
)
workflow.add_edge("high", END)
workflow.add_edge("medium", END)
workflow.add_edge("low", END)

app = workflow.compile()

# Test different priorities
for task in ["urgent bug fix", "important feature", "minor update"]:
    print(f"\nTask: {task}")
    result = app.invoke({"task": task})


# ============================================================================
# Example 3: Parallel Processing with LangGraph
# ============================================================================

class AnalysisState(TypedDict):
    """State for parallel analysis."""
    data: str
    sentiment: str
    entities: str
    summary: str
    complete: bool

def analyze_sentiment(state: AnalysisState) -> AnalysisState:
    """Analyze sentiment."""
    state["sentiment"] = f"Sentiment of '{state['data']}': positive"
    print(f"Sentiment analysis complete")
    return state

def extract_entities(state: AnalysisState) -> AnalysisState:
    """Extract entities."""
    state["entities"] = f"Entities in '{state['data']}': [person, org]"
    print(f"Entity extraction complete")
    return state

def generate_summary(state: AnalysisState) -> AnalysisState:
    """Generate summary."""
    state["summary"] = f"Summary of '{state['data']}'"
    print(f"Summary generation complete")
    return state

def aggregate_results(state: AnalysisState) -> AnalysisState:
    """Aggregate all results."""
    state["complete"] = True
    print(f"All analyses complete")
    return state

# Build parallel workflow
workflow = StateGraph(AnalysisState)
workflow.add_node("sentiment", analyze_sentiment)
workflow.add_node("entities", extract_entities)
workflow.add_node("summary", generate_summary)
workflow.add_node("aggregate", aggregate_results)

workflow.set_entry_point("sentiment")
workflow.set_entry_point("entities")
workflow.set_entry_point("summary")

workflow.add_edge("sentiment", "aggregate")
workflow.add_edge("entities", "aggregate")
workflow.add_edge("summary", "aggregate")
workflow.add_edge("aggregate", END)

app = workflow.compile()

result = app.invoke({"data": "Sample text for analysis"})
print(f"\nFinal result: {result}\n")


# ============================================================================
# Example 4: Loop and Retry Pattern
# ============================================================================

class ProcessState(TypedDict):
    """State for process with retries."""
    data: str
    attempts: int
    max_attempts: int
    success: bool
    result: str

def process_data(state: ProcessState) -> ProcessState:
    """Process data with potential failure."""
    state["attempts"] += 1
    print(f"Attempt {state['attempts']}/{state['max_attempts']}")
    
    # Simulate success after 2 attempts
    if state["attempts"] >= 2:
        state["success"] = True
        state["result"] = f"Processed: {state['data']}"
    else:
        state["success"] = False
    
    return state

def should_retry(state: ProcessState) -> str:
    """Decide whether to retry."""
    if state["success"]:
        return "complete"
    elif state["attempts"] < state["max_attempts"]:
        return "retry"
    else:
        return "failed"

def handle_failure(state: ProcessState) -> ProcessState:
    """Handle final failure."""
    state["result"] = "Failed after max attempts"
    print(f"Processing failed")
    return state

# Build retry workflow
workflow = StateGraph(ProcessState)
workflow.add_node("process", process_data)
workflow.add_node("failed", handle_failure)

workflow.set_entry_point("process")
workflow.add_conditional_edges(
    "process",
    should_retry,
    {
        "retry": "process",
        "complete": END,
        "failed": "failed"
    }
)
workflow.add_edge("failed", END)

app = workflow.compile()

result = app.invoke({
    "data": "test_data",
    "attempts": 0,
    "max_attempts": 3,
    "success": False
})
print(f"\nFinal result: {result['result']}\n")


# ============================================================================
# Example 5: Multi-Agent Collaboration Workflow
# ============================================================================

class CollaborationState(TypedDict):
    """State for multi-agent collaboration."""
    task: str
    research: str
    draft: str
    review: str
    final: str

def researcher_agent(state: CollaborationState) -> CollaborationState:
    """Research agent gathers information."""
    state["research"] = f"Research findings for: {state['task']}"
    print(f"Researcher: {state['research']}")
    return state

def writer_agent(state: CollaborationState) -> CollaborationState:
    """Writer agent creates draft."""
    state["draft"] = f"Draft based on: {state['research']}"
    print(f"Writer: {state['draft']}")
    return state

def reviewer_agent(state: CollaborationState) -> CollaborationState:
    """Reviewer agent provides feedback."""
    state["review"] = f"Review of: {state['draft']}"
    print(f"Reviewer: {state['review']}")
    return state

def should_revise(state: CollaborationState) -> str:
    """Decide if revision needed."""
    # Simple logic: revise once
    if "final" not in state or not state["final"]:
        return "revise"
    return "complete"

def finalize(state: CollaborationState) -> CollaborationState:
    """Finalize document."""
    state["final"] = f"Final version incorporating: {state['review']}"
    print(f"Final: {state['final']}")
    return state

# Build collaboration workflow
workflow = StateGraph(CollaborationState)
workflow.add_node("research", researcher_agent)
workflow.add_node("write", writer_agent)
workflow.add_node("review", reviewer_agent)
workflow.add_node("finalize", finalize)

workflow.set_entry_point("research")
workflow.add_edge("research", "write")
workflow.add_edge("write", "review")
workflow.add_conditional_edges(
    "review",
    should_revise,
    {
        "revise": "finalize",
        "complete": END
    }
)
workflow.add_edge("finalize", END)

app = workflow.compile()

result = app.invoke({"task": "Write article on AI agents"})
print(f"\nCollaboration complete\n")


# ============================================================================
# Example 6: Dynamic Workflow with LLM Decision Making
# ============================================================================

class DynamicState(TypedDict):
    """State for dynamic workflow."""
    query: str
    complexity: str
    approach: str
    result: str

def assess_complexity(state: DynamicState) -> DynamicState:
    """Assess query complexity."""
    # Simple heuristic
    if len(state["query"].split()) > 10:
        state["complexity"] = "complex"
    else:
        state["complexity"] = "simple"
    print(f"Complexity: {state['complexity']}")
    return state

def route_by_complexity(state: DynamicState) -> str:
    """Route based on complexity."""
    return state["complexity"]

def simple_approach(state: DynamicState) -> DynamicState:
    """Handle simple queries."""
    state["approach"] = "direct"
    state["result"] = f"Quick answer to: {state['query']}"
    print(f"Simple approach: {state['result']}")
    return state

def complex_approach(state: DynamicState) -> DynamicState:
    """Handle complex queries."""
    state["approach"] = "multi-step"
    state["result"] = f"Detailed analysis of: {state['query']}"
    print(f"Complex approach: {state['result']}")
    return state

# Build dynamic workflow
workflow = StateGraph(DynamicState)
workflow.add_node("assess", assess_complexity)
workflow.add_node("simple", simple_approach)
workflow.add_node("complex", complex_approach)

workflow.set_entry_point("assess")
workflow.add_conditional_edges(
    "assess",
    route_by_complexity,
    {
        "simple": "simple",
        "complex": "complex"
    }
)
workflow.add_edge("simple", END)
workflow.add_edge("complex", END)

app = workflow.compile()

# Test different query complexities
for query in ["What is AI?", "Explain the implications of quantum computing on cryptography and security"]:
    print(f"\nQuery: {query}")
    result = app.invoke({"query": query})
