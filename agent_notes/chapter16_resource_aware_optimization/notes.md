# Chapter 16: Resource-Aware Optimization Pattern

## Overview

The Resource-Aware Optimization pattern enables intelligent agents to dynamically monitor and manage computational, temporal, and financial resources during operation. Unlike simple planning (which focuses on action sequencing), this pattern requires agents to make strategic decisions about resource allocation to achieve goals within specified budgets or optimize efficiency.

**Core Problem**: LLM-based applications face critical trade-offs:
- **Cost vs. Quality**: Powerful models are expensive, simple models are cheap
- **Speed vs. Accuracy**: Fast models may be less accurate, accurate models slower
- **Resource Constraints**: Limited compute, memory, API quotas, energy
- **Dynamic Requirements**: Task complexity varies, requiring adaptive resource allocation

**Solution**: Build agents that intelligently:
- Classify task complexity before execution
- Route tasks to appropriate models/tools based on requirements
- Monitor resource consumption in real-time
- Adapt strategies based on constraints and feedback
- Implement fallback mechanisms for graceful degradation

**Key Principle**: Optimize the balance between response quality and resource consumption by dynamically selecting the right tool for each job.

## Key Concepts

### 1. Dynamic Model Switching

Strategic selection of LLMs based on task complexity and resource availability.

**Model Tiers**:
- **Lightweight**: Fast, cheap, good for simple tasks (e.g., GPT-3.5, Gemini Flash)
- **Medium**: Balanced performance and cost (e.g., GPT-4o-mini)
- **Heavyweight**: Powerful, expensive, for complex reasoning (e.g., GPT-4, Gemini Pro, o1)

**Switching Criteria**:
- **Task Complexity**: Simple queries → lightweight, complex → heavyweight
- **Budget Constraints**: Limited budget → prefer cheaper models
- **Latency Requirements**: Real-time needs → faster models
- **Accuracy Requirements**: Critical decisions → more accurate models

**Example Decision Logic**:
```
Query: "What is 2+2?"
→ Classification: Simple
→ Model: GPT-3.5-turbo (cheap, fast)

Query: "Analyze the economic implications of quantum computing on global markets"
→ Classification: Complex reasoning
→ Model: GPT-4 or o1 (powerful, accurate)
```

### 2. Router Agent

Intelligent component that classifies tasks and routes them to appropriate resources.

**Router Functions**:
- **Classification**: Analyze task complexity
- **Routing**: Direct to appropriate model/agent
- **Load Balancing**: Distribute across available resources
- **Fallback**: Handle unavailable resources

**Classification Methods**:
- **Rule-Based**: Simple heuristics (query length, keywords)
- **ML-Based**: Trained classifier for complexity
- **LLM-Based**: Use small LLM to classify before routing
- **Hybrid**: Combine multiple approaches

**Routing Strategies**:
- **Complexity-Based**: Route by task difficulty
- **Cost-Based**: Minimize API costs
- **Latency-Based**: Optimize for speed
- **Quality-Based**: Maximize accuracy
- **Balanced**: Optimize multiple objectives

### 3. Critique Agent

Evaluates responses and provides feedback for optimization.

**Critique Functions**:
- **Quality Assessment**: Evaluate response accuracy and completeness
- **Error Detection**: Identify mistakes or inconsistencies
- **Routing Feedback**: Inform router about misclassifications
- **Performance Monitoring**: Track metrics over time

**Feedback Loop**:
```
Task → Router → Model → Response → Critique → Feedback → Router Improvement
```

**Critique Criteria**:
- Accuracy and correctness
- Completeness and thoroughness
- Relevance to query
- Clarity and coherence
- Resource efficiency

### 4. Fallback Mechanisms

Ensure graceful degradation when preferred resources unavailable.

**Fallback Strategies**:
- **Model Fallback**: Primary model unavailable → use backup
- **Quality Degradation**: Accept lower quality for availability
- **Cached Responses**: Use previous similar responses
- **Partial Results**: Return incomplete but useful information
- **Error Messages**: Inform user of limitations

**Fallback Chain Example**:
```
Primary: GPT-4 (unavailable due to rate limit)
↓
Fallback 1: GPT-4o-mini (available)
↓
Fallback 2: GPT-3.5-turbo (if Fallback 1 fails)
↓
Final: Cached response or error message
```

### 5. Resource Monitoring

Track and manage resource consumption in real-time.

**Monitored Resources**:
- **Computational**: CPU, GPU, memory usage
- **Financial**: API costs, token usage
- **Temporal**: Response time, latency
- **Network**: Bandwidth, API calls
- **Energy**: Battery life (for edge devices)

**Monitoring Metrics**:
- Tokens consumed per request
- API call costs
- Response latency
- Success/failure rates
- Resource utilization percentages

**Monitoring Actions**:
- Alert when approaching limits
- Throttle requests if needed
- Switch to cheaper alternatives
- Cache frequent queries
- Optimize prompt sizes

### 6. Adaptive Tool Selection

Choose the most efficient tool for each sub-task.

**Tool Selection Criteria**:
- **Cost**: API pricing, compute requirements
- **Latency**: Response time
- **Accuracy**: Quality of results
- **Availability**: Service uptime
- **Rate Limits**: API quotas

**Example**:
```
Task: Get weather information
Options:
- Weather API (fast, cheap, accurate)
- Web scraping (slow, free, less reliable)
- LLM generation (expensive, may hallucinate)

Selection: Weather API (optimal for this task)
```

### 7. Context Management

Optimize context window usage to reduce costs and improve performance.

**Context Optimization Techniques**:
- **Pruning**: Remove irrelevant history
- **Summarization**: Compress long conversations
- **Selective Retention**: Keep only important information
- **Sliding Window**: Maintain fixed context size
- **Hierarchical Context**: Different detail levels

**Benefits**:
- Reduced token costs
- Faster inference
- Better focus on relevant information
- Avoid context window limits

### 8. Learned Resource Allocation

Use machine learning to optimize resource allocation over time.

**Learning Approaches**:
- **Reinforcement Learning**: Reward efficient allocations
- **Supervised Learning**: Train on historical data
- **Online Learning**: Adapt in real-time
- **Transfer Learning**: Apply patterns across domains

**What to Learn**:
- Optimal model for each query type
- Cost-quality trade-off curves
- User preference patterns
- Failure prediction

## Practical Applications

### 1. Cost-Optimized LLM Usage
**Scenario**: Budget-constrained chatbot
- **Challenge**: Limited API budget
- **Solution**: Route simple queries to GPT-3.5, complex to GPT-4
- **Benefit**: 10x cost reduction while maintaining quality
- **Example**: FAQ → cheap model, technical support → expensive model

### 2. Latency-Sensitive Operations
**Scenario**: Real-time customer service
- **Challenge**: Must respond within 2 seconds
- **Solution**: Use fast models, cache common queries
- **Benefit**: Meet SLA while controlling costs
- **Example**: Greeting → instant cached, complex → fast model

### 3. Energy-Efficient Edge Deployment
**Scenario**: Mobile AI assistant
- **Challenge**: Limited battery life
- **Solution**: Process simple tasks locally, complex in cloud
- **Benefit**: Extended battery life, reduced data usage
- **Example**: Voice commands → local, research → cloud

### 4. Multi-Tier Service Offerings
**Scenario**: SaaS with free and premium tiers
- **Challenge**: Differentiate service levels
- **Solution**: Free → basic models, Premium → advanced models
- **Benefit**: Monetization while serving all users
- **Example**: Free tier → GPT-3.5, Premium → GPT-4

### 5. Adaptive Research Assistant
**Scenario**: Academic research tool
- **Challenge**: Varying complexity of research tasks
- **Solution**: Simple lookups → fast model, analysis → powerful model
- **Benefit**: Efficient resource use across diverse tasks
- **Example**: Citation lookup → cheap, literature review → expensive

### 6. Financial Analysis Platform
**Scenario**: Investment research tool
- **Challenge**: Balance speed and accuracy for different analyses
- **Solution**: Quick summaries → fast model, detailed forecasts → accurate model
- **Benefit**: Timely insights with controlled costs
- **Example**: Market overview → fast, portfolio optimization → accurate

### 7. Content Moderation System
**Scenario**: Social media platform
- **Challenge**: High volume, varying content complexity
- **Solution**: Simple checks → rule-based, ambiguous → LLM
- **Benefit**: Scale to millions of posts efficiently
- **Example**: Spam detection → rules, hate speech → LLM

### 8. Code Generation IDE
**Scenario**: AI coding assistant
- **Challenge**: Different code tasks have different complexity
- **Solution**: Autocomplete → fast model, architecture → powerful model
- **Benefit**: Responsive IDE with intelligent assistance
- **Example**: Variable names → fast, algorithm design → powerful

### 9. Healthcare Diagnostic Assistant
**Scenario**: Medical decision support
- **Challenge**: Critical accuracy for diagnoses, speed for triage
- **Solution**: Triage → fast model, diagnosis → accurate model + human review
- **Benefit**: Efficient workflow with safety
- **Example**: Symptom check → fast, differential diagnosis → accurate

### 10. E-commerce Recommendation Engine
**Scenario**: Product recommendations
- **Challenge**: Personalization at scale
- **Solution**: Simple recommendations → rules, complex → ML model
- **Benefit**: Personalized experience at reasonable cost
- **Example**: Popular items → cache, personalized → model

## Implementation Details

### Basic Router Implementation

```python
class TaskRouter:
    def __init__(self):
        self.cheap_model = "gpt-3.5-turbo"
        self.expensive_model = "gpt-4"
    
    def classify_complexity(self, query: str) -> str:
        """Simple rule-based classification."""
        word_count = len(query.split())
        
        if word_count < 10:
            return "simple"
        elif word_count < 50:
            return "medium"
        else:
            return "complex"
    
    def route(self, query: str) -> str:
        """Route to appropriate model."""
        complexity = self.classify_complexity(query)
        
        if complexity == "simple":
            return self.cheap_model
        else:
            return self.expensive_model
```

### LLM-Based Router

```python
def llm_classify(query: str, llm) -> str:
    """Use LLM to classify query complexity."""
    prompt = f"""Classify this query as 'simple', 'reasoning', or 'search':

Query: {query}

Respond with only one word: simple, reasoning, or search"""
    
    response = llm.invoke(prompt)
    return response.strip().lower()
```

### Resource-Aware Execution

```python
class ResourceAwareAgent:
    def __init__(self, budget: float):
        self.budget = budget
        self.spent = 0.0
        self.model_costs = {
            "gpt-3.5-turbo": 0.001,
            "gpt-4": 0.03
        }
    
    def execute(self, query: str) -> str:
        # Check budget
        if self.spent >= self.budget:
            return "Budget exceeded. Using cached response."
        
        # Route based on remaining budget
        if self.budget - self.spent > 0.03:
            model = "gpt-4"
        else:
            model = "gpt-3.5-turbo"
        
        # Execute and track cost
        response = self.call_model(model, query)
        self.spent += self.model_costs[model]
        
        return response
```

### Fallback Chain

```python
def execute_with_fallback(query: str, models: list) -> str:
    """Try models in order until one succeeds."""
    for model in models:
        try:
            return call_model(model, query)
        except Exception as e:
            print(f"{model} failed: {e}")
            continue
    
    return "All models failed. Please try again later."

# Usage
models = ["gpt-4", "gpt-4o-mini", "gpt-3.5-turbo"]
response = execute_with_fallback(query, models)
```

### Context Pruning

```python
def prune_context(messages: list, max_tokens: int = 4000) -> list:
    """Keep only recent messages within token limit."""
    total_tokens = sum(len(m["content"].split()) for m in messages)
    
    while total_tokens > max_tokens and len(messages) > 1:
        # Remove oldest message (keep system message)
        messages.pop(1)
        total_tokens = sum(len(m["content"].split()) for m in messages)
    
    return messages
```



## Visual Patterns

### Resource-Aware Optimization Flow

```
┌─────────────────────────────────────────────────────────────┐
│                      USER QUERY                             │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────────────┐
│                   ROUTER AGENT                              │
│              Classify Query Complexity                      │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
                  ┌──────────────┐
                  │ Complexity?  │
                  └──────┬───────┘
                         │
        ┌────────────────┼────────────────┐
        │                │                │
     SIMPLE          REASONING        SEARCH
        │                │                │
        ↓                ↓                ↓
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ GPT-3.5      │  │  GPT-4 or    │  │  GPT-4 +     │
│ (Fast/Cheap) │  │  o1 (Power)  │  │  Web Search  │
└──────┬───────┘  └──────┬───────┘  └──────┬───────┘
       │                 │                 │
       └─────────────────┼─────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────┐
│                    RESPONSE                                 │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────────────┐
│                  CRITIQUE AGENT                             │
│         Evaluate Quality & Routing Decision                 │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
                  ┌──────────────┐
                  │  Feedback    │
                  │  to Router   │
                  └──────────────┘
```

### Fallback Mechanism

```
┌─────────────────┐
│  Primary Model  │
│    (GPT-4)      │
└────────┬────────┘
         │
         ↓
    ┌─────────┐
    │Available?│
    └────┬────┘
         │
    ┌────┴────┐
   YES       NO
    │         │
    ↓         ↓
 Execute  ┌─────────────────┐
          │ Fallback Model  │
          │  (GPT-4o-mini)  │
          └────────┬────────┘
                   │
                   ↓
              ┌─────────┐
              │Available?│
              └────┬────┘
                   │
              ┌────┴────┐
             YES       NO
              │         │
              ↓         ↓
           Execute  ┌─────────────────┐
                    │ Final Fallback  │
                    │  (GPT-3.5)      │
                    └────────┬────────┘
                             │
                             ↓
                        ┌─────────┐
                        │Available?│
                        └────┬────┘
                             │
                        ┌────┴────┐
                       YES       NO
                        │         │
                        ↓         ↓
                     Execute   Error
```

### Cost vs. Quality Trade-off

```
Quality
  ↑
  │                    ● GPT-4 / o1
  │                   (High Quality, High Cost)
  │
  │              ● GPT-4o-mini
  │             (Medium Quality, Medium Cost)
  │
  │        ● GPT-3.5-turbo
  │       (Lower Quality, Low Cost)
  │
  │  ● Rule-based
  │ (Basic, Minimal Cost)
  │
  └────────────────────────────────────────→ Cost
```

### Resource Monitoring Dashboard

```
┌─────────────────────────────────────────────────────────────┐
│                  RESOURCE MONITOR                           │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Budget:     $100.00                                        │
│  Spent:      $45.23  [████████░░░░░░░░░░] 45%             │
│  Remaining:  $54.77                                         │
│                                                             │
│  API Calls:  1,234 / 10,000  [████░░░░░░░░░░░░] 12%       │
│                                                             │
│  Avg Latency: 1.2s                                          │
│  Success Rate: 98.5%                                        │
│                                                             │
│  Model Usage:                                               │
│    GPT-3.5:  60% (750 calls)                               │
│    GPT-4:    35% (434 calls)                               │
│    o1:        5% (50 calls)                                │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## Comparison: Model Selection Strategies

| Strategy | Pros | Cons | Best For |
|----------|------|------|----------|
| **Always Cheap** | Lowest cost | Lower quality | High-volume, low-stakes |
| **Always Expensive** | Highest quality | Highest cost | Critical, low-volume |
| **Rule-Based Routing** | Simple, predictable | May misclassify | Clear complexity patterns |
| **LLM-Based Routing** | Accurate classification | Added latency/cost | Nuanced complexity |
| **Learned Routing** | Optimizes over time | Requires training data | Long-term optimization |
| **User-Selected** | User control | Requires user knowledge | Power users |

## Best Practices

### 1. Start with Simple Classification
- Begin with rule-based routing (query length, keywords)
- Add complexity only when needed
- Measure classification accuracy
- Iterate based on real usage patterns

### 2. Monitor Resource Consumption
- Track costs per query type
- Monitor latency and success rates
- Set up alerts for budget thresholds
- Analyze usage patterns regularly

### 3. Implement Robust Fallbacks
- Always have backup models
- Test fallback chains regularly
- Provide graceful degradation
- Inform users of service level

### 4. Optimize Context Management
- Prune irrelevant history
- Summarize long conversations
- Use sliding windows
- Cache frequent queries

### 5. Balance Quality and Cost
- Define acceptable quality thresholds
- Test different model combinations
- A/B test routing strategies
- Gather user feedback

### 6. Use Critique for Improvement
- Evaluate routing decisions
- Identify misclassifications
- Refine classification logic
- Track improvement over time

### 7. Cache Aggressively
- Cache common queries
- Use semantic similarity for cache hits
- Set appropriate TTLs
- Invalidate stale cache

### 8. Implement Rate Limiting
- Respect API quotas
- Throttle requests when needed
- Queue non-urgent requests
- Prioritize critical tasks

### 9. Test Under Load
- Simulate high traffic
- Test fallback mechanisms
- Measure performance degradation
- Plan for scale

### 10. Document Resource Policies
- Define routing rules clearly
- Document fallback chains
- Specify budget allocations
- Communicate to stakeholders

## Common Pitfalls

### 1. Over-Optimization
**Problem**: Too complex routing logic, diminishing returns
**Solution**: Start simple, add complexity only when justified by data

### 2. Ignoring Latency Costs
**Problem**: Classification adds latency
**Solution**: Use fast classifiers, cache decisions

### 3. Poor Fallback Design
**Problem**: Fallbacks fail together
**Solution**: Diverse fallback options, test regularly

### 4. No Monitoring
**Problem**: Can't optimize without data
**Solution**: Implement comprehensive monitoring from day one

### 5. Rigid Routing
**Problem**: Can't adapt to changing patterns
**Solution**: Use learned or adaptive routing

### 6. Inadequate Budget Planning
**Problem**: Running out of budget mid-month
**Solution**: Set daily/weekly limits, monitor closely

### 7. Ignoring User Feedback
**Problem**: Optimizing wrong metrics
**Solution**: Gather and incorporate user satisfaction data

### 8. No Graceful Degradation
**Problem**: Complete failure when resources exhausted
**Solution**: Always have fallback options

### 9. Context Bloat
**Problem**: Sending too much context, wasting tokens
**Solution**: Implement context pruning and summarization

### 10. One-Size-Fits-All
**Problem**: Same strategy for all users/tasks
**Solution**: Segment users, personalize routing

## Implementation Checklist

- [ ] Define resource constraints (budget, latency, quotas)
- [ ] Identify task complexity categories
- [ ] Select models for each complexity tier
- [ ] Implement router agent with classification logic
- [ ] Set up fallback chains for each model
- [ ] Implement resource monitoring and tracking
- [ ] Add context management (pruning, summarization)
- [ ] Create critique agent for quality evaluation
- [ ] Set up feedback loop to router
- [ ] Implement caching for common queries
- [ ] Add rate limiting and throttling
- [ ] Configure alerts for resource thresholds
- [ ] Test routing accuracy with sample queries
- [ ] Measure cost savings vs. baseline
- [ ] Validate quality meets requirements
- [ ] Load test under high traffic
- [ ] Document routing rules and policies
- [ ] Train team on resource management
- [ ] Set up dashboards for monitoring
- [ ] Plan for continuous optimization

## At a Glance

**What**: LLM-based applications face critical trade-offs between quality and resource consumption (cost, latency, compute). Without dynamic management, systems cannot adapt to varying task complexities or operate within budgetary and performance constraints.

**Why**: The Resource-Aware Optimization pattern provides a standardized solution through intelligent resource allocation. A Router Agent classifies task complexity and routes to appropriate models (cheap/fast for simple, expensive/powerful for complex). A Critique Agent evaluates responses and refines routing logic. Fallback mechanisms ensure graceful degradation when resources unavailable.

**When**: Use this pattern when operating under strict budgets, building latency-sensitive applications, deploying on resource-constrained hardware, balancing quality vs. cost trade-offs, or managing complex workflows with varying resource requirements.

**How**:
1. Classify task complexity (simple, reasoning, search)
2. Route to appropriate model tier based on classification
3. Monitor resource consumption (cost, latency, quotas)
4. Evaluate response quality with critique agent
5. Provide feedback to improve routing decisions
6. Implement fallback chains for reliability
7. Optimize context and cache frequent queries

## Key Takeaways

1. **Dynamic Resource Management**: Intelligently allocate resources based on task requirements
2. **Router Agent**: Classify complexity and route to appropriate models
3. **Model Tiers**: Use cheap models for simple tasks, expensive for complex
4. **Critique Agent**: Evaluate quality and refine routing logic
5. **Fallback Mechanisms**: Ensure graceful degradation when resources unavailable
6. **Context Optimization**: Prune and summarize to reduce token costs
7. **Monitoring Essential**: Track costs, latency, success rates continuously
8. **Balance Trade-offs**: Optimize for quality, cost, and speed simultaneously
9. **Adaptive Learning**: Improve routing decisions over time with feedback
10. **Graceful Degradation**: Maintain service even under resource constraints

## Advanced Optimization Techniques

### 1. Adaptive Tool Selection
- Choose most efficient tool for each sub-task
- Consider API costs, latency, accuracy
- Dynamic tool switching based on availability

### 2. Contextual Pruning & Summarization
- Minimize prompt token count
- Summarize conversation history
- Retain only relevant information

### 3. Proactive Resource Prediction
- Forecast future workloads
- Allocate resources proactively
- Prevent bottlenecks

### 4. Cost-Sensitive Exploration
- Minimize communication costs in multi-agent systems
- Optimize collaboration strategies
- Balance computation vs. communication

### 5. Energy-Efficient Deployment
- Minimize energy footprint
- Extend battery life on edge devices
- Reduce operational costs

### 6. Parallelization & Distributed Computing
- Leverage distributed resources
- Distribute workloads across machines
- Achieve greater efficiency

### 7. Learned Resource Allocation
- Use RL to optimize allocation
- Adapt based on feedback
- Improve efficiency over time

### 8. Prioritization of Critical Tasks
- Allocate more resources to important tasks
- Deprioritize non-urgent requests
- Ensure SLA compliance

## References

### Official Documentation
- **Google ADK**: https://google.github.io/adk-docs/
- **OpenAI Models**: https://platform.openai.com/docs/models
- **Anthropic Claude**: https://docs.anthropic.com/claude/docs
- **Google Gemini**: https://ai.google.dev/gemini-api/docs

### Model Routing Services
- **OpenRouter**: https://openrouter.ai/ - Unified API for multiple models with auto-routing
- **LiteLLM**: https://docs.litellm.ai/ - Unified interface for 100+ LLMs
- **Portkey**: https://portkey.ai/ - LLM gateway with routing and fallbacks

### Cost Optimization Tools
- **OpenAI Token Counter**: https://platform.openai.com/tokenizer
- **LangChain Token Tracking**: https://python.langchain.com/docs/modules/callbacks/
- **Helicone**: https://www.helicone.ai/ - LLM observability and cost tracking

### Research Papers
- Sheng, Y., et al. (2023). *FlexGen: High-Throughput Generative Inference of Large Language Models*
- Zheng, L., et al. (2023). *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*
- Chen, L., et al. (2023). *FrugalGPT: How to Use Large Language Models While Reducing Cost*

### Industry Resources
- OpenAI. (2024). *Best Practices for Production*
- Anthropic. (2024). *Claude Model Comparison*
- Google. (2024). *Gemini Model Selection Guide*

### Related Patterns
- **Chapter 2: Routing** - Conditional logic for agent selection
- **Chapter 4: Reflection** - Quality evaluation and improvement
- **Chapter 11: Goal Setting** - Achieving goals within constraints
- **Chapter 12: Exception Handling** - Fallback mechanisms
- **Chapter 14: RAG** - Optimizing retrieval costs

### Tools and Frameworks
- **LangChain**: Cost tracking and model switching
- **LlamaIndex**: Resource-aware query engines
- **Semantic Kernel**: Model orchestration
- **Haystack**: Pipeline optimization
- **DSPy**: Optimizing LM pipelines

### Monitoring and Observability
- **LangSmith**: LangChain monitoring
- **Weights & Biases**: ML experiment tracking
- **Datadog**: Application performance monitoring
- **Prometheus**: Metrics collection
- **Grafana**: Visualization dashboards
