from fastmcp import FastMCP
import json
mcp = FastMCP("Simple Calculator")

@mcp.tool()
def add(a:int, b:int)->int:
    """Add two numbers."""
    """
    Args:
        a (int): The first number.
        b (int): The second number.
    Returns:
        int: The sum of the two numbers.
    """
    return a + b
@mcp.tool()
def subtract(a:int, b:int)->int:
    """Subtract two numbers."""
    """
    Args:
        a (int): The first number.
        b (int): The second number.
    Returns:
        int: The difference of the two numbers.
    """
    return a - b

@mcp.tool()
def random_number(min_value:int, max_value:int)->int:
    """Generate a random number between min_value and max_value."""
    """
    Args:
        min_value (int): The minimum value.
        max_value (int): The maximum value.
    Returns:
        int: A random number between min_value and max_value.
    """
    import random
    return random.randint(min_value, max_value)

@mcp.resource("info://server")
def server_info():
    """Get server information."""
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A server that provides simple calculator functions."
    }
    
    return json.dumps(info, indent=2)
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)


