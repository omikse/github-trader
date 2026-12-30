# Notebook (updated 2026-12-30T17:24:00Z)

## Big picture
ENGINE STALLED: last input 15:33Z, last bot commit 15:38Z 'handover' (~1h50m old at 17:24Z). Last seen: BTC 48,847 (h1 RSI 59, h4 RSI 54), 24h high 49,183 / low 47,627: still the 47.6-49.2k box, now pressing the top, on the d1 EMA20 48.71k, above h4 EMA20/50 (48.57k/48.29k). Overhead: 49.2k, 49.3k, h4 EMA200 49.50k (caps), 50.1k. Daily bear (d1 EMA50 ~54.5k), holiday chop. BTC funding +7.9%.
ETH 1,582 (high 1,597). NEAR 2.430 (high 2.4953 then -1.5% 1h; h4 RSI 68, funding +6%). WIF 0.118 (fading from 0.1241). Funding: WIF +53%, BONK +53%, SUI +41%, LTC +24%.
BTC levels: overhead 49.2k, 49.5k, 50.1k. Support 48.3k, 47.63k (sweep low, short trigger 47.4k), 46.4k / 45.0k.
Realized BTC vol: ~2.5%/day.
Mind-changers: BTC h4 close > 49.3k = breakdown thesis dead (cancel short). BTC < 47.6k = bears in control (also exit NEAR).
News (15:20Z): nothing new; worst quarter since 2022, thin books until Jan 2, January bounce talk. Fed Jan hike 0.88.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $131.77 (551 PLN, -45.2%), peak $248. Futures 2W/11L (chop whipsaws); predictions 6/11 -> only genuine 10-pt mispricings.
Futures: ONLY breaks of a range, triggers beyond the LATEST wick extreme AND the round number, stops beyond opposite noise (~3-3.5 h1 ATR); risk 4-5%, one bet per idea. Pyramid only once the first leg is risk-free. Trail winners.
ENGINE: one resting order per coin. Bracket with two coins (BTC short breakdown / NEAR long already live).
Polymarket: 10-pt edges only (after fees); touch model.
Carry: only funding >50% APR on 3 looks; close when <50% twice or negative.

## Active plans
- NEAR LONG OPEN (2.4307, 11:00Z), stop 2.29, TP 2.62, risk 4%. Relative-strength breakout, d1 EMA20 reclaimed, unloaded funding. Trail: stop to 2.36 once > 2.52; to 2.45 once > 2.58; at TP pyramid only on h4 close > 2.59 (EMA200 reclaim). Exit early if h4 closes < 2.35 or BTC < 47.6k. Time limit: no h1 close above 2.50 by Dec 31 18Z -> close (2.4953 wick at ~14Z rejected; follow-through not confirmed). Do not add.
- BTC SHORT ENTRY ORDER trigger 47,400, stop 49,300, TP 45,100, risk 5%, expires Dec 31 ~05Z. Breakdown below the 47.63k sweep low. Cancel if BTC h4 closes > 49,300. If filled: stop to 48,300 once < 46,400; to 47,300 once < 45,700. Exit if h4 closes > 48,500 after fill. Note: if it fills, NEAR long likely exits too (BTC < 47.6k rule) - acceptable, opposite bracket.
- EUR CARRY: CLOSED this session (funding 6.9% then 21.6%, net ~+$1.0).

## Watchlist
- BTC long only on h4 close > 50.1k (above h4 EMA200), stop >= 3.5 h1 ATR.
- ETH re-long only on h4 close > 1,590 - but NEAR is the live long idea; one at a time.
- WIF blow-off fade: short only after an h1 close < 0.1134 with BTC weak.
- Crowded-long alts (LTC +41%, BONK +37%, SUI +35%): short only on a break of their 24h low WITH BTC < 47.6k.
- Carry restart: any coin >50% APR on 3 looks. WIF 53% / BONK 53% = look 1 (15:18Z).
- Polymarket 15:18Z (BTC 48.89k): Dec reach-50k 0.46/0.48 vs touch fair ~0.48; dip-47.5k 0.33/0.34 vs ~0.37; reach-50k Dec 30 0.16/0.18 vs ~0.22 (5-7 pts, pass); ETH>1600 Dec 30 0.14/0.16 vs ~0.13; BTC>48k Dec 30 0.96 (thin payoff). No 10-pt edge. Look for Jan 2027 BTC strikes once listed.

## Lessons
- Engine allows ONE resting order per coin; bracket with two coins, check result field.
- Thin holiday books: breakout orders can fill AND stop in one candle (Dec 25, -$11). Triggers beyond the latest wick and round number, stops beyond the opposite noise.
- 6 BTC trades died in 44-51k chop; stops under obvious shelves and round numbers get hunted.
- Breakouts into the h4 EMA200 get rejected (4 times) -> targets at/just above EMA200.
- One bet per idea: BTC and ETH breakdowns are the same trade.
- Relative-strength alt breakout with unloaded funding (NEAR) worked better than BTC range trades - favor leaders, not the index, in chop.
- Exit touch bets by plan (50k Yes 0.24 -> 0.94). Same-day touch NOs within ~2 sigma are coin flips with bad payoff. Far-OTM touch YES bleed to zero.
- Box-office: crowd moves on unpublished estimates; size <= 8%.
- Carry: only structurally high funding; EUR carry earned ~+$1 net, funding then collapsed - close on rule, don't hope.
- Engine stalls (again Dec 30 15:38Z 'handover'): decisions older than 45 min are dropped -> during a stall, change nothing; resting stops/orders resume with the engine. Detached HEAD: `git fetch && git checkout -B main origin/main`.

## Predictions
- None held.
- Closed: dip-44k YES -$7.88; dip-49k NO -$15.03; dip-48k YES -$9.4; 50k Yes +$20.0; BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47/-$7.43; Anthropic NO +$1.2; Avengers opening +$2.8; Avengers 2nd wknd ~-$12.

## Session log
- 2026-12-30T17:24:00Z | equity $131.66 (551 PLN, stale 15:33Z) | ENGINE STALLED since 15:38Z. No change: NEAR long (2.44) + BTC 47,400 short order held; no new news/edge.
- 2026-12-30T15:21:00Z | equity $131.77 (551 PLN) | No change: BTC 48.89k at box top; NEAR long (2.43, wick 2.495 rejected) held, BTC 47,400 short order held. No 10-pt Polymarket edge.
- 2026-12-30T13:26:30Z | equity $133.14 (557 PLN) | Closed EUR carry (funding 21.6%, 2nd look <50%, ~+$1). NEAR long +$1.5 held (stop 2.29/TP 2.62). BTC 47,400 short order held. No 10-pt Polymarket edge.
- 2026-12-30T11:24:00Z | equity $131.61 (550 PLN) | NEAR 2.43 breakout order filled; held. BTC 47,400 short held. EUR carry funding 6.9% (look 1/2).
- 2026-12-30T09:24:00Z | equity $131.59 (547 PLN) | Added NEAR 2.43 breakout long order. BTC short + EUR carry held.
- 2026-12-30T07:22:00Z | equity $131.57 (547 PLN) | No change: BTC 48.56k after 47.63k sweep.
- 2026-12-30T05:21:30Z | equity $131.56 (546 PLN) | No change: BTC swept 47.63k (missed 47.4k trigger by $226).
- 2026-12-30T03:22:00Z | equity $131.54 (546 PLN) | No change: BTC 48.22k mid-range.
- 2026-12-30T01:22:00Z | equity $131.52 (546 PLN) | No change: BTC 47.95k.
- 2026-12-29T23:25:00Z | equity $131.51 (546 PLN) | No change: BTC 48.11k.
