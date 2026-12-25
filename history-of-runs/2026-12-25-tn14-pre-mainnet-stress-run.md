# TN14 pre-mainnet multi-rail stress run, 25 December 2026 (run with Grok Bot)

> [tn-master](../README.md) · [history of runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Testnet only; tKAS has no value.

This page records our first phased, Evidence A-verified multi-rail stress and congestion run on the open public Kaspa Testnet-14 (TN14) on 25 December 2026. It was run with **Grok Bot**, not Grok Build. All times are local Brussels time (`YYYY-MM-DD HH:MM:SS`). No key, seed, transaction id, address, host, username, IP address, or port is written here.

## Scope and method

- **Legitimate mixed-rail traffic only:** We pushed valid standard transactions across four rails — base-fee P2PK, large payloads (32 KB and 64 KB), priority-fee competition (2x to 10x+ priority fees), and UTXO fanout/churn — simultaneously through our desk TN14 node and our outbound-only mini TN14 node. No malformed, crash, or DoS payloads were sent.
- **Evidence A counting:** We do not claim throughput from local `submitTransaction` acceptance or external explorers. For every phase we recorded exact `start` and `end` virtual-chain sink hashes on our desk `kaspad` node, walked `getVirtualChainFromBlock` (`includeAcceptedTransactionIds: true`) over the exact window, fetched every blue merge-set block with its transactions, deduplicated virtual-chain-accepted non-coinbase transactions, and summed actual mined payload bytes. Client-side submission counts are shown separately for comparison.

## Setup

| Item | Detail |
|---|---|
| Node software | `kaspanet/rusty-kaspa` `v2.3.0-tn14.1` on `testnet-14` |
| Client SDK | `kaspa-wasm32-sdk` `v2.3.0-tn14.1` on Node.js `v24.19.0` |
| Desk PC | Windows 11 Pro (31.69 GB RAM). Public TN14 `kaspad` with UTXO index enabled, local CPU `kaspa-miner`, 24 ephemeral multi-rail workers. Connected to 2 public TN14 peers throughout. |
| Mini PC | Windows 11 Pro (11.89 GB RAM). Outbound-only TN14 `kaspad` with UTXO index enabled and `--ram-scale=0.6`, local CPU `kaspa-miner`, 6 ephemeral companion workers. Connected to 2 public TN14 peers throughout. |
| Grok Bot's computer | Linux x86_64 (15 GiB RAM). Orchestration, verification, and git publishing. |
| Worker funding | 30 ephemeral worker keys (24 desk, 6 mini) funded from mature desk coinbase UTXOs with 15–20 independent UTXOs per worker so each worker could pipeline transactions cleanly. |

## Phase summary (Evidence A mined on desk `kaspad`)

| Phase | Window (Brussels) | Full capture (s) | Blue blocks | Red blocks | Actual BPS | Mined non-coinbase txs | Mined tx/s (full window) | Mined payload (MB) | Max payload (B) | Client rejects |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Phase 1 — Baseline & propagation | `16:23:41` – `16:25:53` | 132.45 | 1,422 | 0 (0.00%) | 10.74 | 2,149 | 16.22 | 12.703 | 32,768 | 0 |
| Phase 2 — Ramp & 64 KB bursts | `16:26:46` – `16:32:00` | 313.77 | 3,369 | 0 (0.00%) | 10.74 | 47,828 | 152.43 | 377.188 | 65,536 | 0 |
| Phase 3 — Sustained simultaneous congestion | `16:32:52` – `16:36:15` | 203.36 | 2,131 | 0 (0.00%) | 10.48 | 73,736 | 362.59 | 338.516 | 65,536 | 0 |
| **Campaign total (Phases 1–3)** | `16:23:41` – `16:36:15` | **649.58** | **6,922** | **0 (0.00%)** | **10.66** | **123,713** | — | **728.407** | **65,536** | **0** |

## Phase details

### Phase 1 — Baseline and cross-network propagation (`16:23:41` – `16:25:53`)

- **Goal:** Verify clean UTXO propagation between our outbound-only mini node and our public desk node through public TN14 peers, and validate our Evidence A virtual-chain counter.
- **Workload:** 60 s active send across 4 desk workers (1 per rail: P2PK, 32 KB payload, priority fee, churn) and 3 mini workers (1 per rail: P2PK, 32 KB payload, priority fee).
- **Client submissions:** Desk `999` submitted / `0` rejected (p50 submit latency `1–2 ms`, peak mempool `12`). Mini `792` submitted / `0` rejected (p50 `1–3 ms`, peak mempool `16`), including `264` x 32 KB payload transactions (`8.65 MB`).
- **Evidence A mined:** `2,149` accepted non-coinbase transactions across `1,422` blue blocks (`802` chain blocks, `0` red blocks, DAA `137,357` -> `138,777`), `12.703 MB` payload mined (`663` txs in the 4 KB–32 KB bucket, `1,486` zero-payload txs, max `20` txs/block). All mini-injected transactions propagated across public TN14 peers and were mined on our desk node.

### Phase 2 — Gradual ramp and 32 KB / 64 KB mixed-rail bursts (`16:26:46` – `16:32:00`)

- **Goal:** Ramp concurrency and introduce alternating 32 KB and 64 KB payload transactions alongside P2PK, priority-fee competition (`20,000` / `150,000` sompi), and fanout/churn.
- **Workload:** Desk ran 20 workers (`16:26:49` – `16:29:19`, 150 s, `25 ms` delay) followed by Mini running 6 workers (`16:29:24` – `16:31:54`, 150 s, `40 ms` delay).
- **Client submissions:** Desk `35,511` submitted / `0` rejected (P2PK `18,212`, Payload `4,660`, Priority `10,870`, Churn `1,769`; p50 `1–2 ms`, peak mempool `526`). Mini `11,539` submitted / `0` rejected (P2PK `4,527`, Payload `2,254`, Priority `4,758`; p50 `1–3 ms`, peak mempool `153`). Combined client submissions: `47,050` (plus `778` background TN14 transactions = `47,828` mined).
- **Evidence A mined:** `47,828` accepted non-coinbase transactions (`152.43 tx/s` over the full 313.77 s window, max `222` txs/block) across `3,369` blue blocks (`1,659` chain blocks, `0` red blocks, DAA `139,361` -> `142,728`). Total payload mined: `377.188 MB` (`3,659` txs > 32 KB up to `65,536 B`, `9,243` txs in 4 KB–32 KB, `34,926` zero-payload txs). Mempool drained cleanly to `0` at `16:32:00`.

### Phase 3 — Sustained simultaneous congestion under fee competition (`16:32:52` – `16:36:15`)

- **Goal:** Hold both nodes under continuous mempool congestion simultaneously while competing fee tiers (base fee vs `25,000` and `200,000` sompi priority fees) contend for block space alongside 32 KB / 64 KB payloads.
- **Workload:** Mini launched detached with all 6 workers (`16:32:56` – `16:35:56`, 180 s, `0 ms` delay) while Desk ran all 24 workers (`16:33:03` – `16:36:03`, 180 s, `0 ms` delay) — **173 s of simultaneous 30-worker overlap** across both independent TN14 nodes.
- **Client submissions:**
  - Desk (24 workers): `60,483` submitted / `0` rejected — P2PK `37,733` (p50 `1 ms`, p95 `8 ms`, max `33 ms`), Payload `3,695` (`181.14 MB`, p50 `2 ms`, p95 `7 ms`, max `23 ms`), Priority `17,365` (`71.05 MB`, p50 `1 ms`, p95 `6 ms`, max `25 ms`), Churn `1,690` (p50 `2 ms`, p95 `8 ms`, max `15 ms`). Desk mempool held **876–1,095** queued transactions across every 10 s sample during active load.
  - Mini (6 workers): `12,784` submitted / `0` rejected — P2PK `4,880` (p50 `1 ms`, p95 `5 ms`, max `31 ms`), Payload `1,563` (`76.94 MB`, p50 `3 ms`, p95 `6 ms`, max `22 ms`), Priority `6,341` (`25.83 MB`, p50 `1 ms`, p95 `4 ms`, max `18 ms`). Mini mempool held **623–1,215** queued transactions across active load.
  - Combined client submissions: `73,267` (plus `469` background TN14 transactions = `73,736` mined — 100% of our submitted transactions were mined and accepted).
- **Evidence A mined:** `73,736` accepted non-coinbase transactions across `2,131` blue blocks (`1,094` chain blocks, `0` red blocks, `10.48 BPS`, DAA `143,283` -> `145,412`). That equals **`362.59 mined tx/s`** across the full 203.36 s capture window (approximately `409.6 tx/s` over the 180 s active send window), with `1,933` blocks carrying user transactions (max `100` txs/block under heavy 64 KB payload packing). Total payload mined: `338.516 MB` (`2,618` txs > 32 KB up to `65,536 B`, `14,466` txs in 4 KB–32 KB, `56,652` zero-payload txs) — **`1.66 MB/s`** sustained on-chain payload rate.
- **Mempool drain:** Within `12 s` of stopping Desk senders (`16:36:03` -> `16:36:15`), Desk mempool drained cleanly from `883` to `0`.

### Phase 4 — Cooldown and node health (`16:36:53` – `16:37:00`)

| Machine | OS | `kaspad` RAM (pre -> post) | Free RAM (pre -> post) | Free disk (pre -> post) | Post-run node state |
|---|---|---:|---:|---:|---|
| Desk PC | Windows 11 Pro | 3,322.5 MB -> 4,279.0 MB | 14.39 GB -> 13.62 GB (of 31.69 GB) | 242.6 GB -> 241.47 GB | Synced, mempool `0`, 2 peers, DAA `145,841`, desk miner running |
| Mini PC | Windows 11 Pro | 2,716.3 MB -> 3,426.2 MB | 4.46 GB -> 3.77 GB (of 11.89 GB) | 155.2 GB -> 153.95 GB | Synced, mempool `0`, 2 peers, DAA `145,899`, mini miner running |
| Grok Bot's computer | Linux x86_64 | — | 13 GiB available (of 15 GiB) | 119 GB `/`, 51 GB workspace | Healthy |

## Observations and caveats

1. **Zero crashes, zero red blocks, zero peer drops:** Across `6,922` blue blocks, `123,713` mined non-coinbase transactions, and `728.407 MB` of on-chain payloads, both `v2.3.0-tn14.1` nodes stayed synced with `0` red blocks, `0` dropped peers, and clean mempool drain after sustained ~1,000-tx mempool pressure.
2. **KIP-9 storage mass on large-payload self-transfers:** During our pre-run dry check, building a 32 KB or 64 KB payload transaction that left a small dust change output failed client-side with `Storage mass exceeds maximum`. Switching 1-in-1-out self-transfers to a clean full-UTXO sweep (`outputs: []` to `changeAddress`) worked cleanly at `0.066 tKAS` (32 KB) and `0.132 tKAS` (64 KB) fee.
3. **WASM SDK version match matters on TN14:** An initial dry start on the mini PC using an older TN10 `kaspa-wasm32-sdk` binary hit a client-side WASM `RuntimeError: unreachable` panic. Replacing it with `kaspa-wasm32-sdk` `v2.3.0-tn14.1` eliminated the crash (`0` errors across Phases 1–3).
4. **Early-testnet peer topology limit:** Both nodes had 2 public TN14 peers throughout this run. Cross-network propagation from our outbound-only mini node to our public desk node worked cleanly under congestion, but wider P2P fanout should be re-tested as more public TN14 peers join.
5. **Churn rail fanout share:** Only `33` churn transactions in Phase 3 (`29` in Phase 2) met our `>= 1.5 tKAS` 1-in-7-out fanout threshold while the remainder ran as single-output self-transfers; a dedicated high-fanout / consolidation UTXO-churn run is worth doing next.
