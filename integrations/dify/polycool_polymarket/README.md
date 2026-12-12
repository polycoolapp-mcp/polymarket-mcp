# Polycool Polymarket Data

Read-only Polymarket data for Dify apps, workflows and agents. No account, no API key, no setup.

## Tools

| Tool | What it returns |
|---|---|
| Search Polymarket markets | events matching topic words (fed rate, bitcoin, super bowl...) with the current odds of every outcome; 0.62 = 62% implied probability |
| Polymarket market detail | one event in full from a polymarket.com link or slug: prices, bid, ask, spread, volume, liquidity, end date and price history |
| Polymarket daily brief | today in one call: volume, open interest, top traders of the day, week, month and all time, smart money consensus, biggest whale trades |
| Top Polymarket traders | the 10 most profitable traders overall or in one of 26 categories (politics, sports, crypto, esports, tennis, nba...) |
| Search Polymarket traders | find a trader by name, nickname or wallet, or filter by category, win rate, edge per bet and activity |
| Polymarket trader profile | profit, volume, win rate, markets won and lost, rankings and latest trades of one trader or wallet |
| Compare Polymarket traders | 2 to 10 profiles in one call |
| Polymarket trader trades | the latest trades of 1 to 10 traders or wallets, with a cursor to get only the new ones |
| Polymarket leaderboard | profit leaderboard for the day, week, month or all time |
| Polymarket smart money | what the most profitable tracked traders bought and sold in the last 24 hours |
| Polymarket whale trades | trades of $10,000 or more in the last 24 hours |
| Polymarket statistics | market-wide volume, open interest and fees |
| Polymarket vs Kalshi gaps | the same NBA, NFL and NHL games priced on both venues, cost of buying both sides and the gap left |

All tools only read data. Nothing places an order or moves funds.

## Example prompts

- What are the odds of a Fed rate cut in January?
- Who are the top 3 basketball traders on Polymarket?
- Give me today's Polymarket recap.

## Setup

Install the plugin from the Marketplace and add the tools to an agent or a workflow. There are no credentials to configure. The plugin calls only `polycoolapp.com`.

## Data

Data comes from Polymarket's public APIs, DefiLlama for market-wide volume and Kalshi's public API, computed and served by Polycool. Rankings and profiles refresh daily, smart money and the leaderboard hourly, whale trades every 30 minutes. API reference: https://polycoolapp.com/api/v1/openapi.json . Documentation: https://polycoolapp.com/polymarket-mcp

Figures are data, not financial advice. Past performance does not predict results.

## Source and support

Source: https://github.com/polycoolapp-mcp/polymarket-mcp/tree/main/integrations/dify/polycool_polymarket
Support: ana@polycoolapp.com
Privacy: see PRIVACY.md and https://polycoolapp.com/privacy
