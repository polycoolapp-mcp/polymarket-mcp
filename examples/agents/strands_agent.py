# pip install "strands-agents[anthropic]" "mcp<1.30"
# export ANTHROPIC_API_KEY=...   (any Strands model works)
import sys

from mcp.client.streamable_http import streamablehttp_client
from strands import Agent
from strands.models.anthropic import AnthropicModel
from strands.tools.mcp import MCPClient

question = " ".join(sys.argv[1:]) or "What are the Polymarket odds on the next Fed rate decision?"

polycool = MCPClient(lambda: streamablehttp_client("https://polycoolapp.com/mcp"))
with polycool:
    agent = Agent(
        model=AnthropicModel(model_id="claude-sonnet-5-5", max_tokens=4000),
        tools=polycool.list_tools_sync(),
        callback_handler=None,
    )
    print(agent(question))
