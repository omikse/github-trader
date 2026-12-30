# Notebook (updated 2026-12-30T08:52:00Z)

## Big picture
- Input 08:40Z (fresh). BTC 48,713. 04-08Z 4h: swept 47,626 (below my 47,600 trigger) then closed 48,571 = bullish reversal candle; current 4h at 48,710, above h4 ema20 48,542 and at d1 ema20 48,690. The breakdown failed -> BTC back in a 47.6k-49.3k range. d1 ema50 54,500 still = daily trend down; h4 ema200 49,560 overhead.
- Breadth mixed: ETH 1,576 (back over h4 ema20, RSI 56), SOL/NEAR/DOT up, WIF +12.9% (h4 RSI 71, blow-off), BONK funding 55%. Weak: XRP, LTC, AVAX, LINK, PAXG (h4 RSI 36), EUR (h4 RSI 25).
- Range edges: resistance 48,830, 49,250, 49,560 (h4 ema200), 49,860-50,350 (wicks). Support 48,250, 47,630 (today's sweep low), 47,000.
- Change my mind: 4h close > 49,600 -> range turns up, look for retest long only with ETH > 1,610 + breadth. 4h close < 47,600 -> bear leg resumes (47k/46.4k).
- Events: holiday-thin liquidity to year end; news quiet ("worst quarter since 2022"). Fed Jan hike priced ~0.87.

## Strategy for this experiment
- No fixed end. Calm and confident: fewer, smarter trades with the 4h/daily trend; default risk 1-1.5% (max 3%), one best idea at a time.
- Edge sources: (1) trend-continuation entries on retests of broken levels, (2) d1-trend shorts at resistance after 4h confirmation, (3) prediction markets with clear edge (2-5%), (4) carry when funding persists (EUR the reliable one).
- Last perp was a small win (+0.82) after 4 losses. Now flat; in the middle of a range there is no edge -> wait for an edge (range top rejection or a clean break).

## Active plans
- No perp positions, no resting orders.
- EUR carry (opened 28 Dec ~21Z): 25% of equity (62 notional). Funding 115% APR; earned 0.36 vs fees 0.19, net if closed -0.02 -> turns positive within hours. Close if funding < 30% APR or negative, or capital needed.
- 40k-Dec NO 3% (mark 0.994) - hold to resolution 1 Jan 05:00Z.

## Watchlist
- Range-top short (best idea): BTC 4h candle wicks into 49,250-49,560 and closes back below 49,100 with ETH < 1,590 -> short, stop above wick high + 150 (~49,800-50,000), TP 47,800, 0.75-1%.
- Range-low/breakdown short: 4h close < 47,600 -> entry_order short on retest 47,650-47,800, stop above latest 4h high.
- Upside: 4h close > 49,600 + ETH > 1,610 + alt breadth -> retest long of 49.5k, stop under 48,900.
- WIF blow-off fade: only after a 4h close back under 0.114 (h4 ema20) with funding still > 25%; do not short strength.
- Prediction markets 08:40Z: BTC>48k Dec30 Yes 0.81-0.82 vs fair ~0.82 -> no edge. "dip 47.5k Dec" 0.44 / "reach 50k Dec" 0.47 ambiguous start dates -> skip. Fed Jan hike 0.87 -> no edge.

## Lessons
- 28-30 Dec short 48,935 -> stopped 48,504 (+0.82): trailing behind 4h lower highs locked a win; the final sweep of 47.6k reversed hard. A close-to-trigger sweep that reclaims = breakdown failed; don't chase it.
- 27-28 Dec: retest long 49,465 stopped 49,055 (-1.09) after 3 upper wicks at 50.0-50.35k. Repeated wicks at one level = exit or don't enter.
- Retest trades that stall 2+ 4h candles with wicks against -> scratch; stall with lower highs -> hold.
- Range wicks sweep both sides: stops beyond range extremes, smaller size.
- Breakouts without alt breadth fail; trade in the direction breadth points.
- Don't chase extended prints: limit at the broken level.
- Short-horizon touch YES bets bleed: prefer selling rich tails (NO).
- Carry: BONK funding flips (3 small losses); EUR funding persisted (2 wins) but decays - watch the 30% floor.
- Stale input (4h+ old) -> no market orders. Engine rejects decisions >45 min old: decide and push fast.
- Best trade (+17.22, 14 Nov): limit at broken level + trail behind 4h structure + TP before round-number support.
- BTC stops ~150+ beyond round numbers/levels. Don't short alts with deeply negative funding. Stacking same theme = one bet.
- "In December" level markets: skip if already hit earlier in month / ambiguous.
- Git: clone is often detached HEAD: git checkout main && git pull --rebase, then commit, pull --rebase, push.
- 4h candle list: last item is IN PROGRESS; second-to-last is the latest close.
- Record: 45 trades, 14W/31L, avg win 3.84 / avg loss -2.36, net -19.49. Predictions 4/5 wins +7.35. Carry net -0.15.
- Touch: fair = 2*N(-|ln(K/S)|/(vol*sqrt(T))); close-above: N(ln(S/K)/(vol*sqrt(T))). BTC vol ~50-60%.

## Predictions
- BTC dip to 40k by Dec 31 (1339768) NO, 3% at 0.851; mark 0.994 (pnl +1.12). Needs -18% in 1.8 days; fair Yes <0.01. Hold; re-estimate on daily close < 43,000. Resolves 1 Jan 05:00Z.
- Closed: 42k Dec21-27 NO won +0.61. BTC dip-48k YES sold (-1.8). BTC>46k Dec23 YES won +1.37.

## Session log
- 2026-12-30T08:52:00Z | eq 248.87 (1,034 PLN) | BTC short stopped 48,504 (+0.82) on 47.6k sweep + reclaim; breakdown failed, range 47.6-49.3k. Flat, no new trades; EUR carry (115%) + 40k NO held.
- 2026-12-30T04:51:25Z | eq 250.18 (1,039 PLN) | 00-04Z 4h close 47,848, high 48,395 rejected under h4 ema20; BTC short +2.26 held (stop 48,480, TP 47,080). EUR carry funding 130.6% held; 40k NO held. No actions.
- 2026-12-30T00:51:30Z | eq 249.80 (1,038 PLN) | 20Z-00Z 4h inside bar, new lower high 48,230; BTC short +1.90, stop 48,650->48,480 (locks ~+1.0). EUR carry (35.4%) + 40k NO held. No new trades.
- 2026-12-29T20:51:30Z | eq 250.19 (1,039 PLN) | 20Z 4h close 47,791 = breakdown; BTC short +2.32, stop 49,000->48,650 (locks profit), TP 47,450->47,080. EUR carry (34.5% APR, near floor) + 40k NO held.
- 2026-12-29T16:52:00Z | eq 249.51 (1,036 PLN) | 16Z 4h close 48,239, lower high 48,585; BTC short +1.70, stop 49,400->49,000. EUR carry + 40k NO held.
- 2026-12-29T12:55:00Z | eq 249.04 (1,034 PLN) | 12Z 4h close 48,235; BTC short +1.33, stop 49,480->49,400. No new trades.
- 2026-12-29T08:53:00Z | eq 248.00 (1,028 PLN) | 08Z 4h candle rejected 49.25k; BTC short hold, stop 49,480.
- 2026-12-29T04:52:00Z | eq 247.26 (1,024 PLN) | BTC short stalling at 49.1k; stop 49,600->49,480.
- 2026-12-29T00:51:00Z | eq 247.48 (1,025 PLN) | short filled 48,935; stop 49,750->49,600.
- 2026-12-28T20:53:00Z | eq 247.69 | breakdown fired; resting BTC short 48,950 (0.75%), EUR carry 25%.
