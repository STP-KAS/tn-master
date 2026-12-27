# TN14 classroom records — drafts 02, 05, 06, and a fee-tooling note for 01

> **Experimental. We are just trying this.**
>
> These are testnet figures from one desktop node. tKAS has no value. They are not mainnet fees, not a deployment of Project Staghunt, and not Kaspa Dollar.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.
>
> [Disclaimer](../../../DISCLAIMER.md)

Run by local Grok Build on the desktop, against the local synced node, `kaspad` `2.3.0-tn14.1`, network `testnet-14`. The node was synced at the start and still answering at the end. Disk headroom at the run was about 192 GB by the script's decimal measurement, above the 15 GB floor.

Evidence is `getVirtualChainFromBlock` on this one node. Coinbase transactions are excluded. Our submitted ids were matched locally and are not in this file. External non-coinbase transactions in the window are counted and kept out of our figure. Rule 12 asks for two nodes. This session had one. The dual-node intersection was not done.

## Classroom records

Four workers, four mnemonics, overlap check returned zero before any study transaction. Each transaction carries a 38-byte payload (magic, version, kind, 32-byte hash) of a file in `offchain/`. The file stays off chain. Funding happened before the measurement window.

| Label | Kind | Document | Bucket we asked the node for | Requested sompi/gram | Fee sompi | Mass | Mined | Wall-clock s | Header delta s | DAA distance from window start |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| commit | commitment | `commitment-blob.txt` | low | 100 | 10026300 | 100556 | yes | 1.025 | 0.489 | 10 |
| name | classroom name anchor | `name-anchor.json` | normal | 100 | 10026300 | 100556 | yes | 1.023 | 0.487 | 10 |
| hunt | hunt subset | `hunt-subset.json` | priority | 100 | 10026300 | 100556 | yes | 1.021 | 0.485 | 10 |
| app | payment intent | `payment-intent.json` | normal | 100 | 10026300 | 100556 | yes | 1.019 | 0.483 | 10 |

Our mined count: **4** of 4. External non-coinbase in the window: **7**. Added blocks in the window: 7. Reorg blocks reported by the virtual-chain call: 1. Mempool size was 0 before the study transactions, 0 after, and 0 during the short drain wait. The node did not stop answering.

Wall-clock here is the time from each submit until the script first saw all four ids accepted, so the earlier submits look slightly slower than they were. Header delta is the accepting block's timestamp minus our submit clock. Both clocks say about half a second to one second for this quiet window. That replaces the 0.1 second "one block at 10 per second" arithmetic for these four payloads only. It is not a measurement of a loaded mempool, and it is not real-time decentralization as a product.

The name anchor is a classroom file. It is not KNS, not a K username, and not dotk.

The hunt file is the monotone subset from `results/06-intendo.md` (`assistant`, `visitor`, `prof` in; `alone` out). The chain saw the hash. It did not see the pack, and there is no threshold-FHE implementation here.

The app transaction is the confirmed-payment path. The message store was not put in the payload. Tests cover that refusal locally; this run only shows the payment-intent hash.

Pruning: we verified the payload shape before submit. We did not fetch the payload back out of the block in this run, and we did not show that the hash survives pruning. The open question stays open.

## Fee tooling follow-up

The node's low, normal, and priority buckets all returned **100 sompi/gram** on this quiet mempool, so the four classroom transactions were not a feerate ladder. A second run set 1, 100, and 1000 in the generator itself, one worker each, same commitment document, still on the same node.

| Worker | Requested sompi/gram | Generator fee sompi | Generator mass | Fee/mass | Mined | Wall-clock s | Header delta s | DAA distance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| commit | 1 | 319200 | 3192 | 100 | yes | 0.537 | 0.559 | 6 |
| name | 100 | 8450200 | 3192 | 2647.3 | yes | 1.547 | 0.972 | 11 |
| hunt | 1000 | 100327000 | 108802 | 922.1 | yes | 1.540 | 0.965 | 11 |

All three were accepted and mined. External non-coinbase in that window: 7. Reorg blocks: 0. Mempool at the end: 0.

The requested rate and the generator's fee/mass do not match. At a request of 1 the generator reported a fee exactly equal to 100 times its mass. At 100 and at 1000 the reported fee is not the request times the reported mass, and the mass itself jumped at the 1000 request. One candidate, unlabeled as a result, is storage mass moving when a large fee shrinks the change output. We did not split compute mass from storage mass. Until that split is done, these fees are a fact about this generator setting, not a node fee schedule and not a reason to rank confirmation times. On this quiet window all three still landed inside about a second and a half. That is the highest detail this tooling produced. It is not a statement that feerate stopped mattering.

## What this does not say

Draft 01's security-budget table is the scenario file `01-fee-market.md`. These tKAS fees do not fill that table. Draft 03's ASIC rows were not metered. Draft 04's vault math was not executed as a covenant.
