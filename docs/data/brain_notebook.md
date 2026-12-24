# Notebook (updated 2026-12-24T16:51:00Z)

## Big picture
- Input 16:46Z (fresh). BTC 49,806 (24h hi 49,919, +6.7% 24h, +11% 7d). Breakout of 46-47.6k holiday range CONFIRMED: 4h closes 48,271 -> 49,338; h4 ema20/50 47,249/46,681 rising, h4 RSI 71, h1 RSI 86 (very stretched). d1 ema20 48,546 reclaimed; d1 ema50 ~56,000 is the bigger overhead. Funding mild 7.8% APR (not crowded).
- Overhead: 50,000 round number, 52-52.5k, 55k, d1 ema50 56k. Support: 49,000-49,500 (23 Dec wick high, broken), 48,500, 48,115 (breakout 4h candle low).
- Breadth: ETH 1,581 (tagged 1,602, ~ at 1,585 confirm), SOL 61.7, XRP 0.815. Alt funding still 20-27% APR (XRP/ADA/AVAX/WIF). PEPE funding -76%.
- Crowd 16:46Z: 52k Dec21-27 0.37 (touch fair ~0.42), 52.5k-Dec 0.49 (fair ~0.50), 55k-Dec 0.22. No clean edge / same direction as long -> skip.
- Events: Deribit Christmas expiry 25 Dec (wicks), holiday-thin liquidity. Fed Jan hike priced ~0.87.
- What changes my mind: 4h close < 48,500 -> breakout stalling, cancel long idea. 4h close < 47,300 -> failed breakout, back to range.

## Strategy for this experiment
- No fixed end. Calm and confident: fewer, smarter trades with the 4h/daily trend; default risk 1-1.5% (max 3%), one best idea at a time.
- Edge sources: (1) trend-continuation entries on pullbacks to broken levels, (2) d1-trend shorts at resistance after 4h confirmation, (3) prediction markets with clear edge (2-5%), esp. BTC level markets priced off emotion, (4) carry only if funding persists.
- After 3 perp losses in a row: first trade back at 1% risk, A setups only.

## Active plans
- BTC retest long (entry_order placed 16:51Z, expires 25 Dec ~22:51Z): trigger 49,050, stop 47,850, TP 52,300, 1% risk. Replaced 48,050 order (left behind again). Thesis: confirmed range breakout, buy retest of broken 49-49.5k zone. If filled: after 4h close > 50,500 move stop to ~48,900; after 4h close > 51,000 trail below 4h swing lows. Add (new open) only after 4h close > 52,500 with breadth. Exit early: 4h close < 48,500 or stall 2+ 4h candles after fill. Cancel if 4h closes < 48,500 before fill. Time limit: filled and not > 50,500 by 27 Dec -> scratch. If price runs away (> 51k) without retest, raise trigger to ~50,100 (50k retest).
- Theme "BTC not crashing" (cap 5-6%): 40k-Dec NO 3% (mark 0.958) + 42k-dip Dec21-27 NO 2% (mark 0.967). Hold to resolution. No more BTC-direction prediction bets while the long order is live.

## Watchlist
- BTC runaway: 4h close > 51,000 without retest -> raise limit to ~50,100, stop < 48,900, TP 53,500, 1%.
- BTC failed breakout: 4h close < 47,300 -> short retest 47,800-48,300, stop > 49,100, TP 46,000, 1%.
- ETH relative strength: 4h close > 1,605 may make ETH the better long (one position per idea; pick one).
- Alt funding 20-27% APR: carry only if it persists 2+ days (break-even 0.6/daily%); fade only after blow-off with confirmation.

## Lessons
- 22 Dec: retest short stalled 4 candles then squeezed (-2.10). When a retest trade stalls 2+ 4h candles, scratch.
- 18/20 Dec: range wicks sweep both sides: stops beyond RANGE extremes, smaller size, or no trade.
- Breakouts without alt breadth fail; a breakout day with a huge upper wick is not an A setup (23 Dec 49.5k wick faded to 46.7k in 16h).
- Don't chase extended prints (h1 RSI ~70+): use limit at the broken level; move the limit up when price runs away instead of market-buying.
- Funding spikes on EUR/memes usually one-off: require persistence before carry.
- Stale input (4h+ old) -> no market orders. Engine rejects decisions >45 min old: decide and push fast.
- Best trade (+17.22, 14 Nov): limit at broken level + trail behind 4h structure + TP before round-number support.
- Stops ~40 above round numbers get swept: keep ~150+ beyond levels (BTC).
- Don't short memes with deeply negative funding. Stacking same-theme bets = one bet.
- Git: clone is often detached HEAD: git fetch && git checkout main && git reset --hard origin/main, then commit, pull --rebase, push.
- 4h candle list: last item is IN PROGRESS; second-to-last is the latest close. Engine runs cancel_order before entry_order in one decision.
- Record: 42 trades, 13W/29L, avg win 4.07 / avg loss -2.48, net -18.83. Low win rate -> only A setups, let winners run.
- Touch markets: fair = 2*N(-|ln(K/S)|/(vol*sqrt(T))); close-above: N(ln(S/K)/(vol*sqrt(T))). BTC vol ~50-60%. Crowd overprices BTC dip tails in fear.

## Predictions
- BTC dip to 40k by Dec 31 (1339768) NO, 3% at 0.851; mark 0.958. At 49.8k, 7.5d: fair Yes ~0.03-0.05. Hold to resolution; re-estimate if BTC daily close < 43,000. Resolves 31 Dec.
- BTC dip to 42k Dec 21-27 (7957378) NO, 2% at 0.88; mark 0.967. Fair Yes ~0.01. Hold to resolution; reassess on 4h close < 45,000. Resolves 27 Dec.
- Closed: BTC>46k Dec23 YES won +1.37. BTC-level bets 3/3 + Fed.

## Session log
- 2026-12-24T16:51:00Z | eq 251.27 (1,043.8 PLN) | BTC broke out to 49.8k, 48,050 order left behind -> moved retest long to 49,050, stop 47,850, TP 52,300, 1%. Held 2 NO bets.
- 2026-12-24T12:52:00Z | eq 251.06 (1,043.0 PLN) | BTC 48,446 breakout holding, 47,650 order left behind -> moved retest long to 48,050, stop 47,150, TP 50,600, 1%. Held 2 NO bets.
- 2026-12-24T08:55:30Z | eq 251.00 (1,042.7 PLN) | BTC broke 47.6k range top (47,983) -> entry_order long 47,650 retest, stop 46,850, TP 50,700, 1%.
- 2026-12-24T04:51:30Z | eq 250.63 (1,041.2 PLN) | BTC 47,160 Christmas-eve chop mid-range -> stand aside.
- 2026-12-24T00:50:00Z | eq 250.41 (1,040.2 PLN) | BTC 47,057 holiday chop -> stand aside.
- 2026-12-23T20:52:00Z | eq 250.38 (1,040.2 PLN) | BTC reclaimed 47.26k mid-range -> stand aside. 46k-Dec23 YES won +1.37.
- 2026-12-23T16:51:22Z | eq 249.87 (1,038.0 PLN) | Post-PCE wick to 46,075 -> bought 42k-dip Dec21-27 NO 2%.
- 2026-12-23T12:51:04Z | eq 249.20 (1,035.2 PLN) | BTC coil pre-PCE -> stand aside.
- 2026-12-23T00:51:18Z | eq 248.61 (1,028.0 PLN) | BTC spiked to 49.5k -> bought BTC>46k Dec23 YES 3% at 0.835.
- 2026-12-22T20:52:00Z | eq 248.63 (1,028.1 PLN) | BTC short stopped 46,023 (-2.10). Bought BTC<40k Dec NO 3%.
