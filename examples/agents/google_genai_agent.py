"""Gemini (Google Gen AI SDK) on the Polycool Polymarket MCP server (free, no API key for Polycool).
The SDK takes the MCP session as a tool and runs the tool calls itself.

pip install -U google-genai mcp
export GEMINI_API_KEY=...
python google_genai_agent.py "What are Polymarket whales buying today?"
"""
import asyncio
import sys

from google import genai
from google.genai import types
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

QUESTION = sys.argv[1] if len(sys.argv) > 1 else "What are the odds that the Fed cuts rates in January?"


async def main() -> None:
    client = genai.Client()
    async with streamable_http_client("https://polycoolapp.com/mcp") as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            chat = client.aio.chats.create(
                model="gemini-2.5-flash",
                config=types.GenerateContentConfig(
                    system_instruction="Answer with live Polymarket data from the tools. Cite the polycoolapp.com url each answer gives.",
                    tools=[session],  # 14 read-only tools: markets, traders, whales, alerts...
                ),
            )
            response = await chat.send_message(QUESTION)
            print(response.text)


asyncio.run(main())
