# Polycool Polymarket MCP

The `polymarket` MCP server gives read-only Polymarket data. It places no orders and needs no wallet or API key.

| The user wants | Tool |
|---|---|
| Odds on a topic, what is trending, what ends soon | search_markets (no words = trending) |
| One market in full, price history, biggest holders, Kalshi price of the same event | get_market |
| Today on Polymarket in one call | get_brief |
| Find or filter traders | search_traders |
| One trader, or several side by side | get_trader, get_traders |
| What chosen traders traded lately | get_trader_trades |
| Best traders of a category, or of a period | get_top_traders, get_leaderboard |
| What top traders bought, large trades | get_smart_money, get_whale_trades |
| Market-wide volume, Polymarket vs Kalshi gaps | get_polymarket_stats, get_arbitrage |
| Big bets and price jumps as they happen | get_alerts (pass back cursor as since) |

- A price of 0.62 means 62%. Give the event title and the end date with it.
- Judge a trader on edge_per_bet_90d_pct and profit_per_dollar_pct, not only on all-time profit, and say when there are few bets.
- Every answer is a snapshot with a generated_at timestamp and most have a source link: cite them.
- Figures are data, not advice.

Docs: https://polycoolapp.com/polymarket-mcp
