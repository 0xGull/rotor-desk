# BRENT OIL

Seat 3 of 9 · Rotor Desk

**Role.** Clears one short in Brent oil by closing it in many small pieces, and only while each piece is in profit.

## Rule

Close a slice only when the market is below the average entry `Pi`. Each slice books its own profit.

```
PnLk = qk x (Pi - Pk)        (short: profit when the exit price Pk is under the entry Pi)
```

When the position is flat, stop. The next market starts from zero.

## From the wallet (real data, `data/wallet_events.csv`)

| Market | Closing fills | Window (ET) | Average exit | Closed PnL |
|---|---|---|---|---|
| Brent oil | 1,743 | Dec 8, 5:28 AM to Dec 8, 12:11 PM | 89.6312 | $640,793 |

Per closing fill: $367.64 on average. Fills below zero in this window: 0.

Oil, not crypto. Same behaviour on a market with a different tick size and a different clock, which is the point of this file.

## Output

```
BRENT OIL | closes <n> | window <start> to <end> | avg exit <price> | closed pnl <usd>
```

## Limits

- Reports and recommends only. No orders, no keys.
- Closed PnL in the data is before fees. No opening fills for this market appear in the data window (it starts Nov 25), so the short was opened earlier and this file does not report an entry price.
