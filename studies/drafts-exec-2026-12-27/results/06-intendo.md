# Draft 06 — monotone intendo sketch

> **Experimental. We are just trying this.**
>
> A number here is a scenario or a testnet measurement, labeled as which. It is not a price, not a fee to copy, and not a claim about Kaspa core or about Project Staghunt or Kaspa Dollar shipping anything. tKAS has no value.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.
>
> [Disclaimer](../../../DISCLAIMER.md)


This is our reading of the monotone subset question in the April 2026 six-pager. It is not his software. Threshold FHE, designated-verifier proofs, and a hidden pack are not in this repository. Non-monotone intendos raise, and the tests check that they raise.

Classroom hunt, headcount mode. Thresholds differ on purpose (his professor example, scaled down).

| Agent | Threshold | Capital | In the largest subset |
| --- | --- | --- | --- |
| assistant | 2 | 10 | yes |
| visitor | 2 | 4 | yes |
| prof | 3 | 10 | yes |
| alone | 5 | 10 | no |

Largest subset size: **3**. `alone` (threshold 5) stays out. The public document that the TN14 payload hashes is `offchain/hunt-subset.json`.

## Capital multiplexing

Two markets, same two intendos, shared capital 20. Order is pool then exit. Pool fired: True, capital used 20. Exit fired: False. The first hunt spent the capital.

## DAC sketch

Numbers are an assumption (benefit 10, show-up cost 3, fail reward 3), not his parameters.

- Funded: fail reward covers the show-up cost in this sketch. Fail payoff 0.
- Unfunded: reverts to an assurance contract in this sketch. Fail payoff -3.

## Real-time window, as arithmetic

At 10 blocks per second, one block of wait is 0.1 seconds. That is the public block interval, not an inclusion measurement, and not a deployment of Project Staghunt. The TN14 report replaces this figure with the wall-clock time of one 38-byte hunt payload, on testnet, for this tooling.

The qualifying subset document:

```json
{
  "v": 1,
  "mode": "headcount",
  "agents": [
    {
      "id": "assistant",
      "threshold": 2,
      "capital": 10
    },
    {
      "id": "prof",
      "threshold": 3,
      "capital": 10
    },
    {
      "id": "visitor",
      "threshold": 2,
      "capital": 4
    }
  ]
}
```
