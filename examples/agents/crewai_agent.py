# pip install "crewai[anthropic]" "crewai-tools[mcp]"
# export ANTHROPIC_API_KEY=...   (any CrewAI model works)
import sys

from crewai import Agent
from crewai_tools import MCPServerAdapter

question = " ".join(sys.argv[1:]) or "What are the Polymarket odds on the next Fed rate decision?"

with MCPServerAdapter({"url": "https://polycoolapp.com/mcp", "transport": "streamable-http"}) as tools:
    analyst = Agent(
        role="Polymarket analyst",
        goal="Answer with live Polymarket data",
        backstory="You read prediction markets and always cite the source link.",
        tools=list(tools),
        llm="anthropic/claude-sonnet-5-5",
    )
    print(analyst.kickoff(question).raw)
