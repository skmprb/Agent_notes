# Chapter 26: Cost & Performance Optimization - OUTLINE

## Overview
Cost and performance optimization patterns help build efficient, scalable, and cost-effective agentic systems. This includes token optimization, caching strategies, model selection, batching, and resource management.

## Key Concepts

### 1. Token Optimization
- Minimizing prompt tokens
- Efficient context management
- Prompt compression techniques
- Output token control

### 2. Caching Strategies
- Response caching
- Embedding caching
- Prompt caching (provider-level)
- Semantic caching

### 3. Model Selection
- Choosing appropriate model sizes
- Task-specific model selection
- Cost vs. quality trade-offs
- Model routing strategies

### 4. Batching and Parallelization
- Request batching
- Parallel processing
- Async operations
- Connection pooling

### 5. Rate Limiting and Throttling
- API rate limit management
- Request queuing
- Backoff strategies
- Priority queuing

### 6. Resource Management
- Memory optimization
- CPU/GPU utilization
- Connection management
- Resource pooling

### 7. Monitoring and Profiling
- Performance metrics
- Cost tracking
- Bottleneck identification
- Resource usage monitoring

### 8. Architectural Optimization
- Efficient workflow design
- Reducing redundant operations
- Smart routing
- Load balancing

## Practical Applications

### 1. Token Usage Optimization
```python
# Before: 1000 tokens
prompt = f"Context: {long_context}\nQuestion: {question}"

# After: 300 tokens
prompt = f"Context: {summarize(long_context)}\nQ: {question}"
```

### 2. Response Caching
```python
class CachedAgent:
    def __init__(self):
        self.cache = {}
    
    def process(self, query):
        cache_key = hash(query)
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        response = self.llm.generate(query)
        self.cache[cache_key] = response
        return response
```

### 3. Model Routing
```python
def route_to_model(query, complexity):
    if complexity == "simple":
        return "gpt-3.5-turbo"  # Cheaper
    elif complexity == "complex":
        return "gpt-4"  # More capable
    else:
        return "gpt-3.5-turbo-16k"  # Balanced
```

### 4. Request Batching
```python
class BatchProcessor:
    def __init__(self, batch_size=10, max_wait=1.0):
        self.batch_size = batch_size
        self.max_wait = max_wait
        self.queue = []
    
    async def process(self, request):
        self.queue.append(request)
        
        if len(self.queue) >= self.batch_size:
            return await self.process_batch()
        
        # Wait for more requests or timeout
        await asyncio.sleep(self.max_wait)
        return await self.process_batch()
```

### 5. Semantic Caching
```python
class SemanticCache:
    def __init__(self, similarity_threshold=0.95):
        self.cache = []
        self.threshold = similarity_threshold
    
    def get(self, query_embedding):
        for cached_emb, response in self.cache:
            if cosine_similarity(query_embedding, cached_emb) > self.threshold:
                return response
        return None
```

### 6. Rate Limiter
```python
class RateLimiter:
    def __init__(self, max_per_minute=60):
        self.max_per_minute = max_per_minute
        self.requests = deque()
    
    async def acquire(self):
        now = time.time()
        
        # Remove old requests
        while self.requests and self.requests[0] < now - 60:
            self.requests.popleft()
        
        if len(self.requests) >= self.max_per_minute:
            wait_time = 60 - (now - self.requests[0])
            await asyncio.sleep(wait_time)
        
        self.requests.append(now)
```

### 7. Connection Pooling
```python
class ConnectionPool:
    def __init__(self, max_connections=10):
        self.pool = asyncio.Queue(maxsize=max_connections)
        for _ in range(max_connections):
            self.pool.put_nowait(self.create_connection())
    
    async def execute(self, query):
        conn = await self.pool.get()
        try:
            result = await conn.execute(query)
            return result
        finally:
            await self.pool.put(conn)
```

### 8. Cost Tracking
```python
class CostTracker:
    def __init__(self):
        self.costs = []
    
    def track_request(self, model, input_tokens, output_tokens):
        cost = self.calculate_cost(model, input_tokens, output_tokens)
        self.costs.append({
            "model": model,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "cost": cost,
            "timestamp": time.time()
        })
    
    def get_total_cost(self):
        return sum(c["cost"] for c in self.costs)
```

## Optimization Strategies

### Token Reduction
1. **Prompt Engineering**: Concise prompts
2. **Context Compression**: Summarization
3. **Selective Retrieval**: Only relevant context
4. **Output Limits**: max_tokens parameter
5. **Template Optimization**: Reusable templates

### Caching Layers
1. **L1 - In-Memory**: Fast, limited size
2. **L2 - Redis**: Distributed, persistent
3. **L3 - Database**: Long-term storage
4. **Semantic Cache**: Similar query matching
5. **Prompt Cache**: Provider-level caching

### Model Selection Matrix
| Task Complexity | Model | Cost | Speed |
|----------------|-------|------|-------|
| Simple | GPT-3.5 | $ | Fast |
| Medium | GPT-3.5-16K | $$ | Medium |
| Complex | GPT-4 | $$$$ | Slow |
| Specialized | Fine-tuned | $$$ | Fast |

### Batching Strategies
1. **Time-based**: Batch every N seconds
2. **Size-based**: Batch every N requests
3. **Adaptive**: Adjust based on load
4. **Priority-based**: Batch by priority
5. **Hybrid**: Combine strategies

## Performance Metrics

### Latency Metrics
- P50, P95, P99 latency
- Time to first token (TTFT)
- Time per output token (TPOT)
- End-to-end latency

### Throughput Metrics
- Requests per second
- Tokens per second
- Concurrent requests
- Queue depth

### Cost Metrics
- Cost per request
- Cost per token
- Daily/monthly spend
- Cost by model/feature

### Resource Metrics
- CPU utilization
- Memory usage
- Network bandwidth
- API quota usage

## Best Practices

1. **Monitor Everything**: Track costs and performance continuously
2. **Use Appropriate Models**: Don't use GPT-4 for simple tasks
3. **Implement Caching**: Cache aggressively where appropriate
4. **Batch Requests**: Combine requests when possible
5. **Optimize Prompts**: Minimize token usage
6. **Use Async Operations**: Non-blocking I/O
7. **Set Token Limits**: Prevent runaway costs
8. **Implement Rate Limiting**: Respect API limits
9. **Profile Regularly**: Identify bottlenecks
10. **Test at Scale**: Validate under realistic load

## Common Pitfalls

1. **Over-Caching**: Stale data issues
2. **Under-Monitoring**: Missing cost spikes
3. **Wrong Model Selection**: Using expensive models unnecessarily
4. **No Token Limits**: Unbounded costs
5. **Synchronous Operations**: Blocking calls
6. **Poor Error Handling**: Retry storms
7. **Ignoring Rate Limits**: API throttling
8. **No Cost Budgets**: Unexpected bills
9. **Premature Optimization**: Optimizing wrong things
10. **No Load Testing**: Surprises in production

## Optimization Tools

### Monitoring
- Prometheus: Metrics collection
- Grafana: Visualization
- DataDog: APM
- New Relic: Performance monitoring

### Profiling
- cProfile: Python profiling
- py-spy: Sampling profiler
- memory_profiler: Memory usage
- line_profiler: Line-by-line profiling

### Caching
- Redis: In-memory cache
- Memcached: Distributed cache
- DiskCache: Persistent cache
- LRU Cache: Built-in Python

### Load Testing
- Locust: Python load testing
- k6: Modern load testing
- Apache JMeter: Traditional tool
- Artillery: Node.js based

## Cost Optimization Checklist

### Immediate Actions
- [ ] Set max_tokens limits
- [ ] Implement response caching
- [ ] Use cheaper models for simple tasks
- [ ] Compress prompts
- [ ] Monitor token usage

### Short-term Improvements
- [ ] Implement semantic caching
- [ ] Add request batching
- [ ] Optimize context management
- [ ] Set up cost alerts
- [ ] Profile performance bottlenecks

### Long-term Strategies
- [ ] Fine-tune custom models
- [ ] Implement smart routing
- [ ] Build comprehensive caching layers
- [ ] Optimize architecture
- [ ] Continuous monitoring and optimization

## Performance Optimization Checklist

### Latency Reduction
- [ ] Use async operations
- [ ] Implement connection pooling
- [ ] Add caching layers
- [ ] Optimize database queries
- [ ] Use CDN for static assets

### Throughput Improvement
- [ ] Parallel processing
- [ ] Request batching
- [ ] Load balancing
- [ ] Horizontal scaling
- [ ] Resource optimization

### Resource Efficiency
- [ ] Memory profiling
- [ ] CPU optimization
- [ ] Network optimization
- [ ] Efficient data structures
- [ ] Resource pooling

## Key Takeaways

1. Token optimization is the primary cost lever
2. Caching provides significant cost and performance benefits
3. Choose appropriate models for each task
4. Batch requests when possible
5. Monitor costs and performance continuously
6. Use async operations for better concurrency
7. Implement rate limiting to respect API limits
8. Profile to identify bottlenecks
9. Test at scale before production
10. Balance cost, performance, and quality

## References

1. **OpenAI Pricing**: https://openai.com/pricing
2. **Anthropic Pricing**: https://www.anthropic.com/pricing
3. **Token Optimization**: LLM provider best practices
4. **Caching Strategies**: Redis documentation
5. **Performance Monitoring**: Prometheus/Grafana guides
6. **Load Testing**: Locust documentation
7. **Python Profiling**: cProfile documentation
8. **Async Programming**: asyncio best practices
9. **Cost Management**: Cloud cost optimization guides
10. **System Design**: "Designing Data-Intensive Applications"

## Code Examples to Implement

1. Token usage optimizer
2. Multi-level caching system
3. Model router with cost optimization
4. Request batcher
5. Semantic cache implementation
6. Rate limiter with backoff
7. Connection pool manager
8. Cost tracker and reporter
9. Performance profiler
10. Load testing suite
