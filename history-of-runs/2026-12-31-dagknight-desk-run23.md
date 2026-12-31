> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Desk run 23, quiet copy, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. Same original datadir. No new mine. Not a rate. One host. Loopback only.

Public copy: [run 23](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run23-quiet-copy.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`.

The original listener was stopped at 02:41:30.277 +01:00, copied by 02:41:30.540, and was back at 02:41:32.991. The copy was listening at 02:41:35.671. The empty peer stayed down until 02:41:46.216, after eight one-second checks with an unchanged copy log and zero peers. At 02:41:48.310 the empty peer accepted 3 blocks via relay, orphaned 36, queued a missing-root sum of 41, and unorphaned 32. The processed window at 02:41:57.299 is 35 blocks, 15 of them UTXO-validated, with logged averages 1.00 parents and 1.00 mergeset. 3 + 32 = 35. No IBD line.

A compare at 02:41:59 was 41 level-0 rows on the copy and 37 on the fresh peer, with 0 rows only on the fresh side. The four absent rows match the groups from run 19. The original listener was 41 rows and 2 selected-parent differences. The copy and the fresh datadir were deleted. The original listener was left running.

This dial waited until the copy was already listening and its log had been still. Unorphan 32. Runs 20 and 22 started the copy and the empty peer in the same second and unorphaned 36. This page does not say which difference caused that.
