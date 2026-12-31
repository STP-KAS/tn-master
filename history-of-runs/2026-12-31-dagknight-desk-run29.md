> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Desk run 29, IBD of the extended copy, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. One host. Loopback only. The original listener was copied and restarted. Not a rate.

Public copy: [run 29](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run29-ibd-extended.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`.

At 03:15:29.964 +01:00 the restarted original listener still had 41 rows and 2 selected-parent differences. The copy was mined until 03:13:38.406. Two miners logged 9 and then 427 submitted blocks. At 03:15:30.028 the copy had 478 rows and the same 2 differences, max coloring blue-set 25.

An empty peer launched at 03:15:30.068. It connected at 03:15:31.159, logged IBD started at 03:15:31.162, and logged IBD completed successfully at 03:15:31.343. That is 181 ms. The log counted 476 headers and 476 blocks. The new slice has no error, warn, panic, `Accepted`, `Orphaned`, or `Unorphaned` line, and no UTXO-set download line.

At 03:16:19.703 both stores had 478 coloring rows and 0 rows on only one side. At 03:17:32.603 the fresh store's 2 differences were the lower-work pair: coloring blue-set 25, coloring parent topology blue score 11, topology parent topology blue score 13. The original listener stayed at 41 and 2. Short-chain fresh peers in runs 17, 18, 19, 21, 23, 25, and 26 stored 37 rows and did not log IBD. This page does not say IBD is the only way those rows can be stored.
