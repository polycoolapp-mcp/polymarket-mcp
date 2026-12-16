// npm i @mastra/core @mastra/mcp
// export ANTHROPIC_API_KEY=...   (any model Mastra supports works)
import { Agent } from "@mastra/core/agent";
import { MCPClient } from "@mastra/mcp";

const mcp = new MCPClient({ servers: { polycool: { url: new URL("https://polycoolapp.com/mcp") } } });

const agent = new Agent({
  id: "polymarket-analyst",
  name: "Polymarket analyst",
  instructions: "Answer with live Polymarket data. Link the polycoolapp.com url of each answer.",
  model: "anthropic/claude-sonnet-5-5",
  tools: await mcp.listTools(),
});

const answer = await agent.generate(
  process.argv.slice(2).join(" ") || "What are the Polymarket odds on the next Fed rate decision?",
);
console.log(answer.text);
await mcp.disconnect();
