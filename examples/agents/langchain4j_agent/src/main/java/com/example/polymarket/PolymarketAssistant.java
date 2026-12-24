package com.example.polymarket;

import dev.langchain4j.mcp.McpToolProvider;
import dev.langchain4j.mcp.client.DefaultMcpClient;
import dev.langchain4j.mcp.client.McpClient;
import dev.langchain4j.mcp.client.transport.http.StreamableHttpMcpTransport;
import dev.langchain4j.model.openai.OpenAiChatModel;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.service.SystemMessage;

/**
 * LangChain4j assistant on the Polycool Polymarket MCP server (free, no API key for Polycool).
 *
 *   export OPENAI_API_KEY=...   # or swap OpenAiChatModel for any LangChain4j chat model
 *   mvn -q compile exec:java -Dexec.args="who are the best NBA traders on Polymarket?"
 */
public class PolymarketAssistant {

    interface Assistant {
        @SystemMessage("Answer with live Polymarket data from the tools. Cite the polycoolapp.com url each answer gives.")
        String chat(String question);
    }

    public static void main(String[] args) throws Exception {
        String question = args.length > 0 ? String.join(" ", args) : "What are the odds that the Fed cuts rates in January?";

        McpClient polymarket = new DefaultMcpClient.Builder()
                .key("polymarket")
                .transport(new StreamableHttpMcpTransport.Builder().url("https://polycoolapp.com/mcp").build())
                .build();

        OpenAiChatModel model = OpenAiChatModel.builder()
                .apiKey(System.getenv("OPENAI_API_KEY"))
                .modelName("gpt-4.1-mini")
                .build();

        Assistant assistant = AiServices.builder(Assistant.class)
                .chatModel(model)
                .toolProvider(McpToolProvider.builder().mcpClients(polymarket).build()) // 14 read-only tools
                .build();

        System.out.println(assistant.chat(question));
        polymarket.close();
    }
}
