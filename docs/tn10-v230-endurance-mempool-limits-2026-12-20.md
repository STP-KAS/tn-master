# TN10 v2.3.0 Mempool Limits, `pow-rail` Re-Check & Multi-Cycle Endurance Telemetry (20 Dec 2026)

This is not a neuron clock and it does not arm a storm. Hosts are not named. Not Kaspa Dollar.
Evidence labels: **A** = directly measured on our local Windows 11 Pro Testnet-10 `kaspad v2.3.0` node (`testnet-10`, synced, UTXO index enabled, `vDAA 654,190,450 -> 654,195,380`); **B** = derived from measured counts; **C** = untested / outside this run.
Counter is our local Testnet-10 `v2.3.0` wRPC node and OS process telemetry. Not Pulse's count.

## 1. Track A — `v2.3.0` Mempool, Chained-Ancestor Depth, Orphan Pool & RBF Policy (**A**)

- **Unconfirmed linear chain depth:** From one confirmed UTXO, we submitted **200 consecutive unconfirmed child transactions** (each spending the prior unconfirmed tx's output 0, `3,500,000` sompi fee, `allowOrphan: false`) with zero artificial delay.
  - All **200/200** were accepted in **`103 ms`** (`~1,940 tx/s` local ingest, `0` rejections).
  - The full 200-deep chain confirmed on-chain in **`29,621 ms`** (`~6.75` chained hops/s).
- **Orphan pool via wRPC (`allowOrphan: false` vs `true`):**
  - Submitting a child tx spending an unbroadcast parent with `allowOrphan: false` was rejected: `is an orphan where orphan is not allowed`.
  - Submitting the same child tx with `allowOrphan: true` via `kaspa-wasm` wRPC Borsh was **also rejected** with the identical error (`is an orphan where orphan is not allowed`).
  - In a 120-tx independent orphan burst with `allowOrphan: true`, **`0/120`** were accepted (`firstRejectAt: 1`, same error). This points to either `v2.3.0` wRPC server policy disallowing RPC-submitted orphans or Borsh flag handling on `submitTransaction`; P2P-relayed orphan-pool limits remain **C**.
- **Double-spend / RBF policy (3/3 trials):**
  - Submitting a `1×` `16 KB` transaction immediately followed by a conflicting `20×` (`130,000,000` sompi) spend of the same UTXO resulted in **3/3 rejections** of the `20×` replacement (`output (...) already spent by transaction ...`) and **3/3 confirmations** of the first-seen `1×` transaction. No RBF replacement was observed on `v2.3.0`.
- **`getMempoolEntries` vs `getServerInfo` telemetry:**
  - Across all 38 telemetry samples — including right after the 200-tx chain submission and during `587.30 sompi/g` priority-fee congestion — `getServerInfo().mempoolSize` was **omitted** and `getMempoolEntries({ includeOrphanPool: true, filterTransactionPool: false })` returned **`0` entries**. Fee-estimation tools on `v2.3.0` should rely on `getFeeEstimate()` rather than mempool-entry counts.

## 2. Track B — `pow-rail` `seal_escrow.sil` Live Re-Check on `v2.3.0` (**A**)

Compiled `seal_escrow.sil` with `silverc` (`259 B` redeem script) for fresh ephemeral keys and executed all three checks live on `v2.3.0`:

| Test case | Shape | WASM mass | Paid fee (sompi) | `v2.3.0` result | Latency |
| --- | --- | ---: | ---: | --- | ---: |
| `1,000`-sompi fee trap | 1-in / 1-out | `2,152` (`minFee 215,200`) | `1,000` | **REJECTED** (`is not standard: transaction has 1000 fees...`) | — |
| Sponsored release | 2-in / 2-out (`v0`) | `3,748` (`minFee 374,800`) | `6,501,000` | **CONFIRMED** | `137 ms` |
| 2-in / 1-out satisfaction exploit | 2-in / 2-out (no sponsor) | `4,048` (`minFee 404,800`) | `10,001,000` | **ACCEPTED & CONFIRMED** (`19.9 tKAS` diverted) | `266 ms` |

Consensus behavior on `seal_escrow.sil` matches `v2.1.0` identically: single-input introspection without output/input-count guards remains exploitable on `v2.3.0`.

## 3. Track C — Multi-Cycle Endurance Soak & `kaspad` Resource Telemetry (**A**)

Ran 3 back-to-back cycles (each `120 s` sustained `64 KB` load + `20 s` sharp `180 KB` mega-payload burst at ~`372,000` mass) followed by a `45 s` cooldown, sampling `kaspad` RAM, CPU, handles, disk free space, `getFeeEstimate()`, and `getMempoolEntries()` every `15 s` (`38` samples total; `0` runner errors; safety guards `< 100 GB` disk / `> 16 GB` RAM never triggered).

| Cycle | Sustained `64 KB` | Burst `180 KB` | Peak normal / priority (sompi/g) | `8 KB` `1×` vs `5×` | `promise-pass.sil` (`squarePlan` b2) |
| ---: | --- | --- | --- | --- | --- |
| 1 | `3,487` txs (`217.94 MB`) | `359` txs (`63.11 MB`) | **`190.14`** (`+90.1%`) / **`587.30`** (`+487.3%`) | `252 ms` vs `252 ms` | `1,137 ms` (3 txs) |
| 2 | `2,354` txs (`147.13 MB`) | `11` txs (`1.93 MB`) | `189.82` / `574.84` | **`3,551 ms` vs `259 ms` (`13.7×`)** | `1,757 ms` (3 txs) |
| 3 (idle recovery)* | `0` txs | `0` txs | `100.00` / `100.00` | `253 ms` vs `253 ms` | `2,130 ms` (3 txs) |

*Honest operational note:* Our 360 spammer UTXOs consumed `~1,830 tKAS` of fees across Cycles 1–2 (`6,211` txs / `430.10 MB` total) and dropped below the `0.80 tKAS` per-leaf fee guard at the start of Cycle 3, turning Cycle 3 into a clean idle/recovery observation window prior to the `45 s` cooldown.

### `kaspad v2.3.0` OS Resource Telemetry (38 samples, `~9 min`)

| Metric | Baseline | Peak | Post-Cooldown | Net Change |
| --- | ---: | ---: | ---: | --- |
| Working Set RAM | `4,905.41 MB` | `4,952.05 MB` | `4,923.42 MB` | `+18.01 MB` (`+0.37%`, peak `+0.95%`) |
| Private Memory | `8,084.97 MB` | `8,084.97 MB` | `8,043.38 MB` | `-41.59 MB` |
| OS Handles | `3,835` | `3,835` | `3,777` | `-58` (no handle leak) |
| Threads | `131` | `131` | `131` | `0` |
| Cumulative CPU Time | `2,489.48 s` | — | `2,618.28 s` | `+128.80 s` (`~23%` of 1 core avg) |
| System Drive Free Space | `269.90 GB` | `269.90 GB` (min) | `270.01 GB` | `+0.11 GB` (flat) |

## 4. Cleanup & Sweep (**A**)

- All 7 ephemeral roles were swept back to our main TN10 wallet across `38` consolidation transactions (`500.0013 tKAS` returned); verified **`0` UTXOs and `0.0000 tKAS` remaining**.
- All temporary scripts, archives, and ephemeral key files were deleted from both machines.

## Companion

- `pow-rail`: `docs/tn10-v230-recheck-2026-12-20.md`
