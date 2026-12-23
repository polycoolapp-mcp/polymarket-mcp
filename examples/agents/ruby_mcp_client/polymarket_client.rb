# Ruby client for the Polycool Polymarket MCP server (free, no API key), on the official MCP Ruby SDK.
#
#   gem install mcp faraday
#   ruby polymarket_client.rb "fed rate cut"
require "json"
require "mcp"

query = ARGV[0] || "fed rate cut"

transport = MCP::Client::HTTP.new(url: "https://polycoolapp.com/mcp")
client = MCP::Client.new(transport: transport)
client.connect(client_info: { name: "polymarket-ruby-example", version: "1.0.0" })

tools = client.tools
puts "#{tools.size} tools: #{tools.map(&:name).join(', ')}"

search = tools.find { |t| t.name == "search_markets" }
result = client.call_tool(tool: search, arguments: { q: query, limit: 3 })
data = result.dig("result", "structuredContent") || JSON.parse(result.dig("result", "content", 0, "text"))
data["events"].each do |event|
  market = event["markets"].first
  odds = market["outcomes"].map { |o| "#{o['name']} #{o['probability_pct']}%" }.join(" / ")
  puts "- #{event['title']} | #{market['question']}: #{odds}"
end
