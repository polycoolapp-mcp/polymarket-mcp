# pip install haystack-ai mcp-haystack anthropic-haystack
# export ANTHROPIC_API_KEY=...   (any Haystack chat generator works)
import sys

from haystack.components.agents import Agent
from haystack.dataclasses import ChatMessage
from haystack_integrations.components.generators.anthropic import AnthropicChatGenerator
from haystack_integrations.tools.mcp import MCPToolset, StreamableHttpServerInfo

question = " ".join(sys.argv[1:]) or "What are the Polymarket odds on the next Fed rate decision?"

polycool = MCPToolset(server_info=StreamableHttpServerInfo(url="https://polycoolapp.com/mcp"))
agent = Agent(chat_generator=AnthropicChatGenerator(model="claude-sonnet-5-5"), tools=polycool)
result = agent.run(messages=[ChatMessage.from_user(question)])
print(result["messages"][-1].text)
polycool.close()
