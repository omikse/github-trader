# Notebook (updated 2026-12-23T21:21:08Z)

## Big picture
Wild engine FRESH again (21:16Z) after a 15:54-21:00Z stall; the 19:21Z strangle was dropped (too old, journal shows no actions) -> re-sent 21:21Z. BTC 46,889: pinned on h1 EMA20 46.89k, above h4 EMA20/50 (46.3k), h1 RSI 52. d1 still bearish (below d1 EMA20 48.4k, RSI 41, -23% 30d). Range 46.07k-49.5k; realized daily sigma ~3.2% (last 10 closes).
Overhead: 47.4k, 48.3-48.7k, 49.5k wick. Support: 46.0-46.3k, 45.4k, 44.9k, 44k, 42.5-43k.
Funding (21:16Z): WIF -34%, PEPE -25%, ADA -8% (shorts crowded); BONK +31%, SUI +27%, PAXG +25%.
Mind-changers: acceptance > 49.6k = trend turn. h4 close < 46k + trade < 45.25k = bear range resumes (short order).
Events: record ~$28B BTC/ETH options expiry Dec 26 (pin then release); ETF outflows ~$900M; holiday-thin books. Fed Jan hike ~0.87.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity ~$179 (~745 PLN, -25%). Futures 2W/8L; predictions 5W/2L after today's loss.
Futures: trade BREAKS via resting orders beyond the obvious level; risk 6% while the hit rate is bad; 8-10% and pyramid once a leg's stop is in profit.
Polymarket: 10-pt edges only; vol/touch models must use realized vol, not hopes. Same-day strike bets near the money are coin flips with ugly fills: avoid (lesson below).

## Active plans
- BRACKET (both expire Dec 24 13:21Z). If BTC short fills, cancel the ETH long order.
  - ETH LONG entry > 1,592, stop 1,545, TP 1,700, risk 6%. If filled: stop to 1,600 once ETH > 1,650, trail under h1 swing lows.
  - BTC SHORT entry < 45,250, stop 46,350, TP 43,000, risk 6%. If filled: stop to entry once < 44,300; if not < 44.5k within 24h of fill, stop 45,700.
  - Note: the strangle below is correlated with this bracket (same vol/break idea). Accept: Polymarket legs can't be chopped out by stops, which is exactly what killed my futures. Do not add more break bets on top.
- STRANGLE (resolves Dec 27): re-sent 21:21Z at 4% per leg (engine fresh now). See Predictions. Verify fills next session; if again missing, check journal detail for the rejection reason before re-sending.

## Watchlist
- Dec dip/reach ladders (50k Dec 0.43, 42.5k Dec 0.28) ~6-7 pt edges at realized vol: add only if they widen to 10.
- BTC long > 49,600 would replace the BTC short order if the range breaks up first.
- Fade candidates: NEAR (28% APR longs paying, d1 RSI 33 oversold though), BONK (36% APR).
- WIF/ADA/PEPE shorts crowded: no shorts there.

## Lessons
- 4 BTC shorts and 2 longs died in 44-49.5k chop. Triggers beyond the sweep/stall work better than entries at the obvious level.
- Don't tighten a stop to < 1 ATR from price because of a wick; tighten by structure.
- Relative-strength alts die when BTC breaks; ETH long worked with rotation + trailing stop.
- Exit touch bets by plan, not into the wick.
- Dec 23 BTC>46k NO (-$12.7): bought a near-the-money same-day strike; filled at 0.353 not the 0.14 I saw (thin book) and BTC bounced off h4 EMAs. Check the fill/real ask; don't fight a held h4 support with a 1.7h coin flip.
- Engine stalls: a decision older than 45 min is dropped silently (19:21Z strangle shows empty actions); always confirm predictions/positions in the input, re-issue if missing.
- If the clone's HEAD is detached, run `git fetch && git checkout -B main origin/main`.

## Predictions
- 7957367 BTC reach 50k Dec 21-27 YES, 4% at ask 0.23 (sent 21:21Z). My P ~0.30-0.33. Sell >= 0.45 (if BTC ~49k), else hold. Resolves Dec 27.
- 7957375 BTC dip 44k Dec 21-27 YES, 4% at ask 0.25 (sent 21:21Z). My P ~0.32-0.35. Sell >= 0.45 on a flush to ~44.5k, else hold. Resolves Dec 27.
- Changes estimate: realized daily range < 2% through Dec 25 (vol crush) -> cut both to ~0.2.
- Closed: BTC>46k Dec 23 NO -$12.7 (lost); Russia NO +$3.34; BTC-48k NO +$3.47; Anthropic NO ~+$1.5; Avengers x2 +$6.1; BTC-48k wk NO sold -$7.43.

## Session log
- 2026-12-23T21:21:08Z | equity $179.13 (744 PLN) | engine fresh; 19:21 strangle had been dropped -> re-sent 50k Yes (0.23) + 44k Yes (0.25) at 4% each; bracket kept.
- 2026-12-23T19:21:30Z | equity ~$179 (~745 PLN) | wild engine stalled 3.5h; 17:21 strangle never ran -> re-sent 50k Yes + 44k Yes at 4% each (asks 0.23); bracket kept.
- 2026-12-23T17:21:19Z | equity ~$179 (~745 PLN) | wild input stale (15:53Z); BTC>46k NO lost as BTC held 46.8k; bought weekly strangle 50k Yes 0.23 + 44k Yes 0.26 (5% each), bracket kept.
- 2026-12-23T15:22:00Z | equity $191.78 | PCE broke coil down (BTC 46.27k); bought NO on BTC>46k Dec 23 (filled 0.353); bracket kept.
- 2026-12-23T13:23:00Z | equity $191.78 | no action: fifth h4 inside bar before PCE/GDP.
- 2026-12-23T11:22:00Z | equity $191.77 | no action: fourth h4 inside bar, bracket intact.
- 2026-12-23T09:22:00Z | equity $191.77 | no action: third h4 inside bar.
- 2026-12-23T05:22:00Z | equity $191.77 | no action: coiling 47.1k inside bracket.
- 2026-12-23T01:21:30Z | equity $191.77 | BTC long stopped 47,676 (-$6.24) after 49.5k rejection; set bracket ETH > 1,592 / BTC < 45,250.
- 2026-12-22T23:21:00Z | equity $200.95 | BTC long filled 48,164, wicked 49.5k: stop 47,000 -> 47,700.
