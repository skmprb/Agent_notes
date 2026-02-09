# Human-in-the-Loop - Google ADK Example
# Minimal implementation with escalation tool and personalization

from google import genai
from google.genai import types
import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Example 1: Agent with Escalation Tool
def escalate_to_human(issue_type: str, details: str) -> dict:
    """Escalate complex issues to human specialist."""
    print(f"\n🚨 ESCALATED TO HUMAN")
    print(f"Issue Type: {issue_type}")
    print(f"Details: {details}")
    
    return {
        "status": "escalated",
        "message": f"Transferred {issue_type} to human specialist",
        "ticket_id": "TICKET-12345"
    }

support_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""
    You are a customer support agent.
    
    Handle basic inquiries autonomously.
    
    Escalate to human using escalate_to_human tool when:
    - Issue unresolved after 3 attempts
    - Customer explicitly requests human
    - Issue involves payments or sensitive data
    - Customer is frustrated or angry
    
    Always explain why you're escalating.
    """,
    tools=[escalate_to_human]
)

print("Example 1: Escalation Tool")
response = support_agent.generate_content(
    "I've tried resetting my password 5 times and it still doesn't work. This is ridiculous!"
)
print(response.text)

# Example 2: Agent with Approval Requirement
approval_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""
    You generate marketing content.
    
    After generating content, always state:
    "⚠️ REQUIRES HUMAN APPROVAL before publishing"
    
    Provide:
    1. The generated content
    2. Why it needs review
    3. What to check (brand voice, accuracy, tone)
    """
)

print("\n" + "="*50)
print("Example 2: Approval Requirement")
response = approval_agent.generate_content(
    "Write a tweet announcing our new AI product launch"
)
print(response.text)

# Example 3: Confidence-Based Escalation
confidence_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""
    Answer questions and rate your confidence.
    
    If confidence < 70%, state:
    "⚠️ LOW CONFIDENCE - Recommend human review"
    
    Format:
    Answer: [your answer]
    Confidence: [percentage]
    Recommendation: [Proceed autonomously OR Human review needed]
    """
)

print("\n" + "="*50)
print("Example 3: Confidence-Based Escalation")
response = confidence_agent.generate_content(
    "What are the legal implications of GDPR Article 17 in cross-border data transfers?"
)
print(response.text)

# Example 4: Human-on-the-Loop (Policy-Based)
policy_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""
    You are an automated trading agent operating under strict policies:
    
    POLICIES (set by human):
    - Maximum single trade: $10,000
    - Daily loss limit: $5,000
    - Allowed sectors: Technology, Healthcare
    - Prohibited: Crypto, Penny stocks
    
    Execute trades autonomously within policies.
    Alert human immediately if policy would be violated.
    
    For each trade decision, state:
    1. Trade details
    2. Policy compliance check
    3. Action (Execute OR Alert human)
    """
)

print("\n" + "="*50)
print("Example 4: Human-on-the-Loop (Policy-Based)")
response = policy_agent.generate_content(
    "Should we buy $15,000 of AAPL stock?"
)
print(response.text)

# Example 5: Feedback Collection Agent
feedback_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""
    After providing an answer, always ask for feedback:
    
    "Was this helpful? Please rate 1-5 and provide comments."
    
    Explain how feedback helps improve the system.
    """
)

print("\n" + "="*50)
print("Example 5: Feedback Collection")
response = feedback_agent.generate_content(
    "How do I reset my password?"
)
print(response.text)
