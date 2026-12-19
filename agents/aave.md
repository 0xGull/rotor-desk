# AAVE

Seat 6 of 9 · Rotor Desk

**Role.** Clears one short in AAVE by closing it in many small pieces, and only while each piece is in profit.

## Rule

Close a slice only when the market is below the average entry `Pi`. Each slice books its own profit.

```
PnLk = qk x (Pi - Pk)        (short: profit when the exit price Pk is under the entry Pi)
```

When the position is flat, stop. The next market starts from zero.

## From the wallet (real data, `data/wallet_events.csv`)

| Market | Closing fills | Window (ET) | Average exit | Closed PnL |
|---|---|---|---|---|
| AAVE | 770 | Nov 26, 8:03 AM to Nov 26, 11:01 AM | 94.2539 | $222,263 |

Per closing fill: $288.65 on average. Fills below zero in this window: 0.

Part of the first session (Nov 26), which also cleared ETHFI and LINK. The streak's first close is a small ETHFI fill at 4:36 AM ET.

## Output

```
AAVE | closes <n> | window <start> to <end> | avg exit <price> | closed pnl <usd>
```

## Limits

- Reports and recommends only. No orders, no keys.
- Closed PnL in the data is before fees. No opening fills for this market appear in the data window (it starts Nov 25), so the short was opened earlier and this file does not report an entry price.
