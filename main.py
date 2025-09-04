# server.py
from mcp.server.fastmcp import FastMCP

# Create the server instance
mcp = FastMCP("Greeting Server")

# Register a tool using the decorator
@mcp.tool()
def greet_user(name: str = "World") -> str:
    """
    Greets the specified user.

    Args:
        name: The name of the user to greet.
    Returns:
        A greeting message.
    """
    return f"Hello, {name}!"

if __name__ == "__main__":
    # Run the server over stdio transport
    mcp.run(transport="stdio")
