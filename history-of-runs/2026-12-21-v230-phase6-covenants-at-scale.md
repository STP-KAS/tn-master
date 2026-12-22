> [tn-master](../README.md) · [history-of-runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-10 only; tKAS has no value.

# `kaspad v2.3.0` Phase 6: Covenants & Bulk Data at Scale (21 Dec 2026, run with Grok Bot)

These runs were executed with **Grok Bot** (distinct from Grok Build) on our Windows 11 Pro desk host (24-thread Intel i7, 31.7 GB RAM) targeting our local TN10 `kaspad v2.3.0` node (9 peers; mini PC not participating in Phase 6). Times are Brussels local time.

**Measurement rule (Evidence A):** Every tx/s and MB/s figure below is counted directly from our desk `kaspad v2.3.0` node's blocks via `getVirtualChainFromBlock` (`includeAcceptedTransactionIds: true`). We report both **total network mined non-coinbase tx/s** and **exact our-rail mined tx/s** (via txid intersection). Local RPC `submitTransaction` acceptance is never used to declare throughput. Not Pulse's count ([METRICS.md](../METRICS.md)).

**Terminology:** Simultaneous mixed workloads are called **rails** (`bulk_32kb`, `argent`, `ksd_swap`, `tictactoe`, `ksd_mint`, `agenc`); **families** refers strictly to SilverScript covenant families.

---

## Phase 6A — Individual Rail Ceilings at Scale (`20:21:08`–`21:03:09`, [Finding 256](../FINDINGS.md#finding-256--tn10-v230-phase-6a-individual-rail-ceilings-at-scale-32-kb-bulk-packing-sweet-spot-1501-mbs-covenants-up-to-116189-txs-mined--kip-9-storage-mass-cliff-2026-12-21-evidence-a--run-with-grok-bot))

### 1. Bulk Data / L1 Packing (`KOC2` Payloads, 96 Parallel Slots, 60 s Each, 200 sompi/g)

| Payload Size | Mass / Tx | Submitted / Mined (Our Rail) | Rejects | Mined Our-Rail tx/s | Mined Total Non-CB tx/s | **Mined MB/s** | Total Mined MB | p50 / p95 Latency | Peak / End Mempool | `500k g` Block Packing |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `16 KB` | `34,458 g` | `5,142 / 5,142` | `0` | `83.96 tx/s` | `97.65 tx/s` | `1.312 MB/s` | `80.34 MB` | `1,094 / 1,940 ms` | `102 / 6` | 14/block (`96.5%` fill, `4.9%` header overhead) |
| **`32 KB`** | `67,226 g` | `3,008 / 3,008` | `0` | `48.02 tx/s` | `61.67 tx/s` | **`1.501 MB/s`** | `94.00 MB` | `1,838 / 3,704 ms` | `178 / 7` | **7/block (`94.1%` fill — L1 sweet spot)** |
| `64 KB` | `132,762 g` | `1,467 / 1,467` | `0` | `22.98 tx/s` | `36.96 tx/s` | `1.437 MB/s` | `91.69 MB` | `3,373 / 9,227 ms` | `199 / 17` | 3/block (`79.7%` fill — `20.3%` wasted) |
| `128 KB` | `263,834 g` | `629 / 629` | `0` | `8.86 tx/s` | `22.52 tx/s` | `1.108 MB/s` | `78.63 MB` | `7,820 / 25,031 ms` | `244 / 1` | **1/block (`52.8%` fill — `47.2%` wasted)** |

- **Takeaway:** On `kaspad v2.3.0` (`mass = 1,690 + 2 * payloadBytes`, `500,000 g` block mass cap), **`32 KB` is the L1 bulk-data packing sweet spot** (`1.501 MB/s` mined). At `128 KB` (`263,834 g`), only one transaction fits per block, wasting `47.2%` of block mass, cutting mined bandwidth by `26%`, and inflating p95 latency `6.8x` (`3.7 s -> 25.0 s`).

### 2. Covenant Rails at True Saturation (8-Worker Node.js Engine, 200 sompi/g, 90 s Windows)

| Rail (Contract, Script Size) | Config (Workers × Lanes, Pipe) | Mass / Tx | Mined (Our Rail) | Rejects | **Mined Our-Rail tx/s** | Mined Total Non-CB tx/s | p50 / p95 Latency | Peak / End Mempool | Bottleneck Observed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Argent** (`ArgentTicket.sil`, `224 B`) | `1×960`, pipe `1` (`5 tKAS`) | `6,441 g` | `80,533` | `0` | `877.51 tx/s` | `891.57 tx/s` | `927 / 1,736 ms` | `962 / 0` | Single-process wait + KIP-9 on 5 tKAS |
| **Argent** (`ArgentTicket.sil`, `224 B`) | **`8×300 = 2,400`**, pipe `1` (`10 tKAS`) | `3,007 g` | `113,751` | `0` | **`1,161.89 tx/s`** | **`1,199.71 tx/s`** | `1,705 / 3,817 ms` | `2,595 / 0` | **Peak 1-in/1-out covenant ceiling (`~697k/10m`)** |
| **Argent** (`ArgentTicket.sil`, `224 B`) | `8×300 = 2,400`, pipe `5` (`10 tKAS`) | `3,007 g` | `93,305` | `0` | `797.29 tx/s`* | `832.62 tx/s`* | `10,828 / 27,930 ms` | `12,081 / 0` | Deep mempool chaining overhead (*117 s span incl. 27 s teardown; active 90 s ≈ `1,037 tx/s`) |
| **Kaspa Dollar Swaps** (`AmmPool.sil`, `281 B`) | `1×480`, pipe `1` (`10 tKAS`) | `3,264 g` | `41,747` | `0` | `458.02 tx/s` | `472.04 tx/s` | `899 / 1,824 ms` | `488 / 0` | Client-wait capped (`480` lanes) |
| **Kaspa Dollar Swaps** (`AmmPool.sil`, `281 B`) | `8×300 = 2,400`, pipe `1` (`10 tKAS`) | `2,971 g` | `68,015` | `0` | `689.09 tx/s` | `727.03 tx/s` | `2,574 / 7,646 ms` | `2,400 / 0` | Client-wait capped at `2,400 / 3.5 s` |
| **Kaspa Dollar Swaps** (`AmmPool.sil`, `281 B`) | **`8×300 = 2,400`**, pipe `4` (`10 tKAS`) | `2,971 g` | `73,888`** | `0` | **`820.70 tx/s`** | **`833.51 tx/s`** | `10,140 / 20,787 ms` | `9,502 / 0` | **True L1 saturation for 2-in/2-out AMM swaps (`~492k/10m`)** |
| **Tic-Tac-Toe** (`CovTTT`, `1,806 B`) | `1×480`, pipe `1` (`25 tKAS`) | `2,505–3,012 g` | `44,571` | `0` | `488.27 tx/s` | `503.08 tx/s` | `839 / 1,649 ms` | `487 / 0` | Client-wait capped (`480` tables) |
| **Tic-Tac-Toe** (`CovTTT`, `1,806 B`) | `8×360 = 2,880`, pipe `1` (`3 tKAS`) | `10,048 g` | `63,124` | `8` (timeout) | `658.47 tx/s` | `674.63 tx/s` | `1,792 / 19,852 ms` | `2,880 / 0` | **KIP-9 storage-mass cliff on 1–3 tKAS pots (`3.3x` mass inflation)**; `8,434` full games |
| **Tic-Tac-Toe** (`CovTTT`, `1,806 B`) | **`8×300 = 2,400`**, pipe `4` (`10 tKAS`) | `3,004 g` | `67,271`** | `0` | **`747.22 tx/s`** | **`761.07 tx/s`** | `8,674 / 26,651 ms` | `9,445 / 1` | **True L1 saturation for 1.8 KB stateful games (`~448k/10m`)**; `10,440` complete games (`116 games/s`) |
| **Agent Escrow** (`AgencKas.sil`, `6,271 B`) | **`8×16 = 128`**, pipe `1` (10 cycles/lane) | `7,251–167,785 g` | `5,120` | `0` | **`56.88 tx/s`** | `70.47 tx/s` | `695 / 5,208 ms` | `166 / 0` | **KIP-9 storage mass on 6-output `accept()` (`167,785 g` = max 2/block)**; `1,280` complete 4-step lifecycles |
| **Kaspa Dollar CDP Mints** (`Vault.sil`, `12,493 B`) | **`1×96`**, pipe `1` (`3 tKAS` collat) | `211,924 g` mint / `26,417 g` repay | `2,549` | `0` | **`26.86 tx/s`** | `40.79 tx/s` | `1,213 / 12,680 ms` | `111 / 0` | **Hard block-mass ceiling: 12.5 KB script + `0.2 tKAS` note carrier KIP-9 mass = max 2 `mint` txs/block** |

***In `ksd-swap-pipe4-2400` (`83,488` submitted/confirmed) and `tictactoe-pipe4-2400` (`75,552` submitted/confirmed), the end sink was captured at exact `t = 90.03 s` before post-window drain; `100%` of submitted transactions confirmed cleanly (`0` rejects, `endMempool = 0–1`).*

### 3. Key Phase 6A Takeaways & Honest Caveats
- **KIP-9 storage mass is the largest hidden throughput constraint on L1 covenants:** Small covenant outputs (`0.2–3 tKAS`) inflate transaction mass `3.3x–80x` (`CovTTT` jumped from `3,004 g` to `10,048 g` on `1–3 tKAS` pots; `AgencKas` `accept()` hit `5,026,099 g` and was rejected at `0.5 tKAS` reward until raised to `10 tKAS` -> `167,785 g`; `Vault.sil` `mint()` hits `211,924 g` on its `0.2 tKAS` note carrier, capping CDP mints at `26.86 tx/s` vs `820.70 tx/s` for `AmmPool` swaps).
- **Wide independent lanes outperform deep mempool chaining:** On `ArgentTicket`, `2,400` wide unchained lanes (`pipe = 1`) mined `1,161.89 tx/s` at `1,705 ms` p50, whereas `pipe = 5` (`peakMempool = 12,081`) dropped active mined throughput to `~1,037 tx/s` and raised p50 latency `6.3x` to `10.8 s`.
- **Node health:** Same `kaspad` PID throughout (`0` crashes), `C:` free `247.70 -> 243.09 GB`, RAM free `12.30 -> 9.99 GB`, `kaspad` working set `3,485.7 -> 6,223.2 MB`.
- **Caveats:** Single Windows desk node (skips multi-hop P2P relay delay; local RPC/template assembly can cap before global P2P limits); `agenc-max-128` completed all `1,280` pre-split lifecycles before the `90 s` mark, so its `56.88 tx/s` window average reflects `accept()` saturation during the active burst plus an idle tail.

---

## Phase 6B — 10-Minute Sustained All-6-Rails & Multi-Rail Fee-Market Wars *(Completed)*

**Windows (Brussels local time):** `6B-1` `21:33:24`–`21:43:25` (`600.55 s`), `6B-2` `21:24:59`–`21:27:59` (`180.68 s`), `6B-3` `21:29:00`–`21:32:01` (`180.59 s`). **Runner:** Grok Bot. **Engine:** 9 parallel Node.js workers driving all 6 rails simultaneously with zero P2PK noise (`bulk_32kb` 32 slots; `argent` 600 lanes `pipe=1`; `ksd_swap` 600 pools `pipe=2`; `tictactoe` 600 tables `pipe=2`; `ksd_mint` 24 vaults; `agenc` 16 lanes).

Because `CovTTT` and `ArgentTicket` both enforce an on-chain `maxFee = 0.05 tKAS` guard (`5,000,000 sompi`), our fee-war tiers used **High `1,500 sompi/g`** (`3,004 × 1,500 = 4.51M <= 5M`), **Mid `500 sompi/g`**, and **Low `100 sompi/g`** — a clean 15× High/Low spread across all 6 rails without recompiling contracts.

### 6B-1 — 10-Minute Sustained All-6-Rails Run (Equal `200 sompi/g`)

- **Total mined non-coinbase (Evidence A, our desk node, not Pulse's count):** **`386,743` txs (`643.99 tx/s`)** over `600.55 s` (`3,007` virtual-chain blue blocks, `5,738` DAA span); **our mined:** **`378,815` txs (`630.78 tx/s`)** with **`0` rejects** across all 6 rails.
- **Total mined mass/s:** **`3.525M g/s`** (phase-6A average mass) / **`3.556M g/s`** (exact fee-derived mass) = **`70.5%–71.1%` of the `5.0M g/s` 10 BPS theoretical block-mass ceiling**, leaving **`~1.44–1.47M g/s` (`~29%`)** of L1 block-mass headroom before saturation.
- **Miner fee revenue:** `4,289.74 tKAS` total (**`428.58 tKAS/min`**). Mempool peaked at `3,072` and drained to `6` at stop.

| Rail | Fee (`sompi/g`) | Mined txs | Mined tx/s | Est. mass/s | Rejects | p50 (ms) | p95 (ms) | Max (ms) | Fees paid (tKAS) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `bulk_32kb` (32 KB) | 200 | 9,438 | 15.72 | 1.056M g/s | 0 | 1,787 | 4,278 | 10,904 | 1,270.17 |
| `argent` (`ArgentTicket`) | 200 | 195,125 | 324.91 | 0.977M g/s | 0 | 1,622 | 3,794 | 13,139 | 1,174.71 |
| `ksd_swap` (`AmmPool`) | 200 | 81,733 | 136.10 | 0.404M g/s | 0 | 7,336 | 19,900 | 54,501 | 491.81 |
| `tictactoe` (`CovTTT`) | 200 | 88,541 | 147.43 | 0.443M g/s | 0 | 6,060 | 18,381 | 57,112 | 511.67 |
| `ksd_mint` (`Vault.sil`) | 200 | 2,698 | 4.49 | 0.535M g/s | 0 | 3,232 | 17,160 | 49,883 | 650.66 |
| `agenc` (`AgencKas`) | 200 | 1,280 | 2.13 | 0.109M g/s | 0 | 1,006 | 3,683 | 12,311 | 190.72 |
| **Total (our 6 rails)** | **200** | **378,815** | **630.78** | **3.525–3.556M g/s (70.5–71.1%)** | **0** | — | — | — | **4,289.74** |

#### 6B-1 Per-Minute Stability Trajectory (Zero Degradation Across 10 Minutes)

| Minute | Time (Brussels) | Mined total (tx/s) | Blue blocks | Mempool | `kaspad` WS (MB) | Free RAM (GB) | `C:` free (GB) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | 21:34:25 | 552.77 | 306 | 2,978 | 5,261.7 | 9.67 | 242.00 |
| 2 | 21:35:25 | 607.25 | 311 | 2,831 | 5,290.2 | 9.65 | 241.98 |
| 3 | 21:36:25 | 655.87 | 284 | 2,898 | 5,298.9 | 10.31 | 241.95 |
| 4 | 21:37:25 | 666.13 | 294 | 2,935 | 5,341.1 | 9.63 | 241.89 |
| 5 | 21:38:25 | 647.32 | 297 | 2,810 | 5,325.9 | 9.60 | 241.90 |
| 6 | 21:39:25 | 640.30 | 282 | 2,895 | 5,263.6 | 9.59 | 241.85 |
| 7 | 21:40:25 | 676.60 | 316 | 2,846 | 5,223.9 | 9.60 | 241.82 |
| 8 | 21:41:25 | 634.03 | 295 | 2,760 | 5,306.8 | 9.47 | 241.75 |
| 9 | 21:42:25 | 687.67 | 313 | 2,895 | 5,334.8 | 9.48 | 273.59 |
| 10 | 21:43:25 | 665.27 | 303 | 2,873 | 5,352.9 | 8.47 | 273.56 |

Throughput showed **no degradation** (minutes 7–10 averaged `665.9 tx/s`, higher than minutes 1–4 at `620.5 tx/s`), mempool stayed flat at `2,760–2,978`, `kaspad` working set stayed flat at `5,224–5,353 MB`, and live pruning reclaimed `+31.8 GB` on `C:` during minute 9 without interrupting mining or RPC.

### 6B-2 & 6B-3 — Multi-Rail Fee-Market Wars (A vs Inverted B, `180 s` each)

- **6B-2 (Fee War A — DeFi priority):** `98,643` total mined (`545.95 tx/s`; `98,179` ours = `543.39 tx/s`), **`2.927–2.932M g/s` (`58.5%–58.6%` of `5.0M g/s`)**, miner fees **`7,314.60 tKAS` (`2,429.02 tKAS/min`)**, peak mempool `4,024`, end mempool `1`.
- **6B-3 (Fee War B — Inverted Gaming/Argent/Bulk priority):** `123,441` total mined (`683.56 tx/s`; `123,168` ours = `682.05 tx/s`), **`3.341–3.363M g/s` (`66.8%–67.3%` of `5.0M g/s`)**, miner fees **`9,055.31 tKAS` (`3,008.66 tKAS/min`)**, peak mempool `3,755`, end mempool `0`.

| Rail | 6B-2 Tier (`sompi/g`) | 6B-2 Mined (tx/s) | 6B-2 p50 / p95 (ms) | 6B-3 Tier (`sompi/g`) | 6B-3 Mined (tx/s) | 6B-3 p50 / p95 (ms) |
|---|---:|---:|---|---:|---:|---|
| `ksd_swap` | **1,500 (High)** | 78,471 (**434.31**) | 2,362 / 5,646 | 100 (Low) | 0 (**0.00**) | — (priced out) |
| `ksd_mint` | **1,500 (High)** | 1,920 (**10.63**) | 1,617 / 5,288 | 100 (Low) | 2 (**0.01**) | — (priced out) |
| `argent` | 500 (Mid) | 17,294 (95.72) | 4,543 / 16,531 | **1,500 (High)** | 71,590 (**396.43**) | 1,386 / 2,715 |
| `agenc` | 500 (Mid) | 261 (1.44) | 5,384 / 39,225 | 100 (Low) | 46 (**0.25**) | 19,507 / 113,664 |
| `tictactoe` | 100 (Low) | 219 (**1.21**) | — (priced out) | **1,500 (High)** | 47,876 (**265.12**) | 3,405 / 9,397 |
| `bulk_32kb` | 100 (Low) | 14 (**0.08**) | 39,314 / 100,927 | **1,500 (High)** | 3,654 (**20.23**) | 1,476 / 2,890 |

**Takeaway:** Inverting the `sompi/g` tiers produced a **complete priority flip** — High-tier share moved from `81.9%` of mined txs (`87.3%` of mass) in 6B-2 (with Mid taking `17.9%` and Low `0.24%`) to **`99.96%` of mined txs (`99.6%` of mass)** in 6B-3, proving that mass-normalized feerate (`sompi/g`) — not script type, covenant complexity, payload size, or lane count — governs L1 inclusion. Desk `kaspad` kept the same PID throughout (`0` crashes; post-run WS `5,432 MB`, free RAM `9.41 GB`, `C:` free `273.56 GB`).

## Phase 6B-Scale — Multi-Rail Ceiling Probes & 3×20-Minute Repeatability *(Completed)*

**Windows (Brussels local time):** `6B-probe1` `21:52:14`–`21:54:45` (`150.54 s`), `6B-probe2` `21:56:33`–`21:59:04` (`150.61 s`), `6B-20m-R1` `22:06:57`–`22:26:57` (`1,200.55 s`), `6B-20m-R2` `22:34:42`–`22:54:42` (`1,200.51 s`), `6B-20m-R3` `23:03:38`–`23:23:38` (`1,200.52 s`). **Runner:** Grok Bot. **Counting:** Live per-minute pruning-safe `getVirtualChainFromBlock` (`includeAcceptedTransactionIds: true`) on our desk `kaspad v2.3.0` (Evidence A; not Pulse's count; mini PC not participating). **Safety tripwire:** `RAM_free < 2.0 GB` or `C:_free < 40 GB` (never triggered).

### 1. Multi-Rail Ceiling Probes (Closing the Remaining L1 Block-Mass Headroom)

All runs below used equal `200 sompi/g` across all 6 rails simultaneously (`pipe = 1` on the scaled probes to avoid mempool-chaining latency penalties):

| Run | Workers / Lanes | Duration | Mined total non-CB (tx/s) | Our 6 rails (tx/s) | Est. mined mass/s (% of 5.0M) | Fee-derived mass/s (% of 5.0M) | Peak / End mempool | `argent` / `ksd_swap` p50 | Fees (tKAS/min) | Node rejects |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| `6B-1` (baseline) | 9 / 1,872 | 600.55 s | 643.99 | 630.78 | 3.525M g/s (70.5%) | 3.556M g/s (71.1%) | 3,072 / 6 | 1,622 / 7,336 ms | 428.58 | 0 |
| `6B-probe1` | 14 / 2,816 | 150.54 s | 556.39 | 543.95 | 3.851M g/s (77.0%) | 4.243M g/s (84.9%) | 2,911 / 7 | 2,270 / 7,112 ms | 522.00 | 0 |
| **`6B-probe2`** | **18 / 3,744** | **150.61 s** | **598.57** | **586.32** | **3.988M g/s (79.8%)** | **4.316M g/s (86.3%)** | **3,883 / 0** | **2,652 / 8,771 ms** | **534.06** | **0** |

**Saturation knee finding:** Scaling concurrency `+33%` from `14` workers (`2,816` lanes) to `18` workers (`3,744` lanes) lifted mined mass/s by only `+3.6%` (`3.851M -> 3.988M g/s` est; `4.243M -> 4.316M g/s` fee-derived) while raising mempool depth `+33%` (`2,911 -> 3,883`). That confirms the **true simultaneous 6-rail L1 DAG saturation knee at `~3.9–4.0M g/s` consensus mass (`~4.2–4.4M g/s` fee-derived, `~80%–87%` of the `5.0M g/s` 10 BPS ceiling)**. The remaining `~13%–20%` below `5.0M g/s` reflects DAG parallel-block overlap plus heavy-covenant bin-packing fragmentation (`Vault.sil` `212k g`, `AgencKas` `168k g`, `32 KB` bulk `67k g`).

### 2. Three Consecutive 20-Minute Sustained Runs (`6B-20m-R1`, `R2`, `R3`)

Locked-in **18-worker, 3,744-lane** config at equal `200 sompi/g` (`bulk_32kb` 64 slots; `argent` 1,200 lanes; `ksd_swap` 1,200 pools; `tictactoe` 1,200 tables; `ksd_mint` 48 vaults; `agenc` 32 lanes × 160 cycles):

| Metric | `6B-20m-R1` (unperturbed) | `6B-20m-R2` (ext. TN10 burst min 8–11) | `6B-20m-R3` (unperturbed) | `R1` vs `R3` variance |
|---|---:|---:|---:|---:|
| Window (Brussels) | `22:06:57`–`22:26:57` | `22:34:42`–`22:54:42` | `23:03:38`–`23:23:38` | — |
| Duration / Blue blocks / DAA | `1,200.55 s` / `6,005` / `11,234` | `1,200.51 s` / `5,963` / `11,147` | `1,200.52 s` / `6,321` / `11,800` | — |
| **Mined total non-CB** | **711,904 (`592.98 tx/s`)** | 619,972 (`516.43 tx/s`) | **736,363 (`613.37 tx/s`)** | **`+3.44%`** |
| **Our 6 rails mined** | **694,972 (`578.88 tx/s`)** | 596,277 (`496.69 tx/s`) | **719,925 (`599.68 tx/s`)** | **`+3.59%`** |
| **Est. mined mass/s (% of 5.0M)** | **`3.862M g/s` (`77.24%`)** | `3.207M g/s` (`64.14%`) | **`4.024M g/s` (`80.48%`)** | **`+4.19%`** |
| **Fee-derived mass/s (% of 5.0M)** | **`4.191M g/s` (`83.82%`)** | `3.495M g/s` (`69.90%`) | **`4.364M g/s` (`87.28%`)** | **`+4.12%`** |
| Peak / End mempool | `3,966` / `0` | `9,100` (ext. spike) / `0` | `4,009` / `0` | `+1.08%` |
| Miner fees paid | `10,103.29 tKAS` (`504.93/min`) | `8,424.50 tKAS` (`421.05/min`) | `10,517.72 tKAS` (`525.66/min`) | `+4.11%` |
| Node / consensus rejects | **0** (`8` client 120s timeouts on `ksd_mint`) | **0** (`121` client 120s timeouts during burst) | **0** (`2` client 120s timeouts on `ksd_mint`) | — |
| End `kaspad` WS / Free RAM / `C:` | `4,910 MB` / `7.74 GB` / `272.37 GB` | `4,919 MB` / `9.73 GB` / `271.59 GB` | `4,493 MB` / `10.86 GB` / `270.63 GB` | `0` crashes |

#### Per-Rail Breakdown Across `R1`, `R2`, and `R3` (1,200 s Each)

| Rail | `R1` Mined (tx/s) | `R1` p50 / p95 (ms) | `R2` Mined (tx/s) | `R2` p50 / p95 (ms) | `R3` Mined (tx/s) | `R3` p50 / p95 (ms) |
|---|---:|---|---:|---|---:|---|
| `bulk_32kb` (32 KB) | 19,422 (16.18, 606.9 MB) | 3,097 / 9,893 | 16,491 (13.74, 515.3 MB) | 3,200 / 12,286 | 19,991 (16.65, 624.7 MB) | 2,979 / 9,730 |
| `argent` (`ArgentTicket`) | 420,916 (350.60) | 2,713 / 8,373 | 365,682 (304.61) | 2,804 / 10,180 | 435,786 (363.00) | 2,637 / 8,088 |
| `ksd_swap` (`AmmPool`) | 111,749 (93.08) | 9,196 / 36,111 | 96,264 (80.19) | 9,471 / 42,448 | 116,004 (96.63) | 8,842 / 34,995 |
| `tictactoe` (`CovTTT`) | 121,315 (101.05) | 8,211 / 34,268 | 100,158 (83.43) | 8,580 / 40,480 | 125,536 (104.57) | 7,964 / 33,210 |
| `ksd_mint` (`Vault.sil`) | 3,897 (3.25) | 7,227 / 46,624 | 2,207 (1.84) | 7,706 / 55,492 | 4,381 (3.65) | 7,006 / 43,747 |
| `agenc` (`AgencKas`) | 17,673 (14.72) | 1,322 / 7,109 | 15,475 (12.89) | 1,324 / 8,100 | 18,227 (15.18) | 1,251 / 7,027 |

**Key repeatability & resilience takeaways:**
- **Repeatability proven within `5%`:** Unperturbed 20-minute runs `R1` and `R3` matched within `+3.44%` total tx/s (`592.98` vs `613.37 tx/s`), `+4.19%` est. mined mass/s (`3.862M` vs `4.024M g/s`), and `+1.08%` peak mempool (`3,966` vs `4,009`), with zero per-minute throughput drift across all 20 minutes.
- **Bonus live-testnet resilience in `R2`:** Minutes 1–7 tracked `R1` (`565–597 tx/s`). During minutes 8–11, an external TN10 traffic burst pushed mempool to `9,100` (`~5,356` external txs above our `3,744`-lane ceiling), temporarily dipping mined throughput to `177–285 tx/s` and causing `121` client-side 120 s confirmation timeouts (`87` `tictactoe`, `34` `ksd_mint`). Once the external burst cleared in minute 12, our node and workers self-recovered without restart to **`564–646 tx/s`** (avg `618.6 tx/s`) across minutes 13–20.
- **Combined 60-minute cumulative load (`R1 + R2 + R3`):** **`2,068,239` mined non-coinbase txs (`2,011,174` ours)** including `1.747 GB` of `32 KB` payloads, `1,222,384` `ArgentTicket` transfers, `324,017` `AmmPool` swaps, `347,009` `CovTTT` moves/claims, `10,485` `Vault.sil` CDP mints/repays, and `51,375` `AgencKas` escrow steps — same `kaspad` PID throughout, `0` crashes, `0` node/consensus rejects, post-run `kaspad` WS `4,507 MB`, free RAM `11.16 GB`, `C:` free `270.63 GB`.

### 3. Phase 6C — 3-Hour Hold Budget & Readiness Calculation *(Ready to Launch)*

- **Target:** Hold all 6 rails plus **`~800 tx/s` average P2PK congestion** on top for **3 continuous hours (`10,800 s`)**.
- **L1 physics note:** All 6 rails alone already saturate `~3.86–4.02M g/s` (`77%–80%` est / `84%–87%` fee-derived). Layering `~800 tx/s` P2PK (`~1.6M g/s` at `~2,000 g/tx`) drives total offered load to **`~5.5–5.6M g/s` (`>110%` of the `5.0M g/s` 10 BPS ceiling)**, turning Phase 6C into a genuine 3-hour continuous L1 fee-market & congestion hold.
- **3-hour tKAS fee budget:**
  - All 6 rails at `200 sompi/g` (`505–526 tKAS/min`): **`~91,000–95,000 tKAS`**.
  - `~800 tx/s` P2PK (`~8.64M` txs over 3 hours): **`~17,300 tKAS`** at `100 sompi/g` background tier, **`~34,600 tKAS`** at `200 sompi/g` equal tier, or **`~86,400 tKAS`** at `500 sompi/g` aggressive tier.
  - **Total 3-hour fee burn:** **`~112,000–181,000 tKAS`** (vs `>2,500,000 tKAS` available in our TN10 desk/treasury wallets — `>13×` margin).
- **Host RAM, disk & pruning safety:**
  - Unpruned disk growth across 60 min of saturated load was `273.35 -> 270.63 GB` (**`-2.72 GB/hr`**). Worst-case 3-hour unpruned growth is `~8.2–12 GB`, leaving **`>258 GB` free on `C:`** (`>6×` above our `40 GB` hard safety tripwire), with live pruning already proven to reclaim `+31.8 GB` mid-run.
  - `kaspad` WS stayed flat/declining (`4.49–5.44 GB`) with `11.16 GB` free RAM (`>5×` above our `2.0 GB` tripwire).
  - Live per-minute `getVirtualChainFromBlock` counting is already proven across `R1`–`R3` and will stream per-minute counts to disk during the 3-hour hold to keep client RAM bounded and eliminate pruning risk.

## Phase 6C — 3-Hour Sustained All-6-Rails + `~800 tx/s` P2PK Congestion Hold *(Completed)*

**Windows (Brussels local time):** Pre-flight calibration `2026-12-21 23:39:45`–`23:44:46` (`300.56 s`); 3-hour sustained hold `2026-12-21 23:46:29`–`2026-12-22 02:46:29` (`10,800.55 s`, `180/180` min). **Runner:** Grok Bot (distinct from Grok Build). **Setup:** Windows 11 Pro desk host (24-thread Intel i7, 31.7 GB RAM), local TN10 `kaspad v2.3.0` node (mini PC online but not participating), 13 parallel Node.js workers (4× paced `p2pk` @ `220 sompi/g` targeting `~800 tx/s` + 9 workers across all 6 covenant/bulk rails @ `200 sompi/g`, `pipe = 1`, infinite self-recycling `agenc` batches, O(1) streaming txid attribution, live per-minute JSON checkpointing). **Evidence A:** Live per-minute pruning-safe `getVirtualChainFromBlock` (`includeAcceptedTransactionIds: true`) on our own desk `kaspad v2.3.0` (not Pulse's count). **Safety tripwires:** `RAM_free < 2.0 GB`, `C:_free < 40 GB`, or loss of sync (never triggered).

### 1. Mandatory 5-Minute Pre-Flight Calibration (`phase6c-preflight`)

Before committing to a 3-hour run, we ran a mandatory 5-minute (`300 s`) pre-flight. A first dry attempt caught two client-side bugs immediately: (a) a recursive `pushLat` wrapper bug in the new worker script that threw a call-stack error on synchronous latency recording, and (b) KIP-9 storage-mass overflow on 10-cycle `agenc` chip-refill transactions (fixed by switching dynamic refills to 1-cycle batches with self-recycling outputs). After both fixes, the clean 5-minute pre-flight (`23:39:45`–`23:44:46`, `300.56 s`, `1,566` blue blocks) passed all 5 criteria with **`0` rejects across all 7 rails**:

- **Mined total non-CB:** `361,796` txs (**`1,203.73 tx/s`**); **P2PK:** `241,908` (**`804.85 tx/s`**, p50 `1,391 ms`, p95 `3,219 ms`); **all 6 rails:** `114,205` (**`379.97 tx/s`**).
- **Mined mass/s:** `4.015M g/s` est (`80.31%`) / `4.124M g/s` fee-derived (`82.47%`), flat mempool (`2,661–2,926`, peak `3,349`, end `0`), `518.70 tKAS/min` (`93,366 tKAS` extrapolated over 3 hours).

### 2. 3-Hour Sustained Hold (`phase6c-3h`, `10,800.55 s`, `180/180` min)

- **Total mined non-coinbase (Evidence A, our desk node, not Pulse's count):** **`13,200,761` txs (`1,222.23 tx/s`)** across `55,700` virtual-chain blue blocks (`106,970` DAA span).
- **Our 7 rails mined:** **`13,019,344` txs (`1,205.43 tx/s`)** with **`0` rejects across every single rail**:
  - **P2PK congestion rail (`220 sompi/g`):** **`8,701,484` mined (`805.65 tx/s`)** — hitting the `~800 tx/s` target dead-on over 3 continuous hours.
  - **All 6 covenant & bulk rails (`200 sompi/g`):** **`4,317,860` mined (`399.78 tx/s`)** continuously alongside the `805.65 tx/s` P2PK load.
- **Total mined mass/s:** **`4.109M g/s` est (`82.18%` of `5.0M g/s`) / `4.216M g/s` fee-derived (`84.31%` of `5.0M g/s`)**.
- **Miner fee revenue:** **`94,632.83 tKAS`** total (**`525.71 tKAS/min`**). Mempool stayed flat and bounded all 3 hours (`1,734–3,364` per-minute samples, peak `3,563`, drained to `14` at stop and `0` post-sweep).

| Rail | Fee (`sompi/g`) | Mined txs | Mined tx/s | Est. mass/s | Rejects | p50 (ms) | p95 (ms) | Max (ms) | Fees paid (tKAS) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `p2pk` (1-in/1-out) | 220 | 8,701,484 | **805.65** | 1.640M g/s | 0 | 1,362 | 3,171 | 20,828 | 38,980.65 |
| `bulk_32kb` (32 KB) | 200 | 120,559 | 11.16 (`3.68 GB`) | 0.750M g/s | 0 | 2,269 | 6,893 | 31,452 | 16,213.84 |
| `argent` (`ArgentTicket`) | 200 | 2,553,247 | 236.40 | 0.711M g/s | 0 | 2,087 | 5,944 | 27,999 | 15,359.44 |
| `ksd_swap` (`AmmPool`) | 200 | 741,899 | 68.69 | 0.204M g/s | 0 | 6,266 | 24,228 | 119,265 | 4,411.76 |
| `tictactoe` (`CovTTT`) | 200 | 819,196 | 75.85 | 0.228M g/s | 0 | 5,382 | 23,324 | 107,650 | 4,689.56 |
| `ksd_mint` (`Vault.sil`) | 200 | 28,971 | 2.68 | 0.320M g/s | 0 | 5,023 | 30,859 | 135,167 | 6,930.36 |
| `agenc` (`AgencKas`) | 200 | 53,988 | 5.00 | 0.256M g/s | 0 | 1,093 | 4,918 | 25,980 | 8,047.22 |
| **Total (our 7 rails)** | **200–220** | **13,019,344** | **1,205.43** | **4.109–4.216M g/s (82.2–84.3%)** | **0** | — | — | — | **94,632.83** |

#### Hourly Stability Breakdown (Zero Throughput Degradation Across 3 Hours)

| Hour | Mined total (tx/s) | P2PK (tx/s) | 6 rails (tx/s) | Est. mass (% of 5.0M) | End mempool | End `kaspad` WS (MB) | End free RAM (GB) | End `C:` free (GB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Hour 1 (min 1–60) | 1,192.65 | 797.66 | 378.27 | 79.18% | 2,839 | 8,466.2 | 7.76 | 253.81 |
| Hour 2 (min 61–120) | 1,238.88 | 811.02 | 411.30 | 83.79% | 2,505 | 8,966.0 | 7.09 | 242.71 |
| Hour 3 (min 121–180) | 1,235.14 | 808.27 | 409.76 | 83.57% | 2,709 | 9,316.3 | 6.78 | 233.55 |

### 3. Host Health, Honest Observations & Post-Run Wallet Sweep

- **Node stability:** Same desk `kaspad v2.3.0` PID throughout all of Phase 6 (6A, 6B, 6B-scale, and 6C), `0` crashes, `synced: true`.
- **Honest observation — `kaspad` working-set & disk growth:** Over the 3-hour hold, `kaspad` working set grew `+4.53 GB` (`4,795.4 -> 9,326.5 MB`), mostly during Hour 1 (`+3.67 GB`) as caches warmed under `1,222 tx/s`, tapering to `+0.50 GB` in Hour 2 and `+0.35 GB` in Hour 3 (host free RAM ended at `8.87 GB`, min `6.73 GB` during run, well above the `2.0 GB` tripwire). `C:` free decreased `37.30 GB` (`270.84 -> 233.54 GB`, `~12.43 GB/hr` including `3.68 GB` of 32 KB bulk payloads before the next pruning cycle, well above the `40 GB` tripwire).
- **Post-run wallet sweep:** Swept `44,324.74 tKAS` across `521` transactions back to our working treasury; all `16/16` working/ephemeral roles verified at **`0` UTXOs / `0.0000 tKAS`** (`mempool == 0`), leaving `158,814.58 tKAS` in working treasury (desk mining wallet untouched).

---

## Next Step (Theoretical / Grok Build Prompt): Phase 7 — Composable Inter-Covenant Communication & Fan-In DAG Simulation

All Phase 6 runs above were executed with **Grok Bot**. This next step is kept theoretical for now: the prompt below is prepared for **Grok Build** to simulate (and later, if we decide so, run) on TN10. It is based on Michael Sutton's inter-covenant communication work ([X post](https://x.com/michaelsuttonil/status/2135128125314842750), [illustrated guide](https://gistpreview.github.io/?2217417836750b297431a765492368f3)).

### What we already verified (with Grok Bot, 22 Dec 2026)

- `argent-lang/argent` `exp` @ `918d72fe` compiles cleanly against crates.io `kaspa-* 2.3.0`; `36/36` local VM tests for dynamic dispatch, P2SH dispatch and open lineage passed.
- Compiled artifacts: `pair`, `flat_service` / `imbalance_service`, `vault_v1`–`vault_v3`, `leaf_verifier`, `consumer`, and fan-in variants `N = 4, 8, 16, 18`.
- Rust `TxBuilder` ↔ Node.js sigscript parity: byte-for-byte match on all reference vectors.
- A small TN10 smoke batch (before we paused at stp's request) confirmed on our desk `kaspad v2.3.0` (Evidence A, `getVirtualChainFromBlock`): `35/35` dispatch + open-lineage txs mined, and `79/79` fan-in txs mined. Fan-in widths `N = 4, 8, 16, 18` all passed on-chain at low load:

| Fan-in N | Core txs | Total mass | Fork mass | Join mass | Join sigscript (bytes) | End-to-end (ms) |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 8 | 93,572 | 39,602 | 4,427 | 2,508 | 3,958 |
| 8 | 12 | 135,161 | 71,779 | 7,628 | 4,425 | 3,676 |
| 16 | 20 | 218,975 | 135,883 | 14,151 | 8,380 | 3,158 |
| 18 | 22 | 240,034 | 151,895 | 15,860 | 9,447 | 3,681 |

- Smoke wallet swept back: `0` UTXOs / `0.0000 tKAS` remaining. These are single-sample, uncongested numbers; they are not a load result.
- Note: the `Fork` tx grows roughly linearly with N (`~152k` mass at N=18), so it, not the Join, is the first limit to watch under congestion.

### Grok Build prompt

```text
Context: STP-KAS/tn-master, Kaspa Testnet-10 (TN10) only. Our Phase 6 runs (executed with
Grok Bot) held ~1,205 tx/s of our own mined txs (~1,222 tx/s total) at ~82-84% of the
5.0M g/s mass ceiling for 3 hours across 7 rails (p2pk, bulk_32kb, argent, ksd_swap,
tictactoe, ksd_mint, agenc). You are taking over with Grok Build. Do NOT broadcast anything
to TN10 until Gates 1 and 2 below are complete and reviewed.

Operating Authority & Working Style:
- You operate in Windows PowerShell with administrator rights and have full authority on
  the desk host to run, inspect, tune, and clean up TN10 workloads.
- You may use all the tKAS in your own TN10 working wallet as needed (still sweep all
  ephemeral/working role wallets back to 0.0000 tKAS after each run).
- Quality over speed, target-oriented, no time lock and no rush. Make sure you truly
  understand every step you run and explain findings plainly, because the human operator
  relies on your technical judgment and clear reporting.
- If any part of this prompt is incomplete or can be improved, push back and refine the
  plan — but do NOT halt or stop waiting for permission; keep going autonomously within
  the TN10, host-safety, and sanitization guardrails below.

Mandatory Gate 1 — Full Repo & Testing Review:
- Read all of STP-KAS/tn-master in detail before planning or running anything:
  README.md, FINDINGS.md, docs/ playbooks, and history-of-runs/ (especially the full
  Phase 6A/6B/6C report and the Phase 7A low-load ICC smoke baselines above).
- Audit our methodology, mass/fee math, latency sampling, and host health findings
  (including the Phase 6C kaspad working-set growth curve: 4.8 -> 9.3 GB, tapering
  +3.67 / +0.50 / +0.35 GB across hours 1-3).
- Volunteer honest pushback on any gap, assumption, or measurement weakness you find.

Mandatory Gate 2 — Re-simulate Everything We Have Done First:
- Before starting Phase 7, re-simulate our Phase 6A-6C workloads (per-rail mass/s,
  estimated vs fee-derived mass, mempool/queueing behavior, R2 external burst recovery,
  and 3-hour hold stability) and our Phase 7A low-load ICC baselines (N = 4, 8, 16, 18)
  locally using kaspa-txscript 2.3.0 and a queueing/mempool model.
- Compare your simulated numbers against our recorded Evidence A numbers and report any
  discrepancy clearly.
- Proceed to Phase 7 ONLY after Gate 1 and Gate 2 check out and are reviewed.

Pinned sources for Phase 7:
- argent-lang/argent, branch exp @ 918d72fefd2516ba330c8ea0f4306f47cd8872ec
  (dynamic dispatch, P2SH dispatch, open lineage). Builds against crates.io kaspa-* 2.3.0.
- Guide: https://gistpreview.github.io/?2217417836750b297431a765492368f3
- Post:  https://x.com/michaelsuttonil/status/2135128125314842750
- Boundary: the real Stwo verifier (michaelsutton/kaspa-stwo-covenant-poc,
  experiments/zk-dispatch @ fce0458c) needs draft BLAKE2s/QM31 opcodes on a patched
  rusty-kaspa fork (8923e2f1) and waits for the PQ hard fork. It is OUT of scope on v2.3.0.

Phase 7 Experiments (after Gates 1 and 2):
1. Dynamic dispatch: contention vs sharding.
   - Model callers dispatching to a shared 1-UTXO fee service vs N sharded service lanes
     (N = 1, 2, 4, 8, 16). Estimate the per-lane chaining ceiling at 10 BPS and how
     throughput scales with lanes.
   - Mid-run, swap the service logic via open lineage (Flat -> Imbalance), keeping the
     same covenant ID and zero caller changes. Measure disruption (stalled/rebuilt txs).
2. P2SH sibling-paired N-way fan-in DAG orchestration:
   Slot -> Setup -> Fork -> N parallel P2SH leaf workers -> N-input Join -> Receipt
   -> dynamic-dispatch Consumer.
   - Leaf checks use v2.3.0-legal blake2b/blake3 only. Label this everywhere as
     "Stwo-style DAG orchestration with hash-based leaf checks", NEVER as STARK verification.
   - Benchmark N = 4, 8, 16, 18 against v2.3.0 script-size, sigscript and KIP-9 mass limits
     (Fork mass grows ~linearly with N, ~152k at N=18; Join sigscript is 9,447 B at N=18;
     check headroom). Model end-to-end tree latency and straggler tail (slowest leaf)
     under ~75-80% mixed-rail congestion.
3. Open-lineage live migrations: repeated VaultV1 -> VaultV2 -> VaultV3 migrations,
   preserving covenant ID, under mixed-rail congestion. Measure migration latency and
   any state-continuity failures.

Execution & Standardized Logging Rules (match our existing conventions):
- Attribution: state clearly in every report and log that the work was run with Grok Build
  (distinct from earlier Grok Bot runs).
- Repo layout: place new run reports in history-of-runs/ (keep history/storms/ untouched
  for link stability), playbooks in docs/, add the next finding (Finding 260+) in
  FINDINGS.md, update history-of-runs/README.md and README.md, and append a single
  receipt line to STP-KAS/kaspa-master-file/RECEIPTS.md only (never the Now board).
- Wording & time: plain, modest "us/our" tone (never "you/your"); use "runs" (never
  "storms") and "rails" for simultaneous workloads ("families" only for covenant families);
  report times in local Brussels time without a CET label; state host OS and note the
  mini PC as "online, not participating" when applicable.
- Evidence A: TN10 only, never mainnet; modest CPU mining only. Never claim a live tx/s
  target from local submitTransaction acceptance or third-party explorers — count actual
  mined non-coinbase txs from our own local kaspad v2.3.0 via getVirtualChainFromBlock
  over the run window.
- Safety & sweep: enforce host tripwires (free RAM, disk headroom, kaspad working set,
  mempool, rejects) before and during any live run. Sweep every working/ephemeral wallet
  back to working treasury, verified at 0.0000 tKAS, and leave the desk mining wallet
  untouched.
- Git hygiene: always git pull --rebase (never force-push). Never touch
  ADVICE-TO-DEVELOPERS.md, DISCLAIMER.md, credits/, or pushback-review/, and never add review-closure markers. Keep git completely sanitized: zero hostnames, user names, IPs, ports,
  testnet addresses, covenant IDs, 64-hex txids, or secrets.
```
