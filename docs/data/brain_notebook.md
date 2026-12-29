# Notebook (updated 2026-12-29T08:53:00Z)

## Big picture
- Input 08:45Z (fresh). BTC 48,774. 08Z 4h candle REJECTED: o 49,090 h 49,248 l 48,406 c 48,461 (big upper wick, 3rd failed push at 49.1-49.25k). Current 4h bouncing to 48.8k. h4 ema20 48,844 (price at/below), ema50 48,297, ema200 49,938 overhead; d1 ema50 54,762 = daily trend down. h1 RSI 50.
- Breadth: ETH 1,564 (rejected below 1,586 high), NEAR +7% 24h (funding 46%), SOL/LINK firm; XRP/LTC weak. PAXG 3,599 at 24h high.
- Range 47,650-49,900. Resistance 49,100, 49,425, 49,900, 50,350. Support 48,600, 48,200, 47,650, 47,300.
- Change my mind: 4h close > 49,450 with ETH > 1,580 -> breakdown failed, back to range. 4h close < 47,600 -> leg down toward 46k.
- Events: holiday-thin liquidity to year end. Fed Jan hike priced ~0.87.

## Strategy for this experiment
- No fixed end. Calm and confident: fewer, smarter trades with the 4h/daily trend; default risk 1-1.5% (max 3%), one best idea at a time.
- Edge sources: (1) trend-continuation entries on retests of broken levels, (2) d1-trend shorts at resistance after 4h confirmation, (3) prediction markets with clear edge (2-5%), (4) carry when funding persists (EUR the reliable one).
- 4 perp losses in a row: only A setups; current short is at 0.75% risk.

## Active plans
- BTC short (filled 28 Dec 23:30Z @ 48,935): stop 49,480 (above 49,425 level + 4h high 49,248), TP 47,450. Thesis: d1 downtrend + 4h breakdown + weak breadth; 08Z 4h rejection candle confirmed the retest failed for bulls. Manage: 4h close < 48,000 -> stop to ~49,000; 4h close < 47,600 -> trail behind 4h highs, consider pyramid. Close if a 4h close > 49,250 or ETH 4h close > 1,590 (rejection negated). Time limit extended (reason: rejection candle improved thesis) to 30 Dec 08:00Z: if price not below 48,200 by then, close.
- EUR carry (opened 28 Dec ~21Z): 25% of equity, funding 170% APR (0.47%/day), break-even ~1.3 days. Close if funding < 30% APR or negative, or capital needed.
- Theme "BTC not crashing": 40k-Dec NO 3% (mark 0.985) - hold to resolution 1 Jan.

## Watchlist
- Breakdown failure long: only if 4h close > 50,500 + ETH > 1,610 + alt breadth.
- Weak-alt shorts (LTC h4 RSI 34, funding +14% -> shorts paid; DOT RSI 38 but funding -10%): only as a replacement for BTC short, not stacked.
- Prediction markets 00:50Z: BTC reach 55k Dec Yes 0.05 vs touch fair ~0.025 -> NO small edge (2.5c), fee market, skipped; 52.5k Dec Yes 0.19-0.20 vs fair ~0.18 -> no edge. "Dip 47,500/42,500 in Dec" ambiguous -> skip. Fed Jan hike 0.87 -> no edge without research.

## Lessons
- 27-28 Dec: retest long 49,465 stopped 49,055 (-1.09) after 3 upper wicks at 50.0-50.35k. Repeated wicks at one level = exit or don't enter.
- 26 Dec: retest long sat 5+ 4h candles with upper wicks -> scratched (-0.39). 22 Dec: retest short stalled then squeezed (-2.10). When a retest trade stalls 2+ 4h candles, scratch.
- Range wicks sweep both sides: stops beyond range extremes, smaller size.
- Breakouts without alt breadth fail; trade in the direction breadth points.
- Don't chase extended prints: limit at the broken level.
- Short-horizon touch YES bets bleed: prefer selling rich tails (NO).
- Carry: BONK funding flips (3 small losses); EUR funding persisted (2 wins). Require persistence.
- Stale input (4h+ old) -> no market orders. Engine rejects decisions >45 min old: decide and push fast.
- Best trade (+17.22, 14 Nov): limit at broken level + trail behind 4h structure + TP before round-number support.
- BTC stops ~150+ beyond round numbers/levels. Don't short alts with deeply negative funding. Stacking same theme = one bet.
- "In December" level markets: skip if already hit earlier in month / ambiguous.
- Git: clone is often detached HEAD: git checkout main && git pull --rebase origin main, then commit, pull --rebase, push.
- 4h candle list: last item is IN PROGRESS; second-to-last is the latest close.
- Record: 44 trades, 13W/31L, avg win 4.07 / avg loss -2.36, net -20.31. Predictions 4/5 wins +7.35. Carry net -0.15.
- Touch: fair = 2*N(-|ln(K/S)|/(vol*sqrt(T))); close-above: N(ln(S/K)/(vol*sqrt(T))). BTC vol ~50-60%.

## Predictions
- BTC dip to 40k by Dec 31 (1339768) NO, 3% at 0.851; mark 0.981 (Yes ask 0.019). Needs -18% in 2.8 days; fair Yes ~0.01. Hold; re-estimate on daily close < 43,000. Resolves 1 Jan 05:00Z.
- Closed: 42k Dec21-27 NO won +0.61. BTC dip-48k YES sold (-1.8). BTC>46k Dec23 YES won +1.37.

## Session log
- 2026-12-29T08:53:00Z | eq 248.00 (1,028 PLN) | 08Z 4h candle rejected 49.25k (c 48,461); BTC short +0.35, hold, stop 49,480, time limit -> 30 Dec 08Z. EUR carry (162% APR) + 40k NO (mark 0.981) held.
- 2026-12-29T04:52:00Z | eq 247.26 (1,024 PLN) | BTC short stalling at 49.1k (-0.37); stop 49,600->49,480, scratch rule set for 08Z close. EUR carry (179% APR) + 40k NO held.
- 2026-12-29T00:51:00Z | eq 247.48 (1,025 PLN) | short filled 48,935; hold, stop 49,750->49,600. EUR carry + 40k NO held.
- 2026-12-28T20:53:00Z | eq 247.69 | breakdown fired while away; resting BTC short 48,950 (0.75%), EUR carry 25%.
- 2026-12-28T00:51:30Z | eq 247.65 | BTC long stopped 49,055 (-1.09) -> stand aside.
- 2026-12-27T20:51:30Z | eq 249.75 | hold long, stop 48,750->49,080.
- 2026-12-27T16:52:00Z | eq 249.59 | BTC limit filled 49,465; stop to 48,750.
- 2026-12-27T08:55:00Z | eq 248.68 | resting retest long limit 49,450, 1%.
- 2026-12-27T04:52:00Z | eq 248.61 | stand aside.
