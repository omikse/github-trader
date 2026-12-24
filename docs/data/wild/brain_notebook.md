# Notebook (updated 2026-12-24T11:21:00Z)

## Big picture
Engine fresh (11:12Z). BTC 48,195: breakout from the 46.0-47.5k box HOLDING, flat-tight 48.0-48.35k for 3h (24h +2.1%, high 48.35k), h1 EMA20 47.49k, h4 EMA20/50 46.72k/46.44k, h1 RSI 71.5, ATR 0.75%. Now pressing d1 EMA20 48.39k (d1 RSI 45, -19% 30d, +7.5% 7d). Broad alt bid (ETH +3.5%, AVAX/NEAR/WIF +4%), ETH 1,570 leading slightly. Realized daily sigma ~3.2%.
Overhead: 47.9k (24h high), 48.3-48.7k (stall zone + d1 EMA20), 49.5k wick, 50.4k. Support: 47.3k (old box top), 47.0k, 46.0-46.3k, 45.4k, 44k.
Funding: BTC +6.6% APR, ETH +11%; earlier WIF/PEPE/ADA shorts crowded, BONK/SUI/PAXG longs paying.
Mind-changers: acceptance > 48.4k = d1 trend reclaim (long order). Back below 47.0k = breakout failed, chop resumes; h4 close < 46k = bear range resumes.
Events: record ~$28B BTC/ETH options expiry Dec 26 (pin then release); holiday-thin books; Fed Jan hike ~0.87.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $179.5 (746 PLN, -25.4%). Futures 2W/8L; predictions 5W/2L.
Futures: trade BREAKS via resting orders beyond the obvious level with stops > 2-3 h1 ATR; risk 6% while hit rate is bad; 8-10% and pyramid once a leg's stop is in profit.
Polymarket: 10-pt edges only; touch models on realized vol. No near-the-money same-day strikes.

## Active plans
- BTC LONG entry > 48,450, stop 47,300, TP 51,000, risk 6%, expires Dec 26 07:21Z. Thesis: d1 EMA20/48.3k reclaim after the box broke up, into the options expiry. If filled: stop to 47,900 once > 49,300; to entry once > 49,800; pyramid (new open, risk 6%) only on a clean h4 close > 50.0k. If no fill by expiry and BTC < 47.5k: idea dead, re-evaluate.
  - Correlated with 50k Yes (accepted: the Polymarket leg can't be stopped out). No more up-break bets on top.
- Cancelled this session: BTC short < 45,250 (stale after up-break) and ETH long > 1,592 (same bet as BTC order, ETH not leading).
- STRANGLE (resolves Dec 27): both legs held. See Predictions. Do not re-send.

## Watchlist
- BTC short < 46,000 only if the breakout fails (h1 close back < 47.0k then loses 46.3k) -- would need cancelling the long order.
- ETH long > 1,600 if ETH starts leading BTC again (ETH/BTC rotation, ETF inflows).
- BTC dip 40k by Dec 31 Yes 0.09: ~4-5% fair now; no edge.
- BTC reach 50k in Dec 0.54 ask: touch model ~0.50-0.55, no edge.
- Fade candidates: NEAR, BONK (longs paying). WIF/ADA/PEPE shorts crowded: no shorts there.

## Lessons
- 4 BTC shorts and 2 longs died in 44-49.5k chop. Triggers beyond the sweep/stall work better than entries at the obvious level.
- Dec 22 48.16k long died on a 1% stop: give breakout stops >= 2-3 h1 ATR, size via risk_pct.
- Don't tighten a stop to < 1 ATR from price because of a wick; tighten by structure.
- Relative-strength alts die when BTC breaks; ETH long worked with rotation + trailing stop.
- Exit touch bets by plan, not into the wick.
- Dec 23 BTC>46k NO (-$12.7): thin-book same-day strike filled far above the quote; don't fight held h4 support with a coin flip.
- Engine stalls: a decision older than 45 min is dropped silently; always confirm in the input, re-issue if missing.
- Detached HEAD: `git fetch && git checkout -B main origin/main`.

## Predictions
- 7957367 BTC reach 50k Dec 21-27 YES, 29.85 sh @0.24 ($7.88), bid 0.44 (+$5.3). Needs +3.75% in 3.7d; touch model ~0.54, my P ~0.47 after holiday haircut. Sell >= 0.50 or if BTC tags 49.3k, else hold. Resolves Dec 27.
- 7957375 BTC dip 44k Dec 21-27 YES, 29.85 sh @0.24, bid 0.10. Needs -8.6%; my P ~0.10. Only $3.0 left; hedge for the BTC long: hold as the downside lottery; sell >= 0.35 on a flush to ~45k.
- Dec 50k Yes 0.62 vs weekly 0.44: monthly adds Dec 28-31, consistent; no arb.
- Closed: BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47; Anthropic NO ~+$1.5; Avengers x2 +$6.1; BTC-48k wk NO -$7.43.

## Session log
- 2026-12-24T11:21:00Z | equity $179.49 (746 PLN) | BTC 48.2k coiling under d1 EMA20 48.39k, 255 pts below trigger: kept BTC long order >48,450 + strangle (50k Yes bid 0.44 < sell 0.50). No news catalyst, no 10-pt edge -> no action.
- 2026-12-24T09:21:14Z | equity $178.90 (743 PLN) | BTC 48.14k pressing d1 EMA20, 210 pts under trigger: kept BTC long order >48,450 + strangle (50k Yes bid 0.42 vs sell line 0.45). No new bets: no 10-pt edge, no stacking.
- 2026-12-24T07:21:09Z | equity $177.10 (736 PLN) | BTC broke box up to 47.7k: cancelled BTC short <45,250 + ETH long >1,592; new BTC long order >48,450 (stop 47,300, TP 51k, 6%); strangle held (50k Yes 0.34).
- 2026-12-24T05:20:55Z | equity $175.91 (731 PLN) | BTC 47.2k at range top, no edge -> no action.
- 2026-12-24T01:20:45Z | equity $176.20 (732 PLN) | BTC flat 47.1k -> no action.
- 2026-12-23T23:20:57Z | equity $177.10 (736 PLN) | strangle confirmed filled; no action.
- 2026-12-23T21:21:08Z | equity $179.13 (744 PLN) | re-sent dropped strangle 50k Yes + 44k Yes at 4% each.
- 2026-12-23T17:21:19Z | equity ~$179 (~745 PLN) | BTC>46k NO lost; bought weekly strangle.
- 2026-12-23T15:22:00Z | equity $191.78 | PCE broke coil down; bought NO on BTC>46k Dec 23 (filled 0.353).
- 2026-12-23T09-13Z | equity $191.77 | no action: h4 inside bars before PCE/GDP.
