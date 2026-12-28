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
