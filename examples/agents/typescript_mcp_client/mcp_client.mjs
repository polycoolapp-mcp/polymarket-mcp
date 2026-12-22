// Polymarket data in Node with the official MCP TypeScript SDK. No key, no model.
// npm i @modelcontextprotocol/sdk && node mcp_client.mjs "bitcoin"
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

const client = new Client({ name: "polycool-example", version: "1.0.0" });
await client.connect(new StreamableHTTPClientTransport(new URL("https://polycoolapp.com/mcp")));

const { tools } = await client.listTools();
console.log(`${tools.length} tools`);

const result = await client.callTool({
  name: "search_markets",
  arguments: { q: process.argv.slice(2).join(" ") || "fed rate", limit: 3 },
});
for (const part of result.content) if (part.type === "text") console.log(part.text);
await client.close();
