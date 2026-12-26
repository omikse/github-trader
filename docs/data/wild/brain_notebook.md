# Notebook (updated 2026-12-26T13:21:00Z)

## Big picture
Engine fresh (13:10Z). BTC 49,317: dead holiday drift, 4h +0.16%, 24h -0.85%. h1 RSI 50, on h1 EMA20 49.30k (EMA50 49.06k); h4 RSI 58 above EMA20/50 (48.66k/47.63k), under h4 EMA200 50.94k; d1 on EMA20 48.69k, 7d +5%, 30d -18%. Box 48.2k-51.35k, mid-box = no trade. 24h low 48,628. ETH 1,578.
Funding: BTC flat (+2.6%), PEPE -63%, DOT -32%, AVAX -18% (crowded shorts); BONK +79% (carry opened), EUR +162%.
Overhead: 50.0k, 50.94k (h4 EMA200), 51.34k. Support: 48.7k/48.63k, 48.6k (h4 EMA20), 48.17k, 47.57k.
Mind-changers: trade > 51,650 -> long order fires. h4 close < 48,170 = box breakdown -> ETH short (order) + BTC short.
News: holiday-thin books; spot BTC ETFs bled ~$782M Christmas week (holiday positioning); no scheduled macro until next week. Fed Jan hike ~0.88.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $157.41 (654 PLN, -34.5%), peak $248. Futures 2W/11L (every loss = chop/wick whipsaw); predictions 6W/2L -> Polymarket is the edge, lean on it.
Futures: ONLY breaks of the 48.2-51.35k box, triggers beyond the LATEST wick extreme, stops beyond opposite noise (>= 3.5 h1 ATR); risk 5%, one bet per idea. Pyramid only when first leg is risk-free. Trail winners.
Polymarket: 10-pt edges only; touch-model on BTC strikes (hourly sigma ~0.6%) + hard-data event bets.
Carry: only when funding >50% APR on 3 looks.

## Active plans
- BTC LONG ENTRY ORDER trigger 51,650, stop 49,900, TP 55,000, risk 5%, expires Dec 27 23Z. Thesis: trading through the spike high = trapped wick shorts squeeze. Trail: stop 50,950 once > 52,700; 51,900 once > 53,700. If filled and h1 closes < 50,900, exit.
- ETH SHORT ENTRY ORDER trigger 1,512, stop 1,560, TP 1,450, risk 5%, expires Dec 27 17Z. Thesis: BTC box breakdown drags ETH through h4 EMA50/200 to 1,450s. Cancel if BTC long fills.
- EUR CARRY $57.64, funding +162% APR, net if closed -$0.01.
- BONK CARRY ~20% ($31), opened 13:21Z on look 3 (112/71/79% APR); 79% = 0.22%/day -> break-even ~2.8 days. Close if funding < 30% APR on two looks or negative; review Dec 30. Close when < 50% APR, negative, or capital needed.
- BTC dip-48k YES, Avengers wk2 YES, 44k lottery: see Predictions.

## Watchlist
- BTC SHORT if h4 closes < 48,170 and dip-48k bet already paid (no stacking before).
- PEPE funding -63% APR: crowded short = squeeze long if PEPE breaks 24h high with BTC holding.
- Polymarket 13:10Z (BTC 49.32k): above-50k Dec26 0.08 ask (fair ~0.07), 52.5k Dec 0.37 (fair ~0.33), 40k by Dec31 0.038 (~0.02). No 10-pt edge. Cuba strike Dec31 jumped 0.14->0.25 on reports of strike planning/Nimitz in Caribbean: geopolitics coin-flip, no edge, skip.

## Lessons
- Thin holiday books: breakout orders can fill AND stop in one candle (Dec 25, -$11). Triggers beyond the latest wick, stops beyond the round below.
- 6 BTC trades died in 44-51k chop; stops under obvious shelves/rounds get hunted.
- Breakouts into the h4 EMA200 get rejected; a wick above it is not a reclaim.
- Triggers beyond the stall zone work (48,450 caught +2.7%).
- Exit touch bets by plan (50k Yes 0.24 -> 0.93). Avoid thin same-day strikes.
- Touch bets bought right after a sharp move lose fast when the move stalls (dip-48k 0.54 -> 0.35): my touch model ignores mean reversion after expiry; haircut model P ~20% after a catalyst passes.
- Box-office bets: anchor on same-calendar comps, not narrative. The crowd can move on unpublished estimates: when a market drops 10+ pts with no public number, don't add.
- Engine stalls: decisions older than 45 min dropped. Detached HEAD: `git fetch && git checkout -B main origin/main`.

## Predictions
- 8024785 BTC dip to $48,000 Dec 21-27 YES, 30.8 sh @0.54 (cost 18.04), bid 0.35. Needs -2.7% touch in ~40h; raw touch 2*N(-0.69)=0.49, haircut for holiday calm -> P ~0.40. ~7 pts over bid: hold (selling at 0.35 locks the loss below fair). Sell at >= 0.80 if BTC tags ~48.3k; cut if BTC reclaims 50.4k. Resolves Dec 28 ~05Z.
- 7967460 Avengers: Doomsday 2nd weekend >= $120M YES, 15.2 sh @0.77, bid 0.59. Evidence: Xmas Eve $24.7M, domestic $519.7M; Deadline $110-140M+, Variety earlier $116-127M (straddles the line); comps 5.5-6.5x -> $136-160M. Still no Christmas Day domestic number found (6 searches total). My P ~0.63. Cut if Christmas Day < $40M; hold to resolution (market end Dec 27 12Z; Sunday estimates).
- 7957375 BTC dip 44k Dec 21-27 YES, 29.85 sh @0.24, bid 0.017. P ~0.01. Hold to resolution.
- Closed: 50k Yes +$19.9; BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47; Anthropic NO ~+$1.5; Avengers x2 +$6.1; BTC-48k wk NO -$7.43.

## Session log
- 2026-12-26T13:21:00Z | equity $157.41 (654 PLN) | BONK carry 20% opened (look 3, 79% APR). Held BTC/ETH orders, EUR carry, dip-48k, Avengers. BTC 49.32k mid-box.
- 2026-12-26T11:22:00Z | equity $157.57 (655 PLN) | No change: BTC 49.37k mid-box, no 10-pt Polymarket edge. Held orders, EUR carry 176%, dip-48k (P 0.42 vs 0.35), Avengers (P 0.63 vs 0.60). BONK carry look 2 (71%).
- 2026-12-26T09:21:00Z | equity $161.02 | No change: expiry passed quietly, BTC mid-box 49.1k. BONK carry look 1.
- 2026-12-26T07:24:00Z | equity $165.08 | No change: BTC 48.9k drifting toward dip-48k strike.
- 2026-12-26T05:22:00Z | equity $166.97 | New dip-48k Dec21-27 YES 10% @0.52 (my 0.65).
- 2026-12-26T03:24:00Z | equity $166.82 | Held orders, carry, Avengers.
- 2026-12-26T01:22:00Z | equity $167.74 | Avengers wk2 >=$120M YES 7% @0.77.
- 2026-12-25T23:22:00Z | equity $168.11 | BTC long filled 51,315, stopped 49,975 in one spike minute (-$11.06). New BTC long >51,650.
- 2026-12-25T21:22:00Z | equity $179.09 | Coil pre-expiry: held.
- 2026-12-25T17:21:08Z | equity $179.13 | BTC long stopped 49,125 (-$12.7); new orders.
