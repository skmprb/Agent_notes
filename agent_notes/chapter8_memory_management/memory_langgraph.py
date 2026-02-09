"""
Memory Management Pattern Example - Chapter 8 (LangGraph)
Demonstrates InMemoryStore and long-term memory types (Semantic, Episodic, Procedural)
"""

from langgraph.store.memory import InMemoryStore

# ============================================================================
# Example 1: Basic Store Operations
# ============================================================================

print("="*60)
print("Example 1: Basic Store Operations")
print("="*60)

# Placeholder embedding function (in production, use real embeddings)
def embed(texts: list[str]) -> list[list[float]]:
    """Simple mock embedding function"""
    return [[1.0, 2.0] for _ in texts]

# Initialize an in-memory store
store = InMemoryStore(index={"embed": embed, "dims": 2})

# Define a namespace for a specific user and application context
user_id = "my-user"
application_context = "chitchat"
namespace = (user_id, application_context)

# 1. Put a memory into the store
print("\n1. Putting memory into store...")
store.put(
    namespace,
    "a-memory",  # The key for this memory
    {
        "rules": [
            "User likes short, direct language",
            "User only speaks English & python",
        ],
        "my-key": "my-value",
    },
)
print("Memory stored successfully")

# 2. Get the memory by its namespace and key
print("\n2. Getting memory from store...")
item = store.get(namespace, "a-memory")
print(f"Retrieved Item: {item}")

# 3. Search for memories within the namespace
print("\n3. Searching memories...")
items = store.search(
    namespace,
    filter={"my-key": "my-value"},
    query="language preferences"
)
print(f"Search Results: {items}")

# ============================================================================
# Example 2: Semantic Memory (Facts)
# ============================================================================

print("\n" + "="*60)
print("Example 2: Semantic Memory - User Preferences")
print("="*60)

# Store user preferences as semantic memory
user_namespace = ("user_123", "preferences")

store.put(
    user_namespace,
    "dietary",
    {
        "type": "semantic",
        "preferences": ["vegetarian", "no nuts", "loves spicy food"],
        "last_updated": "2024-01-15"
    }
)

store.put(
    user_namespace,
    "communication",
    {
        "type": "semantic",
        "style": "concise",
        "language": "English",
        "tone": "professional"
    }
)

print("Semantic memories stored:")
print("- Dietary preferences")
print("- Communication style")

# Retrieve semantic memory
dietary_prefs = store.get(user_namespace, "dietary")
print(f"\nRetrieved dietary preferences: {dietary_prefs}")

# ============================================================================
# Example 3: Episodic Memory (Experiences)
# ============================================================================

print("\n" + "="*60)
print("Example 3: Episodic Memory - Past Interactions")
print("="*60)

# Store past successful interactions as episodic memory
episodic_namespace = ("user_123", "episodes")

store.put(
    episodic_namespace,
    "booking_success_1",
    {
        "type": "episodic",
        "task": "hotel_booking",
        "steps": [
            "User requested hotel in Paris",
            "Agent searched available hotels",
            "User selected 4-star option",
            "Agent completed booking"
        ],
        "outcome": "success",
        "timestamp": "2024-01-10"
    }
)

store.put(
    episodic_namespace,
    "troubleshooting_1",
    {
        "type": "episodic",
        "task": "technical_support",
        "steps": [
            "User reported login issue",
            "Agent checked account status",
            "Agent reset password",
            "User confirmed access restored"
        ],
        "outcome": "success",
        "timestamp": "2024-01-12"
    }
)

print("Episodic memories stored:")
print("- Successful hotel booking interaction")
print("- Successful troubleshooting interaction")

# Search for similar past experiences
similar_episodes = store.search(
    episodic_namespace,
    query="booking problem resolution"
)
print(f"\nSimilar past experiences found: {len(similar_episodes)}")

# ============================================================================
# Example 4: Procedural Memory (Rules/Instructions)
# ============================================================================

print("\n" + "="*60)
print("Example 4: Procedural Memory - Agent Instructions")
print("="*60)

# Store agent instructions as procedural memory
procedural_namespace = ("agent_instructions",)

store.put(
    procedural_namespace,
    "agent_a",
    {
        "type": "procedural",
        "instructions": """You are a helpful customer service agent.
        - Always greet users warmly
        - Ask clarifying questions when needed
        - Provide step-by-step solutions
        - Confirm user satisfaction before closing""",
        "version": "1.0",
        "last_updated": "2024-01-01"
    }
)

print("Procedural memory stored: Agent instructions v1.0")

# Simulate reflection and update (pseudo-code concept)
print("\n--- Simulating Reflection Process ---")
print("Agent reflects on recent interactions...")
print("Agent identifies improvement: Add empathy statements")

# Update instructions based on reflection
current_instructions = store.get(procedural_namespace, "agent_a")
updated_instructions = current_instructions[0].value["instructions"] + "\n- Show empathy for user concerns"

store.put(
    procedural_namespace,
    "agent_a",
    {
        "type": "procedural",
        "instructions": updated_instructions,
        "version": "1.1",
        "last_updated": "2024-01-15"
    }
)

print("Procedural memory updated: Agent instructions v1.1")
print("New instruction added: Show empathy for user concerns")

# ============================================================================
# Example 5: Multi-Namespace Organization
# ============================================================================

print("\n" + "="*60)
print("Example 5: Multi-Namespace Organization")
print("="*60)

# Demonstrate hierarchical organization
namespaces = [
    ("user_123", "preferences"),
    ("user_123", "episodes"),
    ("user_456", "preferences"),
    ("agent_instructions",),
]

print("Memory organized in namespaces:")
for ns in namespaces:
    print(f"  - {' / '.join(ns)}")

# ============================================================================
# Summary
# ============================================================================

print("\n" + "="*60)
print("LangGraph Memory Management Examples Completed")
print("="*60)
print("\nKey Concepts Demonstrated:")
print("1. Basic store operations (put, get, search)")
print("2. Semantic memory: User preferences and facts")
print("3. Episodic memory: Past successful interactions")
print("4. Procedural memory: Agent instructions with reflection")
print("5. Multi-namespace organization")
print("\nMemory Types:")
print("- Semantic: Facts and preferences")
print("- Episodic: Past experiences and interactions")
print("- Procedural: Rules and instructions")
