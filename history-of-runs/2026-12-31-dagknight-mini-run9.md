> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Mini side-33 loopback split, lighter sides 29, Applied DAG Knight, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. Three loopback processes. No mainnet. The solo joiner and the public node stayed up. Not two machines. Not a rate.

Public copy: [Mini run 9](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run9-side-33-gap4.md).

Same pin `9e266408ab010890f31fb47a17571628010686e4`. Window 2026-12-31 01:49:23–01:50:19 +01:00. Free physical memory 1588 MB, then 1549 MB. Free disk 338.66 GB at the start.

Targets 32, 29, and 29. The listener stopped at 33. Both dialers stopped at 29. The listener's isolated submit-accept lines sum to 33, and the last of them, at 01:49:44.526, accepted 3 blocks. Sum 91. Largest side 33, other two 58. A side of length 32 was not measured. Restarted at 01:50:12. Healed lines at 01:50:15, 01:50:15, and 01:50:16. Block count 91, three tips, loopback.

The merge mine stopped at block count 92 from a target of 92. Added selected-chain length 1. Tip count went from 3 to 1. One block: 3 parents, blue score 92, DAA 91, blue list 59, red list 0. Coloring selected parent blue score 33, the unique maximum. 33 + 59 = 92. The blue list is that parent plus 29 + 29. Listener UTXO line 01:50:16.219. Submit-accept 01:50:17.236. Dialer relay-accept lines 01:50:17.268.

The listener database was opened again at 01:52:52. Block count still 92. Selected parent blue score 33, DAA 32, blue work 16411758. Each other parent has blue score 29, DAA 28, blue work 14422454. Both equal 497326 times the blue score. The gap is 1989304, which is 497326 × 4. This re-read is the listener database only.

Search at 01:50:16: `m = 33`, `g = 5`, `ell = 16`, sides 3, F of 34, scores 1, 34, and 34, winning rank 33. The score-1 side won on all three processes. That side is the listener chain, and the selected parent is that chain's tip. Logged `g(33) = 5` is `floor(sqrt(33))`. The dyadic width is 8. Logged `ell` is 16, which matches `floor(33/2)` and the dyadic `ell`. No side is logged at rank 34. Each process has four `m = 33` lines, three of them while the chains were joining.

A parent walk of the listener database at 02:07:07, block count still 92, reached 93 blocks: 1 with no parents, 91 with one parent, and 1 with three parents. That block has blue score 92, a red list of length 0, and the unique max-work coloring parent. No reached block has a lower-work coloring parent or a red list. An open at 02:06:47 reached the same 93 blocks, 91 with one parent and 1 with more than one parent, and the same work and red verdicts. Blue score 92 and the parent count of 3 were read at 02:07:07. An independent read of the saved walk stdout agreed with that split between the two opens.

Lower-work at largest side 31, max-work at largest side 33 on run 8 and on this run, red list empty on each. A side of length 32 remains unmeasured.
