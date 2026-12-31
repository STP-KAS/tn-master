> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Mini parent set, Applied DAG Knight, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. No new mine. Counted at 05:00:56 +01:00. The same stdout logs as the scan-classes page, Mini runs 2 through 9. One host. Not two machines. Not a rate.

Public copy: [Mini parent set](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-parent-set.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`.

These lines are the sink-search comparison, not the 149 gap-free tie-breaks. On this pin `ne` is whether the virtual-parent set, with the selected candidate removed, differs from the conflict-ordered parent set. This count reads the logged flag. It does not compare the hashes again.

142 lines log `ne: false`. By run the counts are 15, 19, 14, 18, 23, 23, 15, and 15. Zero lines log `ne: true`. Zero lines log the parent-change retry, an invalid UTXO candidate, or a finality violation. On each run the `ne: false` count equals the selected-candidate count and the split-point count. 33 ordered-parent lines are the empty list, by run 3, 3, 3, 6, 9, 3, 3, and 3. The other 109 open a list.

A side of length 32 remains unmeasured. Free physical memory at 05:00:18 was 1231 MB. Desk run 44 was not repeated here.
