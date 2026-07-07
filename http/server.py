from mcp.server.fastmcp import FastMCP

# 1. Create the server, give it a name
mcp = FastMCP("MyFirstServer", host="127.0.0.1", port=8000)

# 2. Expose a tool: just a normal Python function with a decorator.
#    FastMCP reads the type hints and docstring to build the schema
#    the LLM sees, automatically.
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers together.

    Args:
        a: first number
        b: second number
    """
    return a + b


@mcp.tool()
def list_files(directory: str) -> list[str]:
    """List all files in a given directory.

    Args:
        directory: path to the folder to list
    """
    import os
    return os.listdir(directory)


@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Return a personalized greeting."""
    return f"Hello, {name}! Welcome to MCP."


@mcp.prompt()
def code_review(code: str) -> str:
    """Generate a code review prompt for the given code."""
    return f"Please review this code for bugs, style, and performance:\n\n{code}"


@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide a by b.

    Args:
        a: numerator
        b: denominator (must not be zero)
    """
    if b == 0:
        raise ValueError("Cannot divide by zero — 'b' must be non-zero.")
    return a / b


if __name__ == "__main__":
    # Same server, same tools/resources/prompts.
    # Only the transport changes: it now listens on a real network port
    # instead of talking over stdin/stdout to a locally-launched subprocess.
    mcp.run(transport="streamable-http")