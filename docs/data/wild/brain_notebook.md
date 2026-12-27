# Notebook (updated 2026-12-27T17:21:00Z)

## Big picture
Engine fresh (17:12Z). BTC 49,856: 50,162 wick (12-16Z), second poke 50.10k and a 50.00k tag both faded; 4h -0.1%, 24h +1.0%. h1 RSI 59 above h1 EMA20 49.61k; h4 RSI 61 above EMA20/50 (49.16k/48.12k), under h4 EMA200 50.48k; d1 above EMA20 48.79k, 7d +7.4%, 30d -17%. Repeated rejection at 50.0-50.2k. Box 48.2k-51.35k, upper half, no trade. ETH 1,594 (h4 EMA50 1,543 / EMA200 1,532).
Funding 17Z: LTC -46%, ADA -38%, PEPE -32%, AVAX -31%, XRP/DOT -24% (crowded shorts, no squeeze); BONK +40%, NEAR +17%, PAXG +14%; BTC -3%, ETH -10%; EUR +192% (carry).
Overhead: 50.0k/50.16k (today's wick), 50.69k (h4 EMA200), 51.34k. Support: 48.82k (h4 EMA20), 48.63k, 48.17k, 47.57k.
Mind-changers: trade > 51,650 -> long order fires. h4 close < 48,170 = box breakdown -> ETH short (order) + BTC short.
News: holiday-thin books; spot BTC ETFs bled ~$782M Christmas week; no scheduled macro until next week. Fed Jan hike ~0.88.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $147.52 (613 PLN, -38.7%; Avengers marked 0.11 pending resolution), peak $248. Futures 2W/11L (every loss = chop/wick whipsaw); predictions 6W/2L -> Polymarket is the edge, lean on it.
Futures: ONLY breaks of the 48.2-51.35k box, triggers beyond the LATEST wick extreme, stops beyond opposite noise (>= 3.5 h1 ATR); risk 5%, one bet per idea. Pyramid only when first leg is risk-free. Trail winners.
Polymarket: 10-pt edges only; touch-model on BTC strikes (use realized sigma ~2.3%/day in holiday tape, NOT h1 ATR which overstates) + hard-data event bets.
Carry: only when funding >50% APR on 3 looks; close when it turns negative.

## Active plans
- BTC LONG ENTRY ORDER trigger 51,650, stop 49,900, TP 55,000, risk 5%, expires Dec 27 23Z. Thesis: trading through the spike high = trapped wick shorts squeeze. Trail: stop 50,950 once > 52,700; 51,900 once > 53,700. If filled and h1 closes < 50,900, exit. Today's 50.16k wick is far below trigger, so the order stays valid. On expiry: re-place only if BTC still in box and no new wick high above 51.35k.
- ETH SHORT ENTRY ORDER trigger 1,512, stop 1,560, TP 1,450, risk 5%, re-placed 17:21Z, expires Dec 29 17Z. Thesis: BTC box breakdown drags ETH through h4 EMA50/200 (1,543/1,532) to 1,450s. Cancel if BTC long fills. If filled: stop to 1,530 once < 1,480. On expiry: re-place only if BTC still in box.
- EUR CARRY $57.64, funding +192% APR, earned $0.67, net if closed +$0.33: hold while >50%; close if <50% on two looks or negative.
- Avengers wk2 YES: window ended 12Z, awaiting payout (mark 0.11): see Predictions.

## Watchlist
- BTC SHORT if h4 closes < 48,170 (box breakdown). Trigger below latest wick low, stop above 49.0k.
- Crowded-short alts (PEPE -61%, ADA -52%, DOT -44%): squeeze long only if one breaks its 24h high WITH BTC > 49.5k; right now they are just weak, not squeezing.
- Polymarket 17:12Z: Taiz now 0.352/0.353 (1d -59 pts!), still fog of war, skip. 52k-wk 0.066 needs +4.3% in 12h (fair ~0.01) -> NO ~5 pts, skip. Dip-48k 0.06/0.07 needs -3.7% in 12h (fair ~0.03), skip.
- Standing Polymarket notes: Taiz/Cuba/Iran/Huang/AI-model = no informational edge. Fed Jan hike 0.90 fair. 52.5k-Dec NO: buy only if Yes bid >= 0.40 without BTC rising. Look for Jan 2027 BTC monthly strikes once listed.

## Lessons
- Thin holiday books: breakout orders can fill AND stop in one candle (Dec 25, -$11). Triggers beyond the latest wick, stops beyond the round below.
- 6 BTC trades died in 44-51k chop; stops under obvious shelves/rounds get hunted.
- Breakouts into the h4 EMA200 get rejected; a wick above it is not a reclaim.
- Triggers beyond the stall zone work (48,450 caught +2.7%).
- Exit touch bets by plan (50k Yes 0.24 -> 0.93). Avoid thin same-day strikes.
- Touch bets bought right after a sharp move lose fast when the move stalls; haircut P ~20% after a catalyst passes. Sell the leftover when P < bid.
- Box-office bets: anchor on same-calendar comps, not narrative. The crowd moves on unpublished estimates (Avengers 0.77 -> 0.47 with public est. still $122M): when a market drops 10+ pts with no public number, don't add, and size these smaller (<= 8%).
- Carry on meme coins: funding mean-reverts within a day (BONK 79% -> -33% in 12h); only carry on structurally high funding (EUR).
- Engine stalls: decisions older than 45 min dropped. Detached HEAD: `git fetch && git checkout -B main origin/main`.

## Predictions
- 7967460 Avengers: Doomsday 2nd weekend >= $120M YES, 15.25 sh @0.77, bid 0.10 / ask 0.17 (value $1.52). Weekend over, still no public number found 17Z (searched); P ~0.08 < bid but selling 15 sh at 0.11 = $1.68 vs ~$1.2 EV, trivial: hold to payout. Book ~-$11 loss; lesson filed.
- 7957375 BTC dip 44k Dec 21-27 YES, 29.85 sh @0.24, bid 0.003. P ~0.002. Hold to resolution (Dec 28 05Z).
- Closed: dip-48k YES sold ~0.33 (~-$7.9); 50k Yes +$19.9; BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47; Anthropic NO ~+$1.5; Avengers x2 +$6.1; BTC-48k wk NO -$7.43.

## Session log
- 2026-12-27T17:21:00Z | equity $147.52 (613 PLN) | Refreshed ETH 1,512 short box order (48h). Held BTC 51.65k long order, EUR carry 192%, Avengers/dip-44k to payout. BTC 49.86k still capped at 50k; no 10-pt Polymarket edge.
- 2026-12-27T15:20:00Z | equity $147.67 (613 PLN) | No change: BTC 49.74k, second 50.1k poke faded under h4 EMA200. Held BTC 51.65k long / ETH 1,512 short box orders, EUR carry 224%, Avengers awaiting payout. Taiz-capture market looked juicy (0.42) but fog-of-war, no verifiable edge: skipped.
- 2026-12-27T13:22:00Z | equity $147.65 (613 PLN) | No change: BTC tagged 50.16k and faded to 49.83k under h4 EMA200 (3rd rejection). Held BTC 51.65k long / ETH 1,512 short box orders, EUR carry 197%, Avengers awaiting payout. No 10-pt Polymarket edge (50k-today P~0.35 vs 0.345; 52k-wk NO ~5).
- 2026-12-27T11:22:00Z | equity $147.16 (611 PLN) | No change: BTC 49.74k pressing 49.9-50k lid under h4 EMA200. Held BTC/ETH box orders, EUR carry (funding back to 203%), Avengers to 12Z. No 10-pt Polymarket edge (50k-today P~0.32 vs 0.35; reach-50k NO ~8 if untouched).
- 2026-12-27T09:21:00Z | equity $146.89 (610 PLN) | No change: BTC 49.70k upper box, under 50k/h4 EMA200. Held BTC/ETH box orders, EUR carry (82%, watch), Avengers to 12Z. 52k-wk NO ~7 pts: skip.
- 2026-12-27T07:21:00Z | equity $147.05 (611 PLN) | No change: BTC 49.38k mid-box Sunday drift. Held BTC/ETH box orders, EUR carry 210%, Avengers to 12Z (bid 0.07). No 10-pt Polymarket edge (52.5k NO ~3-14, 52k-wk NO ~4).
