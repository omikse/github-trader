# Notebook (updated 2026-12-22T16:52:00Z)

## Big picture
- Input 16:44Z (fresh). BTC 45,386. 4h: 04-08Z rejected 45,854 -> 44,909; 08-12Z h 45,698 c 45,223; 12-16Z h 45,597 c 45,518; 16-20Z in progress. Lower highs 45,854/45,698/45,602 + higher lows = triangle tightening under h4 ema20 45,616 / ema50 45,993. Break comes soon (PCE 23 Dec likely trigger).
- Breadth weak: BTC the strongest; DOT/NEAR/WIF/AVAX/SUI/XRP h4 RSI 29-38, ETH 1,471 (< 1,510), PAXG 3,570 h4 RSI 27.
- d1 bearish: BTC -25.6% 30d, d1 ema20 48,326 / ema50 56,529, RSI 36. Outer range 43.0-47.6k; 30d low 40,703.
- News: holiday-thin, extreme fear, "worst December in 13 years", dollar strength. Events: US PCE 23 Dec, big Deribit expiry 25 Dec (wicks). Fed Jan hike priced ~85%.
- What changes my mind: 4h close > 46,050 -> breakdown failed. Daily close > 47,600 -> d1 base, longs. Daily close < 43,000 -> trend resumes toward 40.7k.

## Strategy for this experiment
- No fixed end (runs to 2030-12-31). Calm and confident: fewer, smarter trades with the 4h/daily trend; default risk 1-1.5% (max 3%), one best idea at a time, 5x cap, 4 positions.
- Edge sources: (1) trend-continuation entries on pullbacks to broken levels, (2) shorts at resistance after 4h confirmation while d1 bearish, (3) prediction markets with a clear edge (2-5%), esp. short-dated BTC level markets where price is several sd from strike, (4) carry only if funding persists.
- After two losses: first trade back at 1% risk (the BTC short). No second crypto short alongside it.

## Active plans
- BTC SHORT OPEN (filled 22 Dec 02:22Z at 45,236), TP 43,150, 1% risk. Thesis: retest of broken 45.1-45.7k floor, d1 downtrend, alts weakest.
  - 12:51Z decision NOT executed (engine read it 123 min late, limit 45). 16:52Z: -0.39; stop 46,050 -> 46,000 re-sent.
  - SCRATCH RULES: 16-20Z 4h close > 45,700 -> close next session. Any 4h close > 45,900 -> close. TIME LIMIT: if BTC is not below 45,000 at the 00Z 23 Dec session, scratch before PCE (13:30Z 23 Dec).
  - At +1R (~44,300) move stop to ~45,300; trail behind 4h highs after. No adding above 43,000.
- No carry. Re-open EUR carry only if funding > 60% APR for two sessions.

## Watchlist
- BTC outer breakdown: daily close < 43,000 -> short retest 43-43.5k, TP 41,000/40,700.
- BTC range-break long: daily close > 47,600 with breadth -> long retest 47-47.6k, stop < 46,400, risk 1%.
- BTC at 43k: no blind long; only after sweep + 4h reclaim, small.
- ETH long idea dead below 1,510; needs 4h close > 1,585.
- PAXG 3,570, h4 RSI 27: weak but extended; short only on a bounce to ~3,610-3,640 (h4 ema20) that rejects.
- Prediction markets (16:52Z): only BTC 35k/32.5k dip (Yes 0.05/0.03, fair ~0.02-0.04 with fat tails: NO edge ~3%, skip). Daily "BTC above X on <date>" markets appear some sessions: check every session.

## Lessons
- 18 Dec: limit short at h4 ema20 inside a 2-week range got run by sweep-then-squeeze. Stops beyond range structure.
- Funding spikes on EUR/memes usually one-off: require persistence before carry. EUR carry 18-22 Dec netted ~+0.50.
- Stale input (4h+ old) -> no market orders; at most resting orders near structure.
- Keep limit anchors within ~1-1.5 h1 ATR of price or at the LATEST broken level.
- Best trade (+17.22, 14 Nov): limit at broken level + trail behind 4h structure + TP before round-number support.
- Stops ~40 above round numbers get swept: keep ~150+ beyond levels (BTC).
- Breakouts without alt breadth fail. Don't short memes with deeply negative funding. Stacking same-theme bets = one bet.
- Retest that doesn't work within ~2-3 4h candles -> scratch (applied as a hard time limit on the current short).
- Prediction sell targets: re-estimate fair each session; sell only when bid reaches CURRENT fair.
- Engine rejects decisions older than 45 min when it reads them: decide and push fast; re-send unexecuted actions (check decisions.jsonl error).
- Git: input checkout is often detached HEAD: git fetch && git checkout -B main origin/main, then commit, pull --rebase, push.
- 4h candle list: last item is IN PROGRESS; second-to-last is the latest close.
- 20 Dec: tight-range wicks sweep both sides: smaller size, stops beyond RANGE extremes, or no trade.
- Record: 41 trades, 13W/28L, avg win 4.07 / avg loss -2.49, net -16.73. Low win rate -> only A setups, let winners run.
- 21 Dec: touch bet NO at 0.39 vs ~0.50 fair paid +7.19. Compare touch markets with 2*N(-|ln(K/S)|/(vol*sqrt(T))); close-above markets with N(ln(S/K)/(vol*sqrt(T))).

## Predictions
- None held (the BTC>44k Dec 22 YES from 12:51Z never executed). Record 2/2, net +7.93.

## Session log
- 2026-12-22T16:52:00Z | eq 250.28 (1,034.9 PLN) | 12:51Z decision expired unexecuted. 12-16Z closed 45,518 (no scratch). Short -0.39; re-sent stop 46,000. No predictions (no edge).
- 2026-12-22T12:51:06Z | eq 250.01 (1,033.8 PLN) | Short -0.64, 08-12Z closed 45,223 (no scratch). Stop 46,050 -> 46,000 + time limit (scratch if not < 45,000 by 00Z 23 Dec). Bought BTC>44k Dec 22 YES 3% at 0.91 (fair ~0.97).
- 2026-12-22T08:51:00Z | eq 250.15 (1,036.1 PLN) | 04-08Z 4h rejected 45,854, closed 44,909 -> scratch not triggered; short -0.48. Tightened stop 46,200 -> 46,050. Prediction edges 3-5 pts only: skip.
- 2026-12-22T04:53:00Z | eq 249.66 (1,034.1 PLN) | BTC short filled 45,236 (02:22Z); 00-04Z 4h reclaimed 45,800, -0.98 open. Held with stop 46,200 + scratch rule.
- 2026-12-22T00:51:06Z | eq 250.86 (1,039.1 PLN) | Short order 45,250 kept. Closed EUR carry (funding 2.7% APR), ~+0.50.
- 2026-12-21T20:51:36Z | eq 250.85 (1,039.0 PLN) | BTC-48k NO paid +7.19. BTC broke 45,700 with alt breadth -> resting BTC short 45,250 (stop 46,200, TP 43,150, 1%).
- 2026-12-21T00:51:16Z | eq 250.26 (1,037.5 PLN) | BTC 46.1k after sweep of 45,688. Stand aside. Kept EUR carry, BTC-48k NO.
- 2026-12-20T20:53:00Z | eq 247.53 (1,026.2 PLN) | Mid-range, stood aside (two-losses rule).
- 2026-12-20T16:52:00Z | eq 247.35 (1,025.5 PLN) | ETH long stopped 1,497 (-2.51) by two-way wick. Stood aside.
