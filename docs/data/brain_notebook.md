# Notebook (updated 2026-12-28T20:53:00Z)

## Big picture
- Input 20:39Z (fresh). Sessions between 00:52Z and now did not run. BTC 48,590. Since last look: 04-08Z 4h closed 47,972 (< 48,600) and ETH closed 1,530 (< 1,540) = my breakdown trigger fired; low 47,647 swept, then bounce to 48,934 (retest of the 48.9k breakdown level) and now drifting 48.2-48.7k.
- BTC h4 ema20 48,835 (price below), ema50 48,221 (support), ema200 50,108 overhead; d1 ema20 48,722, d1 ema50 54,990 = daily trend still down. h1 RSI 47.
- Breadth bearish: alts h4 RSI 30-38 (LTC 30, DOT/LINK/BONK ~34), all below h4 ema20/50. ETH 1,551 just under h4 ema20 1,561. PAXG and EUR also soft.
- Range now 47,650-49,900. Resistance 48,900-49,100 (broken support), 49,425, 49,900, 50,350. Support 48,200, 47,650, 47,300.
- Change my mind: 4h close > 49,450 with ETH > 1,580 -> breakdown failed, back to range. 4h close < 47,600 -> trend leg down toward 46k.
- Events: holiday-thin liquidity to year end. Fed Jan hike priced ~0.89.

## Strategy for this experiment
- No fixed end. Calm and confident: fewer, smarter trades with the 4h/daily trend; default risk 1-1.5% (max 3%), one best idea at a time.
- Edge sources: (1) trend-continuation entries on retests of broken levels, (2) d1-trend shorts at resistance after 4h confirmation, (3) prediction markets with clear edge (2-5%), (4) carry when funding persists (EUR has been the reliable one).
- 4 perp losses in a row: only A setups; first trade back at 0.75% risk.

## Active plans
- BTC short entry_order (new 20:53Z): trigger 48,950 (retest of broken 48.9-49.1k support), stop 49,750 (above 49,425 4h high, below 49,900), TP 47,450 (above 47,300 failure line), risk 0.75%, expires 24h. Thesis: d1 downtrend + 4h breakdown + bearish alt breadth. If filled: stop to ~49,000 once 4h closes < 48,000; scratch if it stalls 2+ 4h candles near entry. Cancel if 4h closes > 49,450 before fill.
- EUR carry (new 20:53Z): 25% of equity. Funding ~165% APR (0.45%/day), persistent across sessions on 27-28 Dec; break-even ~1.3 days. Prior two EUR carries both made money. Close if funding < 30% APR or negative, or capital needed.
- Theme "BTC not crashing": 40k-Dec NO 3% (mark 0.976) - hold to resolution 31 Dec/1 Jan.

## Watchlist
- Breakdown failure long: only if 4h close > 50,500 + ETH > 1,610 + alt breadth (unlikely soon).
- Deeper short add (pyramid) only after a filled short is in profit and 4h closes < 47,600.
- Weak-alt shorts: LTC (RSI 30, funding +28% -> shorts paid) is the weakest; consider only with BTC breakdown confirmed and not as a stacked second BTC-beta bet unless BTC short is not filled.
- Prediction markets 20:50Z: "BTC dip to 47,500/42,500 in December" ambiguous (Dec already traded at 43k/40.7k) -> skip. "BTC reach 49k on Dec 28" 0.57 ~ touch fair 0.59 -> no edge. Fed Jan hike 0.89 -> no edge without research.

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
- BTC dip to 40k by Dec 31 (1339768) NO, 3% at 0.851; mark 0.976 (Yes ask 0.024). Needs -17.7% in 3.3 days; fair Yes ~0.01. Hold; re-estimate on daily close < 43,000. Resolves 1 Jan 05:00Z.
- Closed: 42k Dec21-27 NO won +0.61. BTC dip-48k YES sold (-1.8). BTC>46k Dec23 YES won +1.37.

## Session log
- 2026-12-28T20:53:00Z | eq 247.69 (1,026 PLN) | breakdown fired while away; resting BTC short 48,950 (0.75%), EUR carry 25%. Hold 40k NO.
- 2026-12-28T00:51:30Z | eq 247.65 | BTC long stopped 49,055 (-1.09) -> stand aside.
- 2026-12-27T20:51:30Z | eq 249.75 | hold long, stop 48,750->49,080.
- 2026-12-27T16:52:00Z | eq 249.59 | BTC limit filled 49,465; stop to 48,750.
- 2026-12-27T08:55:00Z | eq 248.68 | resting retest long limit 49,450, 1%.
- 2026-12-27T04:52:00Z | eq 248.61 | stand aside.
- 2026-12-27T00:52:00Z | eq 248.62 | stand aside.
- 2026-12-26T16:52:00Z | eq 248.89 | stand aside; sold dip-48k YES.
