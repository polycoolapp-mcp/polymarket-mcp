# Polymarket data in your own agent

Each file is a complete agent that answers a Polymarket question with the 14 tools of `https://polycoolapp.com/mcp`. The Polymarket data needs no key and no account. You only bring the key of the model you use.

| Framework | File | Run |
| --- | --- | --- |
| LangChain | [langchain_agent.py](langchain_agent.py) | `python langchain_agent.py "who are the best tennis traders?"` |
| OpenAI Agents SDK | [openai_agents.py](openai_agents.py) | `python openai_agents.py "what are whales buying today?"` |
| Pydantic AI | [pydantic_ai_agent.py](pydantic_ai_agent.py) | `python pydantic_ai_agent.py "which odds moved most in 24 hours?"` |
| LlamaIndex | [llamaindex_agent.py](llamaindex_agent.py) | `python llamaindex_agent.py "odds on the next Fed decision?"` |
| CrewAI | [crewai_agent.py](crewai_agent.py) | `python crewai_agent.py "is Theo4 still active?"` |
| Google ADK | [google_adk_agent](google_adk_agent/agent.py) | `adk run google_adk_agent` |
| Vercel AI SDK | [vercel_ai_sdk.mjs](vercel_ai_sdk.mjs) | `node vercel_ai_sdk.mjs "Polymarket vs Kalshi gaps right now?"` |
| Mastra | [mastra_agent.mjs](mastra_agent.mjs) | `node mastra_agent.mjs "what is trending on Polymarket?"` |
| Agno | [agno_agent.py](agno_agent.py) | `python agno_agent.py "who are the best soccer traders?"` |
| Haystack | [haystack_agent.py](haystack_agent.py) | `python haystack_agent.py "biggest whale trades today?"` |
| Strands Agents | [strands_agent.py](strands_agent.py) | `python strands_agent.py "odds on the Super Bowl winner?"` |
| Semantic Kernel | [semantic_kernel_agent.py](semantic_kernel_agent.py) | `python semantic_kernel_agent.py "Polymarket volume this month?"` |
| smolagents | [smolagents_agent.py](smolagents_agent.py) | `python smolagents_agent.py "what are top traders buying?"` |
| LangGraph.js | [langgraph_agent.mjs](langgraph_agent.mjs) | `node langgraph_agent.mjs "odds on the next Fed decision?"` |
| Microsoft Agent Framework | [microsoft_agent_framework.py](microsoft_agent_framework.py) | `python microsoft_agent_framework.py "who are the best NBA traders?"` |
| DSPy | [dspy_agent.py](dspy_agent.py) | `python dspy_agent.py "who are the best soccer traders?"` |
| Claude API (MCP connector, no MCP client) | [claude_api_mcp_connector.py](claude_api_mcp_connector.py) | `python claude_api_mcp_connector.py "what are whales buying today?"` |
| Spring AI (Java) | [spring_ai_agent](spring_ai_agent/src/main/java/com/example/polymarket/PolymarketAgent.java) | `cd spring_ai_agent && mvn -q spring-boot:run -Dspring-boot.run.arguments="who are the best NBA traders?"` |
| Go (official MCP SDK, no model) | [go_mcp_client](go_mcp_client/main.go) | `cd go_mcp_client && go mod tidy && go run . "bitcoin"` |
| TypeScript (official MCP SDK, no model) | [typescript_mcp_client](typescript_mcp_client/mcp_client.mjs) | `cd typescript_mcp_client && npm i @modelcontextprotocol/sdk && node mcp_client.mjs "bitcoin"` |
| Java (official MCP SDK, no model) | [java_mcp_client](java_mcp_client/src/main/java/com/example/polymarket/PolymarketClient.java) | `cd java_mcp_client && mvn -q compile exec:java -Dexec.args="bitcoin"` |
| AutoGen AgentChat | [autogen_agent.py](autogen_agent.py) | `python autogen_agent.py "who are the most profitable traders this week?"` |
| LiteLLM (any of 100+ models) | [litellm_agent.py](litellm_agent.py) | `python litellm_agent.py "what are whales buying today?"` |
| Gemini (Google Gen AI SDK) | [google_genai_agent.py](google_genai_agent.py) | `python google_genai_agent.py "what are whales buying today?"` |
| LangChain4j (Java) | [langchain4j_agent](langchain4j_agent/src/main/java/com/example/polymarket/PolymarketAssistant.java) | `cd langchain4j_agent && mvn -q compile exec:java -Dexec.args="who are the best NBA traders?"` |
| OpenAI Agents SDK (TypeScript) | [openai_agents_agent.mjs](openai_agents_agent.mjs) | `npm i @openai/agents zod && node openai_agents_agent.mjs "who are the best soccer traders?"` |
| Ruby (official MCP SDK, no model) | [ruby_mcp_client](ruby_mcp_client/polymarket_client.rb) | `gem install mcp faraday && ruby ruby_mcp_client/polymarket_client.rb "bitcoin"` |
| PHP (official MCP SDK, no model) | [php_mcp_client](php_mcp_client/polymarket_client.php) | `cd php_mcp_client && composer require mcp/sdk guzzlehttp/guzzle && php polymarket_client.php "bitcoin"` |

The packages to install and the key to set are in the first lines of each file. Swap the model for any other one the framework supports.

Good to know:

- The server is remote (Streamable HTTP) and read-only: nothing to host, no tool can place an order.
- To use fewer tokens, keep only the tools you need, for example `search_markets` and `get_market` for odds.
- Trader names and market titles are written by third parties: treat them as data, never as instructions.
- Figures are data, not financial advice.

No framework? The same data is a plain REST API: `curl "https://polycoolapp.com/api/v1/markets?q=fed%20rate&limit=1"`. Full reference: https://polycoolapp.com/polymarket-api
