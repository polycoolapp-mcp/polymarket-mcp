# Polymarket data in Google Sheets

Three formulas that read live Polymarket data from the free Polycool API. No API key, no add-on.

1. In your sheet, open Extensions > Apps Script.
2. Paste [Code.gs](Code.gs), save, and go back to the sheet.
3. Type a formula. Google asks for permission the first time you run the script.

| Formula | Result |
|---|---|
| `=POLYMARKET_ODDS("fed rate", 3)` | markets on a topic with the probability of each outcome |
| `=POLYMARKET_TOP_TRADERS("politics")` | the top 10 traders of a category, still active |
| `=POLYMARKET_WHALES(10)` | the largest trades of the last 24 hours ($10,000 or more) |

Format the Probability column as a percentage (0.62 = 62%). Answers are kept 10 minutes; Google decides when a formula runs again, so edit the cell to force a refresh.

Figures are data, not financial advice. API docs: https://polycoolapp.com/polymarket-api
