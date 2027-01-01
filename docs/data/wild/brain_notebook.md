# Notebook (updated 2027-01-01T07:22:00Z)

## Big picture
Input 05:14Z Jan 1 (fresh): BTC 49,150 (h1 RSI 41, h1 EMA20 49.5k overhead, h4 EMA20 49.3k / EMA200 49.0k pinned), ETH 1,592; last two 4h candles 49,042-49,434 = tight coil, 24h range BTC 48,768-51,372, ETH 1,573-1,654. PEPE funding -52%, SUI -35%, DOT -22% (crowded shorts), NEAR +44% (NEAR +1.3% 4h, 2.527), PAXG +44%. Context: year-end flush 51.2k -> 48.77k; range 48,140-51,674; d1 EMA20 48.9k below, d1 EMA50 54.1k above; ETH held better. Alt funding deeply NEGATIVE (SOL -70%, PEPE -48%, AVAX -25%, DOGE -19%) = crowded shorts, squeeze fuel if the market turns up.
Mind-changers: BTC < 48k = Dec 30-31 rally fully reversed, back to the 44-48k bear box; BTC h4 close > 50.2k = flush was a shakeout.
News: BTC worst quarter since 2022 (-46% Q4), "burned investors" mood, Jan-bounce talk, no catalyst. Fed Jan hike 0.90.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $132.51 (555 PLN, -44.9%), peak $248. Equity unchanged since 17:22 Dec 31. Futures 3W/12L (chop whipsaws; winners came from range breaks beyond wick+round number). Predictions 6/11 -> only genuine 10-pt mispricings.
Futures: ONLY breaks of a range, triggers beyond the LATEST wick extreme AND the round number, stops ~3-3.5 h1 ATR beyond; risk 4-5%, one bet per idea. Bracket both sides with two coins when direction is unclear (one resting order per coin). Pyramid only once the first leg is risk-free. Trail winners.
Polymarket: 10-pt edges only (after fees); touch model with ~3-4%/day vol (30d realized 4.8%, 14d 2.8%).
Carry: only funding >50% APR on 3 looks (positive); none now - funding negative almost everywhere.

## Active plans
- BTC SHORT ENTRY ORDER: trigger 47,950 (beyond 48,140 low + 48k), stop 49,400, TP 45,800, risk 4%, expires Jan 2 17Z. If filled: cancel ETH long order; trail stop to 48,400 once < 46,800. Cancel if BTC h4 closes > 50.2k first.
- ETH LONG ENTRY ORDER: trigger 1,668 (beyond 1,657.78 wick), stop 1,610, TP 1,760, risk 4%, expires Jan 2 17Z. If filled: cancel BTC short order; trail stop to 1,668 once > 1,720. Cancel if BTC breaks < 48k first.
- Both orders are one bracket = one idea (range resolution). Never both filled: cancel the loser side next session.
- CONFIRMED 06:19Z Jan 1 (input 61 min stale at 07:20Z, engine stalled since 06:24 handover): both orders still resting (BTC qty 0.00353, ETH qty 0.0886, expire Jan 2 19:21Z).

## Watchlist
- Pyramid: after a bracket fill turns risk-free, add a second leg beyond the next wick (BTC 46.4k / ETH 1,700).
- NEAR re-entry: only on a new high > 2.70 with funding still < +30%.
- Short-squeeze long on SOL/PEPE (funding -50..-70%): only on an h1 close above h4 EMA20 (SOL 59.95) with BTC firm - not now.
- WIF fade: short only after h1 close < 0.1134 with BTC weak (now 0.1144, funding +27% - watch).
- Iran Dec31 (0.11) vs Jan8 (0.30) inversion persists; rules unverified, no fresh news - pass unless rule text read.
- Polymarket 07:20Z: BTC>48k Jan 1 ask 0.923 (2.4% cushion, ~10h) - pass; Iran Jan2 0.91/Jan3 0.87/Jan31 0.53 - pass; Fed hike 0.92 - pass.
- Polymarket 05:22Z: BTC>48k Jan 1 ask 0.902 (pass, 2.4% cushion ~12h); earlier 03:21Z: BTC>48k Jan 1 ask 0.905 vs ~0.88 (2.6% cushion, ~14h) - pass; BTC>50k Jan 1 ask 0.22 vs ~0.2 - pass; Iran Jan1 0.94/Jan2 0.83/Jan3 0.79/Jan31 0.54, searches show no fresh breakdown news, rules unverified - pass. Fed Jan hike 0.91 - no edge. Musk tweet buckets: no data edge - pass.
- NEAR 2.527 bouncing (+1.3% 4h) but below 2.70 high; funding +44% - no re-entry.
- SOL sits ON h4 EMA20 (59.96 vs 59.95) but BTC not firm and h1 EMAs flat at 60.07-60.10 - squeeze long not triggered.

## Lessons
- Engine allows ONE resting order per coin; bracket with two coins, check result field.
- Thin holiday books: breakout orders can fill AND stop in one candle (Dec 25, -$11).
- Breakout orders beyond wick+round number worked (NEAR 2.43 -> +$4.25, BTC 50,350 briefly) once the range resolved; but year-end profit-taking can retrace a whole breakout in hours: BTC stop 49.7k under the base got taken (-$3.26). Trail faster on BTC breakouts into the d1 EMA50 zone.
- 6 BTC trades died in 44-51k chop; stops under obvious shelves and round numbers get hunted.
- Breakouts into the h4 EMA200 get rejected -> targets at/just above EMA200.
- One bet per idea: BTC and ETH same-direction trades are the same trade (also Polymarket touch bets).
- Relative-strength alt breakout with unloaded funding (NEAR) beat BTC range trades; locking profit with a raised stop paid (+$4.25 instead of round trip).
- Exit touch bets by plan. Same-day touch NOs within ~2 sigma are coin flips with bad payoff. Far-OTM touch YES bleed.
- Carry: only structurally high funding; close on rule.
- Engine stalls: decisions older than 45 min are dropped -> during a stall, change nothing. Detached HEAD: `git fetch && git checkout -B main origin/main`.

## Predictions
- None held.
- Closed: dip-44k YES -$7.88; dip-49k NO -$15.03; dip-48k YES -$9.4; 50k Yes +$20.0; BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47/-$7.43; Anthropic NO +$1.2; Avengers opening +$2.8; Avengers 2nd wknd ~-$12.

## Session log
- 2027-01-01T07:22:00Z | equity $132.52 (555 PLN) | ENGINE STALLED (input 06:19Z, 61 min old). No change: bracket resting (BTC short <47,950 / ETH long >1,668). BTC 49.16k still coiling 49.04-49.43k.
- 2027-01-01T05:22:00Z | equity $132.52 (555 PLN) | No change: bracket resting (BTC short <47,950 / ETH long >1,668). BTC 49.15k coiling 49.04-49.43k; no fresh news, no 10-pt Polymarket edge.
- 2027-01-01T03:21:00Z | equity $132.51 (555 PLN) | No change: bracket resting (BTC short <47,950 / ETH long >1,668). BTC 49.27k coiling 49.05-49.43k on h4 EMAs; no news, no 10-pt Polymarket edge.
- 2027-01-01T01:24:00Z | equity $132.51 (555 PLN) | No change: bracket resting (BTC short <47,950 / ETH long >1,668). BTC 49.17k pinned on h4 EMAs over New Year; no news, no 10-pt Polymarket edge.
- 2026-12-31T23:21:00Z | equity $132.51 (555 PLN) | No change: bracket resting (BTC short <47,950 / ETH long >1,668). BTC 49.2k on h4 EMAs, NYE drift; no 10-pt Polymarket edge.
- 2026-12-31T21:21:30Z | equity $132.51 (555 PLN) | No change: bracket confirmed resting (BTC short <47,950 / ETH long >1,668). BTC 49.18k dead NYE drift; no 10-pt Polymarket edge.
- 2026-12-31T19:21:00Z | equity $132.51 (555 PLN) | Engine stall dropped the 17:22 bracket; re-sent identical BTC short <47,950 / ETH long >1,668 (4% each, 48h). No Polymarket edge, no fresh news.
- 2026-12-31T17:22:00Z | equity $132.51 (555 PLN) | Both longs stopped in year-end flush (NEAR +$4.25, BTC -$3.26). Flat; bracketed new range: BTC short order <47,950 (stop 49.4k/TP 45.8k), ETH long order >1,668 (stop 1,610/TP 1,760), 4% each. No 10-pt Polymarket edge.
- 2026-12-31T15:22:00Z | equity $137.78 (577 PLN) | No change: BTC lost flag low, 50.45k retesting 50k base. NEAR 2.59 (stop 2.55). No edge.
- 2026-12-31T13:21:00Z | equity $142.11 (595 PLN) | No change: BTC flag 50.87k, NEAR new high 2.6999.
