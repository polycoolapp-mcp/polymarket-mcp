# pip install anthropic
# ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
# No MCP client to run: the Claude API connects to the Polycool server itself (MCP connector, beta).
import sys

import anthropic

client = anthropic.Anthropic()
question = " ".join(sys.argv[1:]) or "What are the Polymarket odds on the next Fed rate decision?"

response = client.beta.messages.create(
    model="claude-opus-5-6",
    max_tokens=16000,
    betas=["mcp-client-2025-11-20", "server-side-fallback-2026-07-01"],
    fallbacks="default",
    system="Answer with live Polymarket data. Link the polycoolapp.com url of each answer.",
    mcp_servers=[{"type": "url", "url": "https://polycoolapp.com/mcp", "name": "polycool"}],
    tools=[{"type": "mcp_toolset", "mcp_server_name": "polycool"}],
    messages=[{"role": "user", "content": question}],
)

if response.stop_reason == "refusal":
    print("Declined:", response.stop_details)
else:
    print("".join(block.text for block in response.content if block.type == "text"))
