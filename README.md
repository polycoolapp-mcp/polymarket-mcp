# Polycool Polymarket MCP and REST API

> Free Polymarket data for AI agents: market odds, top traders, smart money, whale trades, leaderboard and market stats. Read-only, free, no API key.

- MCP endpoint (Streamable HTTP): https://polycoolapp.com/mcp
- REST API: https://polycoolapp.com/api/v1 (OpenAPI: https://polycoolapp.com/api/v1/openapi.json)
- Docs: https://polycoolapp.com/polymarket-mcp

[![Add to Claude](https://img.shields.io/badge/Add_to-Claude-D97757?style=flat-square)](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Polycool&connectorUrl=https%3A%2F%2Fpolycoolapp.com%2Fmcp) [![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_Server-0098FF?style=flat-square)](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522polycool%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fpolycoolapp.com%252Fmcp%2522%257D) [![Add to Kiro](https://kiro.dev/images/add-to-kiro.svg)](https://kiro.dev/launch/mcp/add?name=polycool&config=%7B%22url%22%3A%22https%3A%2F%2Fpolycoolapp.com%2Fmcp%22%7D) [![Polycool Polymarket MCP connector on Glama](https://glama.ai/mcp/connectors/com.polycoolapp/polymarket/badges/score.svg)](https://glama.ai/mcp/connectors/com.polycoolapp/polymarket)

## Connect

Claude Code:

```
claude mcp add --transport http polycool https://polycoolapp.com/mcp
```

Cursor, Claude Desktop, Windsurf (mcp.json):

```json
{
  "mcpServers": {
    "polycool": { "url": "https://polycoolapp.com/mcp" }
  }
}
```

VS Code (.vscode/mcp.json):

```json
{
  "servers": {
    "polycool": { "type": "http", "url": "https://polycoolapp.com/mcp" }
  }
}
```

claude.ai: [this link](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Polycool&connectorUrl=https%3A%2F%2Fpolycoolapp.com%2Fmcp) opens Settings, Connectors with Polycool filled in, you confirm. Or add a custom connector with the URL https://polycoolapp.com/mcp (no authentication).

ChatGPT: add a custom connector with the URL https://polycoolapp.com/mcp (no authentication).

Codex: `codex mcp add polycool --url https://polycoolapp.com/mcp` · Gemini CLI: `gemini mcp add --transport http polycool https://polycoolapp.com/mcp`

## Claude skill and Claude Code plugin

The [`polymarket` skill](skills/polymarket/SKILL.md) teaches Claude which call answers which Polymarket question (odds, price history, top traders, smart money, whales) and how to present the figures. It uses the MCP tools when they are connected, and the REST API otherwise.

Claude Code, skill and MCP server in one plugin:

```
/plugin marketplace add polycoolapp-mcp/polymarket-mcp
/plugin install polycool-polymarket@polycool
```

Any agent that reads skills (Claude Code, Codex, Cursor, Gemini CLI...):

```
npx skills add polycoolapp-mcp/polymarket-mcp
```

claude.ai: download [polymarket-skill.zip](polymarket-skill.zip), then Settings > Capabilities > Skills > Upload skill. Add the connector above too, so the skill can reach the data.

## On Glama

The [Glama listing](https://glama.ai/mcp/connectors/com.polycoolapp/polymarket) shows every tool of the server and its quality score.

## Tools

### search_traders

look up polymarket traders by name or wallet address, or filter the tracked traders yourself (main category, minimum win rate, sort by profit, volume, win rate or last trade, still active). covers the tracked polymarket wallets with $250,000 or more all-time profit. use it first to get the slug that get_trader takes. for a ready-made top 10, use get_top_traders (one category) or get_leaderboard (one period: today, week, month).

REST: `GET /api/v1/traders`, example: https://polycoolapp.com/api/v1/traders?category=sports&sort=win_rate&limit=5

| Parameter | Type | Description |
| --- | --- | --- |
| q | string | part of a trader name, or a wallet address (0x...). leave empty to list. |
| category | string: politics, sports, esports, crypto, economics, finance, tech, culture, mentions, overall | keep traders whose main category is this one |
| sort | string: pnl, volume, win_rate, recent | pnl = all-time profit (default), volume, win_rate, recent = last trade first |
| min_win_rate | number | minimum true win rate in percent, e.g. 60 |
| active_days | integer | keep traders whose last trade is within this many days |
| limit | integer | rows to return, 1 to 50 (default 10) |

### get_trader

full profile of one polymarket trader or wallet, in depth: all-time profit (pnl), volume, true win rate, markets won and lost, best and worst market, rankings per category, open positions and the latest trades. takes a name, a slug or a wallet address. to compare several traders side by side, use get_traders.

REST: `GET /api/v1/traders/{trader}`, example: https://polycoolapp.com/api/v1/traders/theo4

| Parameter | Type | Description |
| --- | --- | --- |
| trader (required) | string | trader name, slug from search_traders, or wallet address (0x...) |
| recent | integer | how many recent trades to include, 0 to 10 (default 10) |

### get_traders

compare 2 to 10 polymarket traders side by side in one call: profit, true win rate, rankings, last trades. takes names, slugs or wallet addresses. for one trader in depth (open positions, best and worst market), use get_trader.

REST: `GET /api/v1/traders/batch`, example: https://polycoolapp.com/api/v1/traders/batch?traders=theo4,swisstony

| Parameter | Type | Description |
| --- | --- | --- |
| traders (required) | array | up to 10 names, slugs or wallet addresses |

### get_top_traders

ranking by category: the top 10 most profitable polymarket traders of one category or sport, all-time profit: overall, politics, sports, crypto, crypto-updown (5 and 15 minute markets), finance, economics, tech, culture, mentions, weather, esports (cs2, lol, dota2, valorant), tennis, soccer, basketball, nfl, nhl, ncaa, ufc, f1, plus rising (best last 30 days) and winrate (highest true win rate). answers who are the best polymarket traders or wallets to follow in a field. for the best traders of today, this week or this month across all markets, use get_leaderboard.

REST: `GET /api/v1/top-traders`, example: https://polycoolapp.com/api/v1/top-traders?category=politics

| Parameter | Type | Description |
| --- | --- | --- |
| category | string: overall, politics, sports, crypto, crypto-updown, finance, economics, tech, culture, mentions, weather, esports, cs2, lol, dota2, valorant, tennis, soccer, basketball, nfl, nhl, ncaa, ufc, f1, rising, winrate | ranking to read (default overall) |
| limit | integer | rows to return, 1 to 10 (default 10) |

### get_leaderboard

ranking by period: the polymarket leaderboard of the top 10 traders by profit today, this week, this month or all time, all markets together, plus the volume leader of the period and the number one trader of each category. refreshed hourly. for a ranking inside one category or sport, use get_top_traders.

REST: `GET /api/v1/leaderboard`, example: https://polycoolapp.com/api/v1/leaderboard?period=week

| Parameter | Type | Description |
| --- | --- | --- |
| period | string: day, week, month, all | day (default), week, month or all |
| limit | integer | rows to return, 1 to 10 (default 10) |

### get_smart_money

what polymarket smart money is buying and selling: the last 24 hours of trades by the most profitable tracked wallets. consensus = markets several top traders bought together, net_buys and net_sells = where the most money went in or out, most_active traders and their largest single trades. refreshed hourly.

REST: `GET /api/v1/smart-money`, example: https://polycoolapp.com/api/v1/smart-money

| Parameter | Type | Description |
| --- | --- | --- |
| view | string: summary, consensus, net_buys, net_sells, most_active, largest | summary (default) = totals plus the top rows of each list; or one full list |
| limit | integer | rows to return, 1 to 12 (default 5) |

### get_whale_trades

polymarket whale tracker: every trade of $10,000 or more in the last 24 hours. largest = the biggest bets, latest = the most recent whale trades, markets = where whales put the most money, wallets = the biggest whale wallets. refreshed every 30 minutes.

REST: `GET /api/v1/whale-trades`, example: https://polycoolapp.com/api/v1/whale-trades?view=latest

| Parameter | Type | Description |
| --- | --- | --- |
| view | string: largest, latest, markets, wallets | largest (default), latest, markets or wallets |
| limit | integer | rows to return, 1 to 20 (default 10) |

### get_polymarket_stats

polymarket market-wide statistics: trading volume (day, 7 days, 30 days, year to date, all time, record day), open interest and fees paid by traders, split international / us. answers how big polymarket is and how much volume it does. daily, from defillama.

REST: `GET /api/v1/stats`, example: https://polycoolapp.com/api/v1/stats

| Parameter | Type | Description |
| --- | --- | --- |
| monthly | integer | also return this many months of volume history, 0 to 24 (default 0) |

### get_arbitrage

polymarket vs kalshi arbitrage scanner: the same nba, nfl and nhl games priced on both, with the cost of buying both sides (polymarket taker fee included, kalshi fee not included) and the gap left. a positive gap is rare and small. refreshed every 3 minutes.

REST: `GET /api/v1/arbitrage`, example: https://polycoolapp.com/api/v1/arbitrage

| Parameter | Type | Description |
| --- | --- | --- |
| league | string: all, nba, nfl, nhl | all (default), nba, nfl or nhl |
| limit | integer | rows to return, 1 to 30 (default 10) |

### search_markets

find polymarket markets by topic and read their current odds: give words like "fed rate", "bitcoin 150k", "super bowl" or "election" and get the matching events, each with its markets, the price of every outcome (price 0.62 = 62% implied probability), 24-hour change, volume, liquidity and end date. most traded events first; open markets by default, status closed for resolved ones. read live from polymarket's public search, cached 60 seconds.

REST: `GET /api/v1/markets`, example: https://polycoolapp.com/api/v1/markets?q=fed%20rate

| Parameter | Type | Description |
| --- | --- | --- |
| q (required) | string | topic words, 3 to 100 characters, e.g. fed rate, bitcoin, super bowl, trump |
| status | string: active, closed | active = open markets (default), closed = resolved or ended |
| limit | integer | rows to return, 1 to 10 (default 5) |
| markets_per_event | integer | markets shown per event, most likely first, 1 to 20 (default 5) |

### get_brief

polymarket today in one call: volume and open interest, the number one trader of the day, week, month and all time, what smart money agrees on and the biggest whale trades. use it for a market recap or when the question is broad.

REST: `GET /api/v1/brief`, example: https://polycoolapp.com/api/v1/brief

## Limits and terms

Fair use: 120 requests per minute per caller. A 429 answer carries retry-after. Data is public Polymarket data, provided as is, not financial advice. Reuse with attribution: Polymarket data by Polycool, with a link to https://polycoolapp.com.

## FAQ

**Is the Polycool Polymarket MCP server free?** Yes. It is free, needs no API key and no account. A fair-use rate limit applies per caller.

**Can it place trades or access a wallet?** No. The server and the API are read-only. They serve public Polymarket data and never place orders, move funds or ask for a key or a wallet.

**Where does the data come from?** From Polymarket's public APIs (Data API v2, Gamma, CLOB), DefiLlama for market-wide volume, and Kalshi's public API for the price gap scanner. Polycool computes the rankings and the true win rate from that public data.

**How fresh is the data?** Answers are snapshots with a generated_at timestamp. Rankings and trader profiles refresh daily, smart money and the leaderboard hourly, whale trades every 30 minutes, the Polymarket vs Kalshi scanner every 3 minutes.

**Which traders are covered?** The tracked set is the Polymarket wallets with $250,000 or more all-time profit across the category leaderboards. Any other wallet can be checked on the free wallet checker page.

**Can I use the data in my own app or article?** Yes, with attribution: credit Polymarket data by Polycool and link to polycoolapp.com.

## About Polycool

Polycool is a trading app for Polymarket on Android and Telegram: trade any market, copy the trades of profitable Polymarket wallets automatically, get alerts when a trader you follow trades. Non-custodial, 1% per trade, no subscription. https://polycoolapp.com

## About

This repository holds the documentation, client configs and `server.json` of the hosted server. The server itself runs at https://polycoolapp.com/mcp: there is nothing to install. Listed in the official MCP registry as `com.polycoolapp/polymarket`.

Built by [Polycool](https://polycoolapp.com), a trading app for Polymarket on Android and Telegram. The server only reads data: it places no orders and needs no wallet. Figures are data, not advice.

## License

Docs and examples in this repository: MIT. Data served by the API: free to use with a link back to https://polycoolapp.com/polymarket-mcp.
