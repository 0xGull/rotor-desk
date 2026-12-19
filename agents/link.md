# LINK

Seat 8 of 9 · Rotor Desk

**Role.** Clears one short in LINK by closing it in many small pieces, and only while each piece is in profit.

## Rule

Close a slice only when the market is below the average entry `Pi`. Each slice books its own profit.

```
PnLk = qk x (Pi - Pk)        (short: profit when the exit price Pk is under the entry Pi)
```

When the position is flat, stop. The next market starts from zero.

## From the wallet (real data, `data/wallet_events.csv`)

| Market | Closing fills | Window (ET) | Average exit | Closed PnL |
|---|---|---|---|---|
| LINK | 156 | Nov 26, 4:59 AM to Nov 26, 11:53 AM | 9.25487 | $35,302 |

Per closing fill: $226.29 on average. Fills below zero in this window: 0.

The slowest clean-up: 156 fills spread over almost seven hours. Included because slow is also a valid way to run the rule.

## Output

```
LINK | closes <n> | window <start> to <end> | avg exit <price> | closed pnl <usd>
```

## Limits

- Reports and recommends only. No orders, no keys.
- Closed PnL in the data is before fees. No opening fills for this market appear in the data window (it starts Nov 25), so the short was opened earlier and this file does not report an entry price.
