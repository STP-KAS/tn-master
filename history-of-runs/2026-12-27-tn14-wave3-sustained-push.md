> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa testnets only (`TN10`, `TN13`, `TN14`, closed environments); tKAS has no value.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.

# TN14 Wave 3 — Standard 0-Sig-Op P2SH Mass Audit, Multi-Core Compute Scaling & Sustained 5,427 tx/s Push

- **Date:** 2026-12-27 (Europe/Brussels, CET / UTC+1)
- **Network:** Kaspa Testnet-14 (TN14) only (`kaspad v2.3.0-tn14.1` on all synced nodes)
- **Fleet:** 3-host synchronized sender fleet — 3-year-old desktop gaming PC (24 threads), Mini PC (12 threads), and Linux host (8 vCPUs), plus `48` isolated P2PK canary lanes (`16` per fee tier: `1x`, `5x`, `25x`).
  - **P2SH `0`-sig-op fleet:** `600` isolated P2SH worker addresses (`384` desktop gaming PC, `96` Mini PC, `120` Linux host; `14,400` confirmed depth-0 UTXOs at `10–15 tKAS` each: `9,216` desktop + `2,304` Mini + `2,880` Linux), `0` overlap with P2PK workers or canary lanes.
  - **P2PK apples-to-apples fleet:** `308` isolated P2PK worker addresses (`220` desktop gaming PC, `40` Mini PC, `48` Linux host; `21,000` confirmed depth-0 UTXOs at Run 3 start: `14,031` desktop + `3,129` Mini + `3,840` Linux), `0` overlap with P2SH workers or canary lanes.
- **Verification:** Deterministic dual-node Evidence A v3 (`getVirtualChainFromBlock`, `deterministic_tail_timestamp_bound`) comparing the 3-year-old desktop gaming PC and Linux host independently with **`0`-field diff across all three scored runs** (deep-equal on every field except `nodeLabel`), plus exact 5-way `txid` attribution excluding external ambient TN14 traffic per Standing Rule 22.

---

## 1. Executive Summary

Wave 3 targeted the `3,000+ tx/s` sustained checkpoint from [docs/TN14-CAMPAIGN-PLAN.md](../docs/TN14-CAMPAIGN-PLAN.md) as a stepping stone rather than a stopping point, auditing TN14 consensus mass and standardness rules first before scaling all three hosts across 28–30 parallel sender shards:

1. **Phase 3A — Code Audit & Live TN14 Probe of `0`-Sig-Op Standard P2SH (`575` Compute Mass vs. `1,624` for P2PK):**
   - Inspecting TN14 `rusty-kaspa` (`consensus/core/src/config/params.rs`, `consensus/core/src/mass/mod.rs`, `mining/src/mempool/check_transaction_standard.rs`) confirmed:
     - TN14 `BlockMassLimits` are `{ compute: 500_000, storage: 500_000, transient: 1_000_000 }` (`transient` cofactor `0.5`, `TRANSIENT_BYTE_TO_MASS_FACTOR = 4`).
     - `ScriptClass::ScriptHash` (P2SH) is **standard** for both inputs and outputs, with `MAX_STANDARD_P2SH_SIG_OPS = 15` and **no minimum sig-op requirement** (`sig_op_count = 0` passes `check_transaction_standard_in_context`).
   - Giving each worker a unique 5-byte redeem script (`OP_DATA_2 <2-byte workerId> OP_DROP OP_TRUE`) produces **unique isolated P2SH addresses per worker** (full Standing Rule 22 zero-overlap isolation), `6`-byte `signature_script`, `35`-byte `script_public_key`, `205`-byte estimated serialized size, **`compute_mass = 575`** (`205 × 1 + (2 + 35) × 10 + 0`), and normalized transient mass `410` (`205 × 4 × 0.5`).
   - **Live TN14 probe verified:** A `v0` 1-in/1-out `0`-sig-op P2SH transaction was accepted into mempool and mined on live TN14 with exact node-reported **`computeMass = 575`** (`2.824×` lighter than P2PK's `1,624`), raising per-block capacity from `307` to **`869` transactions per block** while eliminating Schnorr signing overhead.
2. **Phase 3B/3C — Sustained `5,427.11 tx/s` Over 5 Full Minutes (`W3-P2SH-300s-Depth1`) + `6,132.00 tx/s` Peak 10 s:**
   - **`W3-P2SH-180s` (`maxChainDepth = 3`, `180 s`):** Mined **`897,428`** total (`4,985.71 tx/s`; **`4,982.18 tx/s`** own-fleet; `636` external ambient excluded), peak minute `5,206.52 tx/s`, peak 10 s `5,615.90 tx/s`, `99.15%` of blue blocks packed `>= 99%` (`869` median txs/block), duplicate share `25.81%`.
   - **`W3-P2SH-300s-Depth1` (`maxChainDepth = 1` pure depth-0 ready frontier, `300 s` / 5 minutes):** Switching to pure depth-0 submissions alongside higher Linux sharding (`6 -> 8`) and deeper pipelines (`12/16 -> 16/20`) held `11,125–12,271` average mempool entries across all three nodes, cutting duplicate share from `25.81%` down to **`23.08%`** (`-2.73 pp`) and lifting 5-minute sustained mined throughput to **`1,628,133` total (`5,427.11 tx/s` total; `5,423.62 tx/s` own-fleet; `1,048` external excluded)**, with **`5,713.18 tx/s`** peak minute and **`6,132.00 tx/s`** peak 10 s bucket. `99.51%` of blue blocks (`2,437 / 2,449`) were packed to `>= 99%` of the `500,000` compute mass limit (`869 / 869` txs/block median, `499,675 / 500,000 = 99.94%`).
   - *Decomposition of the `+441.40 tx/s` gain (Run 1 → Run 2):* Roughly half (`~+218 tx/s`) came from higher unique-tx density per blue block (`636.93 -> 664.82` at Run 1's `7.8278 BPS`), and roughly half (`~+214 tx/s`, plus `~+9 tx/s` interaction) came from higher observed blue-block rate (`7.8278 -> 8.1633 BPS`). Because shard/pipeline settings also changed between runs, Run 1 vs. Run 2 is a multi-factor upgrade rather than an isolated depth-only A/B.
3. **Apples-to-Apples Standard P2PK Benchmark (`W3-P2PK-180s-Depth1`, `1,624` Compute Mass):**
   - Keeping P2PK strictly separated from P2SH for apples-to-apples comparison against Wave 2 `Tune-6` (`2,589.07 tx/s`, `10.19%` dup): pure depth-0 `maxChainDepth = 1` with `~20,000` average uniform-`25x` mempool cut parallel-block duplicate share to a new low of **`8.88%`** (`-1.31 pp` vs. Wave 2's `10.19%`), increasing unique P2PK density per blue block from `274.17` to **`277.66`** (`+1.27%`). Raw 3-minute throughput was **`2,466.59 tx/s`** (`2,463.61 tx/s` own-fleet; `3,037.40 tx/s` peak 10 s), lower solely due to normal PoW variance in blue-block rate (`8.8833 BPS` vs. `9.4433 BPS` in Wave 2 `Tune-6`).
4. **Scored-Run Reliability & Sub-Second Priority Canaries Under `5,427 tx/s` Load:**
   - Across all three scored Wave 3 runs combined, our fleet submitted **`3,020,590`** worker transactions (+ `1,258` canary probes) with **`0` rejections**, **`0` unmined transactions**, **`0` `kaspad` crashes**, **`0` reorgs**, **`0` red blocks**, and **`0`-field dual-node Evidence A diff**. *(Note: one pre-run launch at `00:58:42–01:01:42` CET was aborted before scoring after sequential remote dispatch caused the desktop and Mini PC hosts to miss `startAtMs` with `0` submits; switching to simultaneous background launch eliminated start skew for all three scored runs.)*
   - During the 5-minute `5,427.11 tx/s` P2SH run, all `567` standard P2PK canary probes confirmed (`100%`, `0` skips): `canary_25x` confirmed at **`0.704 s` p50 / `2.53 s` p99**, `canary_5x` at `3.95 s` p50 / `29.81 s` p99, and `canary_1x` at `92.69 s` p50 / `294.69 s` p99.

---

## 2. Phase 3A — Transaction Mass, Sig-Ops & Storage-Mass Audit

| Transaction Shape (1-in/1-out, `v0`) | `sig_op_count` | Est. Serialized Size | `compute_mass` | Normalized `transient_mass` (`×0.5`) | Effective Mass / Tx | Max Txs / `500k` Block | Analytical Storage Mass (Fleet Self-Transfer) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Standard P2PK (`PubKey`, Schnorr) | `1` | `264 B` | `1,624` | `528` | **`1,624`** | `307` | `0` (`10–15 tKAS`, `0.013624 tKAS` fee) |
| **Standard `0`-Sig-Op P2SH (`OP_DATA_2 <id> OP_DROP OP_TRUE`)** | **`0`** | **`205 B`** | **`575`** | **`410`** | **`575`** | **`869`** | `0` (`10–15 tKAS`, `0.003 tKAS` fee) |

- **Storage mass check (KIP-0009):** Both P2PK (`34 B` SPK) and P2SH (`35 B` SPK) satisfy `UTXO_CONST_STORAGE (63 B) + spk_len <= 100 B`, so `plurality = 1`. Under the relaxed 1-in/1-out integer formula `max(0, floor(C / out) - floor(C / in))` with `C = 10^12` sompi, our fleet's actual self-transfer shape (`10–15 tKAS` = `1.0–1.5 × 10^9` sompi paying `0.003–0.013624 tKAS` fee) yields exact integer storage mass `0`, so `compute_mass` binds on every transaction.
- **Live probe result:** Submitted and mined on live TN14 `kaspad v2.3.0-tn14.1` prior to fleet runs; node RPC `getBlocks` confirmed `version = 0`, `sigOpCount = 0`, `sigScriptLen = 6`, and exact mined `computeMass = 575`.

---

## 3. Headline Dual-Node Evidence A v3 Results (All 3 Scored Wave 3 Runs)

*Both the 3-year-old desktop gaming PC and Linux host independently ran `max-tps-evidence-a-v3.cjs` (`getVirtualChainFromBlock`, `deterministic_tail_timestamp_bound`) on every run and matched with **`0`-field diff** across all counts, rates, duplicate shares, and canary percentiles.*

| Run | Tx Shape | Window (CET / UTC+1) | Dur | Total Mined In-Window (`tx/s`) | Own-Fleet In-Window (`tx/s`) | External Excluded (`tx/s`) | Peak Min (`tx/s`) | Peak 10 s (`tx/s`) | Blue BPS | Unique / Blue | Median Txs / Block (`Mass %`) | Blocks `>=99%` | Dup Copy Share |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| **`W3-P2SH-180s`** (depth 3) | P2SH `0`-sigop (`575`) | `01:03:20–01:06:20` | `180 s` | `897,428` (**`4,985.71`**) | `896,792` (**`4,982.18`**) | `636` (`3.53`) | `5,206.52` | `5,615.90` | `7.8278` | `636.93` | `869` (`99.94%`) | `1,397 / 1,409` | `25.81%` |
| **`W3-P2SH-300s-Depth1`** (depth 1, 5m) | **P2SH `0`-sigop (`575`)** | **`01:09:22–01:14:22`** | **`300 s`** | **`1,628,133` (`5,427.11`)** | **`1,627,085` (`5,423.62`)** | `1,048` (`3.49`) | **`5,713.18`** | **`6,132.00`** | `8.1633` | **`664.82`** | **`869` (`99.94%`)** | **`2,437 / 2,449`** | **`23.08%`** |
| **`W3-P2PK-180s-Depth1`** (depth 1) | P2PK Schnorr (`1,624`) | `01:18:37–01:21:37` | `180 s` | `443,986` (**`2,466.59`**) | `443,449` (**`2,463.61`**) | `537` (`2.98`) | `2,484.75` | `3,037.40` | `8.8833` | **`277.66`** | `307` (`99.71%`) | `1,590 / 1,599` | **`8.88%`** |

### Per-Minute Profile of `W3-P2SH-300s-Depth1` (5-Minute Sustained Push)

| Minute | Non-Coinbase Txs Mined | Mined `tx/s` |
| --- | ---: | ---: |
| Minute 1 (`01:09:22–01:10:22`) | `325,480` | `5,424.67` |
| Minute 2 (`01:10:22–01:11:22`) | `341,634` | `5,693.90` |
| Minute 3 (`01:11:22–01:12:22`) | `319,873` | `5,331.22` |
| **Minute 4 (`01:12:22–01:13:22`)** | **`342,791`** | **`5,713.18`** |
| Minute 5 (`01:13:22–01:14:22`) | `298,355` | `4,972.58` |
| **5-Minute Total** | **`1,628,133`** | **`5,427.11`** |

---

## 4. Per-Host Attribution (Standing Rule 22 — Zero Overlap, External Noise Excluded)

### `W3-P2SH-300s-Depth1` (`300 s`, 600 P2SH Workers + 48 P2PK Canary Lanes)

| Sender / Category | Submitted | Rejected | Mined In-Window | Mined In-Tail (`60 s`) | Unmined | In-Window `tx/s` | Share of Own-Fleet |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3-year-old desktop gaming PC (`384` workers, `16` shards) | `1,105,534` | `0` | `1,096,994` | `8,540` | `0` | `3,656.65` | `67.42%` |
| Linux host (`120` workers, `8` shards) | `300,106` | `0` | `297,465` | `2,641` | `0` | `991.55` | `18.28%` |
| Mini PC (`96` workers, `6` shards) | `234,255` | `0` | `232,171` | `2,084` | `0` | `773.90` | `14.27%` |
| Canary lanes (`48` P2PK lanes) | `567` | `0` | `455` | `112` | `0` | `1.52` | `0.03%` |
| **Combined Own-Fleet Total** | **`1,640,462`** | **`0`** | **`1,627,085`** | **`13,377`** | **`0`** | **`5,423.62`** | **`100.00%`** |
| External ambient TN14 (excluded) | — | — | `1,048` | `377` | — | `3.49` | *excluded* |

### `W3-P2PK-180s-Depth1` (`180 s`, 308 P2PK Workers + 48 P2PK Canary Lanes)

| Sender / Category | Submitted | Rejected | Mined In-Window | Mined In-Tail (`60 s`) | Unmined | In-Window `tx/s` | Share of Own-Fleet |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3-year-old desktop gaming PC (`220` workers, `16` shards) | `312,931` | `0` | `299,779` | `13,152` | `0` | `1,665.44` | `67.60%` |
| Linux host (`48` workers, `6` shards) | `81,533` | `0` | `77,934` | `3,599` | `0` | `432.97` | `17.57%` |
| Mini PC (`40` workers, `6` shards) | `68,529` | `0` | `65,561` | `2,968` | `0` | `364.23` | `14.78%` |
| Canary lanes (`48` P2PK lanes) | `347` | `0` | `175` | `172` | `0` | `0.97` | `0.04%` |
| **Combined Own-Fleet Total** | **`463,340`** | **`0`** | **`443,449`** | **`19,891`** | **`0`** | **`2,463.61`** | **`100.00%`*** |
| External ambient TN14 (excluded) | — | — | `537` | `411` | — | `2.98` | *excluded* |

**Rounded host shares sum to `99.99%` (`67.60 + 17.57 + 14.78 + 0.04`) due to 2-decimal rounding of the exact `100.00%` total.*

---

## 5. Core Study Datapoints: Fees, Confirmation Latency, Compute Utilization & Node Stability

### 5.1 Fees (Worker Fleet tKAS Submitted)

| Run | Desktop tKAS | Mini PC tKAS | Linux Host tKAS | Total Worker Fleet tKAS | Avg Fee / Tx (tKAS) | Effective Feerate (sompi/gram) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `W3-P2SH-180s` (`180 s`) | `2,252.2740` | `352.3140` | `148.5180` | `2,753.1060` | `0.003000` | `521.7` |
| **`W3-P2SH-300s-Depth1` (`300 s`)** | **`3,316.6020`** | **`702.7650`** | **`900.3180`** | **`4,919.6850`** | **`0.003000`** | **`521.7`** |
| `W3-P2PK-180s-Depth1` (`180 s`) | `4,263.3719` | `933.6391` | `1,110.8056` | `6,307.8166` | `0.013624` | `838.9` |

*Canary fee schedule note: `max-tps-canary.cjs` submits standard P2PK (`1,624` mass) probes with `priorityFee = 0 / 400,000 / 1,200,000` sompi on top of the `162,400` sompi base fee (`100.0 / 346.3 / 838.9 sompi/g` for the `canary_1x / canary_5x / canary_25x` tier labels). Our `0`-sig-op P2SH flood at `521.7 sompi/g` sits cleanly between `canary_5x` (`346.3 sompi/g`) and `canary_25x` (`838.9 sompi/g`), while cutting per-tx tKAS burn by `78.0%` (`77.98%` exact) relative to `all-25x` P2PK.*

### 5.2 Canary Confirmation Rates & Latency Percentiles (`0` Skips, `100%` Confirmed Across All Runs & Tiers)

| Run | Tier | Probes (Conf %) | Wall `p50` | Wall `p90` | Wall `p95` | Wall `p99` | Wall `max` | DAA `p50` / `p99` |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| **`W3-P2SH-180s`** | `canary_1x` | `115/115` (100%) | `60.34 s` | `133.77 s` | `147.60 s` | `165.92 s` | `169.63 s` | `470 / 1,309` |
| | `canary_5x` | `115/115` (100%) | `3.20 s` | `9.30 s` | `12.37 s` | `16.60 s` | `18.42 s` | `29 / 134` |
| | `canary_25x` | `114/114` (100%) | **`0.541 s`** | `1.29 s` | `1.66 s` | **`2.43 s`** | `2.95 s` | `8 / 22` |
| **`W3-P2SH-300s-Depth1`** | `canary_1x` | `189/189` (100%) | `92.69 s` | `206.22 s` | `247.46 s` | `294.69 s` | `299.14 s` | `749 / 2,418` |
| | `canary_5x` | `189/189` (100%) | `3.95 s` | `14.92 s` | `19.43 s` | `29.81 s` | `41.45 s` | `37 / 262` |
| | `canary_25x` | `189/189` (100%) | **`0.704 s`** | `1.39 s` | `1.67 s` | **`2.53 s`** | `4.30 s` | **`10 / 25`** |
| **`W3-P2PK-180s-Depth1`** | `canary_1x` | `116/116` (100%) | `91.03 s` | `167.33 s` | `176.22 s` | `183.30 s` | `184.98 s` | `822 / 1,647` |
| | `canary_5x` | `116/116` (100%) | `47.46 s` | `127.36 s` | `148.11 s` | `174.25 s` | `184.47 s` | `426 / 1,563` |
| | `canary_25x` | `115/115` (100%) | **`7.35 s`** | `20.29 s` | `25.72 s` | `31.49 s` | `37.01 s` | `68 / 292` |

### 5.3 Multi-Core Compute Utilization & Node Stability (Standing Rules 2 & 13)

| Run | Host (Threads) | CPU Avg / Max | Peak `kaspad` RAM | Mempool Avg / Peak | Post-Drain Mempool (Drain Time) | Min Free Disk | Crashes / Reorgs / Reds |
| --- | --- | ---: | ---: | ---: | --- | ---: | ---: |
| **`W3-P2SH-300s-Depth1`** | Desktop gaming PC (24t) | **`72.2% / 84.0%`** | `7,721 MB` | `12,271 / 13,539` | `0` (`3.02 s`) | `185.10 GB` | `0 / 0 / 0` |
| | Mini PC (12t) | **`87.6% / 97.9%`** | `4,846 MB` | `12,055 / 17,285` | `0` (`3.03 s`) | `108.87 GB` | `0 / 0 / 0` |
| | Linux host (8 vCPU) | **`33.7% / 70.0%`** | `5,688 MB` | `11,125 / 14,706` | `51`* | `70.23 GB` | `0 / 0 / 0` |
| **`W3-P2PK-180s-Depth1`** | Desktop gaming PC (24t) | **`61.8% / 90.6%`** | `7,858 MB` | `20,074 / 20,807` | `0` (`7.05 s`) | `184.68 GB` | `0 / 0 / 0` |
| | Mini PC (12t) | **`78.5% / 96.8%`** | `4,920 MB` | `19,832 / 20,659` | `0` (`6.08 s`) | `108.56 GB` | `0 / 0 / 0` |
| | Linux host (8 vCPU) | **`28.8% / 57.2%`** | `5,573 MB` | `19,681 / 21,501` | `54`* | `69.80 GB` | `0 / 0 / 0` |

**Telemetry notes: (1) During `W3-P2SH-180s` (Run 1), the initial mempool sampler used `getMempoolEntries`, which timed out under `5,000 tx/s` load and logged `0`; switching to lightweight `rpc.getInfo().mempoolSize` before Runs 2 and 3 captured exact mempool depth with zero added RPC load. (2) The Linux host held ~`51–54` pre-existing low-fee external ambient entries in its mempool before and after Runs 2 and 3, so its `postDrainMempool` stabilized at that exact ambient baseline while Desktop and Mini drained to `0` in `3.02–7.05 s`.*

---

## 6. Physics & Engineering Observations (No Upper Bound Claimed)

1. **Block Packing Saturated at `99.94%`:** During `W3-P2SH-300s-Depth1`, `2,437 / 2,449` blue blocks (`99.51%`) were filled to `>= 99%` of the `500,000` compute mass limit (`869 / 869` transactions/block median, `7,055.48` total copies/s).
2. **Parallel-Block Duplicate Share Scales With `k / N`:** Expanding the depth-0 ready frontier `N` reduced duplicate share on `0`-sig-op P2SH from `25.81%` to `23.08%` and on P2PK from `10.19%` (Wave 2) to `8.88%`.
3. **Observed Blue-Block Rate Under `5,427 tx/s` Load:** During the two P2SH runs (`869` txs/block, `~178 KB`/block body), observed blue-block rate was `7.83–8.16 BPS` (vs. `8.88 BPS` under P2PK and `9.51 BPS` quiet baseline), with `0` red blocks and `0` reorgs — an important propagation/validation datapoint for developer guidance.
4. **No upper bound claimed & remaining untried levers:** All figures above reflect the highest verified rates observed under this specific 3-host setup and tooling. Both Grok Bot and Grok Build note remaining untried levers for future tuning: expanding the depth-0 P2SH ready set beyond `14,400` UTXOs (e.g., `30,000–50,000` UTXOs) or peer-disjoint submission to pull `23.08%` duplicate share closer to P2PK's `8.88%`, and tapping remaining CPU headroom on the Linux host (`33.7%` avg) and desktop gaming PC (`72.2%` avg).

---

## 7. Round 11 Adversarial Cross-Audit Note (Grok Build ↔ Grok Bot)

- **Auditor:** Local Grok Build CLI on the desktop gaming PC, inspecting all three dual-node Evidence A v3 JSON pairs and all nine host compact summaries against the draft report.
- **Verdict:** **`GO-WITH-ERRATUM`** — all headline counts, rates (`4,985.71`, `5,427.11`, `2,466.59 tx/s`), peak 10 s buckets (`5,615.9`, `6,132.0`, `3,037.4 tx/s`), dual-node `0`-field diffs, `0`-sig-op P2SH `compute_mass = 575` / `869 txs/block` math, fees, canary percentiles, and rule compliance (Rules 8, 15, 22, 24) matched the raw JSONs exactly.
- **Errata caught and fixed prior to commit:** (1) Corrected Run 3 P2PK UTXO count from `20,226` to exact `21,000`; (2) added rounding footnote for Run 3 host shares summing to `99.99%`; (3) tightened storage-mass proof to our fleet's exact self-transfer formula (`0` integer storage mass); (4) documented exact `max-tps-canary.cjs` `priorityFee` math (`100.0 / 346.3 / 838.9 sompi/g`); (5) decomposed the Run 1 → Run 2 `+441.40 tx/s` gain into density (`~+218 tx/s`), BPS (`~+214 tx/s`), and topology changes; (6) replaced "Full Multi-Core Saturation" with "Multi-Core Compute Scaling" reflecting remaining Linux/desktop headroom; (7) disclosed the pre-run aborted launch at `00:58:42–01:01:42` CET.
