> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa testnets only. tKAS has no value.

# Epsilon foundations on TN14, 28 December 2026

Read-only. No transaction was submitted. Not a rate. Not a coverage measurement. Not a public service.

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
