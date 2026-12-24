# Notebook (updated 2026-12-24T17:21:30Z)

## Big picture
Engine fresh (17:16Z). BTC 49,800: box breakout became a trend leg. 24h +6.2% (low 46.78k, high 49.92k), 4h candles 48.27k -> 49.34k -> 49.80k. h1 EMA20/50 48.28k/47.45k, h1 RSI 85.5 (stretched), ATR 0.88%. Reclaimed d1 EMA20 48.55k (d1 RSI 49). h4 EMA200 51.49k overhead. Funding FLIPPED negative: BTC -12% APR, ETH -14%: shorts pay into a rising tape = squeeze fuel. ETH 1,581 lagging (24h +4.6%, high 1,602.6).
Overhead: 50.0k magnet/round, 50.43k (Dec 13 close), 51.5k h4 EMA200, 52.76k (Dec 8 close), 55k. Support: 49.3k (4h close), 48.5k (d1 EMA20/my stop), 47.9k, 47.3k.
Mind-changers: h4 close > 50.0k = pyramid. Loss of 48.5k = leg failed (stop hits at break-even). h4 close < 47.3k = back in the box.
Events: record ~$28B BTC/ETH options expiry Dec 26 (pin then release); holiday-thin books; Fed Jan hike ~0.87.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $203.8 (847 PLN, -15.3%), peak $248. Futures 2W/8L + this open winner; predictions 6W/2L incl. 50k Yes exit.
Futures: trade BREAKS via resting orders beyond the obvious level, stops >= 2-3 h1 ATR; risk 6% base, pyramid only once the first leg is risk-free. This is the first trend leg of the experiment: ride it with trailing stops, don't scalp it.
Polymarket: 10-pt edges only; touch models on realized vol; no near-the-money same-day strikes.

## Active plans
- BTC LONG 0.008816 @ 48,464 (filled 12:37Z). Stop 48,500 (break-even), TP 52,800. Trail: to 49,300 once > 51,000 (or on an h4 close > 50.5k); to 50,300 once > 52,000. Pyramid: on an h4 close > 50.0k, prefer the ETH order; if ETH didn't fill, add via BTC only after this leg is out or via a new idea. Time limit: if BTC still < 50k by Dec 27 after the expiry, tighten to 49,000.
- ETH LONG entry > 1,606, stop 1,556, TP 1,700, risk 6%, expires Dec 25 17:21Z. Thesis: ETH laggard catch-up squeeze (funding -14%) through 1,600 while BTC leg is risk-free. If filled: stop to 1,600 once > 1,650. Cancel if BTC loses 48.5k first.
- 44k Yes (strangle leg 2) held as $1.2 lottery, resolves Dec 27. Nothing to do.
- Sold this session: 50k Yes Dec 21-27 at ~0.93 (plan exit on the 49.3k tag), +$19.9.

## Watchlist
- 55k by Dec 31 Yes 0.225: touch model ~0.20-0.24 (needs +10.4% in 7.5d, 8.8% horizon sigma). Buy only if <0.15 or BTC accepts > 51.5k with price lagging.
- BTC dip 40k by Dec 31 Yes 0.043: ~2% fair; NO at 0.957 is a tiny edge, skip.
- BTC short only after a failed breakout: h4 close back < 47.3k.
- Fade candidates once the squeeze exhausts: BONK (+60% APR longs paying), AVAX (+40%).

## Lessons
- 4 BTC shorts and 2 longs died in 44-49.5k chop. Triggers beyond the stall zone work: the 48,450 trigger caught a +2.7% leg.
- Give breakout stops >= 2-3 h1 ATR, size via risk_pct (Dec 22 1% stop died).
- Don't tighten a stop to < 1 ATR from price because of a wick; tighten by structure.
- Relative-strength alts die when BTC breaks; ETH long worked with rotation + trailing stop.
- Exit touch bets by plan (worked: 50k Yes 0.24 -> 0.93).
- Dec 23 BTC>46k NO (-$12.7): thin-book same-day strike filled far above the quote; avoid.
- Engine stalls: a decision older than 45 min is dropped silently; confirm in the input, re-issue if missing.
- Detached HEAD: `git fetch && git checkout -B main origin/main`.

## Predictions
- 7957375 BTC dip 44k Dec 21-27 YES, 29.85 sh @0.24, bid 0.041 ($1.2). My P ~0.03. Hold to resolution (Dec 27); not worth the spread to sell.
- 7957367 50k Yes: SOLD this session (confirm next session it shows in recent_closed_predictions).
- Closed: BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47; Anthropic NO ~+$1.5; Avengers x2 +$6.1; BTC-48k wk NO -$7.43.

## Session log
- 2026-12-24T17:21:30Z | equity $203.80 (847 PLN) | BTC long filled 48,464, now 49.8k: stop to BE 48,500, TP 52,800; sold 50k Yes ~0.93 (+$19.9); ETH long order >1,606 (laggard squeeze, funding -14%).
- 2026-12-24T11:21:00Z | equity $179.49 (746 PLN) | BTC 48.2k coiling under d1 EMA20: kept BTC long order >48,450 + strangle. No action.
- 2026-12-24T09:21:14Z | equity $178.90 (743 PLN) | kept BTC long order + strangle; no new bets.
- 2026-12-24T07:21:09Z | equity $177.10 (736 PLN) | BTC broke box up: cancelled BTC short + ETH long orders; new BTC long order >48,450.
- 2026-12-24T05:20:55Z | equity $175.91 (731 PLN) | BTC 47.2k at range top, no action.
- 2026-12-23T23:20:57Z | equity $177.10 (736 PLN) | strangle confirmed filled; no action.
- 2026-12-23T21:21:08Z | equity $179.13 (744 PLN) | re-sent dropped strangle 50k Yes + 44k Yes at 4% each.
- 2026-12-23T17:21:19Z | equity ~$179 (~745 PLN) | BTC>46k NO lost; bought weekly strangle.
- 2026-12-23T15:22:00Z | equity $191.78 | PCE broke coil down; bought NO on BTC>46k Dec 23.
