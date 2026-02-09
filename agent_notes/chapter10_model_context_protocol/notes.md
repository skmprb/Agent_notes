# Chapter 10: Model Context Protocol (MCP) Pattern

## Overview
The Model Context Protocol (MCP) is an open standard that provides a standardized interface for LLMs to interact with external resources, enabling consistent and predictable integration with systems, databases, and tools.

## Key Concepts

### What is MCP?
- **Universal Adapter**: Allows any LLM to connect to any external system
- **Open Standard**: Standardizes LLM communication with external applications
- **Connection Mechanism**: Simplifies context acquisition, action execution, system interaction
- **Compatibility**: Works with Gemini, GPT models, Mixtral, Claude, etc.

### Core Principle
MCP operates on a client-server architecture, defining how resources (data), prompts (templates), and tools (functions) are exposed by servers and consumed by clients.

## MCP Architecture

### Components

#### 1. Large Language Model (LLM)
- Core intelligence
- Processes user requests
- Formulates plans
- Decides when external access needed

#### 2. MCP Client
- Application/wrapper around LLM
- Intermediary translator
- Discovers and connects to MCP Servers
- Translates LLM intent to MCP requests

#### 3. MCP Server
- Gateway to external world
- Exposes tools, resources, prompts
- Domain-specific (database, email, API)
- Manages authorization

#### 4. Third-Party (3P) Service (Optional)
- Actual external tool/application/data source
- Ultimate endpoint for actions
- Examples: Database, SaaS platform, public API

### Interaction Flow

1. **Discovery**: Client queries server for capabilities
2. **Request Formulation**: LLM determines tool need and parameters
3. **Client Communication**: Client sends standardized call to server
4. **Server Execution**: Server authenticates, validates, executes action
5. **Response and Context Update**: Server returns result, client updates LLM context

## MCP vs Tool Function Calling

### Tool Function Calling
- **Nature**: Direct request to specific, pre-defined function
- **Model**: One-to-one communication
- **Standardization**: Proprietary, vendor-specific
- **Scope**: Specific function execution
- **Architecture**: Direct LLM-to-application
- **Discovery**: Explicit tool list in conversation
- **Reusability**: Tightly coupled to specific application
- **Analogy**: Custom-built tools for fixed tasks

### Model Context Protocol (MCP)
- **Nature**: Standardized interface for discovery and communication
- **Model**: Client-server architecture
- **Standardization**: Open, promotes interoperability
- **Scope**: Broader framework for tool ecosystem
- **Architecture**: LLM applications (clients) connect to MCP servers
- **Discovery**: Dynamic capability discovery
- **Reusability**: Standalone, reusable MCP servers
- **Analogy**: Universal power outlet system

### Key Distinction
**Function Calling**: Direct access to few specific functions
**MCP**: Standardized framework for discovering and using vast range of resources

## Important Considerations

### 1. API Design Quality
- **Risk**: Simply wrapping legacy APIs without modification
- **Problem**: Suboptimal for agent use
- **Example**: Ticketing system retrieving full tickets one-by-one
- **Solution**: Improve underlying API with filtering, sorting
- **Principle**: Agents require strong deterministic support

### 2. Data Format Compatibility
- **Issue**: MCP doesn't enforce agent-friendly data formats
- **Problem**: API output may not be understandable by agent
- **Example**: Document store returning PDFs (agent can't parse)
- **Solution**: Return textual format (Markdown) agent can process
- **Principle**: Consider data exchange nature, not just connection

### 3. Tool vs Resource vs Prompt
- **Resource**: Static data (PDF file, database record)
- **Tool**: Executable function (send email, query API)
- **Prompt**: Template guiding LLM interaction

### 4. Discoverability
- **Advantage**: Dynamic "just-in-time" discovery
- **Benefit**: Agents adapt to new capabilities without redeployment
- **Process**: Client queries server for available tools/resources

### 5. Security
- **Requirements**: Authentication and authorization
- **Control**: Which clients access which servers
- **Permissions**: Specific actions allowed per client

### 6. Implementation
- **Complexity**: Can be complex to implement
- **Simplification**: SDKs from providers (Anthropic, FastMCP)
- **Benefit**: Abstract boilerplate code

### 7. Error Handling
- **Strategy**: Comprehensive error communication
- **Types**: Tool failure, unavailable server, invalid request
- **Purpose**: LLM understands failure, tries alternatives

### 8. Deployment Options
- **Local Server**: Same machine as agent (speed, security)
- **Remote Server**: Different server (shared, scalable access)

### 9. Processing Modes
- **On-demand**: Interactive sessions, real-time access
- **Batch**: Large-scale processing, data analysis pipelines

### 10. Transportation Mechanism
- **Local**: JSON-RPC over STDIO (inter-process communication)
- **Remote**: Streamable HTTP, Server-Sent Events (SSE)

## Practical Applications

### 1. Database Integration
- **Capability**: Access and interact with structured data
- **Example**: MCP Toolbox for Databases with Google BigQuery
- **Actions**: Query datasets, generate reports, update records
- **Interface**: Natural language commands

### 2. Generative Media Orchestration
- **Capability**: Integrate with generative media services
- **Tools**: MCP Tools for Genmedia Services
- **Services**:
  - Google Imagen (image generation)
  - Google Veo (video creation)
  - Google Chirp 3 HD (realistic voices)
  - Google Lyria (music composition)

### 3. External API Interaction
- **Capability**: Call and receive responses from any external API
- **Examples**: Weather data, stock prices, emails, CRM systems
- **Benefit**: Extend capabilities beyond core language model

### 4. Reasoning-Based Information Extraction
- **Capability**: Query-dependent information extraction
- **Advantage**: Surpasses conventional search/retrieval
- **Process**: Analyze text, extract precise information
- **Example**: Extract specific clause answering complex question

### 5. Custom Tool Development
- **Capability**: Build and expose custom tools
- **Method**: Create MCP server (e.g., FastMCP)
- **Benefit**: Standardized access to proprietary systems
- **Advantage**: No LLM modification needed

### 6. Standardized LLM-to-Application Communication
- **Capability**: Consistent communication layer
- **Benefits**:
  - Reduced integration overhead
  - Interoperability between providers
  - Simplified complex system development

### 7. Complex Workflow Orchestration
- **Capability**: Combine various MCP-exposed tools
- **Example**: Retrieve data → Generate image → Draft email → Send
- **Benefit**: Multi-step, multi-service workflows

### 8. IoT Device Control
- **Capability**: LLM interaction with IoT devices
- **Examples**: Smart home appliances, industrial sensors, robotics
- **Benefit**: Natural language control and automation

### 9. Financial Services Automation
- **Capability**: Interact with financial systems
- **Actions**: Analyze data, execute trades, generate advice, automate reporting
- **Benefit**: Secure, standardized communication

## Google ADK Integration

### Agent Setup with MCPToolset

#### File System Example
```python
from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset, StdioServerParameters

root_agent = LlmAgent(
    model='gemini-2.0-flash',
    name='filesystem_assistant_agent',
    instruction='Help the user manage their files.',
    tools=[
        MCPToolset(
            connection_params=StdioServerParameters(
                command='npx',
                args=["-y", "@modelcontextprotocol/server-filesystem", "/path/to/folder"]
            )
        )
    ]
)
```

### Connection Methods

#### 1. NPX (Node Package Execute)
- Bundled with npm 5.2.0+
- Execute Node.js packages from npm registry
- No global installation needed
- Common for community MCP servers

#### 2. Python3
```python
connection_params = StdioConnectionParams(
    server_params={
        "command": "python3",
        "args": ["./agent/mcp_server.py"],
        "env": {"SERVICE_ACCOUNT_PATH": path, "DRIVE_FOLDER_ID": id}
    }
)
```

#### 3. UVX (Python)
- Execute commands in temporary, isolated Python environment
- Run tools without global/project installation
```python
connection_params = StdioConnectionParams(
    server_params={
        "command": "uvx",
        "args": ["mcp-google-sheets@latest"],
        "env": {"SERVICE_ACCOUNT_PATH": path}
    }
)
```

## FastMCP

### Overview
- **Purpose**: High-level Python framework for MCP server development
- **Benefit**: Simplifies protocol complexities
- **Focus**: Core logic, not boilerplate

### Key Features

#### 1. Simple Decorators
- Rapid tool, resource, prompt definition
- Python decorators for registration

#### 2. Automatic Schema Generation
- Interprets function signatures
- Uses type hints and docstrings
- Constructs AI model interface specs
- Minimizes manual configuration

#### 3. Advanced Patterns
- Server composition
- Proxying capabilities
- Modular development
- Seamless service integration

#### 4. Optimizations
- Efficient execution
- Distributed systems support
- Scalable AI applications

### Server Setup Example
```python
from fastmcp import FastMCP

mcp_server = FastMCP()

@mcp_server.tool
def greet(name: str) -> str:
    """Generates a personalized greeting."""
    return f"Hello, {name}! Nice to meet you."

if __name__ == "__main__":
    mcp_server.run(transport="http", host="127.0.0.1", port=8000)
```

### Client Setup (ADK)
```python
from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset, HttpServerParameters

root_agent = LlmAgent(
    model='gemini-2.0-flash',
    name='fastmcp_greeter_agent',
    instruction='You are a friendly assistant that can greet people.',
    tools=[
        MCPToolset(
            connection_params=HttpServerParameters(url="http://localhost:8000"),
            tool_filter=['greet']
        )
    ]
)
```

## Key Takeaways

1. **Open Standard**: MCP facilitates standardized LLM-external system communication
2. **Client-Server Architecture**: Defines resource, prompt, and tool exposure/consumption
3. **ADK Support**: Use existing MCP servers and expose ADK tools via MCP
4. **FastMCP**: Simplifies Python-based MCP server development
5. **Genmedia Integration**: Access Google Cloud generative media capabilities
6. **Real-World Interaction**: Enables dynamic information access and action execution
7. **Interoperability**: Promotes ecosystem of reusable, compatible components

## At a Glance

**What**: LLMs need to move beyond text generation to interact with external environment. Without standardized communication, each integration becomes custom, complex, non-reusable. Ad-hoc approach hinders scalability and makes complex AI systems difficult.

**Why**: MCP provides standardized solution as universal interface between LLMs and external systems. Open protocol defines capability discovery and usage. Client-server model allows servers to expose tools/resources/prompts to compliant clients. Fosters interoperable, reusable component ecosystem, simplifying complex agentic workflows.

**Rule of Thumb**: Use MCP for complex, scalable, enterprise-grade agentic systems needing diverse, evolving external tools/data/APIs. Ideal when interoperability is priority and agents need dynamic capability discovery without redeployment. For simple applications with fixed, limited functions, direct tool calling may suffice.

## Visual Pattern

```
┌─────────────────┐
│      LLM        │
│  (Intelligence) │
└────────┬────────┘
         ↓
┌─────────────────┐
│   MCP Client    │
│  (Translator)   │
└────────┬────────┘
         ↓
    Discovery &
    Communication
         ↓
┌─────────────────┐
│   MCP Server    │
│   (Gateway)     │
└────────┬────────┘
         ↓
┌─────────────────┐
│  3P Service     │
│ (External Tool) │
└─────────────────┘
```

## Interaction Flow Diagram

```
1. Discovery
   Client → Server: "What capabilities?"
   Server → Client: "Tools: [A, B], Resources: [X, Y]"

2. Request Formulation
   LLM: "Need to use Tool A with params P"

3. Client Communication
   Client → Server: Standardized call to Tool A(P)

4. Server Execution
   Server: Authenticate → Validate → Execute → Get Result

5. Response & Context Update
   Server → Client: Result R
   Client → LLM: Update context with R
```

## Best Practices

### Server Development
1. **Design Agent-Friendly APIs**: Include filtering, sorting, pagination
2. **Return Parseable Formats**: Use text-based formats (JSON, Markdown)
3. **Implement Robust Error Handling**: Clear error messages
4. **Add Authentication**: Secure access control
5. **Document Tools Clearly**: Comprehensive descriptions and examples
6. **Use Type Hints**: Enable automatic schema generation
7. **Test Thoroughly**: Validate all tool behaviors

### Client Integration
1. **Use Tool Filters**: Limit exposed tools when appropriate
2. **Handle Errors Gracefully**: Implement retry logic
3. **Monitor Performance**: Track tool usage and latency
4. **Cache When Possible**: Reduce redundant calls
5. **Validate Inputs**: Ensure parameters are correct
6. **Log Interactions**: Track tool calls for debugging

### Security
1. **Implement Authentication**: Verify client identity
2. **Use Authorization**: Control access per client
3. **Validate All Inputs**: Prevent injection attacks
4. **Encrypt Communications**: Use HTTPS for remote servers
5. **Rate Limit**: Prevent abuse
6. **Audit Logs**: Track all tool executions

## Comparison: MCP vs Function Calling

| Aspect | Tool Function Calling | Model Context Protocol |
|--------|----------------------|------------------------|
| Standardization | Proprietary, vendor-specific | Open, interoperable |
| Scope | Specific function execution | Broad tool ecosystem |
| Architecture | One-to-one LLM-to-app | Client-server |
| Discovery | Explicit tool list | Dynamic discovery |
| Reusability | Tightly coupled | Standalone servers |
| Complexity | Simple for few tools | Better for many tools |
| Scalability | Limited | High |

## Implementation Checklist

- [ ] Identify external systems to integrate
- [ ] Choose MCP server implementation (FastMCP, custom)
- [ ] Design agent-friendly APIs
- [ ] Implement tools with clear descriptions
- [ ] Add authentication and authorization
- [ ] Set up error handling
- [ ] Choose deployment model (local vs remote)
- [ ] Configure MCP client (ADK agent)
- [ ] Test tool discovery and execution
- [ ] Implement monitoring and logging
- [ ] Document tools and usage
- [ ] Deploy and scale as needed

## References

1. [Model Context Protocol (MCP) Documentation](https://google.github.io/adk-docs/mcp/)
2. [FastMCP Documentation](https://github.com/jlowin/fastmcp)
3. [MCP Tools for Genmedia Services](https://google.github.io/adk-docs/mcp/#mcp-servers-for-google-cloud-genmedia)
4. [MCP Toolbox for Databases](https://google.github.io/adk-docs/mcp/databases/)
5. [Model Context Protocol Specification](https://modelcontextprotocol.io/)
