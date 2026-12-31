> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Desk run 28, blue-score-2 sides, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. A read-only open of the same 41-row store. No new process. No new mine. Not a rate. One host. Loopback only.

Public copy: [run 28](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run28-score36-sides.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`.

At 03:05:14.188 +01:00 the store had 41 coloring rows and 41 topology rows. Exactly 2 rows have coloring blue score 36. Exactly 2 have a coloring blue-set length of 25. The coloring selected-parent walk, the same defined walk as run 19 and not the consensus virtual selected chain, had 16 rows from a unique tip at blue score 39.

At 03:05:38.627 the same store had 39 equal selected parents and 2 differing ones. Both differing rows are the blue-set-length-25 pair. The coloring parent's topology blue score is 11, the topology parent's is 13, and the coloring parent's blue work is lower.

The one blue-score-2 search in each of runs 20, 22, and 24 names those same two rows. Labels 1 and 2 are first-seen labels from this read, not protocol fields. Label 1 has witness score 1 and sits on the walk. Label 2 has witness score 2 and does not. Run 24 logs label 2 first. The winner index from run 27 is label 1 on all three. Both rows have parent coloring blue scores 11, 11, and 13, so those scores do not separate them. This page does not say the search, the witness score, or the walk membership caused the unorphan count.
