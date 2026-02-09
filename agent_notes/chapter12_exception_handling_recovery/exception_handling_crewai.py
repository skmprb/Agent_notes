# Exception Handling and Recovery - CrewAI Example
# Minimal multi-agent implementation with error handling roles

from crewai import Agent, Task, Crew
import os

# Example 1: Executor-ErrorHandler-Recovery Pattern

# Agent 1: Task Executor
executor = Agent(
    role="Task Executor",
    goal="Execute primary task using available tools",
    backstory="Attempts main operation, reports success or failure",
    verbose=True,
    allow_delegation=False
)

# Agent 2: Error Handler
error_handler = Agent(
    role="Error Handler",
    goal="Detect failures and implement recovery strategies",
    backstory="Monitors execution, applies retry/fallback logic when needed",
    verbose=True,
    allow_delegation=False
)

# Agent 3: Recovery Agent
recovery_agent = Agent(
    role="Recovery Specialist",
    goal="Restore system to stable state after errors",
    backstory="Implements rollback, escalation, or alternative approaches",
    verbose=True,
    allow_delegation=False
)

# Tasks
task1 = Task(
    description="Fetch customer data from database for customer ID 12345",
    agent=executor,
    expected_output="Customer data or error status"
)

task2 = Task(
    description="""
    Check if previous task failed.
    If failed, determine error type (transient/permanent).
    Apply appropriate strategy: retry for transient, fallback for permanent.
    """,
    agent=error_handler,
    expected_output="Recovery strategy applied or success confirmation"
)

task3 = Task(
    description="""
    If error persists after recovery attempts:
    - Use cached customer data if available
    - Escalate to human operator if critical
    - Provide graceful degradation response
    """,
    agent=recovery_agent,
    expected_output="Final result or escalation notice"
)

crew = Crew(
    agents=[executor, error_handler, recovery_agent],
    tasks=[task1, task2, task3],
    verbose=True
)

print("Example 1: Executor-ErrorHandler-Recovery Pattern")
result = crew.kickoff()
print(f"\nFinal Result:\n{result}")

# Example 2: Parallel Execution with Fallback

# Primary agent
primary_agent = Agent(
    role="Primary Data Fetcher",
    goal="Fetch data from primary API",
    backstory="Uses main data source",
    verbose=True
)

# Backup agent
backup_agent = Agent(
    role="Backup Data Fetcher",
    goal="Fetch data from backup API if primary fails",
    backstory="Provides redundancy",
    verbose=True
)

# Validator agent
validator = Agent(
    role="Data Validator",
    goal="Validate data quality and completeness",
    backstory="Ensures data meets requirements regardless of source",
    verbose=True
)

primary_task = Task(
    description="Fetch stock price for AAPL from primary API",
    agent=primary_agent,
    expected_output="Stock price or error"
)

backup_task = Task(
    description="If primary failed, fetch stock price from backup API",
    agent=backup_agent,
    expected_output="Stock price from backup or error"
)

validation_task = Task(
    description="Validate the stock price data is current and reasonable",
    agent=validator,
    expected_output="Validated stock price"
)

crew2 = Crew(
    agents=[primary_agent, backup_agent, validator],
    tasks=[primary_task, backup_task, validation_task],
    verbose=True
)

print("\n" + "="*50)
print("Example 2: Primary-Backup-Validation Pattern")
result2 = crew2.kickoff()
print(f"\nFinal Result:\n{result2}")

# Example 3: Circuit Breaker Pattern with Monitoring

# Service agent
service_agent = Agent(
    role="Service Caller",
    goal="Call external service",
    backstory="Executes service calls",
    verbose=True
)

# Monitor agent
monitor_agent = Agent(
    role="Service Monitor",
    goal="Track service health and failure rates",
    backstory="Implements circuit breaker logic: open circuit after 3 failures",
    verbose=True
)

# Fallback agent
fallback_service = Agent(
    role="Fallback Service",
    goal="Provide alternative when primary service unavailable",
    backstory="Activated when circuit is open",
    verbose=True
)

service_task = Task(
    description="Call weather API for New York",
    agent=service_agent,
    expected_output="Weather data or failure status"
)

monitor_task = Task(
    description="""
    Track service call results.
    If 3 consecutive failures, open circuit breaker.
    If circuit open, skip service calls for 60 seconds.
    """,
    agent=monitor_agent,
    expected_output="Circuit status and decision"
)

fallback_task = Task(
    description="If circuit open, provide cached weather data",
    agent=fallback_service,
    expected_output="Weather data from cache"
)

crew3 = Crew(
    agents=[service_agent, monitor_agent, fallback_service],
    tasks=[service_task, monitor_task, fallback_task],
    verbose=True
)

print("\n" + "="*50)
print("Example 3: Circuit Breaker with Monitoring")
result3 = crew3.kickoff()
print(f"\nFinal Result:\n{result3}")
