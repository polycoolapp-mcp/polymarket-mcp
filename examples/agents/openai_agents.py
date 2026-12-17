# pip install openai-agents
# export OPENAI_API_KEY=...
import asyncio
import sys

from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp


async def main(question: str) -> None:
    async with MCPServerStreamableHttp(
        name="polycool", params={"url": "https://polycoolapp.com/mcp"}, cache_tools_list=True
    ) as polycool:
        agent = Agent(
            name="Polymarket analyst",
            instructions="Answer with live Polymarket data. Link the polycoolapp.com url of each answer.",
            mcp_servers=[polycool],
        )
        result = await Runner.run(agent, question)
        print(result.final_output)


asyncio.run(main(" ".join(sys.argv[1:]) or "What are the Polymarket odds on the next Fed rate decision?"))
