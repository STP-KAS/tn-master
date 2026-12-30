> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Mini boundary loopback split, Applied DAG Knight, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. One host, three loopback processes. No mainnet. The solo joiner and the public node stayed up. Not two machines. Not a rate.

Public copy: [Mini run 4](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run4-boundary.md).

Same pin `9e266408ab010890f31fb47a17571628010686e4`. Window 2026-12-31 00:21:58–00:23:00 +01:00. Free physical memory 1915 MB, then 1794 MB. Free disk 339.92 GB.

Sides 40, 35, and 35. Sum 110. Largest side 40, other two 70. Peered at 00:22:56, three seconds after the restart, block count 110, three tips, same sink, loopback.

One new block. The script recorded block count 111 at 00:22:58. The listener UTXO-validated that block at 00:22:57.549. The submit-accept info line is 00:22:58.562. The dialers' relay-accept lines are 00:22:58.594 and 00:22:58.593. All three processes: 3 parents, blue score 111, DAA 110, merge-set blues 71, merge-set reds 0. Coloring selected parent blue score 40, blue work 19893040. The other two direct parents are blue score 35, blue work 17406410. 19893040 = 497326 × 40. 17406410 = 497326 × 35. 40 + 71 = 111. Verdict: max work, on all three. The listener re-read matches those integers.

At 00:22:57 each log has `m = 39`, `g(m) = 6`, `ell = 19`, sides 3, reference F of 41, horizon 41, winning rank 40. Logged `g(39) = 6` is `floor(sqrt(39))`. The dyadic width whose square reaches 39 is 8. Witness scores are 41, 1, and 41. The score-1 side won on all three. Winning rank 40 is that side's rank, not the UMC minimum. The heal-second m-lines are not the same list on each process. Listener also logged `m = 30` three times, both scores 41, winning rank 31. Dialer C also logged `m = 1` three times, scores -1 and 9, winning rank 1.

Run 2 on this host, sides 13, 11, and 11, stored a lower-work parent and a red list of length 0. Run 3, sides 90, 80, and 80, stored the max-work parent and 93 reds. This length already stores the max-work parent, with a red list of length 0. The score-1 side won on the merge block in all three runs. This page does not walk every level-0 row.

At 00:30:51 the run 1 joiner still had peer-address count 0, `isSynced` false, and block count 270. Last retry line 00:30:41, next wait 8 minutes. Not a handshake.
