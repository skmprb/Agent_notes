# Chapter 8: Memory Management Pattern

## Overview
Memory management enables agents to retain and utilize information from past interactions, observations, and learning experiences, allowing them to make informed decisions, maintain conversational context, and improve over time.

## Key Concepts

### What is Memory?
- **Definition**: Agent's ability to retain and utilize information from past interactions
- **Purpose**: Make informed decisions, maintain context, improve over time
- **Types**: Short-term (contextual) and Long-term (persistent)

### Memory Categories

#### Short-Term Memory (Contextual Memory)
- **Function**: Working memory for current processing
- **Location**: Within LLM's context window
- **Contents**: Recent messages, agent replies, tool results, reflections
- **Limitation**: Limited capacity, ephemeral (lost after session)
- **Long Context Windows**: Expands size but still temporary and costly
- **Management**: Summarize older segments, emphasize key details

#### Long-Term Memory (Persistent Memory)
- **Function**: Repository for cross-interaction information
- **Location**: External storage (databases, knowledge graphs, vector databases)
- **Access**: Semantic search via vector embeddings
- **Process**: Query storage → Retrieve data → Integrate into short-term context
- **Persistence**: Survives across sessions and time periods

## Practical Applications

### 1. Chatbots and Conversational AI
- **Short-term**: Maintain conversation flow, remember prior inputs
- **Long-term**: Recall user preferences, past issues, prior discussions
- **Benefit**: Personalized, continuous interactions

### 2. Task-Oriented Agents
- **Short-term**: Track previous steps, current progress, goals
- **Long-term**: Access user-specific data not in immediate context
- **Benefit**: Multi-step task management

### 3. Personalized Experiences
- **Long-term**: Store user preferences, behaviors, personal information
- **Benefit**: Adapted responses and suggestions

### 4. Learning and Improvement
- **Long-term**: Store successful strategies, mistakes, new information
- **Use Case**: Reinforcement learning agents
- **Benefit**: Performance refinement over time

### 5. Information Retrieval (RAG)
- **Long-term**: Knowledge base as memory
- **Process**: Retrieve relevant documents to inform responses
- **Benefit**: Grounded, factual responses

### 6. Autonomous Systems
- **Short-term**: Immediate surroundings
- **Long-term**: Maps, routes, object locations, learned behaviors
- **Benefit**: Environmental awareness and navigation

## Google ADK Memory Management

### Core Concepts

#### 1. Session
- **Definition**: Individual chat thread
- **Contents**: 
  - Messages and actions (Events)
  - Temporary data (State)
- **Identifiers**: id, app_name, user_id
- **Metadata**: last_update_time
- **Lifecycle**: Create → Use → Delete

#### 2. State (session.state)
- **Definition**: Session's temporary working memory
- **Structure**: Dictionary (key-value pairs)
- **Scope**: Current conversation only
- **Data Types**: Strings, numbers, booleans, lists, dictionaries

#### 3. Memory
- **Definition**: Searchable repository across sessions
- **Sources**: Past chats, external sources
- **Access**: Beyond immediate conversation
- **Retrieval**: Semantic search

### SessionService Implementations

#### InMemorySessionService
```python
from google.adk.sessions import InMemorySessionService
session_service = InMemorySessionService()
```
- **Use Case**: Testing, local development
- **Limitation**: No persistence across restarts

#### DatabaseSessionService
```python
from google.adk.sessions import DatabaseSessionService
db_url = "sqlite:///./my_agent_data.db"
session_service = DatabaseSessionService(db_url=db_url)
```
- **Use Case**: Production with persistent storage
- **Requirement**: Database URL and driver

#### VertexAiSessionService
```python
from google.adk.sessions import VertexAiSessionService
session_service = VertexAiSessionService(project=PROJECT_ID, location=LOCATION)
```
- **Use Case**: Scalable production on GCP
- **Requirement**: GCP setup and authentication

### State Management

#### State Prefixes
- **No prefix**: Session-specific data
- **user:**: Associated with user ID across all sessions
- **app:**: Shared among all users of application
- **temp:**: Valid only for current processing turn, not persisted

#### State Update Methods

##### 1. Using output_key (Simple)
```python
agent = LlmAgent(
    name="Agent",
    output_key="last_response"
)
# Automatically saves agent's text response to state
```

##### 2. Using EventActions.state_delta (Complex)
```python
# Manual state updates for complex scenarios
state_delta = {
    "user:login_count": login_count,
    "task_status": "active"
}
# Include in EventActions when appending event
```

##### 3. Using Tools (Recommended)
```python
def update_state_tool(tool_context: ToolContext) -> dict:
    state = tool_context.state
    state["key"] = "value"
    return {"status": "success"}
```

#### Best Practices
- ✅ Use append_event process for updates
- ✅ Use output_key for simple text responses
- ✅ Use tools for complex state changes
- ❌ Don't modify session.state directly
- ❌ Avoid deep nesting
- ✅ Use clear key names with prefixes

### MemoryService Implementations

#### InMemoryMemoryService
```python
from google.adk.memory import InMemoryMemoryService
memory_service = InMemoryMemoryService()
```
- **Use Case**: Testing
- **Limitation**: No persistence

#### VertexAiRagMemoryService
```python
from google.adk.memory import VertexAiRagMemoryService
memory_service = VertexAiRagMemoryService(
    rag_corpus=RAG_CORPUS_RESOURCE_NAME,
    similarity_top_k=5,
    vector_distance_threshold=0.7
)
```
- **Use Case**: Production with RAG
- **Features**: Scalable, persistent, semantic search

### Memory Operations

#### Adding Information
```python
memory_service.add_session_to_memory(session)
```
- Extracts content from session
- Stores in long-term repository

#### Retrieving Information
```python
results = memory_service.search_memory(query)
```
- Query the store
- Receive relevant data
- Integrate into context

## LangChain Memory Management

### ChatMessageHistory (Manual)
```python
from langchain.memory import ChatMessageHistory

history = ChatMessageHistory()
history.add_user_message("Hello")
history.add_ai_message("Hi there!")
print(history.messages)
```

### ConversationBufferMemory (Automated)
```python
from langchain.memory import ConversationBufferMemory

memory = ConversationBufferMemory(
    memory_key="history",
    return_messages=True  # For chat models
)
```

#### Parameters
- **memory_key**: Variable name in prompt for history
- **return_messages**: 
  - False: Formatted string (for LLMs)
  - True: List of message objects (for Chat Models)

### Integration with Chains
```python
conversation = LLMChain(
    llm=llm,
    prompt=prompt,
    memory=memory
)
```

## LangGraph Memory Management

### Types of Long-Term Memory

#### 1. Semantic Memory (Facts)
- **Content**: User preferences, domain knowledge
- **Format**: User profile (JSON) or fact collection
- **Use**: Grounded, personalized responses

#### 2. Episodic Memory (Experiences)
- **Content**: Past events, actions
- **Implementation**: Few-shot example prompting
- **Use**: Learn from successful interaction sequences

#### 3. Procedural Memory (Rules)
- **Content**: Task performance instructions
- **Location**: System prompt
- **Technique**: Reflection for self-improvement

### Store Operations

#### InMemoryStore
```python
from langgraph.store.memory import InMemoryStore

store = InMemoryStore(index={"embed": embed, "dims": 2})

# Put memory
store.put(namespace, key, data)

# Get memory
item = store.get(namespace, key)

# Search memory
items = store.search(namespace, filter={}, query="text")
```

#### Memory Organization
- **Namespace**: Like a folder (e.g., (user_id, context))
- **Key**: Like a filename
- **Value**: JSON document

### Reflection Pattern for Procedural Memory
```python
def update_instructions(state: State, store: BaseStore):
    # Get current instructions
    current = store.search(namespace)[0]
    
    # Reflect and generate new instructions
    new_instructions = llm.invoke(reflection_prompt)
    
    # Update store
    store.put(namespace, key, {"instructions": new_instructions})
```

## Vertex Memory Bank

### Overview
- **Service**: Managed service in Vertex AI Agent Engine
- **Function**: Persistent, long-term memory for agents
- **Process**: Asynchronous analysis of conversation histories

### Features
- **Extraction**: Key facts and user preferences
- **Organization**: By scope (e.g., user ID)
- **Intelligence**: Consolidates data, resolves contradictions
- **Retrieval**: Full recall or similarity search with embeddings

### Integration
```python
from google.adk.memory import VertexAiMemoryBankService

memory_service = VertexAiMemoryBankService(
    project=PROJECT_ID,
    location=LOCATION,
    agent_engine_id=agent_engine_id
)

await memory_service.add_session_to_memory(session)
```

### Framework Support
- Google ADK (native)
- LangGraph (API calls)
- CrewAI (API calls)

## Key Takeaways

1. **Essential for Intelligence**: Memory enables tracking, learning, personalization
2. **Dual System**: Short-term (immediate context) + Long-term (persistent knowledge)
3. **Short-term Limitations**: Context window size, ephemeral nature, cost
4. **Long-term Storage**: External databases, vector stores, semantic search
5. **ADK Components**: Session (thread), State (temporary), MemoryService (persistent)
6. **SessionService**: Manages chat lifecycle, history, temporary data
7. **State Prefixes**: user:, app:, temp: for scope and persistence
8. **State Updates**: Use EventActions.state_delta or output_key, not direct modification
9. **MemoryService**: Add to storage, search and retrieve
10. **LangChain**: ConversationBufferMemory for automatic history injection
11. **LangGraph**: Store for semantic facts, episodic experiences, procedural rules
12. **Memory Bank**: Managed service for persistent, personalized memory

## At a Glance

**What**: Agents need to remember past interactions for complex tasks and coherent experiences. Without memory, agents are stateless, unable to maintain context, learn, or personalize. Limits to simple one-shot interactions. Core problem: manage immediate temporary information AND vast persistent knowledge.

**Why**: Dual-component memory system distinguishes short-term and long-term storage. Short-term holds recent data in context window for conversational flow. Long-term uses external databases (vector stores) for semantic retrieval. Frameworks provide components: Session (thread), State (temporary), MemoryService (long-term).

**Rule of Thumb**: Use when agent needs more than single question answer. Essential for maintaining conversation context, tracking multi-step tasks, personalizing via user history. Implement when agent should learn/adapt from past successes, failures, or new information.

## Visual Pattern

```
User Input
    ↓
┌─────────────────────────────────┐
│ Short-Term Memory               │
│ (Context Window)                │
│ - Recent messages               │
│ - Current state                 │
│ - Tool results                  │
└────────┬────────────────────────┘
         ↓
    ┌────────┐
    │ Agent  │
    │Process │
    └────┬───┘
         ↓
┌────────┴────────────────────────┐
│ Long-Term Memory                │
│ (External Storage)              │
│ - User preferences              │
│ - Past interactions             │
│ - Learned knowledge             │
└─────────────────────────────────┘
         ↑
    Semantic Search
    (Vector Embeddings)
```

## Best Practices

### State Management
1. **Keep it Simple**: Use basic data types
2. **Clear Naming**: Descriptive keys with appropriate prefixes
3. **Avoid Deep Nesting**: Flat structure preferred
4. **Use Prefixes Correctly**: user:, app:, temp: for proper scoping
5. **Update via Events**: Use append_event process
6. **Read-Only Direct Access**: Only read from session.state directly

### Memory Management
1. **Choose Right Service**: InMemory for testing, Database/Vertex for production
2. **Organize Namespaces**: Logical grouping of memories
3. **Semantic Search**: Leverage vector embeddings
4. **Regular Cleanup**: Remove outdated memories
5. **Balance Storage**: Don't store everything, be selective
6. **Test Retrieval**: Ensure relevant memories are found

### Performance Optimization
1. **Context Window Management**: Summarize old content
2. **Efficient Retrieval**: Use filters and similarity thresholds
3. **Caching**: Cache frequently accessed memories
4. **Batch Operations**: Group memory operations
5. **Monitor Costs**: Track storage and retrieval costs

## Comparison: Memory Services

| Service | Persistence | Use Case | Scalability | Cost |
|---------|-------------|----------|-------------|------|
| InMemory | No | Testing | Low | Free |
| Database | Yes | Production | Medium | Low |
| VertexAI | Yes | Cloud Production | High | Medium |
| Memory Bank | Yes | Managed Service | High | Medium-High |

## Implementation Checklist

- [ ] Identify short-term memory needs
- [ ] Identify long-term memory needs
- [ ] Choose appropriate SessionService
- [ ] Choose appropriate MemoryService
- [ ] Define state structure and prefixes
- [ ] Implement state update mechanisms
- [ ] Set up memory storage (vector DB, etc.)
- [ ] Implement memory retrieval logic
- [ ] Test memory persistence
- [ ] Test memory retrieval accuracy
- [ ] Monitor memory usage and costs
- [ ] Implement cleanup strategies

## References

1. [ADK Memory Documentation](https://google.github.io/adk-docs/sessions/memory/)
2. [LangGraph Memory Documentation](https://langchain-ai.github.io/langgraph/concepts/memory/)
3. [Vertex AI Agent Engine Memory Bank](https://cloud.google.com/blog/products/ai-machine-learning/vertex-ai-memory-bank-in-public-preview)
4. [LangChain Memory Documentation](https://python.langchain.com/docs/modules/memory/)
