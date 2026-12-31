> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Desk run 21, restarted original listener, unorphan 32, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. Same original datadir as run 15. The listener is the one run 20 started again at 02:33:33 +01:00. Not run 20's copy. No new mine. Not a rate. One host. Loopback only.

Public copy: [run 21](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run21-restarted-listener.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`.

One empty datadir dialed that listener at 02:35:38.324. The listener had one established peer at 02:35:39.985. At 02:35:40.701 the empty peer accepted 3 blocks via relay, orphaned 36, queued a missing-root sum of 41, and unorphaned 32. The processed window at 02:35:49.682 is 35 blocks, 11 of them UTXO-validated. 3 + 32 = 35. No IBD line.

A compare at 02:35:51.995 read 41 level-0 rows on the source and 37 on the fresh peer. The fresh store had 0 selected-parent differences and max coloring blue-set 1. The four absent rows are the same groups as run 19: two blue-score-36 merges with all three direct parents already in the fresh store, then blue scores 38 and 39. The fresh datadir was deleted. The original listener was left running.

Run 20 unorphaned 36 against a copy that was started in the same second as its empty peer. This dial of the restarted original listener unorphaned 32. This page does not say which difference caused that, and it does not say the four blocks cannot be downloaded.
