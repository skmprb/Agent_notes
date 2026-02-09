"""
Memory Management Pattern Example - Chapter 8 (Google ADK)
Demonstrates Session, State management, and MemoryService usage
"""

import time
from google.adk.agents import LlmAgent
from google.adk.sessions import InMemorySessionService, Session
from google.adk.runners import Runner
from google.adk.memory import InMemoryMemoryService
from google.adk.tools.tool_context import ToolContext
from google.genai.types import Content, Part

# ============================================================================
# Example 1: Simple State Management with output_key
# ============================================================================

print("="*60)
print("Example 1: Simple State Management with output_key")
print("="*60)

# Define an LlmAgent with an output_key
greeting_agent = LlmAgent(
    name="Greeter",
    model="gemini-2.0-flash",
    instruction="Generate a short, friendly greeting.",
    output_key="last_greeting"  # Automatically saves response to state
)

# Setup Runner and Session
app_name, user_id, session_id = "state_app", "user1", "session1"
session_service = InMemorySessionService()
runner = Runner(
    agent=greeting_agent,
    app_name=app_name,
    session_service=session_service
)
session = session_service.create_session(
    app_name=app_name,
    user_id=user_id,
    session_id=session_id
)

print(f"Initial state: {session.state}")

# Run the Agent
user_message = Content(parts=[Part(text="Hello")])
print("\n--- Running the agent ---")
for event in runner.run(
    user_id=user_id,
    session_id=session_id,
    new_message=user_message
):
    if event.is_final_response():
        print("Agent responded.")

# Check Updated State
updated_session = session_service.get_session(app_name, user_id, session_id)
print(f"\nState after agent run: {updated_session.state}")

# ============================================================================
# Example 2: Complex State Management with Tools
# ============================================================================

print("\n" + "="*60)
print("Example 2: Complex State Management with Tools")
print("="*60)

def log_user_login(tool_context: ToolContext) -> dict:
    """
    Updates the session state upon a user login event.
    
    Args:
        tool_context: Automatically provided by ADK, gives access to session state.
    
    Returns:
        A dictionary confirming the action was successful.
    """
    state = tool_context.state
    
    # Update multiple state keys with different prefixes
    login_count = state.get("user:login_count", 0) + 1
    state["user:login_count"] = login_count
    state["task_status"] = "active"
    state["user:last_login_ts"] = time.time()
    state["temp:validation_needed"] = True
    
    print("State updated from within the `log_user_login` tool.")
    
    return {
        "status": "success",
        "message": f"User login tracked. Total logins: {login_count}."
    }

# Setup
session_service2 = InMemorySessionService()
app_name2, user_id2, session_id2 = "state_app_tool", "user3", "session3"
session2 = session_service2.create_session(
    app_name=app_name2,
    user_id=user_id2,
    session_id=session_id2,
    state={"user:login_count": 0, "task_status": "idle"}
)
print(f"Initial state: {session2.state}")

# Simulate tool call (in real app, ADK Runner does this)
from google.adk.tools.tool_context import InvocationContext
mock_context = ToolContext(
    invocation_context=InvocationContext(
        app_name=app_name2,
        user_id=user_id2,
        session_id=session_id2,
        session=session2,
        session_service=session_service2
    )
)

# Execute the tool
result = log_user_login(mock_context)
print(f"Tool result: {result}")

# Check updated state
updated_session2 = session_service2.get_session(app_name2, user_id2, session_id2)
print(f"State after tool execution: {updated_session2.state}")

# ============================================================================
# Example 3: Long-Term Memory with MemoryService
# ============================================================================

print("\n" + "="*60)
print("Example 3: Long-Term Memory with MemoryService")
print("="*60)

# Initialize MemoryService
memory_service = InMemoryMemoryService()

# Create a session with some conversation
session_service3 = InMemorySessionService()
app_name3, user_id3, session_id3 = "memory_app", "user5", "session5"
session3 = session_service3.create_session(
    app_name=app_name3,
    user_id=user_id3,
    session_id=session_id3
)

print("Adding session to long-term memory...")
# In a real scenario, this would extract and store conversation content
# For demonstration, we'll show the concept
print(f"Session {session_id3} would be analyzed and stored in long-term memory")

# Simulate memory search
print("\nSearching long-term memory...")
print("In production, this would perform semantic search across stored memories")
print("Example: memory_service.search_memory(query='user preferences')")

# ============================================================================
# Summary
# ============================================================================

print("\n" + "="*60)
print("Memory Management Examples Completed")
print("="*60)
print("\nKey Concepts Demonstrated:")
print("1. Simple state management with output_key")
print("2. Complex state updates with tools and prefixes")
print("3. Long-term memory concept with MemoryService")
print("\nState Prefixes Used:")
print("- No prefix: Session-specific")
print("- user:: Associated with user across sessions")
print("- app:: Shared among all users")
print("- temp:: Current turn only, not persisted")
