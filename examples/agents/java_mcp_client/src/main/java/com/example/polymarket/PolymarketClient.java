package com.example.polymarket;

import io.modelcontextprotocol.client.McpClient;
import io.modelcontextprotocol.client.transport.HttpClientStreamableHttpTransport;
import io.modelcontextprotocol.spec.McpSchema;
import java.util.Map;

public class PolymarketClient {

    public static void main(String[] args) {
        var transport = HttpClientStreamableHttpTransport.builder("https://polycoolapp.com").endpoint("/mcp").build();
        try (var client = McpClient.sync(transport).build()) {
            client.initialize();
            System.out.println(client.listTools().tools().size() + " tools");

            String query = args.length > 0 ? String.join(" ", args) : "fed rate";
            var result = client.callTool(new McpSchema.CallToolRequest("search_markets", Map.of("q", query, "limit", 3)));
            for (var part : result.content()) {
                if (part instanceof McpSchema.TextContent text) {
                    System.out.println(text.text());
                }
            }
        }
    }
}
