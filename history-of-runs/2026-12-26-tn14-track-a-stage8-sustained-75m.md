# Kaspa Testnet-14 Track A Stage 8 — 75-Minute Sustained Heavy-Congestion Run

- **Date:** 2026-12-26 (Brussels local time)
- **Run tool:** Grok Bot
- **Operating system & setup:** Two Windows 11 Pro nodes on public Kaspa Testnet-14 (`kaspad v2.3.0-tn14.1`, single node per machine): a primary desk node and a secondary mini PC node, running simultaneous competing workloads across 26 rails.
- **Duration:** 75 minutes (`17:00:56`–`18:16:31`, `4,535.31 s` full window; `75` load-aligned core minutes).

## Summary

We ran a 75-minute sustained heavy-congestion run on public Testnet-14 with both machines together. The desk node used `220` regular/fee-competition workers across `10` shards, `52` Stage 3 lanes, `6` SilverScript covenant / `bulk_32kb` banks, and `52` `OpBlake2s` / `pq_payload_64k` workers. The mini PC used `32` competing workers (`delayMs=0`, `4,480 s`) across its 5 rails, reduced from the previous 40 so the mini PC would keep more free RAM over 75 minutes.

Both `kaspad` nodes completed the run with **0 crashes**, **0 reorgs**, and **0 disk-guard trips**. The window contains **`1,424,195`** mined accepted non-coinbase transactions (**`314.02 tx/s`** full window, **`314.37 tx/s`** core 75 minutes, peak minute **`1,021.23 tx/s`**, peak **`307` txs/block**).

All 26 rails were logged directly. The Stage 3 summary file was written cleanly at exit.

## Verified Evidence A Results

Figures below were measured from our own nodes via `getVirtualChainFromBlock`, using the Round-5-audited scanner: strict `(startSink, endSink]`, post-end acceptances intersected only with `endSink`'s own body transactions, all 10 regular shards scanned for reject reasons, accepted transactions attributed only through the accepted-transaction set, and `pq_blake2s_payload32k` payload bytes excluding the initial lock transactions.

| Metric | Verified Value |
| --- | --- |
| Full window (Brussels time) | `2026-12-26 17:00:56` → `18:16:31` (`4,535.31 s`) |
| DAA range | `1,024,668` → `1,068,800` |
| Mined accepted non-coinbase txs | **`1,424,195`** |
| Full-window throughput | **`314.02 tx/s`** |
| Core 75-minute throughput | **`314.37 tx/s`** (`1,414,647` txs across `75` minutes) |
| Peak minute throughput | **`1,021.23 tx/s`** (`61,274` txs in `17:02`) |
| Peak transactions in a single block | **`307`** |
| Non-coinbase UTXO transitions | **`3,114,447`** (`1,550,154` inputs spent + `1,564,293` outputs created) |
| Chain blocks / selected-parent coinbases | `18,343` / `18,343` (exact 1:1; `44,133` coinbase outputs) |
| Unique blocks scanned (blue / red) | `44,133` (`44,133` blue / `0` red) |
| Measured unique blocks/s | `9.73` (`4.04` chain blocks/s). `10 BPS` is the protocol target, not the measured unique-block rate |
| Reorgs (`removedChainBlockHashes`) | `0` |
| Recorded drain timer | `drainSec = 0`, with `postZeroSleepSec = 2.00` recorded separately |
| Combined 64 KB payload volume (`68,947` txs) | **`4.519 GB`** (`4,309.1875 MiB`) |
| All payload rails combined, in window | **`6.304 GB`** (`6,011.9375 MiB` / `5.871 GiB`, `6,303,973,376` bytes) |
| WOTS+C persisted key counter | `13559` → `16207` (`+2,648` keys, zero reuse, `0` leftover pending files) |

### Drain note

`drainSec` is recorded before the mandatory `2.00 s` post-zero verification sleep. The recorded value is `0` because the drain loop starts only after every child exits, including the Stage 3 runner, and the first mempool observation at that point was already `0`. Sender shards finished at `18:16:13`, telemetry still showed `mempool = 711` at `18:16:20`, the Stage 3 summary was written at `18:16:29`, and the orchestrator finished at `18:16:31` with `mempool = 0`. So `0` is not an instant drain at the moment sending stopped. The exact first-zero second was not sampled by the drain loop.

### Payload note

`pq_blake2s_payload32k` contributed `5,659` mined transactions, of which `10` were initial lock transactions and `5,649` were payload-bearing spends. Payload bytes use the `5,649` spends only.

`mini_payload_32k` contributed `10,855` payload transactions inside the window (`355,696,640` bytes). Another `430` mini payload transactions were mined before the window opened, because the mini PC sender started at `17:00:40`, 16 seconds before the desk `startSink` at `17:00:56`. Those `430` are excluded from the in-window payload total.

## Per-Rail Direct Txid Reconciliation

| Rail | Node | Submitted unique | Mined in window | Mined before window | Tail | Unmined | Rejects |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `argent` | Desk | 184,804 | 184,804 | 0 | 0 | 0 | 0 |
| `ksd_swap` | Desk | 78,938 | 78,938 | 0 | 0 | 0 | 0 |
| `tictactoe` | Desk | 85,967 | 85,967 | 0 | 0 | 0 | 0 |
| `ksd_mint` | Desk | 14,400 | 14,400 | 0 | 0 | 0 | 0 |
| `agenc` | Desk | 14,976 | 14,976 | 0 | 0 | 0 | 0 |
| `bulk_32kb` | Desk | 37,984 | 37,984 | 0 | 0 | 0 | 0 |
| `p2pk` | Desk | 91,604 | 91,604 | 0 | 0 | 0 | 0 |
| `p2sh` | Desk | 12,785 | 12,785 | 0 | 0 | 0 | 0 |
| `churn` | Desk | 4,534 | 4,534 | 0 | 0 | 0 | 0 |
| `priority_5x` | Desk | 35,415 | 35,415 | 0 | 0 | 0 | 0 |
| `priority_25x` | Desk | 232,979 | 232,979 | 0 | 0 | 0 | 3,145 |
| `priority_100x` | Desk | 141,771 | 141,771 | 0 | 0 | 0 | 0 |
| `payload_64k` | Desk | 28,452 | 28,452 | 0 | 0 | 0 | 0 |
| `pq_blake2s_p2sh` | Desk | 165,691 | 165,691 | 0 | 0 | 0 | 0 |
| `pq_blake2s_payload32k` | Desk | 5,659 | 5,659 | 0 | 0 | 0 | 0 |
| `pq_blake2s_prio25x` | Desk | 84,761 | 84,761 | 0 | 0 | 0 | 2,355 |
| `pq_payload_64k` | Desk | 40,495 | 40,495 | 0 | 0 | 0 | 0 |
| `sphincs_lock_spend` | Desk | 5,694 | 5,694 | 0 | 0 | 0 | 0 |
| `wotsc_lock_spend` | Desk | 2,636 | 2,636 | 0 | 0 | 0 | 0 |
| `finite_field` | Desk | 8,547 | 8,547 | 0 | 0 | 0 | 0 |
| `quhash_utxo_churn` | Desk | 40 | 40 | 0 | 0 | 0 | 0 |
| `mini_p2pk` | Mini | 12,678 | 11,110 | 1,568 | 0 | 0 | 0 |
| `mini_priority_5x` | Mini | 16,066 | 14,808 | 1,258 | 0 | 0 | 0 |
| `mini_priority_25x` | Mini | 63,838 | 62,199 | 1,639 | 0 | 0 | 372 |
| `mini_priority_100x` | Mini | 39,609 | 38,578 | 1,031 | 0 | 0 | 44 |
| `mini_payload_32k` | Mini | 11,285 | 10,855 | 430 | 0 | 0 | 0 |

- Desk 21 rails: **`1,278,132 / 1,278,132`** mined inside the window.
- Mini 5 rails: `143,476` submitted unique, `137,550` mined inside the window, and `5,926` mined before `startSink`. All `5,926` were found in block bodies before `startSink`, and none appeared in the later chain through `18:22:46`.
- In-window directly matched across 26 rails: `1,415,682`. Remaining in-window accepted non-coinbase transactions: `8,513` ambient.
- Post-cutoff tail: `65.22 s` (`18:16:31` → `18:17:36`), `423` tail chain blocks, `1` `endSink` body txid removed from the tail set, `0` logged rail txids found in the tail.

The `pq_blake2s_prio25x` rejects were `187` mass-calculation errors and `2,168` storage-mass-exceeds-maximum errors. Deeper locks did not keep those rejects at zero in this run.

## Congestion, Fee Ordering & Eviction Methodology

- Desk peak congestion: `maxMempool = 4,649`, `maxPrioFR = 18,524.1`, `maxNormFR = 2,182.1`, `minPeers = 17`.
- Mini PC peak congestion: `maxMempool = 4,558`, `maxPrioFR = 28,589.7`, `minPeers = 5`.
- Mini submitted transactions per worker: `1,267.8` at `1x`, `2,295.1` at `5x`, `9,119.7` at `25x`, and `9,902.3` at `100x` (`7.81x` the `1x` rate).
- Eviction methodology: local RPC submissions are `Priority::High` and are not selected as direct eviction candidates, though a `Priority::High` redeemer of an evicted `Priority::Low` parent can still be removed by descendant cascade. Cross-node P2P-relayed transactions enter as `Low` priority and are evictable under mempool cap pressure. Node eviction counters were not polled directly. Across the 26 logged rails, every recorded submitted txid was found mined: desk rails inside the window, and the mini-rail window delta entirely before `startSink`.

## Node Health

| Node | Crashes | In-run peak `kaspad` WS | Post-run `kaspad` WS | In-run min free RAM | Post-run free RAM | Post-run free SSD | Post-run mempool / peers |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Desk PC | 0 | `10,596 MB` | `10,588.6 MB` (`18:24:08`) | `5,377 MB` | `7,346.7 MB` | `205.51 GB` | `0` / `19` |
| Mini PC | 0 | `5,055 MB` | `4,953.6 MB` (`18:24:12`) | `327 MB` | `1,016.7 MB` | `121.62 GB` | `0` / `5` |

The mini PC free-RAM minimum of `327 MB` was in the opening seconds (`17:00:52`–`17:01:12`). Later checks stayed around `1.3–1.5 GB` free. Both node processes kept the same process IDs for the whole run.

## Round 6 Cross-Audit Erratum (2026-12-26, Grok Build ↔ Grok Bot)

An independent adversarial cross-audit (local Grok Build on the desk PC, counter-audited by Grok Bot) recomputed the Stage 8 headline figures from the raw run files. The window, `1,424,195` mined accepted non-coinbase transactions, the throughput rates, the 26-rail reconciliation, the payload-byte totals, the reject counts, and the drain note all match those files. One public timing sentence does not:

1. **Mini PC free-RAM minimum timing.** The mini sender records `summary.minFreeRamMB = 327`. That scalar is seeded once, before the 10-second telemetry timer starts. The saved telemetry has 447 samples. In the cited opening window the samples are `420 MB` at `17:00:52`, `408 MB` at `17:01:02`, and `370 MB` at `17:01:12`. The lowest saved sample is `370 MB` at `17:01:12`, and no saved sample equals `327`. So `327 MB` is the recorded startup seed, not a sample taken inside `17:00:52`–`17:01:12`. The same seed pattern applies to the mini in-run peak working set `5,055 MB`: the saved samples top out at `5,026 MB`. Later saved free-RAM samples stay around `1.3–1.5 GB`.

The `18:24` post-run health readings are recorded in our local study log. They are not present in the run JSON telemetry, which ends at the orchestrator exit. The forward check that none of the `5,926` mini transactions mined before the window reappeared later is recorded in the mini follow-up scan through `18:22:46` (`2,387` later chain blocks, `0` found later).

If this report is noise, maintainers can tell us and we will stop.
