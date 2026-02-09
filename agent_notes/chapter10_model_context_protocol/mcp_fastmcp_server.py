"""
Model Context Protocol Pattern Example - Chapter 10 (FastMCP Server)
Demonstrates creating an MCP server using FastMCP
"""

# This script demonstrates how to create a simple MCP server using FastMCP.
# It exposes a single tool that generates a greeting.

# 1. Make sure you have FastMCP installed:
# pip install fastmcp

from fastmcp import FastMCP

# Initialize the FastMCP server
mcp_server = FastMCP()

# ============================================================================
# Example 1: Simple Greeting Tool
# ============================================================================

# Define a simple tool function
# The @mcp_server.tool decorator registers this Python function as an MCP tool
# The docstring becomes the tool's description for the LLM
@mcp_server.tool
def greet(name: str) -> str:
    """
    Generates a personalized greeting.
    
    Args:
        name: The name of the person to greet.
    
    Returns:
        A greeting string.
    """
    return f"Hello, {name}! Nice to meet you."

# ============================================================================
# Example 2: Calculator Tool
# ============================================================================

@mcp_server.tool
def calculate(operation: str, a: float, b: float) -> float:
    """
    Performs basic arithmetic operations.
    
    Args:
        operation: The operation to perform (add, subtract, multiply, divide).
        a: The first number.
        b: The second number.
    
    Returns:
        The result of the calculation.
    """
    operations = {
        "add": lambda x, y: x + y,
        "subtract": lambda x, y: x - y,
        "multiply": lambda x, y: x * y,
        "divide": lambda x, y: x / y if y != 0 else "Error: Division by zero"
    }
    
    if operation not in operations:
        return f"Error: Unknown operation '{operation}'"
    
    return operations[operation](a, b)

# ============================================================================
# Example 3: Data Retrieval Tool
# ============================================================================

@mcp_server.tool
def get_user_info(user_id: int) -> dict:
    """
    Retrieves user information from a simulated database.
    
    Args:
        user_id: The ID of the user to retrieve.
    
    Returns:
        A dictionary containing user information.
    """
    # Simulated database
    users = {
        1: {"name": "Alice", "email": "alice@example.com", "role": "admin"},
        2: {"name": "Bob", "email": "bob@example.com", "role": "user"},
        3: {"name": "Charlie", "email": "charlie@example.com", "role": "user"}
    }
    
    if user_id in users:
        return users[user_id]
    else:
        return {"error": f"User {user_id} not found"}

# ============================================================================
# Example 4: Resource Definition
# ============================================================================

@mcp_server.resource("company://info")
def get_company_info() -> str:
    """
    Returns company information as a resource.
    
    Returns:
        Company information string.
    """
    return """
    Company: Tech Innovations Inc.
    Founded: 2020
    Employees: 150
    Mission: Building the future with AI
    """

# ============================================================================
# Example 5: Prompt Template
# ============================================================================

@mcp_server.prompt
def customer_support_prompt(issue_type: str) -> str:
    """
    Generates a customer support prompt template.
    
    Args:
        issue_type: The type of customer issue (billing, technical, general).
    
    Returns:
        A formatted prompt for the LLM.
    """
    templates = {
        "billing": "You are a billing support specialist. Help the customer with their billing inquiry in a professional and empathetic manner.",
        "technical": "You are a technical support expert. Diagnose and resolve the customer's technical issue step-by-step.",
        "general": "You are a friendly customer support representative. Address the customer's inquiry with patience and clarity."
    }
    
    return templates.get(issue_type, templates["general"])

# ============================================================================
# Server Execution
# ============================================================================

if __name__ == "__main__":
    print("="*60)
    print("FastMCP Server - Starting")
    print("="*60)
    print("\nAvailable Tools:")
    print("1. greet(name: str) -> str")
    print("   - Generates a personalized greeting")
    print("\n2. calculate(operation: str, a: float, b: float) -> float")
    print("   - Performs arithmetic operations")
    print("\n3. get_user_info(user_id: int) -> dict")
    print("   - Retrieves user information")
    print("\nAvailable Resources:")
    print("- company://info: Company information")
    print("\nAvailable Prompts:")
    print("- customer_support_prompt(issue_type: str)")
    print("\n" + "="*60)
    print("Server running on http://127.0.0.1:8000")
    print("Press Ctrl+C to stop")
    print("="*60 + "\n")
    
    # Start the server
    # This makes all registered tools, resources, and prompts available
    # via HTTP on localhost:8000
    mcp_server.run(
        transport="http",
        host="127.0.0.1",
        port=8000
    )
