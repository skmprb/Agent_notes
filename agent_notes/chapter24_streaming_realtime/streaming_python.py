"""
Chapter 24: Streaming & Real-Time Patterns - Python Implementation
Minimal examples demonstrating streaming and real-time patterns.
"""

import asyncio
import time
from typing import AsyncGenerator, List
from collections import deque

# ============================================================================
# Example 1: Basic Token Streaming
# ============================================================================

async def stream_tokens(text: str, delay: float = 0.05) -> AsyncGenerator[str, None]:
    """Simulate streaming tokens from LLM."""
    words = text.split()
    for word in words:
        await asyncio.sleep(delay)
        yield word + " "

async def example_token_streaming():
    """Demonstrate token streaming."""
    print("Token Streaming:")
    text = "This is a simulated streaming response from an AI agent"
    
    async for token in stream_tokens(text):
        print(token, end="", flush=True)
    print("\n")

# Run
asyncio.run(example_token_streaming())


# ============================================================================
# Example 2: Async Stream Processing
# ============================================================================

async def data_stream(n: int) -> AsyncGenerator[int, None]:
    """Generate stream of data."""
    for i in range(n):
        await asyncio.sleep(0.1)
        yield i

async def process_stream(stream: AsyncGenerator) -> AsyncGenerator[int, None]:
    """Process stream with transformation."""
    async for item in stream:
        processed = item * 2
        yield processed

async def example_stream_processing():
    """Demonstrate stream processing."""
    print("Stream Processing:")
    
    stream = data_stream(5)
    processed = process_stream(stream)
    
    async for result in processed:
        print(f"Processed: {result}")
    print()

asyncio.run(example_stream_processing())


# ============================================================================
# Example 3: Buffered Stream with Backpressure
# ============================================================================

class BufferedStream:
    """Stream with buffer and backpressure handling."""
    
    def __init__(self, max_buffer_size: int = 10):
        self.buffer = deque(maxlen=max_buffer_size)
        self.max_buffer_size = max_buffer_size
        
    async def produce(self, item):
        """Add item to buffer with backpressure."""
        while len(self.buffer) >= self.max_buffer_size:
            await asyncio.sleep(0.01)  # Wait for consumer
        self.buffer.append(item)
    
    async def consume(self):
        """Consume item from buffer."""
        while not self.buffer:
            await asyncio.sleep(0.01)  # Wait for producer
        return self.buffer.popleft()
    
    def is_empty(self) -> bool:
        """Check if buffer is empty."""
        return len(self.buffer) == 0

async def example_buffered_stream():
    """Demonstrate buffered streaming with backpressure."""
    print("Buffered Stream with Backpressure:")
    
    stream = BufferedStream(max_buffer_size=3)
    
    async def producer():
        for i in range(10):
            await stream.produce(f"Item {i}")
            print(f"Produced: Item {i}")
            await asyncio.sleep(0.05)
    
    async def consumer():
        for _ in range(10):
            item = await stream.consume()
            print(f"  Consumed: {item}")
            await asyncio.sleep(0.15)  # Slower consumer
    
    await asyncio.gather(producer(), consumer())
    print()

asyncio.run(example_buffered_stream())


# ============================================================================
# Example 4: Event-Driven Agent
# ============================================================================

class EventDrivenAgent:
    """Agent that responds to events."""
    
    def __init__(self):
        self.handlers = {}
        self.event_queue = asyncio.Queue()
        
    def on(self, event_type: str, handler):
        """Register event handler."""
        self.handlers[event_type] = handler
    
    async def emit(self, event_type: str, data):
        """Emit event."""
        await self.event_queue.put((event_type, data))
    
    async def process_events(self):
        """Process events from queue."""
        while True:
            event_type, data = await self.event_queue.get()
            
            if event_type == "stop":
                break
                
            if event_type in self.handlers:
                await self.handlers[event_type](data)
            
            self.event_queue.task_done()

async def example_event_driven():
    """Demonstrate event-driven agent."""
    print("Event-Driven Agent:")
    
    agent = EventDrivenAgent()
    
    # Register handlers
    agent.on("message", lambda data: print(f"  Message: {data}"))
    agent.on("alert", lambda data: print(f"  Alert: {data}"))
    
    # Start event processor
    processor = asyncio.create_task(agent.process_events())
    
    # Emit events
    await agent.emit("message", "Hello")
    await agent.emit("alert", "Warning!")
    await agent.emit("message", "Goodbye")
    await agent.emit("stop", None)
    
    await processor
    print()

asyncio.run(example_event_driven())


# ============================================================================
# Example 5: Real-Time Data Aggregator
# ============================================================================

class RealTimeAggregator:
    """Aggregate streaming data in real-time."""
    
    def __init__(self, window_size: int = 5):
        self.window_size = window_size
        self.window = deque(maxlen=window_size)
        
    async def add_value(self, value: float):
        """Add value to window."""
        self.window.append(value)
        
    def get_stats(self) -> dict:
        """Get current statistics."""
        if not self.window:
            return {"count": 0, "avg": 0, "min": 0, "max": 0}
        
        return {
            "count": len(self.window),
            "avg": sum(self.window) / len(self.window),
            "min": min(self.window),
            "max": max(self.window)
        }

async def example_real_time_aggregation():
    """Demonstrate real-time aggregation."""
    print("Real-Time Aggregation:")
    
    aggregator = RealTimeAggregator(window_size=5)
    
    for i in range(10):
        value = (i % 5) + 1
        await aggregator.add_value(value)
        stats = aggregator.get_stats()
        print(f"Value: {value}, Stats: avg={stats['avg']:.2f}, "
              f"min={stats['min']}, max={stats['max']}")
        await asyncio.sleep(0.1)
    print()

asyncio.run(example_real_time_aggregation())


# ============================================================================
# Example 6: Stream Multiplexer
# ============================================================================

class StreamMultiplexer:
    """Multiplex multiple streams into one."""
    
    def __init__(self):
        self.streams = []
        
    def add_stream(self, stream: AsyncGenerator):
        """Add stream to multiplex."""
        self.streams.append(stream)
    
    async def multiplex(self) -> AsyncGenerator:
        """Yield items from all streams."""
        tasks = [asyncio.create_task(self._consume_stream(s)) for s in self.streams]
        queue = asyncio.Queue()
        
        async def consume(stream):
            async for item in stream:
                await queue.put(item)
        
        consumers = [asyncio.create_task(consume(s)) for s in self.streams]
        
        # Yield items as they arrive
        while any(not t.done() for t in consumers):
            try:
                item = await asyncio.wait_for(queue.get(), timeout=0.1)
                yield item
            except asyncio.TimeoutError:
                continue
        
        # Get remaining items
        while not queue.empty():
            yield await queue.get()

async def example_stream_multiplexing():
    """Demonstrate stream multiplexing."""
    print("Stream Multiplexing:")
    
    async def stream1():
        for i in range(3):
            await asyncio.sleep(0.1)
            yield f"Stream1-{i}"
    
    async def stream2():
        for i in range(3):
            await asyncio.sleep(0.15)
            yield f"Stream2-{i}"
    
    mux = StreamMultiplexer()
    mux.add_stream(stream1())
    mux.add_stream(stream2())
    
    async for item in mux.multiplex():
        print(f"  Received: {item}")
    print()

asyncio.run(example_stream_multiplexing())


# ============================================================================
# Example 7: Rate-Limited Stream
# ============================================================================

class RateLimitedStream:
    """Stream with rate limiting."""
    
    def __init__(self, max_per_second: int = 5):
        self.max_per_second = max_per_second
        self.min_interval = 1.0 / max_per_second
        self.last_time = 0
        
    async def emit(self, item):
        """Emit item with rate limiting."""
        current_time = time.time()
        elapsed = current_time - self.last_time
        
        if elapsed < self.min_interval:
            await asyncio.sleep(self.min_interval - elapsed)
        
        self.last_time = time.time()
        return item

async def example_rate_limiting():
    """Demonstrate rate-limited streaming."""
    print("Rate-Limited Stream (max 5/sec):")
    
    limiter = RateLimitedStream(max_per_second=5)
    
    start = time.time()
    for i in range(10):
        await limiter.emit(f"Item {i}")
        print(f"  Emitted: Item {i} at {time.time() - start:.2f}s")
    print()

asyncio.run(example_rate_limiting())


# ============================================================================
# Example 8: Stream with Timeout
# ============================================================================

async def stream_with_timeout(stream: AsyncGenerator, timeout: float):
    """Add timeout to stream consumption."""
    async for item in stream:
        try:
            yield await asyncio.wait_for(
                asyncio.coroutine(lambda: item)(),
                timeout=timeout
            )
        except asyncio.TimeoutError:
            print(f"  Timeout waiting for item")
            break

async def example_stream_timeout():
    """Demonstrate stream with timeout."""
    print("Stream with Timeout:")
    
    async def slow_stream():
        for i in range(5):
            await asyncio.sleep(0.5 if i < 3 else 2.0)  # Last items are slow
            yield f"Item {i}"
    
    try:
        async for item in stream_with_timeout(slow_stream(), timeout=1.0):
            print(f"  Received: {item}")
    except Exception as e:
        print(f"  Error: {e}")
    print()

asyncio.run(example_stream_timeout())


# ============================================================================
# Example 9: Async Queue-Based Communication
# ============================================================================

class AsyncMessageQueue:
    """Async message queue for agent communication."""
    
    def __init__(self):
        self.queue = asyncio.Queue()
        
    async def send(self, message: str):
        """Send message to queue."""
        await self.queue.put(message)
    
    async def receive(self) -> str:
        """Receive message from queue."""
        return await self.queue.get()
    
    async def receive_with_timeout(self, timeout: float) -> str:
        """Receive with timeout."""
        return await asyncio.wait_for(self.queue.get(), timeout=timeout)

async def example_async_queue():
    """Demonstrate async queue communication."""
    print("Async Queue Communication:")
    
    queue = AsyncMessageQueue()
    
    async def sender():
        for i in range(5):
            await queue.send(f"Message {i}")
            print(f"  Sent: Message {i}")
            await asyncio.sleep(0.1)
    
    async def receiver():
        for _ in range(5):
            msg = await queue.receive()
            print(f"    Received: {msg}")
    
    await asyncio.gather(sender(), receiver())
    print()

asyncio.run(example_async_queue())


# ============================================================================
# Example 10: Streaming Response Aggregator
# ============================================================================

class StreamingResponseAggregator:
    """Aggregate streaming responses from multiple sources."""
    
    def __init__(self):
        self.responses = []
        
    async def add_stream(self, stream: AsyncGenerator, source: str):
        """Add and process stream."""
        response = ""
        async for token in stream:
            response += token
        self.responses.append({"source": source, "response": response})
    
    async def aggregate_all(self, streams: List[tuple]) -> List[dict]:
        """Aggregate all streams concurrently."""
        tasks = [
            self.add_stream(stream, source)
            for stream, source in streams
        ]
        await asyncio.gather(*tasks)
        return self.responses

async def example_response_aggregation():
    """Demonstrate streaming response aggregation."""
    print("Streaming Response Aggregation:")
    
    async def agent_stream(agent_name: str, response: str):
        for word in response.split():
            await asyncio.sleep(0.05)
            yield word + " "
    
    aggregator = StreamingResponseAggregator()
    
    streams = [
        (agent_stream("Agent1", "Response from agent one"), "Agent1"),
        (agent_stream("Agent2", "Response from agent two"), "Agent2"),
        (agent_stream("Agent3", "Response from agent three"), "Agent3"),
    ]
    
    results = await aggregator.aggregate_all(streams)
    
    for result in results:
        print(f"  {result['source']}: {result['response'].strip()}")
    print()

asyncio.run(example_response_aggregation())
