# Draft 03 — cited hash-per-watt and the mined-coin slice

> **Experimental. We are just trying this.**
>
> A number here is a scenario or a testnet measurement, labeled as which. It is not a price, not a fee to copy, and not a claim about Kaspa core or about Project Staghunt or Kaspa Dollar shipping anything. tKAS has no value.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.
>
> [Disclaimer](../../../DISCLAIMER.md)


Track A figures are aggregator listings read on 27 Dec 2026. They are not a wall-meter reading and not a vendor PDF this desk opened. Track B (FPGA, home-built ASIC) is unmeasured. No mainnet mining. No profit column, on purpose.

Cited rows with both a hash figure and a watt figure come from **2** makers in this table. That is not a hashrate-share census. We still have not counted how much network hash sits in the top one or two vendors.

Pool score is `best cited joules per terahash / this row`. 1.0 matches the best listing in this table. Sovereignty is a different score: 1 means a person buys a finished unit, 2 means the goal is open parts. A high sovereignty score with an empty pool score is an unmeasured hope.

| Model | Maker | TH/s | Watts | J/TH | Pool score | Sovereignty | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Antminer KS7 | Bitmain | 40 | 3080 | 77 | 1 | 1 | 2 |
| KAS KS7 | IceRiver | 30 | 3500 | 116.67 | 0.66 | 1 | 3 |
| KAS KS7 Lite | IceRiver | 4.2 | 500 | 119.05 | 0.647 | 1 | 2 |
| KS0 Ultra | IceRiver | 0.4 | 100 | 250 | 0.308 | 1 | 1 |
| Antminer KS5 Pro | Bitmain | 21 | 3150 | 150 | 0.513 | 1 | 2 |
| FPGA, unspecified board | open market board, no design measured |  |  |  |  | 2 | 0 |
| home-built ASIC | no second source measured |  |  |  |  | 2 | 0 |

Sources, as used: Kryptex device page for the IceRiver KS7 (page said updated 26 Dec 2026); asicprofit listing for the same model; projecthash comparison table; a 14 Dec 2026 secondary article naming the same Bitmain and IceRiver figures. Single-source rows are marked by source count 1.

The mined-coin conversion uses the Draft 04 classroom rules. Just under the liquidation line:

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

A freshly mined coin and an old underwater bag are different cost bases. This table does not know anyone's cost basis. Draft 06 keeps that point.
