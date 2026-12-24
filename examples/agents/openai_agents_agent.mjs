// OpenAI Agents SDK (TypeScript / JavaScript) on the Polycool Polymarket MCP server (free, no API key for Polycool).
//
//   npm i @openai/agents zod
//   export OPENAI_API_KEY=...
//   node openai_agents_agent.mjs "who are the best soccer traders on Polymarket?"
import { Agent, MCPServerStreamableHttp, run } from "@openai/agents";

const question = process.argv.slice(2).join(" ") || "What are the odds that the Fed cuts rates in January?";

const polymarket = new MCPServerStreamableHttp({ url: "https://polycoolapp.com/mcp", name: "polymarket" });
await polymarket.connect();
try {
  const agent = new Agent({
    name: "Polymarket analyst",
    model: "gpt-4.1-mini",
    instructions: "Answer with live Polymarket data from the tools. Cite the polycoolapp.com url each answer gives.",
    mcpServers: [polymarket], // 14 read-only tools: markets, traders, whales, alerts...
  });
  const result = await run(agent, question);
  console.log(result.finalOutput);
} finally {
  await polymarket.close();
}
