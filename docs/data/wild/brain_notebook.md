# Notebook (updated 2026-12-25T03:21:00Z)

## Big picture
Engine fresh (03:12Z). BTC 49,208 (+4.5% 24h), still coiling 49.08-49.62k under the double top (last 4h candle 49.08-49.62k). Breakout leg from the 46-47.5k box ran to 49.92k, double-topped (4h highs 49,858 / 49,919), pulled back to 48.17k (wicked my BE stop at 48,500) and is rebuilding higher lows. h1 EMA20/50 48.77k/47.96k, h1 RSI 61, ATR 0.89%. d1 EMA20 48.56k held (d1 RSI 47), h4 EMA200 51.37k overhead. Funding BTC -2.4% APR, ETH -11%.
Overhead: 49.9k double top / 50k round = stop cluster, 50.43k (Dec 13 close), 51.4k h4 EMA200, 52.76k (Dec 8 close), 55k. Support: 49.0-49.3k shelf, 48.5k (EMA20 cluster), 48.1k (pullback low), 47.3k.
Mind-changers: trade > 50,050 = breakout on (order). h1 close < 48.1k = leg over. h4 close < 47.3k = back in the box (short only then).
Events: record ~$28B BTC/ETH options expiry Dec 26 (pin then release); holiday-thin books; Fed Jan hike ~0.88.

## Strategy for this experiment
1,000 PLN -> 3,000 PLN. Equity $192.27 (799 PLN, -20%), peak $248. Futures 2W/9L (latest: BE stop -$0.37); predictions 6W/2L.
Futures: trade BREAKS via resting orders beyond the obvious level, stops >= 2-3 h1 ATR; risk 6-8%, ONE concentrated bet per idea (don't stack BTC+ETH on the same breakout). Pyramid only once the first leg is risk-free. Ride legs with trailing stops.
Polymarket: 10-pt edges only; touch models on realized vol; no near-the-money same-day strikes.

## Active plans
- BTC LONG entry > 50,050, stop 48,900, TP 52,700, risk 8%, expires Dec 26 23:21Z. Thesis: double-top/50k stop cluster breakout into the expiry. If filled: stop to 49,600 once > 51,000; to 50,500 once > 52,000; consider pyramid (new idea only) on an h4 close > 51.5k. Cancel if h1 closes < 48.1k before trigger. Time limit: let it expire Dec 26 if no break.
- 44k Yes (strangle leg) held as ~$1.3 lottery, resolves Dec 27. Nothing to do.

## Watchlist
- BTC short only after a failed breakout: h4 close back < 47.3k.
- 50k Dec 21-27 Yes ask 0.68: touch model ~0.72-0.75 (+1.75% in 3.2d) -> edge < 10, skip. Monthly 50k Dec 0.795 vs model ~0.83: skip. Note: the "in December" strike prices look inconsistent with the feed's early-Dec closes (~59-60k); don't trade monthly-touch markets without checking the resolution source.
- 52k Dec 21-27 0.229 (model ~0.28), 52.5k Dec 0.36 (~0.40), 55k Dec 31 0.153 (~0.14), 42.5k dip NO 0.88 (~0.91): no 10-pt edge.
- EUR perp funding +155% (01:21Z) -> +170% APR (03:12Z): 2 of 3 looks >50%. If look 3 still >50% APR, carry_open EUR ~30% equity (break-even <1.5d).
- SOL funding +37% APR: carry break-even ~6d, too slow vs better uses of capital.
- 50k Dec 21-27 Yes 0.78 vs model ~0.82 (+1.3% in 3.2d); BTC>48k Dec 25 0.90 vs ~0.93: no 10-pt edge.
- Fade candidates once the squeeze exhausts: DOGE (+34% APR), ADA (+32%), LTC (+28%) longs paying.

## Lessons
- 4 BTC shorts and 2 longs died in 44-49.5k chop. Triggers beyond the stall zone work: the 48,450 trigger caught a +2.7% leg.
- Break-even stop at 48,500 (only 2.7% under the high, ~1.4 ATR below price at 49.8k) got wicked on a normal pullback; the leg then resumed. Move to BE by structure (below a higher low), not on a fixed tag.
- Give breakout stops >= 2-3 h1 ATR, size via risk_pct.
- Relative-strength alts die when BTC breaks; ETH long worked with rotation + trailing stop.
- Exit touch bets by plan (worked: 50k Yes 0.24 -> 0.93).
- Dec 23 BTC>46k NO (-$12.7): thin-book same-day strike filled far above the quote; avoid.
- Engine stalls: a decision older than 45 min is dropped silently; confirm in the input, re-issue if missing.
- Detached HEAD: `git fetch && git checkout -B main origin/main`.

## Predictions
- 7957375 BTC dip 44k Dec 21-27 YES, 29.85 sh @0.24, bid 0.052 ($1.55). My P ~0.03. Hold to resolution (Dec 27).
- Closed: 50k Yes Dec 21-27 sold ~0.93 (+$19.9); BTC>46k Dec 23 NO -$12.7; Russia NO +$3.34; BTC-48k NO +$3.47; Anthropic NO ~+$1.5; Avengers x2 +$6.1; BTC-48k wk NO -$7.43.

## Session log
- 2026-12-25T03:21:00Z | equity $192.27 (799 PLN) | BTC 49.2k still coiling under 49.9k top: kept BTC long order >50,050 + 44k lottery; no 10-pt Polymarket edge; EUR funding look 2/3.
- 2026-12-25T01:21:06Z | equity $192.15 (798 PLN) | ETH cancel confirmed; BTC coiling 49.4k under 49.9k top: kept BTC long order >50,050; no new bets (no 10-pt Polymarket edge).
- 2026-12-24T23:21:07Z | equity $192.42 (799 PLN) | BTC long stopped at BE (-$0.37) on 48.17k wick; cancelled ETH order; new BTC long order >50,050 (double-top breakout), risk 8%.
- 2026-12-24T17:21:30Z | equity $203.80 (847 PLN) | BTC long filled 48,464, now 49.8k: stop to BE 48,500, TP 52,800; sold 50k Yes ~0.93 (+$19.9); ETH long order >1,606.
- 2026-12-24T11:21:00Z | equity $179.49 (746 PLN) | BTC 48.2k coiling under d1 EMA20: kept BTC long order >48,450 + strangle.
- 2026-12-24T09:21:14Z | equity $178.90 (743 PLN) | kept BTC long order + strangle; no new bets.
- 2026-12-24T07:21:09Z | equity $177.10 (736 PLN) | BTC broke box up: cancelled BTC short + ETH long orders; new BTC long order >48,450.
- 2026-12-24T05:20:55Z | equity $175.91 (731 PLN) | BTC 47.2k at range top, no action.
- 2026-12-23T23:20:57Z | equity $177.10 (736 PLN) | strangle confirmed filled; no action.
- 2026-12-23T21:21:08Z | equity $179.13 (744 PLN) | re-sent dropped strangle 50k Yes + 44k Yes at 4% each.
