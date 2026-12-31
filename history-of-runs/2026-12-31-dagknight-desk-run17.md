> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Desk run 17, a fresh peer of the run 15 chain, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. Same listener and same datadirs as run 15. No new mine. Not a rate. The long-running listener was left running. The other two peers were stopped for the third attempt only. Their datadirs were kept.

Public copy: [run 17](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run17-fresh-peer.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`.

Three empty datadirs, started 01:41:39, 01:43:00, and 01:47:50 +01:00. Each store read returned 37 level-0 rows, 0 selected-parent differences, and max blue-set length 1. Each log accepted 3 blocks via relay, orphaned 36, unorphaned 32, and reported a missing-root sum of 41. That 41 is the sum of per-orphan root-list lengths, not a count of distinct blocks. The processed window is 35 blocks. UTXO-validated counts in those windows are 11, 17, and 11. The source store, read at 01:47:49, was still 41 rows and the same 2 lower-work differences: coloring parent work 5470586 at blue score 11, topology parent blue score 13.

The third attempt had zero established peers on the listener before the dial, one peer at 01:48:00, and the peer still established at 01:51:35. No stream-ended line on that attempt. No IBD line. No error line. No panic line. The process was stopped at 01:51:35.

Under this setup, a fresh peer stored 37 linear rows and left 4 blocks orphaned, three times. This page does not say those 4 blocks cannot be downloaded.
