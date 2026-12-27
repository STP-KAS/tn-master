# Draft 01 — fee-market scenarios

> **Experimental. We are just trying this.**
>
> A number here is a scenario or a testnet measurement, labeled as which. It is not a price, not a fee to copy, and not a claim about Kaspa core or about Project Staghunt or Kaspa Dollar shipping anything. tKAS has no value.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.
>
> [Disclaimer](../../../DISCLAIMER.md)


Run by local Grok Build on the desktop. Certainty **A** for the subsidy halving arithmetic (public consensus formula). Certainty **C** for every price index, cost fraction, and fee split. Nothing here was read from mainnet.

Pre-deflationary subsidy in the consensus constants: 500 KAS/s. Deflationary month 0: 440.0 KAS/s. This page does not pin that schedule to a calendar month.

## Assumption

Cost fiat per second stays at half of month-0 subsidy fiat at price index 1. That is 220 in the same units. It is a knob, not a power bill we measured.

Under that knob, a flat price index, and zero fees, the first short octave is **2**. Subsidy there is 110.0 KAS/s. The fee gap is **110 KAS/s**.

A modest multi-rail split of 0.05 KAS/s on each of seven rails (0.35 KAS/s together) does not move that octave. First short octave stays **2**. Ordinary small fees are not the security budget while the subsidy is still in the hundreds of KAS per second. They become the budget only in later octaves, and only if they are still there.

User fee in the table divides the whole fee flow by an assumed 50 tx/s. That is an average under the assumption, not a posted fee.

## Octave rows

| Path | Fees | Octave | Subsidy KAS/s | Price index | Subsidy fiat/s | Fee KAS/s | Fee share | Covers cost | Fee KAS/s gap | User fee KAS/tx | Plan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| flat | zero_fees | 0 | 440 | 1 | 440 | 0 | 0 | yes | -220 | 0 | yes |
| flat | zero_fees | 1 | 220 | 1 | 220 | 0 | 0 | yes | 0 | 0 | yes |
| flat | zero_fees | 2 | 110 | 1 | 110 | 0 | 0 | no | 110 | 0 | yes |
| flat | zero_fees | 3 | 55 | 1 | 55 | 0 | 0 | no | 165 | 0 | yes |
| flat | zero_fees | 4 | 27.5 | 1 | 27.5 | 0 | 0 | no | 192.5 | 0 | yes |
| flat | zero_fees | 5 | 13.75 | 1 | 13.75 | 0 | 0 | no | 206.25 | 0 | yes |
| flat | zero_fees | 6 | 6.875 | 1 | 6.875 | 0 | 0 | no | 213.125 | 0 | yes |
| flat | zero_fees | 7 | 3.4375 | 1 | 3.4375 | 0 | 0 | no | 216.5625 | 0 | yes |
| flat | zero_fees | 8 | 1.7188 | 1 | 1.7188 | 0 | 0 | no | 218.2812 | 0 | yes |
| flat | multi_rail_modest | 0 | 440 | 1 | 440 | 0.35 | 0.0008 | yes | -220.35 | 0.007 | yes |
| flat | multi_rail_modest | 1 | 220 | 1 | 220 | 0.35 | 0.0016 | yes | -0.35 | 0.007 | yes |
| flat | multi_rail_modest | 2 | 110 | 1 | 110 | 0.35 | 0.0032 | no | 109.65 | 0.007 | yes |
| flat | multi_rail_modest | 3 | 55 | 1 | 55 | 0.35 | 0.0063 | no | 164.65 | 0.007 | yes |
| flat | multi_rail_modest | 4 | 27.5 | 1 | 27.5 | 0.35 | 0.0126 | no | 192.15 | 0.007 | yes |
| flat | multi_rail_modest | 5 | 13.75 | 1 | 13.75 | 0.35 | 0.0248 | no | 205.9 | 0.007 | yes |
| flat | multi_rail_modest | 6 | 6.875 | 1 | 6.875 | 0.35 | 0.0484 | no | 212.775 | 0.007 | yes |
| flat | multi_rail_modest | 7 | 3.4375 | 1 | 3.4375 | 0.35 | 0.0924 | no | 216.2125 | 0.007 | yes |
| flat | multi_rail_modest | 8 | 1.7188 | 1 | 1.7188 | 0.35 | 0.1692 | no | 217.9313 | 0.007 | yes |
| flat | one_rail_naming | 0 | 440 | 1 | 440 | 0.35 | 0.0008 | yes | -220.35 | 0.007 | no |
| flat | one_rail_naming | 1 | 220 | 1 | 220 | 0.35 | 0.0016 | yes | -0.35 | 0.007 | no |
| flat | one_rail_naming | 2 | 110 | 1 | 110 | 0.35 | 0.0032 | no | 109.65 | 0.007 | no |
| flat | one_rail_naming | 3 | 55 | 1 | 55 | 0.35 | 0.0063 | no | 164.65 | 0.007 | no |
| flat | one_rail_naming | 4 | 27.5 | 1 | 27.5 | 0.35 | 0.0126 | no | 192.15 | 0.007 | no |
| flat | one_rail_naming | 5 | 13.75 | 1 | 13.75 | 0.35 | 0.0248 | no | 205.9 | 0.007 | no |
| flat | one_rail_naming | 6 | 6.875 | 1 | 6.875 | 0.35 | 0.0484 | no | 212.775 | 0.007 | no |
| flat | one_rail_naming | 7 | 3.4375 | 1 | 3.4375 | 0.35 | 0.0924 | no | 216.2125 | 0.007 | no |
| flat | one_rail_naming | 8 | 1.7188 | 1 | 1.7188 | 0.35 | 0.1692 | no | 217.9313 | 0.007 | no |
| up_double_each_octave | zero_fees | 0 | 440 | 1 | 440 | 0 | 0 | yes | -220 | 0 | yes |
| up_double_each_octave | zero_fees | 1 | 220 | 2 | 440 | 0 | 0 | yes | -110 | 0 | yes |
| up_double_each_octave | zero_fees | 2 | 110 | 4 | 440 | 0 | 0 | yes | -55 | 0 | yes |
| up_double_each_octave | zero_fees | 3 | 55 | 8 | 440 | 0 | 0 | yes | -27.5 | 0 | yes |
| up_double_each_octave | zero_fees | 4 | 27.5 | 16 | 440 | 0 | 0 | yes | -13.75 | 0 | yes |
| up_double_each_octave | zero_fees | 5 | 13.75 | 32 | 440 | 0 | 0 | yes | -6.875 | 0 | yes |
| up_double_each_octave | zero_fees | 6 | 6.875 | 64 | 440 | 0 | 0 | yes | -3.4375 | 0 | yes |
| up_double_each_octave | zero_fees | 7 | 3.4375 | 128 | 440 | 0 | 0 | yes | -1.7188 | 0 | yes |
| up_double_each_octave | zero_fees | 8 | 1.7188 | 256 | 440 | 0 | 0 | yes | -0.8594 | 0 | yes |
| down_half_each_octave | multi_rail_modest | 0 | 440 | 1 | 440 | 0.35 | 0.0008 | yes | -220.35 | 0.007 | yes |
| down_half_each_octave | multi_rail_modest | 1 | 220 | 0.5 | 110 | 0.35 | 0.0016 | no | 219.65 | 0.007 | yes |
| down_half_each_octave | multi_rail_modest | 2 | 110 | 0.25 | 27.5 | 0.35 | 0.0032 | no | 769.65 | 0.007 | yes |
| down_half_each_octave | multi_rail_modest | 3 | 55 | 0.125 | 6.875 | 0.35 | 0.0063 | no | 1704.65 | 0.007 | yes |
| down_half_each_octave | multi_rail_modest | 4 | 27.5 | 0.0625 | 1.7188 | 0.35 | 0.0126 | no | 3492.15 | 0.007 | yes |
| down_half_each_octave | multi_rail_modest | 5 | 13.75 | 0.0312 | 0.4297 | 0.35 | 0.0248 | no | 7025.9 | 0.007 | yes |
| down_half_each_octave | multi_rail_modest | 6 | 6.875 | 0.0156 | 0.1074 | 0.35 | 0.0484 | no | 14072.775 | 0.007 | yes |
| down_half_each_octave | multi_rail_modest | 7 | 3.4375 | 0.0078 | 0.0269 | 0.35 | 0.0924 | no | 28156.2125 | 0.007 | yes |
| down_half_each_octave | multi_rail_modest | 8 | 1.7188 | 0.0039 | 0.0067 | 0.35 | 0.1692 | no | 56317.9313 | 0.007 | yes |

## Refused as a plan

One rail (`one_rail_naming`) puts the whole 0.35 KAS/s on naming. `plan` is no.

Spike (`not_a_plan_spike`) is 100.0 KAS/s for a single month in the residual bucket, then nothing. It is not next month's power bill. `plan` is no.

The up path doubles the price index every octave and uses zero fees. Subsidy fiat stays 440. Fee share stays 0. The path covers the cost knob and still builds no fee habit.

## Naming sum, as a stock

K's public claim of over 37,000 KAS sent to miners is a cumulative sum, not a rate. Share of one day of subsidy at each octave:

| Octave | Subsidy KAS/day | 37,000 as a share of that day |
| --- | --- | --- |
| 0 | 38016000 | 0.000973 |
| 1 | 19008000 | 0.001947 |
| 2 | 9504000 | 0.003893 |
| 3 | 4752000 | 0.007786 |
| 4 | 2376000 | 0.015572 |
| 5 | 1188000 | 0.031145 |
| 6 | 594000 | 0.06229 |
| 7 | 297000 | 0.124579 |
| 8 | 148500 | 0.249158 |

Seed for this run: `20261227`. Cost fraction: `0.5`. User tx/s assumption: `50`.
