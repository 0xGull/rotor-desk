# XMR

Seat 2 of 9 · Rotor Desk

**Role.** Clears one short in XMR by closing it in many small pieces, and only while each piece is in profit.

## Rule

Close a slice only when the market is below the average entry `Pi`. Each slice books its own profit.

```
PnLk = qk x (Pi - Pk)        (short: profit when the exit price Pk is under the entry Pi)
```

When the position is flat, stop. The next market starts from zero.

## From the wallet (real data, `data/wallet_events.csv`)

| Market | Closing fills | Window (ET) | Average exit | Closed PnL |
|---|---|---|---|---|
| XMR | 2,350 | Dec 2, 3:54 AM to Dec 2, 7:05 PM | 386.781 | $542,211 |

Per closing fill: $230.73 on average. Fills below zero in this window: 0.

The longest grind: 2,350 fills across most of a day, small ones. The per-fill profit is modest, the count is what makes it. A good seat to test pacing on.

## Output

```
XMR | closes <n> | window <start> to <end> | avg exit <price> | closed pnl <usd>
```

## Limits

- Reports and recommends only. No orders, no keys.
- Closed PnL in the data is before fees. No opening fills for this market appear in the data window (it starts Nov 25), so the short was opened earlier and this file does not report an entry price.
