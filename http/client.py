import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


async def main():
    # Instead of launching a subprocess, we just connect to a URL —
    # this server could be running anywhere on the network.
    async with streamable_http_client("http://127.0.0.1:8000/mcp") as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("Available tools:", [t.name for t in tools.tools])

            result = await session.call_tool("add", arguments={"a": 100, "b": 23})
            print("Calling add(100, 23) ->", result.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())