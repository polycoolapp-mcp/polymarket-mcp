# pip install agno anthropic "fastmcp>=4,<5"
# export ANTHROPIC_API_KEY=...   (any Agno model works)
import asyncio
import sys

from agno.agent import Agent
from agno.models.anthropic import Claude
from agno.tools.mcp import MCPTools


async def main(question: str) -> None:
    async with MCPTools(transport="streamable-http", url="https://polycoolapp.com/mcp") as polycool:
        agent = Agent(
            model=Claude(id="claude-sonnet-5-5"),
            tools=[polycool],
            instructions="Answer with live Polymarket data. Link the polycoolapp.com url of each answer.",
        )
        print((await agent.arun(question)).content)


asyncio.run(main(" ".join(sys.argv[1:]) or "What are the Polymarket odds on the next Fed rate decision?"))
