"""LiteLLM tool loop on the Polycool Polymarket MCP server (free, no API key).
Works with any of the 100+ models LiteLLM routes to (OpenAI, Anthropic, Gemini, Bedrock, Ollama...).

pip install -U "litellm[mcp]"
export OPENAI_API_KEY=...   # or the key of the provider you pick in MODEL
python litellm_agent.py "What are whales buying on Polymarket today?"
"""
import asyncio
import json
import sys

import litellm
from litellm.mcp_client import call_openai_tool, load_mcp_tools
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

MODEL = "gpt-4.1-mini"  # e.g. "anthropic/claude-opus-5-6", "gemini/gemini-2.5-flash", "ollama/qwen3"
QUESTION = sys.argv[1] if len(sys.argv) > 1 else "What are the odds that the Fed cuts rates in January?"


async def main() -> None:
    async with streamable_http_client("https://polycoolapp.com/mcp") as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session=session, format="openai")  # 14 read-only tools
            messages = [
                {"role": "system", "content": "Answer with live Polymarket data from the tools. Cite the polycoolapp.com url each answer gives."},
                {"role": "user", "content": QUESTION},
            ]
            for _ in range(6):
                reply = (await litellm.acompletion(model=MODEL, messages=messages, tools=tools)).choices[0].message
                messages.append(reply.model_dump(exclude_none=True))
                if not reply.tool_calls:
                    print(reply.content)
                    return
                for call in reply.tool_calls:
                    result = await call_openai_tool(session=session, openai_tool=call)
                    text = result.content[0].text if result.content else json.dumps(result.structuredContent)
                    messages.append({"role": "tool", "tool_call_id": call.id, "content": text})


asyncio.run(main())
