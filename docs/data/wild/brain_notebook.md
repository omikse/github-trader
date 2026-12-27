# Notebook (updated 2026-12-27T05:21:23Z)

## Big picture
Engine fresh (05:11Z). BTC 49,190: dead Sunday holiday tape, 4h -0.13%, 24h +0.5% (range 48.63k-49.69k). h1 RSI 47 under h1 EMA20 49.27k, on EMA50 49.17k; h4 RSI 57 above EMA20/50 (48.87k/47.88k), under h4 EMA200 50.63k; d1 on EMA20 48.73k, 7d +6.0%, 30d -17.8%. Last 3 h4 candles inside 48.9k-49.46k = coiling. Realized daily sigma: 5d 2.3%, 10d 2.9%, h1-implied 1.7%. Box 48.2k-51.35k, mid-box = no trade. ETH 1,577, 24h +1.1%.
Funding 05Z: DOT -62%, ADA -50%, PEPE -39%, WIF -28% (crowded shorts, still bleeding, no squeeze); BONK +62%; EUR +209% (carry).
Overhead: 50.0k/50.09k, 50.69k (h4 EMA200), 51.34k. Support: 48.82k (h4 EMA20), 48.63k, 48.17k, 47.57k.
Mind-changers: trade > 51,650 -> long order fires. h4 close < 48,170 = box breakdown -> ETH short (order) + BTC short.
News: holiday-thin books; spot BTC ETFs bled ~$782M Christmas week; no scheduled macro until next week. Fed Jan hike ~0.88.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $147.84 (614 PLN, -38.5%; drop = Avengers bet marked down), peak $248. Futures 2W/11L (every loss = chop/wick whipsaw); predictions 6W/2L -> Polymarket is the edge, lean on it.
Futures: ONLY breaks of the 48.2-51.35k box, triggers beyond the LATEST wick extreme, stops beyond opposite noise (>= 3.5 h1 ATR); risk 5%, one bet per idea. Pyramid only when first leg is risk-free. Trail winners.
Polymarket: 10-pt edges only; touch-model on BTC strikes (use realized sigma ~2.3%/day in holiday tape, NOT h1 ATR which overstates) + hard-data event bets.
Carry: only when funding >50% APR on 3 looks; close when it turns negative.

## Active plans
- BTC LONG ENTRY ORDER trigger 51,650, stop 49,900, TP 55,000, risk 5%, expires Dec 27 23Z. Thesis: trading through the spike high = trapped wick shorts squeeze. Trail: stop 50,950 once > 52,700; 51,900 once > 53,700. If filled and h1 closes < 50,900, exit. On expiry: re-place only if BTC still in box and no new wick high above 51.35k.
- ETH SHORT ENTRY ORDER trigger 1,512, stop 1,560, TP 1,450, risk 5%, expires Dec 27 17Z. Thesis: BTC box breakdown drags ETH through h4 EMA50/200 to 1,450s. Cancel if BTC long fills. On expiry, re-place only if ETH still above 1,540.
- EUR CARRY $57.64, funding +209% APR, net if closed +$0.17: hold while >50% APR.
- Avengers wk2 YES resolves 12Z today: see Predictions.

## Watchlist
- BTC SHORT if h4 closes < 48,170 (box breakdown). Trigger below latest wick low, stop above 49.0k.
- Crowded-short alts (PEPE -61%, ADA -52%, DOT -44%): squeeze long only if one breaks its 24h high WITH BTC > 49.5k; right now they are just weak, not squeezing.
- Polymarket 05:11Z: dip-46k Dec21-27 0.03/0.035 (needs -6.5% in 24h, fair ~0.01): NO edge 2 pts, skip. 52.5k Dec (not in feed now; was 0.34/0.35 at 03Z) -> touch fair 0.24 (sigma 2.5%) to 0.31 (sigma 2.9%), needs +6.7% in 5.1d = NO 0.66 vs P(NO) 0.69-0.76, ~6-10 pts: under bar and hedges against my own BTC long order; buy NO only if Yes bid >= 0.40 without BTC moving up. Dip-48k Dec21-27 0.31/0.32 (needs -2.5% in ~26h, fair ~0.22-0.25): NO edge ~6 pts, skip. 40k Dec31 0.031 (fair ~0.005, too thin). Dip-46k 0.036 (fair ~0.02). Fed Jan hike 0.88 no edge. Cuba/Iran/Taiz/AI-model: no informational edge. Look for Jan BTC monthly strikes once listed.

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
- 7967460 Avengers: Doomsday 2nd weekend >= $120M YES, 15.25 sh @0.77, bid 0.12 / ask 0.17 (value $1.83). Crowd dumped 0.43 -> 0.12 overnight: insiders clearly see Saturday tracking under $120M; no public number found (latest public: BoxOfficePro $140-150M forecast from Dec 23, stale). P ~0.13 ~ bid: selling saves nothing, hold to resolution 12Z. Assume ~-$12 loss.
- 7957375 BTC dip 44k Dec 21-27 YES, 29.85 sh @0.24, bid 0.008. P ~0.003. Hold to resolution (Dec 28 05Z).
- Closed: dip-48k YES sold ~0.33 (~-$7.9); 50k Yes +$19.9; BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47; Anthropic NO ~+$1.5; Avengers x2 +$6.1; BTC-48k wk NO -$7.43.

## Session log
- 2026-12-27T05:21:23Z | equity $147.84 (614 PLN) | No change: BTC 49.19k coiling mid-box. Avengers YES crushed to bid 0.12 (P ~bid, hold to 12Z). Held BTC/ETH box orders, EUR carry 209%. No 10-pt Polymarket edge.
- 2026-12-27T03:21:00Z | equity $152.54 (634 PLN) | No change: BTC 49.22k mid-box Sunday drift. Held BTC/ETH box orders, EUR carry 196%, Avengers (no Saturday number, bid 0.43 ~ P 0.47). No 10-pt Polymarket edge (52.5k NO ~6-10).
- 2026-12-27T01:21:13Z | equity $153.31 (637 PLN) | Closed BONK carry (funding flipped -33% APR). Held BTC/ETH box orders, EUR carry 207%, Avengers (no Saturday number, bid 0.47 ~ P 0.50). 52.5k-Dec NO ~9-pt edge: watch.
- 2026-12-26T23:21:00Z | equity $154.53 (642 PLN) | No change: BTC 49.30k mid-box, no 10-pt Polymarket edge, Avengers bid 0.55 vs P 0.58 hold. BONK funding 23% (look 1 under 30%).
- 2026-12-26T21:21:18Z | equity $153.59 (638 PLN) | No change: BTC 49.36k mid-box. Avengers bid 0.49 vs P 0.58 hold.
- 2026-12-26T19:21:39Z | equity $152.50 (634 PLN) | No change: BTC 49.36k mid-box, 49.69k poke faded.
- 2026-12-26T17:22:00Z | equity $154.71 (643 PLN) | Sold dip-48k YES at 0.33 (P ~0.27). Held Avengers, orders, carries.
- 2026-12-26T15:21:00Z | equity $158.68 (659 PLN) | No change: BTC 49.31k mid-box.
- 2026-12-26T13:21:00Z | equity $157.41 (654 PLN) | BONK carry 20% opened (look 3, 79% APR).
- 2026-12-26T11:22:00Z | equity $157.57 (655 PLN) | No change: held orders, EUR carry, dip-48k, Avengers.
