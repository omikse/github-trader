# Notebook (updated 2026-12-29T11:22:00Z)

## Big picture
Input 11:10Z (fresh). BTC 48,214: rolling over, h1 RSI 38, lost h4 EMA20 48.79k and d1 EMA20 48.71k, sitting just above 24h low 48,067 and h4 EMA50 48.28k; h4 EMA200 49.93k caps; d1 EMA50 54.74k, 30d -19.6%. Daily bear, 4h tilting down, holiday-thin. Funding ~flat (-3% APR).
ETH 1,546 gave back the whole push: last h4 close 1,554, current h4 at 1,546 (cancel line 1,545 on an h4 CLOSE). Leadership fading.
Alts weak: XRP 0.754 / DOGE 0.0461 h1 RSI ~30 at 24h lows; NEAR +5% the lone strong one.
Funding: BONK +54%, NEAR +28%, PAXG +23%, WIF +22%, DOT -33%, LINK -15%, EUR +160% (carry).
BTC levels: overhead 48.8k, 49.25k, 49.9k. Support 48.07k, 47.65k sweep low (short trigger 47.4k), 46.4k / 45.0k.
Realized BTC vol: 14d 2.6%/day, 30d 4.7%/day -> touch-model fair values uncertain; demand bigger edge.
Mind-changers: ETH h4 close < 1,545 = cancel long. BTC < 47,600 = bears in control (short order fires).
News: year-end recaps only (BTC/ETH ETF outflows, XRP/SOL ETF inflows). Fed Jan hike ~0.87. Thin books until Jan 2.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $131.38 (544 PLN, -45.4%), peak $248. Futures 2W/11L (chop/wick whipsaws); predictions 6/11, net -$18 -> only genuine 10-pt mispricings.
Futures: ONLY breaks of the range, triggers beyond the LATEST wick extreme AND the round number, stops beyond opposite noise (>= 3.5 h1 ATR); risk 5%, one bet per idea. Pyramid only once the first leg is risk-free. Trail winners.
ENGINE: one resting order per coin. To bracket both sides, use two different coins (BTC long box-top / ETH short breakdown).
Polymarket: 10-pt edges only (after fees); touch model, realized daily sigma ~2.5%.
Carry: only funding >50% APR on 3 looks; close when <50% twice or negative.

## Active plans
- ETH LONG ENTRY ORDER trigger 1,602, stop 1,556, TP 1,680, risk 5%, expires Dec 31 ~05Z. ETH-leads breakout above the Dec 25 top close + 1,600. If filled: stop to 1,585 once > 1,635; to 1,610 once > 1,660; consider moving TP up/trailing above 1,672. Exit if h4 closes < 1,560 after fill. Cancel unfilled if ETH h4 closes < 1,545.
- BTC SHORT ENTRY ORDER trigger 47,400, stop 49,300, TP 45,100, risk 5%, expires Dec 31 ~05Z. Breakdown below the 47.65k sweep low. If filled: stop to 48,300 once < 46,400; to 47,300 once < 45,700. Exit if h4 closes > 48,500 after fill. Two coins = bracket (one order per coin rule).
- EUR CARRY $57.64, funding +160% APR, net if closed +$0.81: hold while >50%.
- (Cancelled 05:21Z: ETH 1,512 short (cancel rule hit) and BTC 51,650 long (upside now via nearer ETH order; one bet per idea).)

## Watchlist
- BTC box-top long (51.65k) only if ETH long is filled AND risk-free (pyramid), or BTC h4 close > 50.1k.
- Crowded-long alts (LTC/WIF/NEAR +24-28% funding, h4 RSI weak): short only on a break of their 24h low WITH BTC < 47.6k.
- Polymarket (2.7 days left, BTC 48.2k): dip-47.5k 0.72/0.73 (fair 0.72-0.76, none); dip-45k 0.19/0.20 -> NO ask 0.81 vs fair 0.84-0.91 (sigma 2.5-3%) = <10 pts after fee, PASS (old <=0.82 rule assumed BTC 48.7k; BTC now closer to 45k, so re-priced: buy NO only if ask <= 0.78 with BTC >= 48k); reach-52.5k NO ask 0.91 vs fair ~0.94 (pass); Fed Jan hike 0.87 (fair ~0.88); OpenAI best model 0.83 (no edge). Look for Jan 2027 BTC strikes once listed.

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
- None held (Avengers 2nd wknd YES no longer listed; written off ~-$12).
- Closed: dip-44k YES -$7.88; dip-49k NO -$15.03; dip-48k YES -$9.4; 50k Yes +$20.0; BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47/-$7.43; Anthropic NO +$1.2; Avengers opening +$2.8.

## Session log
- 2026-12-29T11:22:00Z | equity $131.40 (546 PLN) | No change: BTC 48.21k rolling over toward 48.07k/47.65k, ETH 1,546 at the 1,545 cancel line (no h4 close below yet). ETH 1,602 long + BTC 47,400 short + EUR carry 160% held. Dip-45k NO 0.81 re-priced: <10-pt edge, passed.
- 2026-12-29T09:22:00Z | equity $131.38 (544 PLN) | No change: BTC 48.72k faded to h4/d1 EMA20, ETH 1,560 rejected at 1,585 but above 1,545 cancel line. ETH 1,602 long + BTC 47,400 short brackets and EUR carry 167% held. No 10-pt Polymarket edge, no news catalyst.
- 2026-12-29T07:23:00Z | equity $131.35 (544 PLN) | No change: input 60 min old (engine stall?); BTC 49.0k stalled under 49.25k, ETH 1,575 paused below 1,585. ETH 1,602 long + BTC 47,400 short brackets and EUR carry 177% held. No 10-pt Polymarket edge, no news catalyst.
- 2026-12-29T05:21:01Z | equity $131.33 (544 PLN) | ETH h4 closed 1,581 > 1,580: cancelled ETH 1,512 short + BTC 51.65k long; placed ETH long 1,602 (stop 1,556, TP 1,680, 5%) and BTC breakdown short 47,400 (stop 49,300, TP 45,100, 5%). EUR carry 176% held. No 10-pt Polymarket edge.
- 2026-12-29T03:22:00Z | equity $131.31 (544 PLN) | No change: BTC 48.85k stalled under 49.23k, mid-box; ETH 1,575 below the 1,580 cancel line. BTC 51.65k long + ETH 1,512 short orders + EUR carry 173% held. No 10-pt Polymarket edge.
- 2026-12-29T01:21:19Z | equity $131.29 (544 PLN) | No change: BTC 49.1k drifting up toward 49.6k/h4 EMA200 50.06k, ETH 1,578 strong (short order thesis on watch). BTC 51.65k long + ETH 1,512 short + EUR carry 174% held. No 10-pt Polymarket edge, no news catalyst.
- 2026-12-28T23:21:00Z | equity $131.27 (544 PLN) | No change: input 85 min old (engine stall?); BTC 48.63k mid-box, h1 RSI 48. BTC 51.65k long + ETH 1,512 short brackets and EUR carry 161% held. 52.5k-Dec NO fair ~0.92 vs 0.83 ask = 9 pts pre-fee, passed. No news catalyst.
- 2026-12-28T21:22:00Z | equity $131.33 (544 PLN) | No change: BTC 48.66k grinding in the middle of the box; both bracket orders (BTC long 51.65k, ETH short 1,512) and EUR carry 161% held. No 10-pt Polymarket edge.
- 2026-12-28T19:21:30Z | equity $131.30 (544 PLN) | Found the 03Z BTC short order had been rejected (one order per coin). BTC 48.45k after a 47.65k sweep. Placed ETH breakdown short order 1,512 (stop 1,568, TP 1,440, 5%); BTC 51.65k long order + EUR carry 161% held. No 10-pt Polymarket edge.
- 2026-12-28T03:21:07Z | equity $131.30 (545 PLN) | Cancelled ETH 1,512 short order; BTC 47,900 short order REJECTED (duplicate coin). Long 51.65k + EUR carry held.
