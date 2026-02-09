"""
Model Context Protocol Pattern Example - Chapter 10 (ADK MCP Client)
Demonstrates ADK agents as MCP clients connecting to various MCP servers
"""

import os
from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool.mcp_toolset import (
    MCPToolset, 
    StdioServerParameters,
    HttpServerParameters
)

# ============================================================================
# Example 1: Filesystem MCP Server Integration
# ============================================================================

print("="*60)
print("Example 1: Filesystem MCP Server Integration")
print("="*60)

# Create a reliable absolute path to a folder for file operations
TARGET_FOLDER_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), 
    "mcp_managed_files"
)

# Ensure the target directory exists
os.makedirs(TARGET_FOLDER_PATH, exist_ok=True)

# Define agent with filesystem MCP server
filesystem_agent = LlmAgent(
    model='gemini-2.0-flash',
    name='filesystem_assistant_agent',
    instruction=(
        'Help the user manage their files. You can list files, read files, and write files. '
        f'You are operating in the following directory: {TARGET_FOLDER_PATH}'
    ),
    tools=[
        MCPToolset(
            connection_params=StdioServerParameters(
                command='npx',
                args=[
                    "-y",  # Auto-confirm install
                    "@modelcontextprotocol/server-filesystem",
                    TARGET_FOLDER_PATH,  # Must be absolute path
                ],
            ),
            # Optional: Filter which tools from the MCP server are exposed
            # tool_filter=['list_directory', 'read_file', 'write_file']
        )
    ],
)

print(f"\nFilesystem Agent Created")
print(f"Operating Directory: {TARGET_FOLDER_PATH}")
print("Available Operations: list, read, write files")
print("\nExample Prompts:")
print("- 'Show me the contents of this folder.'")
print("- 'Read the sample.txt file.'")
print("- 'Create a new file called notes.txt with some content.'")

# ============================================================================
# Example 2: FastMCP Server Integration
# ============================================================================

print("\n" + "="*60)
print("Example 2: FastMCP Server Integration")
print("="*60)

# Define the FastMCP server's address
# Make sure your fastmcp_server.py is running on this port
FASTMCP_SERVER_URL = "http://localhost:8000"

# Define agent with FastMCP server
fastmcp_greeter_agent = LlmAgent(
    model='gemini-2.0-flash',
    name='fastmcp_greeter_agent',
    instruction='You are a friendly assistant that can greet people by their name. Use the "greet" tool.',
    tools=[
        MCPToolset(
            connection_params=HttpServerParameters(
                url=FASTMCP_SERVER_URL,
            ),
            # Filter to only expose the greet tool
            tool_filter=['greet']
        )
    ],
)

print(f"\nFastMCP Greeter Agent Created")
print(f"Server URL: {FASTMCP_SERVER_URL}")
print("Available Tools: greet")
print("\nExample Prompts:")
print("- 'Greet John Doe.'")
print("- 'Say hello to Alice.'")

# ============================================================================
# Example 3: Python MCP Server Integration
# ============================================================================

print("\n" + "="*60)
print("Example 3: Python MCP Server Integration")
print("="*60)

# Example configuration for Python-based MCP server
# This would connect to a custom Python MCP server
python_mcp_agent = LlmAgent(
    model='gemini-2.0-flash',
    name='python_mcp_agent',
    instruction='You are an assistant that can interact with custom Python tools.',
    tools=[
        MCPToolset(
            connection_params=StdioServerParameters(
                command="python3",
                args=["./agent/mcp_server.py"],
                env={
                    "SERVICE_ACCOUNT_PATH": "/path/to/service_account.json",
                    "DRIVE_FOLDER_ID": "your_folder_id"
                }
            )
        )
    ],
)

print("\nPython MCP Agent Created")
print("Connection: Python3-based MCP server")
print("Note: Requires custom mcp_server.py implementation")

# ============================================================================
# Example 4: UVX MCP Server Integration (Google Sheets)
# ============================================================================

print("\n" + "="*60)
print("Example 4: UVX MCP Server Integration (Google Sheets)")
print("="*60)

# Example configuration for UVX-based MCP server
# This would connect to Google Sheets via MCP
sheets_mcp_agent = LlmAgent(
    model='gemini-2.0-flash',
    name='sheets_mcp_agent',
    instruction='You are an assistant that can interact with Google Sheets.',
    tools=[
        MCPToolset(
            connection_params=StdioServerParameters(
                command="uvx",
                args=["mcp-google-sheets@latest"],
                env={
                    "SERVICE_ACCOUNT_PATH": "/path/to/service_account.json",
                    "DRIVE_FOLDER_ID": "your_folder_id"
                }
            )
        )
    ],
)

print("\nGoogle Sheets MCP Agent Created")
print("Connection: UVX-based Google Sheets MCP server")
print("Note: Requires service account and folder ID configuration")

# ============================================================================
# Example 5: Multi-Tool MCP Agent
# ============================================================================

print("\n" + "="*60)
print("Example 5: Multi-Tool MCP Agent")
print("="*60)

# Agent with multiple MCP servers
multi_tool_agent = LlmAgent(
    model='gemini-2.0-flash',
    name='multi_tool_agent',
    instruction='You are a versatile assistant with access to multiple tools including greetings, calculations, and user information.',
    tools=[
        MCPToolset(
            connection_params=HttpServerParameters(
                url="http://localhost:8000",
            ),
            tool_filter=['greet', 'calculate', 'get_user_info']
        )
    ],
)

print("\nMulti-Tool Agent Created")
print("Available Tools:")
print("- greet: Generate personalized greetings")
print("- calculate: Perform arithmetic operations")
print("- get_user_info: Retrieve user information")
print("\nExample Prompts:")
print("- 'Greet Alice and then calculate 15 + 27.'")
print("- 'Get information for user 2 and greet them.'")

# ============================================================================
# Summary
# ============================================================================

print("\n" + "="*60)
print("MCP Client Examples Summary")
print("="*60)
print("\nCreated Agents:")
print("1. filesystem_assistant_agent - File operations")
print("2. fastmcp_greeter_agent - Greeting tool")
print("3. python_mcp_agent - Custom Python tools")
print("4. sheets_mcp_agent - Google Sheets integration")
print("5. multi_tool_agent - Multiple tools from FastMCP")
print("\nConnection Methods Demonstrated:")
print("- NPX: Node.js package execution")
print("- HTTP: Remote server connection")
print("- Python3: Custom Python server")
print("- UVX: Isolated Python environment")
print("\nTo use these agents:")
print("1. Ensure MCP servers are running")
print("2. Run 'adk web' in the parent directory")
print("3. Select agent from the menu")
print("4. Test with example prompts")
print("="*60)
