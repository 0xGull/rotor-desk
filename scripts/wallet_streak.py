#!/usr/bin/env python3
"""Read-only: closed-PnL streak of one Hyperliquid wallet.

Uses only the public info endpoint (no key, no signing, no orders):

    POST https://api.hyperliquid.xyz/info   {"type": "userFillsByTime", ...}

For a wallet it pages through the fills, finds the LAST closing fill whose
closed PnL is negative, and counts every closing fill after it.

    python3 scripts/wallet_streak.py 0xba5d9cc840745aeeeeedac5712e32f13ab8ea352
    python3 scripts/wallet_streak.py 0xba5d... --since 2026-12-01 --until 2026-12-18

Notes
  * "close" = a fill with a non-zero closedPnl field. Opening fills have 0.
  * closedPnl is before fees.
  * the endpoint returns at most 2000 fills per call, so this pages by time and
    removes duplicates by the fill id (tid).
"""
import argparse
import datetime as dt
import json
import sys
import time
import urllib.request

URL = "https://api.hyperliquid.xyz/info"


def post(body, retries=4):
    data = json.dumps(body).encode()
    for attempt in range(retries):
        req = urllib.request.Request(URL, data=data, headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=30) as f:
                return json.load(f)
        except Exception as e:  # rate limits show up as HTTP 429
            if attempt == retries - 1:
                raise
            time.sleep(1.5 * (attempt + 1))


def to_ms(day):
    return int(dt.datetime.strptime(day, "%Y-%m-%d").replace(tzinfo=dt.timezone.utc).timestamp() * 1000)


def fetch_fills(user, start_ms, end_ms):
    seen, out = set(), []
    cursor = start_ms
    while True:
        page = post({"type": "userFillsByTime", "user": user, "startTime": cursor, "endTime": end_ms})
        if not page:
            break
        new = []
        for x in page:
            if x["tid"] not in seen:  # also drops repeats inside one page
                seen.add(x["tid"])
                new.append(x)
        out += new
        if len(page) < 2000 or not new:
            break
        cursor = max(x["time"] for x in page)
        time.sleep(0.4)
    out.sort(key=lambda x: x["time"])
    return out


def streak(fills):
    closes = [x for x in fills if float(x.get("closedPnl", 0)) != 0.0]
    last_loss = None
    for x in closes:
        if float(x["closedPnl"]) < 0:
            last_loss = x
    after = closes if last_loss is None else [x for x in closes if x["time"] > last_loss["time"]]
    return closes, last_loss, after


def fmt(ms):
    return dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("wallet")
    ap.add_argument("--since", default="2026-10-01")
    ap.add_argument("--until", default=None)
    a = ap.parse_args()

    end_ms = to_ms(a.until) + 86400000 if a.until else int(time.time() * 1000)
    fills = fetch_fills(a.wallet.lower(), to_ms(a.since), end_ms)
    closes, last_loss, after = streak(fills)

    print("wallet            %s" % a.wallet)
    print("fills fetched     %d" % len(fills))
    print("closing fills     %d" % len(closes))
    if last_loss:
        print("last losing close %s  %s  $%s" % (fmt(last_loss["time"]), last_loss["coin"], format(float(last_loss["closedPnl"]), ",.2f")))
    else:
        print("last losing close none in this window")
    print("closes since      %d" % len(after))
    print("negative among    %d" % sum(1 for x in after if float(x["closedPnl"]) < 0))
    print("closed PnL since  $%s (before fees)" % format(sum(float(x["closedPnl"]) for x in after), ",.2f"))
    if after:
        print("first / last      %s  ->  %s" % (fmt(after[0]["time"]), fmt(after[-1]["time"])))
    print("coins             %s" % ", ".join(sorted({x["coin"] for x in after})))


if __name__ == "__main__":
    sys.exit(main())
