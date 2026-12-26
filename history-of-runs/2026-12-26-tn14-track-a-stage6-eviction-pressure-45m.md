# Kaspa Testnet-14 Track A Stage 6 — 45-Minute Heavy-Congestion & Fee-Competition All-Rail Run (2026-12-26)

This report documents our 45-minute (`2,700 s`) combined-compute public Testnet-14 (`v2.3.0-tn14.1`) run, executed with **Grok Bot** across two Windows 11 Pro nodes (a desk PC node and a mini PC node running simultaneously over P2P). Building directly on Stage 5, our goal was to test two script-side fixes (deeper `OpBlake2s` lock funding and smoothed `quhash_utxo_churn` UTXO pacing) while pushing mempool congestion well past Stage 5's `2,548` peak to observe real fee-tier differentiation and eviction behavior.

## Setup Summary

- **Network:** Public Kaspa Testnet-14 (`v2.3.0-tn14.1`) only.
- **Nodes & OS:** Two independent Windows 11 Pro hosts, each running a single `kaspad` process with CPU mining active:
  - **Primary desk node (Windows 11 Pro, 32 GB RAM):** 21 active rails simultaneously — 52 Stage 3 PQ/finite-field/QuHash churn lanes (`8` `OpSphincs`, `12` `OpWotsC`, `12` `finite_field`, `20` dynamic-fee `quhash_utxo_churn`), 6 SilverScript covenant & 32 KB bulk rails, 48 `OpBlake2s` / 64 KB payload workers with deeper `250–350 tKAS` locks, and 160 regular/fee-competition workers across 8 shards (`80` `1x` `p2pk`, `16` `5x`, `16` `25x`, `20` `100x`, `16` `64 KB` payload, `6` `churn`, `6` `p2sh`).
  - **Secondary mini node (Windows 11 Pro, 12 GB RAM):** 32 competing workers across 5 rails (`10` `1x` `mini_p2pk`, `7` `5x`, `7` `25x`, `4` `100x`, `4` `32 KB` payload) propagating competing transactions over P2P for `2,680 s`.
- **Verification method:** Direct block-level Evidence A count from our primary node's own blocks using a 2-pass streaming scanner with Round 3 audit hardening: strict `(startSink, endSink]` block window with the immediate post-cutoff chain block's acceptances included for `endSink`'s own transactions, fail-loud checks on chain reorgs (`removedChainBlockHashes`) and `getBlock` errors, selected-parent-only coinbase counting, and a 65-second post-cutoff tail/eviction check across all 26 rails.

## Headline Evidence A Results

| Metric | Result |
| --- | --- |
| Run Window (Brussels) | `2026-12-26 13:55:50` – `2026-12-26 14:41:23` (`2,733.18 s`) |
| Core Load Window | `13:56:07` – `14:41:07` (`45 min`) |
| DAA Score Range | `912,891` – `939,458` |
| Mempool Drain Time | `8.02 s` (`finalMempool = 0`) |
| Chain Blocks / Unique Blocks Scanned | `11,620` / `26,569` |
| Blue Blocks / Red Blocks | `26,568` / `0` |
| Chain Reorgs (`removedChainBlockHashes`) | `0` |
| **Mined Accepted Non-Coinbase Txs** | **`822,822`** |
| **Full-Window Throughput** | **`301.05 tx/s`** |
| **Core 45-Minute Throughput** | **`291.94 tx/s`** (`788,236` txs / `45 min`) |
| **Peak Minute Throughput** | **`725.48 tx/s`** (`43,529` txs at `13:58`) |
| Peak Accepted Txs in a Single Block | `283` |
| Directly Txid-Matched Txs (All 26 Rails) | `817,696 / 817,696` (`100.00%`, `delta = 0`) |
| Ambient Accepted Non-Coinbase Txs | `5,126` |
| Non-Coinbase UTXO Transitions | `1,848,020` (`919,867` inputs spent + `928,153` outputs created) |
| Selected-Parent Coinbase Txs / Outputs (separate) | `11,620` / `26,569` |
| Combined 64 KB Payload Volume Mined | 2.639 GB (2517.13 MiB) (`40,274` txs) |
| All Payload Rails Combined (64 KB + 32 KB) | 3.850 GB (3671.41 MiB) |
| Persisted WOTS+C Key Counter | `6293` → `11501` (`+5,208` keys, monotonic, zero reuse) |
| Node Crashes / Restarts | `0` on primary desk node, `0` on secondary mini node |

## Congestion, Fee Competition, and Telemetry

- **Peak congestion:** Primary desk node mempool peaked at `4,185` (1.64x Stage 5's `2,548`), with priority feerate peaking at `10,873.9 sompi/mass` (normal feerate `1,275.3 sompi/mass`). Secondary mini node mempool peaked at `4,071`, with priority feerate peaking at `1,979.4 sompi/mass` (normal `225.9 sompi/mass`).
- **Node resource stability:** Both `kaspad` processes stayed up for the full 45-minute burst with `0` crashes and steady peer counts (`16` peers on primary desk node, `5` peers on secondary mini node):
  - Primary desk node: min free RAM `6,556 MB` (of `32,452 MB`), **in-run peak `kaspad` WS `9,288 MB`** (post-run WS `9,301 MB`), post-run free disk `222.61 GB`.
  - Secondary mini node: min free RAM `1,290 MB` (of `12,171 MB`), **in-run peak `kaspad` WS `4,971 MB`** (post-run WS `4,975 MB`), post-run free disk `136.11 GB`.
- **Fee-tier turnaround without eviction:** Across all `817,696` directly tracked transactions (including `54,311` minimum-fee `1x` transactions across both nodes), `0` were evicted — our 65-second post-cutoff tail check (`415` chain blocks through `14:42:28`) confirmed `delta = 0`, `minedInTail = 0`, `evictedOrUnmined = 0`. Instead, the mempool cleanly differentiated confirmation turnaround per worker by fee tier:
  - Secondary mini node (P2P propagation): `mini_p2pk` (`1x`) `525.7 txs/worker` → `mini_priority_5x` `1,091.9` (`2.1x`) → `mini_priority_25x` `5,111.3` (`9.7x`) → `mini_priority_100x` `6,821.3` (`13.0x`).
  - Primary desk node (local submission): `p2pk` (`1x`) `613.2 txs/worker` → `priority_5x` `1,148.7` (`1.9x`) → `priority_25x` `6,922.6` (`11.3x`); `priority_100x` averaged `4,313.9 txs/worker` due to faster UTXO balance consumption under its dynamic fee cap during the `10,873.9 sompi/mass` spike.

## Per-Rail Reconciliation (All 26 Rails)

| Rail | Host | Category | Submitted Unique | Mined in Window | Mined in Tail | Evicted / Unmined | Confirm % | Client Rejects |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sphincs_lock_spend` | Primary Desk | Stage 3 PQ (`OpSphincs`) | 3,453 | 3,453 | 0 | 0 | 100.00% | 0 |
| `wotsc_lock_spend` | Primary Desk | Stage 3 PQ (`OpWotsC`) | 5,181 | 5,181 | 0 | 0 | 100.00% | 0 |
| `finite_field` | Primary Desk | Stage 3 Finite-Field | 5,184 | 5,184 | 0 | 0 | 100.00% | 0 |
| `quhash_utxo_churn` | Primary Desk | Stage 3 QuHash UTXO Churn | 2,160 | 2,160 | 0 | 0 | 100.00% | 53 |
| `argent` | Primary Desk | SilverScript Covenant | 113,990 | 113,990 | 0 | 0 | 100.00% | 0 |
| `ksd_swap` | Primary Desk | SilverScript Covenant | 47,286 | 47,286 | 0 | 0 | 100.00% | 0 |
| `tictactoe` | Primary Desk | SilverScript Covenant | 51,120 | 51,120 | 0 | 0 | 100.00% | 0 |
| `ksd_mint` | Primary Desk | SilverScript Covenant | 8,384 | 8,384 | 0 | 0 | 100.00% | 0 |
| `agenc` | Primary Desk | SilverScript Covenant | 8,594 | 8,594 | 0 | 0 | 100.00% | 0 |
| `bulk_32kb` | Primary Desk | 32 KB Bulk Payload | 22,112 | 22,112 | 0 | 0 | 100.00% | 0 |
| `pq_blake2s_p2sh` | Primary Desk | `OpBlake2s` P2SH (250 tKAS lock) | 91,952 | 91,952 | 0 | 0 | 100.00% | 0 |
| `pq_blake2s_prio25x` | Primary Desk | `OpBlake2s` 25x Fee (250 tKAS lock) | 46,546 | 46,546 | 0 | 0 | 100.00% | 1,947 |
| `pq_blake2s_payload32k` | Primary Desk | `OpBlake2s` + 32 KB (350 tKAS lock) | 3,219 | 3,219 | 0 | 0 | 100.00% | 0 |
| `pq_payload_64k` | Primary Desk | 64 KB Payload (PQ runner) | 17,180 | 17,180 | 0 | 0 | 100.00% | 0 |
| `p2pk` | Primary Desk | Regular `1x` Flood (80 workers) | 49,054 | 49,054 | 0 | 0 | 100.00% | 0 |
| `p2sh` | Primary Desk | Regular P2SH (6 workers) | 13,636 | 13,636 | 0 | 0 | 100.00% | 0 |
| `churn` | Primary Desk | Regular UTXO Churn (6 workers) | 2,554 | 2,554 | 0 | 0 | 100.00% | 0 |
| `priority_5x` | Primary Desk | Fee Tier `5x` (16 workers) | 18,379 | 18,379 | 0 | 0 | 100.00% | 0 |
| `priority_25x` | Primary Desk | Fee Tier `25x` (16 workers) | 110,761 | 110,761 | 0 | 0 | 100.00% | 1,419 |
| `priority_100x` | Primary Desk | Fee Tier `100x` Dynamic (20 workers) | 86,277 | 86,277 | 0 | 0 | 100.00% | 0 |
| `payload_64k` | Primary Desk | 64 KB Payload (16 workers) | 23,094 | 23,094 | 0 | 0 | 100.00% | 0 |
| `mini_p2pk` | Secondary Mini | Competing `1x` Flood (10 workers) | 5,257 | 5,257 | 0 | 0 | 100.00% | 0 |
| `mini_priority_5x` | Secondary Mini | Competing `5x` (7 workers) | 7,643 | 7,643 | 0 | 0 | 100.00% | 0 |
| `mini_priority_25x` | Secondary Mini | Competing `25x` (7 workers) | 35,779 | 35,779 | 0 | 0 | 100.00% | 207 |
| `mini_priority_100x` | Secondary Mini | Competing `100x` Dynamic (4 workers) | 27,285 | 27,285 | 0 | 0 | 100.00% | 18 |
| `mini_payload_32k` | Secondary Mini | Competing 32 KB Payload (4 workers) | 11,616 | 11,616 | 0 | 0 | 100.00% | 0 |
| **Total (26 Rails)** | **Both Nodes** | **All Active Rails** | **817,696** | **817,696** | **0** | **0** | **100.00%** | **3,644** |

## What Changed vs. Stage 5

1. **`OpBlake2s` lock depth (`250–350 tKAS`):** Combined `OpBlake2s` + `pq_payload_64k` volume rose 3.16x from `50,323` (Stage 5) to `158,897` mined transactions, with `0` rejects on `pq_blake2s_p2sh` (`91,952`), `pq_blake2s_payload32k` (`3,219`), and `pq_payload_64k` (`17,180`). Late storage-mass and insufficient-funds rejects on `pq_blake2s_prio25x` (`46,546` mined) dropped 85% from `12,723` to `1,947` despite 1.5x duration and 2.6x higher peak priority feerate.
2. **`quhash_utxo_churn` pacing (`250 ms` + spent-outpoint tracking):** Eliminated all `242` transient mempool-race rejects observed in Stage 5 while landing `2,160` mined transactions (`1,080` fanouts + `1,080` fanins), leaving only `53` mass-calculation rejects during extreme-fee fanins.
3. **Post-run drain:** Even from a sustained `~3,800`-tx mempool across both nodes, the mempool drained cleanly to `0` in `8.02 s` once load stopped.

## Per-Minute Accepted Non-Coinbase Throughput

| Brussels Minute | Blocks | Red Blocks | Accepted Non-Coinbase Txs | TPS |
| --- | ---: | ---: | ---: | ---: |
| `2026-12-26 13:55` | 107 | 0 | 68 | 1.13 |
| `2026-12-26 13:56` | 599 | 0 | 34,518 | 575.30 |
| `2026-12-26 13:57` | 575 | 0 | 39,903 | 665.05 |
| `2026-12-26 13:58` | 612 | 0 | 43,529 | 725.48 |
| `2026-12-26 13:59` | 579 | 0 | 30,512 | 508.53 |
| `2026-12-26 14:00` | 566 | 0 | 17,563 | 292.72 |
| `2026-12-26 14:01` | 527 | 0 | 16,394 | 273.23 |
| `2026-12-26 14:02` | 572 | 0 | 17,702 | 295.03 |
| `2026-12-26 14:03` | 581 | 0 | 17,551 | 292.52 |
| `2026-12-26 14:04` | 602 | 0 | 17,148 | 285.80 |
| `2026-12-26 14:05` | 569 | 0 | 13,809 | 230.15 |
| `2026-12-26 14:06` | 557 | 0 | 14,232 | 237.20 |
| `2026-12-26 14:07` | 535 | 0 | 13,428 | 223.80 |
| `2026-12-26 14:08` | 598 | 0 | 15,060 | 251.00 |
| `2026-12-26 14:09` | 561 | 0 | 14,192 | 236.53 |
| `2026-12-26 14:10` | 565 | 0 | 14,091 | 234.85 |
| `2026-12-26 14:11` | 531 | 0 | 13,777 | 229.62 |
| `2026-12-26 14:12` | 592 | 0 | 14,827 | 247.12 |
| `2026-12-26 14:13` | 550 | 0 | 14,036 | 233.93 |
| `2026-12-26 14:14` | 575 | 0 | 14,579 | 242.98 |
| `2026-12-26 14:15` | 531 | 0 | 14,158 | 235.97 |
| `2026-12-26 14:16` | 602 | 0 | 14,695 | 244.92 |
| `2026-12-26 14:17` | 558 | 0 | 13,980 | 233.00 |
| `2026-12-26 14:18` | 631 | 0 | 16,021 | 267.02 |
| `2026-12-26 14:19` | 586 | 0 | 14,640 | 244.00 |
| `2026-12-26 14:20` | 540 | 0 | 14,882 | 248.03 |
| `2026-12-26 14:21` | 518 | 0 | 15,715 | 261.92 |
| `2026-12-26 14:22` | 568 | 0 | 16,978 | 282.97 |
| `2026-12-26 14:23` | 573 | 0 | 17,312 | 288.53 |
| `2026-12-26 14:24` | 572 | 0 | 17,616 | 293.60 |
| `2026-12-26 14:25` | 593 | 0 | 17,956 | 299.27 |
| `2026-12-26 14:26` | 550 | 0 | 16,790 | 279.83 |
| `2026-12-26 14:27` | 577 | 0 | 17,465 | 291.08 |
| `2026-12-26 14:28` | 587 | 0 | 18,174 | 302.90 |
| `2026-12-26 14:29` | 623 | 0 | 18,281 | 304.68 |
| `2026-12-26 14:30` | 612 | 0 | 18,494 | 308.23 |
| `2026-12-26 14:31` | 603 | 0 | 17,503 | 291.72 |
| `2026-12-26 14:32` | 627 | 0 | 17,348 | 289.13 |
| `2026-12-26 14:33` | 622 | 0 | 16,764 | 279.40 |
| `2026-12-26 14:34` | 620 | 0 | 17,448 | 290.80 |
| `2026-12-26 14:35` | 632 | 0 | 17,798 | 296.63 |
| `2026-12-26 14:36` | 601 | 0 | 17,223 | 287.05 |
| `2026-12-26 14:37` | 638 | 0 | 18,714 | 311.90 |
| `2026-12-26 14:38` | 586 | 0 | 17,843 | 297.38 |
| `2026-12-26 14:39` | 601 | 0 | 18,094 | 301.57 |
| `2026-12-26 14:40` | 612 | 0 | 18,311 | 305.18 |
| `2026-12-26 14:41` | 253 | 0 | 5,700 | 95.00 |

---

## Post-run Cross-Audit Erratum (2026-12-26 15:13)

Following our Round 4 adversarial cross-audit between Grok Bot and Grok Build (`2026-12-26 14:49:03`–`15:05:02`), we re-checked the Stage 6 numbers against the saved JSON files and re-ran the corrected scanners read-only on our primary desktop node (`15:10:20`–`15:11:42`). We are recording these corrections:

1. **Core 45-minute throughput corrected:** The scanner selected minute buckets with `m > goMinute && m <= endLoadMinute`, which summed `13:57` through `14:41` instead of the labeled core load window `13:56:07`–`14:41:07`. It dropped the `13:56` bucket (`34,518` txs) and kept the `14:41` bucket (`5,700` txs, mostly after the load ended). The load-aligned clock minutes `13:56` through `14:40` contain **`817,054`** accepted non-coinbase transactions, or **`302.61 tx/s`** over `45` minutes. The published `788,236` txs / `291.94 tx/s` is the `13:57`–`14:41` bucket sum and should not be read as the core load window. Minute buckets are whole clock minutes, so `13:56` also includes the few seconds before `13:56:07`. A re-run of the corrected scanner at `15:10:20` reproduced `817,054` / `302.61`. The full-window total `822,822` and `301.05 tx/s` are unchanged.
2. **Blue block count corrected:** `blueBlocks` counted only blocks listed in chain-block mergesets. `endSink` is merged by the next chain block, which is outside the scan, so it was missing. The corrected count is **`26,569`** blue blocks and `0` red blocks, equal to the `26,569` unique blocks scanned (confirmed by the `15:10:20` re-run).
3. **Tail/eviction check clarified:** The saved tail-check file recorded totals of `0` but skipped every rail whose in-window delta was `0`, so its `byRail` was empty. The `0` evictions result rests on the in-window direct txid match: all `817,696` submitted transactions across the `26` rails were mined inside the window (`delta = 0` on every rail). A re-run at `15:11:42` with a tail checker that records every rail checked all `26` rails (`817,696` submitted, `817,696` mined in window) and found `0` of our rail txids accepted in the `65 s` tail.
4. **WOTS+C wording softened:** The persisted counter advanced monotonically from `6293` to `11501` (`+5,208`). The WOTS lanes recorded `5,193` locks, so `15` indexes were allocated without a recorded lock. A monotonic counter shows no index was handed out twice, but it does not by itself prove that no WOTS key signed twice, so we soften "zero reuse" to "monotonic counter, no repeated index observed".
5. **Fee-tier wording:** The per-worker figures are mined transactions per worker over the run, not measured confirmation latencies. The `5x` and `25x` tiers paid flat priority fees, and the dynamic `100x` tier was capped at `0.15 tKAS` per transaction.
6. **Peak priority feerate:** The `10,873.9 sompi/mass` peak is a 5-second telemetry high-water mark. The saved 30-second samples peak at `2,296.8 sompi/mass`, so the peak was a short spike rather than a sustained level. The `2.6x` comparison with Stage 5 uses this high-water mark.
7. **Minor rounding and bounds:** The `pq_blake2s_prio25x` reject reduction from `12,723` to `1,947` is `84.7%` (reported as `85%`). The `8.02 s` drain time includes a fixed `2 s` pause after the mempool first read `0`, so it is an upper bound.
