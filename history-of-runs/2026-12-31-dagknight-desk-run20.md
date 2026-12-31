> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Desk run 20, unorphan 36 of 36, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. Same chain as run 15. One host. Loopback only. Not a rate.

Public copy: [run 20](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run20-unorphan-36.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`.

The original listener was stopped at 02:33:32.819 +01:00, copied by 02:33:33.107, and was back at 02:33:35.820 with 41 level-0 rows and 2 selected-parent differences. The copy and one empty datadir started at 02:33:35. At 02:33:38.610 the empty peer accepted 3 blocks via relay, orphaned 36, queued a missing-root sum of 41, and unorphaned 36. The processed window at 02:33:47.084 is 39 blocks, 14 of them UTXO-validated, with logged averages 1.13 parents and 2.26 mergeset. 3 + 36 = 39. A compare at 02:33:50, before the extra block, was 41 rows on each side and 0 rows on only one side. No IBD line.

One CPU thread submitted one block to the copy. Found 1, success 1. The copy logged it via submit at 02:33:52.006 and the fresh peer via relay at the same timestamp. At 02:33:59 both stores had 42 level-0 rows and 0 rows on only one side. The fresh store had 2 selected-parent differences and a max coloring blue-set of 25. The original listener was still 41 and 2. The copy and the fresh datadir were deleted. The original listener was left running.

Runs 17, 18, and 19 unorphaned 32 of those 36 on their attempts. This attempt unorphaned 36. This page does not say which difference caused that.
