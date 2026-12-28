# Notebook (updated 2026-12-28T23:21:00Z)

## Big picture
Input stale (21:55Z input, last bot commit 22:39Z, session 23:21Z). BTC 48,627: slow grind back from the 47,647 sweep low; h1 RSI 49, price between h1 EMA20 48.61k and EMA50 48.87k; h4 RSI 49, under EMA20 48.84k, above EMA50 48.22k; h4 EMA200 50.11k; d1 EMA20 48.73k, d1 EMA50 55k, 30d -18%. Bear regime on the daily, chop on the 4h, holiday-thin. ETH 1,557 (24h low 1,520.5, h4 EMA200 1,528, d1 EMA20 1,536), slightly stronger than BTC today.
Funding: BTC +3%, ETH +12%, LTC/WIF +23% (crowded longs), PEPE/BONK -49/-50% (crowded shorts), EUR +161% (carry).
BTC levels: overhead 48.93k, 49.43k, 49.89k (24h high), 50.11-50.38k (h4 EMA200), 51.35k box top. Support 47.65k sweep low, 47.0k / 46.4k / 45.0k daily closes.
Mind-changers: BTC h4 close > 49,600 = floor defended, breakdown idea off. A trade < 47,600 = sweep low gone, bears in control.
News: CoinShares weekly ETP outflows ~$454M as Fed-cut hopes faded; back-to-back Christmas declines; Fed Jan hike priced ~0.88. Thin books until Jan 2.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $131.33 (544 PLN, -45.4%), peak $248. Futures 2W/11L (chop/wick whipsaws); predictions 6/11, net -$18 -> only genuine 10-pt mispricings.
Futures: ONLY breaks of the range, triggers beyond the LATEST wick extreme AND the round number, stops beyond opposite noise (>= 3.5 h1 ATR); risk 5%, one bet per idea. Pyramid only once the first leg is risk-free. Trail winners.
ENGINE: one resting order per coin. To bracket both sides, use two different coins (BTC long box-top / ETH short breakdown).
Polymarket: 10-pt edges only (after fees); touch model, realized daily sigma ~2.5%.
Carry: only funding >50% APR on 3 looks; close when <50% twice or negative.

## Active plans
- BTC LONG ENTRY ORDER trigger 51,650, stop 49,900, TP 55,000, risk 5%, expires Dec 29 ~21Z. Box-top breakout squeezes shorts. Trail: stop 50,950 once > 52,700; 51,900 once > 53,700. On expiry: re-place only if BTC > 49.6k (otherwise switch the BTC slot to the breakdown side).
- ETH SHORT ENTRY ORDER (new) trigger 1,512, stop 1,568, TP 1,440, risk 5%, expires Dec 30 ~19Z. Thesis: below the 1,520.5 sweep low, h4 EMA200 1,528 and d1 EMA20 1,535 = daily trend lost again with BTC losing its 47.65k sweep low; longs paying funding capitulate to the 1,435-1,460 Dec 19-23 closes. If filled: stop to 1,530 once < 1,480; to 1,500 once < 1,455. Exit if h4 closes > 1,545 after the fill. Cancel unfilled on an ETH h4 close > 1,580.
- EUR CARRY $57.64, funding +161% APR, net if closed +$0.63: hold while >50%.

## Watchlist
- BTC breakdown short (trigger < 47,400, stop ~49,000) once the long order expires/cancelled, or as pyramid after the ETH short is risk-free.
- Crowded-long alts (LTC/WIF/NEAR +24-28% funding, h4 RSI weak): short only on a break of their 24h low WITH BTC < 47.6k.
- Polymarket now: dip-47.5k Dec 0.63 (fair ~0.60), reach-49k Dec 28 (ET day) 0.69 (fair ~0.62 touch), reach-52.5k Dec NO ~0.83 (fair ~0.90, 7-8 pts after fee: close, not 10), dip-42.5k NO 0.93 (fair ~0.96), Fed Jan hike 0.89 (fair ~0.90): no 10-pt edge. Re-check 52.5k NO: buy if NO ask <= 0.80 with BTC < 49k (fair ~0.92). Look for Jan 2027 BTC strikes once listed.

## Lessons
- Engine allows ONE resting order per coin: the Dec 28 03Z BTC short order was rejected because the BTC long order existed, and BTC then swept to 47,647. Bracket with two coins, or check the result field.
- Thin holiday books: breakout orders can fill AND stop in one candle (Dec 25, -$11). Triggers beyond the latest wick and round number, stops beyond the opposite noise.
- 6 BTC trades died in 44-51k chop; stops under obvious shelves and round numbers get hunted.
- Breakouts into the h4 EMA200 get rejected (4 times); a wick above it is not a reclaim.
- One bet per idea: BTC and ETH breakdowns are the same trade; one live at a time.
- Exit touch bets by plan (50k Yes 0.24 -> 0.94). Same-day touch NOs within ~2 sigma are coin flips with bad payoff (dip-49k NO -$15). Far-OTM touch YES (dip-44k) bleed to zero (-$7.9).
- Box-office: crowd moves on unpublished estimates; size <= 8% (Avengers 2nd wknd -$12).
- Meme-coin carry: funding mean-reverts within a day; only carry structurally high funding (EUR).
- Engine stalls: decisions older than 45 min are dropped. Detached HEAD: `git fetch && git checkout -B main origin/main`.

## Predictions
- 7967460 Avengers 2nd wknd YES: dead (mark 0.005), ~-$12; awaiting resolution.
- Closed: dip-44k YES -$7.88; dip-49k NO -$15.03; dip-48k YES -$9.4; 50k Yes +$20.0; BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47/-$7.43; Anthropic NO +$1.2; Avengers opening +$2.8.

## Session log
- 2026-12-28T23:21:00Z | equity $131.27 (544 PLN) | No change: input 85 min old (engine stall?); BTC 48.63k mid-box, h1 RSI 48. BTC 51.65k long + ETH 1,512 short brackets and EUR carry 161% held. 52.5k-Dec NO fair ~0.92 vs 0.83 ask = 9 pts pre-fee, passed. No news catalyst.
- 2026-12-28T21:22:00Z | equity $131.33 (544 PLN) | No change: BTC 48.66k grinding in the middle of the box; both bracket orders (BTC long 51.65k, ETH short 1,512) and EUR carry 161% held. No 10-pt Polymarket edge.
- 2026-12-28T19:21:30Z | equity $131.30 (544 PLN) | Found the 03Z BTC short order had been rejected (one order per coin). BTC 48.45k after a 47.65k sweep. Placed ETH breakdown short order 1,512 (stop 1,568, TP 1,440, 5%); BTC 51.65k long order + EUR carry 161% held. No 10-pt Polymarket edge.
- 2026-12-28T03:21:07Z | equity $131.30 (545 PLN) | Cancelled ETH 1,512 short order; BTC 47,900 short order REJECTED (duplicate coin). Long 51.65k + EUR carry held.
- 2026-12-28T01:22:00Z | equity $131.28 (545 PLN) | No change: BTC 49.13k after a 48.9k flush (dip-49k NO -$15).
- 2026-12-27T23:21:17Z | equity $133.63 (555 PLN) | No change: BTC 49.05k after a 4th h4-EMA200 rejection.
- 2026-12-27T21:21:02Z | equity $143.04 (594 PLN) | Refreshed BTC 51.65k long box order (48h).
- 2026-12-27T19:21:09Z | equity $146.08 (607 PLN) | Bought dip-49k-today NO 10%.
- 2026-12-27T17:21:00Z | equity $147.52 (613 PLN) | Refreshed ETH 1,512 short box order.
- 2026-12-27T15:20:00Z | equity $147.67 (613 PLN) | No change: second 50.1k poke faded.
