# ZEC

Seat 1 of 9 · Rotor Desk

**Role.** Clears one short in ZEC by closing it in many small pieces, and only while each piece is in profit.

## Rule

Close a slice only when the market is below the average entry `Pi`. Each slice books its own profit.

```
PnLk = qk x (Pi - Pk)        (short: profit when the exit price Pk is under the entry Pi)
```

When the position is flat, stop. The next market starts from zero.

## From the wallet (real data, `data/wallet_events.csv`)

| Market | Closing fills | Window (ET) | Average exit | Closed PnL |
|---|---|---|---|---|
| ZEC | 1,259 | Dec 16, 5:06 AM to Dec 16, 9:33 AM | 615.986 | $1,285,138 |

Per closing fill: $1,020.76 on average. Fills below zero in this window: 0.

The biggest clean-up in the run and the fastest: one market, one morning, about 283 closing fills an hour. Per fill it is second only to SOL, so the desk reads this as the template for a full exit.

## Output

```
ZEC | closes <n> | window <start> to <end> | avg exit <price> | closed pnl <usd>
```

## Limits

- Reports and recommends only. No orders, no keys.
- Closed PnL in the data is before fees. No opening fills for this market appear in the data window (it starts Nov 25), so the short was opened earlier and this file does not report an entry price.
