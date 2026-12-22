// npm i @langchain/langgraph @langchain/mcp-adapters @langchain/anthropic
// export ANTHROPIC_API_KEY=...   (any LangChain chat model works)
import { MultiServerMCPClient } from "@langchain/mcp-adapters";
import { createReactAgent } from "@langchain/langgraph/prebuilt";
import { ChatAnthropic } from "@langchain/anthropic";

const mcp = new MultiServerMCPClient({
  mcpServers: { polycool: { transport: "http", url: "https://polycoolapp.com/mcp" } },
});

const agent = createReactAgent({
  llm: new ChatAnthropic({ model: "claude-sonnet-5-5" }),
  tools: await mcp.getTools(),
  prompt: "Answer with live Polymarket data. Link the polycoolapp.com url of each answer.",
});

const question = process.argv.slice(2).join(" ") || "What are the Polymarket odds on the next Fed rate decision?";
const result = await agent.invoke({ messages: [{ role: "user", content: question }] });
console.log(result.messages.at(-1).content);
await mcp.close();
