> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Desk run 14, three loopback sides, one-block gap, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. One host, three fresh loopback processes. The long-running listener was up and was not one of the three. The earlier evidence datadirs were not used. No mainnet. Not a rate.

Public copy: [run 14](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run14-gap1.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`. Override `dagknight_activation` 0. Devnet. Window 2026-12-31 01:32:49–01:33:54 +01:00.

A connectivity check in the same minute accepted 11 blocks. That datadir was deleted before this run.

Partitioned from genesis, one thread at a time. Targets 13, 11, and 11. Accepted 13, 12, and 12. The two shorter miners each took one extra block before the stop. 13 + 12 + 12 = 37. The largest side, 13, is under the other two combined, 24. Listener peers during that mine: 0. No publicly-routable line. No error line. No panic line.

Dialers restarted onto the listener at 01:33:43. Peers reached 2 at 01:33:45. Three more coinbase blocks on the listener, 01:33:49–01:33:53.

Processed windows sum to 40 blocks on each process. The listener's last window is 3 blocks, parents 1.67, mergeset 9.00. 5 parent references and one mergeset of 25 plus two of 1 fit those averages.

Store read 01:33:53–01:33:54, all three processes: 42 level-0 rows, 0 selected-parent differences, max blue-set 25, max red-set 0, one row at blue-set 25 and red-set 0 in both stores. The 2 rows beyond the 40 processed blocks are not identified on this page. The blue-set of 25 does not, by itself, name which side was selected.

Listener debug counts: 97 `dk::sp:`, 46 `dk::tiebreak:`, `m = 11` three times and `m = 12` four times. A tie-break line is not a stored difference.

This is not the other host's sides of 13, 11, and 11, and it is not desk run 13's eight equal-work rows. Highest observed under this setup: 0 selected-parent differences on these 42 rows.
