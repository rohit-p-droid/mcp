import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    # Tell the client how to launch the server (as a subprocess)
    server_params = StdioServerParameters(
        command="python",
        args=["server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Handshake: negotiate protocol version, exchange capabilities
            await session.initialize()

            # Ask the server what tools it has
            tools = await session.list_tools()
            # print("Available tools:")
            # for t in tools.tools:
            #     print(f"  - {t.name}: {t.description}")

            # Actually call the 'add' tool
            # result = await session.call_tool("add", arguments={"a": 7, "b": 35})
            # print("\nCalling add(7, 35) ->")
            # print(" ", result.content[0].text)

            # result2 = await session.call_tool("list_dir", arguments={"dir": "."})
            # print("\nCalling list_dir('.') ->")
            # print(" ", result2.content[0].text)

            # greet = await session.read_resource("greeting://Learner")
            # print(greet.contents[0].text)

            # res = await session.get_prompt("code_review", arguments={"code": "def f(x): return x+1"})
            # print(res.messages[0].content.text)

            divide_ok = await session.call_tool("divide", arguments={"a": 10, "b": 2})
            print(divide_ok.content[0].text, "| isError: :", divide_ok.isError)

            divide_fail = await session.call_tool("divide", arguments={"a": 10, "b": 0})
            print(divide_fail.content[0].text, "| isError: :", divide_fail.isError)


if __name__ == "__main__":
    asyncio.run(main())