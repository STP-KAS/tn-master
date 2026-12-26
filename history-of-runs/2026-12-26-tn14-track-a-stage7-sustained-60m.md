# Kaspa Testnet-14 Track A Stage 7 — 60-Minute Sustained Heavy-Congestion & Fee-Competition Run

- **Date:** 2026-12-26 (Brussels local time)
- **Run tool:** Grok Bot
- **Operating system & setup:** Two Windows 11 Pro nodes on public Kaspa Testnet-14 (`kaspad v2.3.0-tn14.1`, single node per machine): a primary desk node and a secondary mini PC node (`--ram-scale=0.6`), running simultaneous competing workloads across 26 rails.
- **Duration:** 60 minutes (`15:20:49`–`16:21:23`, `3,634.39 s` full window including funding/drain; `60` load-aligned core minutes `15:21`–`16:20`).

## Summary

We ran a 60-minute sustained heavy-congestion and fee-competition run on public Testnet-14, scaling our desk regular/fee-competition workers from `160` to `200` (10 shards × 20 workers), scaling our mini PC competing sender from `32` to `40` workers (`delayMs=0`), deepening `OpBlake2s` locks to `400–500 tKAS` and covenant banks for a full hour, and running our hardened Stage 3 post-quantum/UTXO-churn runner with persistent WOTS+C key-counter protection.

Both `kaspad` nodes completed the full 60-minute run with **0 crashes**, **0 reorgs**, and **0 disk-guard trips**, clearing **1,141,865** mined accepted non-coinbase transactions (**314.18 tx/s** full window, **314.76 tx/s** core 60 minutes, peak minute **895.95 tx/s**, peak **307 txs/block**) and draining cleanly to `mempool = 0` in **6.03 s**.

## Verified Evidence A Results

All throughput, block, and reconciliation figures below were measured directly from our own desk `kaspad` node via `getVirtualChainFromBlock` using our Round-4-audited 2-pass streaming scanner (strict `(startSink, endSink]` boundary with post-end acceptance resolution, fail-loud reorg and `getBlock` guards, and selected-parent-only coinbase accounting).

| Metric | Verified Value |
| --- | --- |
| Full window (Brussels time) | `2026-12-26 15:20:49` → `16:21:23` (`3,634.39 s`) |
| DAA range | `964,599` → `999,660` |
| Mined accepted non-coinbase txs | **`1,141,865`** |
| Full-window throughput | **`314.18 tx/s`** |
| Core 60-minute throughput (`15:21`–`16:20`) | **`314.76 tx/s`** (`1,133,149` txs across `60` minutes) |
| Peak minute throughput | **`895.95 tx/s`** (`53,757` txs in `15:23`) |
| Peak transactions in a single block | **`307`** |
| Non-coinbase UTXO transitions | **`2,494,403`** (`1,241,609` inputs spent + `1,252,794` outputs created) |
| Chain blocks / selected-parent coinbases | `14,559` / `14,559` (exact 1:1; `35,053` coinbase outputs) |
| Unique blocks scanned (blue / red) | `35,060` (`35,040` blue / `20` red) |
| Reorgs (`removedChainBlockHashes`) | `0` |
| Post-run mempool drain time | `6.03 s` (final `mempool = 0`) |
| Combined 64 KB payload volume (`51,920` txs) | **`3.403 GB`** (`3,245.00 MiB`) |
| All payload rails combined (64 KB + 32 KB) | **`5.013 GB`** (`4,780.88 MiB` / `4.669 GiB`) |
| WOTS+C persisted key counter | `11501` → `13559` (`+2,058` keys, zero reuse, `0` leftover pending files) |

## Per-Rail Direct Txid Reconciliation & Post-Cutoff Tail Check

Across the **22 rails** whose txid bundles were written cleanly at exit, **`1,121,535 / 1,121,535` (`100.00%`)** were mined inside the `(startSink, endSink]` window, with **`0`** mined in the `65.13 s` post-cutoff tail (`387` tail chain blocks scanned; `1` `endSink` body txid excluded from tail) and **`0`** evicted or unmined.

| Rail | Node | Submitted Unique Txids | Mined Accepted (Window) | Delta | Confirmed % | Rejects |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `argent` | Desk | 146,061 | 146,061 | 0 | 100.00% | 0 |
| `ksd_swap` | Desk | 62,643 | 62,643 | 0 | 100.00% | 0 |
| `tictactoe` | Desk | 67,612 | 67,612 | 0 | 100.00% | 0 |
| `ksd_mint` | Desk | 11,488 | 11,488 | 0 | 100.00% | 0 |
| `agenc` | Desk | 11,646 | 11,646 | 0 | 100.00% | 0 |
| `bulk_32kb` | Desk | 30,048 | 30,048 | 0 | 100.00% | 0 |
| `p2pk` (1x) | Desk | 71,349 | 71,349 | 0 | 100.00% | 0 |
| `p2sh` | Desk | 15,987 | 15,987 | 0 | 100.00% | 0 |
| `churn` | Desk | 2,661 | 2,661 | 0 | 100.00% | 0 |
| `priority_5x` | Desk | 27,476 | 27,476 | 0 | 100.00% | 0 |
| `priority_25x` | Desk | 172,649 | 172,649 | 0 | 100.00% | 1,380 |
| `priority_100x` | Desk | 117,260 | 117,260 | 0 | 100.00% | 0 |
| `payload_64k` | Desk | 27,823 | 27,823 | 0 | 100.00% | 0 |
| `pq_blake2s_p2sh` | Desk | 116,849 | 116,849 | 0 | 100.00% | 0 |
| `pq_blake2s_payload32k` | Desk | 4,502 | 4,502 | 0 | 100.00% | 0 |
| `pq_blake2s_prio25x` | Desk | 74,253 | 74,253 | 0 | 100.00% | 0 |
| `pq_payload_64k` | Desk | 24,097 | 24,097 | 0 | 100.00% | 0 |
| `mini_p2pk` (1x) | Mini | 8,390 | 8,390 | 0 | 100.00% | 0 |
| `mini_priority_5x` | Mini | 11,930 | 11,930 | 0 | 100.00% | 0 |
| `mini_priority_25x` | Mini | 57,050 | 57,050 | 0 | 100.00% | 250 |
| `mini_priority_100x` | Mini | 45,163 | 45,163 | 0 | 100.00% | 55 |
| `mini_payload_32k` | Mini | 14,598 | 14,598 | 0 | 100.00% | 0 |
| **Directly reconciled subtotal (22 rails)** | **Both** | **1,121,535** | **1,121,535** | **0** | **100.00%** | **1,685** |

### Note on the 4 Stage 3 Rails (Runner Exit Serialization Bug)
All **52 Stage 3 lanes** (`sphincs_lock_spend`, `wotsc_lock_spend`, `finite_field`, and `quhash_utxo_churn`) funded cleanly (`15:20:51`–`15:20:56`) and ran live for the full 60 minutes:
- The persisted WOTS+C key counter advanced cleanly from `11501` to `13559` (`+2,058` keys, last updated `16:21:04`) with `0` leftover pending WOTS files.
- The remaining `20,330` mined accepted non-coinbase transactions inside the `(startSink, endSink]` window (`1,141,865 - 1,121,535`) consist of these 4 Stage 3 rails plus ambient Testnet-14 traffic.
- However, the Stage 3 summary/txid JSON file was not written at process exit because `cfg.wotsFinalityDaaDepth` (a `BigInt`) was not converted to a string before `JSON.stringify` at exit. Because of that bug, we do not claim per-rail txid reconciliation for those 4 rails in Stage 7; we immediately patched the serialization bug in our master Stage 3 runner for Stage 8.

## Congestion, Fee Ordering & Eviction Methodology

- **Desk node peak congestion:** `maxMempool = 4,680`, `maxPrioFR = 37,577.6 sompi/mass`, `maxNormFR = 2,381.5 sompi/mass`, `minPeers = 17`.
- **Mini PC node peak congestion:** `maxMempool = 4,591`, `maxPrioFR = 19,354.5 sompi/mass`, `minPeers = 5`.
- **Deepening `OpBlake2s` locks worked:** raising `OpBlake2s` locks to `400–500 tKAS` eliminated late insufficient-funds / KIP-9 storage-mass rejects completely — **`0` rejects across all `219,701` `OpBlake2s` and `pq_payload_64k` transactions** (down from `193` in Stage 6 and `1,306` in Stage 5).
- **Monotonic fee-tier ordering over P2P (Mini PC):** confirmation throughput per worker scaled cleanly with fee tier:
  - `mini_p2pk (1x)`: **`699.2`** txs/worker (`8,390 / 12`)
  - `mini_priority_5x`: **`1,325.6`** txs/worker (`11,930 / 9`)
  - `mini_priority_25x`: **`6,338.9`** txs/worker (`57,050 / 9`)
  - `mini_priority_100x`: **`9,032.6`** txs/worker (`45,163 / 5`, **`12.9x`** the `1x` rate)
- **Important eviction methodology note:** In `kaspad`, local RPC submissions (`submitTransaction`) are marked `High` priority and are not evicted locally to make room for higher-fee newcomers, whereas cross-node P2P-relayed transactions (Mini → Desk and Desk → Mini) enter as `Low` priority and are evictable under mempool cap pressure. In Stage 7, even cross-node P2P-relayed `1x` transactions experienced `0` evictions because 10 BPS blocks cleared the queue before the mempool cap forced eviction.

## Node Health & Resource Telemetry

In-run peak working set (WS) is reported strictly separately from post-run WS.

| Node | Crashes | In-Run Peak `kaspad` WS | Post-Run `kaspad` WS | In-Run Min Free RAM | Post-Run Free RAM | Post-Run Free SSD | Post-Run Mempool / Peers |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Desk PC | 0 | `10,243 MB` | `10,308.3 MB` (`16:24:55`) | `5,603 MB` | `7,541.7 MB` | `214.17 GB` | `0` / `18` |
| Mini PC | 0 | `5,334 MB` | `5,170.4 MB` (`16:24:51`) | `864 MB` | `1,278.1 MB` | `129.65 GB` | `0` / `5` |

## Round 5 Cross-Audit Erratum (2026-12-26, Grok Build ↔ Grok Bot)

An independent adversarial cross-audit (local Grok Build on Desk PC counter-audited by Grok Bot) verified all Stage 7 headline numbers (`1,141,865` mined accepted non-coinbase txs, `314.18 tx/s` full / `314.76 tx/s` core 60m, `895.95 tx/s` peak minute, `307` peak txs/block, `2,494,403` UTXO transitions, `14,559` chain blocks and selected-parent coinbases, `35,060` unique = `35,040` blue + `20` red, `0` reorgs, `3.403 GB` / `3,245.00 MiB` 64 KB payloads, `1,121,535 / 1,121,535` across 22 reconciled rails with `0` duplicate txids across Desk and Mini bundles, and `20,330` Stage 3 + ambient residual) and caught four minor precision/wording items noted here:

1. **Drain time (`6.03 s`):** The orchestrator ran a mandatory `2.00 s` sleep after observing `mempoolSize === 0` before recording `drainSec`. Actual zero-mempool observation occurred at `~4.03 s` (inside `(2.0, 4.03] s` under `2 s` polling).
2. **All-payload MiB total (`4,780.88 MiB`):** Counting all `4,502` unique `pq_blake2s_payload32k` txids included `10` initial lock transactions alongside `4,492` payload-bearing spends (`+0.3125 MiB`). Excluding those `10` lock transactions gives **`4,780.56 MiB`** (`5,012,783,104` bytes), which still rounds to **`5.013 GB`** and **`4.669 GiB`**.
3. **Eviction and block-rate wording:** Across the 22 reconciled rails, `0` recorded txids were left unmined (node eviction counters were not polled directly). Measured DAG block rate over the `3,634.39 s` window was `~9.65 unique blocks/s` (`35,060` unique blocks; `~4.01 chain blocks/s`), while `10 BPS` is the Testnet-14 protocol target.
4. **RPC `Priority::High` eviction boundary:** In `kaspad`, `Priority::High` (RPC) transactions are never selected as direct eviction candidates, though a `Priority::High` redeemer of an evicted `Priority::Low` parent is still removed via descendant cascade (known upstream PR `#1221` scope).

*(Operational fix applied before Stage 8: patched the on-disk Stage 3 runner launched by the orchestrator to serialize `wotsFinalityDaaDepth` and all `BigInt` fields safely on exit, and updated the scanner's diagnostic reject-reason loop from `8` to all `10` shards.)*
