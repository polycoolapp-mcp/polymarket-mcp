# pip install "pydantic-ai-slim[anthropic,mcp]"
# export ANTHROPIC_API_KEY=...   (any Pydantic AI model works)
import asyncio
import sys

from pydantic_ai import Agent
from pydantic_ai.mcp import MCPToolset

agent = Agent(
    "anthropic:claude-sonnet-5-5",
    instructions="Answer with live Polymarket data. Link the polycoolapp.com url of each answer.",
    toolsets=[MCPToolset("https://polycoolapp.com/mcp")],
)


async def main(question: str) -> None:
    async with agent:
        result = await agent.run(question)
    print(result.output)


asyncio.run(main(" ".join(sys.argv[1:]) or "What are the Polymarket odds on the next Fed rate decision?"))
