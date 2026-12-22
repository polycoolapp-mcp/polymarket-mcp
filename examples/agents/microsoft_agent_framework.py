# pip install agent-framework-core agent-framework-openai mcp tenacity
# export OPENAI_API_KEY=...   (any OpenAI-compatible endpoint works through OPENAI_BASE_URL)
import asyncio
import sys

from agent_framework import Agent, MCPStreamableHTTPTool
from agent_framework.openai import OpenAIChatCompletionClient


async def main(question: str) -> None:
    async with MCPStreamableHTTPTool(
        name="polycool", url="https://polycoolapp.com/mcp", load_prompts=False
    ) as polycool:
        agent = Agent(
            client=OpenAIChatCompletionClient(model="gpt-5.2"),
            name="polymarket-analyst",
            instructions="Answer with live Polymarket data. Link the polycoolapp.com url of each answer.",
            tools=polycool,
        )
        result = await agent.run(question)
        print(result.text)


asyncio.run(main(" ".join(sys.argv[1:]) or "What are the Polymarket odds on the next Fed rate decision?"))
