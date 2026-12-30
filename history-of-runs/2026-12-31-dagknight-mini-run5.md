> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Mini lower-work loopback split, Applied DAG Knight, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. One host, three loopback processes. No mainnet. The solo joiner and the public node stayed up. Not two machines. Not a rate.

Public copy: [Mini run 5](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run5-lower-again.md).

Same pin `9e266408ab010890f31fb47a17571628010686e4`. Window 2026-12-31 00:34:38–00:35:15 +01:00. Free physical memory 1780 MB, then 1704 MB. Free disk 339.81 GB.

Targets 20, 18, and 18. The listener stopped at 21. Sum 57. Largest side 21, other two 36. Peered at 00:35:12, three seconds after the restart, block count 57, three tips, same sink, loopback.

The script then recorded block count 59 at 00:35:13. Target was 58. Two added blocks. The listener UTXO-validated at 00:35:12.669 and 00:35:12.714. The submit-accept line for two blocks is 00:35:13.684. Both dialers' relay-accept lines for two blocks are 00:35:13.716.

First block, all three processes: 3 parents, blue score 58, DAA 57, merge-set blues 40, merge-set reds 0. Coloring selected parent blue score 18, blue work 8951868. One direct parent is blue score 21, blue work 10443846. The third ties the selected parent at 8951868. 8951868 = 497326 × 18. 10443846 = 497326 × 21. The gap is 497326 × 3. Verdict: lower work, on all three. The listener re-read matches those integers.

Second block: 1 parent, blue score 59, DAA 58, blues 1, reds 0, max work. It extends the selected chain. It is not a second conflict.

At 00:35:12 each log has `m = 19`, `g(m) = 4`, `ell = 9`, sides 2, reference F of 22, horizon 22, both witness scores 22, winner index 0, winning rank 19. Logged `g(19) = 4` is `floor(sqrt(19))`. The dyadic width whose square reaches 19 is 8. Score 22 equals the reference length, the unwitnessed value on this pin. Winning rank 19 is the chosen side's rank. The stored selected parent's blue score is 18. Those are different fields. The heal-second m-lines are not the same list on each process.

Run 2, largest side 13, also stored a lower-work parent and a red list of length 0. Run 4, largest side 40, stored the max-work parent with a red list of length 0. This page does not walk every level-0 row.
