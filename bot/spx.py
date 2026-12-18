"""Fourth benchmark: put the starting 1,000 PLN into the S&P 500 at the experiment start and hold it.

Index level from Yahoo Finance (^GSPC), Stooq (^SPX) as fallback; both free, no key. The start level is the
last daily close at or before the experiment start, fetched once and kept in state. The current level is
refreshed at most every 15 minutes (the index only moves in US market hours). Any failure keeps the last value.
"""
import csv
import io
import os
import time
from datetime import datetime, timezone

import requests

ENABLED = os.getenv("SPX_BENCHMARK", "1") == "1"
REFRESH_S = 900
UA = {"User-Agent": "Mozilla/5.0 (github-trader benchmark)"}


def _yahoo_daily(t_from, t_to):
    """[(unix_ts, close)] daily closes of ^GSPC between two unix times."""
    r = requests.get("https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC",
                     params={"period1": int(t_from), "period2": int(t_to), "interval": "1d"}, headers=UA, timeout=10)
    r.raise_for_status()
    res = r.json()["chart"]["result"][0]
    closes = res["indicators"]["quote"][0]["close"]
    return [(t, c) for t, c in zip(res["timestamp"], closes) if c]


def _stooq_daily(t_from, t_to):
    f = datetime.fromtimestamp(t_from, timezone.utc).strftime("%Y%m%d")
    t = datetime.fromtimestamp(t_to, timezone.utc).strftime("%Y%m%d")
    r = requests.get("https://stooq.com/q/d/l/", params={"s": "^spx", "d1": f, "d2": t, "i": "d"}, headers=UA, timeout=10)
    r.raise_for_status()
    out = []
    for row in csv.DictReader(io.StringIO(r.text)):
        d = datetime.strptime(row["Date"], "%Y-%m-%d").replace(hour=20, tzinfo=timezone.utc)  # US close
        out.append((int(d.timestamp()), float(row["Close"])))
    return out


def daily(t_from, t_to):
    for fn in (_yahoo_daily, _stooq_daily):
        try:
            rows = fn(t_from, t_to)
            if rows:
                return rows
        except Exception as e:  # noqa: BLE001 - a benchmark must never break the engine
            print(f"::warning::S&P 500 {fn.__name__} failed: {e}", flush=True)
    return []


def current():
    try:
        r = requests.get("https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC",
                         params={"range": "1d", "interval": "5m"}, headers=UA, timeout=10)
        r.raise_for_status()
        px = r.json()["chart"]["result"][0]["meta"]["regularMarketPrice"]
        if px:
            return float(px)
    except Exception as e:  # noqa: BLE001
        print(f"::warning::S&P 500 quote (Yahoo) failed: {e}", flush=True)
    now = time.time()
    rows = daily(now - 10 * 86400, now + 86400)
    return rows[-1][1] if rows else None


def update(state, start_ts):
    """Fill state['spx_start'] once and refresh state['spx_last']. Returns (start, last) or (None, None)."""
    if not ENABLED:
        return state.get("spx_start"), state.get("spx_last")
    now = time.time()
    if not state.get("spx_start"):
        rows = [r for r in daily(start_ts - 10 * 86400, start_ts + 86400) if r[0] <= start_ts]
        if rows:
            state["spx_start"] = rows[-1][1]
    if state.get("spx_start") and now - state.get("spx_at", 0) >= REFRESH_S:
        px = current()
        state["spx_at"] = now
        if px:
            state["spx_last"] = px
    return state.get("spx_start"), state.get("spx_last")


def backfill_rows(start_ts, spx_start, start_usd, rate, start_pln=1000.0):
    """Daily closes since the start, as a function time -> S&P hold value in PLN. USD/PLN for past rows is
    interpolated between the start rate and today's (no history of it is kept)."""
    now = time.time()
    fx0 = start_pln / start_usd
    rows = daily(start_ts - 86400, now + 86400)
    if not rows:
        return None

    def at(ts):
        v = None
        for t, c in rows:
            if t <= ts:
                v = c
            else:
                break
        fx = fx0 + (rate - fx0) * min(1.0, max(0.0, (ts - start_ts) / max(1.0, now - start_ts)))
        return round(start_usd * v / spx_start * fx, 2) if v else ""
    return at
