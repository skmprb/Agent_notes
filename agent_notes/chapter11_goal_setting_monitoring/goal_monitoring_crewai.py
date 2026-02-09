# Goal Setting and Monitoring - CrewAI Example
# Minimal multi-agent implementation with separate execution and evaluation

from crewai import Agent, Task, Crew
import os

# Agent 1: Programmer (executes toward goal)
programmer = Agent(
    role="Python Programmer",
    goal="Write Python code that is simple, correct, and handles edge cases",
    backstory="Senior developer focused on clean, robust code",
    verbose=True,
    allow_delegation=False
)

# Agent 2: Evaluator (monitors goal achievement)
evaluator = Agent(
    role="Code Reviewer",
    goal="Verify code meets all quality goals: simplicity, correctness, edge case handling",
    backstory="Expert code reviewer with high standards",
    verbose=True,
    allow_delegation=False
)

# Agent 3: Refiner (adapts based on feedback)
refiner = Agent(
    role="Code Refiner",
    goal="Improve code based on reviewer feedback until all goals met",
    backstory="Specialist in iterative code improvement",
    verbose=True,
    allow_delegation=False
)

# Example 1: Sequential goal-oriented workflow
task1 = Task(
    description="Write a function to find the longest common prefix in a list of strings",
    agent=programmer,
    expected_output="Python function code"
)

task2 = Task(
    description="Review the code against goals: simple, correct, handles edge cases. Provide specific feedback.",
    agent=evaluator,
    expected_output="Review feedback with pass/fail for each goal"
)

task3 = Task(
    description="If any goals not met, refine the code based on feedback. Otherwise, approve.",
    agent=refiner,
    expected_output="Final code meeting all goals or refined version"
)

crew = Crew(
    agents=[programmer, evaluator, refiner],
    tasks=[task1, task2, task3],
    verbose=True
)

print("Example 1 - Multi-Agent Goal Coordination:")
result = crew.kickoff()
print(result)

# Example 2: Goal-driven research with monitoring
researcher = Agent(
    role="Research Agent",
    goal="Find 5 credible sources on the topic",
    backstory="Academic researcher",
    verbose=True
)

monitor = Agent(
    role="Progress Monitor",
    goal="Track if 5 sources found and all are credible",
    backstory="Quality assurance specialist",
    verbose=True
)

research_task = Task(
    description="Research AI safety and find 5 credible sources",
    agent=researcher,
    expected_output="List of 5 sources with citations"
)

monitor_task = Task(
    description="Verify 5 credible sources found. Report: GOAL MET or GOAL NOT MET",
    agent=monitor,
    expected_output="Goal status report"
)

crew2 = Crew(
    agents=[researcher, monitor],
    tasks=[research_task, monitor_task],
    verbose=True
)

print("\n" + "="*50)
print("Example 2 - Goal Monitoring with Separate Evaluator:")
result2 = crew2.kickoff()
print(result2)
