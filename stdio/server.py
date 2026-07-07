from mcp.server.fastmcp import FastMCP

mcp = FastMCP("FirstServer")

@mcp.tool()
def add(a: int, b: int) -> int:
    """
    Add two numbers together.

    Args:
        a: first number
        b: second number
    """
    return a + b

@mcp.tool()
def list_dir(dir: str) -> list[str]:
    """
    List the contents of a directory.

    Args:
        dir: directory to list
    """
    import os
    return os.listdir(dir)

@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """
    Return personalized greeting
    
    Args:
        name: name of the person to greet
    """
    return f"Hello, {name}! Welcome to MCP..."

@mcp.prompt()
def code_review(code: str) -> str:
    """
    Generate code review prompt for given code
    Args:
        code: code to review
    """
    return f"Please review this code for bugs, style, and performance:\n\n{code}"

@mcp.tool()
def divide(a: int, b: int) -> float:
    """
    Divide two numbers.

    Args:
        a: numerator
        b: denominator (must not be zero)
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")

    return a / b



if __name__ == "__main__":
    mcp.run(transport="stdio")




