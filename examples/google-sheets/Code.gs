/**
 * Polymarket data in Google Sheets, from the free Polycool API (no key).
 * Setup: Extensions > Apps Script, paste this file, save. Then type a formula in a cell.
 * Docs: https://polycoolapp.com/polymarket-api
 */
const POLYCOOL_API = 'https://polycoolapp.com/api/v1';

function polycoolGet_(path, params) {
  const query = Object.keys(params)
    .filter((k) => params[k] !== undefined && params[k] !== null && params[k] !== '')
    .map((k) => k + '=' + encodeURIComponent(params[k])).join('&');
  const url = POLYCOOL_API + path + (query ? '?' + query : '');
  // Google can serve several sheets from one address: keep each answer 10 minutes.
  const key = Utilities.base64EncodeWebSafe(Utilities.computeDigest(Utilities.DigestAlgorithm.MD5, url));
  const cache = CacheService.getScriptCache();
  const hit = cache.get(key);
  if (hit) return JSON.parse(hit);
  const res = UrlFetchApp.fetch(url, { muteHttpExceptions: true });
  let body;
  try { body = JSON.parse(res.getContentText()); } catch (e) { throw new Error('Polycool API: HTTP ' + res.getResponseCode()); }
  if (res.getResponseCode() >= 400 || body.error) throw new Error(body.hint || body.error || 'HTTP ' + res.getResponseCode());
  const text = JSON.stringify(body);
  if (text.length < 100000) cache.put(key, text, 600);
  return body;
}

/**
 * Current Polymarket odds on a topic, most traded events first.
 * @param {string} topic Topic words, for example "fed rate".
 * @param {number} events Events to return, 1 to 10 (default 3).
 * @return {Array} Event, market, outcome, probability, end date, link.
 * @customfunction
 */
function POLYMARKET_ODDS(topic, events) {
  const data = polycoolGet_('/markets', { q: topic, limit: events || 3 });
  const rows = [['Event', 'Market', 'Outcome', 'Probability', 'Ends', 'Link']];
  (data.events || []).forEach((e) => (e.markets || []).forEach((m) => (m.outcomes || []).forEach((o) => {
    rows.push([e.title, m.question, o.name, o.price, (m.end_date || e.end_date || '').slice(0, 10), m.polymarket_url || e.polymarket_url]);
  })));
  return rows.length > 1 ? rows : 'No open market found for this topic';
}

/**
 * Top Polymarket traders of a category, by all-time profit, still active.
 * @param {string} category For example "politics", "sports", "crypto" (default "overall").
 * @return {Array} Rank, trader, profit, win rate, edge per bet over 90 days, last trade, link.
 * @customfunction
 */
function POLYMARKET_TOP_TRADERS(category) {
  const data = polycoolGet_('/top-traders', { category: category || 'overall' });
  return [['Rank', 'Trader', 'Profit ($)', 'Win rate (%)', 'Edge per bet, 90 days (%)', 'Last trade', 'Link']].concat(
    (data.traders || []).map((t) => [t.rank, t.name, t.pnl_usd, orEmpty_(t.win_rate_pct), orEmpty_(t.edge_per_bet_90d_pct), (t.last_trade_at || '').slice(0, 10), t.polymarket_url || 'https://polymarket.com/profile/' + t.wallet]));
}

/**
 * Largest Polymarket trades ($10,000 or more) of the last 24 hours.
 * @param {number} limit Rows, 1 to 20 (default 10).
 * @return {Array} Time, trader, side, outcome, market, dollars, link.
 * @customfunction
 */
function POLYMARKET_WHALES(limit) {
  const data = polycoolGet_('/whale-trades', { view: 'largest', limit: limit || 10 });
  return [['Time', 'Trader', 'Side', 'Outcome', 'Market', 'Dollars', 'Link']].concat(
    (data.trades || []).map((t) => [t.at, t.trader, t.side, t.outcome, t.market, t.usd, t.polymarket_url]));
}

function orEmpty_(v) { return v === null || v === undefined ? '' : v; }
