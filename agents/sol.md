# SOL

Seat 5 of 9 · Rotor Desk

**Role.** Clears one short in SOL by closing it in many small pieces, and only while each piece is in profit.

## Rule

Close a slice only when the market is below the average entry `Pi`. Each slice books its own profit.

```
PnLk = qk x (Pi - Pk)        (short: profit when the exit price Pk is under the entry Pi)
```

When the position is flat, stop. The next market starts from zero.

## From the wallet (real data, `data/wallet_events.csv`)

| Market | Closing fills | Window (ET) | Average exit | Closed PnL |
|---|---|---|---|---|
| SOL | 273 | Dec 1, 11:58 AM to Dec 1, 1:45 PM | 73.2496 | $296,096 |

Per closing fill: $1,084.60 on average. Fills below zero in this window: 0.

Few, heavy fills. 273 closes is the lowest count here and the highest profit per fill, about $1,085 each.

## Output

```
SOL | closes <n> | window <start> to <end> | avg exit <price> | closed pnl <usd>
```

## Limits

- Reports and recommends only. No orders, no keys.
- Closed PnL in the data is before fees. No opening fills for this market appear in the data window (it starts Nov 25), so the short was opened earlier and this file does not report an entry price.
