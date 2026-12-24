> [tn-master](../README.md) · [history-of-runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-10 only; tKAS has no value.

# Follow-up validation run: patched `kaspad v2.3.0` mempool, mixed workload (24 Dec 2026, run with Grok Bot)

**Status: in progress, no results yet.** Started 24 Dec 2026, evening, Brussels time. Rough timeframe: within a few hours. This page is the live log and will be updated as the build, the sweep and the validation run go on, so anyone interested can follow along.

Background: the [root-cause investigation](2026-12-24-v230-mempool-byte-cap-investigation.md) and the [draft for upstream](../docs/2026-12-24-v230-mempool-byte-cap-upstream-draft.md). A [standalone repro script](../docs/2026-12-24-v230-mempool-byte-cap-repro.sh) is available now; it needs only `git` and Rust `1.95+`, no node and no TN10 setup.

## Plan

- Host: our Windows 11 Pro desk host. Kaspa Testnet-10 only, never mainnet.
- Keep the stock `kaspad v2.3.0` binary and its datadir untouched. Build a separate patched binary that carries only the 3-file mempool patch from the upstream draft (`validate_and_insert_transaction.rs`, `remove_transaction.rs`, `model/tx.rs`).
- Sweep the leftover wallets from the aborted 18:27 run (Finding 270) first, so the validation run starts from a clean state.
- Then run a controlled mixed-workload validation run with the patched binary, and count mined transactions directly from our own node's blocks (Evidence A) rather than from mempool acceptance.

## Log

| Time (Brussels) | Step |
|---|---|
| 2026-12-24 20:30 | Page created. No build, sweep or run result yet. |

## Results

No results yet.
