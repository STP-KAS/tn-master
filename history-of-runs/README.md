> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-10 only; tKAS has no value.

# History of runs

One index for every TN10 run we logged, newest first. Older pages stay where they were ([../history/](../history/README.md), [../history/storms/](../history/storms/README.md)) so existing links keep working. This page does not arm a run.

## Mini probe k values, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Counted at 05:18:18 +01:00. 393 midpoint lines. On every line the logged k equals low plus the floor of half the gap. A second pass at 05:19:33 found every midpoint gap is 1, 3, 7, 15, 31, or 63 (78, 75, 96, 69, 57, 18). 378 upper-bound successes use only k = 0 (210), 1 (18), 4 (3), 16 (27), 32 (48), 64 (54), and 128 (18). None is at k = 2 or k = 8. 1350 doubling-probe lines include 150 at k = 2 and 147 at k = 8. These counts are not the 357 well-formed stretches. Not two machines. Not a rate. A side of length 32 remains unmeasured. [Run report](2026-12-31-dagknight-mini-probe-ks.md). Study: [Mini probe k values](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-probe-ks.md).

## Mini dk::sp lists, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Counted at 05:09:47 +01:00. 2105 `dk::sp` lines. 1730 log an empty conflict-ordered parent list. 375 do not. By run the empty counts are 79, 505, 229, 135, 193, 207, 191, and 191. These lines are not the 142 sink-search comparisons. An independent read, written up at 05:16:35, agreed: 1730 empty, 375 non-empty, and every line one of those two forms. Not two machines. Not a rate. A side of length 32 remains unmeasured. [Run report](2026-12-31-dagknight-mini-dksp-lists.md). Study: [Mini dk::sp lists](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-dksp-lists.md).

## Desk run 48, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. The mark's first line records the aim as a walk tip of 255. The mark has no tip 254 line and no pulse line. The progress line at 05:15:32.752 +01:00 recorded tip 239. The next progress line at 05:15:38.243 recorded 215 submitted blocks and tip 255. At 05:15:38.253 the copy had 257 coloring rows. The walk tip at 05:15:38.275 was coloring blue score 255. The stop line at 05:15:38.434 recorded 216 submitted blocks and tip 255. A quiet-log wait ended at 05:15:41.123 with quiet=True. The reread at 05:15:41.150 was still tip 255. The empty peer launched at 05:15:41.398. IBD started at 05:15:42.695 and completed successfully at 05:15:42.780, 85 ms later. The peer logged 255 headers and 255 blocks. The 10-second summary logged 255 blocks and 228 UTXO-validated blocks. At 05:15:56.522 the fresh store had 257 coloring rows. At 05:15:56.547 the compare reported 0 rows only on the copy. The fresh store at 05:15:56.588 had 2 selected-parent differences. A later read at 05:16:11.775 had 257 coloring rows. Not a rate. [Run report](2026-12-31-dagknight-desk-run48.md). Study: [run 48](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run48-tip255-quiet.md).

## Mini midpoint, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Counted at 05:07:53 and 05:08:11 +01:00. 393 lines log a midpoint success. On every line the logged k equals low plus the floor of half the gap. None differ. 378 lines start a doubling search at k = 0, and 378 log an upper-bound success. 1350 lines log a doubling probe at any k. An independent read at 05:09:07 agreed. These counts are not the 357 well-formed stretches. Not two machines. Not a rate. A side of length 32 remains unmeasured. [Run report](2026-12-31-dagknight-mini-midpoint.md). Study: [Mini midpoint](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-midpoint.md).

## Desk run 47, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. The mark's first line records the aim as a walk tip of 255. The miner was stopped at 05:07:44.373 +01:00 on a read of 215 submitted blocks and tip 254. The reread at 05:07:44.405 was still tip 254. Pulse 1's read at 05:07:44.636 recorded pulse-submitted 0 and tip 254. Pulse 2's read at 05:07:44.865 recorded pulse-submitted 1 and tip 255. At 05:07:44.870 the copy had 257 coloring rows. The walk tip at 05:07:44.892 was coloring blue score 255. The continuous-miner line at 05:07:44.996 records 215 submitted blocks. The empty peer launched at 05:07:45.180 and logged no IBD line. It logged orphaned 100 queued 100 at 05:07:46.477, then orphaned 100 queued 100 at 05:07:46.523, then at 05:07:47.526 accepted 3, orphaned 52, and unorphaned 32. The 10-second summary logged 35 blocks and 17 UTXO-validated blocks. At 05:08:07.050 the fresh store had 37 coloring rows. At 05:08:07.077 the compare reported 220 rows only on the copy. The only missing score from 36 through 255 is 37. The fresh store at 05:08:08.017 had 0 selected-parent differences. A later read of the fresh store at 05:08:23.181 had 37 topology rows. The coloring count at 05:08:23.182 was 37. The difference count at 05:08:23.187 was 0. Not a rate. [Run report](2026-12-31-dagknight-desk-run47.md). Study: [run 47](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run47-tip255-pulse.md).

## Mini reading of desk runs 39–47, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Read at 05:06:48 +01:00 from the desk pages. Run 47 was folded in at 05:16:35. Walk tip 255 was dialed four times. Run 40 logged no IBD line, 255 blocks in the 10-second summary, and 257 coloring rows on both stores. Runs 44, 46, and 47 logged no IBD line, 35 blocks in that summary, and 37 coloring rows on the fresh store. Walk tip 254 was dialed twice and both fresh stores had 37 coloring rows. This host did not repeat the dials. Not two machines. Not a rate. [Run report](2026-12-31-dagknight-mini-desk-relay-reading.md). Study: [Mini desk relay reading](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-desk-relay-reading.md).

## Desk run 46, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. The mark's first line records the aim as a walk tip of 255. The miner was stopped at 05:04:06.139 +01:00 on a read of 215 submitted blocks and tip 254. The next store read at 05:04:06.186 recorded tip 255. The mark has no pulse-start line. At 05:04:06.192 the copy had 257 coloring rows. The walk tip at 05:04:06.214 was coloring blue score 255. The empty peer launched at 05:04:06.483 with no quiet wait and logged no IBD line. It logged orphaned 100 queued 100 at 05:04:07.887, then orphaned 100 queued 100 at 05:04:07.928, then at 05:04:08.939 accepted 3, orphaned 52, and unorphaned 32. The 10-second summary logged 35 blocks and 15 UTXO-validated blocks. At 05:04:28.311 the fresh store had 37 coloring rows. At 05:04:28.345 the compare reported 220 rows only on the copy. The only missing score from 36 through 255 is 37. The fresh store at 05:04:29.330 had 0 selected-parent differences. A later read of the fresh store at 05:04:44.492 had 37 topology rows. The coloring count at 05:04:44.493 was 37. The difference count at 05:04:44.499 was 0. Not a rate. [Run report](2026-12-31-dagknight-desk-run46.md). Study: [run 46](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run46-tip255-hold.md).

## Mini parent set, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Counted at 05:00:56 +01:00. 142 sink-search lines log `ne: false`. By run the counts are 15, 19, 14, 18, 23, 23, 15, and 15. Zero lines log `ne: true`, a parent-change retry, an invalid UTXO candidate, or a finality violation. On each run that count equals the selected-candidate count and the split-point count. 33 ordered-parent lines are the empty list. The other 109 open a list. An independent read recorded at 05:05:40 returned 142 selected-candidate lines, 142 split-point lines, 33 empty lists, 109 opened lists, and zeros for the retry, the invalid-UTXO line, and the finality line. Its one-line flag count was 33. The other 109 flags are closing lines. 33 + 109 = 142. These lines are not the 149 gap-free tie-breaks. Not two machines. Not a rate. A side of length 32 remains unmeasured. [Run report](2026-12-31-dagknight-mini-parent-set.md). Study: [Mini parent set](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-parent-set.md).

## Desk run 45, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. The mark's first line records the aim as a walk tip of 255. A progress line at 04:59:59.952 +01:00 recorded 215 submitted blocks and tip 254. The next progress line at 05:00:00.950 recorded 217 submitted blocks and tip 256. The deciding read at 05:00:00.957 had 258 coloring rows. The walk tip at 05:00:00.979 was coloring blue score 256. The copy was marked out of band at 05:00:01.097, and the dial was skipped at 05:00:01.101. No empty peer was launched. This page has no IBD line and no fresh store. A later read of the copy at 05:00:16.147 had 258 topology rows. The coloring count at 05:00:16.148 was 258. The difference count at 05:00:16.153 was 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run45.md). Study: [run 45](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run45-tip256-skipped.md).

## Mini winner hash, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Counted at 04:57:38 +01:00. On all 149 gap-free tie-breaks the logged winner is the lower witness score, then the smaller side hash. The logged index is that side's place in the side list. None differ. 83 have a unique minimum, and on 80 of those the winner is not the smallest hash. The other 66 are the stop class. The smaller hash wins on all 66, listed first on 46 and listed second on 20. All 180 reference lines log a horizon equal to the smaller of F and `(ell + 2)` squared. On 3 run-4 lines at `m = 1` that square is 9, F is 36, the scan covers 9, and the winner is the side scored -1. Those 3 are outside the 149. An independent read, written up at 05:16:35, agreed with the 149, the 83 and 66, the 80, the 46 and 20, and the horizon check. Not two machines. Not a rate. A side of length 32 remains unmeasured. [Run report](2026-12-31-dagknight-mini-winner-hash.md). Study: [Mini winner hash](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-winner-hash.md).

## Desk run 44, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. The mark's first line records the aim as a walk tip of 255. The deciding read at 04:54:37.006 +01:00 had 257 coloring rows. The walk tip at 04:54:37.030 was coloring blue score 255. The walk at 04:54:37.038 had 229 rows. The miner-stopped line at 04:54:37.179 and the next line at 04:54:37.181 both record 216 submitted blocks and tip 255. The empty peer launched at 04:54:37.367 with no quiet wait and logged no IBD line. It logged orphaned 100 queued 101 at 04:54:38.652, then orphaned 100 queued 102 at 04:54:38.703, then at 04:54:39.718 accepted 3, orphaned 52, and unorphaned 32. The 10-second summary logged 35 blocks and 17 UTXO-validated blocks. At 04:54:59.206 the fresh store had 37 coloring rows. At 04:54:59.231 the compare reported 220 rows only on the copy. The fresh store at 04:55:00.172 had 0 selected-parent differences. A later read of the fresh store at 04:55:15.366 had 37 topology rows. The coloring count at 04:55:15.367 was 37. The difference count at 04:55:15.371 was 0. The original listener at 04:55:00.222 had 41 topology rows. The coloring count at 04:55:00.224 was 41. The difference count at 04:55:00.228 was 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run44.md). Study: [run 44](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run44-tip255-again.md).

## Desk run 43, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. The mark's first line records the aim as a walk tip of 255. A progress line at 04:44:57.866 +01:00 recorded 216 submitted blocks and tip 255. The miner-stopped line at 04:44:58.100 and the next line at 04:44:58.103 both record 216 submitted blocks and tip 255. The pre-dial read at 04:45:12.744 had 259 coloring rows. The topology count at 04:45:12.745 was 259. The walk tip at 04:45:12.768 was coloring blue score 257. The copy was marked out of band at 04:45:12.796, and the dial was skipped at 04:45:12.797. No empty peer was launched. This page has no IBD line and no fresh store. The original listener at 04:47:33.655 had 41 topology rows. The coloring count at 04:47:33.656 was 41. The difference count at 04:47:33.661 was 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run43.md). Study: [run 43](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run43-tip255-skipped.md).

## Desk run 42, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. The miner-stopped line at 04:37:29.742 +01:00 and the next line at 04:37:29.746 both record 215 submitted blocks and tip 254. The second pre-dial at 04:39:51.436 had 256 coloring rows. The walk tip at 04:39:51.459 was coloring blue score 254. An empty peer launched at 04:39:53.513 logged no IBD line. It logged orphaned 100, then orphaned 100, then at 04:39:55.939 accepted 3, orphaned 51, and unorphaned 32. The 10-second summary logged 35 blocks and 16 UTXO-validated blocks. At 04:40:15.514 the fresh store had 37 coloring rows. At 04:40:15.540 the compare reported 219 rows only on the copy. At 04:40:15.545 it reported 0 rows only on the fresh store. At 04:40:16.536 the fresh store had 0 selected-parent differences. A later read of the fresh store at 04:41:27.790 had 37 topology rows. The coloring count at 04:41:27.792 was 37. The difference count at 04:41:27.798 was 0. The original listener at 04:40:16.588 had 41 topology rows. The coloring count at 04:40:16.590 was 41. The difference count at 04:40:16.594 was 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run42.md). Study: [run 42](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run42-tip254.md).

## Desk run 41, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. The miner-stopped line at 04:33:11.385 +01:00 and the next line at 04:33:11.388 both record 217 submitted blocks and tip 256. At 04:33:22.996 the copy had 258 coloring rows. The walk tip at 04:33:23.014 was coloring blue score 256. Seven rows were not used as a coloring selected parent. An empty peer launched at 04:33:25.074 logged IBD started to completed in 140 ms, 256 headers and 256 blocks. The 10-second summary logged 256 blocks and 228 UTXO-validated blocks. At 04:33:40 both stores had 258 coloring rows and 0 rows on only one side. The fresh store's 2 differences are the lower-work pair. A later read of the copy at 04:34:08.765 and a later read of the fresh store at 04:34:08.851 still had 2 differences. The original listener stayed at 41 and 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run41.md). Study: [run 41](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run41-tip256.md).

## Desk disk headroom, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Ops reported free space of 3.4 GB at 04:23 +01:00 while 21 private devnet processes were running. This page does not remeasure that figure. Those processes were stopped. No datadir was deleted. A check at 04:25:31 +01:00 read 36.04 GB free. From this note on, this host keeps at most four private devnet processes at once, including the listener the other machine peers with. The listener was started again at 04:28:47 +01:00. Not a rate. [Run report](2026-12-31-dagknight-desk-disk.md). Study: [disk and process count](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-disk-and-process-count.md).

## Mini one score of 1, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Counted at 04:25:10 +01:00. Of the 149 gap-free tie-breaks, 83 scan the whole horizon. Each has exactly one score of 1, and the winner index is that side. 23 of them were not in the earlier score-1 list: run 3 at `m = 90` (3), run 6 at `m = 0` (4), run 7 at `m = 0` (7), and run 7 at `m = 1` (9). The other 66 are the stop class. No gap-free winner has a score above the minimum. An independent read at 04:31:19 agreed with that count. On 74 of the 83, every other score equals the horizon. The other nine are run 7 at `m = 1`, with scores 1, 2, and 3 and the winner at score 1. A second independent read at 04:35:18 agreed with that split. Twenty of the 83 have scan length `ell + 2` because F is only that long. All 66 stop-class stanzas have a longer horizon. An independent read at 04:39:51 agreed with that length count. Not two machines. Not a rate. A side of length 32 remains unmeasured. [Run report](2026-12-31-dagknight-mini-one-score.md). Study: [Mini one score of 1](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-one-score.md).

## Mini method challenge, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Written at 04:20 +01:00. The 149 gap-free lines are repeated log copies of the stored merges, not 149 parents. Largest side 32 is unmeasured because stop-on-target mining overshot the aims around it. The 31 and 33 points are different lighter sides, and run 9's work gap is four units of 497326 against run 8's two. Winning rank is not the search return on the 27 lines already counted. A voting-deficit line is not an acceptance. Mini has not run the fresh-peer relay, so the four-row gap stays a desk measurement. Not two machines. Not a rate. [Run report](2026-12-31-dagknight-mini-method-challenge.md). Study: [Mini method challenge](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/audits/mini-method-challenge.md).

## Desk run 40, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. The miner-stopped line at 04:18:29.129 +01:00 and the next line at 04:18:29.132 both record 216 submitted blocks and tip 255. At 04:18:32.217 the copy had 257 coloring rows. The walk tip at 04:18:32.237 was coloring blue score 255. Five rows were not used as a coloring selected parent. An empty peer launched at 04:18:34.317 logged no IBD line. It logged orphaned 100, then orphaned 100, then at 04:18:36.674 accepted 3, orphaned 52, and unorphaned 252. The 10-second summary logged 255 blocks and 229 UTXO-validated blocks. At 04:18:57 both stores had 257 coloring rows and 0 rows on only one side. The fresh store's 2 differences are the lower-work pair. A later read of the copy at 04:19:29.667 and a later read of the fresh store at 04:19:29.760 still had 2 differences. The original listener stayed at 41 and 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run40.md). Study: [run 40](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run40-tip255.md).

## Mini rank span, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Counted at 04:16:09 +01:00. Every gap-free tie-break in Mini runs 2 through 9 numbers 149. Every logged side rank is `m` or `m + 1`. 83 stanzas have every side at `m`. 66 have a side at `m + 1`. Those groups are not the scan classes. The cross is 15, 68, 51, and 15. The next winning-rank line is `m + 1` on 27 stanzas, the same counts already logged one above the returned rank, and it stays `m` on the other 39. An independent read at 04:17:36 agreed with the 149, the 83 and 66, and that cross. A second independent read at 04:20:43 agreed with the winning-rank split of 39 and 27. Not two machines. Not a rate. A side of length 32 remains unmeasured. [Run report](2026-12-31-dagknight-mini-rank-span.md). Study: [Mini rank span](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-rank-span.md).

## Mini voting deficit, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Counted at 04:08:51 +01:00. Every voting-deficit line in Mini runs 2 through 9 numbers 6102. Every logged work is 497326. Every deficit is that work times the integer square root of `k`. None differ. 1002 lines have `k = 0` and a deficit of 0. An independent read at 04:11:46 agreed with that count. Not two machines. Not a rate. A side of length 32 remains unmeasured. [Run report](2026-12-31-dagknight-mini-voting-deficit.md). Study: [Mini voting deficit](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-voting-deficit.md).

## Desk run 39, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. The miner-stopped line at 04:07:52.891 +01:00 and the next line at 04:07:52.894 both record 215 submitted blocks and tip 254. At 04:08:09.218 the copy had 256 rows and a coloring selected-parent walk tip at blue score 254. Four rows were not used as a coloring selected parent. An empty peer launched at 04:08:11.308 logged no IBD line. It logged orphaned 100, then orphaned 100, then at 04:08:13.618 accepted 3, orphaned 51, and unorphaned 32. The 10-second summary logged 35 blocks and 17 UTXO-validated blocks. At 04:08:33 the fresh store had 37 coloring rows, with 219 rows only on the copy and 0 rows only on the fresh store. The fresh store had 0 selected-parent differences. A later read of the copy at 04:12:14.849 still had 2 differences, and those 2 are the lower-work pair. A later read of the fresh store at 04:12:15.012 still had 37 rows and 0 differences. The original listener stayed at 41 and 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run39.md). Study: [run 39](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run39-tip254.md).

## Desk run 38, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. One miner logged 223 submitted blocks and was stopped at 04:03:45.793 +01:00. The mark records the aim as a walk tip strictly between 252 and 257. The read that stopped the miner reported tip 262. At 04:04:24.024 the copy had 264 rows and walk tip 262. No empty peer was launched. The original listener at 04:04:45.818 still had 41 rows and 2 differences. Not a rate. [Run report](2026-12-31-dagknight-desk-run38.md). Study: [run 38](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run38-tip262.md).

## Mini winning rank, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Counted at 2026-12-31 04:03:19 +01:00. On the 357 well-formed stretches, 343 have a winning-rank line before the next search. 27 multi-side lines are one above the returned rank. 14 stretches that return 0 have no such line. No attached line is anything else. An independent read at 04:08:24 agreed with those counts. Not two machines. Not a rate. A side of length 32 remains unmeasured. [Run report](2026-12-31-dagknight-mini-winning-rank.md). Study: [Mini winning rank](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-winning-rank.md).

## Desk run 37, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. One miner logged 213 submitted blocks and was stopped at 03:59:19.197 +01:00. At 03:59:28.551 the copy had 254 rows and a coloring selected-parent walk tip at blue score 252. Six rows were not used as a coloring selected parent. An empty peer launched at 03:59:30.680 logged no IBD line. It logged orphaned 100, then orphaned 100, then at 03:59:33.036 accepted 3, orphaned 49, and unorphaned 249. The 10-second summary logged 252 blocks and 226 UTXO-validated blocks. At 03:59:53 both stores had 254 coloring rows and 0 rows on only one side. The fresh store's 2 differences are the lower-work pair. A later read of the copy at 04:00:17.216 still had 2 differences. The original listener stayed at 41 and 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run37.md). Study: [run 37](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run37-tip252.md).

## Desk run 36, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. One miner logged 208 submitted blocks and was stopped at 03:55:21.922 +01:00. At 03:55:35.442 the copy had 250 rows and a coloring selected-parent walk tip at blue score 248. An empty peer launched at 03:55:37.577 logged no IBD line. It logged orphaned 100, then orphaned 100, then at 03:55:39.889 accepted 3, orphaned 45, and unorphaned 245. The 10-second summary logged 248 blocks and 222 UTXO-validated blocks. At 03:56:00 both stores had 250 coloring rows and 0 rows on only one side. The fresh store's 2 differences are the lower-work pair. A later read of the copy at 03:56:23.672 still had 2 differences. The original listener stayed at 41 and 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run36.md). Study: [run 36](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run36-tip248.md).

## Desk run 35, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. One miner logged 216 submitted blocks and was stopped at 03:49:05.213 +01:00. At 03:49:26.779 the copy had 259 rows and a coloring selected-parent walk tip at blue score 257. An empty peer launched at 03:49:28.918 logged IBD started at 03:49:30.151 and completed at 03:49:30.250, 99 ms, 257 headers and 257 blocks. The 10-second summary logged 257 blocks and 231 UTXO-validated blocks. At 03:49:44 both stores had 259 coloring rows and 0 rows on only one side. The fresh store's 2 differences are the lower-work pair. A later read of the copy at 03:50:11.083 still had 2 differences. The original listener stayed at 41 and 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run35.md). Study: [run 35](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run35-tip257.md).

## Mini rank search, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Counted at 03:47:04 +01:00. 357 probe stretches in Mini runs 2 through 9 match the rank-search ladder. 166 are followed by an `m =` line equal to the returned rank. 191 have no `m =` line. 14 `m =` lines are outside that pairing. An independent read at 03:59:26 agreed with those counts. Not two machines. Not a rate. A side of length 32 remains unmeasured. [Run report](2026-12-31-dagknight-mini-rank-search.md). Study: [Mini rank search](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-rank-search.md).

## Desk run 34, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. One miner logged 195 submitted blocks and was stopped at 03:41:12.521 +01:00. At 03:41:41.873 the copy had 236 rows and a coloring selected-parent walk tip at blue score 234. An empty peer launched at 03:41:44.021 logged no IBD line. It logged orphaned 100, then orphaned 100, then orphaned 31, accepted 3, and unorphaned 231. The 10-second summary logged 234 blocks and 208 UTXO-validated blocks. At 03:42:07 both stores had 236 coloring rows and 0 rows on only one side. The fresh store's 2 differences are the lower-work pair. A later read of the copy at 03:42:20.424 still had 2 differences. The original listener stayed at 41 and 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run34.md). Study: [run 34](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run34-tip234.md).

## Mini logged g(m), Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Counted at 03:40:02 +01:00. Every `m =` line in Mini runs 2 through 9 numbers 180, including incomplete lines. Logged `g` is the integer square root on all 180. 111 are smaller by 1 than the smallest integer whose square is at least `m`. Logged `ell` matches on all 180. An independent read at 03:44:06 agreed with that count. Not two machines. Not a rate. A side of length 32 remains unmeasured. [Run report](2026-12-31-dagknight-mini-g-of-m.md). Study: [Mini logged g(m)](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-g-of-m.md).

## Desk run 33, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. One miner logged 231 submitted blocks and was stopped at 03:36:43.949 +01:00. At 03:37:17.593 the copy had 273 rows and a coloring selected-parent walk tip at blue score 271. An empty peer logged IBD started at 03:37:20.939 and completed at 03:37:21.048, 109 ms, 271 headers and 271 blocks. The 10-second summary logged 271 blocks and 245 UTXO-validated blocks. At 03:37:34 both stores had 273 coloring rows and 0 rows on only one side. The fresh store's 2 differences are the lower-work pair. A later read of the copy at 03:37:47.783 still had 2 differences. The original listener stayed at 41 and 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run33.md). Study: [run 33](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run33-mid-span.md).

## Mini scan classes, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Counted at 03:35:13 +01:00. 149 gap-free tie-breaks in Mini runs 2 through 9. 66 stop at `ell + 2` with every score at the horizon. 83 scan the whole horizon and have a score below it. No other shape. The three negative scores are outside that set. An independent read at 03:43:19 agreed with those class counts. Not two machines. Not a rate. A side of length 32 remains unmeasured. [Run report](2026-12-31-dagknight-mini-scan-classes.md). Study: [Mini scan classes](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-scan-classes.md).

## Desk run 32, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. One miner logged 285 submitted blocks and was stopped at 03:32:40.015 +01:00. At 03:33:17.693 the copy had 327 rows and a coloring selected-parent walk tip at blue score 325. An empty peer logged IBD started at 03:33:21.318 and completed at 03:33:21.503, 185 ms, 325 headers and 325 blocks. The 10-second summary logged 325 blocks and 306 UTXO-validated blocks. At 03:33:35 both stores had 327 coloring rows and 0 rows on only one side. The fresh store's 2 differences are the lower-work pair. A later read of the copy at 03:33:51.312 still had 2 differences. The original listener stayed at 41 and 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run32.md). Study: [run 32](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run32-past-span.md).

## Mini score 1, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Written at 03:31:00 +01:00. On this pin score 1 is the second-to-last scanned position. Every complete max-m stanza on runs 3, 4, 7, 8, and 9 scanned the whole reference and has one score of 1, so the last scanned block did not witness for that side. The lower-work merges stop earlier and have no score of 1. An independent read at 03:34:04 agreed with those score-1 counts and the pin formulas. The stored parents are unchanged. A side of length 32 remains unmeasured. Not two machines. Not a rate. [Run report](2026-12-31-dagknight-mini-score-one.md). Study: [Mini score 1](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-score-one.md).

## Mini rank domain, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Counted at 03:28:44 +01:00. On this pin the tie-break keeps sides that qualify at the minimum width `m` and sides that qualify at `m + 1`. Every complete max-m stanza in Mini runs 2 through 9 logs only those ranks. Runs 2, 5, and 6 log two sides. Runs 3, 4, 7, 8, and 9 log three. Run 5 splits into 3 stanzas with both ranks at 19 and 12 with ranks 19 and 20. An independent read at 03:34:04 agreed with those rank lists. The stored parents are unchanged. A side of length 32 remains unmeasured. Not two machines. Not a rate. [Run report](2026-12-31-dagknight-mini-rank-domain.md). Study: [Mini rank domain](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-rank-domain.md).

## Mini witness-scan window, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Re-read at 03:25:10 +01:00 of Mini runs 2 through 9. On the lower-work merges the witness scan stops at `ell + 2`: run 2 scanned 7 of 14, run 5 scanned 11 of 22, run 6 scanned 16 of 32, and both scores stay at the horizon. On the max-work merges every complete stanza scans the whole reference and exactly one score is 1. Run 7 has 9 complete `m = 36` stanzas and 9 `m = 36` lines that are not complete. Three negative scores, all the run 4 lines already logged. The stored parents are unchanged. On these eight searches F is one more than the longest isolated side already logged, including the three lower-work runs where that side is outside the tie-break. An independent read at 03:31:12 agreed with the stanza totals, the scan lengths, and the two pin formulas. A side of length 32 remains unmeasured. Not two machines. Not a rate. [Run report](2026-12-31-dagknight-mini-scan-window.md). Study: [Mini scan window](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-scan-window.md).

## Desk run 31, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. A new copy of the 41-row listener. One miner logged 162 submitted blocks and was stopped at 03:22:22.563 +01:00. At 03:22:48.520 the copy had 203 rows, still 2 differences, and a coloring selected-parent walk tip at blue score 201. An empty peer launched at 03:23:14.546 logged no IBD line. It logged orphaned 100, then orphaned 98, unorphaned 20, accepted 3, and unorphaned 178. The 10-second summary logged 201 blocks and 181 UTXO-validated blocks. At 03:23:44 both stores had 203 coloring rows and 0 rows on only one side. The fresh store's 2 differences are the lower-work pair. The original listener stayed at 41 and 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run31.md). Study: [run 31](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run31-under-span.md).

## Desk run 30, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Same copy as run 29. No new mine. At 03:18:43.563 +01:00 the copy still had 478 rows and 2 differences. A second empty peer logged IBD started at 03:18:44.869 and completed at 03:18:45.026, 157 ms. Same logged counts as run 29: 476 headers, 476 blocks, 450 UTXO-validated in the 10-second summary. At 03:19:06 both stores had 478 coloring rows and 0 rows on only one side. The original listener stayed at 41 and 2. Not a rate. [Run report](2026-12-31-dagknight-desk-run30.md). Study: [run 30](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run30-ibd-repeat.md).

## Desk run 29, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. The original 41-row listener was copied and restarted, still 41 rows and 2 differences at 03:15:29.964 +01:00. The copy was mined to 478 rows by 03:15:30.028, still 2 differences, max coloring blue-set 25. An empty peer logged IBD started at 03:15:31.162 and completed at 03:15:31.343, 476 headers and 476 blocks, no error line. At 03:16:19 both stores had 478 coloring rows and 0 rows on only one side. The fresh store's 2 differences are the lower-work pair. Not a rate. [Run report](2026-12-31-dagknight-desk-run29.md). Study: [run 29](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run29-ibd-extended.md).

## Desk run 28, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Read-only open of the same 41-row store. No new process. At 03:05:14.188 +01:00 the store had exactly two coloring-blue-score-36 rows. At 03:05:38.627 it had 2 selected-parent differences, both on that pair. The one blue-score-2 search in each of runs 20, 22, and 24 names those two rows. The winner on all three is the row on the 16-row coloring selected-parent walk, witness score 1. The other row has witness score 2 and is off that walk. Not a cause. Not a rate. [Run report](2026-12-31-dagknight-desk-run28.md). Study: [run 28](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run28-score36-sides.md).

## Desk run 27, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Re-read of the empty-peer log from runs 20 and 22 through 26. No new process. The log has 237 `dk::tiebreak` lines, all inside the six connection-to-unorphan windows. Counts 72, 18, 18, 57, 54, and 18. Every window logged `m = 11` with blue score 14. The `m = 0` search with blue score 2 and horizon 2 appears once on each unorphan-36 window and on no unorphan-32 window. On those three searches the winner is the side with witness score 1. The line count does not separate the two results. Not a rate. [Run report](2026-12-31-dagknight-desk-run27.md). Study: [run 27](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run27-tiebreak-windows.md).

## Desk run 26, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Same order as runs 24 and 25. No new mine. The original listener was stopped at 02:49:07.151 +01:00, copied, and was back at 02:49:09.804. The empty peer started at 02:49:10.065 while the copy port was closed. The copy started at 02:49:14.217. Server line 02:49:15.592. Connection line 02:49:42.216, 26.624 seconds later. Accepted 3 at 02:49:43.233. Orphaned 36 and unorphaned 32 at 02:49:43.234. Processed window 35 blocks in 10.01s, 17 UTXO-validated. Compare at 02:49:55: copy 41 level-0 rows, fresh 37, same four absent groups as run 19. The original listener stayed at 41 and 2 selected-parent differences. No IBD line. Not a rate. Of the three empty-peer-first attempts, one unorphaned 36 and two unorphaned 32. [Run report](2026-12-31-dagknight-desk-run26.md). Study: [run 26](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run26-dial-first-third.md).

## Desk run 25, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Same order as run 24. No new mine. The original listener was stopped at 02:47:00.666 +01:00, copied, and was back at 02:47:03.434. The empty peer started at 02:47:03.750 while the copy port was closed. The copy started at 02:47:07.897. Server line 02:47:09.248. Connection line 02:47:35.866, 26.618 seconds later. At 02:47:36.881 the peer accepted 3, orphaned 36, and unorphaned 32. Processed window 35 blocks in 10.02s, 11 UTXO-validated. Compare at 02:47:48: copy 41 level-0 rows, fresh 37, same four absent groups as run 19. The original listener stayed at 41 and 2 selected-parent differences. No IBD line. Not a rate. Run 24 unorphaned 36 on this order. [Run report](2026-12-31-dagknight-desk-run25.md). Study: [run 25](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run25-dial-first-repeat.md).

## Desk run 24, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. The original listener was stopped at 02:44:22.709 +01:00, copied, and was back at 02:44:25.474. The empty peer started at 02:44:25.745 while the copy port was closed. The copy started at 02:44:29.848. Server line 02:44:31.137. Connection line 02:44:57.906, 26.769 seconds later. At 02:44:58.919 the peer accepted 3, orphaned 36, and unorphaned 36. Processed window 39 blocks, 14 UTXO-validated. Compare at 02:45:10: 41 level-0 rows on each side, 0 rows on only one side. The original listener stayed at 41 and 2 selected-parent differences. No IBD line. Not a rate. [Run report](2026-12-31-dagknight-desk-run24.md). Study: [run 24](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run24-dial-first.md).

## Desk run 23, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. The original listener was stopped at 02:41:30.277 +01:00, copied, and was back at 02:41:32.991. The copy was listening at 02:41:35.671. The empty peer started at 02:41:46.216, after eight one-second checks with an unchanged copy log and zero peers. At 02:41:48.310 the peer accepted 3, orphaned 36, and unorphaned 32. Processed window 35 blocks, 15 UTXO-validated. Compare at 02:41:59: copy 41 level-0 rows, fresh 37, same four absent groups as run 19. The original listener stayed at 41 and 2 selected-parent differences. No IBD line. Not a rate. [Run report](2026-12-31-dagknight-desk-run23.md). Study: [run 23](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run23-quiet-copy.md).

## Desk run 22, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. The original listener was stopped at 02:37:21.107 +01:00, copied, and was back at 02:37:23. The copy and one empty datadir started in that same second. At 02:37:26.568 the peer accepted 3, orphaned 36, and unorphaned 36. Processed window 39 blocks, 21 UTXO-validated. Compare at 02:37:38: 41 level-0 rows on each side, 0 rows on only one side. The original listener stayed at 41 and 2 selected-parent differences. No IBD line. Not a rate. [Run report](2026-12-31-dagknight-desk-run22.md). Study: [run 22](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run22-samestart.md).

## Desk run 21, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. The original listener restarted by run 20 at 02:33:33 +01:00. Not the deleted copy. No new mine. One empty datadir dialed it at 02:35:38. At 02:35:40.701 the peer accepted 3, orphaned 36, and unorphaned 32. Processed window 35 blocks, 11 UTXO-validated. Compare at 02:35:51: source 41 level-0 rows, fresh 37, 0 selected-parent differences, max blue-set 1. The four absent rows match run 19. No IBD line. Not a rate. Run 20's unorphan 36 was the other attempt. [Run report](2026-12-31-dagknight-desk-run21.md). Study: [run 21](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run21-restarted-listener.md).

## Desk run 20, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Same chain as run 15. The listener was stopped at 02:33:32.819 +01:00, copied, and was back at 02:33:35 with 41 level-0 rows and 2 selected-parent differences. One empty datadir dialed the copy. At 02:33:38.610 it accepted 3, orphaned 36, and unorphaned 36. A compare at 02:33:50 was 41 and 41. One later block was stored by both sides: 42 and 42, fresh side still 2 selected-parent differences, max coloring blue-set 25. The original listener stayed at 41 and 2. No IBD line. Not a rate. Runs 17 through 19 unorphaned 32 on their attempts. [Run report](2026-12-31-dagknight-desk-run20.md). Study: [run 20](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run20-unorphan-36.md).

## Desk run 19, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Same chain as run 15. No new mine. One empty datadir dialed the listener at 02:26:26 +01:00. At 02:26:28.416 the log accepted 3 blocks via relay, orphaned 36, and unorphaned 32. The processed window is 35 blocks. Reads at 02:28:09 and 02:30:02: fresh store 37 level-0 rows, 0 selected-parent differences, max blue-set 1, every fresh row present in the source. The four absent rows are two blue-score-36 merges whose three direct parents are already in the fresh store, then blue scores 38 and 39. Three of the four are on a 16-row coloring selected-parent walk. No IBD line. The peer was still up at 02:30:02. Not a rate. This page does not say those four blocks cannot be downloaded. [Run report](2026-12-31-dagknight-desk-run19.md). Study: [run 19](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run19-missing-four.md).

## Mini side-33 loopback split, lighter sides 29, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Three loopback processes, 01:49:23–01:50:19 +01:00. Targets 32, 29, and 29. The listener stopped at 33. Both dialers stopped at 29. Sum 91. One merge block, blue score 92, red list 0, blue list 59. Coloring selected parent blue score 33, blue work 16411758, against two parents at 14422454. Search `m = 33`, sides 3, scores 1, 34, and 34, winning rank 33. Tip count went from 3 to 1. A side of length 32 was not measured. A later parent walk reached 93 blocks and found one three-parent block, blue score 92, the unique max-work parent, and no red list on any reached block. Lower-work at largest side 31, max-work at largest side 33. Not two machines. Not a rate. [Run report](2026-12-31-dagknight-mini-run9.md). Study: [Mini run 9](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run9-side-33-gap4.md).

## Mini side-33 loopback split, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Three loopback processes, 01:37:05–01:37:54 +01:00. Targets 33, 30, and 30. Dialer C stopped at 31. Sum 94. One merge block, blue score 95, red list 0, blue list 62. Coloring selected parent blue score 33, blue work 16411758, against parents at 15417106 and 14919780. Three earlier two-parent blocks at blue scores 9, 12, and 13 have equal parent blue work. Search `m = 34`, sides 3, scores 34, 34, and 1, winning rank 34. Tip count went from 3 to 1. Lower-work at largest side 31, max-work at largest side 33. Not two machines. Not a rate. [Run report](2026-12-31-dagknight-mini-run8.md). Study: [Mini run 8](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run8-side-33.md).

## Mini tie-break side identity, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. No new mine. Re-read at 01:29 +01:00 of Mini runs 2 through 7. On the count-exact runs, largest side 13 and 21 leave the longest chain out of the tie-break and select a shorter chain's tip. Largest side 40 keeps all three chains and the score-1 side is the longest chain. Runs 6, 7, and 3 match those two shapes, each with one UTXO line missing on one process. The bracket stays between 31 and 36. Not two machines. Not a rate. [Run report](2026-12-31-dagknight-mini-side-identity.md). Study: [Mini side identity](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-side-identity.md).

## Mini side-36 loopback split, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Three loopback processes, 00:45:51–00:46:45 +01:00. Sides 36, 32, and 32 exactly, sum 100. Merge mine stopped at block count 103 from a target of 101. Selected chain grew by 1. Three sibling tips, blue score 101, red list 0, blue list 65. Coloring selected parent blue score 36, blue work 17903736, above two parents at blue score 32, blue work 15914432. Search log: `m = 36`, `g = 6`, `ell = 18`, sides 3, witness scores 37, 37, and 1, winning rank 36. A second conflict among the three new tips has winning rank 1. Lower-work at largest side 31, max-work at largest side 36, red list empty on both. Not two machines. Not a rate. [Run report](2026-12-31-dagknight-mini-run7.md). Study: [Mini run 7](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run7-side-36.md).

## Mini side-31 loopback split, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Three loopback processes, 00:38:44–00:39:31 +01:00. Listener target 30 stopped at 31. Sides 31, 26, and 26, sum 83. Merge block blue score 84, red list 0, blue list 58. Coloring selected parent blue score 26, blue work 12930476, under a parent at blue score 31, blue work 15417106. Search log: `m = 29`, `g = 5`, `ell = 14`, sides 2, both witness scores 32, winning rank 29. Two following blocks have one parent each. Lower-work at largest side 31, max-work at largest side 40, red list empty on both. Not two machines. Not a rate. [Run report](2026-12-31-dagknight-mini-run6.md). Study: [Mini run 6](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run6-side-31.md).

## Mini lower-work loopback split, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Three loopback processes, 00:34:38–00:35:15 +01:00. Listener target 20 stopped at 21. Sides 21, 18, and 18, sum 57. Merge block blue score 58, red list 0, blue list 40. Coloring selected parent blue score 18, blue work 8951868, under a parent at blue score 21, blue work 10443846. Search log at 00:35:12: `m = 19`, `g = 4`, `ell = 9`, sides 2, both witness scores 22, winning rank 19. A second block has one parent and blue score 59. Largest side 13 and largest side 21 stored a lower-work parent. Largest side 40 stored the max-work parent. Not two machines. Not a rate. [Run report](2026-12-31-dagknight-mini-run5.md). Study: [Mini run 5](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run5-lower-again.md).

## Mini boundary loopback split, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Three loopback processes, 00:21:58–00:23:00 +01:00. Sides 40, 35, and 35, sum 110. One merge block, blue score 111, red list 0, blue list 71. Coloring selected parent is the max-work parent, blue score 40, blue work 19893040. Search log at 00:22:57: `m = 39`, `g = 6`, `ell = 19`, sides 3, winning rank 40, witness score 1 on the winning side. The shorter three-way split on this host stored a lower-work parent. The longer one stored 93 reds and the max-work parent. Not two machines. Not a rate. [Run report](2026-12-31-dagknight-mini-run4.md). Study: [Mini run 4](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run4-boundary.md).

## Mini longer loopback split, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Three loopback processes, 00:17:37–00:19:41 +01:00. Sides 90, 80, and 80, sum 250. One merge block, blue score 158, red list 93, blue list 68. Coloring selected parent is the max-work parent, blue score 90, blue work 44759340. Search log at 00:19:38: `m = 94`, `g = 9`, `ell = 47`, sides 3, on all three processes. The shorter three-way split on this host stored a lower-work parent and no reds. Not two machines. Not a rate. [Run report](2026-12-31-dagknight-mini-run3.md). Study: [Mini run 3](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run3-longer-split.md).

## Mini loopback split, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Three loopback processes on the joiner host, 00:13:14–00:13:42 +01:00. The solo joiner and the public node stayed up. Sides 13, 11, and 11, sum 35. One merge block, blue score 36. Coloring selected parent blue work 5470586 against a direct parent at 6465238. Same verdict on all three processes. Red list length 0. Not two machines. Not a rate. [Run report](2026-12-31-dagknight-mini-run2.md). Study: [Mini run 2](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-run2-loopback-split.md).

## Mini joiner, Applied DAG Knight, 30 Dec 2026 (Grok Build)

Closed lab on the joiner host. Same pins as the desk study (`2e53dd7` and `9e266408`). The public node was left running. Idle from 23:34:42 +01:00: genesis RPC, one outbound SYN_SENT at 23:52:13, no handshake. Debug mine 23:56:08–23:57:18: two miner threads, 270 blocks, 268 chain-blocks, 1080 `dk::sp`, 12 rank-0 tie-breaks, equal blue work on all 12. Five transport-error dials through 00:05:10 on 31 Dec. Peer list stayed empty. Not two machines. Not an ordering result. Not a rate. [Run report](2026-12-30-dagknight-mini-node-b.md). Study: [Mini run 1](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-30-run1-solo-debug.md), commit `b6c519c`.

## Where run reports live

Our runs from 18 Sep to 3 Dec 2026 were first called "storms", so [../history/storms/](../history/storms/README.md) keeps that folder name and the `tn10-storm-…` repo names stay as they are, so links do not break. From now on, `history-of-runs/` is the single folder for all new run reports, and [../docs/](../docs/NEURON.md) is kept for playbooks and reference pages ([LESSONS.md](../docs/LESSONS.md), [NEURON.md](../docs/NEURON.md), [PUBLIC-NODE.md](../docs/PUBLIC-NODE.md) and similar). The 20 Dec 2026 reports already in `docs/` stay there for link stability.

## Applied DAG Knight reading, 30 Dec 2026 (Grok Build)

Closed lab. Spec `2e53dd7` (30 Dec 20:13:43Z) and rusty-kaspa `dagknight` `9e266408` (30 Dec 01:38:17Z). Release `kaspad` built 22:22:31–22:26:06 +01:00, exit 0. An unspecified listen address recorded public interface addresses into a fresh datadir; that process was stopped and the datadir deleted before any block was mined. The 22:28:32 +01:00 restart, bound to the private LAN address, has no publicly-routable log line. Run 1, 22:39:42–22:40:28 +01:00, one node, one CPU thread, no peer: the node accepted 129 coinbase blocks, and the six processed windows sum to 129, each at 1.00 parents and 1.00 mergeset. Highest full window under this setup: 30 blocks in 10.02s. Run 2, one host and two processes, 22:49:26–22:54:08: sides of 49 and 66, then one merge block with 2 parents and mergeset size 50. Coloring and topology selected parents matched on all 269 level-0 rows. Run 3, peered, 22:56:52–22:57:17: miners 72 and 87, each process processed 159, three new mergeset-size-2 blocks, selected parents still equal on 428 rows. Run 4, 22:58:47–23:02:16: sides of 215 and 144, then a merge mine of 35, three blocks with red-set length 144, selected parents still equal on 822 rows. Run 5, peered, 23:09:34–23:11:18: one thread and four threads, 265 and 1,099 submitted, 1,364 processed on each process, 34 new mergeset-size-2 blocks, selected parents still equal on 2,186 rows. Run 6, 23:14:59–23:17:12: two keys, self-spends, then 247 blocks and 394 transactions on each process, selected parents still equal on 2,433 rows. Run 7, 23:19:16–23:20:59: joiner restarted at debug, 146 blocks, 584 `dagknight` calls and 24 tie-breaks, selected parents still equal on 2,579 rows. Run 8, 23:23:04.371–23:23:06.067: fresh datadir, IBD completed in 1.696s, store matched on 2,579 rows. Run 9, a separate parameter set on a fresh pair, 23:31:16–23:37:09: merge depth 400, finality depth 100, pruning depth 300, eleven pruning passes, each logged pruned 0, the last logged traversed 1,100, selected parents equal on 1,486 level-0 rows. Those datadirs were deleted at 23:38:51. Not two machines. Not a DAG Knight ordering result. Not a rate. [Run report](2026-12-30-dagknight-applied-study.md). Study: [kaspa-dagknight-study](https://github.com/STP-KAS/kaspa-dagknight-study).

## Desk run 14, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Same pin `9e266408`. Three fresh loopback processes, 01:32:49–01:33:54 +01:00. Sides 13, 12, and 12, then 3 blocks. Processed windows sum to 40 on each process. Level-0 rows 42, selected parents equal, one mergeset of 25 blues and 0 reds. Not the other host's 13, 11, 11 split. Not a rate. [Run report](2026-12-31-dagknight-desk-run14.md). Study: [run 14](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run14-gap1.md).

## Desk run 15, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Same pin `9e266408`. Three fresh loopback processes, 01:37:28–01:37:55 +01:00. Sides 13, 11, and 11, then 4 blocks. All three stores: 41 level-0 rows, 2 selected-parent differences. Coloring parent blue score 11, work 5470586, against topology parent blue score 13. Coloring work is lower. Red-set 0. Run 14's one-block gap stored 0 differences. Not a rate. [Run report](2026-12-31-dagknight-desk-run15.md). Study: [run 15](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run15-lower-work.md).

## Desk run 16, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Same datadirs as run 15. No new blocks. Dialer C reopened 01:40:06 +01:00 and the listener reopened 01:40:31. Each read back 41 level-0 rows and the same 2 lower-work differences (coloring parent work 5470586, blue score 11, topology parent blue score 13). Not a fresh download. Not a rate. [Run report](2026-12-31-dagknight-desk-run16.md). Study: [run 16](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run16-reopen.md).

## Desk run 17, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Same listener as run 15. No new mine. Three empty datadirs, 01:41:39, 01:43:00, and 01:47:50 +01:00. Each stored 37 level-0 rows and 0 selected-parent differences. Each log accepted 3, orphaned 36, and unorphaned 32. The source stayed at 41 rows and the same 2 lower-work differences. The third attempt kept its peer up through 01:51:35. Not a rate. This page does not say the 4 orphaned blocks cannot be downloaded. [Run report](2026-12-31-dagknight-desk-run17.md). Study: [run 17](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run17-fresh-peer.md).

## Desk run 18, Applied DAG Knight, 31 Dec 2026 (Grok Build)

Closed lab. Same chain as run 15. No new mine. The listener was stopped at 01:57:11 +01:00, copied, and was back at 01:57:14. A new process opened the copy. One empty datadir dialed only that copy. The copy read 41 level-0 rows and the same 2 lower-work differences. The fresh peer stored 37 rows and 0 differences. Log: accepted 3, orphaned 36, unorphaned 32, no IBD line. The peer was still up at 01:57:43. Not a rate. This page does not say the 4 orphaned blocks cannot be downloaded. [Run report](2026-12-31-dagknight-desk-run18.md). Study: [run 18](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-31-run18-cold-copy.md).

## Public TN14 one-hour scale mix, 30 Dec 2026 (Grok Build)

Same already-running public TN14 node, `kaspad 2.3.0-tn14.1`, synced, not restarted. One paced hour, 12:10:30 to 13:10:45. Regular rails: `p2pk` 55,651, `priority_5x` 55,684, `priority_25x` 55,508, `churn` 171, 167,014 submitted, 0 rejected. SilverScript families, each submitted, accepted, and confirmed, 0 rejected: `argent` 6,194, `ksd_swap` 6,176, `tictactoe` 5,075, `ksd_mint` 6,156, `agenc` 680, total 24,281. Counted total 191,295. Mempool samples 0 to 49, ended at 0. Free disk samples 42.23 GB to 50.06 GB. `payload_64k` and the PQ rails were not in this hour. Not a rate. [Run report](2026-12-30-tn14-scale-hour.md).

## Public TN14 scale mix, 30 Dec 2026 (Grok Build)

Same already-running public TN14 node, `kaspad 2.3.0-tn14.1`, synced, not restarted. Two paced 40-second windows. Regular rails from 10:45:55 to 10:46:35: `p2pk` 619, `priority_5x` 619, `priority_25x` 616, `churn` 151, 2,005 submitted, 0 rejected. Mempool samples 3 to 39, then 0 again. SilverScript families from 10:47:16 to 10:47:56: `argent` 70, `ksd_swap` 70, `tictactoe` 69, `ksd_mint` 66, `agenc` 12, each submitted, accepted, and confirmed, 0 rejected. Mempool samples 0 to 7, ended at 0. Counted total 2,292. Family submits in the first window were not saved and stay outside that total. `payload_64k` and the PQ rails were not in this pass. Not a rate. [Run report](2026-12-30-tn14-scale-1500.md).

## Epsilon selected-parent side bodies on public TN14, 29 Dec 2026 (read-only, Grok Build)

Same already-running public TN14 node, `kaspad 2.3.0-tn14.1`, synced, not restarted. No transaction was submitted. At 17:51:39 the two children of the header-only selected parent that are not the pruning point were read with transactions requested. The pruning-point DAA is still 2,181,794. One child has that same DAA score and returned 861 transaction messages. The other is 2 DAA scores below the pruning point, is not marked header-only, and returned 1 transaction message. Virtual DAA was 3,643,285. Block count and header count were both 1,461,491. Mempool was 0. Not a `follow`, not an `audit`, not the 16:10 selected-path sample, not the 16:31 retention reading, not the 17:11 child read, and not the 17:33 parent body. Not a rate. The fan 512 projection remains 511 siblings left. [Run report](2026-12-28-tn14-epsilon-foundations.md). Study copy: [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-side-bodies.md).

## Epsilon pruning-point parent on public TN14, 29 Dec 2026 (read-only, Grok Build)

Same already-running public TN14 node, `kaspad 2.3.0-tn14.1`, synced, not restarted. No transaction was submitted. Just before 17:33:03 the pruning point and its selected parent were read with transactions requested. The pruning-point DAA is still 2,181,794. That response did not carry the header-only mark and contained 861 transaction messages. The selected parent is marked header-only, is 4 DAA scores below, and contained no transaction messages. Virtual DAA was 3,631,624. Block count and header count were both 1,449,830. Mempool was 0. Not a `follow`, not an `audit`, not the 16:10 selected-path sample, not the 16:31 retention reading, and not the 17:11 child read. Not a rate. The fan 512 projection remains 511 siblings left. [Run report](2026-12-28-tn14-epsilon-foundations.md). Study copy: [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-parent-body.md).

## Epsilon pruning-point child on public TN14, 29 Dec 2026 (read-only, Grok Build)

Same already-running public TN14 node, `kaspad 2.3.0-tn14.1`, synced, not restarted. No transaction was submitted. Just before 17:11:44 the pruning point's only direct child was read with transactions left off. Neither header was marked header-only. The child is one DAA score and one blue score above the pruning point, whose DAA score is still 2,181,794. Virtual DAA was 3,618,780. Block count and header count were both 1,436,986. Mempool was 0. Not a `follow`, not an `audit`, not the 16:10 selected-path sample, and not the 16:31 retention reading. Not a rate. The fan 512 projection remains 511 siblings left. [Run report](2026-12-28-tn14-epsilon-foundations.md). Study copy: [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-child-body.md).

## Epsilon retention reading on public TN14, 29 Dec 2026 (read-only, Grok Build)

Same already-running public TN14 node, `kaspad 2.3.0-tn14.1`, synced, not restarted. No transaction was submitted. At 16:31:01 a dag and header reading, not a `follow` and not the 16:10 selected-path sample. Mempool was 1 on one wait reading, then 0. Virtual DAA was 3,595,874. The pruning-point DAA was 2,181,794, so the gap was 1,414,080. The sink timestamp was 141,443.270 seconds after the pruning-point timestamp. The node's block-count estimate matched that DAA gap and is not a body census. Not a rate. The fan 512 projection remains 511 siblings left. [Run report](2026-12-28-tn14-epsilon-foundations.md). Study copy: [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-retention.md).

## Epsilon selected-path headers on public TN14, 29 Dec 2026 (read-only, Grok Build)

Same already-running public TN14 node, `kaspad 2.3.0-tn14.1`, synced, not restarted. No transaction was submitted. From 16:10:11 to 16:10:22 a headers-only selected-path sample started at the sink, then took two more samples 5 seconds apart. Added hashes were 0, then 26, then 31. Removed hashes were 0. Accepted transaction ids were not requested. Mempool was 0 before and after. Tips stayed 3. Not a `follow`, not an `audit`, and not the six twofold windows. Not a rate. The fan 512 projection remains 511 siblings left. [Run report](2026-12-28-tn14-epsilon-foundations.md). Study copy: [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-selected-path.md).

## Epsilon stock audit on public TN14, 29 Dec 2026 (read-only, Grok Build)

Same already-running public TN14 node, `kaspad 2.3.0-tn14.1`, synced, not restarted. No transaction was submitted. From 15:51:41 to 15:52:11, stock `audit 1` started at the pre-lock sink of each twofold round. Every command exited 0. Each page added about 1,290 blocks. P2SH inputs were 793, 788, 757, 628, 119, and 117, with openings 1,131, 1,124, 1,077, 884, 119, and 117. The pages overlap and mix other inputs. The last page still has 117 P2SH inputs; the 512-output fan spent one. A larger fan was not broadcast, and the worker was not topped up. Not a rate. [Run report](2026-12-28-tn14-epsilon-foundations.md). Study copy: [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-stock-audit.md).

## Argent translation validation, 29 Dec 2026 (Grok Build)

[argent-lang/argent](https://github.com/argent-lang/argent) branch `formal` at `351525b4`. The published plan checks each compilation with an isolated validator and aims to prove, in Lean, that acceptance implies the stated guarantees. `theorem Argent.verified` assigns 132 fields in `Soundness.lean`. The plan still marks the end-to-end release criterion open, and SilverScript-to-opcode compilation stays an assumption. On this desk, from 15:35:19 to 15:37:49, `cargo test --workspace --locked` exited 0: 1,076 passed, 0 failed, 0 ignored. The compiler library result includes 121 validator-module tests, all passed, 118 of them in the mutation directory. `cargo fmt --check --all` exited 0. `examples/tickets.ag` built in 4.000 s and the compile path calls `validator::check`. No transaction was submitted. The Lean replay was not run. Not a chain result. [Run report](2026-12-29-argent-translation-validation.md).

## Epsilon twofold on public TN14, 29 Dec 2026 (Grok Build)

Same already-running public TN14 node, `kaspad 2.3.0-tn14.1`, synced, not restarted. From 15:23:36 to 15:25:14 an isolated worker broadcast the three cases at 2, 16, 64, and 256 sets, then one shared script across 128 outputs and across 512. Zero rejects. One 700 tKAS top-up, not from the mining address, paid for the wide rounds. On each round alone, ranking did not change the 1,024-byte result: twelve one-row scripts, and a single 78-byte script covered 511 siblings. In one index that held both the 256-set round and the 512-output fan, stock knew 0 of 767 shared rows and ranked knew the 511 fan rows by dropping one successor. Mismatch 0. Not a rate. [Run report](2026-12-28-tn14-epsilon-foundations.md). Study copy: [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-twofold.md).

## Epsilon live rounds on public TN14, 29 Dec 2026 (Grok Build)

Same already-running public TN14 node, `kaspad 2.3.0-tn14.1`, synced, not restarted. From 13:25:59 to 13:35:52 an isolated worker broadcast the three Epsilon cases at 1, 8, 32, and 128 sets, then one shared script across 64 outputs and across 256. Zero lock rejects and zero spend rejects on the completed rounds. A 1 MiB index knew every sibling and every successor and left every untouched output unknown. A late joiner with the same budget matched it. A 1,024-byte index stored 12 scripts in the mixed rounds and left the rest unknown. One 78-byte charge covered 255 siblings. Stock `follow` on the mixed rounds matched the spends: 2 P2SH and 3 openings, then 16/24, 64/96, and 256/384. Not a rate. The closed profile was not started. [Run report](2026-12-28-tn14-epsilon-foundations.md). Study copy: [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-live-rounds.md).

## Epsilon page ladder on public TN14, 29 Dec 2026 (read-only, Grok Build)

Same already-running public TN14 node, `kaspad 2.3.0-tn14.1`, synced, not restarted. No transaction was submitted. From 13:09:26 to 13:12:40 desk time: `control`, then `follow` 1, 4, 8, 16, and 32, and `audit` 1 and 2. Every command exited 0. The widest follow returned 32 pages, 532 added blocks, 1,103 transactions, 1,111 inputs, 0 P2SH, 0 openings, in 96.559 s of wall time including the tool's 3 s pause before each page. Audits executed every input on their pages and still saw 0 P2SH. Not a coverage measurement. [Run report](2026-12-28-tn14-epsilon-foundations.md). Study copy: [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-pages.md).

## Epsilon foundations on public TN14, 28 Dec 2026 (read-only, Grok Build)

`csi-tn14` from [michaelsutton/kaspa-epsilon](https://github.com/michaelsutton/kaspa-epsilon) `bc4a42f4`, built against rusty-kaspa `e14645cb` (`v2.3.0-tn14.1`). Two read-only commands on the already-running public TN14 node at 17:47 Europe/Brussels. `control` exited 0 and verified a 35-byte synthetic successor against one real header. `follow 1` exited 0: 16 added blocks, 31 transactions, 25 inputs, 0 P2SH, 0 openings. No transaction was submitted. Not a rate. Not a coverage measurement. The study is [STP-KAS/kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note). [Run report](2026-12-28-tn14-epsilon-foundations.md).

## Desk closed pipelined mix on the sample-rate chain, 28 Dec 2026 (run with Grok Build)

The same closed chain as the sample-rate page, resumed on its existing datadirs, loopback only, one mining thread. Two windows with 48 submits in flight. A 12,000-spend window submitted and mined 12,000 on both nodes, 0 rejected, in 3.371 s of submitting (3,559.8 offered tx/s over that submit call). Accepting-block latency was p50 957 ms, p95 2,548 ms, p99 4,149 ms. The node's unique-tx counter put all 12,000 in one 10-second snapshot at 1,199.85. A 24,000-spend window submitted and mined 24,000 on both nodes, 0 rejected, in 8.818 s of submitting (2,721.7 offered tx/s). Accepting-block latency was p50 918 ms, p95 3,116 ms, p99 4,655 ms. The unique-tx counter read 2,040.44 then 356.45 across two snapshots, and those accepted-block counts sum to 24,000. Peer input was 0 in both windows. Both nodes verified the QuHash commitment when the pruning point moved during the second window. No advisory. [Run report](2026-12-28-tn14-quhash-pq-scale-desk-pipeline.md).

## PR #1233 study and merged sighash-cache bench, 28 Dec 2026 (local Grok Build on desk)

Read of `kaspanet/rusty-kaspa` PR #1233 against our 14–28 Dec notes. The merge `546fd3cd` (2026-12-27 13:15 Europe/Brussels) caches a sighash per script and per flag inside the script engine. It does not keep the per-input concurrent cache from the earlier commit `25070115`, which is the commit we benchmarked on 27 Dec. This evening's desk run, Windows 11 Pro, Rust 1.97.1, executed the two merged cache unit tests (2 passed) and the upstream block-sized `sighash_density` bench on `546fd3cd` (11-sample medians, sequential and per-input parallel). No transaction was submitted. The already-running public TN14 node is still `kaspad 2.3.0-tn14.1` and was not restarted. Not a network rate. [Run report](2026-12-28-pr1233-kaspa-master-study-and-tn14-test.md).

## Desk closed sample-rate IBD and larger mix, 28 Dec 2026 (run with Grok Build)

A later closed TN14-code chain on the desk, same `kaspad 2.3.0-tn14.1` binary, one mining thread, loopback only, about 15:57–16:10 Brussels. Difficulty sample rate 1 and past-median sample rate 20, with the stock window sizes. Nineteen families were accepted again (19 submitted, 19 accepted, 0 rejected). A 6,000-spend mix had 5,756 submitted and 5,756 mined, 0 rejected, in 90.003 s (63.95 own-fleet tx/s over that window). Accepting-block latency was p50 177 ms, p95 512 ms, p99 652 ms. The pruning point moved twice. A fresh node took a headers proof, imported 663 trusted DAA blocks, and then matched the other two nodes, including 7 version-3 commitments. No advisory. [Run report](2026-12-28-tn14-quhash-pq-scale-desk-rate.md).

## Desk closed QuHash and PQ catalog, 28 Dec 2026 (run with Grok Build)

A closed TN14-code chain on the desk, `kaspad 2.3.0-tn14.1`, one mining thread, loopback only, about 11:40–12:06 Brussels. Nineteen families, including all twelve SPHINCS+ sets, WOTS+C, QM31, a field switch, Blake2s, and a Merkle fold, were each accepted on three fresh chains (19 submitted, 19 accepted, 0 rejected). A 240-spend mix on the first chain was submitted and mined with 0 rejects in 41.222 s (5.82 own-fleet tx/s over that window). Accepting-block latency was p50 135 ms, p95 362 ms, p99 528 ms. Two later headers-proof IBDs stopped on a short DAA window (37 entries, then 7). A third chain, synced while it still retained every block, matched 6 headers, including the commitment. `cargo test` on `tn14` at `546fd3cd` re-ran the txscript library (177 passed, 0 failed, 3 ignored) and one mining standardness test (1 passed). No new public broadcast and no advisory. [Run report](2026-12-28-tn14-quhash-pq-scale-desk.md).

## Mini public field, Merkle, and Blake2s round, 28 Dec 2026 (run with Grok Build)

Nine P2SH families on the already-running public TN14 node: M31 add, sub, and inverse, a QM31 inverse, a field switch, Blake2s, two Merkle folds, and Blake2s followed by one Merkle step. Each was accepted twice and the spend output came back. A later pair put a dropped tag in each redeem script: 18 addresses, 18 spends, all in accepting DAA 2,547,083, empty-mempool p50 338 ms. The twelve-set SPHINCS+ table is a source model checked against the published `Sha2_128s` row. `Shake128s` and `Shake128f` come out compute-bound; the other ten come out transient-bound. No new signer, no new devnet, no advisory. Desk cross-audit of these spends is still open. [Run report](2026-12-28-tn14-quhash-pq-scale-mini.md).

## Desk closed devnet multi-rail, 28 Dec 2026 (run with Grok Build)

A separate closed devnet on the desk, `kaspad 2.3.0-tn14.1`, loopback only, from 10:53 to 11:13 Brussels. Not the Mini PC chain logged below, and not a public TN14 rate. A same-day revision adds the poll p95, the first fee-floor miss (100,000 sompi against a required 162,400), burst-end virtual DAA 1,517 with 494 retained blocks, and the seven QuHash proof-size steps. A 20-second mix of P2PK, a higher-fee canary, an ArgentTicket create plus 12 transfers, and a finite-field spend ran with zero peers. A later full block (compute mass 498,568 of 500,000, 307 non-coinbase) took all 50 high-fee spends that were submitted second and 257 of 340 low-fee spends that were submitted first. A field spend at compute budget 1 confirmed at compute mass 746. The second loopback node matched sink, pruning point, and both QuHash commitments after IBD. `cargo test -p kaspa-txscript --lib` on `tn14` at `546fd3cd` was 177 passed, 0 failed, 3 ignored, including the PR #1233 sighash-cache tests and the SPHINCS+, WOTS+C, and field tests. The release binary was not rebuilt. No new advisory. [Run report](2026-12-28-tn14-desk-closed-multirail.md).

## Closed devnet QuHash IBD and pruning, 28 Dec 2026 (run with Grok Build)

A closed two-node devnet on the Mini PC, `kaspad 2.3.0-tn14.1`, `ram-scale` 0.6, loopback only, from 10:53 to 11:11 Brussels. The public TN14 node was left running. The first IBD stopped because a shortened difficulty window was not full yet (86 samples against a 661-sample bound). After the sample rate was tightened and the chain rebuilt, fresh IBDs and two interrupted restarts matched the mining node exactly, including after 21 P2PK spends and 6 covenant-binding spends. Final checkpoint: virtual DAA 7,655, pruning-point blue score 6,480, 1,176 retained blocks, both QuHash commitments equal. SPHINCS+, WOTS+C, and finite-field scripts were not built in this closed chain. No new advisory and no upstream report. [Run report](2026-12-28-tn14-closed-devnet-ibd-pruning.md).

## Scaled public TN14 testing log, 27 Dec 2026 (logged with Grok Bot)

Interim log of the public TN14 scaled load campaign: baseline 78 tx/s, +14% to 90, +40% to 109, then the next +40% ramp. Includes anonymized peer health, the zero-overlap worker check, and live `kaspad` Evidence A inclusion checks. The same log is in [STP-KAS/tn-security-advisories](https://github.com/STP-KAS/tn-security-advisories/blob/main/tn14-public-testing/2026-12-27-scaled-tn14-public-testing.md).

- [2026-12-27-scaled-tn14-public-testing.md](2026-12-27-scaled-tn14-public-testing.md)

## TN14 Track A Stage 4 — Full-stack multi-rail, covenant, PQ, finite-field, and QuHash mix, 26 Dec 2026 (run with Grok Bot)

A 10-minute full-stack public TN14 (`v2.3.0-tn14.1`) mix on our Windows 11 Pro desk PC (with Mini PC observer-only and Linux orchestration), run with Grok Bot, combining our Stage 3 rails (`OpSphincs`, `OpWotsC`, finite-field/`OpMerkleFold`, and QuHash 20x3 tKAS UTXO churn) simultaneously with our Stage 2 high-throughput rails (`p2pk`, `priority_5x`, `priority_25x`, all 5 SilverScript covenant families, `bulk_32kb`, `payload_64k`, and chained `OpBlake2s`). Evidence A from our desk node across the full window (`12:40:26`–`12:53:27`, `780.55 s`, `3,695` chain blocks, `7,188` blue blocks, `0` red blocks, mempool drained to `0`) confirmed `98,616` mined accepted non-coinbase transactions (`126.34 tx/s` full window; `95,099` txs / `158.50 tx/s` across the core 10-minute load window `12:41`–`12:50`, peak `109` txs/block, `229,956` total UTXO transitions). All `86,073` directly txid-logged transactions across 15 rails confirmed `100.0%` on-chain, with `OpSphincs` (`797`), `OpWotsC` (`1,200`, persisted counter `next=2765`, zero key reuse), finite-field/`OpMerkleFold` (`1,200`), all 5 covenant families (`34,065`), `bulk_32kb` (`6,513`), `p2pk` (`15,270`), `priority_5x` (`6,212`), `priority_25x` (`12,003`), `payload_64k` (`2,699`), and `churn` (`6,057`) all mining in every core minute under `411–475 sompi/mass` congestion; high-I/O QuHash churn (`57` mined, `1,290` transitions) was throttled to `0–4/min` by the live fee auction at `0.005 tKAS` fee. Not a throughput ceiling. [Run report](2026-12-26-tn14-track-a-stage4-fullstack-mix.md).

## TN14 Track A Stage 3 — PQ, finite-field, and QuHash UTXO churn, 26 Dec 2026 (run with Grok Bot)

A verified live smoke test (`12:11:24`–`12:12:25`, 8 lanes) followed by a scaled 10-minute endurance run (`12:12:48`–`12:23:37`, 42 parallel lanes) on public TN14 (`v2.3.0-tn14.1`, Windows 11 Pro desk PC, Mini PC observer-only, Linux orchestration), run with Grok Bot. Evidence A from our desk node across the 10-minute window (`648.5 s`, `3,855` chain blocks, `6,648` blue blocks, `0` red blocks, mempool drained to `0`) confirmed `7,376` mined accepted non-coinbase transactions (`11.37 tx/s`, peak `39` txs/block) including `100%` of our `5,822` submitted Stage 3 rail transactions continuously in every minute from `12:12` through `12:22`: `834` `OpSphincs` (SPHINCS+), `1,390` `OpWotsC` (persisted one-time key counter, zero reuse), `1,390` finite-field + `OpMerkleFold`, and `2,208` QuHash UTXO-churn transactions (`25,312` UTXOs spent and `25,448` created; `61,826` total UTXO transitions across the window). Not a new throughput ceiling. [Run report](2026-12-26-tn14-track-a-stage3-pq-field-quhash.md).

## TN14 Track A Stage 2 endurance, 26 Dec 2026 (run with Grok Bot)

Two 15-minute public TN14 endurance windows on the Windows 11 Pro desk PC, with the Mini PC observer-only, logged with Grok Bot. The first window, `11:17:46` to `11:33:11`, counted `354,350` mined accepted non-coinbase transactions, `383.04` tx/s, and `0` red blocks. Plain `OpBlake2s` spends mined from `11:17:47` through `11:32:47`, but the payload32k PQ lane stopped at `11:28:41`. A follow-up window, `11:38:14` to `11:53:42`, counted `132,253` mined accepted non-coinbase transactions, `142.55` tx/s, and `0` red blocks, with all three PQ spend lanes mined in every minute from 11:38 through 11:53. That follow-up did not keep p2pk or the priority rails continuous. Not a new ceiling. [Run report](2026-12-26-tn14-track-a-stage2-endurance.md).

## TN14 Track A Stage 1 multi-rail burst, 26 Dec 2026 (run with Grok Bot)

A modest verification burst on public TN14 (`v2.3.0-tn14.1`, Windows 11 Pro desk PC, Mini PC observer-only, Linux orchestration), from `10:43:01` to `10:49:07` Brussels. Evidence A from our desk node counted `120,213` mined accepted non-coinbase transactions, `328.75` tx/s, `2,971` blue blocks and `0` red blocks, across the 10 rails, the 5 SilverScript covenant families, and pure `OpBlake2s` locks and spends. `priority_25x` mined `9,834`. The 32 PQ spends were mined, but only at `10:49:02` to `10:49:03`, at the end of the window. Not a new ceiling. [Run report](2026-12-26-tn14-track-a-stage1-burst.md).

## TN14 48-hour review and planned upcoming runs, 26 Dec 2026 (logged with Grok Bot)

A log and a plan, not a run result. It records the upstream review activity on our public rusty-kaspa reports over the last 48 hours (PR #1150, fork PR atharaldsen/rusty-kaspa#2, the three review rounds on PR #1221, and PR #1229 fixing #1220), our code check of the open fix PRs with follow-up checks (including Gap A on #1221), a merged summary of our two TN14 work streams, and the TN14 runs planned for the coming days: public TN14 bursts and long runs across all 10 rails, the 5 SilverScript covenant families and PQ spends, plus isolated local-node regression checks. Nothing in the plan has been run yet. [Review and plan](2026-12-26-tn14-48h-review-and-planned-runs.md).

## TN14 at-scale multi-rail, covenant-family, and PQ-based run, 25 Dec 2026 (run with Grok Bot)

Our gradual, multi-stage at-scale TN14 (`v2.3.0-tn14.1`) campaign across our Windows 11 Pro desk host (8 parallel Node.js processes, up to 120 workers), Windows 11 Pro mini host (8 RAM-guarded workers, 2.0 GB floor), and Linux orchestration host (`17:03:04`–`17:50:25` Brussels). Across five Evidence A-verified stages, `869,304` accepted non-coinbase transactions and `272.532 MB` of on-chain payloads were mined across `7,716` blue blocks with `0` red blocks, `0` crashes, and `0` dropped peers: Stage 1 hit `1,490.46 mined tx/s` (`322,465` txs); Stage 2 sustained `1,587.90 mined tx/s` for 5 minutes (`483,699` txs, 2x live fee auction, `4.01 s` drain); Stages 3A–3B confirmed all 5 SilverScript covenant families (`argent`, `ksd_swap`, `tictactoe`, `ksd_mint`, `agenc`, `17,333` txs, 100% confirmed) alongside `bulk_32kb`, `payload_64k` (`193.438 MB`), regular/churn rails, and a 2.9x fee surge; Stage 3C confirmed `9,404` pure zero-ECDSA PQ-to-PQ `OpBlake2s` spends (`151.15 mined tx/s`, `60.875 MB` PQ payloads, `0` rejects). [Run report](2026-12-25-tn14-at-scale-stress-run.md).

## TN14 pre-mainnet multi-rail stress run, 25 Dec 2026 (run with Grok Bot)

Our first phased, Evidence A-verified multi-rail stress and congestion run on public TN14 (`v2.3.0-tn14.1`, Windows 11 Pro desk + mini nodes, Linux orchestration). Across Phases 1–3 (`16:23:41`–`16:36:15` Brussels), `123,713` accepted non-coinbase transactions and `728.407 MB` of on-chain payloads (including `6,277` x 64 KB payloads) were mined across `6,922` blue blocks with `0` red blocks, `0` client rejections, and `0` dropped peers. Phase 3 held both nodes under simultaneous 30-worker congestion (876–1,095 desk mempool, 623–1,215 mini mempool) at `362.59 mined tx/s` full-window (`73,736` txs, `338.516 MB` payload) and drained cleanly to `0` in `12 s`. [Run report](2026-12-25-tn14-pre-mainnet-stress-run.md).

## TN10 teardown and TN14 cutover, 25 Dec 2026 (run with Grok Bot)

Our move from TN10 to the open public TN14 (`v2.3.0-tn14.1`, `e14645cb`). The desk PC (Windows 11 Pro) runs a public TN14 node and the `STP Desk` miner (8 threads, 11.60–11.73 Mhash/s); the mini PC (Windows 11 Pro) runs an outbound-only TN14 node and the `STP Mini` miner (2 threads, 1.39–1.49 Mhash/s). Both nodes synced with 2 public TN14 peers. No TN10 process was left on the desk PC or on Grok Bot's Linux computer; on the mini PC the old elevated TN10 node and miner are still running because our shell is not elevated. Not a load run and not a throughput result. [Cutover log](2026-12-25-tn14-cutover.md).

## TN14 `pq` study of `OpWotsC` and `OpSphincs`, 25 Dec 2026 (cross-log, not a TN10 run)

An isolated local Testnet-14 (`pq`, `e5fdb3e5`) study logged in `kaspa-ots-note` (Passes 1–26, Findings 29–54; Waves 9–11 audit QuHash on `2833a3d`; complete 8-wave study including the `OpSigHash` 2.87 BPS DoS & 100.62 BPS proof-of-fix patch and final covenant/stack-memory sweep). Merged PR #1214 (`045eb46a`) verified live across all 12 sets (18.45–26.40 ms p50; 34.31 BPS 25-block `Shake256f` burst); `slh-dsa 0.2.0` passed 56,204 adversarial cases with 0 `unsafe` and 0 panics. `OpWotsC` stayed inside the 100 ms budget; flat-priced 1-input `OpSphincs` blocks reached 750.00 ms (1.33 BPS burst), a local per-set repricing prototype brought `Shake192f` to 31.91 ms (31.37 BPS, 0.00 s lag), and a 94-byte Hybrid PQ Covenant Vault (`OpWotsC` fast-path + stateless `OpSphincs` `Sha2_128s` recovery) confirmed live on stock TN14. No TN10 node took part. Not a TN10 result and not a new ceiling. [Note](2026-12-25-tn14-pq-wots-sphincs-study.md).

## Root-cause investigation: `kaspad v2.3.0` mempool byte-cap panic, 24 Dec 2026 (run with Grok Bot)

Root-cause analysis, deterministic reproduction, and sandbox fix verification for the `validate_and_insert_transaction.rs:123` panic that stopped Findings 267–270. Two interacting defects in `kaspa-mining` (also still on upstream `master`) allow a transaction to exist in both `orphan_pool` and `transaction_pool` at once, causing `remove_transaction` during `MakingRoom` eviction to return early on the `orphan_pool` branch without freeing `transaction_pool` bytes. Reproduced deterministically on unmodified `v2.3.0` and verified a 3-file candidate patch (`53 / 53` `kaspa-mining` tests passing in our Linux sandbox). An isolated side-by-side patched `v2.3.0` validation run on the desk PC is in progress (stock desk node and Mini untouched); upstream already has open PR [#1150](https://github.com/kaspanet/rusty-kaspa/pull/1150) for this mechanism. [Investigation](2026-12-24-v230-mempool-byte-cap-investigation.md) · [Validation run](2026-12-24-v230-patched-mempool-validation-run.md).

## Repeat 12-hour rails aborted at minute 597, 24 Dec 2026 (run with Grok Build)

The Finding 269 clock stopped at `18:27:54.969` Brussels, minute `597` of `720`. Same desk mempool byte check as the morning. The printed line includes the transaction being added: count `6,057` against `1,000,000`, estimate `1,000,143,961` against `1,000,000,000` (over by `143,961` bytes). The make-room-or-reject step did neither. The operator checked: the Mini had no outage. Partial count is not a rate. Not a new ceiling. [Abort](2026-12-24-v230-rails-12h-repeat-abort.md). Finding 270.

## 12-hour rails restarted, with a low extra rail, 24 Dec 2026 (run with Grok Build)

The same 80 percent rails as the aborted clock (`38 / 640 / 640 / 640 / 29 / 19`, `200 sompi/g`, `pipe = 1`, `43,200 s`). Start `08:29:54` Brussels. End `20:29:54` Brussels. The clock is the stop. At `09:28` a low extra rail was added beside them: `2` flood, `1` swap, `1` mint analog, also `200 sompi/g` and `pipe = 1`. That is a small slice of the kaspa-ots-note load, not a replay of it. The clock was still open at minute `336`. An estimate at minute `346`, not a count: if that pace held to `20:29:54`, about `24,510,000` non-coinbase, about `23,760,000` on the six rails. The byte assert can still stop the clock. Not a rate we keep. Not a result and not a new ceiling. Findings 256–268 stay as published. [Start](2026-12-24-v230-rails-12h-restart.md). Finding 269.

## Mini node watch, 24 Dec 2026

The Mini `v2.3.0` node and its 7-thread miner, watched after the 06:55:11.586 abort. If either process is gone, the same private pruned node is started again on the existing datadir and the miner is started again. Each move is a row. Not a new result. [Log](2026-12-24-mini-watch.md).

## Aborted 12-hour rails, and two node aborts, 24 Dec 2026 (run with Grok Build)

One rails-only clock at 80 percent of the Finding 265 lanes (`38 / 640 / 640 / 640 / 29 / 19`, `200 sompi/g`, `pipe = 1`), set for 12 hours. It stopped at minute `416` of `720`. The desk `v2.3.0` process aborted at `06:54:52.340` Brussels on the mempool byte check (`1,000,056,112` against `1,000,000,000`). The Mini's `v2.3.0` node aborted at `06:55:11.586` Brussels, `19.2` seconds later, on the same check (`400,083,566` against `400,000,000`). The link was checked and was up. We do not know why the byte counter stayed over after eviction. Not a result and not a new ceiling. Findings 256–266 stay as published. [Record](2026-12-24-v230-rails-12h-aborted.md). Findings 267 and 268.

## Scale rails plus a thin sender, 23 Dec 2026 (run with Grok Build)

Ninety minutes of the Finding 265 rail set (`48 / 800 / 800 / 800 / 36 / 24` at `200 sompi/g`) plus a thin ordinary sender (`500` lanes, fee rate `82`). Mined non-coinbase `5,029,320` (`931.36 tx/s`); ours `824.08 tx/s` (`755.76` six rails + `68.32` sender). Estimated mass `3.497M g/s` (`69.94%`). A `2,000 tx/s` cheap sender does not fit beside that rail mass. Not a new ceiling. Findings 256–265 stay as published. [Result](2026-12-23-v230-flood-hold.md). Finding 266.

## Six-rail scale hold, 23 Dec 2026 (run with Grok Build)

Ninety minutes of the same six rails as the 22 Dec hour, at a higher lane count, `200 sompi/g`, and no payments on top. Mined non-coinbase `4,354,688` (`806.30 tx/s`); ours `790.66 tx/s`. Estimated mass `3.462M g/s` (`69.24%`). Agenc, mint, and bulk stopped as their slots ran out. Swap and tictactoe were still mining at minute 90. Not a new ceiling. Findings 256–264 stay as published. [Result](2026-12-23-v230-scale-hold.md). Finding 265.

## Fee rounds on the six rails, 23 Dec 2026 (run with Grok Build)

Five short rounds of the same six rails as the 22 Dec hour, at `200 sompi/g`. On top, `108,023` payments at five fee rates. The five rail clocks mined `794,002` non-coinbase. That sum is not a rate, and it is not a new ceiling. The window closed at `06:00` UTC. The payer returned at `06:22` UTC. Findings 256–263 stay as published. [Result](2026-12-23-v230-fee-rounds.md). Finding 264.

## Quiet / one-fee hour, 22 Dec 2026 (run with Grok Build)

Six rails at `200 sompi/g` for `3,600.63 s`. Mined non-coinbase `2,816,840` (`782.32 tx/s`); ours `766.29 tx/s`, all six-rail. Estimated mass `2.980M g/s` (`59.60%`). Agenc submitted `0`: the buyer output was `10 tKAS` and the lane stops under `15 tKAS` before the first covenant transaction. Fifteen ordinary payments, five in each part. Not a new ceiling. Findings 256–262 stay as published. [Result](2026-12-22-v230-quiet-load-hour.md). Finding 263.

## Plan for 23 Dec 2026, 03:00–06:00 UTC (not a result)

The same six rails as the 22 Dec hour (bulk, argent, ksd_swap, tictactoe, ksd_mint, agenc) at one fee (`200` sompi/g). On top of those rails, about `100,000` payments at five fee rates (`100`, `200`, `500`, `1,000`, `2,000` sompi/g), in short rounds with a quiet break between them. The five ordinary payments stay on the 22 Dec test. No new ceiling. Findings 256–262 stay as published. [Plan](../docs/2026-12-23-fee-competition.md).

## Plan for 22 Dec 2026, 21:00–22:40 UTC (not a result)

A quiet / one-fee load / quiet window. Six rails at `200 sompi/g` for one hour. We send about five ordinary payments in each part. The clock times are the start and the stop. No new ceiling. Findings 256–262 stay as published. [Plan](../docs/2026-12-22-quiet-load-quiet.md).

## Phase 7 scale, 22 Dec 2026 (run with Grok Build)

Grok Build is distinct from Grok Bot. Same Windows 11 Pro desk host and the same local TN10 node. Published Phase 6 benchmarks, and the single-lane Phase 7 record below, are unchanged.

| Date | What | Findings | Page |
|---|---|---|---|
| 2026-12-22 | Phase 7 scale: one settle wave at `S = 1, 2, 4, 8, 16`, four open-lineage rounds, two hash fan-in rounds (`N = 4, 8, 16, 18`), on the saturated minutes of a 20-minute mixed rail. `373/373` covenant txs mined. Rail `1,423,795` non-coinbase (`1,185.94 tx/s`). Phase 6 ceilings left as published | 262 | [2026-12-22-v230-phase7-scale.md](2026-12-22-v230-phase7-scale.md) |

## 0. `kaspad v2.3.0` Phase 7, 22 Dec 2026 (run with Grok Build)

Grok Build is distinct from Grok Bot. Same Windows 11 Pro desk host and the same local TN10 node. Published Phase 6 benchmarks are unchanged.

| Date | What | Findings | Page |
|---|---|---|---|
| 2026-12-22 | Phase 7: single-lane open lineage (Flat → Imbalance, Vault V1–V3) and Stwo-style hash fan-in (`N = 4, 8, 16, 18`) during a live mixed rail. `92/92` covenant txs mined. 15-minute rail `1,056,157` non-coinbase (`1,172.89 tx/s`). Phase 6 ceilings left as published | 260–261 | [2026-12-22-v230-phase7-under-load.md](2026-12-22-v230-phase7-under-load.md) |

## 1. `kaspad v2.3.0` desk runs, 20–21 Dec 2026 (run with Grok Bot)

**Start here:** [full synthesis, 14 Sep – 21 Dec 2026](2026-12-21-tn-master-full-synthesis.md) (Finding 255, not a new run).

These were run with Grok Bot, which operates differently from Grok Build. Windows 11 Pro desk host (`i7-13700K`), our own local TN10 `kaspad v2.3.0` node. Times are Brussels local time.

| Date | What | Findings | Page |
|---|---|---|---|
| 2026-12-21 to 2026-12-22 | Phase 6: Covenants & bulk data at scale — 6A isolated ceilings, 6B 10-min & fee wars (`99.96%` flip), 6B-scale 3×20-min repeatability (`2.07M` mined), and **6C 3-hour sustained hold** of all 6 rails + `805.65 tx/s` P2PK (**`13.20M` mined = `1,222.23 tx/s`**, `4.11–4.22M g/s` = `82.2–84.3%`, `0` rejects, `0` crashes) | 256–259 | [2026-12-21-v230-phase6-covenants-at-scale.md](2026-12-21-v230-phase6-covenants-at-scale.md) |
| 2026-12-20 (evening) to 2026-12-21 | BIOS `1846` / microcode `0x0133` stability checks, then mixed-workload Phases 1, 2, 3A, 3A-r2, 3A-r3, 3B, 3C, 4, 5 and 5B | 243–254 | [2026-12-21-v230-phases-1-to-5b.md](2026-12-21-v230-phases-1-to-5b.md) |
| 2026-12-20 | `v2.3.0` protocol limits, congestion and covenant runs, crash isolation and forensic symbolization | 216–242 | [2026-12-20-v230-runs.md](2026-12-20-v230-runs.md) |

Full detail: [consolidated field report, Sections 1–21](../docs/2026-12-20-tn10-v230-field-report.md) and [FINDINGS.md](../FINDINGS.md). Mined counts on these days are from our own desk node. Not Pulse's count.

## 2. Earlier TN10 runs, 18 Sep – 3 Dec 2026

- [storm-headlines-2026-09-18-to-11-15.md](storm-headlines-2026-09-18-to-11-15.md): best number per run with its counter and repo (moved from the landing page).
- [../history/MASTER.md](../history/MASTER.md): every run, oldest first.
- [../history/storms/](../history/storms/README.md): one page per run, with previous/next links.
- [../history/TIMELINE.md](../history/TIMELINE.md): one line per day, each linked to its run page, repo or record.
- [../RECAP.md](../RECAP.md): every index row, in index order.
- [../repos/INDEX.md](../repos/INDEX.md): every run repo.

Counters differ between periods; read [../METRICS.md](../METRICS.md) before comparing numbers.
