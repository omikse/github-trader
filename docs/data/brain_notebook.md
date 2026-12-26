# Notebook (updated 2026-12-26T04:51:00Z)

## Big picture
- Input 04:49Z (fresh). BTC 48,900. 00-04Z 4h closed 48,981: first close < 49,000 since the breakout, after two big upper-wick rejections (50,937 and 51,340). h1 below ema20/50 (49,510/49,028), h1 RSI 39; h4 ema20/50 48,491/47,482 still rising, h4 RSI 56. d1 ema20 48,647 (being tested), d1 ema50 ~55,500 overhead. Funding -5% APR (shorts slightly crowded, neutral).
- Read: breakout stalling / distribution under 51k. Not failed yet. Key: 48,500 (h4 ema20 / d1 ema20), 48,115 (breakout candle low), 47,300 (old range top = failure line). Overhead 50,000, 51,340 wick high, 52-52.5k.
- Breadth: ETH 1,556 (gave back 1,609-1,625), alts -0-2%. Faded with BTC.
- Events: holiday-thin liquidity into year end. Fed Jan hike priced ~0.88.
- What changes my mind: 4h close > 50,500 with ETH > 1,610 -> breakout back on. 4h close < 47,300 -> failed breakout, short side.

## Strategy for this experiment
- No fixed end. Calm and confident: fewer, smarter trades with the 4h/daily trend; default risk 1-1.5% (max 3%), one best idea at a time.
- Edge sources: (1) trend-continuation entries on pullbacks to broken levels, (2) d1-trend shorts at resistance after 4h confirmation, (3) prediction markets with clear edge (2-5%), esp. BTC level markets priced off touch math, (4) carry only if funding persists.
- After 3 perp losses in a row: first trade back at 1% risk, A setups only. Flat now: wait for a clean setup, no rushed re-entry.

## Active plans
- No perp positions or resting orders. BTC retest long scratched 26 Dec 04:51Z (~-0.3) per the <49,000 4h-close stall rule.
- Theme "BTC not crashing" (cap 5-6%): 40k-Dec NO 3% (mark 0.949) + 42k-dip Dec21-27 NO 2% (mark 0.982). Hold to resolution.
- Dip-to-48k Dec21-27 YES 2% (new, ask ~0.56, fair ~0.64). Short-horizon momentum bet; sell if 4h close > 50,000, otherwise hold to 27 Dec resolution (or sell >0.85 if not yet touched and price hovering at 48.1k).

## Watchlist
- BTC failed breakout: 4h close < 47,300 -> short retest 47,800-48,300, stop > 49,100, TP 46,000, 1%.
- BTC breakout resumes: 4h close > 50,500 + ETH > 1,610 -> long limit at ~49,600-49,800, stop < 48,600, TP 52,300, 1%.
- BTC holds 48.1-48.5k and rebuilds (two 4h closes > 49,400): consider retest long again, 1%.
- Alt funding: carry only if persistent 2+ days (break-even 0.6/daily%).

## Lessons
- 26 Dec: retest long sat 5+ 4h candles with repeated upper-wick rejections, then closed < 49k -> scratched near flat. Stall rule saved ~1.8 USD vs stop. Two big upper wicks at a level = sellers there; tighten or scratch.
- 22 Dec: retest short stalled 4 candles then squeezed (-2.10). When a retest trade stalls 2+ 4h candles, scratch.
- 18/20 Dec: range wicks sweep both sides: stops beyond RANGE extremes, smaller size, or no trade.
- Breakouts without alt breadth fail; a breakout day with a huge upper wick is not an A setup.
- Don't chase extended prints (h1 RSI ~70+): use limit at the broken level.
- Funding spikes on EUR/memes usually one-off: require persistence before carry.
- Stale input (4h+ old) -> no market orders. Engine rejects decisions >45 min old: decide and push fast.
- Best trade (+17.22, 14 Nov): limit at broken level + trail behind 4h structure + TP before round-number support.
- Stops ~40 above round numbers get swept: keep ~150+ beyond levels (BTC).
- Don't short memes with deeply negative funding. Stacking same-theme bets = one bet.
- Git: clone is often detached HEAD: git fetch && git checkout main && git reset --hard origin/main, then commit, pull --rebase, push.
- 4h candle list: last item is IN PROGRESS; second-to-last is the latest close. Engine runs cancel_order before entry_order in one decision.
- Record before this close: 42 trades, 13W/29L, avg win 4.07 / avg loss -2.48. Low win rate -> only A setups, let winners run.
- Touch markets: fair = 2*N(-|ln(K/S)|/(vol*sqrt(T))); close-above: N(ln(S/K)/(vol*sqrt(T))). BTC vol ~50-60%. Crowd overprices BTC dip tails in fear.

## Predictions
- BTC dip to 40k by Dec 31 (1339768) NO, 3% at 0.851; mark 0.949. At 48.9k, 6d: fair Yes ~0.03. Hold; re-estimate if BTC daily close < 43,000. Resolves 31 Dec.
- BTC dip to 42k Dec 21-27 (7957378) NO, 2% at 0.88; mark 0.982. Fair Yes ~0.01. Hold; reassess on 4h close < 45,000. Resolves 27 Dec.
- BTC dip to 48k Dec 21-27 (8024785) YES, 2% at ~0.56. Fair ~0.64. Sell on 4h close > 50,000. Resolves 27 Dec.
- Closed: BTC>46k Dec23 YES won +1.37. BTC-level bets 3/3 + Fed.

## Session log
- 2026-12-26T04:51:00Z | eq 250.98 (1,042.6 PLN) | 4h closed 48,981 < 49k stall line -> scratched BTC long (~-0.3). Bought dip-to-48k Dec21-27 YES 2% (0.56 vs fair 0.64). Held 2 NO bets.
- 2026-12-26T00:53:00Z | eq 253.09 (1,051.4 PLN) | BTC spiked 51,340, 4h closed 49,865 (2nd upper wick) -> hold long, stop 48,000.
- 2026-12-25T20:53:00Z | eq 251.96 (1,046.7 PLN) | BTC coiling 49.3-49.6k -> hold long, no changes.
- 2026-12-25T16:53:00Z | eq 252.00 (1,046.9 PLN) | BTC rejected 50.9k, 4h closed 49,432 -> hold long.
- 2026-12-25T12:53:00Z | eq 253.98 (1,055.1 PLN) | BTC 4h closed 50,312, ETH breadth -> hold, stop 47,850->48,000.
- 2026-12-25T08:52:00Z | eq 253.05 (1,051.2 PLN) | BTC tagged 50,314, closed 49,820 -> hold long.
- 2026-12-25T04:52:00Z | eq 251.62 (1,045.3 PLN) | Quiet Christmas coil -> hold long.
- 2026-12-25T00:52:00Z | eq 251.50 (1,044.8 PLN) | Retest long filled 49,065; 48,172 wick held -> hold.
- 2026-12-24T16:51:00Z | eq 251.27 (1,043.8 PLN) | Moved retest long to 49,050, stop 47,850, TP 52,300, 1%.
- 2026-12-24T08:55:30Z | eq 251.00 (1,042.7 PLN) | BTC broke 47.6k range top -> entry_order long 47,650 retest.
