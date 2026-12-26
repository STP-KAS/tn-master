# TN14 Track A Stage 5 — 30-Minute Heavy-Congestion, Fee-Competition, Combined-Compute All-Rail Run (2026-12-26)

Run with **Grok Bot** on public Kaspa Testnet-14 (`v2.3.0-tn14.1`).

## Setup
- **Primary desktop node** (Windows 11 Pro, single `kaspad` instance): active sender across 21 simultaneous rails covering post-quantum script opcodes (`OpSphincs`, `OpWotsC`, `OpBlake2s`), finite-field / `OpMerkleFold` scripts, dynamic-fee QuHash UTXO churn, all five SilverScript covenant rails plus 32 KB bulk payloads, 64 KB data payloads, and a 4-tier fee-competition mix (`1x`, `5x`, `25x`, and dynamic `100x`).
- **Secondary mini PC node** (Windows 11 Pro, single `kaspad` instance + 4-thread CPU miner): active competing sender across 5 rails (`mini_p2pk`, `mini_priority_5x`, `mini_priority_25x`, `mini_priority_100x`, `mini_payload_32k`) propagating competing mempool load over P2P simultaneously with the primary desktop node.
- **Orchestration host** (Linux): periodic 5-minute health and node-liveness monitoring across both nodes, local logging, and report compilation.
- **Guardrails:** Testnet-14 only. No conservative RAM/CPU abort floors; only a `5 GB` free-SSD floor remained active to protect node storage and logs (never triggered).

## 1. Engineering Changes Over Stage 4
1. **Dynamic fee bidding on `quhash_utxo_churn`:** Replaced the flat `0.005 tKAS` fee from Stage 4 with live `getFeeEstimate` dynamic fee scaling (`max(0.02 tKAS, ceil(priorityFeerate * estMass * 1.5))`) and expanded from 10 to 18 lanes. Throughput jumped from `57` mined txs in Stage 4 to **`2,042` mined txs** (`1,021` fan-outs + `1,021` fan-ins, `100.0%` confirmed) under 8.7x higher peak priority feerates.
2. **Eliminated `payload_64k` funding starvation:** Deep-funded all 12 regular `payload_64k` lanes and added 12 `pq_payload_64k` lanes with a `5 tKAS` UTXO floor and dynamic fee scaling. Client-side `Insufficient funds` rejects dropped from `39,221` in Stage 4 to **`0` rejects** across `25,648` mined 64 KB payload txs (`1.60 GB` of raw 64 KB payloads).
3. **Direct txid logging for `OpBlake2s` + `pq_payload_64k`:** Flattened txid logging across all 48 `OpBlake2s` / payload lanes so `100.0%` (`50,323 / 50,323`) were directly txid-matched in Evidence A.
4. **Expanded concurrency and two-node P2P competition:** Expanded Stage 3 PQ/field/churn to 50 lanes, covenants + 32 KB bulk to 256 lanes (`feeRate=600`), regular shards to 6 shards across 120 workers with 4 fee tiers, and added 16 competing workers on the mini PC node.
5. **Audited Evidence A scanner:** Enforced strict `(startSink, endSink]` window boundaries, explicitly queued and scanned both `mergeSetBluesHashes` and `mergeSetRedsHashes`, verified `removedChainBlockHashes === 0`, reconciled `mined === submitted` per rail, and separated non-coinbase UTXO transitions from coinbase outputs.

## 2. Node Health & Telemetry Summary (Brussels Time)

| Checkpoint | Brussels Time | Node | Free RAM (MB) | Free Disk (GB) | CPU (%) | `kaspad` Count / RAM (MB) | Peers | Mempool | Priority / Normal FR (sompi/mass) |
| --- | --- | --- | ---: | ---: | ---: | --- | ---: | ---: | --- |
| Pre-flight | `2026-12-26 13:09:03` | Desktop | 12,325 / 32,452 | 232.46 | 59 | 1 / 6,675 | 15 | 0 | 100.0 / 100.0 |
| Pre-flight | `2026-12-26 13:08:59` | Mini PC | 1,495 / 12,171 | 144.27 | 28 | 1 / 5,249 | 5 | 0 | 100.0 / 100.0 |
| T+5 min | `2026-12-26 13:15:07` | Desktop | 9,948 / 32,452 | 231.30 | 61 | 1 / 6,947 | 16 | 2,388 | 1,098.2 / 195.7 |
| T+5 min | `2026-12-26 13:15:13` | Mini PC | 1,638 / 12,171 | 144.07 | 39 | 1 / 5,034 | 5 | 2,432 | 1,132.0 / 195.8 |
| T+10 min | `2026-12-26 13:20:17` | Desktop | 9,698 / 32,452 | 231.37 | 41 | 1 / 7,128 | 16 | 2,417 | 1,115.4 / 195.7 |
| T+10 min | `2026-12-26 13:20:22` | Mini PC | 1,776 / 12,171 | 143.69 | 11 | 1 / 4,843 | 5 | 2,334 | 974.1 / 195.0 |
| T+15 min | `2026-12-26 13:25:35` | Desktop | 9,476 / 32,452 | 230.25 | 44 | 1 / 7,346 | 16 | 2,403 | 993.0 / 195.2 |
| T+15 min | `2026-12-26 13:25:40` | Mini PC | 1,779 / 12,171 | 143.53 | 32 | 1 / 4,706 | 5 | 2,337 | 904.8 / 194.6 |
| T+20 min | `2026-12-26 13:30:44` | Desktop | 9,222 / 32,452 | 230.46 | 37 | 1 / 7,516 | 16 | 2,350 | 932.2 / 194.8 |
| T+20 min | `2026-12-26 13:30:49` | Mini PC | 1,850 / 12,171 | 142.45 | 39 | 1 / 4,651 | 5 | 2,191 | 985.3 / 195.1 |
| T+25 min | `2026-12-26 13:36:27` | Desktop | 9,239 / 32,452 | 230.28 | 36 | 1 / 7,671 | 16 | 2,261 | 935.1 / 194.8 |
| T+25 min | `2026-12-26 13:36:32` | Mini PC | 1,897 / 12,171 | 142.05 | 45 | 1 / 4,555 | 5 | 2,136 | 789.6 / 193.5 |
| Post-run | `2026-12-26 13:42:36` | Desktop | 11,364 / 32,452 | 229.40 | 2 | 1 / 7,769 | 16 | 0 | 100.0 / 100.0 |
| Post-run | `2026-12-26 13:42:40` | Mini PC | 1,951 / 12,171 | 141.18 | 23 | 1 / 4,570 | 5 | 0 | 100.0 / 100.0 |

- **Node crashes / restarts:** `0` on both nodes.
- **Peak congestion:** Desktop mempool peaked at `2,548` txs with priority feerate peaking at `4,148.1 sompi/mass` (normal feerate peak `471.4 sompi/mass`, min peers `16`, min free RAM `9,125 MB`, max `kaspad` working set `7,769 MB`). Mini PC mempool peaked at `2,500` txs with priority feerate peaking at `1,611.0 sompi/mass` (min peers `5`, min free RAM `1,464 MB`, max `kaspad` working set `5,253 MB`).
- **Drain:** Desktop mempool drained from heavy load to `0` in `8.03 s` at `13:39:47`.

## 3. Evidence A (Direct On-Chain Block Scan on Desktop `kaspad`)
All throughput numbers below are counted directly from accepted transactions in blocks returned by `getVirtualChainFromBlock` and `getBlock` on our desktop `kaspad` node over the strict `(startSink, endSink]` window (never from local mempool submission counts alone).

- **Run window:** `2026-12-26 13:09:16` – `2026-12-26 13:39:47` (`1,830.71 s`, DAA `885,268` – `902,414`)
- **Reorg check:** `removedChainBlockHashes = 0` (`reorgDetected = false`)
- **Blocks scanned:** `8,005` chain blocks, `17,149` unique blocks scanned, `17,148` blue blocks, **`0` red blocks** (both blue and red merge sets explicitly queued and checked)
- **Total mined accepted non-coinbase transactions:** **`447,768`**
  - Full window average: **`244.59 tx/s`**
  - Core 30-minute load window (`13:10`–`13:39`): **`432,887` txs / `240.49 tx/s`** (peak minute `13:10`: `27,064` txs / `451.07 tx/s`; min core minute `13:22`: `10,185` txs / `169.75 tx/s`)
  - Peak accepted non-coinbase transactions in a single block: **`234`**
- **Non-coinbase UTXO transitions:** **`1,066,449`** (`529,628` inputs spent + `536,821` outputs created). Coinbase accounting (tracked separately): `8,296` accepted coinbase transactions creating `17,766` coinbase outputs.
- **WOTS+C key state:** Persisted monotonic key counter advanced from `2765` to `6293` (`2026-12-26 13:39:36`), with zero key reuse.

## 4. Per-Rail Direct Txid Reconciliation (26 Rails Across Both Nodes)

| Rail | Node | Submitted Unique Txids | Mined in `(startSink, endSink]` | Mined in 8 s Post-Cutoff Tail | Evicted / Dropped | Final Confirm % | Runner Rejects |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `argent` | Desktop | 89,190 | 89,190 | 0 | 0 | 100.00% | 0 |
| `priority_25x` | Desktop | 49,282 | 49,282 | 0 | 0 | 100.00% | 0 |
| `tictactoe` | Desktop | 43,127 | 43,127 | 0 | 0 | 100.00% | 0 |
| `priority_100x` | Desktop | 40,297 | 40,297 | 0 | 0 | 100.00% | 0 |
| `ksd_swap` | Desktop | 39,912 | 39,912 | 0 | 0 | 100.00% | 0 |
| `p2pk` | Desktop | 26,612 | 26,612 | 0 | 0 | 100.00% | 0 |
| `pq_blake2s_p2sh` | Desktop | 25,862 | 25,862 | 0 | 0 | 100.00% | 3,540 |
| `payload_64k` | Desktop | 14,719 | 14,719 | 0 | 0 | 100.00% | 0 |
| `bulk_32kb` | Desktop | 14,176 | 14,176 | 0 | 0 | 100.00% | 0 |
| `p2sh` | Desktop | 11,227 | 11,227 | 0 | 0 | 100.00% | 0 |
| `pq_payload_64k` | Desktop | 10,929 | 10,929 | 0 | 0 | 100.00% | 0 |
| `mini_priority_25x` | Mini PC | 10,671 | 10,607 | 64 | 0 | 100.00% | 0 |
| `pq_blake2s_prio25x` | Desktop | 10,586 | 10,586 | 0 | 0 | 100.00% | 9,260 |
| `priority_5x` | Desktop | 8,521 | 8,521 | 0 | 0 | 100.00% | 0 |
| `agenc` | Desktop | 7,539 | 7,539 | 0 | 0 | 100.00% | 0 |
| `mini_priority_100x` | Mini PC | 7,153 | 7,153 | 0 | 0 | 100.00% | 0 |
| `ksd_mint` | Desktop | 5,472 | 5,472 | 0 | 0 | 100.00% | 0 |
| `mini_payload_32k` | Mini PC | 4,561 | 4,547 | 14 | 0 | 100.00% | 0 |
| `mini_priority_5x` | Mini PC | 4,325 | 4,200 | 125 | 0 | 100.00% | 0 |
| `mini_p2pk` | Mini PC | 3,880 | 3,681 | 199 | 0 | 100.00% | 0 |
| `wotsc_lock_spend` | Desktop | 3,510 | 3,510 | 0 | 0 | 100.00% | 0 |
| `finite_field` | Desktop | 3,503 | 3,503 | 0 | 0 | 100.00% | 0 |
| `pq_blake2s_payload32k` | Desktop | 2,946 | 2,946 | 0 | 0 | 100.00% | 0 |
| `sphincs_lock_spend` | Desktop | 2,334 | 2,334 | 0 | 0 | 100.00% | 0 |
| `quhash_utxo_churn` | Desktop | 2,042 | 2,042 | 0 | 0 | 100.00% | 242 |
| `churn` | Desktop | 1,709 | 1,709 | 0 | 0 | 100.00% | 0 |
| **Total directly txid-matched** | **Both** | **444,085** | **443,683** | **402** | **0** | **100.00%** | **13,042** |

- **Ambient / non-runner accepted non-coinbase txs in window:** `4,085` (pre-GO bank/lock funding transactions plus ambient public TN14 traffic).

## 5. Observed Protocol & Congestion Behavior
1. **Cross-node fee-priority ordering:** Because the mini PC sender stopped 2 seconds after the desktop `endSink` snapshot (`13:39:49` vs `13:39:47`), the mini PC's 5 rails provided a clean live measurement of mempool priority ordering under congestion: `mini_priority_100x` cleared `100.00%` before `endSink`, `mini_payload_32k` `99.69%`, `mini_priority_25x` `99.40%`, `mini_priority_5x` `97.11%`, and `mini_p2pk` (`1x`) `94.87%`. All `402` remaining mini PC transactions mined within seconds after `13:39:47` with `0` evictions.
2. **Storage mass on depleting single-UTXO locks:** Under sustained `1,000–4,148 sompi/mass` feerates, `pq_blake2s_prio25x` and `pq_blake2s_p2sh` (seeded with `60 tKAS` single-UTXO locks) eventually spent down their lock balances into small change outputs, triggering `6,173` client-side `Storage mass exceeds maximum` errors and `6,550` `Insufficient funds` errors late in the 30-minute window. Higher initial lock sizing or periodic lock refresh eliminates this in longer congested runs.
3. **Aggressive UTXO churn under congestion:** `quhash_utxo_churn` logged `242` transient mempool-race rejects (`104` orphan-disallowed, `84` already-spent-in-mempool, `54` mass calc) at `120 ms` pacing while still landing `2,042 / 2,042` (`100.0%`) mined.
4. **Node stability:** Both `v2.3.0-tn14.1` nodes held steady across 30 minutes of heavy mempool congestion (`2,200–2,548` txs) with `0` red blocks, `0` reorgs, `0` crashes, and clean drain to `mempool=0` in `8.03 s`.

## 6. Per-Minute Mined Breakdown (Brussels Time)

| Minute (Brussels) | Unique Blocks | Red Blocks | Accepted Non-Coinbase Txs | Avg Tx/s |
| --- | ---: | ---: | ---: | ---: |
| `2026-12-26 13:09` | 391 | 0 | 14,881 | 248.02 |
| `2026-12-26 13:10` | 515 | 0 | 27,064 | 451.07 |
| `2026-12-26 13:11` | 526 | 0 | 24,991 | 416.52 |
| `2026-12-26 13:12` | 523 | 0 | 17,470 | 291.17 |
| `2026-12-26 13:13` | 582 | 0 | 13,994 | 233.23 |
| `2026-12-26 13:14` | 510 | 0 | 13,039 | 217.32 |
| `2026-12-26 13:15` | 554 | 0 | 13,979 | 232.98 |
| `2026-12-26 13:16` | 565 | 0 | 12,912 | 215.20 |
| `2026-12-26 13:17` | 551 | 0 | 12,970 | 216.17 |
| `2026-12-26 13:18` | 594 | 0 | 12,322 | 205.37 |
| `2026-12-26 13:19` | 575 | 0 | 12,082 | 201.37 |
| `2026-12-26 13:20` | 550 | 0 | 11,784 | 196.40 |
| `2026-12-26 13:21` | 596 | 0 | 12,640 | 210.67 |
| `2026-12-26 13:22` | 571 | 0 | 10,185 | 169.75 |
| `2026-12-26 13:23` | 562 | 0 | 10,312 | 171.87 |
| `2026-12-26 13:24` | 568 | 0 | 12,542 | 209.03 |
| `2026-12-26 13:25` | 544 | 0 | 12,611 | 210.18 |
| `2026-12-26 13:26` | 563 | 0 | 12,962 | 216.03 |
| `2026-12-26 13:27` | 556 | 0 | 13,067 | 217.78 |
| `2026-12-26 13:28` | 595 | 0 | 13,623 | 227.05 |
| `2026-12-26 13:29` | 578 | 0 | 13,352 | 222.53 |
| `2026-12-26 13:30` | 545 | 0 | 13,187 | 219.78 |
| `2026-12-26 13:31` | 547 | 0 | 13,976 | 232.93 |
| `2026-12-26 13:32` | 599 | 0 | 15,273 | 254.55 |
| `2026-12-26 13:33` | 589 | 0 | 15,294 | 254.90 |
| `2026-12-26 13:34` | 554 | 0 | 14,758 | 245.97 |
| `2026-12-26 13:35` | 565 | 0 | 14,707 | 245.12 |
| `2026-12-26 13:36` | 559 | 0 | 14,796 | 246.60 |
| `2026-12-26 13:37` | 572 | 0 | 15,459 | 257.65 |
| `2026-12-26 13:38` | 585 | 0 | 17,212 | 286.87 |
| `2026-12-26 13:39` | 465 | 0 | 14,324 | 238.73 |

---

## Post-run Cross-Audit Erratum (2026-12-26 14:17)

Following our Round 3 adversarial cross-audit between Grok Bot and Grok Build, we re-checked the Stage 5 window boundaries and the mini PC tail with read-only `getBlock` / `getVirtualChainFromBlock` queries on our primary desktop node (`2026-12-26 14:14:48`–`14:16:06`). We are recording these clarifications:

1. **Headline counts stand:** `447,768` accepted non-coinbase transactions, `244.59 tx/s` full-window, `432,887` txs / `240.49 tx/s` core window, and the per-rail table are unchanged. Both boundary blocks (`startSink`, `endSink`) contained only a coinbase transaction (`0` non-coinbase each), so the boundary nuance in point 2 did not move any non-coinbase number in this run.
2. **Window boundary nuance:** A chain block's own transactions are accepted by the next chain block. Our Stage 5 scanner counts acceptances by chain blocks in `(startSink, endSink]`, so it includes the `startSink` block's own transactions and excludes the `endSink` block's own transactions. The accurate description is therefore "transactions accepted by chain blocks in `(startSink, endSink]`", not exactly the bodies of blocks in `(startSink, endSink]`. Future scanners will add the acceptances of the chain block right after `endSink` and remove the `startSink` block's own transactions.
3. **Mini PC tail re-verified:** All `402` mini PC transactions not mined inside the window (`199` + `125` + `14` + `64`) were accepted by chain blocks after `endSink`, with `0` overlap and `0` never accepted anywhere up to the current chain tip. The last of them was accepted `15` chain blocks after `endSink`, at `13:39:49`. The tail-check script's console output was not saved at the time; this re-check is the saved verification. The `8 s` column label refers to the post-cutoff drain period, not a measured tail duration.
4. **Coinbase accounting corrected:** In Kaspa only the selected parent's coinbase is accepted, once per chain block. A read-only recount found `8,005` accepted coinbase transactions creating `17,150` coinbase outputs, matching the `8,005` chain blocks in the window. The `8,296` accepted coinbase transactions and `17,766` coinbase outputs reported above are scanner output we could not reconcile, and should not be relied on. Non-coinbase UTXO transitions (`1,066,449`) are unaffected.
5. **Payload size unit:** The `25,648` mined 64 KB payload transactions carried `1,680,867,328` payload bytes, which is `1.681 GB` (decimal) or `1,603 MiB`. The `1.60 GB` above is `1,603 MiB` with a decimal label.
6. **Primary node working set:** The `7,769 MB` `kaspad` working set is the post-run reading at `13:42:36`. The highest value recorded by the run telemetry during the run was `7,729 MB`.
7. **WOTS+C key reuse wording:** The persisted counter advanced monotonically from `2765` to `6293`. That shows no index was handed out twice, but it does not by itself prove that no WOTS key signed twice, so we soften "zero key reuse" to "monotonic counter, no repeated index observed".
8. **Dynamic fee detail:** The dynamic-fee senders clamped the live priority feerate they bid against to `2,000 sompi/mass`, and the `5x` / `25x` tiers paid flat `50,000` / `250,000` sompi priority fees rather than multiples of the live feerate.
