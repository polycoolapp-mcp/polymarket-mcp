# pip install llama-index-core llama-index-llms-anthropic llama-index-tools-mcp
# export ANTHROPIC_API_KEY=...   (any LlamaIndex model with tool calling works)
import asyncio
import sys

from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.anthropic import Anthropic
from llama_index.tools.mcp import BasicMCPClient, McpToolSpec


async def main(question: str) -> None:
    tools = await McpToolSpec(client=BasicMCPClient("https://polycoolapp.com/mcp")).to_tool_list_async()
    agent = FunctionAgent(tools=tools, llm=Anthropic(model="claude-sonnet-5-5"), streaming=False)
    print(await agent.run(question))


asyncio.run(main(" ".join(sys.argv[1:]) or "What are the Polymarket odds on the next Fed rate decision?"))
