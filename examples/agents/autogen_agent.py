"""AutoGen AgentChat agent on the Polycool Polymarket MCP server (free, no API key).

pip install -U "autogen-agentchat" "autogen-ext[mcp,openai]" "mcp<2"   # autogen-ext 0.7.5 does not import with mcp 2.x
export OPENAI_API_KEY=...   # or any OpenAI-compatible model
python autogen_agent.py "Who are the most profitable Polymarket traders this week?"
"""
import asyncio
import sys

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_ext.tools.mcp import McpWorkbench, StreamableHttpServerParams

QUESTION = sys.argv[1] if len(sys.argv) > 1 else "What are the odds that the Fed cuts rates in January?"


async def main() -> None:
    server = StreamableHttpServerParams(url="https://polycoolapp.com/mcp")
    model = OpenAIChatCompletionClient(model="gpt-4.1-mini")
    async with McpWorkbench(server) as polymarket:  # 14 read-only tools: markets, traders, whales, alerts...
        agent = AssistantAgent(
            "polymarket_analyst",
            model_client=model,
            workbench=polymarket,
            reflect_on_tool_use=True,
            system_message="Answer with live Polymarket data from the tools. Cite the polycoolapp.com url each answer gives.",
        )
        await Console(agent.run_stream(task=QUESTION))
    await model.close()


asyncio.run(main())
