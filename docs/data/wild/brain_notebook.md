# Notebook (updated 2026-12-25T05:22:00Z)

## Big picture
Engine fresh (05:12Z). BTC 49,513 (+3.8% 24h), tightest coil yet: last two 4h candles 49.08-49.62k and 49.19-49.54k, right under the 49.9k double top (4h highs 49,858 / 49,919). h1 EMA20/50 48.90k/48.07k rising, h1 RSI 66, ATR 0.84%. h4 RSI 66, h4 EMA200 51.32k overhead. d1 EMA20 48.58k held, d1 RSI 48. Funding BTC -4.2% APR (shorts paying = fuel for a squeeze).
Overhead: 49.9k / 50k round = stop cluster, 50.43k, 51.3k h4 EMA200, 52.76k, 55k. Support: 49.0-49.3k shelf, 48.6-48.9k (EMA cluster), 48.1k, 47.3k.
Mind-changers: trade > 50,050 = breakout on (order). h1 close < 48.1k = leg over. h4 close < 47.3k = back in the box (short only then).
Events: record BTC/ETH options expiry Dec 26 (pin then release); holiday-thin books; Fed Jan hike ~0.88.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $192.12 (798 PLN, -20%), peak $248. Futures 2W/9L; predictions 6W/2L.
Futures: trade BREAKS via resting orders beyond the obvious level, stops >= 2-3 h1 ATR; risk 6-8%, ONE concentrated bet per idea. Pyramid only once the first leg is risk-free. Ride legs with trailing stops.
Polymarket: 10-pt edges only; touch models on realized vol; no near-the-money same-day strikes.
Carry: only when funding >50% APR on 3 looks; it's a cash-parking yield, not the main weapon.

## Active plans
- BTC LONG entry > 50,050, stop 48,900, TP 52,700, risk 8%, expires Dec 26 23:22Z. Thesis: double-top/50k stop cluster breakout, shorts paying funding. If filled: stop to 49,600 once > 51,000; to 50,500 once > 52,000; pyramid (new idea only) on an h4 close > 51.5k. Cancel if h1 closes < 48.1k before trigger. Let expire if no break.
- EUR CARRY opened 05:22Z, 30% equity (~$58). Funding +168% APR (~0.46%/day), break-even ~1.3d. Close when funding < 50% APR, turns negative, or capital needed for a 10-pt edge. Confirm it filled next session (check carry_trades).
- 44k Yes (strangle leg) held as ~$1.25 lottery, resolves Dec 27. Nothing to do.

## Watchlist
- BTC short only after a failed breakout: h4 close back < 47.3k.
- Polymarket checked 05:22Z: 50k Dec 21-27 0.81 (model ~0.81), 50k Dec 0.869 (~0.90), BTC>50k Dec 25 0.328 (~0.28), 52k wk 0.248, 52.5k Dec 0.41, 55k Dec 0.17: no 10-pt edge. Monthly-touch strikes may use a different source than the feed; don't trade them without checking.
- Fade candidates once the squeeze exhausts: NEAR (+31% APR), DOGE (+28%), BONK (+20%) longs paying.
- SOL/ADA/DOT funding negative now; no carry there.

## Lessons
- 4 BTC shorts and 2 longs died in 44-49.5k chop. Triggers beyond the stall zone work: the 48,450 trigger caught a +2.7% leg.
- Move to BE by structure (below a higher low), not on a fixed tag: 48,500 BE stop got wicked, then the leg resumed.
- Give breakout stops >= 2-3 h1 ATR, size via risk_pct.
- Relative-strength alts die when BTC breaks; ETH long worked with rotation + trailing stop.
- Exit touch bets by plan (worked: 50k Yes 0.24 -> 0.93).
- Thin-book same-day strikes fill far above the quote; avoid.
- Engine stalls: a decision older than 45 min is dropped silently; confirm in the input, re-issue if missing.
- Detached HEAD: `git fetch && git checkout -B main origin/main`.

## Predictions
- 7957375 BTC dip 44k Dec 21-27 YES, 29.85 sh @0.24, bid 0.042 ($1.25). My P ~0.03. Hold to resolution (Dec 27).
- Closed: 50k Yes Dec 21-27 sold ~0.93 (+$19.9); BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47; Anthropic NO ~+$1.5; Avengers x2 +$6.1; BTC-48k wk NO -$7.43.

## Session log
- 2026-12-25T05:22:00Z | equity $192.12 (798 PLN) | BTC 49.5k tight coil under 49.9k: kept BTC long order >50,050; EUR funding look 3/3 >50% -> carry_open EUR 30%; no Polymarket edge.
- 2026-12-25T03:21:00Z | equity $192.27 (799 PLN) | BTC 49.2k coiling: kept BTC order + 44k lottery; EUR funding look 2/3.
- 2026-12-25T01:21:06Z | equity $192.15 (798 PLN) | ETH cancel confirmed; kept BTC long order >50,050.
- 2026-12-24T23:21:07Z | equity $192.42 (799 PLN) | BTC long stopped at BE (-$0.37); cancelled ETH order; new BTC long order >50,050, risk 8%.
- 2026-12-24T17:21:30Z | equity $203.80 (847 PLN) | BTC long filled 48,464; sold 50k Yes ~0.93 (+$19.9); ETH long order >1,606.
- 2026-12-24T11:21:00Z | equity $179.49 (746 PLN) | kept BTC long order >48,450 + strangle.
- 2026-12-24T07:21:09Z | equity $177.10 (736 PLN) | BTC broke box up: new BTC long order >48,450.
- 2026-12-24T05:20:55Z | equity $175.91 (731 PLN) | BTC 47.2k at range top, no action.
- 2026-12-23T21:21:08Z | equity $179.13 (744 PLN) | re-sent dropped strangle 50k Yes + 44k Yes.
