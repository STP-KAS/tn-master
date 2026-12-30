> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa testnets only. tKAS has no value.

# Public TN14 one-hour scale mix, 30 December 2026

Not a rate. One public node. The mining address was not spent. No advisory.

## What

The already-running public TN14 node, `kaspad 2.3.0-tn14.1`, synced, still the process that had been up since the morning of 28 Dec. It was not restarted.

One paced window of one hour, desk clock Europe/Brussels. Go 12:10:30. Stop 13:10:45. The stop reason was the window. Virtual DAA was 4,303,943 at the start and 4,342,228 at the end.

Regular rails were `p2pk`, `priority_5x`, `priority_25x`, and `churn`, one submit in flight per rail, 50 ms between submits. The SilverScript families in the same window were `argent`, `ksd_swap`, `tictactoe`, `ksd_mint`, and `agenc`, one lane each, pipe depth 1, fee rate 200 sompi/g. `payload_64k`, `bulk_32kb`, `p2sh`, and the PQ rails were left out.

The two priority rails received a top-up from an existing treasury before the window, so their fee payments could continue for the hour. That treasury is not the mining address.

A shorter start earlier the same afternoon was stopped when this hour was requested. Its per-rail counts were not saved and stay outside the totals below.

## Counts

Regular rows are RPC submits. A chain walk of accepted ids was not taken. Family rows are the worker tracker: submitted, RPC-accepted, and confirmed. Every counted row rejected 0.

| Rail | Submitted | Rejected |
| --- | ---: | ---: |
| `p2pk` | 55,651 | 0 |
| `priority_5x` | 55,684 | 0 |
| `priority_25x` | 55,508 | 0 |
| `churn` | 171 | 0 |
| Total | 167,014 | 0 |

| Family | Submitted | Accepted | Confirmed | Rejected |
| --- | ---: | ---: | ---: | ---: |
| `argent` | 6,194 | 6,194 | 6,194 | 0 |
| `ksd_swap` | 6,176 | 6,176 | 6,176 | 0 |
| `tictactoe` | 5,075 | 5,075 | 5,075 | 0 |
| `ksd_mint` | 6,156 | 6,156 | 6,156 | 0 |
| `agenc` | 680 | 680 | 680 | 0 |
| Total | 24,281 | 24,281 | 24,281 | 0 |

Counted submits are 167,014 regular plus 24,281 family, 191,295 in all.

Agenc waits between hops, so that family finished 680 confirmed transactions in the hour.

## Samples

Mempool samples through the hour were 0 to 49. The peak sample was 49 at 12:54:33. The window ended at 0. Free-disk samples were 42.23 GB to 50.06 GB. The reading after the window was 50.26 GB.

| Minute | Clock | Mempool | Free GB |
| ---: | --- | ---: | ---: |
| 1 | 12:11:31 | 34 | 46.24 |
| 10 | 12:20:38 | 9 | 45.36 |
| 20 | 12:30:46 | 3 | 43.99 |
| 30 | 12:40:53 | 32 | 42.86 |
| 40 | 12:50:30 | 16 | 42.71 |
| 50 | 13:00:38 | 15 | 46.66 |
| 60 | 13:10:45 | 0 | 50.06 |

**A** for the clocks, the regular submit and reject counts, the family worker counters, the mempool samples, the free-disk samples, and the two virtual DAA readings. **C** for a per-transaction inclusion proof of the regular rails.

One node. This page does not call 191,295 a verified rate.
