> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Mini side-33 loopback split, Applied DAG Knight, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. Three loopback processes. No mainnet. The solo joiner and the public node stayed up. Not two machines. Not a rate.

Public copy: [Mini run 8](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run8-side-33.md).

Same pin `9e266408ab010890f31fb47a17571628010686e4`. Window 2026-12-31 01:37:05–01:37:54 +01:00. Free physical memory 1664 MB, then 1599 MB. Free disk 338.76 GB at the start.

Targets 33, 30, and 30. The listener stopped at 33. Dialer B stopped at 30. Dialer C stopped at 31. Sum 94. Largest side 33, other two 61. Restarted at 01:37:47, shared sink at 01:37:50, block count 94, three tips, loopback. Three seconds.

The merge mine stopped at block count 95 from a target of 95. Added selected-chain length 1. Tip count went from 3 to 1. One block: 3 parents, blue score 95, DAA 94, blue list 62, red list 0. Coloring selected parent blue score 33, the unique maximum. 33 + 62 = 95. The blue list is that parent plus 31 + 30. Listener UTXO line 01:37:51.194. Submit-accept 01:37:52.198. Dialer relay-accept lines 01:37:52.246. The original script did not record blue-work integers.

Search at 01:37:51: `m = 34`, `g = 5`, `ell = 17`, sides 3, F of 34, scores 34, 34, and 1, winning rank 34. The score-1 side won on all three processes. On the listener, and on both dialers, that side is the longest chain and the selected parent is that chain's tip. Logged `g(34) = 5` is `floor(sqrt(34))`. The dyadic width is 8. Logged `ell` is 17, which matches `floor(34/2)` and the dyadic `ell`. No side is logged at rank 35. Each process has four `m = 34` lines, three of them at 01:37:48.

A parent walk of the listener database at 02:16:58, block count still 95, reached 96 blocks: 1 with no parents, 91 with one parent, and 4 with more than one parent. The blue score 95 block has three parents, a red list of length 0, selected-parent blue score 33, DAA 32, blue work 16411758, and the other parents at blue score 31, blue work 15417106, and blue score 30, blue work 14919780. The gap to the heavier of those two is 994652, which is 497326 × 2. Three earlier blocks, blue scores 9, 12, and 13, have two parents of equal blue work. No reached block has a lower-work coloring parent or a red list. The three two-parent blocks are inside the healed block count of 94. This walk does not say which process mined them. It compares coloring-parent blue work with the direct parents. It does not compare the two selected-parent stores by identity. An independent read of the saved walk stdout agreed with these counts.

Lower-work at largest side 31, max-work at largest side 33, red list empty on both. The measured gap on this run is two units of 497326. A side of length 32 remains unmeasured.
