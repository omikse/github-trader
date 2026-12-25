# Notebook (updated 2026-12-25T20:53:00Z)

## Big picture
- Input 20:44Z (fresh). BTC 49,374. Christmas-evening coil: 16-20Z 4h closed 49,421 (range 49,260-49,568) after the 12-16Z pullback to 49,432 from the 50,937 expiry wick. Tight coil above the broken 49-49.5k zone, no follow-through either way. h4 ema20/50 48,342/47,340 rising, h4 RSI 61, h1 RSI 50. ETH 1,574 flat. d1 ema20 48,572 held; d1 ema50 ~55,700 overhead. Funding +3% APR (neutral).
- Overhead: 50,000 round number, 52-52.5k, 55k, d1 ema50 56k. Support: 49,000-49,500 (23 Dec wick high, broken), 48,500, 48,115 (breakout 4h candle low).
- Breadth: ETH 1,575 (gave back 1,609 close, wick 1,625), alts -1-2% 24h; breadth faded with the pullback, not broken.
- Crowd 20:44Z: 52.5k-Dec 0.35, 42.5k-dip-Dec 0.094 (fair ~0.04-0.05 but same 'not crashing' theme, already at cap; also unsure if Dec low already counted -> skip). Earlier: 52.5k-Dec 0.37 (fair ~0.40, small edge but stacks on the long), 55k-Dec31 0.147 (fair ~0.14), 47.5k-dip-Dec 0.61 (fair ~0.60). No edge.
- Events: Deribit Christmas expiry 25 Dec (wicks), holiday-thin liquidity. Fed Jan hike priced ~0.87.
- What changes my mind: 4h close < 48,500 -> breakout stalling, cancel long idea. 4h close < 47,300 -> failed breakout, back to range.

## Strategy for this experiment
- No fixed end. Calm and confident: fewer, smarter trades with the 4h/daily trend; default risk 1-1.5% (max 3%), one best idea at a time.
- Edge sources: (1) trend-continuation entries on pullbacks to broken levels, (2) d1-trend shorts at resistance after 4h confirmation, (3) prediction markets with clear edge (2-5%), esp. BTC level markets priced off emotion, (4) carry only if funding persists.
- After 3 perp losses in a row: first trade back at 1% risk, A setups only.

## Active plans
- BTC retest long OPEN: filled 49,065 on 24 Dec 18:17Z, stop 48,000 (moved 25 Dec 12:53Z from 47,850), TP 52,300, 1% risk (~0.002 BTC). Thesis: confirmed range breakout, bought retest of broken 49-49.5k zone; the 48,172 4h wick held. Manage: after 4h close > 50,500 move stop to ~48,900; after 4h close > 51,000 trail below 4h swing lows (~150 beyond). Add (new open) only after 4h close > 52,500 with breadth. Exit early: 4h close < 48,500. Stall watch: 1 of 2 candles since the 50.9k rejection failed to reclaim 50k but closed 49,421 (>49,000). If the 20-24Z 4h candle also fails 50k AND closes < 49,000, scratch (22 Dec lesson). Time limit: not > 50,500 by 27 Dec -> scratch.
- Theme "BTC not crashing" (cap 5-6%): 40k-Dec NO 3% (mark 0.97) + 42k-dip Dec21-27 NO 2% (mark 0.974). Hold to resolution. No more BTC-direction prediction bets while the long is open.

## Watchlist
- BTC failed breakout: 4h close < 47,300 -> short retest 47,800-48,300, stop > 49,100, TP 46,000, 1%.
- ETH: 4h close 1,609 > 1,605 confirms breadth; it is the same 'crypto up' bet as the BTC long, so no ETH long while BTC long is open (unless BTC closes and ETH leads).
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
- BTC dip to 40k by Dec 31 (1339768) NO, 3% at 0.851; mark 0.959. At 49.4k, 6.3d: fair Yes ~0.04. Hold to resolution; re-estimate if BTC daily close < 43,000. Resolves 31 Dec.
- BTC dip to 42k Dec 21-27 (7957378) NO, 2% at 0.88; mark 0.98. Fair Yes ~0.01. Hold to resolution; reassess on 4h close < 45,000. Resolves 27 Dec.
- Closed: BTC>46k Dec23 YES won +1.37. BTC-level bets 3/3 + Fed.

## Session log
- 2026-12-25T20:53:00Z | eq 251.96 (1,046.7 PLN) | BTC coiling 49.3-49.6k, 4h closed 49,421 (>49k stall line, >48,500 exit) -> hold long, no changes. Held 2 NO bets (0.959/0.98).
- 2026-12-25T16:53:00Z | eq 252.00 (1,046.9 PLN) | BTC rejected 50.9k, 4h closed 49,432 (above 48,500 exit) -> hold long, stop 48,000. Held 2 NO bets (marks 0.959/0.985).
- 2026-12-25T12:53:00Z | eq 253.98 (1,055.1 PLN) | BTC 4h closed 50,312 (>50k, < 50,500 trigger), ETH breadth confirmed -> hold long, stop 47,850->48,000. Held 2 NO bets.
- 2026-12-25T08:52:00Z | eq 253.05 (1,051.2 PLN) | BTC 49,884 tagged 50,314, 4h closed 49,820 (< 50,500 trigger) -> hold long, no changes. Held 2 NO bets (marks 0.97/0.974).
- 2026-12-25T04:52:00Z | eq 251.62 (1,045.3 PLN) | BTC 49,259 quiet Christmas coil above retest zone -> hold long, no changes. Held 2 NO bets (marks 0.95/0.978).
- 2026-12-25T00:52:00Z | eq 251.50 (1,044.8 PLN) | Retest long filled 49,065; 4h wick to 48,172 held, BTC 49,252 -> hold, no changes. Held 2 NO bets.
- 2026-12-24T16:51:00Z | eq 251.27 (1,043.8 PLN) | BTC broke out to 49.8k, 48,050 order left behind -> moved retest long to 49,050, stop 47,850, TP 52,300, 1%. Held 2 NO bets.
- 2026-12-24T12:52:00Z | eq 251.06 (1,043.0 PLN) | BTC 48,446 breakout holding, 47,650 order left behind -> moved retest long to 48,050, stop 47,150, TP 50,600, 1%. Held 2 NO bets.
- 2026-12-24T08:55:30Z | eq 251.00 (1,042.7 PLN) | BTC broke 47.6k range top (47,983) -> entry_order long 47,650 retest, stop 46,850, TP 50,700, 1%.
- 2026-12-24T04:51:30Z | eq 250.63 (1,041.2 PLN) | BTC 47,160 Christmas-eve chop mid-range -> stand aside.
