"""
Chapter 23: Context Management - Python Implementation
Minimal examples demonstrating context management patterns.
"""

from collections import deque
from typing import List, Dict, Any
import tiktoken

# ============================================================================
# Example 1: Sliding Window Context Manager
# ============================================================================

class SlidingWindowContext:
    """Maintain fixed-size window of recent messages."""
    
    def __init__(self, max_messages: int = 10):
        self.max_messages = max_messages
        self.messages = deque(maxlen=max_messages)
        self.system_prompt = None
        
    def set_system_prompt(self, prompt: str):
        """Set system prompt (always included)."""
        self.system_prompt = prompt
    
    def add_message(self, role: str, content: str):
        """Add message to context."""
        self.messages.append({"role": role, "content": content})
    
    def get_context(self) -> List[Dict]:
        """Get current context."""
        context = []
        if self.system_prompt:
            context.append({"role": "system", "content": self.system_prompt})
        context.extend(list(self.messages))
        return context
    
    def clear(self):
        """Clear all messages."""
        self.messages.clear()

# Usage
context = SlidingWindowContext(max_messages=5)
context.set_system_prompt("You are a helpful assistant")

for i in range(8):
    context.add_message("user", f"Message {i}")
    context.add_message("assistant", f"Response {i}")

print(f"Context size: {len(context.get_context())} messages")
print(f"Messages: {[m['content'] for m in context.get_context() if m['role'] != 'system']}\n")


# ============================================================================
# Example 2: Token-Based Context Manager
# ============================================================================

class TokenBasedContext:
    """Manage context based on token limits."""
    
    def __init__(self, max_tokens: int = 4000, model: str = "gpt-3.5-turbo"):
        self.max_tokens = max_tokens
        self.messages = []
        self.encoding = tiktoken.encoding_for_model(model)
        
    def count_tokens(self, text: str) -> int:
        """Count tokens in text."""
        return len(self.encoding.encode(text))
    
    def get_message_tokens(self, message: Dict) -> int:
        """Count tokens in message."""
        return self.count_tokens(message["content"]) + 4  # Role overhead
    
    def add_message(self, role: str, content: str):
        """Add message, removing old ones if needed."""
        new_message = {"role": role, "content": content}
        self.messages.append(new_message)
        
        # Remove old messages if over limit
        while self.get_total_tokens() > self.max_tokens and len(self.messages) > 1:
            self.messages.pop(0)
    
    def get_total_tokens(self) -> int:
        """Get total token count."""
        return sum(self.get_message_tokens(msg) for msg in self.messages)
    
    def get_context(self) -> List[Dict]:
        """Get current context."""
        return self.messages.copy()

# Usage
context = TokenBasedContext(max_tokens=100)

for i in range(10):
    context.add_message("user", f"This is message number {i} with some content")
    context.add_message("assistant", f"Response to message {i}")

print(f"Total tokens: {context.get_total_tokens()}")
print(f"Messages kept: {len(context.get_context())}\n")


# ============================================================================
# Example 3: Context Compression with Summarization
# ============================================================================

class CompressingContext:
    """Compress old context through summarization."""
    
    def __init__(self, max_messages: int = 10, compress_threshold: int = 8):
        self.max_messages = max_messages
        self.compress_threshold = compress_threshold
        self.messages = []
        self.summary = None
        
    def add_message(self, role: str, content: str):
        """Add message and compress if needed."""
        self.messages.append({"role": role, "content": content})
        
        if len(self.messages) >= self.compress_threshold:
            self._compress()
    
    def _compress(self):
        """Compress old messages into summary."""
        # Keep recent messages, summarize old ones
        to_summarize = self.messages[:-3]
        self.messages = self.messages[-3:]
        
        if to_summarize:
            # Simple summarization (in practice, use LLM)
            summary_text = f"Previous {len(to_summarize)} messages discussed: "
            topics = set()
            for msg in to_summarize:
                words = msg["content"].split()[:3]
                topics.add(" ".join(words))
            summary_text += ", ".join(list(topics)[:3])
            
            self.summary = summary_text
            print(f"Compressed {len(to_summarize)} messages")
    
    def get_context(self) -> List[Dict]:
        """Get context with summary."""
        context = []
        if self.summary:
            context.append({"role": "system", "content": f"Summary: {self.summary}"})
        context.extend(self.messages)
        return context

# Usage
context = CompressingContext(compress_threshold=6)

for i in range(10):
    context.add_message("user", f"Question about topic {i % 3}")
    context.add_message("assistant", f"Answer about topic {i % 3}")

print(f"Final context size: {len(context.get_context())}")
print(f"Has summary: {context.summary is not None}\n")


# ============================================================================
# Example 4: Selective Context Retrieval
# ============================================================================

class SelectiveContext:
    """Retrieve only relevant context."""
    
    def __init__(self):
        self.all_messages = []
        
    def add_message(self, role: str, content: str, metadata: Dict = None):
        """Add message with metadata."""
        self.all_messages.append({
            "role": role,
            "content": content,
            "metadata": metadata or {},
            "index": len(self.all_messages)
        })
    
    def retrieve_relevant(self, query: str, top_k: int = 5) -> List[Dict]:
        """Retrieve most relevant messages."""
        scored = []
        query_words = set(query.lower().split())
        
        for msg in self.all_messages:
            # Simple relevance scoring
            msg_words = set(msg["content"].lower().split())
            overlap = len(query_words & msg_words)
            recency = msg["index"] / len(self.all_messages)
            score = overlap * 0.7 + recency * 0.3
            
            scored.append((msg, score))
        
        scored.sort(key=lambda x: x[1], reverse=True)
        return [msg for msg, _ in scored[:top_k]]

# Usage
context = SelectiveContext()

topics = ["python", "javascript", "databases", "apis", "testing"]
for i, topic in enumerate(topics * 2):
    context.add_message("user", f"Tell me about {topic} programming")
    context.add_message("assistant", f"Here's info about {topic}")

relevant = context.retrieve_relevant("python programming", top_k=3)
print(f"Retrieved {len(relevant)} relevant messages")
for msg in relevant:
    print(f"  - {msg['content']}")
print()


# ============================================================================
# Example 5: Context Prioritization
# ============================================================================

class PrioritizedContext:
    """Prioritize context by importance."""
    
    def __init__(self, max_tokens: int = 1000):
        self.max_tokens = max_tokens
        self.messages = []
        
    def add_message(self, role: str, content: str, priority: int = 1):
        """Add message with priority (1-5, 5=highest)."""
        self.messages.append({
            "role": role,
            "content": content,
            "priority": priority,
            "tokens": len(content.split())  # Rough estimate
        })
    
    def get_context(self, query: str = None) -> List[Dict]:
        """Get prioritized context within token limit."""
        # Sort by priority (high first)
        sorted_msgs = sorted(self.messages, key=lambda x: x["priority"], reverse=True)
        
        selected = []
        token_count = 0
        
        for msg in sorted_msgs:
            if token_count + msg["tokens"] <= self.max_tokens:
                selected.append(msg)
                token_count += msg["tokens"]
        
        # Sort selected by original order
        selected.sort(key=lambda x: self.messages.index(x))
        return selected

# Usage
context = PrioritizedContext(max_tokens=100)

context.add_message("system", "You are helpful", priority=5)
context.add_message("user", "Low priority question", priority=1)
context.add_message("user", "Important question", priority=4)
context.add_message("user", "Critical question", priority=5)
context.add_message("user", "Another low priority", priority=1)

selected = context.get_context()
print(f"Selected {len(selected)} messages by priority")
for msg in selected:
    print(f"  Priority {msg['priority']}: {msg['content']}")
print()


# ============================================================================
# Example 6: Partitioned Context Manager
# ============================================================================

class PartitionedContext:
    """Manage context in separate partitions."""
    
    def __init__(self, token_budget: Dict[str, int]):
        self.token_budget = token_budget
        self.partitions = {key: [] for key in token_budget.keys()}
        
    def add_to_partition(self, partition: str, role: str, content: str):
        """Add message to specific partition."""
        if partition not in self.partitions:
            raise ValueError(f"Unknown partition: {partition}")
        
        self.partitions[partition].append({"role": role, "content": content})
        
        # Trim if over budget
        budget = self.token_budget[partition]
        while self._partition_tokens(partition) > budget and self.partitions[partition]:
            self.partitions[partition].pop(0)
    
    def _partition_tokens(self, partition: str) -> int:
        """Estimate tokens in partition."""
        return sum(len(msg["content"].split()) for msg in self.partitions[partition])
    
    def get_context(self) -> List[Dict]:
        """Get combined context from all partitions."""
        context = []
        for partition in ["system", "history", "retrieved", "current"]:
            if partition in self.partitions:
                context.extend(self.partitions[partition])
        return context

# Usage
context = PartitionedContext({
    "system": 50,
    "history": 200,
    "retrieved": 300,
    "current": 100
})

context.add_to_partition("system", "system", "You are a helpful assistant")
context.add_to_partition("history", "user", "Previous question")
context.add_to_partition("history", "assistant", "Previous answer")
context.add_to_partition("retrieved", "system", "Retrieved knowledge: ...")
context.add_to_partition("current", "user", "Current question")

full_context = context.get_context()
print(f"Total context: {len(full_context)} messages across partitions\n")


# ============================================================================
# Example 7: Context with Caching
# ============================================================================

class CachedContext:
    """Cache processed context for reuse."""
    
    def __init__(self):
        self.messages = []
        self.cache = {}
        
    def add_message(self, role: str, content: str):
        """Add message and invalidate cache."""
        self.messages.append({"role": role, "content": content})
        self.cache.clear()
    
    def get_context(self, cache_key: str = "default") -> List[Dict]:
        """Get context with caching."""
        if cache_key in self.cache:
            print(f"Cache hit for {cache_key}")
            return self.cache[cache_key]
        
        print(f"Cache miss for {cache_key}")
        context = self.messages.copy()
        self.cache[cache_key] = context
        return context
    
    def get_summary(self) -> str:
        """Get cached summary."""
        if "summary" in self.cache:
            return self.cache["summary"]
        
        # Generate summary (simplified)
        summary = f"Conversation with {len(self.messages)} messages"
        self.cache["summary"] = summary
        return summary

# Usage
context = CachedContext()

for i in range(5):
    context.add_message("user", f"Message {i}")

# First call - cache miss
ctx1 = context.get_context("key1")

# Second call - cache hit
ctx2 = context.get_context("key1")

# Summary caching
summary1 = context.get_summary()
summary2 = context.get_summary()
print()


# ============================================================================
# Example 8: Hierarchical Context Manager
# ============================================================================

class HierarchicalContext:
    """Manage context at multiple levels of detail."""
    
    def __init__(self):
        self.detailed = []
        self.summary_level1 = []
        self.summary_level2 = None
        
    def add_message(self, role: str, content: str):
        """Add message to detailed level."""
        self.detailed.append({"role": role, "content": content})
        
        # Summarize when detailed gets large
        if len(self.detailed) >= 10:
            self._summarize_level1()
        
        if len(self.summary_level1) >= 5:
            self._summarize_level2()
    
    def _summarize_level1(self):
        """Create level 1 summary."""
        summary = f"Summary of {len(self.detailed)} messages"
        self.summary_level1.append(summary)
        self.detailed = self.detailed[-3:]  # Keep recent
    
    def _summarize_level2(self):
        """Create level 2 summary."""
        self.summary_level2 = f"High-level summary of {len(self.summary_level1)} summaries"
        self.summary_level1 = []
    
    def get_context(self, detail_level: str = "full") -> List:
        """Get context at specified detail level."""
        if detail_level == "high":
            return [self.summary_level2] if self.summary_level2 else []
        elif detail_level == "medium":
            return self.summary_level1
        else:  # full
            context = []
            if self.summary_level2:
                context.append({"role": "system", "content": self.summary_level2})
            context.extend([{"role": "system", "content": s} for s in self.summary_level1])
            context.extend(self.detailed)
            return context

# Usage
context = HierarchicalContext()

for i in range(25):
    context.add_message("user", f"Message {i}")

print(f"Full context: {len(context.get_context('full'))} items")
print(f"Medium context: {len(context.get_context('medium'))} items")
print(f"High context: {len(context.get_context('high'))} items")
