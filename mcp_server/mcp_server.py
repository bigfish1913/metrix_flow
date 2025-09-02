# Use server from examples/servers/streamable-http-stateless/

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

from langgraph.prebuilt import create_react_agent
from langchain_mcp_adapters.tools import load_mcp_tools

async def create_agent(session, model_name="deepseek:deepseek-chat"):
    """创建一个指定模型的agent"""
    tools = await load_mcp_tools(session)
    agent = create_react_agent(model_name, tools)
    return agent

async def invoke_agent(agent, message):
    """调用agent处理消息"""
    return await agent.ainvoke({"messages": [{"role": "user", "content": message}]})

async def main():
    async with streamablehttp_client("http://localhost:3000/mcp/") as (read, write, _):
        async with ClientSession(read, write) as session:
            # Initialize the connection
            await session.initialize()

            # Get tools
            agent = await create_agent(session, "deepseek:deepseek-chat")
            math_response = await invoke_agent(agent, "what's (3 + 5) x 12?")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())