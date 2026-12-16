# pip install langchain langchain-anthropic langchain-mcp-adapters
# export ANTHROPIC_API_KEY=...   (any LangChain chat model works)
import asyncio
import sys

from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient


async def main(question: str) -> None:
    client = MultiServerMCPClient(
        {"polycool": {"transport": "streamable_http", "url": "https://polycoolapp.com/mcp"}}
    )
    agent = create_agent("anthropic:claude-sonnet-5-5", tools=await client.get_tools())
    result = await agent.ainvoke({"messages": [{"role": "user", "content": question}]})
    print(result["messages"][-1].text)


asyncio.run(main(" ".join(sys.argv[1:]) or "What are the Polymarket odds on the next Fed rate decision?"))
