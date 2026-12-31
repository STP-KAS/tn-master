> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Desk run 24, empty peer first, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. Same original datadir. No new mine. Not a rate. One host. Loopback only.

Public copy: [run 24](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run24-dial-first.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`.

The original listener was stopped at 02:44:22.709 +01:00, copied by 02:44:22.977, and was back at 02:44:25.474. The empty peer was started at 02:44:25.745, while the copy's port was closed. The copy was started at 02:44:29.848. Its server line is 02:44:31.137. The connection line on both logs is 02:44:57.906, which is 26.769 seconds later. At 02:44:58.919 the empty peer accepted 3 blocks via relay, orphaned 36, queued a missing-root sum of 41, and unorphaned 36. The processed window at 02:45:06.887 is 39 blocks, 14 of them UTXO-validated, with logged averages 1.13 parents and 2.26 mergeset. 3 + 36 = 39. No IBD line.

A compare at 02:45:10.257 was 41 level-0 rows on each side and 0 rows on only one side. The original listener was 41 rows and 2 selected-parent differences. The copy and the fresh datadir were deleted. The original listener was left running.

The empty peer process was up before the copy. Unorphan 36. Run 23 started the empty peer after the copy was already listening and unorphaned 32. This page does not say which difference caused that.
