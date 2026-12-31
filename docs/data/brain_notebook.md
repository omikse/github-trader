# Notebook (updated 2026-12-31T12:52:00Z)

## Big picture
- Input 12:39Z (fresh). BTC 50,933; 24h 48,140-51,674. Breakout from 47.6-49.2k range holding: 4h closes 49,944 -> 51,063 -> 51,212 -> 51,002; flag 50,630-51,400 for 12h, slowly drifting lower, momentum cooling (h1 RSI 64, h4 RSI 66). h4 ema20 49,458 rising / ema200 49,203; d1 ema20 49,010 reclaimed; d1 ema50 54,411 above.
- Breadth: ETH 1,637 (+3.8%), alts mostly green but fading (WIF/BONK red). Funding moderate (BTC 13%, ETH 7%), WIF 52%, BONK 40%.
- Levels: support 50,630 (flag low), 50,000-50,150, 49,250-49,300 (h4 ema200/20). Resistance 51,400, 51,674, 52,500, 54,400.
- Change my mind: 4h close < 49,400 -> breakout failed, back to range thinking.
- Events: holiday-thin New Year liquidity. Fed Jan hike priced ~0.88.

## Strategy for this experiment
- No fixed end. Calm and confident: fewer, smarter trades with the 4h/daily trend; default risk 1-1.5% (max 3%), one best idea at a time.
- Edge sources: (1) breakout-retest / trend-continuation entries at broken levels, (2) d1-trend shorts at resistance after 4h confirmation, (3) prediction markets with clear edge (2-5%), esp. selling rich short-horizon tails, (4) carry when funding persists.
- Last perp lost (-1.96); keep size modest (1%) until a win.

## Active plans
- BTC long entry_order (placed 31 Dec 00:51Z, expires 1 Jan 00:52Z): trigger 50,100, stop 49,300, TP 52,300, risk 1%. Thesis: retest of broken 50k with breadth. Not chasing at 51.1k (h1 RSI 77). If filled: trail stop to ~49,800 after a 4h close > 51,000, then behind 4h higher lows. Cancel if 4h closes < 49,400 before fill. Filled and no progress above 50,800 within 3 4h candles -> scratch. If it expires unfilled and BTC holds > 51k, consider a new retest order at ~50,600 (h4 ema20 rising) next session.
- 52.5k-Dec NO 2.5% (entry 0.65, mark 0.81). Touch model ~0.20 Yes at 50,933 with 16h left vs market 0.19, fair; hold to resolution. Sell if BTC > 52,100 with momentum. Resolves 1 Jan 05:00Z.
- 40k-Dec NO 3% (mark 0.996) - hold to resolution 1 Jan 05:00Z.

## Watchlist
- Breakout fails (4h close < 49,400): range short 49.2-49.5k after rejection candle, stop above 50,300.
- Continuation: 4h close > 51,700 with breadth -> breakout entry_order long above 51,750 only if the 50.1k order is gone (no stacking), stop below 50,900.
- ETH long on retest 1,600-1,610 only if BTC long not active (same theme).
- WIF/BONK fade: funding high; only after 4h close back under h4 ema20, never short strength.
- NEAR: strong, funding -45% -> never short.
- Prediction markets: 55k-Dec Yes 0.05 (fair ~0.03, thin edge, skip); 47.5k-dip Yes 0.03 fair. Fed Jan hike 0.88 -> no edge.

## Lessons
- 30-31 Dec short 48,735 -> stopped 49,475 (-1.96): range-top short at a level only wicked once; breadth flipped. Long sit at range top = break as likely as rejection -> smaller size or wait for rejection candle.
- 28-30 Dec short 48,935 -> stopped 48,504 (+0.82): trailing behind 4h lower highs locked a win; sweep that reclaims = breakdown failed.
- 27-28 Dec: retest long 49,465 stopped 49,055 (-1.09) after 3 upper wicks at 50.0-50.35k. Repeated wicks at one level = exit or don't enter.
- Retest trades that stall 2+ 4h candles with wicks against -> scratch.
- Breakouts without alt breadth fail; trade the direction breadth points.
- Don't chase extended prints: limit at the broken level.
- Short-horizon touch YES bets bleed: prefer selling rich tails (NO); but re-price as spot moves (52.5k NO went from edge to fair in 4h).
- Carry: BONK funding flips (losses); EUR funding persisted (wins) but decays.
- Stale input (4h+ old) -> no market orders. Engine rejects decisions >45 min old.
- Best trade (+17.22, 14 Nov): limit at broken level + trail behind 4h structure + TP before round number.
- BTC stops ~150+ beyond round numbers/levels. Don't short alts with deeply negative funding. Stacking same theme = one bet.
- Git: clone is often detached HEAD: git checkout main && git pull --rebase, then commit, pull --rebase, push.
- 4h candle list: last item is IN PROGRESS; second-to-last is the latest close.
- Record: 46 trades, 14W/32L, avg win 3.84 / avg loss -2.35, net -21.46. Predictions 4/5 wins +7.35. Carry net -0.13.
- Touch: fair = 2*N(-|ln(K/S)|/(vol*sqrt(T))); close-above: N(ln(S/K)/(vol*sqrt(T))). BTC vol ~50-60%.

## Predictions
- BTC dip to 40k by Dec 31 (1339768) NO, 3% at 0.851; mark 0.996 (+1.14). Hold; resolves 1 Jan 05:00Z.
- BTC reach 52.5k in Dec (7580708) NO, 2.5% at 0.65; mark 0.81 (+1.18). My P(touch) ~0.20 = market. Sell if BTC > 52,100 with momentum. Resolves 1 Jan 05:00Z.
- Closed: 42k Dec21-27 NO won +0.61. BTC dip-48k YES sold (-1.8). BTC>46k Dec23 YES won +1.37.

## Session log
- 2026-12-31T12:52:00Z | eq 247.98 (1,038 PLN) | BTC 50,933 flag 50.6-51.4k drifting lower, no fill yet. Held 50.1k retest order + both Dec NOs. No actions.
- 2026-12-31T08:52:00Z | eq 247.08 (1,033 PLN) | BTC 51,029 flag 50.8-51.4k for 8h. Held 50.1k retest order + both Dec NOs. No actions.
- 2026-12-31T04:51:32Z | eq 246.20 (1,030 PLN) | BTC 51,155 flagging after breakout. Held 50.1k retest entry_order, both Dec NO predictions. No new actions.
- 2026-12-31T00:51:14Z | eq 246.80 (1,032 PLN) | Short stopped 49,475 (-1.96) on range break up; BTC 50,815 with breadth. Entry_order long 50,100 (stop 49,300, TP 52,300, 1%). NO 52.5k-Dec 2.5%. 40k NO held.
- 2026-12-30T20:51:02Z | eq 248.76 (1,040 PLN) | BTC 48,235 after 4h rejection of 49,183. Entry_order short 48,750 (stop 49,450, TP 47,750, 0.75%). 40k NO held.
- 2026-12-30T16:51:25Z | eq 248.76 | Input stale. BTC 48,847 testing 49.2k range top. No actions.
- 2026-12-30T12:51:21Z | eq 248.91 | BTC 48,666 mid-range. Closed EUR carry (funding < floor).
- 2026-12-30T08:52:00Z | eq 248.87 | BTC short stopped 48,504 (+0.82) on 47.6k sweep + reclaim.
- 2026-12-30T04:51:25Z | eq 250.18 | BTC short +2.26 held (stop 48,480).
- 2026-12-30T00:51:30Z | eq 249.80 | BTC short stop 48,650->48,480.
