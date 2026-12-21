> [tn-master](../README.md) · [history-of-runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-10 only; tKAS has no value.

# `kaspad v2.3.0` Phase 6: Covenants & Bulk Data at Scale (21 Dec 2026, run with Grok Bot)

These runs were executed with **Grok Bot** (distinct from Grok Build) on our Windows 11 Pro desk host (24-thread Intel i7, 31.7 GB RAM) targeting our local TN10 `kaspad v2.3.0` node (9 peers; mini PC offline during Phase 6A). Times are Brussels local time.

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

## Phase 6B — 10-Minute Sustained All-6-Rails & Multi-Rail Fee-Market Wars *(In Progress)*

*Planned: 6B-1 (10-minute sustained all-6-rails maxed-out run at equal `200 sompi/g`), 6B-2 (Fee War A: DeFi priority `2,000` vs Mid `600` vs Low `100 sompi/g`), and 6B-3 (Fee War B: inverted Gaming/Argent/Bulk priority `2,000` vs Low DeFi `100 sompi/g`). Results will be appended here upon completion.*

---

## Phase 6C — P2PK Congestion Ramps (`+500`, `+1,500`, `+2,000+ tx/s`) on Top *(Upcoming)*

*Planned after Phase 6B.*
