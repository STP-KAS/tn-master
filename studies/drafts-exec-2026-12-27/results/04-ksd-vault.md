# Draft 04 — vault arithmetic, buffer table, cohort sketch

> **Experimental. We are just trying this.**
>
> A number here is a scenario or a testnet measurement, labeled as which. It is not a price, not a fee to copy, and not a claim about Kaspa core or about Project Staghunt or Kaspa Dollar shipping anything. tKAS has no value.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.
>
> [Disclaimer](../../../DISCLAIMER.md)


Classroom arithmetic on the preliminary 250% / 200% / 100% ratios. Not Kaspa Dollar. Not their covenant. Not a launch-date recommendation.

From a fresh mint at 2.5, the price drop to the 2.0 line is **0.2** (20%). The drop to par backing at 1.0, if nobody liquidates, is **0.6** (60%).

At the line (price factor 0.80) liquidation has not opened. Just under it (0.79) a fair restore, with no penalty assumed, repays a small share of the debt and returns the vault to 200%. Their pages may include a penalty. We did not code one.

At par (price factor 0.40) a fair exchange that repays the debt consumes the collateral. There is no remaining 200% vault. Below par, the same sentence holds and the KSD is unbacked if nobody already liquidated.

A vault minted at 250% and then marked up by a doubling sits at 500%. The drop from that new price back to 200% is 60%. The cohort that minted at the high is the fragile one. The cohort that minted and then watched the price rise is not the same row.

## Freshly mined coin

Hold keeps the coin. Sell spends the upside. Mint-at-minimum locks the coin and mints `1 / 2.5` KSD per unit of price. The slice below is that third choice.

```json
{
  "mint_ratio": 2.5,
  "ksd_per_kas_locked_at_mint_price": 0.4,
  "marked": {
    "start_ratio": 2.5,
    "price_factor_from_mint": 0.79,
    "ratio": 1.975,
    "below_liquidation": true,
    "below_par": false
  },
  "fair_restore": {
    "applicable": true,
    "reason": "fair restore to the liquidation line, no penalty assumed",
    "debt_repaid_share": 0.02499999999999991,
    "collateral_value_seized_share": 0.01265822784810122,
    "collateral_kas_remaining_share": 0.9873417721518988,
    "debt_remaining_share": 0.9750000000000001,
    "ratio_after": 2.0
  }
}
```

## Buffer truth table

A second pile of KAS does not raise this vault's ratio unless a spend rule touches this vault's debt or collateral.

| Rule | Vault ratio changes | Helps this vault as specified | Freeze-switch risk |
| --- | --- | --- | --- |
| cannot_spend | false | false | false |
| spend_to_liquidator | false | false | false |
| spend_only_to_buy_and_burn | false | false | false |
| admin_key | true | true | true |

The cannot-spend row helps no vault. The admin-key row helps and is a freeze switch. The two covenant rows, as specified here, do not by themselves change one vault's ratio. A design that wants them to must say which vault's debt or collateral moves.

## Cohort

Seed `20261227`. 80 vaults entered at 1.0, 80 at 1.2, 80 at 2.0. Spot path [2.2, 1.55, 1.0, 0.9, 0.7]. Counts are first prints under 200%.

| Step | Spot | Newly under 200% | Fair restore works | Already under par |
| --- | --- | --- | --- | --- |
| 0 | 2.2 | 0 | 0 | 0 |
| 1 | 1.55 | 80 | 80 | 0 |
| 2 | 1.0 | 0 | 0 | 0 |
| 3 | 0.9 | 80 | 80 | 0 |
| 4 | 0.7 | 80 | 80 | 0 |

The grind crosses in three waves of 80. One update from 2.2 to 0.70 crosses **240** vaults together, of which **80** are already under par so a fair restore cannot rebuild a 200% vault. What liquidators do with seized KAS is not in this model. The model only counts the crossings.

## Oracle lag

25 percent per hour and a 30-minute stale pause are from this desk's 24 Dec 2026 reading. Re-read their pages before treating either as live.

From a fresh mint, the 20% cushion is narrower than the recorded 25% hourly bound. One hour in which spot falls through the line also walks the stored price through the line. Waiting does not show up. After a markup from 1 to 2, a crash of spot to 0.5 leaves liquidation waiting on the stored price for **3** hour(s) in the five-hour sketch before the stored price itself is under the line.

Fresh-mint hour-1 stored price in the 0.60 spot sketch: 0.75.
