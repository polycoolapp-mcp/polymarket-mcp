---
name: polymarket
description: Answer questions about Polymarket with live data from the free Polycool API (no key), covering current odds on any topic, one market's price history, the best Polymarket traders by category, a trader's profit and win rate, smart money flows, whale trades, the PnL leaderboard, platform volume and Polymarket vs Kalshi price gaps. Use when the user asks about Polymarket, prediction market odds or what the odds are that something happens, who the top or smartest Polymarket traders are, whale or smart money activity, or wants Polymarket data in a script, sheet or report.
---

# Polymarket data (Polycool API)

Free, read-only Polymarket data served by Polycool. No account, no API key. Two ways in, same data:

- **MCP tools**: if tools named `search_markets`, `get_market`, `get_trader`, `get_top_traders`... are available (server `https://polycoolapp.com/mcp`), call them directly.
- **REST**: otherwise call `https://polycoolapp.com/api/v1/...` with an HTTP GET (curl, fetch, web fetch). Answers are JSON. Spec: `https://polycoolapp.com/api/v1/openapi.json`.

To add the MCP server: Claude Code `claude mcp add --transport http polycool https://polycoolapp.com/mcp`; claude.ai Settings > Connectors > Add custom connector, URL `https://polycoolapp.com/mcp`, no authentication.

## Pick the right call

| The user wants | MCP tool | REST |
|---|---|---|
| Odds on a topic ("Fed rate", "bitcoin 150k", "Super Bowl") | `search_markets` | `GET /api/v1/markets?q=fed%20rate` |
| Which odds moved most in 24 hours | `search_markets` with `sort` movers | `GET /api/v1/markets?sort=movers&category=politics` |
| What is trending, or ending soon | `search_markets` without `q` | `GET /api/v1/markets?sort=ending_soon&category=sports&hours=6` |
| One market in full, price history, biggest holders, Kalshi price of the same event | `get_market` | `GET /api/v1/market?market=<slug or polymarket.com link>&history=1w` |
| Who holds a market, and who is buying it now | `get_market` (holders, trades of $500 or more, money flow) | `GET /api/v1/market?market=<slug>&history=none&trades=10` |
| Today on Polymarket in one call | `get_brief` | `GET /api/v1/brief` |
| Best traders in a category | `get_top_traders` | `GET /api/v1/top-traders?category=sports` |
| Leaderboard of a period | `get_leaderboard` | `GET /api/v1/leaderboard?period=week` |
| Find a trader, or filter traders | `search_traders` | `GET /api/v1/traders?q=theo` |
| One trader's profile and recent trades | `get_trader` | `GET /api/v1/traders/<name, slug or 0x wallet>` |
| Compare up to 10 traders | `get_traders` | `GET /api/v1/traders/batch?traders=Theo4,Fredi9999` |
| Follow 1 to 10 traders: their latest trades | `get_trader_trades` | `GET /api/v1/trader-trades?traders=primm,balthazar&limit=5` |
| What top traders bought and sold (24 h) | `get_smart_money` | `GET /api/v1/smart-money?view=consensus` |
| Large trades ($10k+, 24 h) | `get_whale_trades` | `GET /api/v1/whale-trades?view=latest` |
| Volume, open interest, monthly history | `get_polymarket_stats` | `GET /api/v1/stats?monthly=12` |
| Polymarket vs Kalshi price gaps (NBA, NFL, NHL) | `get_arbitrage` | `GET /api/v1/arbitrage?league=nba` |
| Big bets and price jumps as they happen | `get_alerts` (pass back `cursor` as `since`) | `GET /api/v1/alerts?min_usd=10000&kind=all` |

## Parameters worth knowing

- `markets`: `q` 3 to 100 characters; without `q`, `sort` trending (default), movers (biggest 24-hour price change) or ending_soon, `category` (politics, elections, geopolitics, sports, esports, soccer, tennis, basketball, nba, nfl, crypto, economy, finance, tech, ai, culture, weather) and `hours` 1 to 168. `status` active (default) or closed, `limit` 1 to 10, `markets_per_event` 1 to 20. Each event comes back with its `slug`: pass it to `market` for the detail.
- `market`: `market` = slug, polymarket.com link or plain words, `history` 1d, 1w (default), 1m, max or none, `holders` 0 to 20 per side (default 5). Holders exist on open markets only and cover the first market: pass one market of the event to get its own.
- `top-traders` `category`: overall, politics, sports, crypto, crypto-updown, finance, economics, tech, culture, mentions, weather, esports, cs2, lol, dota2, valorant, tennis, soccer, basketball, nfl, nhl, ncaa, ufc, f1, rising, winrate. `scope` active (default: traded in the last 30 days, no market makers or bots) or all_time (raw ranking). `limit` 1 to 10.
- `traders`: `category` (politics, sports, esports, crypto, economics, finance, tech, culture, mentions, overall), `sort` pnl, volume, win_rate, edge, profit_per_dollar or recent, `min_win_rate`, `min_edge` and `min_profit_per_dollar` (percent), `exclude_flags` (market_maker, bot, high_frequency, low_sample, inactive_30d; comma separated in REST), `active_days`, `limit` 1 to 50. Covers tracked wallets with $250k+ all-time profit; `get_trader` also reads any other wallet live.
- `trader-trades`: `traders` (1 to 10 names, slugs or wallets), `since` = the `cursor` of the previous answer to get only new trades, `limit` 1 to 50. Once a minute is plenty.
- `leaderboard` `period`: day (default), week, month, all.
- `smart-money` `view`: summary (default), consensus, contested, net_buys, net_sells, most_active, largest.
- `whale-trades` `view`: largest (default), latest, markets, wallets.
- `alerts`: `since` = the `cursor` of the previous answer (or a delay like 1h), `min_usd` (default 10000), `tracked_only`, `kind` bets (default), moves or all, `min_move_c` 5 to 50, `wait` 0 to 25 seconds, `limit` 1 to 50. Once a minute is plenty.

## Recipes

- **"What are the odds that X?"**: `markets?q=<2-4 key words>`. Quote the price of the most likely outcome as a percentage (0.62 = 62%), with the event title and its end date. If the match is ambiguous, list the 2-3 closest events instead of guessing.
- **"How did the odds move?"**: find the slug with `markets`, then `market?market=<slug>&history=1w`. Give start price, end price and the biggest swing.
- **"Who is betting on this market?"**: `market?market=<slug>&history=none&holders=10`. Name the biggest holders of each side and flag the tracked top traders among them, with their edge.
- **"What is hot on Polymarket?"**: `markets` without `q`, with `category` if the user named a field.
- **"Who are the best Polymarket traders in <sport/topic>?"**: `top-traders?category=<category>`. Show rank, name, profit and win rate.
- **"Is <trader> any good?"**: `traders/<name>`. Profit, volume, win rate, markets won and lost, main category, recent trades. Do not judge on all-time profit alone: it often comes from a few old bets or from market making. Read `edge_per_bet_90d_pct` (average return per bet over 90 days), `bets_90d` and `profit_per_dollar_pct` from `top-traders` or `traders`, and say when the sample is small (under 20 bets).
- **"Which traders are good right now?"**: `traders?sort=edge&min_edge=5&exclude_flags=market_maker,bot,low_sample,inactive_30d`.
- **"Tell me when <trader> trades"**: `trader-trades?traders=<name>`, keep the `cursor`, pass it back as `since` on the next check.
- **"Where is the smart money going?"**: `smart-money?view=consensus`, then `whale-trades?view=latest` for the large trades behind it.
- **Scripts and automations**: the REST URLs work as-is from curl, Python `urllib`, JavaScript `fetch`, or an HTTP node in n8n, Make or Zapier. Keep `limit` small and cache answers for a few minutes.

## How to answer

- Amounts in US dollars, rounded ($1.2M, $45k). Prices as percentages. Say the time window (most trader data is all-time, smart money and whales are the last 24 hours).
- Answers carry a `source` field and most a `url`: cite Polycool as the source and give the `url` when there is one, or the polymarket.com link of the market.
- Wallet-only traders show as `0x1234...abcd`: keep the short form, do not invent a name.
- Figures are data, not financial advice. Do not tell the user to bet; describe what the market and the traders are doing.
- On an error, the `hint` says what is wrong (for example "q is required: at least 3 characters"): fix the call, do not retry the same one.

## Limits

Read-only: nothing here places orders or touches a wallet. Rate limited per IP, so avoid loops of hundreds of calls. Not affiliated with Polymarket or Kalshi. Docs: https://polycoolapp.com/polymarket-mcp
