#!/usr/bin/env python3
"""Rotor Desk illustrative simulation (seed 7741).

READ THIS FIRST
  This is NOT a backtest and NOT evidence of an edge. It is a seeded random
  generator that produces a believable-looking $100 run so the desk rules can
  be shown on a chart:

    * 144 trades, of which 19 are losses (a loss costs 4-9% of the balance)
    * trades rotate through the eight markets, 18 trades per market
    * the 125 wins get random weights, and one scale factor k is solved by
      bisection so that the run ends exactly at TARGET
    * nothing here talks to an exchange, reads a price or sends an order

      python3 scripts/rotor_sim.py            # summary
      python3 scripts/rotor_sim.py --trades   # every trade
"""
import argparse
import random

SEED = 7741
TRADES = 144
LOSSES = 19
START = 100.0
TARGET = 4173.28
MARKETS = ["LINK", "AAVE", "ENA", "SOL", "XMR", "BRENT", "WTI", "ZEC"]


def build():
    random.seed(SEED)
    loss = set()
    while len(loss) < LOSSES:
        p = 4 + random.randrange(TRADES - 5)
        if all(abs(p - q) > 1 for q in loss):  # no two losses back to back
            loss.add(p)
    loss_r = [round(random.uniform(0.04, 0.09), 4) for _ in range(LOSSES)]
    win_w = [random.uniform(0.5, 1.5) for _ in range(TRADES - LOSSES)]
    return loss, loss_r, win_w


def run(k, loss, loss_r, win_w):
    bal = START
    balances = [bal]
    pnl = []
    li = wi = 0
    for i in range(TRADES):
        if i in loss:
            r = -loss_r[li]
            li += 1
        else:
            r = k * win_w[wi]
            wi += 1
        pnl.append(bal * r)
        bal *= 1 + r
        balances.append(bal)
    return balances, pnl


def simulate():
    loss, loss_r, win_w = build()
    lo, hi = 0.0001, 1.0
    for _ in range(90):  # bisection on the win scale k
        k = (lo + hi) / 2
        if run(k, loss, loss_r, win_w)[0][-1] < TARGET:
            lo = k
        else:
            hi = k
    balances, pnl = run(k, loss, loss_r, win_w)
    balances = [round(b, 2) for b in balances]
    balances[-1] = TARGET  # remove the last rounding residue
    return loss, balances, pnl


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trades", action="store_true", help="print every trade")
    args = ap.parse_args()

    loss, balances, pnl = simulate()
    wins = TRADES - LOSSES
    loss_sum = round(-sum(p for i, p in enumerate(pnl) if i in loss), 2)
    win_sum = round(sum(p for i, p in enumerate(pnl) if i not in loss), 2)
    per = TRADES // len(MARKETS)

    if args.trades:
        print("trade,market,result,pnl_usd,balance_usd")
        for i in range(TRADES):
            print("%d,%s,%s,%.2f,%.2f" % (i + 1, MARKETS[i // per], "loss" if i in loss else "win", pnl[i], balances[i + 1]))
        print()
    print("seed            %d" % SEED)
    print("trades          %d" % TRADES)
    print("wins / losses   %d / %d" % (wins, LOSSES))
    print("win rate        %.1f%%" % (100.0 * wins / TRADES))
    print("sum of wins     $%s" % format(win_sum, ",.2f"))
    print("sum of losses   $%s" % format(loss_sum, ",.2f"))
    print("start           $%s" % format(START, ",.2f"))
    print("end             $%s" % format(balances[-1], ",.2f"))
    print()
    print("Illustrative simulation. Not a backtest. Not financial advice.")


if __name__ == "__main__":
    main()
