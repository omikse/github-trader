# Notebook (updated 2026-12-25T11:21:00Z)

## Big picture
Engine fresh (11:12Z). BTC 50,202 (+4.0% 24h): breakout extended to 50,937 (just shy of my 51k trail tag), now back at 50.2k. New h4 higher low 49,544; breakout candle low 49,189. h1 EMA20/50 49.46k/48.51k rising, h1 RSI 70, ATR 0.93% (468). h4 RSI 69, h4 EMA200 51.28k overhead (the 50.9k rejection sits just under it). d1 EMA20 48.65k held. Funding BTC +11% APR: longs warming, not crowded. News: nothing fresh beyond the record BTC/ETH options expiry Dec 26 (holiday-thin books, pin risk around 50k).
Overhead: 50.94k (today's high), 51.3k h4 EMA200, 52.76k, 55k. Support: 49.5k (h4 HL), 49.2k (breakout candle low), 48.6-48.9k EMA cluster, 48.1k, 47.3k.
Mind-changers: trade > 51,000 = leg 2 on (trail). h1 close < 49,000 = breakout failed. h4 close < 47.3k = back in the box (short only then).
Events: record options expiry Dec 26 08Z (pin then release); Fed Jan hike ~0.88.
## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $193.07 (802 PLN, -20%), peak $248. Futures 2W/9L; predictions 6W/2L.
Futures: trade BREAKS via resting orders beyond the obvious level, stops >= 2-3 h1 ATR; risk 6-8%, ONE concentrated bet per idea. Pyramid only once the first leg is risk-free. Ride legs with trailing stops.
Polymarket: 10-pt edges only; touch models on realized vol; no near-the-money same-day strikes.
Carry: only when funding >50% APR on 3 looks; it's a cash-parking yield, not the main weapon.

## Active plans
- BTC LONG FILLED 50,065 (07:51Z), TP 52,700. Stop raised 48,900 -> 49,150 at 11:21Z (below the 49,189 breakout-candle low, 2.2 h1 ATR; risk ~8% -> ~6%). Thesis: 50k stop-cluster breakout -> 51.3k, 52.76k. Retest of 50k held, high 50,937 so far. Trail: stop to 49,450 once BTC > 51,000 (below new shelf); to 50,400 once > 52,000. Pyramid only as a new idea on an h4 close > 51.5k AND first leg risk-free (can't hold two BTC positions; would need close+reopen). Exit early if h1 closes < 49,000 (breakout failed: back into the shelf). Time limit: if no 51k by Dec 27 12Z after expiry, tighten stop to 49,500.
- EUR CARRY opened 05:22Z, $57.64 notional. Funding +192% APR now (~0.53%/day), net if closed -$0.28 (earned $0.07); break-even tomorrow. Close when funding < 50% APR, turns negative, or capital needed for a 10-pt edge.
- 44k Yes (strangle leg) held as ~$0.90 lottery, resolves Dec 27. Nothing to do.

## Watchlist
- BTC short only after a failed breakout: h4 close back < 47.3k.
- Polymarket checked 11:21Z: 52.5k Dec 0.51 (touch model ~0.50-0.55), 52k Dec 21-27 0.41 (~0.46), 55k Dec 0.215, 60k Dec 0.045, 40k dip Dec 0.031, BTC>50k Dec 25 same-day 0.60 (~0.57, and lesson: no same-day strikes), Fed Jan hike 0.89: no 10-pt edge. Re-check 52.5k if BTC prints > 51k and it stays < 0.55.
- Fade candidates once the squeeze exhausts: BONK (+97% APR, h1 RSI 70), DOGE (+39%), NEAR (+24%) longs paying. BONK carry look 1/3 >50% APR.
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
- 7957375 BTC dip 44k Dec 21-27 YES, 29.85 sh @0.24, bid 0.03 ($0.90). My P ~0.03. Hold to resolution (Dec 27).
- Closed: 50k Yes Dec 21-27 sold ~0.93 (+$19.9); BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47; Anthropic NO ~+$1.5; Avengers x2 +$6.1; BTC-48k wk NO -$7.43.

## Session log
- 2026-12-25T11:21:00Z | equity $193.07 (802 PLN) | BTC hit 50,937 then 50.2k: raised BTC stop 48,900 -> 49,150 (structure, pre-expiry); EUR carry kept (192% APR); no Polymarket edge.
- 2026-12-25T09:22:00Z | equity $190.56 (792 PLN) | BTC long FILLED 50,065, holding 50k retest: no action, plan intact; EUR carry kept; no Polymarket edge.
- 2026-12-25T07:22:00Z | equity $191.95 (797 PLN) | BTC 49.75k pressing 49.9k top: no action; BTC order >50,050 rests, EUR carry confirmed, no Polymarket edge.
- 2026-12-25T05:22:00Z | equity $192.12 (798 PLN) | BTC 49.5k tight coil under 49.9k: kept BTC long order >50,050; EUR funding look 3/3 >50% -> carry_open EUR 30%; no Polymarket edge.
- 2026-12-25T03:21:00Z | equity $192.27 (799 PLN) | BTC 49.2k coiling: kept BTC order + 44k lottery; EUR funding look 2/3.
- 2026-12-25T01:21:06Z | equity $192.15 (798 PLN) | ETH cancel confirmed; kept BTC long order >50,050.
- 2026-12-24T23:21:07Z | equity $192.42 (799 PLN) | BTC long stopped at BE (-$0.37); cancelled ETH order; new BTC long order >50,050, risk 8%.
- 2026-12-24T17:21:30Z | equity $203.80 (847 PLN) | BTC long filled 48,464; sold 50k Yes ~0.93 (+$19.9); ETH long order >1,606.
- 2026-12-24T11:21:00Z | equity $179.49 (746 PLN) | kept BTC long order >48,450 + strangle.
- 2026-12-24T07:21:09Z | equity $177.10 (736 PLN) | BTC broke box up: new BTC long order >48,450.
