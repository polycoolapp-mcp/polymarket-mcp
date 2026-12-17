# pip install "smolagents[mcp,litellm]" "mcp<1.30"
# export ANTHROPIC_API_KEY=...   (any smolagents model works)
import sys

import litellm
from smolagents import LiteLLMModel, MCPClient, ToolCallingAgent

litellm.drop_params = True  # Claude refuses forced tool use, let LiteLLM fall back to auto

question = " ".join(sys.argv[1:]) or "What are the Polymarket odds on the next Fed rate decision?"

with MCPClient({"url": "https://polycoolapp.com/mcp", "transport": "streamable-http"}, structured_output=False) as tools:
    agent = ToolCallingAgent(tools=tools, model=LiteLLMModel("anthropic/claude-sonnet-5-5"))
    print(agent.run(question))
