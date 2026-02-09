# Chapter 6: Planning Pattern

## Overview
Planning is the ability for an agent to formulate a sequence of actions to move from an initial state towards a goal state, enabling foresight and strategic problem-solving for complex tasks.

## Key Concepts

### What is Planning?
- **Core Task**: Autonomously chart a course to achieve a goal
- **Process**: Understand initial state → Define goal state → Discover optimal action sequence
- **Dynamic**: Plan created in response to request, not predetermined
- **Adaptability**: Incorporate new information and navigate obstacles

### Planning Agent as Specialist
- **Delegation Model**: Delegate complex goal to specialist agent
- **Define "What"**: Objective and constraints
- **Agent Discovers "How"**: Optimal sequence of actions
- **Not Predetermined**: Plan emerges from analysis, not scripted

### Adaptability vs Predictability Trade-off

#### When to Use Dynamic Planning
- Solution path is **unknown** or **variable**
- Problem requires **discovery** of approach
- Environment is **dynamic** with changing constraints
- Multiple valid paths exist

#### When to Use Fixed Workflow
- Solution is **well-understood** and **repeatable**
- Process is **standardized** and **predictable**
- Consistency and reliability are **critical**
- Risk of unpredictable behavior must be **minimized**

### Key Question
**Does the "how" need to be discovered, or is it already known?**

## Core Components

### 1. Initial State Analysis
- Understand current conditions
- Identify available resources
- Recognize constraints (budget, time, participants)

### 2. Goal State Definition
- Clear objective specification
- Success criteria
- Desired outcomes

### 3. Action Sequence Generation
- Break down into sub-tasks
- Establish dependencies
- Optimize for efficiency

### 4. Adaptive Re-planning
- Monitor execution progress
- Detect obstacles or failures
- Formulate alternative approaches
- Update plan dynamically

## Practical Applications

### 1. Procedural Task Automation
- **Use Case**: Employee onboarding
- **Planning**: Decompose into sub-tasks
  - Create system accounts
  - Assign training modules
  - Coordinate with departments
- **Execution**: Logical order with dependency management
- **Benefit**: Orchestrated complex workflow

### 2. Robotics and Autonomous Navigation
- **Use Case**: Path planning for robot
- **Planning**: State-space traversal
  - Generate path from initial to goal state
  - Optimize for time/energy
  - Adhere to constraints (obstacles, regulations)
- **Benefit**: Efficient, safe navigation

### 3. Structured Information Synthesis
- **Use Case**: Research report generation
- **Planning**: Multi-phase approach
  - Information gathering
  - Data summarization
  - Content structuring
  - Iterative refinement
- **Benefit**: Comprehensive, organized output

### 4. Multi-Step Problem Resolution
- **Use Case**: Customer support
- **Planning**: Systematic approach
  - Diagnosis
  - Solution implementation
  - Escalation if needed
- **Benefit**: Coherent problem-solving

### 5. Competitive Analysis
- **Use Case**: Market research
- **Planning**: Data collection strategy
  - Market trends analysis
  - Competitor specifications
  - Public sentiment tracking
  - Marketing strategy review
- **Benefit**: Comprehensive competitive intelligence

### 6. Academic Literature Review
- **Use Case**: Research exploration
- **Planning**: Systematic review
  - Identify foundational papers
  - Trace concept development
  - Map emerging research fronts
- **Benefit**: Accelerated initial research phase

## Google DeepResearch

### Architecture
- **Agent-based system** for autonomous information retrieval
- **Multi-step agentic pipeline** with iterative Google Search queries
- **Long-running process** with asynchronous execution
- **Collaborative planning** with user review and modification

### Process Flow

#### 1. Plan Generation
- Deconstruct user prompt into multi-point research plan
- Present plan to user for review/modification
- Collaborative shaping of research trajectory

#### 2. Iterative Search-and-Analysis Loop
- Dynamic query formulation based on gathered information
- Active knowledge gap identification
- Data corroboration and discrepancy resolution
- Hundreds of sources analyzed

#### 3. Information Synthesis
- Critical evaluation of collected information
- Identify major themes
- Organize into coherent narrative
- Structure with logical sections

#### 4. Final Output
- Multi-page structured report
- Inline citations to original sources
- Interactive features (audio overview, charts, links)
- Full list of consulted sources
- Complete transparency and verification capability

### Key Features
- **Asynchronous Management**: Resilient to failures, user can disengage
- **Document Integration**: Combine private sources with web research
- **Structured Output**: Not concatenated findings, but coherent narrative
- **Source Transparency**: Explicit list of all searched/consulted sources

### Benefits
- **Time Efficiency**: Automates manual data acquisition
- **Comprehensiveness**: Processes larger volume than human researcher
- **Reduced Bias**: Broader scope reduces selection bias
- **Critical Information**: Uncovers less obvious but important data

## OpenAI Deep Research API

### Overview
- **Specialized tool** for automating complex research tasks
- **Agentic model** that independently reasons, plans, and synthesizes
- **Autonomous breakdown** of high-level query into sub-questions
- **Built-in web search** with structured, citation-rich reports

### Models
- **o3-deep-research-2025-06-26**: High-quality synthesis
- **o4-mini-deep-research-2025-06-26**: Faster, latency-sensitive applications

### Key Benefits

#### 1. Structured, Cited Output
- Well-organized reports
- Inline citations linked to source metadata
- Verifiable, data-backed claims

#### 2. Transparency
- Exposes all intermediate steps
- Shows agent's reasoning
- Displays specific web search queries
- Reveals code execution
- Enables debugging and analysis

#### 3. Extensibility
- Supports Model Context Protocol (MCP)
- Connect to private knowledge bases
- Blend public web research with proprietary data
- Custom tool integration

### API Usage Pattern
```python
response = client.responses.create(
    model="o3-deep-research-2025-06-26",
    input=[system_message, user_query],
    reasoning={"summary": "auto"},
    tools=[{"type": "web_search_preview"}]
)
```

### Output Components
- **Final Report**: Synthesized research document
- **Annotations**: Inline citations with metadata
- **Reasoning Steps**: Internal plans and summaries
- **Web Search Calls**: Exact queries executed
- **Code Execution**: Any code run by agent

## Implementation Patterns

### CrewAI Planning Pattern
```python
# Agent with planning capability
planner_agent = Agent(
    role='Planner and Executor',
    goal='Plan and execute complex task',
    backstory='Expert in creating actionable plans'
)

# Task requiring planning
task = Task(
    description='1. Create plan\n2. Execute based on plan',
    expected_output='Plan section + Execution results',
    agent=planner_agent
)
```

### Key Characteristics
1. **Explicit Planning Step**: Task description includes planning phase
2. **Structured Output**: Separate plan and execution sections
3. **Sequential Process**: Plan first, then execute
4. **Clear Expectations**: Defined output format

## Planning vs Execution

### Planning Agent
- **Focus**: Strategy and approach
- **Output**: Sequence of actions
- **Adaptability**: High, can re-plan
- **Use When**: Solution path unknown

### Execution Agent
- **Focus**: Task completion
- **Output**: Direct results
- **Adaptability**: Low, follows script
- **Use When**: Solution path known

## Key Takeaways

1. **Goal Decomposition**: Breaks complex goals into actionable, sequential steps
2. **Multi-Step Tasks**: Essential for workflow automation and complex environments
3. **LLM Capability**: Can generate step-by-step approaches from task descriptions
4. **Explicit Prompting**: Designing tasks to require planning encourages this behavior
5. **Google DeepResearch**: Agent that reflects, plans, and executes using Google Search
6. **OpenAI Deep Research**: API for programmatic access to planning and research
7. **Adaptability**: Plans can evolve based on new information and obstacles

## At a Glance

**What**: Complex problems require foresight and multiple steps. Without structured approach, systems struggle with multifaceted requests involving dependencies. Difficult to break down high-level objectives into manageable tasks. Leads to incomplete or incorrect results.

**Why**: Planning pattern provides standardized solution by creating coherent plan first. Decomposes high-level objective into actionable steps/sub-goals. Manages complex workflows, orchestrates tools, handles dependencies logically. LLMs generate plausible plans from training data. Transforms reactive agent into strategic executor.

**Rule of Thumb**: Use when request too complex for single action/tool. Ideal for multi-step processes (research reports, employee onboarding, competitive analysis). Apply when task requires interdependent operations for synthesized outcome.

## Visual Pattern

```
High-Level Goal
      ↓
┌─────────────┐
│   Planning  │
│   Phase     │
└──────┬──────┘
       ↓
┌──────────────────────┐
│ Generated Plan:      │
│ 1. Sub-task A        │
│ 2. Sub-task B        │
│ 3. Sub-task C        │
└──────┬───────────────┘
       ↓
┌──────────────────────┐
│ Execution Phase      │
│ Execute A → Execute B│
│ → Execute C          │
└──────┬───────────────┘
       ↓
  ┌────────┐
  │Obstacle│
  └────┬───┘
       ↓
┌──────────────┐
│  Re-planning │
│  (Adaptive)  │
└──────┬───────┘
       ↓
  Final Goal
```

## Best Practices

1. **Clear Goal Definition**: Specify objectives and constraints explicitly
2. **Structured Planning**: Break down into logical, manageable steps
3. **Dependency Management**: Identify and handle task dependencies
4. **Progress Monitoring**: Track execution and detect issues
5. **Adaptive Re-planning**: Prepare for obstacles and alternative paths
6. **User Collaboration**: Allow review and modification of plans
7. **Transparency**: Expose reasoning and intermediate steps
8. **Source Attribution**: Provide citations and verification paths
9. **Iterative Refinement**: Continuously improve based on feedback
10. **Balance Autonomy**: Choose appropriate level of agent independence

## Comparison: Planning Approaches

| Aspect | Google DeepResearch | OpenAI Deep Research | CrewAI Planning |
|--------|---------------------|----------------------|-----------------|
| Execution | Asynchronous, long-running | API-based, programmatic | Synchronous, task-based |
| Planning | Collaborative with user | Autonomous | Agent-driven |
| Transparency | Full source list | Intermediate steps exposed | Task-level visibility |
| Adaptability | Dynamic query refinement | Reasoning-based adaptation | Sequential execution |
| Output | Multi-page report with citations | Structured report with annotations | Plan + execution results |

## References

1. [Google DeepResearch (Gemini Feature)](https://gemini.google.com)
2. [OpenAI - Introducing Deep Research](https://openai.com/index/introducing-deep-research/)
3. [Perplexity - Introducing Perplexity Deep Research](https://www.perplexity.ai/)
4. [CrewAI Documentation](https://docs.crewai.com/)
