# WTI OIL

Seat 4 of 9 · Rotor Desk

**Role.** Clears one short in WTI oil by closing it in many small pieces, and only while each piece is in profit.

## Rule

Close a slice only when the market is below the average entry `Pi`. Each slice books its own profit.

```
PnLk = qk x (Pi - Pk)        (short: profit when the exit price Pk is under the entry Pi)
```

When the position is flat, stop. The next market starts from zero.

## From the wallet (real data, `data/wallet_events.csv`)

| Market | Closing fills | Window (ET) | Average exit | Closed PnL |
|---|---|---|---|---|
| WTI oil | 905 | Dec 8, 10:23 AM to Dec 8, 12:57 PM | 81.2656 | $509,957 |

Per closing fill: $563.49 on average. Fills below zero in this window: 0.

Runs inside the Brent window: two oil contracts sliced at once for about two hours. Fewer fills than Brent but a bigger profit per fill.

## Output

```
WTI OIL | closes <n> | window <start> to <end> | avg exit <price> | closed pnl <usd>
```

## Limits

- Reports and recommends only. No orders, no keys.
- Closed PnL in the data is before fees. No opening fills for this market appear in the data window (it starts Nov 25), so the short was opened earlier and this file does not report an entry price.
