> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Mini probe k values, Applied DAG Knight, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. No new mine. Counted at 05:18:18 +01:00. Mini runs 2 through 9. One host. Not two machines. Not a rate.

Public copy: [Mini probe k values](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-probe-ks.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`.

393 lines log a midpoint success. On every line the logged k equals low plus the floor of half the gap. None differ. An independent read agreed. This sentence was written at 2026-12-31 05:20:32 +01:00. It agreed with the 393, the 0 formula failures, the mid k counts, the 378 upper-bound counts, the 1350 finding counts, and the by-run totals. A second pass at 05:19:33 found that every `hi - low` is 1, 3, 7, 15, 31, or 63, with counts 78, 75, 96, 69, 57, and 18. On the 78 lines with difference 1, k equals low. On the other 315, k is strictly between low and hi. An independent read agreed. This sentence was written at 2026-12-31 05:21:58 +01:00. It agreed with those gap counts, with 78, 315, and 0, and that every gap is one less than a power of two. The logged k values and their counts are 9 (6), 10 (9), 11 (12), 12 (21), 19 (15), 20 (15), 24 (15), 25 (6), 26 (12), 28 (15), 29 (12), 30 (15), 31 (3), 33 (12), 34 (24), 36 (42), 39 (12), 40 (54), 48 (54), 80 (3), 90 (3), 92 (3), 94 (12), and 96 (18).

378 lines log an upper-bound success. The counts are k = 0 (210), 1 (18), 4 (3), 16 (27), 32 (48), 64 (54), and 128 (18). None of those 378 is at k = 2 or k = 8. On this pin a finding line is every doubling probe and a found line is only a probe that returned a value. The 150 probes at k = 2 and the 147 probes at k = 8 did not return a value. At each doubling k except 128, the finding count minus the found count equals the finding count at the next k: 168, 150, 150, 147, 147, 120, 72, and 18. The same process logs overlapping searches, so those are counts, not paired lines.

1350 lines log a doubling probe. The counts are k = 0 (378), 1 (168), 2 (150), 4 (150), 8 (147), 16 (147), 32 (120), 64 (72), and 128 (18). Those 1350 include the 378 starts at k = 0. By run the mid counts are 39, 39, 39, 45, 45, 72, 51, and 63. The upper-bound counts are 39, 55, 36, 39, 54, 71, 45, and 39. The finding counts are 129, 199, 141, 159, 180, 242, 159, and 141.

`RankSearcher::search` on this pin is the integer search. A first success at `2^n` for `n >= 2` opens a binary search whose gap stays one less than a power of two. The 393 midpoint k values are not powers of two. The 378 found upper bounds are 0 or a power of two. The applied note of 19 Nov 2026 calls that integer search the earlier one and describes a dyadic scan in its place. These counts are not the 357 well-formed stretches. A side of length 32 remains unmeasured. The watcher sample at 05:17:53 was 1222 MB free. At 05:20:12 the joiner was the same process, block count 270, virtual DAA 270, not synced, mempool empty, and the connected-peer list was empty.
