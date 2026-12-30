# Closed devnet catch-up under live load, 30 Dec 2026

*Logged 30 Dec 2026, Brussels. Closed loopback devnet. Not a public TN14 run.*

## Why this run

The 27 Dec public TN14 endurance recorded no kaspad crash. Its sync disturbance was a virtual-machine pause around 22:00 Brussels: the Linux node stayed reachable, was not synced, and the DAA score stayed at 2,066,308 until IBD from 22:25:12 to 22:30:43. That pause was not a designed catch-up test. This run asks the same question on a closed devnet: keep a real load on one node, stall the peer, and record whether the peer catches up, the process panics, or rejects increase.

The open advisory classes named in that 27 Dec record were not exercised here.

## Setup

- Two loopback devnet nodes, started from the same preallocated set, with the default mempool. The default transaction-count cap is 1,000,000.
- The node reported version `v2.3.0-tn14.1`.
- Proof of work was skipped so a template could be submitted about every 150 ms.
- Eight workers submitted small one-input payments at a fee of 500,000 sompi.
- The public TN14 node was left running and was not a peer of either closed node.
- Span: about 10:52 to 12:52 Brussels on 30 Dec 2026. The driver ran 7,209 s and exited 0. Both closed nodes were then stopped on purpose.

## Catch-up

- The peer's first IBD completed in about 1.1 s. It processed 301 blocks and finished at 10:53:03.
- The peer process was frozen from about 10:54:10 to 10:56:26, about 136 s, while the mining node kept accepting payments and blocks. The peer DAA stayed at 691. The mining node reached about 1,554. The gap was about 860 blocks.
- After the peer process was resumed, it did not start a second IBD. It pulled the missing blocks by relay. That relay ran from 10:56:27 to about 10:56:31. During the burst, some blocks were orphaned and then unorphaned in the same log instant while their roots were still missing. The following 10 s stats window processed 864 blocks and 266,112 transactions. The peer DAA was level with the mining node again, and both nodes reported synced.
- A watcher that waited for a second IBD-completed line timed out at 11:16. The peer log contains one IBD completion, at 10:53:03. The timeout matches that log.

## Load through 7,209 s

The final driver line:

| Counter | Value |
| --- | ---: |
| Submissions accepted | 13,570,862 |
| Submissions rejected | 1,004,526 |
| Blocks accepted | 40,949 |
| Block rejects | 0 |
| Templates at or above 1 s | 0 |
| Template RPC errors | 0 |
| Mining-node DAA | 40,949 |
| Peer DAA | 40,926 |
| Mempool sample | 999,693 |

Both nodes reported synced at the final sample. The peer DAA was 23 behind the mining node.

Every recorded reject used the same text: the transaction could not be added to the mempool because it is full with transactions of higher priority. The duplicate, orphan, fee, missing-outpoint, and double-spend buckets stayed at 0. The node log has no eviction line.

Rejects stayed at 0 until the mempool sample reached the count cap. At 490 s the sample was 997,569, accepted submissions were 1,894,462, and rejects were still 0. The first 10 s accepted 41,036 submissions with 0 rejects. After the cap, blocks kept making room: over the rest of the run about 1,740 submissions per second were still accepted and about 150 per second were rejected as full. The sample then stayed near 999,693.

Early template times were a few milliseconds. None reached the 1 s mark in the whole run. Early block batches carried about 308 transactions.

## What this does and does not say

- Neither closed node panicked. The stop at 12:52 was the planned end of the driver, followed by a purposeful stop of the two closed nodes.
- A peer about 860 blocks behind, under this live load, caught up by relay in about 5 s and both nodes stayed synced for the remaining two hours.
- The 27 Dec virtual-machine pause was about 25 minutes and did enter IBD. This run measured a two-minute stall, not that longer IBD.
- The full-mempool rejects are the ordinary cap reject. They are not a process failure.
- Each closed data directory was about 3.4 GB at the stop, about 1.7 GB/h for this devnet workload. That size is not a forecast for public TN14.
- This is not a public TN14 result. No comment was added to an upstream pull request or a private advisory.

---
[Disclaimer](../DISCLAIMER.md)
