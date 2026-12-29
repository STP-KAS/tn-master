> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa testnets only. tKAS has no value.

# Epsilon foundations on TN14, 28 December 2026

Not a rate. Not a coverage measurement. Not a public service. The 28 Dec probe and the 29 Dec morning ladder submitted nothing. The afternoon rounds on this page did submit, on the same public node.

The study lives in [STP-KAS/kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note). This page is the run log. No issue, pull request, or comment was opened on [michaelsutton/kaspa-epsilon](https://github.com/michaelsutton/kaspa-epsilon).

## What

[Kaspa Epsilon](https://github.com/michaelsutton/kaspa-epsilon) at [`bc4a42f4`](https://github.com/michaelsutton/kaspa-epsilon/commit/bc4a42f4c3091331998ebb2157960beb1495dbad) is a Rust research prototype. It checks a proposed redeem script against the lock on a live P2SH output. Consensus is unchanged.

The TN14 observer in that commit is built against rusty-kaspa [`e14645cb`](https://github.com/kaspanet/rusty-kaspa/commit/e14645cb9ff99d0d01ad10f3ac5833a7791ee2ff) (`v2.3.0-tn14.1`, #1217).

## Why

The chain keeps the lock. The script bytes are a separate copy. After pruning, a new node can still sync the UTXO commitment and still lack the script. Epsilon is a prototype for keeping and checking those bytes while the output is unspent. This pass only lays the observer on one synced node.

## How

`csi-tn14` was built from `bc4a42f4` with Rust `1.97.1` and `libprotoc 3.21.10`. It then ran against the operator's already-running public TN14 node. The probe reported `testnet-14`, `kaspad 2.3.0-tn14.1`, synced. The node was not restarted.

At 17:47 Europe/Brussels:

- `control` exited 0. It printed: synthetic P2SH control, real TN14 header, no containing hash, one direct lookup, resumed, 35-byte successor verified. The upstream README says this fixture does not demonstrate an accepted P2SH spend.
- `follow 1` exited 0. One page: 0 removed, 16 added, 31 transactions, 25 inputs, 0 ordinary, 0 skipped, 0 P2SH, 0 openings, 0 requests. Follow mode leaves the ordinary counter at zero. This page had no P2SH input to open.

The resume cursor is a block hash and is not copied here.

**A** for the two command results and the named commits. **B** for the upstream sentences about the fixture and the follow-mode counter. **C** for nothing on this page.

Not measured: how many live covenants can be recovered, a cache budget, or a node that joined after the pruning point.

## 29 December 2026, read-only page ladder

Same public TN14 node, still `kaspad 2.3.0-tn14.1`, still synced. It was not restarted. No transaction was submitted. This is not a closed chain and not an advisory. Each command starts at the sink of that second, so the windows overlap as the tip moves. Sums below are the tool's own page lines added up. Resume cursors are block hashes and are not copied.

Desk clock, to the second. The study copy is [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-pages.md).

| Start | Command | Exit | Wall ms | Pages | Removed | Added | Tx | Inputs | Ordinary | P2SH | Openings |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 13:09:26 | `control` | 0 | 930 |  |  |  |  |  |  |  |  |
| 13:09:26 | `follow 1` | 0 | 3,031 | 1 | 0 | 19 | 37 | 18 | 0 | 0 | 0 |
| 13:09:30 | `follow 4` | 0 | 12,082 | 4 | 0 | 66 | 138 | 82 | 0 | 0 | 0 |
| 13:09:42 | `audit 1` | 0 | 3,054 | 1 | 0 | 14 | 35 | 26 | 26 | 0 | 0 |
| 13:09:45 | `follow 8` | 0 | 24,166 | 8 | 5 | 133 | 274 | 244 | 0 | 0 | 0 |
| 13:10:09 | `audit 2` | 0 | 6,100 | 2 | 0 | 32 | 68 | 74 | 74 | 0 | 0 |
| 13:10:15 | `follow 16` | 0 | 48,301 | 16 | 5 | 281 | 564 | 499 | 0 | 0 | 0 |
| 13:11:03 | `follow 32` | 0 | 96,559 | 32 | 4 | 532 | 1,103 | 1,111 | 0 | 0 | 0 |

`control` printed the same fixture line as on 28 Dec: synthetic P2SH control, real TN14 header, no containing hash, one direct lookup, resumed, 35-byte successor verified.

`audit 1` also printed `paired=4`, `paired_inputs=3`, `missing_containing=4`. `audit 2` printed page 0 `paired=5`, `paired_inputs=3`, `missing_containing=5`, and page 1 `paired=4`, `paired_inputs=3`, `missing_containing=4`. On both audits the ordinary count equalled the input count, skipped was 0, and the process exited 0. The upstream note treats a missing containing hash as optional diagnostic metadata.

Every follow page in this ladder printed `p2sh=0` and `openings=0`. Follow mode leaves `ordinary` at 0. These windows had no P2SH input to open. That is the count of these pages. It is not a count of the live UTXO set.

The node was still the same process, still synced, when `follow 32` returned at 13:12:40. Free space on the desk volume stayed near 70 GB.

**A** for the command lines, the exits, the wall times, and the sums. **B** for the upstream sentence about the containing hash. **C** for nothing in this section.

Same afternoon, offline, the library tests at `bc4a42f4` were run on this desk. They do not talk to a node. The library harness has 0 tests. The integration files passed 4, 1, 2, 7, 3, 5, and 5 tests, 27 in all, 0 failed. A shape ladder of the cache accounting is in the study repo under `datasets/2026-12-29-library-shapes.md`. The 65,536-row large shape was stopped before it printed a line, so it is not a result.

## 29 December 2026, live rounds

Same public node, still `kaspad 2.3.0-tn14.1`, still synced, still the process that had been up since the morning of 28 Dec. It was not restarted. This is not a closed chain and not an advisory. Nothing was opened on the upstream repository.

An isolated worker, not the mining address, was funded twice with 500 tKAS from an idle output. It then broadcast the three cases, repeated, and two shared-lock fans. Desk clock, Europe/Brussels.

| Round | Clock | What was accepted |
| --- | --- | --- |
| little | 13:25:59–13:26:02 | 1 lock set, 2 spends, 0 rejects |
| small | 13:28:44–13:28:49 | 8 lock sets, 16 spends, 0 rejects |
| medium | 13:30:53–13:30:57 | 32 lock sets, 64 spends, 0 rejects |
| heavy | 13:33:43–13:33:52 | 128 lock sets, 256 spends, 0 rejects. Mempool reading 114 during the locks, 0 at 13:33:51 |
| fan 64 | 13:34:55–13:35:01 | 64 outputs of one script, 1 spend, 63 left, 0 rejects |
| fan 256 | 13:35:39–13:35:52 | 256 outputs of one script, 1 spend, 255 left, 0 rejects |

Stock `follow` on the mixed rounds, started before each round's locks, matched those spends on page 0 and was 0 P2SH after that. Little `follow 8` page 0: P2SH 2, openings 3, wall 25,175 ms. Small `follow 4`: 16 and 24, wall 12,246 ms. Medium: 64 and 96, wall 12,146 ms. Heavy: 256 and 384, wall 12,265 ms. Two spends produce three openings for one set, because the successor spend records the `OpBlake2b` preimage as well as the parent redeem.

The fan `follow 4` pages also contained other P2SH inputs (14 openings across the 64-output window, 16 across the 256-output window). The stock counter does not separate them. A projection of this lock only, through the library live index, stored one script and marked every remaining sibling known: 63 rows at 78 charged bytes, then 255 rows at 78 charged bytes. Mismatch 0.

On a 1 MiB index the mixed rounds stored every sibling and every successor, and left every untouched output unknown. A late joiner, copied at the post-lock sink with openings cleared, matched the continuous index on every round. A 1,024-byte index stored 12 scripts in the small, medium, and heavy rounds (the small round kept 4 siblings; the medium and heavy rounds kept 12 successors and no siblings) and returned Full for the rest. The rows stayed. The scripts did not. Replay failures were 0. No stored script disagreed with its live lock.

`csi-tn14` accepts a start hash on `follow` and `audit`. It does not accept a cache budget. The budgets above are the library index, not a flag on the binary.

Free space was 56.57 GB at 13:24:09 and 56.35 GB at 13:35:52. Working set at the end of the fans was 3,529 MB. Not a rate. The closed post-pruning profile was not started.

The study copy, with the per-index table, is [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-live-rounds.md).

**A** for the clocks, the accept counts, the `follow` lines, and the index rows. **B** for the 64-byte record charge. **C** for nothing in this section.

## 29 December 2026, twofold

Same public node, still `kaspad 2.3.0-tn14.1`, still synced, still not restarted. Desk clock, Europe/Brussels. One further 700 tKAS top-up, fee rate 100, from the same idle source, not the mining address, landed before the 256-set round.

| Round | Clock | What was accepted |
| --- | --- | --- |
| x2 | 15:23:36–15:23:39 | 2 lock sets, 4 spends, 0 rejects |
| x16 | 15:24:04–15:24:07 | 16 lock sets, 32 spends, 0 rejects |
| x64 | 15:24:07–15:24:14 | 64 lock sets, 128 spends, 0 rejects |
| x256 | 15:24:14–15:24:35 | 256 lock sets, 512 spends, 0 rejects. Mempool reading 72 during the locks, 0 at the end |
| fan 128 | 15:24:35–15:24:44 | 128 outputs of one script, 1 spend, 127 left, 0 rejects |
| fan 512 | 15:24:44–15:25:14 | 512 outputs of one script, 1 spend, 511 left, 0 rejects |

Taken one round at a time, a 1 MiB index knew every sibling and every successor and left every untouched output unknown. A 1,024-byte index stored 12 scripts from x16 upward and knew none of the one-row siblings. A ranked admission, which replaces a stored script only when the new one covers strictly more live rows, matched that result. A leftover sibling and a successor each cover one row, so the rule does not choose between them. The fan script, 78 charged bytes, covered 127 rows and then 511 on both budgets.

Walking the 256-set round and the 512-output fan into one index is the case the rule is for. Stock 1,024-byte admission knew 0 of 767 shared rows and 12 successors. Ranked admission knew the 511 fan rows, kept 11 successors, and charged 980 bytes instead of 984. Mismatch 0. Replay failures 0. The late joiner matched. The 256 one-row siblings stayed unknown.

`follow 4` from each round's start returned a first page of about 1,100 added blocks and mixed other P2SH inputs into the counter. Those pages are not this worker's spend arithmetic. Wall time was 12.7 s to 14.0 s, exit 0.

Free space was 49.31 GB at 15:24:04 and 49.29 GB at 15:25:14. Not a rate. The closed profile was not started. The ranked method is a local library change. It is not on the public `csi-tn14` binary, and it was not sent upstream.

The study copy is [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-twofold.md).

**A** for the clocks, the accept counts, and the index rows. **B** for the 64-byte record charge. **C** for nothing in this section.

## 29 December 2026, stock audit

Same public node, still `kaspad 2.3.0-tn14.1`, still synced, still not restarted. Read-only. Desk clock, Europe/Brussels. Stock `audit 1` from each twofold round's pre-lock sink. The ranked path was not used. No transaction was submitted. A larger fan was not broadcast. The worker could not pay one without another top-up, and none was sent.

| Start | Anchor | Exit | Wall ms | Removed | Added | Tx | Inputs | Ordinary | P2SH | Openings |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15:51:41 | x2 | 0 | 5,250 | 0 | 1,290 | 3,923 | 3,344 | 2,551 | 793 | 1,131 |
| 15:51:46 | x16 | 0 | 5,267 | 0 | 1,282 | 3,907 | 3,419 | 2,631 | 788 | 1,124 |
| 15:51:51 | x64 | 0 | 5,235 | 2 | 1,288 | 3,874 | 3,378 | 2,621 | 757 | 1,077 |
| 15:51:56 | x256 | 0 | 5,186 | 0 | 1,283 | 3,671 | 3,163 | 2,535 | 628 | 884 |
| 15:52:02 | fan 128 | 0 | 4,913 | 0 | 1,295 | 2,911 | 2,351 | 2,232 | 119 | 119 |
| 15:52:07 | fan 512 | 0 | 4,828 | 1 | 1,299 | 2,890 | 2,298 | 2,181 | 117 | 117 |

Every page printed `skipped=0` and `requests=0`. Ordinary plus P2SH equalled inputs. Paired lookups were 8, 4, 5, 5, 7, and 4, and the missing-containing count matched the paired count on each page. The pages overlap at about 1,290 added blocks and are not one total. P2SH inputs fell by 5, 31, 129, 509, and 2 as the anchor moved forward. Openings fell by 7, 47, 193, 765, and 2. The stock counter does not say which inputs are whose. The last page still has 117 P2SH inputs after a fan that spent one output.

Free space was 37.49 GB at 15:51:41 and 37.49 GB at 15:52:11. Not a rate. A mempool reading after the pass was 0. The closed profile was not started.

The study copy is [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-stock-audit.md).

**A** for the clocks and the page lines. **B** for the missing-containing reading carried forward from the morning ladder. **C** for nothing in this section.

## 29 December 2026, selected-path headers

Same public node, still `kaspad 2.3.0-tn14.1`, still synced, still the process that had been up since the morning of 28 Dec. It was not restarted. Read-only. Desk clock, Europe/Brussels, 16:10:11–16:10:22. No transaction was submitted. This pass is not a `follow`, not an `audit`, and not the morning ladder. It does not reopen the six twofold windows. The ranked path was not used. A larger fan was not broadcast, and the worker was not topped up.

`tools/chain_sample.py` asks for selected-path hashes with accepted transaction ids left off. The desk curl does not support the prior-knowledge HTTP/2 flag that script passes, so the same protowire request was sent with the grpc library already on the desk. `libprotoc` was 3.21.10. Hashes are not copied. The byte counts below are protobuf payload lengths, not curl frames.

The first info call took 16 ms. Each later RPC call was under 1 ms. Mempool was 0 before the samples and 0 after. Tips were 3 before and 3 after. Block count and header count were both 1,401,980 before and both 1,402,076 after. Virtual DAA score was 3,583,774 before and 3,583,870 after. Those two counters are not the selected-path rows below.

The cursor started at the sink. Sample 0 ran at once. Samples 1 and 2 each waited 5 seconds. Accepted transaction ids were not requested and were not present. Nothing was removed. The cursor did not reset.

| Sample | Added | Removed | Payload bytes |
| --- | ---: | ---: | ---: |
| 0 | 0 | 0 | 3 |
| 1 | 26 | 0 | 1,720 |
| 2 | 31 | 0 | 2,050 |

Sample 0 is an empty step from the sink. The next two rows are only the selected-path hashes added since the previous cursor. They are not acceptance pages, not P2SH counts, and not this worker's remaining outputs. The fan 512 projection remains 511 siblings left.

Free space was 38.49 GB at 16:10:11 and 38.48 GB at 16:10:22. Not a rate. The node stayed synced. This pass did not start a closed node.

The study copy is [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-selected-path.md).

**A** for the clocks and the counts. **C** for nothing in this section.

## 29 December 2026, retention

Same public node, still `kaspad 2.3.0-tn14.1`, still synced, still the process that had been up since the morning of 28 Dec. It was not restarted. Read-only. Desk clock, Europe/Brussels, 16:31:01. No transaction was submitted. This pass is not a `follow`, not an `audit`, not the morning ladder, and not the 16:10 selected-path header sample. It does not reopen the six twofold windows. It does not call `getVirtualChainFromBlock`. The ranked path was not used. A larger fan was not broadcast, and the worker was not topped up.

One info call during the short wait read mempool 1. The next two, 0.3 seconds apart, read 0, and the call after the block reads also read 0. The node was synced on every info call. Tips were 2. Virtual parents were 1. The dag call took 2.454 ms. Block count and header count were both 1,414,080. Virtual DAA score was 3,595,874. Past median time was 1,798,558,105,816. Those two counts are the node's estimate from the retention root, not a census of stored bodies.

The pruning-point header call took 9.468 ms and returned 62,957 bytes. Transactions were not requested, and the response had no transaction group. That header was not marked header-only. Its timestamp was 1,798,416,817,694, its DAA score was 2,181,794, and its blue score was 2,160,002. The sink header call took 0.723 ms and returned 3,599 bytes, also with no transaction group and not marked header-only. The sink timestamp was 1,798,558,260,964, its DAA score was 3,595,873, and its blue score was 3,572,225. Hashes are not copied. The byte counts are protobuf message lengths.

| Gap | Value |
| --- | ---: |
| Virtual DAA minus pruning-point DAA | 1,414,080 |
| Sink DAA minus pruning-point DAA | 1,414,079 |
| Sink blue score minus pruning-point blue score | 1,412,223 |
| Past median time minus pruning-point timestamp | 141,288,122 ms |
| Sink timestamp minus pruning-point timestamp | 141,443,270 ms |

The sink timestamp is 141,443.270 seconds after the pruning-point timestamp. The past-median gap is 141,288.122 seconds. The header-only flag on these two blocks does not say whether older blocks still have bodies.

In the pinned rusty-kaspa tree `e14645cb`, the pruning duration constant is 108,000 seconds. At 10 per second that constant is 1,080,000 DAA scores. Multiplying the measured DAA gap by the 100 ms target interval gives 141,408 seconds. The sink timestamp gap is 35.270 seconds longer than that product. Not a rate. The constant is not this measurement.

The node's block-count estimate is virtual DAA minus the retention-root DAA. It matched 1,414,080, so those two DAA scores were equal on this call. The estimate does not include non-DAA blocks, and it does not include headers kept only in the pruning proof. Equal header and block counts are not a count of header-only blocks.

A metrics call took 3.102 ms and matched the dag counters, including mempool 0. The node-reported resident set was 3,109,490,688 bytes. The process working set was 2,968.1 MB. Free space was 38.47 GB. Not a rate. The fan 512 projection remains 511 siblings left. This pass did not start a closed node.

The study copy is [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-retention.md).

**A** for the clocks and the counts. **B** for the 108,000-second constant, the 100 ms target, and the meaning of the block-count estimate. **C** for nothing in this section.

## 29 December 2026, pruning-point child

Same public node, still `kaspad 2.3.0-tn14.1`, still synced, still the process that had been up since the morning of 28 Dec. It was not restarted. Read-only. Desk clock, Europe/Brussels, just before 17:11:44. No transaction was submitted. This pass is not a `follow`, not an `audit`, not the morning ladder, not the six twofold windows, not the 16:10 selected-path header sample, and not the 16:31 retention reading. It does not call `getVirtualChainFromBlock`. The sink was not read. The ranked path was not used. A larger fan was not broadcast, and the worker was not topped up.

The node was synced on every call. Mempool was 0, then 0 again 0.4 seconds later, then 0 after the block reads. Tips were 4. Virtual parents were 3. The server call took 4.434 ms. The two info calls took 1.095 ms and 0.550 ms. The dag call took 1.365 ms. Block count and header count were both 1,436,986. Virtual DAA score was 3,618,780. Past median time was 1,798,560,535,683. Those two counts are the node's estimate from the retention root, not a census of stored bodies.

The pruning-point call took 3.587 ms. Transactions were not requested. The response had an empty transaction group, the header was not marked header-only, and the verbose data listed 861 transaction ids. Its DAA score was 2,181,794, its blue score was 2,160,002, and its timestamp was 1,798,416,817,694. Those three anchor figures match the 16:31 reading. It had one direct child. Hashes are not copied.

That child was the whole direct-child set. The call took 3.618 ms. Transactions were not requested. The response had an empty transaction group, the header was not marked header-only, and the verbose data listed 854 transaction ids. It was a chain block, header version 3. Relative to the pruning point: DAA plus 1, blue score plus 1, timestamp plus 130 ms. It had 44 parents across levels, 2 children, 1 merge-set blue, and 0 merge-set reds. Those children were not fetched.

An empty transaction group on these two calls is the request. It is not evidence that the body is missing. The header-only flag is the node's own mark, and both marks were false. This one child does not say whether later blocks in the retained window still have bodies.

Virtual DAA is 22,906 above the 16:31 virtual DAA. The block-count estimate is higher by the same 22,906 and still equals virtual DAA minus that same pruning-point DAA. The past-median timestamp is 2,429,867 ms later than the 16:31 reading. Not a rate.

The info call after the block reads took 0.247 ms. Free space was 39.37 GB. The process working set was 3,302.8 MB. Not a rate. The fan 512 projection remains 511 siblings left. This pass did not start a closed node.

The study copy is [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-child-body.md).

**A** for the clocks and the counts. **C** for nothing in this section.

## 29 December 2026, pruning-point parent

Same public node, still `kaspad 2.3.0-tn14.1`, still synced, still the process that had been up since the morning of 28 Dec. It was not restarted. Read-only. Desk clock, Europe/Brussels, the block reads finished just before 17:33:03. No transaction was submitted. This pass is not a `follow`, not an `audit`, not the morning ladder, not the six twofold windows, not the 16:10 selected-path header sample, not the 16:31 retention reading, and not the 17:11 pruning-point child. It does not call `getVirtualChainFromBlock`. The sink was not read. The child was not read. The ranked path was not used. A larger fan was not broadcast, and the worker was not topped up.

The node was synced on every call. Mempool was 0 before the block reads and 0 after. Tips were 2. Virtual parents were 2. The server call took 2.413 ms. The info call took 1.551 ms. The dag call took 1.778 ms. Block count and header count were both 1,449,830. Virtual DAA score was 3,631,624. Past median time was 1,798,561,800,522. Those two counts are the node's estimate from the retention root, not a census of stored bodies.

Transactions were requested for both blocks. Hashes are not copied. The byte counts are protobuf message lengths.

The pruning-point call took 24.572 ms and returned 504,847 bytes. The response did not carry the header-only mark. It contained 861 transaction messages, 860 inputs, and 864 outputs, and the verbose data listed 861 transaction ids. It was a chain block, header version 3. Its DAA score was 2,181,794, its blue score was 2,160,002, and its timestamp was 1,798,416,817,694. Those three anchor figures match the 16:31 reading and the 17:11 reading. It had 41 parent levels, 78 parent hashes, one direct child, 4 merge-set blues, and 0 merge-set reds. That child was not fetched.

The other block is the verbose-data selected parent. The call took 2.560 ms and returned 3,600 bytes. The header-only mark was set. The response contained 0 transaction messages, and the verbose data listed 0 transaction ids. It was a chain block, header version 3. Relative to the pruning point: DAA minus 4, blue score minus 4, timestamp minus 586 ms. It had 41 parent levels, 41 parent hashes, 3 children, 1 merge-set blue, and 0 merge-set reds. Those children were not fetched.

On the 17:11 calls an empty transaction group was the request. It was not evidence that the body was missing. This call asked for the bodies. The pruning point returned one transaction message for each verbose id. The selected parent is marked header-only and returned none. This one parent does not say whether every other block below the pruning point is marked the same way.

Virtual DAA is 12,844 above the 17:11 virtual DAA. The block-count estimate is higher by the same 12,844 and still equals virtual DAA minus that same pruning-point DAA. Not a rate.

The info call after the block reads took 1.823 ms. Free space at 17:33:03 was 39.07 GB. The process working set was 3,643.1 MB. Not a rate. The fan 512 projection remains 511 siblings left. This pass did not start a closed node.

The study copy is [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-parent-body.md).

**A** for the clocks and the counts. **C** for nothing in this section.

## 29 December 2026, selected-parent side bodies

Same public node, still `kaspad 2.3.0-tn14.1`, still synced, still the process that had been up since the morning of 28 Dec. It was not restarted. Read-only. Desk clock, Europe/Brussels, the block reads finished at 17:51:39. No transaction was submitted. This pass is not a `follow`, not an `audit`, not the morning ladder, not the six twofold windows, not the 16:10 selected-path header sample, not the 16:31 retention reading, not the 17:11 pruning-point child, and not the 17:33 pruning-point parent body. It does not call `getVirtualChainFromBlock`. The sink was not read. The pruning point's direct child was not read. The ranked path was not used. A larger fan was not broadcast, and the worker was not topped up.

The node was synced on every call. Mempool was 0 before the block reads and 0 after. Tips were 3. Virtual parents were 2. The server call took 1.693 ms. The info call took 0.461 ms. The dag call took 0.335 ms. Block count and header count were both 1,461,491. Virtual DAA score was 3,643,285. Past median time was 1,798,562,951,886. Those two counts are the node's estimate from the retention root, not a census of stored bodies.

The pruning point and its selected parent were locators. Transactions were not requested for either of them. The pruning-point locator took 3.025 ms. The selected-parent locator took 0.553 ms. The pruning-point DAA is still 2,181,794, its blue score is still 2,160,002, and its timestamp is still 1,798,416,817,694. The selected parent is still marked header-only, still 4 DAA scores and 4 blue scores below, and its timestamp is still 586 ms earlier. It still has 3 children. One of those is the pruning point and was not fetched. The byte counts below are JSON message lengths, not protobuf lengths.

The other two children were requested with transactions. Hashes are not copied. Neither is the pruning point's direct child.

The first is not a chain block. It has the same DAA score, the same blue score, and the same timestamp as the pruning point. The call took 13.294 ms and returned 879,659 bytes. The header-only mark was absent. It contained 861 transaction messages, 860 inputs, and 864 outputs, and the verbose data listed 861 transaction ids. Those three counts match the pruning-point body logged at 17:33. This pass did not request that body again and did not compare the ids. Header version 3. It had 41 parent levels, 78 parent hashes, 2 children, 4 merge-set blues, and 0 merge-set reds.

The second is not a chain block. The call took 2.323 ms and returned 6,431 bytes. The header-only mark was absent. It contained 1 transaction message, 0 inputs, and 2 outputs, and the verbose data listed 1 transaction id. Relative to the pruning point: DAA minus 2, blue score minus 2, timestamp minus 512 ms. Header version 3. It had 41 parent levels, 57 parent hashes, 2 children, 2 merge-set blues, and 0 merge-set reds.

The header-only selected parent is one block. It does not describe these two children. The block 2 DAA scores below the pruning point still returned a transaction message. These two children do not say whether every other block below the pruning point is marked header-only.

Virtual DAA is 11,661 above the 17:33 virtual DAA. The block-count estimate is higher by the same 11,661 and still equals virtual DAA minus that same pruning-point DAA. Not a rate.

The info call after the block reads took 0.293 ms. Free space at 17:51:39 was 38.87 GB. The process working set was 3,850.4 MB. Not a rate. The fan 512 projection remains 511 siblings left. This pass did not start a closed node.

The study copy is [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-side-bodies.md).

**A** for the clocks and the counts. **C** for nothing in this section.

## 29 December 2026, pruning-point child transactions

Same public node, still `kaspad 2.3.0-tn14.1`, still synced, still the process that had been up since the morning of 28 Dec. It was not restarted. Read-only. Desk clock, Europe/Brussels, the block reads finished at 18:09:53. No transaction was submitted. This pass is not a `follow`, not an `audit`, not the morning ladder, not the six twofold windows, not the 16:10 selected-path header sample, not the 16:31 retention reading, not the 17:11 pruning-point child flags, not the 17:33 pruning-point parent body, and not the 17:51 selected-parent side bodies. It does not call `getVirtualChainFromBlock`. The sink was not read. The selected parent was not read. The two side children were not read. The ranked path was not used. A larger fan was not broadcast, and the worker was not topped up.

The node was synced on every call. Mempool was 0 before the block reads and 0 after. Tips were 2. Virtual parents were 1. The server call took 4.616 ms. The info call took 1.494 ms. The dag call took 1.270 ms. Block count and header count were both 1,472,210. Virtual DAA score was 3,654,004. Past median time was 1,798,564,053,571. Those two counts are the node's estimate from the retention root, not a census of stored bodies.

The pruning point was a locator. Transactions were not requested for it. The call took 4.072 ms. The response had an empty transaction group because of that request. The header-only mark was absent. Its DAA score was 2,181,794, its blue score was 2,160,002, and its timestamp was 1,798,416,817,694. Those three anchor figures match the 16:31 reading. It still had one direct child. Hashes are not copied. The byte count below is a JSON message length, not a protobuf length.

That child was the whole direct-child set. Transactions were requested. The call took 21.333 ms and returned 853,276 bytes. The header-only mark was absent. It contained 854 transaction messages, 853 inputs, and 854 outputs, and the verbose data listed 854 transaction ids. The 17:11 flags call listed 854 ids and did not request the messages. This call returned one message for each of those ids. It was a chain block, header version 3. Relative to the pruning point: DAA plus 1, blue score plus 1, timestamp plus 130 ms. It had 41 parent levels, 44 parent hashes, 2 children, 1 merge-set blue, and 0 merge-set reds. The 17:11 flags call reported 44 parents across levels and did not split levels from hashes. Those two children were not fetched.

An empty transaction group on the locator is the request. It is not evidence that the pruning-point body is missing. This one child does not say whether every later block in the retained window still has a body.

Virtual DAA is 10,719 above the 17:51 virtual DAA. The block-count estimate is higher by the same 10,719 and still equals virtual DAA minus that same pruning-point DAA. Not a rate.

The info call after the block reads took 0.444 ms. Free space at 18:09:54 was 38.13 GB. The process working set was 4,066.7 MB. Not a rate. The fan 512 projection remains 511 siblings left. This pass did not start a closed node.

The study copy is [kaspa-epsilon-note](https://github.com/STP-KAS/kaspa-epsilon-note/blob/main/runs/2026-12-29-tn14-child-transactions.md).

**A** for the clocks and the counts. **C** for nothing in this section.
