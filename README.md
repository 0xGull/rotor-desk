# Rotor Desk

A nine-seat desk that studies one real Hyperliquid wallet and writes down how it clears a market: pick one short, close it in hundreds of small pieces over a few hours, never below zero, then move to the next market. Eight cleared markets (ZEC, XMR, Brent oil, WTI oil, SOL, AAVE, ENA, LINK) plus one seat for the book that is still open.

Each seat is one instruction file in `agents/`. A host agent (Grok Bot, Claude Code, Cursor, anything that can read a folder and run Python) loads them and reports what each seat sees in the data.

**This repo does not trade.** There is no exchange client, no signer, no execution script, and no place to put a private key. Every seat only reads data and writes a line of text.

## The nine seats

| # | Seat | Closing fills | Closed PnL |
|---|---|---|---|
| 1 | [ZEC](agents/zec.md) | 1,259 | $1,285,138 |
| 2 | [XMR](agents/xmr.md) | 2,350 | $542,211 |
| 3 | [BRENT OIL](agents/brent.md) | 1,743 | $640,793 |
| 4 | [WTI OIL](agents/wti.md) | 905 | $509,957 |
| 5 | [SOL](agents/sol.md) | 273 | $296,096 |
| 6 | [AAVE](agents/aave.md) | 770 | $222,263 |
| 7 | [ENA](agents/ena.md) | 873 | $153,066 |
| 8 | [LINK](agents/link.md) | 156 | $35,302 |
| 9 | [OPEN BOOK](agents/open-book.md) | - | unrealized, see file |

A ninth cleared market, ETHFI (65 fills, $5,878), is in `data/wallet_events.csv` but has no seat.

## Layout

```
agents/        nine seat files
data/          wallet_events.csv (cleared markets), open_book.csv (snapshot)
scripts/       wallet_streak.py (read-only, live), rotor_sim.py (illustrative simulation)
SETUP.md       how to load the desk into a host agent
```

## Run it

```
python3 scripts/rotor_sim.py
python3 scripts/wallet_streak.py 0xba5d9cc840745aeeeeedac5712e32f13ab8ea352 --since 2026-11-20
```

`wallet_streak.py` calls the public Hyperliquid info endpoint (`userFillsByTime`). It needs no key and sends no orders. Python 3 standard library only.

## What is real and what is not

**Real: the wallet.** `0xba5d9cc840745aeeeeedac5712e32f13ab8ea352`, Hyperliquid. Its last closing fill below zero was ZRO, -$1.07, on Nov 25 at 4:57 AM ET. After that it made 8,394 closing fills in a row with none below zero, from Nov 26, 4:36 AM ET to Dec 16, 9:33 AM ET (20 days), for $3,690,704 of closed PnL before fees, in nine markets over five sessions. Fees on those fills add up to about $2K.

- `data/wallet_events.csv` is grouped. Prices are the volume-weighted average exit. Per-market PnL is rounded to the dollar, so the rows sum to $3,690,704 and the exact total from raw fills can differ by a dollar.
- Before Nov 26 the wallet **did** have losing closes (412 out of 14,343 closes between Nov 7 and Nov 25). "No losses" describes the 20 days after Nov 25, nothing else.
- No opening fills for the cleared markets appear in the data window. The shorts were opened earlier, so this repo cannot tell you what the entries were.
- "Closing fills below zero" is measured on closed PnL before fees. This is not a claim about net results after funding or fees.
- The open book is a different matter: seven shorts, one of them (VVV) is under water. See `agents/open-book.md`.

**Not real: the $100 run.** `scripts/rotor_sim.py` is an illustrative simulation (seed 7741): 144 trades, 19 losses, 125 wins, rotating through the eight markets. Win sizes are random weights scaled so the run ends at exactly $100 to $4,173.28. It is not a backtest, it is not made from market prices, and it is not evidence that the rules make money.

## Not financial advice

Nothing here is a recommendation. Do not copy a wallet's sizing. If you connect this to anything that can place orders, that is your decision and your risk.

## License

MIT. See `LICENSE`.
