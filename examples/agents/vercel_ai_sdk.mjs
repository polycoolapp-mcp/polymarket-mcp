// npm i ai @ai-sdk/mcp @ai-sdk/anthropic
// export ANTHROPIC_API_KEY=...   (any AI SDK provider works)
import { createMCPClient } from "@ai-sdk/mcp";
import { anthropic } from "@ai-sdk/anthropic";
import { generateText, isStepCount } from "ai";

const polycool = await createMCPClient({ transport: { type: "http", url: "https://polycoolapp.com/mcp" } });

try {
  const { text } = await generateText({
    model: anthropic("claude-sonnet-5-5"),
    tools: await polycool.tools(),
    stopWhen: isStepCount(8),
    prompt: process.argv.slice(2).join(" ") || "What are the Polymarket odds on the next Fed rate decision?",
  });
  console.log(text);
} finally {
  await polycool.close();
}
