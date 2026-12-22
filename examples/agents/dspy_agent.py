# pip install dspy mcp
# export OPENAI_API_KEY=...   (any model DSPy supports works, e.g. anthropic/claude-sonnet-5-5)
import asyncio
import sys

import dspy
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


class PolymarketQA(dspy.Signature):
    """Answer with live Polymarket data. Link the polycoolapp.com url of each answer."""

    question: str = dspy.InputField()
    answer: str = dspy.OutputField()


async def main(question: str) -> None:
    async with streamable_http_client("https://polycoolapp.com/mcp") as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = [dspy.Tool.from_mcp_tool(session, t) for t in (await session.list_tools()).tools]
            dspy.configure(lm=dspy.LM("openai/gpt-5.2"))
            agent = dspy.ReAct(PolymarketQA, tools=tools)
            result = await agent.acall(question=question)
            print(result.answer)


asyncio.run(main(" ".join(sys.argv[1:]) or "What are the Polymarket odds on the next Fed rate decision?"))
