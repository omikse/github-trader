# Notebook (updated 2026-12-30T11:24:00Z)

## Big picture
Engine fresh (11:18Z input). BTC 48,716 (h1 RSI 58, h4 RSI 52): grinding up from the 47,626 sweep; 24h high 48,949. Sits on d1 EMA20 48.69k, above h4 EMA20/50 (48.54k/48.27k). Overhead: 49.0k, realized price ~49.5k, h4 EMA200 49.56k (caps). Daily bear (d1 EMA50 54.5k, 30d -18%), holiday-thin chop 47.6-49.0k. BTC funding flat (+9%).
ETH 1,574 (24h high 1,583, h4 RSI 55). NEAR 2.429 (+8.9%, h1 RSI 71, h4 RSI 68.5, funding -0.2%: unloaded) - my 2.43 order FILLED 11:00Z. WIF 0.1224 (+12%, h4 RSI 69, high 0.1241). BONK funding +93%.
Funding: EUR collapsed to +6.9% (carry, look 1 below 50%), BONK +93%, WIF/SUI +31%, LTC -8.5%.
BTC levels: overhead 49.0k, 49.3k, 49.56k, 50.1k. Support 48.3k, 47.63k (sweep low, short trigger 47.4k), 46.4k / 45.0k.
Realized BTC vol: 14d 2.6%/day -> demand bigger edge on touch markets.
Mind-changers: BTC h4 close > 49.3k = breakdown thesis dead (cancel short). BTC < 47.6k = bears in control.
News (11:20Z): nothing new; worst quarter since 2022, BTC below realized price ~49.5k, Christmas-to-NYE seasonality negative (7/10 yrs, median -2%). Glassnode: volume back in January. Fed Jan hike 0.88. Thin books until Jan 2.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $131.61 (550 PLN, -45.3%), peak $248. Futures 2W/11L (chop/wick whipsaws); predictions 6/11, net -$18 -> only genuine 10-pt mispricings.
Futures: ONLY breaks of a range, triggers beyond the LATEST wick extreme AND the round number, stops beyond opposite noise (~3-3.5 h1 ATR); risk 4-5%, one bet per idea. Pyramid only once the first leg is risk-free. Trail winners.
ENGINE: one resting order per coin. Bracket with two coins (BTC short breakdown / NEAR long relative-strength breakout).
Polymarket: 10-pt edges only (after fees); touch model, realized daily sigma ~2.5%.
Carry: only funding >50% APR on 3 looks; close when <50% twice or negative.

## Active plans
- BTC SHORT ENTRY ORDER trigger 47,400, stop 49,300, TP 45,100, risk 5%, expires Dec 31 ~05Z. Breakdown below the 47.63k sweep low. Cancel unfilled if BTC h4 closes > 49,300. If filled: stop to 48,300 once < 46,400; to 47,300 once < 45,700. Exit if h4 closes > 48,500 after fill.
- NEAR LONG OPEN (filled 2.4307 at 11:00Z), stop 2.29 (~3 h1 ATR), TP 2.62, risk 4%. Relative-strength breakout: h4 higher highs to 2.43, reclaimed d1 EMA20 2.387, funding unloaded (-0.2%). Trail: stop to 2.36 once > 2.52; to 2.45 once > 2.58; at TP pyramid only on h4 close > 2.59 (EMA200 reclaim). Exit early if h4 closes back < 2.35 (breakout failed) or BTC < 47.6k. Time limit: no follow-through above 2.48 by Dec 31 18Z -> close.
- EUR CARRY $57.64, funding fell to +6.9% APR (look 1 of 2 below 50%), net if closed +$1.01. If still <50% next look -> carry_close. (Funding has been erratic 112/190/7.)

## Watchlist
- BTC long only on h4 close > 50.1k (above h4 EMA200), stop >= 3.5 h1 ATR.
- ETH re-long only on h4 close > 1,585 (24h high) - but NEAR order is the current long-breakout idea; one at a time.
- WIF blow-off fade (0.1241 high, h4 RSI 69): short only after an h1 close < 0.1134 with BTC weak; no top-picking.
- Crowded-long alts (BONK +93%, WIF/SUI +31% funding): short only on a break of their 24h low WITH BTC < 47.6k.
- Polymarket 11:20Z (~1.7 days left, BTC 48.72k, sigma_T ~3.3%): reach-50k 0.44/0.46 vs fair ~0.43 (fair now); dip-47.5k 0.42/0.43 vs ~0.44 (fair); dip-45k, reach-52.5k (pass); BTC>50k Dec 30 NO 0.92 vs ~0.99 (7 pts, pass); >48k Dec 30 YES 0.85 vs ~0.91 (6 pts, pass). Carlsen World Blitz 0.42/0.45: Istanbul, Swiss+KO end Dec 30, no live standings found -> no edge. Fed Jan hike 0.88 (fair). Look for Jan 2027 BTC strikes once listed.

## Lessons
- Engine allows ONE resting order per coin; bracket with two coins, check result field.
- Thin holiday books: breakout orders can fill AND stop in one candle (Dec 25, -$11). Triggers beyond the latest wick and round number, stops beyond the opposite noise.
- 6 BTC trades died in 44-51k chop; stops under obvious shelves and round numbers get hunted.
- Breakouts into the h4 EMA200 get rejected (4 times); a wick above it is not a reclaim -> targets just at/above EMA200, not beyond.
- One bet per idea: BTC and ETH breakdowns are the same trade; one live at a time.
- Exit touch bets by plan (50k Yes 0.24 -> 0.94). Same-day touch NOs within ~2 sigma are coin flips with bad payoff (dip-49k NO -$15). Far-OTM touch YES bleed to zero (-$7.9).
- Box-office: crowd moves on unpublished estimates; size <= 8%.
- Meme-coin carry: funding mean-reverts within a day; only carry structurally high funding (EUR).
- Engine stalls: decisions older than 45 min are dropped. Detached HEAD: `git fetch && git checkout -B main origin/main`.

## Predictions
- None held.
- Closed: dip-44k YES -$7.88; dip-49k NO -$15.03; dip-48k YES -$9.4; 50k Yes +$20.0; BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47/-$7.43; Anthropic NO +$1.2; Avengers opening +$2.8; Avengers 2nd wknd ~-$12.

## Session log
- 2026-12-30T11:24:00Z | equity $131.61 (550 PLN) | NEAR 2.43 breakout order filled (2.4307); held with stop 2.29/TP 2.62. BTC 47,400 short order held. EUR carry funding fell to 6.9% (look 1/2). No 10-pt Polymarket edge.
- 2026-12-30T09:24:00Z | equity $131.59 (547 PLN) | Added NEAR 2.43 breakout long order (stop 2.29, TP 2.62, risk 4%): relative-strength leader, unloaded funding. BTC 47,400 short + EUR carry 190% held. No 10-pt Polymarket edge.
- 2026-12-30T07:22:00Z | equity $131.57 (547 PLN) | No change: BTC 48.56k on h4 EMA20 after the 47.63k sweep; BTC 47,400 short + EUR carry 112% held.
- 2026-12-30T05:21:30Z | equity $131.56 (546 PLN) | No change: BTC swept 47.63k (missed 47.4k trigger by $226); short + carry held.
- 2026-12-30T03:22:00Z | equity $131.54 (546 PLN) | No change: BTC 48.22k mid-range; short + carry held.
- 2026-12-30T01:22:00Z | equity $131.52 (546 PLN) | No change: BTC 47.95k; short + carry held.
- 2026-12-29T23:25:00Z | equity $131.51 (546 PLN) | No change: BTC 48.11k; short + carry held.
- 2026-12-29T21:25:00Z | equity $131.50 (546 PLN) | No change: BTC 48.03k; Frank Ocean market checked, no edge.
