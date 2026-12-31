> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Desk run 26, third empty-peer-first attempt, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. Same order as runs 24 and 25. Same original datadir. No new mine. Not a rate. One host. Loopback only.

Public copy: [run 26](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run26-dial-first-third.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`.

The original listener was stopped at 02:49:07.151 +01:00, copied by 02:49:07.380, and was back at 02:49:09.804. The empty peer was started at 02:49:10.065, while the copy's port was closed. The copy was started at 02:49:14.217. Its server line is 02:49:15.592. The connection line on both logs is 02:49:42.216, which is 26.624 seconds later. At 02:49:43.233 the empty peer accepted 3 blocks via relay. At 02:49:43.234 it orphaned 36, queued a missing-root sum of 41, and unorphaned 32. The processed window at 02:49:51.225 is 35 blocks and 35 headers in 10.01s, 17 of them UTXO-validated, with logged averages 1.00 parents and 1.00 mergeset. 3 + 32 = 35. No IBD line.

A compare at 02:49:55.055 was 41 level-0 rows on the copy and 37 on the fresh peer. The four absent rows match the groups from run 19. The original listener was 41 rows and 2 selected-parent differences. The copy and the fresh datadir were deleted. The original listener was left running.

Of the three empty-peer-first attempts, run 24 unorphaned 36 and runs 25 and 26 unorphaned 32. This page does not say which difference caused the two counts.
