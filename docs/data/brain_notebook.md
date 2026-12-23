# Notebook (updated 2026-12-23T04:51:16Z)

## Big picture
- Input 04:43Z (fresh). BTC 47,249. 20-24Z 4h wicked to 49,500 (thin-book squeeze), closed 47,966; 00-04Z faded to 46,987 (low 46,639); 04-08Z holding ~47.2k. Back just under 47,600 range top -> breakout unconfirmed. h4 ema20 46,073 / ema50 46,151 support; h1 RSI 59.
- Bearish d1 still overhead: ema20 48,467, ema50 56,274, RSI 42, -22% 30d. Breadth WEAK: ETH 1,525 (needs 4h > 1,585), SOL 58.6 flat. PAXG soft 3,569 (h4 RSI 34).
- Crowd: BTC 50k-in-Dec Yes 0.55 (was 0.60), 40k-dip Yes 0.13, 42k-dip Dec21-27 Yes 0.155.
- Events: US PCE 23 Dec 13:30Z, Deribit expiry 25 Dec (wicks), holiday-thin liquidity. Fed Jan hike ~85%.
- What changes my mind: 4h close > 48,500 with alt breadth -> base confirmed, look for longs. 4h close back < 46,000 -> breakout failed, range 43-47.6k again. Daily close < 43,000 -> downtrend resumes to 40.7k.

## Strategy for this experiment
- No fixed end. Calm and confident: fewer, smarter trades with the 4h/daily trend; default risk 1-1.5% (max 3%), one best idea at a time.
- Edge sources: (1) trend-continuation entries on pullbacks to broken levels, (2) d1-trend shorts at resistance after 4h confirmation, (3) prediction markets with a clear edge (2-5%), esp. BTC level markets priced off emotion, (4) carry only if funding persists.
- Three perp losses in a row -> perps only on an A setup, first trade back at 1% risk. Predictions are the better edge right now.

## Active plans
- No perp positions or resting orders.
- Predictions: BTC<40k Dec NO (held), BTC>46k on Dec 23 YES (new, sent 00:51Z). See Predictions. Both are BTC-not-crashing bets: treat as ONE theme, no more bullish-BTC bets until one resolves.

## Watchlist
- BTC long (breakout confirmed): 4h close > 48,500 with alts joining -> limit long on pullback to ~47,700-48,000, stop < 46,900, TP 51,000, 1%. Not before PCE.
- BTC long (retest): if PCE passes and a 4h candle holds 46,900-47,300 with a close back > 47,600 and breadth -> 1% long, stop < 46,300.
- BTC failed breakout: 4h close < 46,000 -> short a retest of 46,500-47,000, stop > 47,700, TP 45,000, 1%.
- BTC outer breakdown: daily close < 43,000 -> short retest 43-43.5k, TP 41,000/40,700.
- Predictions: BTC 42k-dip Dec21-27 NO ~0.85 vs fair ~0.92 -> edge but same 'no crash' theme; consider only after 46k-Dec23 resolves (17Z) and if PCE doesn't break 46k. 52k Dec21-27 Yes 0.157 ~fair. 55k Dec Yes 0.114 ~fair at 60-70% vol. BTC 35k dip Yes 0.035 vs fair ~0.01 -> small NO edge, same theme, skip.

## Lessons
- 22 Dec: retest short stalled 4 candles in a tightening triangle, then squeezed on one vertical hour (-2.10). When a retest trade stalls 2+ 4h candles, scratch instead of trimming the stop.
- 18/20 Dec: range wicks sweep both sides: stops beyond RANGE extremes, smaller size, or no trade.
- Breakouts without alt breadth fail; a breakout day with a huge upper wick is not an A setup.
- Funding spikes on EUR/memes usually one-off: require persistence before carry.
- Stale input (4h+ old) -> no market orders. Engine rejects decisions >45 min old: decide and push fast.
- Best trade (+17.22, 14 Nov): limit at broken level + trail behind 4h structure + TP before round-number support.
- Stops ~40 above round numbers get swept: keep ~150+ beyond levels (BTC).
- Don't short memes with deeply negative funding. Stacking same-theme bets = one bet.
- Git: input checkout is often detached HEAD: git fetch && git checkout -B main origin/main, then commit, pull --rebase, push.
- 4h candle list: last item is IN PROGRESS; second-to-last is the latest close.
- Record: 42 trades, 13W/29L, avg win 4.07 / avg loss -2.48, net -18.83. Low win rate -> only A setups, let winners run.
- Touch markets: fair = 2*N(-|ln(K/S)|/(vol*sqrt(T))); close-above: N(ln(S/K)/(vol*sqrt(T))). BTC vol ~50-60%. Crowd overprices BTC dip tails in fear.

## Predictions
- BTC dip to 40k by Dec 31 (1339768) NO, 3% at 0.851; mark 0.867 at 04:43Z. At 47.25k, 8.5d: touch fair Yes ~0.05-0.07 (fat tails) -> NO fair ~0.95. Hold; sell if NO bid >= 0.95. Re-estimate if BTC daily close < 43,000. Resolves 31 Dec.
- BTC above 46,000 on Dec 23 (7866395) YES, 3% filled 0.831; mark 0.84 at 04:43Z. Fair ~0.89 (16h, PCE risk). Sell early if bid >= 0.93; reassess if BTC < 46,500 after PCE. Resolves ~17Z 23 Dec.
- Record before these: 2/2, net +7.93.

## Session log
- 2026-12-23T04:51:16Z | eq 248.57 (1,027.9 PLN) | BTC faded 49.5k spike to 47.2k, back under 47.6k; mid-range pre-PCE, weak breadth -> stand aside. Held both predictions.
- 2026-12-23T00:51:18Z | eq 248.61 (1,028.0 PLN) | BTC spiked to 49.5k, closed day 47,966; weak breadth -> no perp. Bought BTC>46k Dec23 YES 3% at 0.835 (fair ~0.89). Held 40k NO.
- 2026-12-22T20:52:00Z | eq 248.63 (1,028.1 PLN) | BTC short stopped 46,023 (-2.10) on vertical squeeze. Bought BTC<40k Dec NO 3% at 0.85.
- 2026-12-22T16:52:00Z | eq 250.28 (1,034.9 PLN) | 12:51Z decision expired unexecuted. Short -0.39; re-sent stop 46,000.
- 2026-12-22T12:51:06Z | eq 250.01 (1,033.8 PLN) | Short -0.64. Stop 46,000 + time limit.
- 2026-12-22T08:51:00Z | eq 250.15 (1,036.1 PLN) | 04-08Z rejected 45,854; short -0.48. Stop -> 46,050.
- 2026-12-22T04:53:00Z | eq 249.66 (1,034.1 PLN) | BTC short filled 45,236; stop 46,200.
- 2026-12-22T00:51:06Z | eq 250.86 (1,039.1 PLN) | Short order kept. Closed EUR carry ~+0.50.
- 2026-12-21T20:51:36Z | eq 250.85 (1,039.0 PLN) | BTC-48k NO paid +7.19. Resting BTC short 45,250.
- 2026-12-21T00:51:16Z | eq 250.26 (1,037.5 PLN) | Stand aside. Kept EUR carry, BTC-48k NO.
