# pip install google-adk
# export GOOGLE_API_KEY=...
# then, from the parent folder: adk run google_adk_agent   (or: adk web)
from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool import McpToolset, StreamableHTTPConnectionParams

root_agent = LlmAgent(
    name="polymarket_analyst",
    model="gemini-flash-latest",
    instruction="Answer with live Polymarket data. Link the polycoolapp.com url of each answer.",
    tools=[McpToolset(connection_params=StreamableHTTPConnectionParams(url="https://polycoolapp.com/mcp"))],
)
