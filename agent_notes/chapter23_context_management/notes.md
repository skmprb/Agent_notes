# Chapter 23: Context Management

## Overview

Context Management is a critical pattern for maintaining relevant information across agent interactions, managing limited context windows, and ensuring agents have access to the right information at the right time. As conversations grow longer and workflows become more complex, effective context management becomes essential for maintaining coherence, performance, and cost-efficiency.

The challenge lies in balancing completeness (having all necessary information) with efficiency (staying within token limits and minimizing costs). Context management involves strategies for selecting, compressing, updating, and retrieving contextual information to optimize agent performance.

Key aspects include:
- **Context Window Optimization**: Maximizing use of limited token budgets
- **Selective Retrieval**: Fetching only relevant information
- **Context Compression**: Reducing token usage while preserving meaning
- **Memory Management**: Maintaining conversation history efficiently
- **Context Pruning**: Removing outdated or irrelevant information

## Key Concepts

### 1. Context Window Limitations

Understanding and working within the constraints of LLM context windows.

**Token Limits:**
- GPT-3.5: 4K-16K tokens
- GPT-4: 8K-128K tokens
- Claude: 100K-200K tokens
- Gemini: Up to 1M tokens

**Implications:**
- Input + output must fit within limit
- Longer context = higher cost
- Performance may degrade with very long contexts
- Need strategies for context management

### 2. Context Compression

Reducing token usage while preserving essential information.

**Compression Techniques:**
- Summarization of long texts
- Removing redundant information
- Extracting key points only
- Using embeddings for semantic compression
- Prompt compression algorithms

**Trade-offs:**
- Information loss vs. token savings
- Compression time vs. inference time
- Quality vs. efficiency

### 3. Sliding Window

Maintaining a fixed-size window of recent context.

**Implementation:**
- Keep last N messages/tokens
- Discard oldest when limit reached
- Preserve system prompts
- Optional: Keep important messages

**Use Cases:**
- Long conversations
- Streaming applications
- Real-time systems

### 4. Selective Context Retrieval

Fetching only relevant context based on current query.

**Retrieval Strategies:**
- Semantic similarity search
- Keyword matching
- Recency-based selection
- Importance scoring
- Hybrid approaches

**Benefits:**
- Reduced token usage
- Faster processing
- Lower costs
- Better focus

### 5. Context Summarization

Periodically summarizing conversation history to maintain continuity with fewer tokens.

**Summarization Approaches:**
- Rolling summaries (update incrementally)
- Hierarchical summaries (multi-level)
- Extractive (select key sentences)
- Abstractive (generate new summary)

**When to Summarize:**
- Approaching token limit
- Natural conversation breaks
- Topic transitions
- Scheduled intervals

### 6. Context Prioritization

Ranking context elements by importance for selective inclusion.

**Prioritization Factors:**
- Recency (newer = more relevant)
- Relevance to current query
- Importance markers (user-flagged)
- Semantic similarity
- Entity mentions

**Scoring Methods:**
- Rule-based scoring
- ML-based ranking
- LLM-based importance assessment
- Hybrid scoring

### 7. Context Partitioning

Dividing context into segments for efficient management.

**Partition Types:**
- System instructions (always included)
- Recent history (sliding window)
- Retrieved context (query-specific)
- Long-term memory (summarized)

**Benefits:**
- Clear separation of concerns
- Independent management of each partition
- Flexible allocation of token budget

### 8. Context Caching

Reusing processed context across multiple requests.

**Caching Strategies:**
- Prompt caching (provider-level)
- Embedding caching
- Summary caching
- Computation caching

**Benefits:**
- Reduced latency
- Lower costs
- Improved consistency

## Practical Applications

### 1. Long Conversations

Managing context in extended chat sessions.

**Challenges:**
- Growing history exceeds context window
- Maintaining coherence across many turns
- Balancing recency with completeness

**Solutions:**
- Sliding window with summarization
- Selective retrieval of relevant history
- Periodic context compression

### 2. Multi-Document QA

Answering questions across multiple documents.

**Context Management:**
- Retrieve relevant chunks from each document
- Prioritize by relevance score
- Compress or summarize long passages
- Fit within token budget

### 3. Code Generation

Maintaining context of codebase and requirements.

**Context Elements:**
- Current file/function
- Related code snippets
- Documentation
- Previous changes
- Requirements

**Optimization:**
- Include only relevant code
- Summarize documentation
- Use code structure (AST) for compression

### 4. Customer Support

Managing customer history and knowledge base.

**Context Components:**
- Customer profile and history
- Current issue description
- Relevant KB articles
- Previous interactions
- Product information

**Strategy:**
- Prioritize current issue context
- Summarize customer history
- Retrieve top-K KB articles

### 5. Research Assistance

Maintaining context across research sessions.

**Context Needs:**
- Research goals and questions
- Literature reviewed
- Findings and insights
- Hypotheses generated
- Experimental results

**Management:**
- Hierarchical summarization
- Topic-based partitioning
- Selective retrieval by relevance

### 6. Content Creation

Managing context for long-form content.

**Context Elements:**
- Content outline
- Style guidelines
- Previously written sections
- Research materials
- Feedback and revisions

**Approach:**
- Keep outline always visible
- Summarize completed sections
- Retrieve relevant research on-demand

### 7. Data Analysis

Maintaining context of datasets and analysis.

**Context Requirements:**
- Dataset schema and statistics
- Analysis goals
- Previous queries and results
- Insights discovered
- Visualization preferences

**Optimization:**
- Schema compression
- Result summarization
- Query history pruning

### 8. Workflow Automation

Managing context across workflow steps.

**Context Flow:**
- Input parameters
- Intermediate results
- State transitions
- Error history
- Configuration

**Strategy:**
- Pass only necessary state
- Compress intermediate results
- Maintain execution trace

### 9. Personalization

Maintaining user preferences and history.

**Context Data:**
- User profile
- Preferences and settings
- Interaction history
- Learned patterns
- Feedback

**Management:**
- Profile summarization
- Preference prioritization
- History sampling

### 10. Multi-Agent Coordination

Sharing context between agents.

**Shared Context:**
- Task objectives
- Agent capabilities
- Communication history
- Shared knowledge
- Coordination state

**Synchronization:**
- Centralized context store
- Event-based updates
- Selective sharing

## Implementation Details

### Sliding Window Context

```python
class SlidingWindowContext:
    def __init__(self, max_messages=10):
        self.max_messages = max_messages
        self.messages = []
        self.system_prompt = None
    
    def add_message(self, role, content):
        self.messages.append({"role": role, "content": content})
        if len(self.messages) > self.max_messages:
            self.messages.pop(0)
    
    def get_context(self):
        context = []
        if self.system_prompt:
            context.append({"role": "system", "content": self.system_prompt})
        context.extend(self.messages)
        return context
```

### Context Compression with Summarization

```python
def compress_context(messages, llm):
    # Summarize old messages
    old_messages = messages[:-5]  # Keep last 5 as-is
    
    if len(old_messages) > 0:
        summary_prompt = "Summarize this conversation:\n"
        for msg in old_messages:
            summary_prompt += f"{msg['role']}: {msg['content']}\n"
        
        summary = llm.generate(summary_prompt)
        
        compressed = [
            {"role": "system", "content": f"Previous conversation summary: {summary}"}
        ]
        compressed.extend(messages[-5:])
        return compressed
    
    return messages
```

### Selective Context Retrieval

```python
from sklearn.metrics.pairwise import cosine_similarity

class SelectiveContextRetriever:
    def __init__(self, embedding_model):
        self.embedding_model = embedding_model
        self.context_store = []
    
    def add_context(self, text, metadata=None):
        embedding = self.embedding_model.encode(text)
        self.context_store.append({
            "text": text,
            "embedding": embedding,
            "metadata": metadata
        })
    
    def retrieve(self, query, top_k=3):
        query_embedding = self.embedding_model.encode(query)
        
        similarities = []
        for item in self.context_store:
            sim = cosine_similarity([query_embedding], [item["embedding"]])[0][0]
            similarities.append((item, sim))
        
        similarities.sort(key=lambda x: x[1], reverse=True)
        return [item for item, _ in similarities[:top_k]]
```

### Context Prioritization

```python
def prioritize_context(messages, current_query, max_tokens=4000):
    scored_messages = []
    
    for i, msg in enumerate(messages):
        score = 0
        
        # Recency score (newer = higher)
        score += (i / len(messages)) * 0.3
        
        # Relevance score (keyword overlap)
        query_words = set(current_query.lower().split())
        msg_words = set(msg["content"].lower().split())
        overlap = len(query_words & msg_words)
        score += (overlap / len(query_words)) * 0.7 if query_words else 0
        
        scored_messages.append((msg, score))
    
    # Sort by score and select top messages within token budget
    scored_messages.sort(key=lambda x: x[1], reverse=True)
    
    selected = []
    token_count = 0
    for msg, score in scored_messages:
        msg_tokens = len(msg["content"].split())  # Rough estimate
        if token_count + msg_tokens <= max_tokens:
            selected.append(msg)
            token_count += msg_tokens
    
    return selected
```


## Best Practices

### 1. Monitor Token Usage
Track token consumption to optimize context management strategies.

### 2. Implement Graceful Degradation
Have fallback strategies when context limits are reached.

### 3. Use Hierarchical Summarization
Maintain summaries at multiple levels of detail.

### 4. Cache Frequently Used Context
Reduce latency and costs by caching common context elements.

### 5. Prioritize Recent and Relevant
Weight recent messages and query-relevant context higher.

### 6. Test Context Strategies
Validate that compression doesn't lose critical information.

### 7. Provide Context Controls
Allow users to influence what context is retained.

### 8. Use Structured Context
Organize context with clear sections and metadata.

### 9. Implement Context Versioning
Track context changes for debugging and rollback.

### 10. Balance Cost and Quality
Find optimal trade-off between context completeness and efficiency.

## At a Glance

**What:** Context Management involves strategies for maintaining relevant information within LLM token limits, including compression, selective retrieval, summarization, and prioritization.

**Why:** LLMs have limited context windows, and longer contexts increase costs and latency. Effective management ensures agents have necessary information while staying within constraints.

**How:** Use sliding windows for recent history, compress old context through summarization, retrieve relevant information selectively, prioritize by importance and recency, and partition context into manageable segments.

**When to Use:** Essential for long conversations, multi-document processing, complex workflows, and any application where context exceeds token limits.

## Key Takeaways

1. Context window limitations require active management strategies
2. Compression and summarization reduce tokens while preserving meaning
3. Selective retrieval focuses on relevant information only
4. Sliding windows maintain recent context efficiently
5. Prioritization ensures most important context is included
6. Caching improves performance and reduces costs
7. Partitioning enables flexible context allocation
8. Monitor token usage to optimize strategies
9. Test compression to avoid information loss
10. Balance completeness with efficiency

## References

1. **Prompt Compression**: LLMLingua and related techniques
2. **Context Caching**: Provider-specific caching mechanisms (Anthropic, OpenAI)
3. **Retrieval Strategies**: RAG and semantic search approaches
4. **Summarization**: Abstractive and extractive methods
5. **Token Optimization**: Best practices from LLM providers
