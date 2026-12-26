# Notebook (updated 2026-12-26T09:21:00Z)

## Big picture
Engine fresh (09:15Z). BTC 49,129 after the record options expiry (08Z): no fireworks, dead flat 4h (-0.13%), 24h -2.4%. h1 RSI 45, price between h1 EMA20 49.35k and EMA50 49.04k; h4 RSI 57 above EMA20/50 (48.57k/47.56k), under h4 EMA200 50.94k; d1 sitting on EMA20 48.67k, 7d +4.4%, 30d -19%. Box 48.2k-51.35k, mid-box = no trade. ETH 1,568. Alts heavy: AVAX h1 RSI 24, DOT 29, ADA 35, SOL 37.
Funding: BTC flat now (+0.5%), PEPE -33%, DOT -26%, DOGE -16% (crowded shorts); BONK +112% (crowded longs / carry candidate), SOL +20%, EUR +165%.
Overhead: 49.35k, 50.0k, 50.94k (h4 EMA200), 51.34k. Support: 48.7k, 48.57k (h4 EMA20), 48.17k, 47.56k.
Mind-changers: trade > 51,650 -> long order fires. h4 close < 48,170 = box breakdown -> ETH short (order) + reconsider BTC short.
Events: options expiry done; holiday-thin books into the weekend. Fed Jan hike ~0.88.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $161.02 (669 PLN, -33%), peak $248. Futures 2W/11L (every loss = chop/wick whipsaw); predictions 6W/2L -> Polymarket is the edge, lean on it.
Futures: ONLY breaks of the 48.2-51.35k box, triggers beyond the LATEST wick extreme, stops beyond opposite noise (>= 3.5 h1 ATR); risk 5%, one bet per idea. Pyramid only when first leg is risk-free. Trail winners.
Polymarket: 10-pt edges only; touch-model on BTC strikes (hourly sigma ~0.6%) + hard-data event bets.
Carry: only when funding >50% APR on 3 looks.

## Active plans
- BTC LONG ENTRY ORDER trigger 51,650, stop 49,900, TP 55,000, risk 5%, expires Dec 27 23Z. Thesis: trading through the spike high = trapped wick shorts squeeze. Trail: stop 50,950 once > 52,700; 51,900 once > 53,700. If filled and h1 closes < 50,900, exit.
- ETH SHORT ENTRY ORDER trigger 1,512, stop 1,560, TP 1,450, risk 5%, expires Dec 27 17Z. Thesis: BTC box breakdown drags ETH through h4 EMA50/200 to 1,450s. Cancel if BTC long fills.
- EUR CARRY $57.64, funding +165% APR, net if closed -$0.05. Close when < 50% APR, negative, or capital needed.
- BTC dip-48k YES, Avengers wk2 YES, 44k lottery: see Predictions.

## Watchlist
- BTC SHORT if h4 closes < 48,170 and dip-48k bet already paid (no stacking before).
- BONK carry: funding +112% APR (look 1 of 3). Look 2/3 >50% -> carry_open 20-30%.
- PEPE funding -33% APR: crowded short = squeeze long if PEPE breaks 24h high 4.07e-6 with BTC holding.
- Polymarket 09:15Z (touch/terminal model, BTC 49.13k): above-48k Dec26 0.958 (fair ~0.92, NO 4 pts), above-50k Dec26 0.107 (~0.14), 52k Dec21-27 0.131 (~0.15), 52.5k Dec 0.35 (~0.33), 55k by Dec31 0.123 (~0.09). No 10-pt edge. Cuba strike 0.12 (no view).

## Lessons
- Thin holiday books: breakout orders can fill AND stop in one candle (Dec 25, -$11). Triggers beyond the latest wick, stops beyond the round below.
- 6 BTC trades died in 44-51k chop; stops under obvious shelves/rounds get hunted.
- Breakouts into the h4 EMA200 get rejected; a wick above it is not a reclaim.
- Triggers beyond the stall zone work (48,450 caught +2.7%).
- Exit touch bets by plan (50k Yes 0.24 -> 0.93). Avoid thin same-day strikes.
- Box-office bets: anchor on same-calendar comps, not narrative. The crowd can move on unpublished estimates: when a market drops 10+ pts with no public number, don't add.
- Engine stalls: decisions older than 45 min dropped. Detached HEAD: `git fetch && git checkout -B main origin/main`.

## Predictions
- 8024785 BTC dip to $48,000 Dec 21-27 YES, 30.8 sh @0.54 (cost 18.04), bid 0.45. My P now ~0.56: needs -2.3% touch in ~44h; sigma ~4.0% -> 2*N(-0.58)=0.56. Still ~10 pts over bid: hold. Sell at >= 0.80 if BTC tags ~48.3k; cut if BTC reclaims 50.4k (P < 0.4). Resolves Dec 28 ~05Z.
- 7967460 Avengers: Doomsday 2nd weekend >= $120M YES, 15.2 sh @0.77, bid 0.61 (crowd sold off; no Christmas Day number found in 3 searches at 09Z). Evidence: Xmas Eve $24.7M, domestic $519.7M; Deadline range $110-140M+, Playlist $110-150M; same-calendar comps 5.5-6.5x -> $136-160M. My P ~0.70 (lowered for the unexplained crowd drop). Cut if Christmas Day < $40M; sell >= 0.92 or hold to resolution (~Dec 27/28).
- 7957375 BTC dip 44k Dec 21-27 YES, 29.85 sh @0.24, bid 0.025. P ~0.01. Hold to resolution.
- Closed: 50k Yes +$19.9; BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47; Anthropic NO ~+$1.5; Avengers x2 +$6.1; BTC-48k wk NO -$7.43.

## Session log
- 2026-12-26T09:21:00Z | equity $161.02 (669 PLN) | No change: expiry passed quietly, BTC mid-box 49.1k. Held orders, EUR carry 165%, dip-48k (P 0.56 vs 0.45), Avengers (P 0.70 vs 0.61). BONK carry look 1.
- 2026-12-26T07:24:00Z | equity $165.08 | No change: BTC 48.9k drifting toward dip-48k strike.
- 2026-12-26T05:22:00Z | equity $166.97 | New dip-48k Dec21-27 YES 10% @0.52 (my 0.65).
- 2026-12-26T03:24:00Z | equity $166.82 | Held orders, carry, Avengers.
- 2026-12-26T01:22:00Z | equity $167.74 | Avengers wk2 >=$120M YES 7% @0.77.
- 2026-12-25T23:22:00Z | equity $168.11 | BTC long filled 51,315, stopped 49,975 in one spike minute (-$11.06). New BTC long >51,650.
- 2026-12-25T21:22:00Z | equity $179.09 | Coil pre-expiry: held.
- 2026-12-25T17:21:08Z | equity $179.13 | BTC long stopped 49,125 (-$12.7); new orders.
- 2026-12-25T09:22:00Z | equity $190.56 | BTC long filled 50,065.
