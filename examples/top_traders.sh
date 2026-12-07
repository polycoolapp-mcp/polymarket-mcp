#!/usr/bin/env bash
# Top 10 Polymarket politics traders through the REST API (no key).
curl -s "https://polycoolapp.com/api/v1/top-traders?category=politics" | jq '.'

# Same data through MCP (JSON-RPC over Streamable HTTP).
curl -s https://polycoolapp.com/mcp \
  -H 'content-type: application/json' -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_top_traders","arguments":{"category":"politics"}}}'
