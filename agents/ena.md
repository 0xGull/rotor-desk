# ENA

Seat 7 of 9 · Rotor Desk

**Role.** Clears one short in ENA by closing it in many small pieces, and only while each piece is in profit.

## Rule

Close a slice only when the market is below the average entry `Pi`. Each slice books its own profit.

```
PnLk = qk x (Pi - Pk)        (short: profit when the exit price Pk is under the entry Pi)
```

When the position is flat, stop. The next market starts from zero.

## From the wallet (real data, `data/wallet_events.csv`)

| Market | Closing fills | Window (ET) | Average exit | Closed PnL |
|---|---|---|---|---|
| ENA | 873 | Dec 1, 8:02 AM to Dec 1, 10:45 AM | 0.108595 | $153,066 |

Per closing fill: $175.33 on average. Fills below zero in this window: 0.

Low-priced token, so the unit counts are large and the profit per fill is the smallest of the eight. Same rule, same shape.

## Output

```
ENA | closes <n> | window <start> to <end> | avg exit <price> | closed pnl <usd>
```

## Limits

- Reports and recommends only. No orders, no keys.
- Closed PnL in the data is before fees. No opening fills for this market appear in the data window (it starts Nov 25), so the short was opened earlier and this file does not report an entry price.
