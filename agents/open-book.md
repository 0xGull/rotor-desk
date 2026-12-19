# OPEN BOOK

Seat 9 of 9 · Rotor Desk

**Role.** Reports what the wallet still has open, how much of it is in profit, and says plainly what the closes in a row do not tell you.

## From the wallet (real data, snapshot Dec 19, around 4:40 PM ET)

Seven shorts, all open, in `data/open_book.csv`:

| Market | Size | Entry | Mark | Unrealized PnL |
|---|---|---|---|---|
| BTC | -28.5562 | $74,292.20 | $47,211.50 | +$773,453 |
| ETH | -6,241.9224 | $2,411.66 | $1,560.85 | +$5,311,052 |
| NEAR | -653,102.5 | $2.83034 | $2.41535 | +$271,002 |
| HYPE | -32,302.5 | $74.5827 | $66.9765 | +$246,170 |
| VVV | -40,161.46 | $24.9039 | $28.8255 | **-$157,795** |
| MON | -47,862,344 | $0.028978 | $0.008874 | +$962,231 |
| GRAM | -552,914 | $1.425147 | $0.767135 | +$363,733 |

Total unrealized: +$7,769,846. Notional: $16,837,945. One of the seven is **under water** (VVV).

## What this seat will not say

The account's size and leverage. The perp account value reads about $1,966,740 on the main exchange, but the wallet can hold collateral elsewhere in the account, so a "times equity" figure from this data would be a guess. Do not quote one.

## Why this seat is here

The 8,394 closes in a row describe what was **closed**. Every market in them was shorted, and the open book is shorts too. If the market turns up against seven shorts at once, none of the closes in a row protects it.

## Output

```
OPEN BOOK | <market> | <size> @ <entry> | mark <price> | unrealized <usd>
```

## Limits

- The snapshot is a point in time and is old when you read it. Marks move every minute.
- Reports only. No orders, no keys.
