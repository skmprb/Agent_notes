# Human-in-the-Loop - CrewAI Example
# Minimal multi-agent implementation with human reviewer in workflow

from crewai import Agent, Task, Crew
import os

# Example 1: AI Generator + Human Reviewer Workflow

# AI Agent: Content Generator
content_generator = Agent(
    role="Content Generator",
    goal="Create high-quality marketing content",
    backstory="AI content creator specializing in marketing copy",
    verbose=True,
    allow_delegation=False
)

# Human Agent: Reviewer (simulated)
human_reviewer = Agent(
    role="Human Editor",
    goal="Review AI content for brand voice, accuracy, and quality",
    backstory="""Senior human editor with 10 years experience.
    Reviews all AI-generated content before publication.
    Approves, requests revisions, or rewrites as needed.""",
    verbose=True,
    allow_delegation=False
)

# Tasks
generate_task = Task(
    description="Write a blog post introduction about AI in healthcare (150 words)",
    agent=content_generator,
    expected_output="Blog post introduction draft"
)

review_task = Task(
    description="""Review the generated content.
    
    Check for:
    1. Brand voice consistency
    2. Factual accuracy
    3. Tone appropriateness
    4. Grammar and clarity
    
    Provide: APPROVED or NEEDS REVISION with specific feedback""",
    agent=human_reviewer,
    expected_output="Review decision with feedback"
)

crew1 = Crew(
    agents=[content_generator, human_reviewer],
    tasks=[generate_task, review_task],
    verbose=True
)

print("Example 1: AI Generator + Human Reviewer")
result1 = crew1.kickoff()
print(f"\nFinal Result:\n{result1}")

# Example 2: Escalation Workflow

# AI Agent: First-line Support
support_agent = Agent(
    role="AI Support Agent",
    goal="Handle customer inquiries, escalate complex issues",
    backstory="AI chatbot handling routine support questions",
    verbose=True
)

# Human Agent: Specialist
human_specialist = Agent(
    role="Human Support Specialist",
    goal="Handle escalated complex issues",
    backstory="""Senior support specialist handling cases escalated by AI.
    Expertise in complex troubleshooting and customer relations.""",
    verbose=True
)

# Tasks
support_task = Task(
    description="""Customer issue: "I've been charged twice for my subscription"
    
    Attempt to resolve. If unable or involves billing, escalate to human specialist.""",
    agent=support_agent,
    expected_output="Resolution or escalation decision"
)

specialist_task = Task(
    description="""If escalated, investigate the billing issue:
    1. Check transaction history
    2. Verify duplicate charge
    3. Process refund if needed
    4. Provide resolution to customer""",
    agent=human_specialist,
    expected_output="Final resolution"
)

crew2 = Crew(
    agents=[support_agent, human_specialist],
    tasks=[support_task, specialist_task],
    verbose=True
)

print("\n" + "="*50)
print("Example 2: Escalation Workflow")
result2 = crew2.kickoff()
print(f"\nFinal Result:\n{result2}")

# Example 3: Approval Chain

# AI Agent: Report Generator
report_generator = Agent(
    role="Report Generator",
    goal="Create financial reports from data",
    backstory="AI system generating automated financial reports",
    verbose=True
)

# Human Agent: Approver
human_approver = Agent(
    role="Financial Approver",
    goal="Review and approve financial reports before distribution",
    backstory="""CFO who must approve all financial reports.
    Checks accuracy, compliance, and presentation.
    Has final authority on all financial communications.""",
    verbose=True
)

# Tasks
report_task = Task(
    description="Generate Q4 financial summary report with key metrics",
    agent=report_generator,
    expected_output="Draft financial report"
)

approval_task = Task(
    description="""Review the financial report for:
    1. Accuracy of figures
    2. Regulatory compliance
    3. Clarity of presentation
    
    Decision: APPROVED FOR DISTRIBUTION or REQUIRES CHANGES""",
    agent=human_approver,
    expected_output="Approval decision"
)

crew3 = Crew(
    agents=[report_generator, human_approver],
    tasks=[report_task, approval_task],
    verbose=True
)

print("\n" + "="*50)
print("Example 3: Approval Chain")
result3 = crew3.kickoff()
print(f"\nFinal Result:\n{result3}")

# Example 4: Feedback Loop

# AI Agent: Code Generator
code_generator = Agent(
    role="Code Generator",
    goal="Generate Python code based on requirements",
    backstory="AI coding assistant",
    verbose=True
)

# Human Agent: Code Reviewer
code_reviewer = Agent(
    role="Senior Developer",
    goal="Review code quality, security, and best practices",
    backstory="""Senior developer reviewing AI-generated code.
    Provides detailed feedback for improvements.
    Ensures code meets production standards.""",
    verbose=True
)

# Tasks
code_task = Task(
    description="Write a Python function to validate email addresses",
    agent=code_generator,
    expected_output="Python code"
)

review_code_task = Task(
    description="""Review the code for:
    1. Correctness
    2. Security (regex injection, etc.)
    3. Edge case handling
    4. Code style
    
    Provide specific feedback for improvements.""",
    agent=code_reviewer,
    expected_output="Code review with feedback"
)

crew4 = Crew(
    agents=[code_generator, code_reviewer],
    tasks=[code_task, review_code_task],
    verbose=True
)

print("\n" + "="*50)
print("Example 4: Feedback Loop")
result4 = crew4.kickoff()
print(f"\nFinal Result:\n{result4}")
