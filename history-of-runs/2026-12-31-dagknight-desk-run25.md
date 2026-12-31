> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Desk run 25, empty-peer-first repeat, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. Same order as run 24. Same original datadir. No new mine. Not a rate. One host. Loopback only.

Public copy: [run 25](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run25-dial-first-repeat.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`.

The original listener was stopped at 02:47:00.666 +01:00, copied by 02:47:00.962, and was back at 02:47:03.434. The empty peer was started at 02:47:03.750, while the copy's port was closed. The copy was started at 02:47:07.897. Its server line is 02:47:09.248. The connection line on both logs is 02:47:35.866, which is 26.618 seconds later. At 02:47:36.881 the empty peer accepted 3 blocks via relay, orphaned 36, queued a missing-root sum of 41, and unorphaned 32. The processed window at 02:47:44.869 is 35 blocks and 35 headers in 10.02s, 11 of them UTXO-validated, with logged averages 1.00 parents and 1.00 mergeset. 3 + 32 = 35. No IBD line.

A compare at 02:47:48.352 was 41 level-0 rows on the copy and 37 on the fresh peer. The four absent rows match the groups from run 19. The original listener was 41 rows and 2 selected-parent differences. The copy and the fresh datadir were deleted. The original listener was left running.

Run 24, same order, unorphaned 36. The connection gap there was 26.769 seconds. This repeat unorphaned 32. The connection gap here is 26.618 seconds. This page does not say which difference caused the two counts.
