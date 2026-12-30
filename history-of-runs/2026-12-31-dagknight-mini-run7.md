> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Mini side-36 loopback split, Applied DAG Knight, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. One host, three loopback processes. No mainnet. The solo joiner and the public node stayed up. Not two machines. Not a rate.

Public copy: [Mini run 7](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run7-side-36.md).

Same pin `9e266408ab010890f31fb47a17571628010686e4`. Window 2026-12-31 00:45:51–00:46:45 +01:00. Free physical memory 1531 MB, then 1463 MB. Free disk 339.73 GB at the start.

Targets 36, 32, and 32. Each side hit its target. Sum 100. Largest side 36, other two 64. Restarted at 00:46:38, shared sink at 00:46:42, block count 100, three tips, loopback. Four seconds.

The script then recorded block count 103 at 00:46:43. Target was 101. The added selected-chain list had length 1. Three blocks were validated. Listener UTXO lines 00:46:43.055, 00:46:43.070, and 00:46:43.090. Submit-accept of three blocks 00:46:44.060. Dialer relay-accept lines 00:46:44.138 and 00:46:44.139. Tip count stayed 3. Virtual DAA moved from 100 to 103.

The selected-chain block, all three processes: 3 parents, blue score 101, DAA 100, merge-set blues 65, reds 0. Coloring selected parent blue score 36, blue work 17903736. The other two parents are blue score 32, blue work 15914432. 17903736 = 497326 × 36. 15914432 = 497326 × 32. The gap is 497326 × 4. Verdict: max work. 36 + 65 = 101. The blue list is the selected parent plus 64 blocks, which is 32 + 32.

A listener re-read started at 00:54:32 showed the same shape on all three tips, and the sink is one of them. A second read started at 00:56:39 showed the tip set equal to the virtual-parent set, and one shared parent set. The three new blocks are siblings. They are not a chain of three. The re-read working set was 36 MB.

Chain-conflict search, six copies on each process, three at 00:46:39 and three at 00:46:43: `m = 36`, `g(m) = 6`, `ell = 18`, sides 3, F of 37, scores 37, 37, and 1, score-1 side wins, winning rank 36. Logged `g(36) = 6` is `floor(sqrt(36))`. The dyadic width whose square reaches 36 is 8. Logged `ell` is 18, which matches `floor(36/2)` and the dyadic `ell`. All three sides have rank 36. No side is logged at rank 37. Score 1 is a witness. Winning rank 36 equals `m` and equals the stored selected-parent blue score on this run. Those are different fields. Listener deficit lines in the merge window, before the sibling search, are nine per listed k. The upper-bound announcements are three per k. The found-at-36 line, low 33 and hi 40, is three times in each of those two seconds.

A later conflict among the new tips, three copies: `m = 1`, sides 3, F of 3, scores 1, 2, and 3, score-1 side wins, winning rank 1. Before that, three copies of `m = 0`, sides 2, scores 2 and 1. While the chains were still joining, the listener logged winning rank 1 three times, dialer B logged winning rank 25 three times, and dialer C logged winning rank 9 three times, with no tie-break line. Sinks matched at 00:46:42.

Largest side 13, 21, and 31 stored a lower-work parent and a red list of length 0. Largest side 36 stored the max-work parent, also with a red list of length 0. The change sits between 31 and 36. This page does not walk every level-0 row.
