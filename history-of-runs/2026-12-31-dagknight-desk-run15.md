> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Desk run 15, sides 13, 11, and 11, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. One host, three fresh loopback processes. The long-running listener stayed up and was not one of the three. No mainnet. Not a rate.

Public copy: [run 15](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run15-lower-work.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`. Override `dagknight_activation` 0. Devnet. Window 2026-12-31 01:37:28–01:37:55 +01:00.

Partitioned from genesis, one thread at a time. Accepted 13, 11, and 11. 13 + 11 + 11 = 35. The largest side is under the other two combined, 22. Listener peers during that mine: 0. No publicly-routable line. No error line. No panic line.

Dialers restarted onto the listener at 01:37:45. Peers reached 2 at 01:37:47. The merge mine targeted 3 and accepted 4.

Listener processed windows: 13, then 22, then 4. Sum 39. The last window averages 2.25 parents and mergeset 13.25, which fits parent counts 3 + 3 + 2 + 1 and mergesets 25 + 25 + 2 + 1.

Store read 01:37:54, all three processes: 41 level-0 rows, 39 selected parents equal, 2 different. Both different rows have coloring blue-set 25, topology blue-set 23, red-set 0 on both stores. Coloring parent topology blue score 11, work 5470586. Topology parent topology blue score 13. No high-limb line, so 5470586 is the coloring parent's work. 5470586 = 497326 × 11. The comparison marks that work lower. The topology parent's work integer was not printed.

The listener windows account for 39 blocks. The walk returned 41 rows. The other 2 rows are not identified. The same gap was left open on run 14.

This host's run 14, sides 13, 12, and 12, stored 0 differences. The other host's run 2 reports one block with coloring-parent work 5470586 against a blue score 13 parent. These 2 rows are that score pair on a new chain. Not desk run 13's eight equal-work rows.

Highest observed under this setup: 2 level-0 rows, on all three processes, with a lower-work coloring selected parent.
