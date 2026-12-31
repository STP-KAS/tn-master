> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Mini tie-break side identity, Applied DAG Knight, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. No new mine. Re-read at 2026-12-31 01:29 +01:00 of the Mini run 2 through 7 listener logs. Free physical memory 1689 MB. Free disk 338.96 GB. The solo joiner and the public node stayed up. Not two machines. Not a rate. No hash is written here.

Public copy: [Mini side identity](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-side-identity.md).

Same pin `9e266408ab010890f31fb47a17571628010686e4`. The listener mined the longest chain. Dialer B is the first dialer. Dialer C is the second dialer.

On runs 2, 4, and 5 the pre-restart UTXO sequence on each process is parent-linked and its length equals the stop count. Each tie-break side identifier equals the first block of one of those chains. The selected parent on the following line equals that chain's tip. Winning rank is the side's rank, not the tip's blue score.

Run 2 at 00:13:39, chains 13, 11, and 11. Sides are the two chains of 11, scores 14 and 14. The winner and the selected parent are one of those chains. The chain of 13 is not a side. Its tip is still a parent. Logged `g(11) = 3` and `ell = 5`.

Run 5 at 00:35:12, chains 21, 18, and 18. Same shape. The chain of 21 is not a side. The selected parent is a chain of 18.

Run 4 at 00:22:57, chains 40, 35, and 35. All three chains are sides. The score-1 side is the chain of 40, and the selected parent is its tip.

Run 6 at 00:39:27 has the same lower-work shape. The chain of 31 is not a side. Dialer B logged 25 UTXO lines before the restart against a stop count of 26. Run 7 at 00:46:43 and run 3 at 00:19:38 have the same max-work shape: the score-1 side is the longest chain. Dialer B on run 7 logged 31 lines against a stop count of 32. The run 3 listener logged 89 parent-linked lines against a stop count of 90.

The published bracket is unchanged. Lower-work at largest side 31, max-work at largest side 36, red list empty on both of those. This page does not walk every level-0 row.
