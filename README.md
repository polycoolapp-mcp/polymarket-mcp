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

Cursor, Windsurf, LM Studio (mcp.json):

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

claude.ai and Claude Desktop: [this link](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Polycool&connectorUrl=https%3A%2F%2Fpolycoolapp.com%2Fmcp) opens Settings, Connectors with Polycool filled in, you confirm. Or add a custom connector with the URL https://polycoolapp.com/mcp (no authentication).

ChatGPT: add a custom connector with the URL https://polycoolapp.com/mcp (no authentication).

Codex: `codex mcp add polycool --url https://polycoolapp.com/mcp` · OpenCode: `opencode mcp add polycool --global --url https://polycoolapp.com/mcp` · Gemini CLI: `gemini mcp add --transport http polycool https://polycoolapp.com/mcp`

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

## In your own agent

[Ready-to-run examples](examples/agents), a few lines each: LangChain, OpenAI Agents SDK, Pydantic AI, LlamaIndex, CrewAI, Google ADK, Vercel AI SDK, Mastra, Agno, Haystack, Strands Agents, Semantic Kernel, smolagents, LangGraph.js, Microsoft Agent Framework, DSPy, the Claude API MCP connector, Spring AI (Java), LangChain4j (Java), AutoGen, LiteLLM, Gemini (Google Gen AI SDK), OpenAI Agents SDK (TypeScript), plus Go, TypeScript, Java, Ruby and PHP clients on the official MCP SDKs.

## Google Sheets

[Three formulas](examples/google-sheets) to read odds, top traders and whale trades in a sheet, for example `=POLYMARKET_ODDS("fed rate", 3)`. No key, no add-on.

## On Glama

The [Glama listing](https://glama.ai/mcp/connectors/com.polycoolapp/polymarket) shows every tool of the server and its quality score.

## Tools

### search_traders

find a trader: look up polymarket traders by name, nickname (e.g. domer, the french whale) or wallet address, or filter and sort the tracked traders yourself (category, win rate, edge per bet, profit per dollar, activity, no market makers or bots). covers the tracked polymarket wallets with $250,000 or more all-time profit. for a ready-made top 10, use get_top_traders (one category) or get_leaderboard (one period: today, week, month).

REST: `GET /api/v1/traders`, example: https://polycoolapp.com/api/v1/traders?category=sports&sort=win_rate&limit=5

| Parameter | Type | Description |
| --- | --- | --- |
| q | string | part of a trader name, or a wallet address (0x...). leave empty to list. |
| category | string: politics, sports, esports, crypto, economics, finance, tech, culture, mentions, overall, tennis, soccer, basketball, weather | keep traders whose main category is this one; tennis, soccer, basketball and weather = what they bet on most over the last 90 days |
| sort | string: pnl, volume, win_rate, edge, profit_per_dollar, recent | pnl = all-time profit (default), volume, win_rate, edge = edge score over 90 days (average return per bet, shrunk when bets are few), profit_per_dollar, recent = last trade first |
| min_win_rate | number | minimum true win rate in percent, e.g. 60 |
| min_edge | number | minimum average return per bet over the last 90 days, in percent, e.g. 5 |
| min_profit_per_dollar | number | minimum all-time profit per dollar traded, in percent, e.g. 2 (market makers are under 2) |
| exclude_flags | array | leave out traders with any of these flags (low_sample = under 20 bets in 90 days) |
| active_days | integer | keep traders whose last trade is within this many days |
| limit | integer | rows to return, 1 to 50 (default 10) |

### get_trader

one trader, in depth: the profile of a polymarket trader or wallet: all-time profit (pnl), volume, true win rate, markets won and lost, best and worst market, rankings per category, what the trader is betting on right now (biggest open positions, live, with entry price and unrealized profit) and the latest trades. with market (a link, slug or words): what this trader holds and held in that one event and their trades in it. any polymarket wallet works: one outside the ~1,000 tracked top traders is read live, without win rate. for 2 to 10 traders at once, use get_traders instead.

REST: `GET /api/v1/traders/{trader}`, example: https://polycoolapp.com/api/v1/traders/theo4

| Parameter | Type | Description |
| --- | --- | --- |
| trader (required) | string | trader name, slug from search_traders, wallet address (0x...), X handle or a pasted polymarket.com profile link |
| recent | integer | how many recent trades to include, 0 to 10 (default 10) |
| positions | integer | how many open bets to include for a tracked trader, biggest first, read live, 0 to 20 (default 5) |
| market | string | optional: a polymarket.com link, a slug or words for one event. adds in_market: what this trader holds and held in it (shares, entry price, value, profit) and their trades in it |

### get_traders

several traders at once: the profiles of 2 to 10 polymarket traders in one call, to compare them side by side (profit, true win rate, rankings, the 3 latest trades each). up to 3 untracked wallets per call. for a single trader with their 10 latest trades, use get_trader instead.

REST: `GET /api/v1/traders/batch`, example: https://polycoolapp.com/api/v1/traders/batch?traders=theo4,swisstony

| Parameter | Type | Description |
| --- | --- | --- |
| traders (required) | array | up to 10 names, slugs, wallet addresses or polymarket.com profile links |

### get_trader_trades

follow traders live: the latest trades of 1 to 10 polymarket traders or wallets in one call, newest first: side, outcome, price, shares and dollars, market, for sports the kickoff time and whether the bet was placed in play, and price_move_24h_c (how that outcome's price moved in the 24 hours before the trade, in cents: buying after a drop or after a rise). pass the cursor of the previous answer as since to get only the new trades; polling once a minute is plenty. for a trader's profile and stats, use get_trader.

REST: `GET /api/v1/trader-trades`, example: https://polycoolapp.com/api/v1/trader-trades?traders=primm,balthazar&limit=5

| Parameter | Type | Description |
| --- | --- | --- |
| traders (required) | array | 1 to 10 names, slugs, wallet addresses or polymarket.com profile links |
| since | string | only trades after this point: the cursor of the previous answer, or a delay (1h, 2d), date or unix time (30 days back at most). default: the last 24 hours |
| limit | integer | trades to return, newest first, 1 to 50 (default 20) |

### get_top_traders

ranking by category: the top 10 most profitable polymarket traders of one category or sport, counted since they started (not a time period). by default only traders still active: a trade in the last 30 days, 2%+ profit per dollar traded, no market makers or bots; scope all_time gives the all-time top 10 unfiltered (many of those stopped trading). each row has the edge per bet over the last 90 days. crypto-updown = 5 and 15 minute markets, rising = best last 30 days, winrate = highest true win rate. answers who are the best polymarket traders or wallets to follow in a field. for the best traders of today, this week or this month, use get_leaderboard instead.

REST: `GET /api/v1/top-traders`, example: https://polycoolapp.com/api/v1/top-traders?category=politics

| Parameter | Type | Description |
| --- | --- | --- |
| category | string: overall, politics, sports, crypto, crypto-updown, finance, economics, tech, culture, mentions, weather, esports, cs2, lol, dota2, valorant, tennis, soccer, basketball, nfl, nhl, ncaa, ufc, f1, rising, winrate | ranking to read (default overall) |
| scope | string: active, all_time | active (default) = still trading, no market makers or bots; all_time = the all-time top 10 as on the polycoolapp.com page |
| limit | integer | rows to return, 1 to 10 (default 10) |

### get_leaderboard

ranking by time period, all categories together: the polymarket leaderboard of the top 10 traders by profit made today, this week, this month or all time, plus the volume leader of the period and the number one trader of each category. refreshed hourly. for a ranking inside one category or sport (politics, nba, tennis...), use get_top_traders instead.

REST: `GET /api/v1/leaderboard`, example: https://polycoolapp.com/api/v1/leaderboard?period=week

| Parameter | Type | Description |
| --- | --- | --- |
| period | string: day, week, month, all | day (default), week, month or all |
| limit | integer | rows to return, 1 to 10 (default 10) |

### get_smart_money

what polymarket smart money is buying and selling: the last 24 hours of trades by the most profitable tracked wallets. consensus = markets several top traders bought together (at least twice as many buyers as the other side), contested = markets where top traders bought both sides, net_buys and net_sells = where the most money went in or out, most_active traders and their largest single trades. refreshed hourly.

REST: `GET /api/v1/smart-money`, example: https://polycoolapp.com/api/v1/smart-money

| Parameter | Type | Description |
| --- | --- | --- |
| view | string: summary, consensus, contested, net_buys, net_sells, most_active, largest | summary (default) = totals plus the top rows of each list; or one full list |
| limit | integer | rows to return, 1 to 12 (default 5) |

### get_alerts

live polymarket alerts: every bet of $10,000 or more (min_usd) placed since your last call, newest first, with polycool's tracked top traders flagged (their all-time profit given); with kind moves or all, also the most traded markets whose price moved 10 cents or more (min_move_c) in the last hour. call it once without since, then pass back the cursor it returns as since: once a minute is plenty, or add wait (up to 25 s) to get the next alert as soon as it lands. tracked_only keeps the bets of tracked top traders only. read live from polymarket.

REST: `GET /api/v1/alerts`, example: https://polycoolapp.com/api/v1/alerts

| Parameter | Type | Description |
| --- | --- | --- |
| since | string | the cursor of the previous answer, or a delay (1h, 90m, 1d), date, time or unix time. first call: leave it out for the last 30 minutes, or say how far back (24h at most) |
| min_usd | number | smallest bet in dollars (default 10000) |
| tracked_only | boolean | only the bets of polycool's tracked top traders (default false) |
| kind | string: bets, moves, all | bets (default): big bets; moves: price moves of the 200 most traded markets; all: both |
| min_move_c | number | smallest price move over the last hour, in cents, for kind moves or all (default 10) |
| wait | integer | seconds to wait for a new alert when there is none yet (0 to 25, default 0): the answer comes as soon as one lands |
| limit | integer | rows to return, 1 to 50 (default 20) |

### get_whale_trades

polymarket whale tracker: every trade of $10,000 or more in the last 24 hours. largest = the biggest bets, latest = the most recent, markets = where whales put the most money, wallets = the biggest whale wallets. refreshed every 30 minutes.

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

find polymarket markets by topic and read their current odds: give words like "fed rate", "bitcoin 150k", "super bowl" or "election" and get the matching events, each with its markets, the price of every outcome (price 0.62 = 62% implied probability), 24-hour change, volume, liquidity and end date, and for a match its start time and live score. without words, it lists what is trending, the odds that moved most in 24 hours (sort movers) or what ends soon (sort ending_soon), in all of polymarket or one category. pass an event's slug to get_market for its price history and its biggest holders. read live from polymarket.

REST: `GET /api/v1/markets`, example: https://polycoolapp.com/api/v1/markets?q=fed%20rate

| Parameter | Type | Description |
| --- | --- | --- |
| q | string | topic words in english, 3 to 100 characters, e.g. fed rate, bitcoin, super bowl, trump. leave empty to list what is trending |
| sort | string: trending, movers, ending_soon | without q: trending (default) = most traded in the last 24 hours; movers = biggest price change over 24 hours, up or down (no matches, no market in its last day); ending_soon = ends within the next hours (see hours), most traded first |
| category | string: politics, elections, geopolitics, sports, esports, soccer, tennis, basketball, nba, nfl, crypto, economy, finance, tech, ai, culture, weather | without q: keep one category |
| hours | integer | with sort ending_soon: how far ahead, 1 to 168 hours (default 24) |
| among_top | integer | with sort movers: rank the moves among the N most traded open markets of the last 24 hours, games included (e.g. 100) |
| status | string: active, closed | with q: active = open markets (default), closed = resolved or ended |
| limit | integer | rows to return, 1 to 10 (default 5) |
| markets_per_event | integer | markets shown per event, most likely first (a match: most traded first), 1 to 20 (default 5) |

### get_market

read one polymarket event in full with its price history: give it in plain words (fed decision in january, 2028 democratic nominee), a slug, a polymarket.com link or an id (condition id from a trade), no search needed first. returns every outcome's price (0.62 = 62% implied probability), bid, ask and spread, volume, liquidity, end date and resolution rules, the result once resolved, and the price history of the most likely outcomes. also says who holds it: the biggest holders of each side (yes and no), with the tracked top traders among them, their all-time profit and edge, and who is buying now: its latest trades of $500 or more and which side the money went to over 24 hours and 7 days. and its order book: what buying or selling $100, $1,000, $10,000 (or size_usd) really costs, average price and slippage. while a result is being settled: whether it is proposed or disputed at the uma oracle. and the same event on kalshi when one matches: each outcome's kalshi bid and ask, and the gap. with at (a past date or 7d): every market's price then and its change since. read live from polymarket.

REST: `GET /api/v1/market`, example: https://polycoolapp.com/api/v1/market?market=republican-presidential-nominee-2028&history=1w

| Parameter | Type | Description |
| --- | --- | --- |
| market (required) | string | a polymarket.com link, a slug (fed-decision-in-january), a market's condition id (0x...), outcome token id, or market or event number. plain words work too: the most traded matching event is taken |
| history | string: 1h, 6h, 1d, 1w, 1m, max, none | price history window: 1h (every minute), 6h (every 5 minutes), 1d (hourly), 1w (every 4 hours, default), 1m or max (daily), none to skip it |
| limit | integer | markets listed for an event with several outcomes, most likely first, 1 to 30 (default 10); the first 2 get a full price history, the next 2 a summary |
| holders | integer | biggest holders listed per side of the first market, 0 to 20 (default 5, 0 to skip). link one market of the event to get its holders |
| trades | integer | latest big trades ($500 or more) listed for the first market, 0 to 20 (default 5, 0 to skip) |
| trades_min_usd | number | smallest trade listed in trades, in dollars (default 500; 1 for every trade) |
| kalshi | boolean | set the same event on kalshi beside it when one matches, with each outcome's kalshi price and the gap (default true) |
| depth | boolean | order book of the first market (default true; false on the REST API unless asked): what buying or selling $100, $1,000 and $10,000 really costs (average price, slippage in cents) and the money near the best price |
| size_usd | number | also price a buy and a sale of this many dollars in the order book |
| at | string | a past date (2024-10-01), time (2024-10-01T18:00Z) or delay (7d, 12h, 3w): adds each listed market's price at that moment and its change since, in one call |

### get_brief

polymarket today in one call: volume and open interest, the number one trader of the day, week, month and all time, what smart money agrees on and the biggest whale trades. use it for a market recap or when the question is broad.

REST: `GET /api/v1/brief`, example: https://polycoolapp.com/api/v1/brief

## Prompts

Ready-made prompts (MCP prompts/list), for clients that show them as shortcuts:

- market_odds: the current odds of the polymarket markets on one topic (topic, required)
- market_moves: how the odds of one polymarket event moved over a day, a week or a month (topic, required; window)
- whats_trending: the most traded polymarket events right now, overall or in one category (category)
- who_holds: the biggest holders of each side of one market and the top traders among them (market, required)
- find_trader_to_follow: the best polymarket traders in a category, compared (category)
- check_trader: profit, win rate, rankings and latest trades of one trader or wallet (trader, required)
- smart_money_recap: the last 24 hours of the most profitable wallets
- polymarket_recap: volume, leaders, smart money and whales in one summary

## Limits and terms

Fair use: 120 requests per minute per caller. A 429 or 503 answer carries retry-after. Data is public Polymarket data, provided as is, not financial advice. Reuse with attribution: Polymarket data by Polycool, with a link to https://polycoolapp.com.

## Support and privacy

Support and security reports: ana@polycoolapp.com. The server needs no account. It receives only the arguments a client sends with a tool call and does not read or store conversation content. The caller IP address and client name are used for the rate limit and for aggregate usage counts (tool name and client name, in 5 minute totals). Privacy policy: https://polycoolapp.com/privacy

## FAQ

**Is the Polycool Polymarket MCP server free?** Yes. It is free, needs no API key and no account. A fair-use rate limit applies per caller.

**Can it place trades or access a wallet?** No. The server and the API are read-only. They serve public Polymarket data and never place orders, move funds or ask for a key or a wallet.

**Where does the data come from?** From Polymarket's public APIs (Data API v2, Gamma, CLOB), DefiLlama for market-wide volume, and Kalshi's public API for the price gap scanner. Polycool computes the rankings and the true win rate from that public data.

**How fresh is the data?** Market odds and price history (search_markets, get_market) and wallets outside the tracked set are read live from Polymarket, cached 60 seconds. The rest are snapshots with a generated_at timestamp: rankings and tracked trader profiles refresh daily, smart money and the leaderboard hourly, whale trades every 30 minutes, the Polymarket vs Kalshi scanner every 3 minutes.

**Can it tell who is betting on a market?** Yes. get_market lists the biggest holders of each side of a market (yes and no) and, among the 100 largest, the tracked top traders with their all-time profit and edge. It also gives the latest trades of $500 or more and which side that money went to over 24 hours and 7 days. Polymarket positions are public on the blockchain. Polymarket's own contracts are left out.

**What is the edge per bet?** The average return per bet of a trader over the last 90 days: profit divided by cost for each position, each capped between -100% and +300%, then averaged. The edge score shrinks it toward zero when the trader has few bets. In Polycool's copy-trading research it was the only ranking that predicted the next month, while all-time profit picked luck and market makers. Profiles also give the profit per dollar traded and flags for market makers, bots and inactive traders.

**Which traders are covered?** Any Polymarket wallet. The tracked set (about 1,000 wallets with $250,000 or more all-time profit across the category leaderboards) gets full profiles with the true win rate and the rankings. Any other wallet or address is read live by get_trader: profit, volume, open positions, best closed positions and latest trades, without the win rate.

**Can I use the data in my own app or article?** Yes, with attribution: credit Polymarket data by Polycool and link to polycoolapp.com.

## About Polycool

Polycool is a trading app for Polymarket on Android and Telegram: trade any market, copy the trades of profitable Polymarket wallets automatically, get alerts when a trader you follow trades. Non-custodial, 1% per trade, no subscription. https://polycoolapp.com

## About

This repository holds the documentation, client configs and `server.json` of the hosted server. The server itself runs at https://polycoolapp.com/mcp: there is nothing to install. Listed in the official MCP registry as `com.polycoolapp/polymarket`.

Built by [Polycool](https://polycoolapp.com), a trading app for Polymarket on Android and Telegram. The server only reads data: it places no orders and needs no wallet. Figures are data, not advice.

## License

Docs and examples in this repository: MIT. Data served by the API: free to use with a link back to https://polycoolapp.com/polymarket-mcp.
