> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Desk run 19, which four rows a fresh peer omits, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. Same chain as run 15. No new mine. Not a rate. One host. Loopback only.

Public copy: [run 19](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run19-missing-four.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`.

The source, read at 02:26:16 +01:00, still had 41 level-0 rows and the same 2 lower-work differences. One empty datadir dialed it at 02:26:26. At 02:26:28.416 the log accepted 3 blocks via relay, orphaned 36, queued a missing-root sum of 41, and unorphaned 32. The processed window at 02:26:37.400 is 35 blocks and 17 UTXO-validated blocks. No IBD line. No error line. No panic line.

Reads at 02:28:09 and 02:30:02 matched. The fresh store had 37 level-0 rows, 0 selected-parent differences, and max blue-set length 1. All 37 are in the source. The four absent rows are two blue-score-36 merges, each with 3 direct parents and all 3 of those parents in the fresh store, then a blue-score-38 row with 2 parents and a blue-score-39 row with 1 parent. A coloring selected-parent walk from the blue-score-39 row visits 16 rows and includes three of the four. The peer was still established at 02:30:02. The fresh datadir was deleted. The source listener was left running.

Under this setup, the fresh peer stored the 37-row linear subset. This page does not say those four blocks cannot be downloaded.
