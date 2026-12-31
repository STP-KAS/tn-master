> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Mini witness-scan window, Applied DAG Knight, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. No new mine. Re-read of the Mini run 2 through 9 loopback logs, counted at 2026-12-31 03:25:10 +01:00. Not two machines. Not a rate. The solo joiner and the public node stayed up. At 03:26:21 the joiner's block count was 270, virtual DAA 270, `isSynced` false, and the peer list had no address. Free physical memory was 1171 MB.

Public copy: [Mini scan window](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-scan-window.md).

Same pin `9e266408ab010890f31fb47a17571628010686e4`. A complete stanza is an `m =` line followed by consecutive tie-break lines with a scanned line, a winner line, and one score per logged side. A second pass returned the same complete totals.

On the lower-work merges the scan stops at `ell + 2`. Run 2, `m = 11`, 12 stanzas, scanned 7 of F 14. Run 5, `m = 19`, 15 stanzas, scanned 11 of F 22. Run 6, `m = 29`, 12 stanzas, scanned 16 of F 32. Both scores equal the horizon on every one of those stanzas, and the horizon equals F, so both sides kept the initial score. The scan did not visit the rest of F.

On the max-work merges every complete stanza scanned the whole reference, and exactly one score is 1. Run 9, `m = 33`, 12 stanzas, scanned 34 of 34. Run 8, `m = 34`, 12 stanzas, scanned 34 of 34. Run 7, `m = 36`, 9 complete stanzas, scanned 37 of 37, plus 9 `m = 36` lines that are not complete stanzas. Run 4, `m = 39`, 12 stanzas, scanned 41 of 41. Run 3, `m = 94`, 12 stanzas, scanned 91 of 91. On this pin a score of 1 is position `horizon - 2`. `(ell + 2)^2` did not cut F on these lines.

Run 5 also has 6 complete `m = 16` stanzas. Three scanned 22 of F 22 with scores 1 and 22. Three scanned 10 of F 19 with scores 19 and 19. `ell + 2` is 10. Those six are not the stored merge search.

Three witness scores below 0, all the run 4 `m = 1` lines already logged. No other negative score in these logs. The stored parents are unchanged. Largest side 31 stored a lower-work parent. Largest side 33 stored the max-work parent. A side of length 32 remains unmeasured.

On these eight searches F is one more than the longest isolated side already logged: 14, 22, 32, 34, 34, 37, 41, and 91 against 13, 21, 31, 33, 33, 36, 40, and 90. That includes the three lower-work runs, where that longest side is outside the tie-break.

An independent read finished at 03:31:12 and agreed with the stanza totals, the scan lengths, the run 6 second split, the three negative scores, and those two pin formulas.
