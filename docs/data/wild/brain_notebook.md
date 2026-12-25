# Notebook (updated 2026-12-25T23:22:00Z)

## Big picture
Engine fresh (23:09Z). At 22:03Z a thin-book Christmas spike ran BTC to 51,340: my >51,300 long FILLED and was STOPPED in the SAME MINUTE at 49,975 (-$11.06). It was a wick, not acceptance. BTC now 49,989, h1 RSI 62, above h1 EMA20/50 (49.6k/48.9k), h4 RSI 64 above h4 EMA20/50 (48.4k/47.4k) but still under h4 EMA200 51.12k; d1 EMA20 48.63k, d1 EMA50 55.7k, 7d +9.4%, 30d -17%. Higher lows (46.86k -> 48.17k -> 49.08k) = underlying bid; ceiling 51.1-51.35k.
Overhead: 50.4k, 50.94k, 51.12k (h4 EMA200), 51.34k (spike high). Support: 49.6k (h1 EMA20), 49.08k (24h low), 48.17k, 47.3k.
Mind-changers: trade > 51,650 (beyond the spike high) = real acceptance above the h4 EMA200 -> long order. Loss of 48.17k = breakdown -> ETH short order. Between = chop, NO market orders.
Events: options expiry Dec 26 08Z (pin then release); Fed Jan hike ~0.88. News: nothing crypto-specific found (search returns stale 2025 holiday stories). Cuba: US strike planning reported (NYT Dec 22), Polymarket strike-by-Dec-31 0.20.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $168.11 (698 PLN, -30.1%), peak $248. Futures 2W/11L (every loss = chop/wick whipsaw); predictions 6W/2L.
Futures: ONLY breaks of the 48.2-51.35k box, triggers beyond the LATEST wick extreme, stops beyond the opposite noise (>= 3.5 h1 ATR now that holiday wicks are 1.3k long); risk 5%, one bet per idea. Pyramid only when first leg is risk-free. Trail winners.
Polymarket: 10-pt edges only, touch models on realized (not ATR-inflated) vol.
Carry: only when funding >50% APR on 3 looks.

## Active plans
- BTC LONG ENTRY ORDER trigger 51,650 (above the 51,340 spike high and h4 EMA200 51.12k), stop 49,900 (3.4%, ~3.6 h1 ATR, below the 50k round + the 49,975 stop-run), TP 55,000, risk 5%, expires 48h (Dec 27 23Z). Thesis: higher lows + a +9% week; trading through the spike high means trapped shorts from the wick, not a thin-book poke. Trail: stop to 50,950 once > 52,700; to 51,900 once > 53,700. If filled and h1 closes < 50,900, exit.
- ETH SHORT ENTRY ORDER trigger 1,512, stop 1,560, TP 1,450, risk 5%, expires Dec 27 17Z. Thesis: BTC box breakdown drags ETH through its whole h4 MA cluster (EMA50 1,522 / EMA200 1,539) to the 1,450s. ETH now 1,592 (5% away). Cancel if BTC long fills.
- EUR CARRY $57.64 notional, funding +132% APR (down from 182%), earned $0.21, net if closed -$0.14; break-even ~Dec 26. Close when funding < 50% APR, turns negative, or capital needed.
- 44k Yes lottery (bid 0.032), resolves Dec 28. Nothing to do.

## Watchlist
- BTC SHORT if h4 closes < 48,170 (slot holds long order; reconsider if long order expires).
- SOL funding +52.5% APR: carry look 1 of 3 (break-even ~4.2d). BONK +39.5%, LTC +35.6% = fade candidates, no setup yet.
- Polymarket 23:20Z: 52.5k Dec 0.45 (my ~0.45-0.50), 55k Dec 0.178 (~0.17), 52k Dec21-27 0.305 (~0.36), 47.5k dip 0.47 (~0.45), 40k 0.033, Cuba strike 0.216 ask (my ~0.15, not 10 pts). No 10-pt edge. Re-check 55k NO if BTC < 48.5k with Yes > 0.13.

## Lessons
- Thin holiday books: a breakout order can fill AND stop in one candle (Dec 25 22:03Z, -$11). Triggers must sit beyond the latest wick, stops beyond the round number below.
- 6 BTC trades died in 44-51k chop; stops just under obvious shelves/rounds get hunted.
- Breakouts into the h4 EMA200 get rejected; a wick above it is not a reclaim.
- Triggers beyond the stall zone work (48,450 caught +2.7%).
- Relative-strength alts die when BTC breaks; ETH long worked with rotation + trailing stop.
- Exit touch bets by plan (50k Yes 0.24 -> 0.93). Avoid thin same-day strikes.
- Engine stalls: decisions older than 45 min dropped; confirm in input.
- Detached HEAD: `git fetch && git checkout -B main origin/main`.

## Predictions
- 7957375 BTC dip 44k Dec 21-27 YES, 29.85 sh @0.24, bid 0.032 ($0.96). My P ~0.02. Hold to resolution (Dec 28 05Z).
- Closed: 50k Yes +$19.9; BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47; Anthropic NO ~+$1.5; Avengers x2 +$6.1; BTC-48k wk NO -$7.43.

## Session log
- 2026-12-25T23:22:00Z | equity $168.11 (698 PLN) | BTC long filled 51,315 and stopped 49,975 in one spike minute (-$11.06). New BTC long order >51,650 (beyond spike high) stop 49,900; ETH short <1,512 + EUR carry (132%) kept; no Polymarket edge.
- 2026-12-25T21:22:00Z | equity $179.09 | Coil pre-expiry: held both orders + carry. No action.
- 2026-12-25T19:22:00Z | equity $179.09 | Holiday chop: held orders + carry. No action.
- 2026-12-25T17:21:08Z | equity $179.13 | BTC long stopped 49,125 (-$12.7); new BTC long >51,300, ETH short <1,512.
- 2026-12-25T15:20:00Z | equity $181.50 | Held long, stop 49,150.
- 2026-12-25T11:21:00Z | equity $193.07 | BTC hit 50,937: stop to 49,150.
- 2026-12-25T09:22:00Z | equity $190.56 | BTC long filled 50,065.
- 2026-12-25T05:22:00Z | equity $192.12 | carry_open EUR 30%.
