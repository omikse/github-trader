# Notebook (updated 2026-12-25T15:20:00Z)

## Big picture
Engine fresh (15:14Z). BTC 49,258: the 50k breakout FADED - high 50,937, then three red h1 closes (50,243 -> 49,742 -> 49,447 -> 49,258). Price now below h1 EMA20 49.52k, h1 RSI 49, current h4 candle 50,312 -> 49,258 (low 49,220) wiped the whole breakout candle. Still above the 49.0-49.2k breakout shelf and h1 EMA50 48.68k. h4 RSI 60, h4 EMA200 51.23k = rejection zone confirmed. d1 EMA20 48.56k. Funding BTC +1.5% APR (no crowd either way). News: holiday-thin, nothing new; record options expiry Dec 26 08Z = pin magnet then release.
Overhead: 49.75k, 50.4k, 50.94k, 51.2k. Support: 49.15-49.2k (shelf, my stop), 48.68k h1 EMA50, 48.17k (24h low), 47.3k.
Mind-changers: reclaim h1 close > 50,000 = breakout back on. h4 close < 48,170 = failed breakout -> short setup toward 47.3k. h4 close < 47.3k = back in the box.
Events: options expiry Dec 26 08Z; Fed Jan hike ~0.88.
## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $181.50 (754 PLN, -24.5%), peak $248. Futures 2W/9L; predictions 6W/2L.
Futures: trade BREAKS via resting orders beyond the obvious level, stops >= 2-3 h1 ATR; risk 6-8%, ONE concentrated bet per idea. Pyramid only once the first leg is risk-free. Ride legs with trailing stops.
Polymarket: 10-pt edges only; touch models on realized vol; no near-the-money same-day strikes.
Carry: only when funding >50% APR on 3 looks; cash-parking yield, not the main weapon.

## Active plans
- BTC LONG 50,065 (07:51Z), stop 49,150, TP 52,700, mark 49,258 (-$10.3). 15:20Z: held - the stop sits under the 49.2k shelf that bounced twice today (49,190/49,220); if the shelf breaks the stop takes me out (~-$1.4 more), no early exit worth the spread. Trail: stop to 49,450 once BTC > 51,000; to 50,400 once > 52,000. Time limit: if no 51k by Dec 27 12Z, tighten to 49,500 (or exit). If stopped: do NOT re-long below 50k; watch the short trigger below.
- EUR CARRY opened 05:22Z, $57.64 notional. Funding +179% APR (~0.49%/day), earned $0.11, net if closed -$0.23; break-even ~tonight/Dec 26. Close when funding < 50% APR, turns negative, or capital needed for a 10-pt edge.
- 44k Yes (strangle leg) ~$1.34 lottery, resolves Dec 27/28. Nothing to do.

## Watchlist
- BTC SHORT (failed breakout) if stopped out AND h4 closes < 48,170: entry order short below ~48,100, stop above 49,000 (>2 ATR), target 47.3k then 46.4k. Not before - lesson: shorts in the 47-49.5k chop died 4 times.
- BTC re-long only on an h1 close back > 50,000 (fresh acceptance).
- Polymarket checked 15:20Z (6.6d sigma ~6.4%): 52.5k Dec 0.35 (~0.30), 52k Dec 21-27 0.176 (~0.16), 55k 0.135, 57.5k 0.067, dip 40k Dec 0.045 (~0.02, NO edge too thin), BTC>50k Dec 25 0.09 (same-day thin, avoid), Fed Jan hike 0.89: no 10-pt edge. Re-check 52.5k NO if BTC loses 48k and it stays > 0.30.
- Fade candidates: BONK (+46% APR, cooling), DOGE/ADA/AVAX/LTC +17-20%. No carry candidate >50% except EUR.

## Lessons
- 4 BTC shorts and 2 longs died in 44-49.5k chop. Triggers beyond the stall zone work (48,450 caught +2.7%).
- Breakouts into the h4 EMA200 (51.2k) get rejected: don't set TP far past a major overhead MA without a trail plan; consider taking partial profits into it next time (50.9k tag gave back +$11).
- Move to BE by structure (below a higher low), not on a fixed tag.
- Give breakout stops >= 2-3 h1 ATR, size via risk_pct.
- Relative-strength alts die when BTC breaks; ETH long worked with rotation + trailing stop.
- Exit touch bets by plan (worked: 50k Yes 0.24 -> 0.93).
- Thin-book same-day strikes fill far above the quote; avoid.
- Engine stalls: a decision older than 45 min is dropped silently; confirm in the input, re-issue if missing.
- Detached HEAD: `git fetch && git checkout -B main origin/main`.

## Predictions
- 7957375 BTC dip 44k Dec 21-27 YES, 29.85 sh @0.24, bid 0.045 ($1.34). My P ~0.03. Hold to resolution.
- Closed: 50k Yes Dec 21-27 sold ~0.93 (+$19.9); BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47; Anthropic NO ~+$1.5; Avengers x2 +$6.1; BTC-48k wk NO -$7.43.

## Session log
- 2026-12-25T15:20:00Z | equity $181.50 (754 PLN) | BTC breakout faded to 49.26k, sitting on 49.2k shelf: held long, stop 49,150 unchanged; EUR carry kept (179% APR); no Polymarket edge.
- 2026-12-25T13:20:00Z | equity $186.79 (776 PLN) | BTC faded 50.9k -> 49.7k (retest of shelf, above 49,544 HL): held long, stop 49,150 unchanged; EUR carry kept (143% APR); no Polymarket edge.
- 2026-12-25T11:21:00Z | equity $193.07 (802 PLN) | BTC hit 50,937 then 50.2k: raised BTC stop 48,900 -> 49,150 (structure, pre-expiry); EUR carry kept (192% APR); no Polymarket edge.
- 2026-12-25T09:22:00Z | equity $190.56 (792 PLN) | BTC long FILLED 50,065, holding 50k retest: no action, plan intact; EUR carry kept; no Polymarket edge.
- 2026-12-25T07:22:00Z | equity $191.95 (797 PLN) | BTC 49.75k pressing 49.9k top: no action; BTC order >50,050 rests, EUR carry confirmed, no Polymarket edge.
- 2026-12-25T05:22:00Z | equity $192.12 (798 PLN) | BTC 49.5k tight coil under 49.9k: kept BTC long order >50,050; EUR funding look 3/3 >50% -> carry_open EUR 30%; no Polymarket edge.
- 2026-12-25T03:21:00Z | equity $192.27 (799 PLN) | BTC 49.2k coiling: kept BTC order + 44k lottery; EUR funding look 2/3.
- 2026-12-25T01:21:06Z | equity $192.15 (798 PLN) | ETH cancel confirmed; kept BTC long order >50,050.
- 2026-12-24T23:21:07Z | equity $192.42 (799 PLN) | BTC long stopped at BE (-$0.37); cancelled ETH order; new BTC long order >50,050, risk 8%.
