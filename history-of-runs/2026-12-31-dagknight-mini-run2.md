> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Mini loopback split, Applied DAG Knight, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. One host, three loopback processes. No mainnet. The joiner from the earlier solo mine stayed up and was not one of the three. The public node and its miner were not restarted. Not two machines. Not a rate.

Public copy: [Mini run 2](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run2-loopback-split.md).

Same pin `9e266408ab010890f31fb47a17571628010686e4`. Override `dagknight_activation` 0. Devnet. Window 2026-12-31 00:13:14–00:13:42 +01:00.

Partitioned from genesis, one thread at a time. Counts 13, 11, and 11. The middle target was 10 and the process stopped one block later. 13 + 11 + 11 = 35. The largest side, 13, is under the other two combined, 22.

Restarted peered at 00:13:35. At 00:13:38 all three had block count 35, three tips, and the same sink. Under 3 seconds, loopback only.

One new block on the listener. Each process: 3 parents, blue score 36, DAA 35, merge-set blues 25, merge-set reds 0. Coloring selected parent blue score 11, blue work 5470586. A direct parent has blue score 13 and blue work 6465238. Another direct parent ties the selected parent at 5470586. 5470586 = 497326 × 11. 6465238 = 497326 × 13. The same lower-work verdict was returned on all three processes. The integer re-read is the listener database.

At 00:13:39 each log has `m = 11`, `g(m) = 3`, `ell = 5`, sides 2, reference F of 14, horizon 14, winning rank 11. All four `m = 11` copies on each process, three at 00:13:36 and one at 00:13:39, have ranks 11 and 12 and witness scores 14 and 14. Score 14 equals F, so both sides are unwitnessed on this pin. The voting deficit at k = 11 is 1491978 = 497326 × 3. Logged `g(11) = 3` is `floor(sqrt(11))`, not the dyadic width 4. The heal-second logs before that are not the same list on each process. Dialer B's three `m = 10` copies at 00:13:36 have ranks 10 and 11 and both scores 14. This page does not walk every level-0 row.

Linux run 07 logged the same `m = 11` search shape on a different chain. Desk run 13's eight pairs have equal topology blue work. This measurement is neither of those.
