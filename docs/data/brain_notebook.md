# Notebook (updated 2026-12-31T00:51:14Z)

## Big picture
- Input 00:41Z (fresh). BTC 50,815, high 51,000. Range 47.6-49.2k BROKE UP: 20Z-00Z 4h closed 49,944 (+3.3%) above h4 ema200 49,335; h4 RSI 67, h1 RSI 77 (extended). d1 ema20 49,000 reclaimed; d1 ema50 54,400 still above = daily trend not yet up.
- Breadth confirms: ETH 1,623 (>1,610), all alts green 24h (ADA/LINK/DOT/AVAX +4-5%, NEAR +10%). PAXG/EUR flat.
- Levels: support 50,000-50,150 (round + broken prior wicks), 49,335 (h4 ema200), 49,183 (old range top). Resistance 51,000, 52,500, 54,400 (d1 ema50).
- Change my mind: 4h close < 49,400 -> breakout failed, back to range (47.6-49.2k), look for shorts again only after 4h confirmation.
- Events: holiday-thin liquidity through New Year; "Santa rally" narrative. Fed Jan hike priced ~0.88.

## Strategy for this experiment
- No fixed end. Calm and confident: fewer, smarter trades with the 4h/daily trend; default risk 1-1.5% (max 3%), one best idea at a time.
- Edge sources: (1) breakout-retest / trend-continuation entries at broken levels, (2) d1-trend shorts at resistance after 4h confirmation, (3) prediction markets with clear edge (2-5%), esp. selling rich short-horizon tails, (4) carry when funding persists.
- Last perp lost (-1.96, range-top short run over by breakout). Not two losses in a row (prior was +0.82), but keep size modest (1%).

## Active plans
- BTC long entry_order (placed 00:51Z, expires 1 Jan 00:51Z): trigger 50,100, stop 49,300, TP 52,300, risk 1%. Thesis: breakout retest of 50k with breadth. If filled: trail stop to ~49,800 after a 4h close > 51,000; then behind 4h higher lows. Cancel if 4h closes < 49,400 before fill. Time limit: filled and no progress above 50,800 within 3 4h candles -> scratch. If price runs away without retest, don't chase; wait for next 4h pullback.
- 52.5k-Dec NO 2.5% (bought ~0.61, fair ~0.68-0.71). Sell if BTC > 52,000 with strong momentum. Resolves ~1 Jan 05:00Z.
- 40k-Dec NO 3% (mark 0.997) - hold to resolution 1 Jan 05:00Z.
- EUR funding 69.8% APR; re-open carry only if > 80% for 2 sessions.

## Watchlist
- If BTC breakout fails (4h close < 49,400): range short again at 49.2-49.5k after a rejection candle, stop above 50,300.
- ETH: long on retest of 1,590-1,600 if BTC long not filled (only one BTC-theme bet at a time; ETH long + BTC long = stacking).
- WIF/BONK fade: funding ~50%; only after a 4h close back under h4 ema20, never short strength.
- NEAR: strong (+10%), funding -52% -> never short; a long on pullback is possible but extended.
- Prediction markets 00:41Z: dip 47.5k Dec Yes 0.07 vs fair ~0.03 -> thin, skip. Fed Jan hike 0.88 -> no edge.

## Lessons
- 30-31 Dec short 48,735 -> stopped 49,475 (-1.96): range-top short at a level that was only wicked once; breadth was weak at entry but flipped. When price sits at range top for many hours, the break is as likely as the rejection -> smaller size or wait for a clear rejection candle.
- 28-30 Dec short 48,935 -> stopped 48,504 (+0.82): trailing behind 4h lower highs locked a win; a sweep that reclaims = breakdown failed.
- 27-28 Dec: retest long 49,465 stopped 49,055 (-1.09) after 3 upper wicks at 50.0-50.35k. Repeated wicks at one level = exit or don't enter.
- Retest trades that stall 2+ 4h candles with wicks against -> scratch.
- Breakouts without alt breadth fail; trade the direction breadth points.
- Don't chase extended prints: limit at the broken level.
- Short-horizon touch YES bets bleed: prefer selling rich tails (NO).
- Carry: BONK funding flips (losses); EUR funding persisted (wins) but decays.
- Stale input (4h+ old) -> no market orders. Engine rejects decisions >45 min old.
- Best trade (+17.22, 14 Nov): limit at broken level + trail behind 4h structure + TP before round number.
- BTC stops ~150+ beyond round numbers/levels. Don't short alts with deeply negative funding. Stacking same theme = one bet.
- Git: clone is often detached HEAD: git checkout main && git pull --rebase, then commit, pull --rebase, push.
- 4h candle list: last item is IN PROGRESS; second-to-last is the latest close.
- Record: 46 trades, 14W/32L, avg win 3.84 / avg loss -2.35, net -21.46. Predictions 4/5 wins +7.35. Carry net -0.13.
- Touch: fair = 2*N(-|ln(K/S)|/(vol*sqrt(T))); close-above: N(ln(S/K)/(vol*sqrt(T))). BTC vol ~50-60%.

## Predictions
- BTC dip to 40k by Dec 31 (1339768) NO, 3% at 0.851; mark 0.997 (pnl +1.15). Fair Yes ~0. Hold; resolves 1 Jan 05:00Z.
- BTC reach 52.5k in Dec (7580708) NO, 2.5% at ~0.61. My P(touch) ~0.30. Sell if BTC > 52,000 with momentum or NO > 0.85 early. Resolves ~1 Jan 05:00Z.
- Closed: 42k Dec21-27 NO won +0.61. BTC dip-48k YES sold (-1.8). BTC>46k Dec23 YES won +1.37.

## Session log
- 2026-12-31T00:51:14Z | eq 246.80 (1,032 PLN) | Short stopped 49,475 (-1.96) on range break up; BTC 50,815 with breadth. Entry_order long 50,100 (stop 49,300, TP 52,300, 1%). NO 52.5k-Dec 2.5%. 40k NO held.
- 2026-12-30T20:51:02Z | eq 248.76 (1,040 PLN) | BTC 48,235 after 4h rejection of 49,183. Entry_order short 48,750 (stop 49,450, TP 47,750, 0.75%). 40k NO held.
- 2026-12-30T16:51:25Z | eq 248.76 | Input stale. BTC 48,847 testing 49.2k range top. No actions.
- 2026-12-30T12:51:21Z | eq 248.91 | BTC 48,666 mid-range. Closed EUR carry (funding < floor).
- 2026-12-30T08:52:00Z | eq 248.87 | BTC short stopped 48,504 (+0.82) on 47.6k sweep + reclaim.
- 2026-12-30T04:51:25Z | eq 250.18 | BTC short +2.26 held (stop 48,480).
- 2026-12-30T00:51:30Z | eq 249.80 | BTC short stop 48,650->48,480.
- 2026-12-29T20:51:30Z | eq 250.19 | 4h close 47,791 breakdown; short stop -> 48,650.
- 2026-12-29T16:52:00Z | eq 249.51 | BTC short +1.70, stop 49,400->49,000.
- 2026-12-29T12:55:00Z | eq 249.04 | BTC short +1.33, stop 49,480->49,400.
