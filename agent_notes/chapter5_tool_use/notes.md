# Chapter 5: Tool Use (Function Calling) Pattern

## Overview
The Tool Use pattern enables agents to interact with external APIs, databases, services, or execute code, allowing the LLM to decide when and how to use specific external functions based on user requests or task state.

## Key Concepts

### What is Tool Use?
- Enables interaction with external systems beyond text generation
- Breaks limitations of LLM's static training data
- Provides access to real-time information and action execution
- Bridges gap between LLM reasoning and external functionalities

### Tool vs Function Calling
- **Function Calling**: Invoking specific, predefined code functions
- **Tool Calling**: Broader concept including:
  - Traditional functions
  - Complex API endpoints
  - Database requests
  - Instructions to other specialized agents
- **Perspective**: Agents as orchestrators across diverse digital resources

## The Tool Use Process

### Standard Flow
1. **Tool Definition**: Define and describe external functions to LLM
   - Function purpose
   - Function name
   - Parameters (types and descriptions)

2. **LLM Decision**: Evaluate if tool calling is necessary
   - Analyze user request
   - Review available tool definitions
   - Determine appropriate tool

3. **Function Call Generation**: Create structured output
   - Specify tool name
   - Extract arguments from user request
   - Format as JSON object

4. **Tool Execution**: Framework intercepts and executes
   - Identify requested tool
   - Execute external function with arguments
   - Handle execution errors

5. **Observation/Result**: Return output to agent
   - Capture tool execution result
   - Format for LLM consumption

6. **LLM Processing**: Formulate final response
   - Use tool output as context
   - Decide next step (another tool, reflection, final answer)
   - Generate user-friendly response

## Framework Support

### LangChain
- **@tool decorator**: Simplifies tool definition
- **create_tool_calling_agent**: Builds tool-using agents
- **AgentExecutor**: Runtime for agent and tool execution
- **Tool binding**: Attach tools to LLM instances

### Google ADK
- **Pre-built Tools**:
  - Google Search
  - Code Execution (BuiltInCodeExecutor)
  - Vertex AI Search (VSearchAgent)
  - Vertex Extensions
- **Native Integration**: Seamless tool incorporation
- **Enterprise Features**: Security, data privacy, performance guarantees

### CrewAI
- **@tool decorator**: Define custom tools
- **Agent tools parameter**: Assign tools to agents
- **Task-based execution**: Tools used within task context

## Practical Applications

### 1. Information Retrieval from External Sources
- **Use Case**: Weather agent
- **Tool**: Weather API (location → current conditions)
- **Flow**: Query → Identify need → Call tool → Format response
- **Benefit**: Real-time, up-to-date information

### 2. Interacting with Databases and APIs
- **Use Case**: E-commerce agent
- **Tools**: Inventory API, order status API, payment processing
- **Flow**: Query stock → Call inventory API → Return status
- **Benefit**: Access to dynamic, structured data

### 3. Performing Calculations and Data Analysis
- **Use Case**: Financial agent
- **Tools**: Calculator, stock market API, spreadsheet tool
- **Flow**: Get price → Calculate profit → Format result
- **Benefit**: Precise computations beyond LLM capabilities

### 4. Sending Communications
- **Use Case**: Personal assistant agent
- **Tool**: Email sending API
- **Flow**: Extract recipient/subject/body → Send email
- **Benefit**: Real-world action execution

### 5. Executing Code
- **Use Case**: Coding assistant agent
- **Tool**: Code interpreter
- **Flow**: Receive code → Run in sandbox → Analyze output
- **Benefit**: Dynamic code execution and analysis

### 6. Controlling Other Systems or Devices
- **Use Case**: Smart home agent
- **Tool**: Smart device control API
- **Flow**: Parse command → Call device API → Confirm action
- **Benefit**: Physical world interaction

## Google ADK Pre-built Tools

### 1. Google Search Tool
```python
from google.adk.tools import google_search
# Direct interface to Google Search engine
# Enables web searches and external information retrieval
```

### 2. Code Execution Tool
```python
from google.adk.code_executors import BuiltInCodeExecutor
# Sandboxed Python interpreter
# Write and run code for computational tasks
# Deterministic logic and precise calculations
```

### 3. Vertex AI Search (Enterprise Search)
```python
from google.adk.agents import VSearchAgent
# Search specified Vertex AI Search datastore
# Enterprise-grade search capabilities
# Source attributions and grounding metadata
```

### 4. Vertex Extensions
- **Definition**: Structured API wrapper for external APIs
- **Features**:
  - Enterprise-grade security
  - Data privacy guarantees
  - Performance optimization
- **Use Cases**: Code generation, website queries, private datastore analysis
- **Key Difference**: Auto-executed by Vertex AI (vs manual function calling)

## Implementation Patterns

### LangChain Pattern
```python
@tool
def my_tool(param: str) -> str:
    """Tool description"""
    return result

agent = create_tool_calling_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools)
```

### Google ADK Pattern
```python
agent = LlmAgent(
    name="agent_name",
    tools=[google_search, custom_tool],
    code_executor=BuiltInCodeExecutor()
)
```

### CrewAI Pattern
```python
@tool("Tool Name")
def my_tool(param: str) -> float:
    """Tool description"""
    return result

agent = Agent(tools=[my_tool])
```

## Key Considerations

### Tool Definition Best Practices
1. **Clear Descriptions**: Explain tool purpose and usage
2. **Type Annotations**: Specify parameter types
3. **Error Handling**: Raise appropriate exceptions
4. **Return Clean Data**: Structured, parseable outputs
5. **Documentation**: Comprehensive docstrings

### Security Considerations
1. **Sandboxing**: Execute code in isolated environments
2. **Input Validation**: Sanitize tool parameters
3. **Access Control**: Limit tool capabilities
4. **API Key Management**: Secure credential storage
5. **Rate Limiting**: Prevent abuse

### Performance Optimization
1. **Caching**: Store frequently used results
2. **Async Execution**: Non-blocking tool calls
3. **Timeout Handling**: Prevent hanging operations
4. **Batch Operations**: Combine multiple requests
5. **Error Recovery**: Graceful failure handling

## Key Takeaways

1. **External Interaction**: Allows agents to interact with external systems
2. **Clear Definitions**: Tools need descriptions and parameters LLM can understand
3. **LLM Decision-Making**: Model decides when to use tools
4. **Framework Execution**: Frameworks execute actual tool calls and return results
5. **Real-World Actions**: Essential for performing actions and providing up-to-date info
6. **LangChain Simplification**: @tool decorator and AgentExecutor streamline development
7. **ADK Pre-built Tools**: Google Search, Code Execution, Vertex AI Search ready to use

## At a Glance

**What**: LLMs are disconnected from outside world. Knowledge is static, limited to training data. Cannot perform actions or retrieve real-time information. Inherent limitation prevents completing tasks requiring external interaction.

**Why**: Tool Use pattern provides standardized solution. Describes available external functions to LLM. LLM decides if tool needed and generates structured call (JSON). Orchestration layer executes function, retrieves result, feeds back to LLM. Enables incorporation of up-to-date external information.

**Rule of Thumb**: Use when agent needs to break out of LLM's internal knowledge. Essential for real-time data (weather, stocks), private information (company database), precise calculations, code execution, or triggering actions (email, smart devices).

## Visual Pattern

```
User Query
    ↓
LLM Analysis
    ↓
Tool Decision
    ↓
┌───────────────┐
│ Generate      │
│ Function Call │
│ (JSON)        │
└───────┬───────┘
        ↓
┌───────────────┐
│ Framework     │
│ Executes Tool │
└───────┬───────┘
        ↓
┌───────────────┐
│ Tool Result   │
│ (Data/Action) │
└───────┬───────┘
        ↓
LLM Processing
    ↓
Final Response
```

## Comparison: Extensions vs Function Calling

| Aspect | Vertex Extensions | Function Calling |
|--------|------------------|------------------|
| Execution | Auto-executed by Vertex AI | Manual execution required |
| Security | Enterprise-grade controls | User-implemented |
| Integration | Seamless with Google products | Custom integration |
| Use Case | Enterprise applications | General-purpose tools |

## Best Practices

1. **Tool Naming**: Use descriptive, action-oriented names
2. **Parameter Design**: Keep parameters simple and well-typed
3. **Error Messages**: Provide clear, actionable error information
4. **Documentation**: Write comprehensive tool descriptions
5. **Testing**: Thoroughly test tool execution paths
6. **Logging**: Track tool usage and performance
7. **Versioning**: Maintain tool version compatibility
8. **Fallbacks**: Implement graceful degradation
9. **Monitoring**: Track tool success/failure rates
10. **Security**: Validate all inputs and outputs

## Common Patterns

### Sequential Tool Use
```
Tool 1 → Result 1 → Tool 2 → Result 2 → Final Answer
```

### Parallel Tool Use
```
        ┌→ Tool 1 → Result 1 ┐
Query → ├→ Tool 2 → Result 2 ├→ Synthesis → Answer
        └→ Tool 3 → Result 3 ┘
```

### Conditional Tool Use
```
Query → Decision → Tool A (if condition)
                → Tool B (else)
                → No Tool (default)
```

### Iterative Tool Use
```
Tool → Result → Evaluate → Tool (if needed) → ... → Final Answer
```

## References

1. [LangChain Documentation (Tools)](https://python.langchain.com/docs/integrations/tools/)
2. [Google Agent Developer Kit (ADK) Documentation (Tools)](https://google.github.io/adk-docs/tools/)
3. [OpenAI Function Calling Documentation](https://platform.openai.com/docs/guides/function-calling)
4. [CrewAI Documentation (Tools)](https://docs.crewai.com/)
5. [Vertex AI Extensions](https://cloud.google.com/vertex-ai/docs/extensions/overview)
