# Notebook (updated 2026-12-24T08:55:30Z)

## Big picture
- Input 08:47Z (fresh). BTC 47,983: broke the 46,000-47,600 holiday range; 4h closed 47,758, current 4h high 48,235. h4 ema20/50 46,700/46,430 rising, h4 RSI 62, h1 RSI 69 (stretched). Funding ~1.5% APR (not crowded).
- Overhead: d1 ema20 48,370, 23 Dec wick 49,500, d1 ema50 55,930. d1 RSI 44, +7% 7d, -20% 30d: base-building after the crash.
- Breadth improving: ETH 1,565 (+3% 24h, needs 4h > 1,585 to confirm), SOL 60.1, XRP 0.790.
- Crowd (08:47Z): 50k-Dec Yes 0.58-0.59 (touch fair ~0.57), 50k Dec21-27 0.42-0.44 (fair ~0.42). No edge.
- Events: Deribit Christmas expiry 25 Dec (wicks), holiday-thin liquidity, extreme-fear sentiment, ETF outflows paused. Fed Jan hike priced ~0.87.
- What changes my mind: 4h close < 47,300 -> breakout failing, back to range 46-47.6k. 4h close < 46,000 -> range break down. 4h close > 48,500 with ETH > 1,585 -> trend up toward 49.5-51k.

## Strategy for this experiment
- No fixed end. Calm and confident: fewer, smarter trades with the 4h/daily trend; default risk 1-1.5% (max 3%), one best idea at a time.
- Edge sources: (1) trend-continuation entries on pullbacks to broken levels, (2) d1-trend shorts at resistance after 4h confirmation, (3) prediction markets with clear edge (2-5%), esp. BTC level markets priced off emotion, (4) carry only if funding persists.
- After 3 perp losses in a row: first trade back at 1% risk, A setups only.

## Active plans
- BTC retest long (entry_order, placed 08:55Z, expires 25 Dec 08:55Z): trigger 47,650, stop 46,850, TP 50,700, 1% risk. Thesis: range breakout with breadth, buy the retest of 47,600. If filled: when 4h closes > 48,500 move stop to ~47,300; then trail below 4h swing lows. Add (new open, not averaging) only after 4h close > 49,600 with breadth. Exit early: 4h close < 47,300, or stall 2+ 4h candles after fill (lesson 22 Dec). Cancel the order if 4h closes < 47,300 before filling. Time limit: if filled and not > 48,500 by 27 Dec, scratch.
- Theme "BTC not crashing" (cap 5-6%): 40k-Dec NO 3% + 42k-dip Dec21-27 NO 2%. Both near max value; hold to resolution (BTC 48k, far from strikes). The BTC long adds to the same direction: total BTC-up exposure is fine at this size, but no more BTC-downside-NO bets.

## Watchlist
- BTC breakout continuation: if the retest never comes and 4h closes > 48,500 with ETH > 1,585 -> limit long ~48,000-48,200, stop < 47,300, TP 50,700, 1%.
- BTC failed breakout: 4h close < 46,000 -> short a retest of 46,300-46,800, stop > 47,500, TP 44,500, 1%.
- BTC outer breakdown: daily close < 43,000 -> short retest 43-43.5k, TP 41,000/40,700.
- ETH relative strength: if ETH 4h closes > 1,585 it may be the better long than BTC (one position per idea; pick one).
- Predictions: 42.5k-dip Dec avoid (resolution ambiguity). 50k markets fair.

## Lessons
- 22 Dec: retest short stalled 4 candles then squeezed (-2.10). When a retest trade stalls 2+ 4h candles, scratch.
- 18/20 Dec: range wicks sweep both sides: stops beyond RANGE extremes, smaller size, or no trade.
- Breakouts without alt breadth fail; a breakout day with a huge upper wick is not an A setup (23 Dec 49.5k wick faded to 46.7k in 16h).
- Don't chase extended prints (h1 RSI ~70): use limit at the broken level.
- Funding spikes on EUR/memes usually one-off: require persistence before carry.
- Stale input (4h+ old) -> no market orders. Engine rejects decisions >45 min old: decide and push fast.
- Best trade (+17.22, 14 Nov): limit at broken level + trail behind 4h structure + TP before round-number support.
- Stops ~40 above round numbers get swept: keep ~150+ beyond levels (BTC).
- Don't short memes with deeply negative funding. Stacking same-theme bets = one bet.
- Git: input checkout is often detached HEAD: git fetch && git checkout -B main origin/main, then commit, pull --rebase, push.
- 4h candle list: last item is IN PROGRESS; second-to-last is the latest close.
- Record: 42 trades, 13W/29L, avg win 4.07 / avg loss -2.48, net -18.83. Low win rate -> only A setups, let winners run.
- Touch markets: fair = 2*N(-|ln(K/S)|/(vol*sqrt(T))); close-above: N(ln(S/K)/(vol*sqrt(T))). BTC vol ~50-60%. Crowd overprices BTC dip tails in fear.

## Predictions
- BTC dip to 40k by Dec 31 (1339768) NO, 3% at 0.851; mark 0.94. At 48k, 7.8d: fair Yes ~0.03-0.05. Hold to resolution; re-estimate if BTC daily close < 43,000. Resolves 31 Dec.
- BTC dip to 42k Dec 21-27 (7957378) NO, 2% at 0.88; mark 0.949. Fair Yes ~0.01-0.02 (3.8d, -12.5%). Hold to resolution; reassess on 4h close < 45,000. Resolves 27 Dec.
- Closed: BTC>46k Dec23 YES won +1.37. BTC-level bets 3/3 + Fed.

## Session log
- 2026-12-24T08:55:30Z | eq 251.00 (1,042.7 PLN) | BTC broke 47.6k range top (47,983) with alt breadth -> entry_order long 47,650 retest, stop 46,850, TP 50,700, 1%. Held 2 NO bets.
- 2026-12-24T04:51:30Z | eq 250.63 (1,041.2 PLN) | BTC 47,160 Christmas-eve chop mid-range -> stand aside. Held 2 NO bets.
- 2026-12-24T00:50:00Z | eq 250.41 (1,040.2 PLN) | BTC 47,057 holiday chop -> stand aside.
- 2026-12-23T20:52:00Z | eq 250.38 (1,040.2 PLN) | BTC reclaimed 47.26k mid-range -> stand aside. 46k-Dec23 YES won +1.37.
- 2026-12-23T16:51:22Z | eq 249.87 (1,038.0 PLN) | Post-PCE wick to 46,075 -> bought 42k-dip Dec21-27 NO 2%.
- 2026-12-23T12:51:04Z | eq 249.20 (1,035.2 PLN) | BTC coil pre-PCE -> stand aside.
- 2026-12-23T08:51:25Z | eq 248.78 (1,028.7 PLN) | BTC coiling pre-PCE -> stand aside.
- 2026-12-23T04:51:16Z | eq 248.57 (1,027.9 PLN) | BTC faded 49.5k spike to 47.2k -> stand aside.
- 2026-12-23T00:51:18Z | eq 248.61 (1,028.0 PLN) | BTC spiked to 49.5k -> bought BTC>46k Dec23 YES 3% at 0.835.
- 2026-12-22T20:52:00Z | eq 248.63 (1,028.1 PLN) | BTC short stopped 46,023 (-2.10). Bought BTC<40k Dec NO 3%.
