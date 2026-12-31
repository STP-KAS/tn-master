> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Desk run 30, second IBD of the same copy, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. Same copy as run 29. No new mine. One host. Loopback only. Not a rate.

Public copy: [run 30](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run30-ibd-repeat.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`.

At 03:18:43.563 +01:00 the copy still had 478 rows and 2 selected-parent differences. A second empty peer launched at 03:18:43.677. It connected at 03:18:44.867, logged IBD started at 03:18:44.869, and logged IBD completed successfully at 03:18:45.026. That is 157 ms. Run 29's same interval was 181 ms. The log counted 476 headers and 476 blocks. The new slice has no error, warn, panic, `Accepted`, `Orphaned`, or `Unorphaned` line, and no UTXO-set download line.

The 10-second summary at 03:18:54.865 logged the same figures as run 29: 476 blocks, 476 transactions, 450 UTXO-validated, 1.01 parents, 1.11 mergeset. At 03:19:06.620 both stores had 478 coloring rows and 0 rows on only one side. The fresh store's 2 differences are the lower-work pair. The original listener stayed at 41 and 2. This page does not say IBD is the only way those rows can be stored.
