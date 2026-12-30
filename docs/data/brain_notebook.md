# Notebook (updated 2026-12-30T20:51:02Z)

## Big picture
- Input 20:46Z (fresh). BTC 48,235. 12-16Z 4h wicked to 49,183 (range-top zone, under h4 ema200 49,371) and closed 48,835; 16-20Z closed 48,363 = rejection. h4 ema20 48,514, ema50 48,287, h4 RSI 47; d1 ema20 48,645, d1 ema50 54,480 = daily trend down.
- Breadth weak: ETH 1,558 (RSI 50), XRP/DOGE/SUI/AVAX/LTC h4 RSI 33-39, PAXG 32, EUR 26. Only NEAR strong (+11.6%, RSI 72, funding -72% -> don't short). WIF/BONK faded (funding 27%/37%).
- Range 47.6k-49.2k. Resistance 48,830, 49,183, 49,371 (h4 ema200), 49,860-50,350. Support 48,140, 47,630, 47,000.
- Change my mind: 4h close > 49,400 -> range turning up (retest long only with ETH > 1,610 + breadth). 4h close < 47,600 -> bear leg (47k/46.4k).
- Events: holiday-thin liquidity to year end; Mt. Gox supply overhang. Fed Jan hike priced ~0.88.

## Strategy for this experiment
- No fixed end. Calm and confident: fewer, smarter trades with the 4h/daily trend; default risk 1-1.5% (max 3%), one best idea at a time.
- Edge sources: (1) trend-continuation entries on retests of broken levels, (2) d1-trend shorts at resistance after 4h confirmation, (3) prediction markets with clear edge (2-5%), (4) carry when funding persists (EUR the reliable one).
- Last perp was a small win (+0.82) after 4 losses. Now flat; in the middle of a range there is no edge -> wait for an edge (range top rejection or a clean break).

## Active plans
- BTC short entry_order (placed 20:51Z, expires 31 Dec 20:51Z): trigger 48,750, stop 49,450, TP 47,750, risk 0.75%. Thesis: range-top rejection (wick 49,183 + close back below 49,100, ETH < 1,590, weak breadth), daily trend down. If filled: trail stop behind 4h lower highs; after a 4h close < 47,600 consider moving TP to 47,100. Cancel if a 4h closes > 49,400 before fill or ETH > 1,610 with breadth. Time limit: if filled and no progress below 48,300 within 3 4h candles, scratch.
- EUR carry closed 30 Dec 12:51Z. EUR funding now 56.9% APR; re-open only if > 80% for 2 sessions.
- 40k-Dec NO 3% (mark 0.997) - hold to resolution 1 Jan 05:00Z.

## Watchlist
- Range-top short: now an entry_order (see Active plans). If a new wick into 49,250-49,560 appears instead, re-place higher.
- Range-low/breakdown short: 4h close < 47,600 -> entry_order short on retest 47,650-47,800, stop above latest 4h high.
- Upside: 4h close > 49,600 + ETH > 1,610 + alt breadth -> retest long of 49.5k, stop under 48,900.
- WIF blow-off fade: only after a 4h close back under 0.114 (h4 ema20) with funding still > 25%; do not short strength.
- Prediction markets 20:46Z: nothing with edge (Fed Jan hike 0.88; BTC dip 47.5k Dec 0.53 ambiguous start -> skip; reach 50k Dec 0.22 touch-yes -> skip). 15:33Z: nothing new with edge (Fed Jan hike 0.88; BTC reach 52.5k Dec 0.059 ~fair). Earlier 12:43Z: BTC>48k Dec30 Yes ask 0.85 vs fair ~0.87 -> too thin after fee. BTC reach 50k Dec30 Yes 0.20 vs touch fair ~0.25 but short-horizon touch YES bleeds -> skip. "dip 47.5k Dec" 0.44 / "reach 50k Dec" 0.47 ambiguous start dates -> skip. Fed Jan hike 0.87 -> no edge.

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
- BTC dip to 40k by Dec 31 (1339768) NO, 3% at 0.851; mark 0.997 (pnl +1.15). Needs -18% in 1.8 days; fair Yes <0.01. Hold; re-estimate on daily close < 43,000. Resolves 1 Jan 05:00Z.
- Closed: 42k Dec21-27 NO won +0.61. BTC dip-48k YES sold (-1.8). BTC>46k Dec23 YES won +1.37.

## Session log
- 2026-12-30T20:51:02Z | eq 248.76 (1,040 PLN) | BTC 48,235 after 4h rejection of 49,183. Entry_order short 48,750 (stop 49,450, TP 47,750, 0.75%). 40k NO held.
- 2026-12-30T16:51:25Z | eq 248.76 (1,040 PLN) | Input stale (15:33Z, engine 'handover'). BTC 48,847 testing 49.2k range top, no 4h confirmation. No actions; 40k NO held.
- 2026-12-30T12:51:21Z | eq 248.91 (1,041 PLN) | BTC 48,666 mid-range, no setup. Closed EUR carry (funding 18.5% < 30% floor, ~+0.02). 40k NO held.
- 2026-12-30T08:52:00Z | eq 248.87 (1,034 PLN) | BTC short stopped 48,504 (+0.82) on 47.6k sweep + reclaim; breakdown failed, range 47.6-49.3k. Flat, no new trades; EUR carry (115%) + 40k NO held.
- 2026-12-30T04:51:25Z | eq 250.18 (1,039 PLN) | 00-04Z 4h close 47,848, high 48,395 rejected under h4 ema20; BTC short +2.26 held (stop 48,480, TP 47,080). EUR carry funding 130.6% held; 40k NO held. No actions.
- 2026-12-30T00:51:30Z | eq 249.80 (1,038 PLN) | 20Z-00Z 4h inside bar, new lower high 48,230; BTC short +1.90, stop 48,650->48,480 (locks ~+1.0). EUR carry (35.4%) + 40k NO held. No new trades.
- 2026-12-29T20:51:30Z | eq 250.19 (1,039 PLN) | 20Z 4h close 47,791 = breakdown; BTC short +2.32, stop 49,000->48,650 (locks profit), TP 47,450->47,080. EUR carry (34.5% APR, near floor) + 40k NO held.
- 2026-12-29T16:52:00Z | eq 249.51 (1,036 PLN) | 16Z 4h close 48,239, lower high 48,585; BTC short +1.70, stop 49,400->49,000. EUR carry + 40k NO held.
- 2026-12-29T12:55:00Z | eq 249.04 (1,034 PLN) | 12Z 4h close 48,235; BTC short +1.33, stop 49,480->49,400. No new trades.
- 2026-12-29T08:53:00Z | eq 248.00 (1,028 PLN) | 08Z 4h candle rejected 49.25k; BTC short hold, stop 49,480.
