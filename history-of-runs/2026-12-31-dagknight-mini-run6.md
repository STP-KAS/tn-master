> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Mini side-31 loopback split, Applied DAG Knight, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. One host, three loopback processes. No mainnet. The solo joiner and the public node stayed up. Not two machines. Not a rate.

Public copy: [Mini run 6](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run6-side-31.md).

Same pin `9e266408ab010890f31fb47a17571628010686e4`. Window 2026-12-31 00:38:44–00:39:31 +01:00. Free physical memory 1545 MB, then 1483 MB. Free disk 339.77 GB.

Targets 30, 26, and 26. The listener stopped at 31. Sum 83. Largest side 31, other two 52. Listener restarted at 00:39:23, dialers at 00:39:24, shared sink at 00:39:27, block count 83, three tips, loopback.

The script then recorded block count 86 at 00:39:28. Target was 84. Three added blocks. Listener search line 00:39:27.972. Listener UTXO lines 00:39:27.979, 00:39:28.012, and 00:39:28.039. Submit-accept of three blocks 00:39:28.982. Both dialers log the same search shape at 00:39:28.000, and their relay-accept lines are 00:39:29.015 and 00:39:29.014.

First block, all three processes: 3 parents, blue score 84, DAA 83, merge-set blues 58, merge-set reds 0. Coloring selected parent blue score 26, blue work 12930476. One direct parent is blue score 31, blue work 15417106. The third ties the selected parent at 12930476. 12930476 = 497326 × 26. 15417106 = 497326 × 31. The gap is 497326 × 5. Verdict: lower work, on all three. The listener re-read matches those integers.

The next two blocks each have 1 parent, blue scores 85 and 86, blues 1, reds 0, max work. They extend the selected chain.

Listener at 00:39:27.972 and both dialers at 00:39:28.000: `m = 29`, `g(m) = 5`, `ell = 14`, sides 2, reference F of 32, horizon 32, both witness scores 32, winner index 0, winning rank 29. Logged `g(29) = 5` is `floor(sqrt(29))`. The dyadic width whose square reaches 29 is 8. Score 32 equals the reference length, the unwitnessed value on this pin. Winning rank 29 is the chosen side's rank. The stored selected parent's blue score is 26. Those are different fields.

Largest side 13, 21, and 31 stored a lower-work parent and a red list of length 0. Largest side 40 stored the max-work parent, also with a red list of length 0. This page does not walk every level-0 row.
