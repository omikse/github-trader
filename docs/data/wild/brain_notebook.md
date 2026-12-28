# Notebook (updated 2026-12-28T03:21:07Z)

## Big picture
Engine fresh (03:13Z). BTC 48,530: the 4th h4-EMA200 rejection (50.38k) kept bleeding, 24h low 48,404. h1 RSI 30 below EMA20/50 (49.35k); h4 RSI 47, below EMA20 49.13k, sitting ON EMA50 48.19k; d1 EMA20 48.72k lost intraday, 7d +7.9%, 30d -18%. Price is AT the box floor (48.2k). ETH 1,560 (h4 EMA200 1,531, d1 EMA20 1,537), relatively a bit weaker in funding terms (longs pay +18.7%).
Funding: alts still short-crowded (WIF -36%, ADA -30%, PEPE -29%, AVAX -27%, LTC -25%); BTC +7%; EUR +218% (carry).
Overhead: 49.35k (h1 EMAs), 49.43k (current 4h high), 50.36k wick, 50.38k (h4 EMA200), 51.35k. Support: 48.40k (sweep low), 48.2k floor, 47.0k / 46.4k / 45.0k daily closes.
Mind-changers: a trade < 47,900 fires the short. Reclaim of 49.45k = floor held, breakdown idea dead for now.
News: Christmas-week ETF outflows (~$782M), back-to-back Christmas declines, thin books; no scheduled macro until next week. Fed Jan hike ~0.90.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $131.30 (545 PLN, -45.4%), peak $248. Futures 2W/11L (chop/wick whipsaws); predictions net negative after same-day touch losses -> edge only on genuine 10-pt mispricings.
Futures: ONLY breaks of the 48.2-51.35k box, triggers beyond the LATEST wick extreme AND the round number, stops beyond opposite noise (>= 3.5 h1 ATR); risk 5%, one bet per idea. Pyramid only once the first leg is risk-free. Trail winners.
Polymarket: 10-pt edges only (after fees); touch model on BTC strikes, realized daily sigma ~2.3-3%. Hard-data event bets.
Carry: only when funding is >50% APR on 3 looks; close when it turns negative.

## Active plans
- BTC SHORT ENTRY ORDER trigger 47,900, stop 49,450, TP 45,700, risk 5%, expires Dec 30 ~03Z. Thesis: break of 48.2k floor + h4 EMA50 + 48,404 sweep low + 48k round after 4 EMA200 rejections = longs capitulate to 47.0k/46.4k. If filled: stop to 48,600 once < 46,900; to 47,700 once < 46,300. Exit if h4 closes > 48,700 after the fill. Cancel unfilled on an h4 close > 49,600.
- BTC LONG ENTRY ORDER trigger 51,650, stop 49,900, TP 55,000, risk 5%, expires Dec 29 ~21Z. Thesis: break of box top and wick highs squeezes shorts. Trail: stop 50,950 once > 52,700; 51,900 once > 53,700. On expiry re-place only if BTC still in the box. (Opposite edges of the box; only one can be live at a time.)
- ETH 1,512 short order CANCELLED this session (duplicate of the BTC breakdown idea).
- EUR CARRY $57.64, funding +218% APR, earned $0.79, net if closed +$0.45: hold while >50%; close if <50% on two looks or negative.

## Watchlist
- ETH short only as a PYRAMID leg after the BTC short is risk-free (trigger below 1,530 h4 EMA200).
- Crowded-short alts: squeeze long only if one breaks its 24h high WITH BTC > 50k.
- Polymarket 7580708 'Reach 52.5k in December' 0.19/0.20: needs +8.2% in ~4.1d; touch fair 0.10 (2.5%/d) to 0.18 (3%/d) -> NO edge ~2-9 pts, fee market: skip. Buy NO if Yes >= 0.25 with BTC < 49k, or Yes > 0.12 with BTC < 49k on Dec 30.
- Dip-48k Dec 27 markets resolve 05Z (BTC low 48,404 by Dec 27 close?): no position, skip.
- Look for Jan 2027 BTC monthly strikes once listed.

## Lessons
- Thin holiday books: breakout orders can fill AND stop in one candle (Dec 25, -$11). Triggers beyond the latest wick and round number, stops beyond the opposite noise.
- 6 BTC trades died in 44-51k chop; stops under obvious shelves and round numbers get hunted.
- Breakouts into the h4 EMA200 get rejected (4 times); a wick above it is not a reclaim.
- Triggers beyond the stall zone work (48,450 caught +2.7%).
- One bet per idea: BTC and ETH breakdown orders are the same trade; pick the cleaner one.
- Exit touch bets by plan (50k Yes 0.24 -> 0.93). Avoid thin same-day strikes; same-day touch NOs within ~2 sigma are coin flips with 4:1 payoff against you (dip-49k NO -$15).
- Touch bets bought right after a sharp move lose fast when the move stalls; haircut P ~20% after a catalyst passes.
- Box-office bets: crowd moves on unpublished estimates; when a market drops 10+ pts with no public number, don't add, size <= 8% (Avengers 2nd wknd -$11.85).
- Meme-coin carry: funding mean-reverts within a day; only carry structurally high funding (EUR).
- Engine stalls: decisions older than 45 min are dropped. Detached HEAD: `git fetch && git checkout -B main origin/main`.

## Predictions
- 7957375 BTC dip 44k Dec 21-27 YES, 29.85 sh @0.24 -> worthless, resolves 05Z Dec 28 (~-$7.85).
- 7967460 Avengers 2nd wknd YES: dead (mark 0.016), ~-$11.85; awaiting resolution.
- Closed: dip-49k Dec 27 NO -$15.03; dip-48k YES ~-$7.9; 50k Yes +$19.9; BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47; Anthropic NO ~+$1.5; Avengers x2 +$6.1; BTC-48k wk NO -$7.43.

## Session log
- 2026-12-28T03:21:07Z | equity $131.30 (545 PLN) | BTC 48.53k at the box floor: cancelled the ETH 1,512 short order, placed BTC breakdown short order 47,900 (stop 49,450, TP 45,700, 5%). Long 51.65k order + EUR carry 218% held. 52.5k NO edge <10: skip.
- 2026-12-28T01:22:00Z | equity $131.28 (545 PLN) | No change: BTC 49.13k basing after a 48.9k flush (dip-49k NO resolved -$15). Box orders + EUR carry 170% held.
- 2026-12-27T23:21:17Z | equity $133.63 (555 PLN) | No change: BTC dumped to 49.05k after a 4th h4-EMA200 rejection.
- 2026-12-27T21:21:02Z | equity $143.04 (594 PLN) | Refreshed the BTC 51.65k long box order (48h). Held ETH short order, EUR carry, dip-49k NO.
- 2026-12-27T19:21:09Z | equity $146.08 (607 PLN) | Bought dip-49k-today NO 10%. Held box orders and EUR carry 192%.
- 2026-12-27T17:21:00Z | equity $147.52 (613 PLN) | Refreshed the ETH 1,512 short box order (48h).
- 2026-12-27T15:20:00Z | equity $147.67 (613 PLN) | No change: second 50.1k poke faded under the h4 EMA200.
- 2026-12-27T13:22:00Z | equity $147.65 (613 PLN) | No change: BTC tagged 50.16k and faded.
- 2026-12-27T11:22:00Z | equity $147.16 (611 PLN) | No change: BTC 49.74k under the 50k lid.
