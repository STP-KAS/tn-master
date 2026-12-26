# TN14 Track A Stage 3 — PQ, finite-field, and QuHash UTXO churn, 26 Dec 2026 (run with Grok Bot)

- Run with Grok Bot.
- Desk PC and Mini PC: Windows 11 Pro. Orchestration and this log: Linux.
- Network: public Kaspa Testnet-14, node version `v2.3.0-tn14.1`. No mainnet node was used.
- Times are Brussels local time, to the second.
- Evidence A means mined accepted non-coinbase transactions counted from our own desk node with `getVirtualChainFromBlock` over the run window. Local submit acceptance is not used as the success measure.
- Valid, consensus-safe transactions only. This is a feature-verification and endurance log across post-quantum opcodes, finite-field opcodes, and QuHash UTXO-set churn, not a new throughput ceiling.

## What we tested

Stage 3 exercised four simultaneous rails on public TN14 using a portable WebAssembly signer (`slh-dsa 0.2.0` for SPHINCS+ and WOTS+C with a persisted one-time key counter) running under Node.js on our Windows 11 Pro desk PC, with our Mini PC running strictly as a read-only observer node:

- **`OpSphincs` (SPHINCS+, SLH-DSA tag `0x00`):** chained 40 tKAS P2SH locks spent into fresh rotating SPHINCS+ keys.
- **`OpWotsC` (WOTS+C):** chained 40 tKAS P2SH locks spent with strictly unique, persisted one-time key indices (zero key reuse).
- **Finite-field and `OpMerkleFold`:** chained 40 tKAS P2SH locks cycling eight known-good vectors covering `OpFieldDefine`, `OpFieldAdd`, `OpFieldSub`, `OpFieldMul`, `OpMerkleFold`, and `OpBlake2s`.
- **QuHash UTXO-set churn:** parallel 20-output fan-out (2 tKAS per output) and full multi-input fan-in consolidation lanes designed to continuously insert and delete UTXO entries in the node's QuHash commitment state.

RAM (`>= 2,048 MB` free) and disk (`>= 10 GB` free) guards remained active throughout both runs.

## Live adjustments during bring-up

During initial live bring-up on public TN14 we caught and fixed three runner issues before starting the verified smoke and endurance windows:

1. **Multi-UTXO lane funding:** master coinbase UTXOs average about 44 tKAS, so funding 52 tKAS churn lanes required gathering multiple mature inputs rather than one.
2. **Live standardness fees for PQ spends:** the node rejected our initial low-fee PQ test spends with exact standardness thresholds — `1,619,200` sompi for `OpSphincs` (normalized transient mass `16,192`) and `433,800` sompi for `OpWotsC` (compute mass `4,338`). We set priority fees to `2,200,000` sompi (`0.022 tKAS`) for `OpSphincs`, `600,000` sompi (`0.006 tKAS`) for `OpWotsC`, and `50,000` sompi for finite-field spends.
3. **Full multi-input fan-in sweep:** passing an empty output list to the SDK swept only one input per transaction; passing an explicit sweep output (`total - 0.2 tKAS`) forced every fan-in to spend all 20+ lane UTXOs in a single consolidation transaction.

## Live smoke test (45 s, 8 parallel lanes)

Runner active from `2026-12-26 12:11:30` to `12:12:15` across 2 `OpSphincs`, 2 `OpWotsC`, 2 finite-field, and 2 QuHash churn lanes. Evidence A window: `2026-12-26 12:11:24` to `12:12:25` (`61.3 s`, including funding and 10 s drain). Mempool drained to `0`.

| Measure | Value |
|---|---|
| Chain blocks | 415 |
| Blue blocks | 677 |
| Red blocks | 0 |
| Mined accepted non-coinbase txs | 394 |
| Sustained mined tx/s | 6.43 |
| Peak txs in one block | 9 |
| Total UTXOs spent / created | 1,024 / 1,093 |
| QuHash churn UTXOs spent / created | 688 / 690 |

| Rail | Submitted | Mined accepted (Evidence A) | Client rejects |
|---|---|---|---|
| `OpSphincs` (`sphincs_lock_spend`) | 61 | 61 | 0 |
| `OpWotsC` (`wotsc_lock_spend`) | 60 | 60 | 0 |
| Finite-field + `OpMerkleFold` (`finite_field`) | 59 | 59 | 0 |
| QuHash UTXO churn (`quhash_utxo_churn`) | 60 (30 fan-outs, 30 fan-ins) | 60 | 4 (transient polling/mass retries) |
| Other network / lane-funding txs | — | 154 | — |

## Scaled 10-minute endurance run (600 s, 42 parallel lanes)

Once the smoke test confirmed 100% on-chain mining across all four rails, we scaled to 42 parallel lanes: 6 `OpSphincs`, 10 `OpWotsC`, 10 finite-field + `OpMerkleFold`, and 16 QuHash UTXO-churn lanes (`150 ms` lane pacing, 40 tKAS PQ/field locks, 52 tKAS churn lanes).

- Runner active: `2026-12-26 12:12:54` to `12:22:56` (`602 s`), exited cleanly.
- Mempool drain check: `0` at `12:23:36`.
- Evidence A block window: `2026-12-26 12:12:48` to `12:23:37` (`648.5 s`).

| Measure | Value |
|---|---|
| Chain blocks | 3,855 |
| Blue blocks | 6,648 |
| Red blocks | 0 |
| Mined accepted non-coinbase txs | 7,376 |
| Sustained mined tx/s (full window) | 11.37 |
| Peak txs in one block | 39 |
| Total UTXOs spent / created | 30,523 / 31,303 (61,826 transitions) |
| QuHash churn UTXOs spent / created | 25,312 / 25,448 (50,760 transitions) |
| Guard trips (RAM / disk) | 0 |

| Rail | Lanes | Submitted | Mined accepted (Evidence A) | Client rejects |
|---|---|---|---|---|
| `OpSphincs` (`sphincs_lock_spend`) | 6 | 834 | 834 | 0 |
| `OpWotsC` (`wotsc_lock_spend`) | 10 | 1,390 | 1,390 | 0 |
| Finite-field + `OpMerkleFold` (`finite_field`) | 10 | 1,390 | 1,390 | 0 |
| QuHash UTXO churn (`quhash_utxo_churn`) | 16 | 2,208 (1,107 fan-outs, 1,101 fan-ins) | 2,208 | 82 (transient polling/mass retries) |
| Other network / lane-funding txs | — | — | 1,554 | — |

All `5,822` submitted Stage 3 rail transactions (`100.0%`) were confirmed on-chain in our desk node's accepted virtual chain, with zero red blocks. The persisted WOTS+C one-time key counter advanced cleanly to index `1,547` with no key reuse.

### Per-minute mined distribution (Brussels local time)

Every Stage 3 rail stayed continuously active in every minute from `12:12` through `12:22` with zero stalls:

| Minute | `OpSphincs` | `OpWotsC` | Finite-field | QuHash churn | Other / funding |
|---|---:|---:|---:|---:|---:|
| 12:12 | 6 | 10 | 10 | 15 | 70 |
| 12:13 | 83 | 140 | 140 | 220 | 139 |
| 12:14 | 83 | 140 | 131 | 221 | 144 |
| 12:15 | 80 | 130 | 139 | 209 | 136 |
| 12:16 | 84 | 140 | 140 | 222 | 137 |
| 12:17 | 84 | 140 | 140 | 224 | 144 |
| 12:18 | 84 | 140 | 140 | 223 | 140 |
| 12:19 | 84 | 140 | 140 | 222 | 140 |
| 12:20 | 82 | 140 | 132 | 219 | 138 |
| 12:21 | 85 | 140 | 148 | 226 | 134 |
| 12:22 | 79 | 130 | 130 | 207 | 142 |
| 12:23 (drain) | 0 | 0 | 0 | 0 | 90 |

## Host health (pre-run, mid-run, post-run)

Both Windows 11 Pro hosts remained synced on a single `kaspad` process each throughout the campaign; the Mini PC stayed strictly observer-only.

| Snapshot (Brussels) | Host | Free RAM | CPU | Disk free | `kaspad` RAM | Notes |
|---|---|---:|---:|---:|---:|---|
| 12:07:11 (pre-run) | Desk PC | 13,680 MB | 31% | 233.85 GB | 5,365 MB | 1 `kaspad`, mempool 0 |
| 12:07:17 (pre-run) | Mini PC | 1,992 MB | 71% | 146.35 GB | 5,434 MB | 1 `kaspad`, observer-only |
| 12:17:51 (mid-run) | Desk PC | 12,692 MB | 49% | 233.71 GB | 5,890 MB | Runner 330 MB, mempool 23 |
| 12:17:57 (mid-run) | Mini PC | 1,927 MB | 22% | 146.23 GB | 5,464 MB | Observer-only |
| 12:24:05 (post-run) | Desk PC | 13,041 MB | 41% | 233.60 GB | 5,989 MB | 1 `kaspad`, runners exited, mempool 0 |
| 12:24:11 (post-run) | Mini PC | 1,790 MB | 31% | 146.11 GB | 5,454 MB | 1 `kaspad`, observer-only |

## Caveats and observations

- **Throughput vs. script weight:** this run was intentionally gated by chained per-lane UTXO confirmation (`150 ms` polling) and heavy PQ signature/mass weight (`OpSphincs` ~8 KB signatures, `OpWotsC` ~1.7 KB signatures, and 20-I/O QuHash churn), so `11.37 tx/s` reflects sustained heavy-opcode and UTXO-churn cadence rather than a tx/s ceiling.
- **Transient churn retries:** the 82 client-side retries on `quhash_utxo_churn` (out of 2,208 confirmed churn txs) were harmless polling races against UTXOs already spent in the mempool plus SDK mass-calculation retries; zero `OpSphincs`, `OpWotsC`, or finite-field transactions were rejected.
- **Node memory growth:** Desk `kaspad` working set rose modestly by `624 MB` (`5,365 MB` -> `5,989 MB`) over `61,826` UTXO transitions, while Mini `kaspad` stayed nearly flat (`5,434 MB` -> `5,454 MB`).
