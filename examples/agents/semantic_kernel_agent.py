# pip install "semantic-kernel[mcp]"
# export OPENAI_API_KEY=...   (any Semantic Kernel chat service works)
import asyncio
import sys

from semantic_kernel.agents import ChatCompletionAgent
from semantic_kernel.connectors.ai.open_ai import OpenAIChatCompletion
from semantic_kernel.connectors.mcp import MCPStreamableHttpPlugin


async def main(question: str) -> None:
    async with MCPStreamableHttpPlugin(name="polycool", url="https://polycoolapp.com/mcp") as polycool:
        agent = ChatCompletionAgent(
            service=OpenAIChatCompletion(ai_model_id="gpt-5.5"),
            name="PolymarketAnalyst",
            instructions="Answer with live Polymarket data. Link the polycoolapp.com url of each answer.",
            plugins=[polycool],
        )
        print(await agent.get_response(messages=question))


asyncio.run(main(" ".join(sys.argv[1:]) or "What are the Polymarket odds on the next Fed rate decision?"))
