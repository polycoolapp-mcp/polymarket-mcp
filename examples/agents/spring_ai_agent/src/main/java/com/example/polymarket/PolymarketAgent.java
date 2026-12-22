package com.example.polymarket;

import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.boot.CommandLineRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;

@SpringBootApplication
public class PolymarketAgent {

    public static void main(String[] args) {
        SpringApplication.run(PolymarketAgent.class, args);
    }

    @Bean
    CommandLineRunner ask(ChatClient.Builder chat, ToolCallbackProvider polycoolTools) {
        return args -> {
            String question = args.length > 0 ? String.join(" ", args)
                    : "What are the Polymarket odds on the next Fed rate decision?";
            String answer = chat
                    .defaultSystem("Answer with live Polymarket data. Link the polycoolapp.com url of each answer.")
                    .defaultToolCallbacks(polycoolTools)
                    .build()
                    .prompt(question)
                    .call()
                    .content();
            System.out.println(answer);
        };
    }
}
