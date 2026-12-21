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

## Next Steps — Multi-Rail Limit Scaling, 20-Minute Repeatability & Phase 6C *(Upcoming)*

1. **Multi-rail ceiling & repeatability (next):** Scale all 6 rails up to close the remaining `~29%` (`~1.45M g/s`) L1 block-mass headroom, find their true simultaneous multi-rail limit, and prove repeatability across **2–3 consecutive 20-minute sustained runs**.
2. **Phase 6C (after 20-minute runs are stable and repeatable):** Layer **`~800 tx/s` average P2PK congestion** on top of all 6 rails for a **3-hour sustained hold**, followed by a full working-wallet sweep.
