// Polymarket data in Go with the official MCP SDK.
// go mod tidy && go run . "fed rate"
// No key needed: the server is public and read-only.
package main

import (
	"context"
	"fmt"
	"log"
	"os"
	"strings"

	"github.com/modelcontextprotocol/go-sdk/mcp"
)

func main() {
	ctx := context.Background()
	client := mcp.NewClient(&mcp.Implementation{Name: "polycool-example", Version: "1.0.0"}, nil)
	session, err := client.Connect(ctx, &mcp.StreamableClientTransport{Endpoint: "https://polycoolapp.com/mcp"}, nil)
	if err != nil {
		log.Fatal(err)
	}
	defer session.Close()

	tools, err := session.ListTools(ctx, nil)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Printf("%d tools\n", len(tools.Tools))

	query := strings.Join(os.Args[1:], " ")
	if query == "" {
		query = "fed rate"
	}
	res, err := session.CallTool(ctx, &mcp.CallToolParams{
		Name:      "search_markets",
		Arguments: map[string]any{"q": query, "limit": 3},
	})
	if err != nil {
		log.Fatal(err)
	}
	for _, c := range res.Content {
		if t, ok := c.(*mcp.TextContent); ok {
			fmt.Println(t.Text)
		}
	}
}
