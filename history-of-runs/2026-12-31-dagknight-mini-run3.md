> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Mini longer loopback split, Applied DAG Knight, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. One host, three loopback processes. No mainnet. The solo joiner and the public node stayed up. Not two machines. Not a rate.

Public copy: [Mini run 3](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run3-longer-split.md).

Same pin `9e266408ab010890f31fb47a17571628010686e4`. Window 2026-12-31 00:17:37–00:19:41 +01:00.

Sides 90, 80, and 80. Sum 250. Largest side 90, other two 160. Peered by 00:19:38, block count 250, three tips, same sink, loopback, under 5 seconds.

One new block. The script recorded block count 251 during 00:19:38. The listener UTXO-validated that block at 00:19:38.452. The submit-accept info line is 00:19:39.461. All three processes: 3 parents, blue score 158, DAA 250, merge-set blues 68, merge-set reds 93. Coloring selected parent blue score 90, blue work 44759340. The other two direct parents are blue score 80, blue work 39786080. 44759340 = 497326 × 90. 39786080 = 497326 × 80. 90 + 68 = 158. Verdict: max work, on all three. The listener re-read matches those integers.

At 00:19:38 each log has `m = 94`, `g(m) = 9`, `ell = 47`, sides 3, reference F of 91, horizon 91, winning rank 94. Logged `g(94) = 9` is `floor(sqrt(94))`. The dyadic width whose square reaches 94 is 16. The heal-second m-lines are not the same list on each process. Witness scores at that second are 91, 1, and 91 on the listener, and 1, 91, and 91 on both dialers. The score-1 side won on all three. On this pin the blue list starts with the selected parent, so 68 blues are that parent plus 67 others, and 67 + 93 = 160.

Run 2 on this host, sides 13, 11, and 11, stored a lower-work parent and a red list of length 0. This longer chain, same three-way shape, stored the max-work parent and 93 reds. No block-count majority in either run. This page does not walk every level-0 row.
