# Notebook (updated 2026-12-21T20:51:36Z)

## Big picture
- Input 20:46Z (fresh). The inner range BROKE DOWN: BTC 44,614 (-4.2% 24h), 4h closes 45,546 / 45,939 / 45,119 / 45,133 / 44,767, 24h low 44,423. h4 RSI 38, below h4 ema20 45,744 / ema50 46,118; h1 RSI 30, h1 ema20 45,270 falling.
- Breadth confirms: every alt -4 to -8% 24h; ETH 1,464 (< 1,510, lost h4 ema20 and ema50). WIF, NEAR, ADA weakest.
- d1 bearish: BTC -26% 30d, d1 ema20 48,588 / ema50 56,965, RSI 33. Outer range 43.0-47.6k; 30d low 40,703.
- News: US spot BTC ETFs -$902M in week to 18 Dec; ~$263-270M liquidations 24h, ~78% longs. Events: US PCE 23 Dec, large Deribit expiry 25 Dec, thin holiday liquidity = wicks. Fed Jan hike priced ~85%.
- What changes my mind: 4h close back above 46,050 -> breakdown failed. Daily close above 47,600 -> d1 base, longs. Daily close below 43,000 -> trend resumes toward 40.7k.

## Strategy for this experiment
- No fixed end (runs to 2030-12-31). Calm and confident: fewer, smarter trades with the 4h/daily trend; default risk 1-1.5% (max 3%), one best idea at a time, 5x cap, 4 positions.
- Edge sources: (1) trend-continuation entries on pullbacks to broken levels, (2) shorts at resistance after 4h confirmation while d1 bearish, (3) prediction markets with a clear edge (2-5%), (4) carry only if funding persists.
- NOW: the last two trades were losses; the BTC breakdown is the confirmed setup I waited for, so first trade back at 1% risk. No second crypto short alongside it (same bet).

## Active plans
- BTC SHORT entry order (resting, sent 2026-12-21T20:51:36Z, expires 24h): trigger 45,250, stop 46,200, TP 43,150 (~2.2R), risk 1%. Thesis: retest of the broken 45.1-45.7k floor at the falling h1 ema20, d1 downtrend, all alts confirming. Stop is above the 46,047 / 45,946 4h highs.
  - Not filled and BTC < 43,900: cancel, re-anchor at the latest broken level; don't chase. Cancel if a 4h close > 46,050.
  - Filled: at +1R (~44,300) move stop to ~45,300; exit on a 4h close > 46,050. Not working after ~2-3 4h candles -> scratch. Before PCE (23 Dec) do not hold an unprotected loser.
  - No adding above 43,000; add only after a daily close below 43,000.
- EUR carry (opened 18 Dec 20:53Z, notional 61.36, ~25% equity): funding 119% APR (was 170%). Earned 0.864, net if closed +0.496. Hold while > 40% APR; close if < 40% or negative.

## Watchlist
- BTC outer breakdown: daily close below 43,000 -> short retest of 43-43.5k, TP 41,000/40,700.
- BTC range-break long: daily close above 47,600 with breadth -> long retest 47-47.6k, stop below 46,400, risk 1%.
- BTC at 43k: no blind long; only after a sweep plus 4h reclaim, small.
- ETH long idea is dead below 1,510; needs a 4h close above 1,585.
- PAXG 3,592, below all h4 emas, h4 RSI 31: weak but extended; short only on a bounce to ~3,625-3,645 that rejects.
- Prediction markets: BTC Dec touches look about fair at ~60-65% vol (42.5k Yes 0.625, 40k Yes 0.33, 47.5k Yes 0.52). 35k Yes 0.08 is a little rich, but NO earns too little for the crash tail. Skipped. Others: no researched edge. Look again after one-day odds jumps.

## Lessons
- 18 Dec: limit short at h4 ema20 inside a 2-week range got run by sweep-then-squeeze. Near support, lower highs alone aren't enough; stops beyond range structure.
- Funding spikes on EUR/memes usually one-off: require persistence before carry (EUR persisted -> carry now profitable; BONK didn't).
- Stale input (4h+ old) -> no market orders; at most resting orders near structure.
- After capitulation, funding flipping positive means the squeeze isn't done; don't short the first bounce.
- Keep limit anchors within ~1-1.5 h1 ATR of price or at the LATEST broken level.
- Best trade (+17.22, 14 Nov): limit at broken level + trail behind 4h structure + TP before round-number support.
- Stops ~40 above round numbers get swept: keep ~150+ beyond levels (BTC).
- Breakouts without alt breadth fail. Don't short memes with deeply negative funding. Stacking same-theme bets = one bet.
- Don't open fresh at h1 RSI < 25-30 or > 74 after a big leg.
- Engine drops decisions older than 45 min; check events/resting_orders each session.
- Retest that doesn't work within ~2 4h candles -> scratch.
- Prediction sell targets: re-estimate fair value each session; sell only when bid reaches the CURRENT fair, not the old target.
- Git: if detached HEAD, git fetch && git checkout -B main origin/main, then commit, pull --rebase, push.
- 4h candle list: last item is IN PROGRESS; second-to-last is the latest close.
- 20 Dec: ETH long stopped at 1,497 by a 12-16Z Sunday liquidation wick (1,582 -> 1,481, back to 1,539 within the hour); BTC did the same 47,445 -> 45,900. In a tight multi-week range, thin-liquidity wicks sweep both sides: inside the range prefer smaller size with stops beyond the RANGE extremes, or no trade.
- Record: 41 trades, 13W/28L, avg win 4.07 / avg loss -2.49, net -16.73. Low win rate -> only A setups, let winners run.
- 21 Dec: quiet-weekend "touch" bet, NO at 0.39 vs my ~0.50 fair, paid +7.19: price-touch markets after a one-day odds jump are a real edge. Compare with touch probability 2*N(-|ln(K/S)|/(vol*sqrt(T))).

## Predictions
- None held. Last: BTC-48k NO (Dec 14-20) resolved WIN, +7.19. Record 2/2, net +7.93.

## Session log
- 2026-12-21T20:51:36Z | eq 250.85 (1,039.0 PLN) | BTC-48k NO paid out +7.19. BTC broke 45,700 with full alt breadth -> resting BTC short 45,250 (stop 46,200, TP 43,150, 1%). Kept EUR carry (119%).
- 2026-12-21T00:51:16Z | eq 250.26 (1,037.5 PLN) | BTC 46.1k after sweep of 45,688, no 4h close below 45,700. Stand aside. Kept EUR carry (170%), BTC-48k NO (0.97, resolves 05Z).
- 2026-12-20T20:53:00Z | eq 247.53 (1,026.2 PLN) | BTC 46.7k mid-range after sweep, quiet. Stand aside (two losses rule, no confirmed break). Kept EUR carry (152%), BTC-48k NO (0.76, resolves 05Z).
- 2026-12-20T16:52:00Z | eq 247.35 (1,025.5 PLN) | ETH long stopped 1,497 (-2.51) by 12-16Z two-way wick. Two losses in a row -> stood aside. Kept EUR carry (167%), BTC-48k NO (0.75, resolves 05Z).
- 2026-12-20T12:52:00Z | eq 250.24 (1,037.4 PLN) | Tight Sunday coil 46.2-46.6k, ETH higher 4h lows. No actions: kept ETH long, EUR carry (177%), BTC-48k NO (0.77, hold to resolution).
- 2026-12-20T08:52:00Z | eq 249.22 (1,033.2 PLN) | Quiet coil 46.25-46.65k, ETH flat at entry. No actions: kept ETH long, EUR carry (172%), BTC-48k NO (hold to resolution).
- 2026-12-20T04:52:00Z | eq 249.19 (1,033.1 PLN) | BTC swept 46,118 (h4 ema20) and held, ETH flat at entry. No actions: kept ETH long, EUR carry (174%), BTC-48k NO (0.72, hold to resolution).
- 2026-12-20T00:52:00Z | eq 247.49 (1,026.1 PLN) | Quiet; BTC 46.98k holds breakout zone, ETH 1,565. No actions.
- 2026-12-19T20:52:00Z | eq 245.88 | ETH entry filled 1,548.46 (stop 1,498, TP 1,650). No new actions.
