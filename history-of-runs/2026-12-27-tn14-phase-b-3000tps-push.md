> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa testnets only (`TN10`, `TN13`, `TN14`, closed environments); tKAS has no value.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.

# TN14 Phase B — Coordinated 3-Host Push Past 3,000 tx/s Sustained (Dual-Node Evidence A)

- **Date:** 2026-12-27 (Europe/Brussels, CET / UTC+1)
- **Active Window:** `2026-12-27 10:11:09.902 CET` – `2026-12-27 10:12:39.902 CET` (`90 s` sustained)
- **Post-Wave Drain Tail:** `2026-12-27 10:12:39.902 CET` – `2026-12-27 10:13:24.902 CET` (`45 s` tail bound)
- **Network:** Kaspa Testnet-14 (TN14) only (`kaspad v2.3.0-tn14.1` synced on all three nodes; mainnet never touched)
- **Operator / Runner:** `Grok Bot` coordinating all three hosts simultaneously
- **Fleet & OS:**
  - **3-year-old desktop gaming PC** (Windows 11 Pro, 16 cores / 24 threads): `384` isolated `0`-sig-op P2SH workers (`9,218` depth-0 UTXOs)
  - **Mini PC** (Windows 11 Pro, 6 cores / 12 threads): `96` isolated `0`-sig-op P2SH workers (`2,306` depth-0 UTXOs)
  - **Linux host** (Linux, 8 vCPUs): `120` isolated `0`-sig-op P2SH workers (`2,882` depth-0 UTXOs) + `10` isolated Phase B defender lanes (`1` Strategy A, `1` Strategy B, `8` Strategy C), while keeping the Linux CPU miner (`x4` binary, `8` threads, `nice +10`) running continuously throughout the entire burst
- **Isolation (Standing Rule 22):** `610` active addresses checked (`600` P2SH workers + `10` defender lanes, cross-checked against `851` prior study addresses) — **`0` address overlaps** and **`0` txid overlaps** across all 6 sender groups.
- **Verification:** Independent dual-node **Evidence A** (`getVirtualChainFromBlock`) on both the Linux TN14 node and the 3-year-old desktop gaming PC TN14 node, counting strictly our own matched non-coinbase `txid`s and explicitly excluding external/ambient TN14 traffic (**`0`-field diff** across every scored metric).

---

## 1. Executive Summary & Tuning Diagnosis

In Phase B Milestone 2 ([2026-12-27-tn14-phase-b-3host-saturation-and-p3-audit.md](./2026-12-27-tn14-phase-b-3host-saturation-and-p3-audit.md)), our 3-host saturation run observed `2,893.18 tx/s` sustained (`3,791.00 tx/s` peak `10 s`), about `107 tx/s` short of the Standing Rule 26 `>3,000 tx/s` sustained checkpoint.

**Root-cause diagnosis of our own tooling & conditions in Milestone 2:**
1. **Sender UTXO-pickup latency & shard concurrency:** Milestone 2 ran `refreshMs = 250 ms` with `16 / 8 / 6` shards and `pipeline = 16` at `maxChainDepth = 1`, leaving substantial CPU headroom on the 3-year-old desktop gaming PC (`55.3%` avg CPU) while waiting up to `250 ms` per confirmed UTXO before recycling it.
2. **Stale Linux mempool & transient lower BPS:** During Milestone 2, the Linux node carried a `~32,300`-tx ambient mempool backlog and the live TN14 block rate dipped transiently (`752` blue blocks across window + tail).

**Sender tuning applied for this run (`pb3k-r2`):**
- **3-year-old desktop gaming PC:** raised from `16` → **`20` shards**, `pipeline 16` → **`24`**, and cut UTXO polling interval `refreshMs 250` → **`120 ms`** (`maxChainDepth = 1`).
- **Mini PC:** raised `pipeline 16` → **`18`**, `refreshMs 250` → **`150 ms`** (`6` shards, `maxChainDepth = 1`).
- **Linux host:** raised `pipeline 16` → **`20`**, `refreshMs 250` → **`150 ms`** (`8` shards, `maxChainDepth = 1`), and set the live Linux `x4` CPU miner to `nice +10` so `kaspad` and sender shards received full scheduling priority without pausing mining for a single second.

**Headline Verified Result (Dual-Node Evidence A, `0` Diff):**
- **Sustained own-fleet mined rate (`90 s`):** **`3,322.52 tx/s`** (`299,027` own-fleet non-coinbase txs mined in-window — **`+429.34 tx/s` / `+14.84%`** over Milestone 2's `2,893.18 tx/s`, clearing the `>3,000 tx/s` Standing Rule 26 target cleanly).
- **Peak `10 s` own-fleet mined rate:** **`4,646.00 tx/s`** (`+855.00 tx/s` / `+22.55%` over Milestone 2's `3,791.00 tx/s`).
- **Total own-fleet mined (window + tail):** **`314,150 / 314,150` (`100%`)**, with **`0` RPC rejections** and **`0` unmined transactions**.
- **External ambient TN14 traffic excluded:** `886` non-coinbase txs (`310` in-window + `576` in-tail).
- **Node stability:** **`0` crashes**, **`0` red blocks**, **`0` virtual-chain reorgs**, and clean mempool drain to `0` on all three nodes (`28.14–32.27 s`).

*Framing note (Standing Rules 8 & 9):* These numbers reflect the highest sustained rate observed under this specific Phase B 3-host + defender configuration and sender tooling — never a network limit. Our own compute and sender tooling remain the primary focus of iteration; we have observed no signs that Kaspa itself is breakable.

---

## 2. Dual-Node Evidence A Verification (`0`-Field Diff)

Both the **Linux TN14 node** and the **3-year-old desktop gaming PC TN14 node** independently walked `getVirtualChainFromBlock` across the `90 s` active window and `45 s` drain tail:

| Dual-Node Evidence A Metric | Linux TN14 Node | Desktop Gaming PC TN14 Node | Diff |
| --- | ---: | ---: | ---: |
| Accepting chain blocks in `90 s` window | `187` | `187` | **`0`** |
| Mergeset blue blocks (window + tail) | `835` | `835` | **`0`** |
| Mergeset red blocks in window | `0` | `0` | **`0`** |
| Virtual-chain removed blocks (reorgs) | `0` | `0` | **`0`** |
| Own-fleet mined in-window (`tx/s`) | `299,027` (`3,322.52`) | `299,027` (`3,322.52`) | **`0`** |
| Own-fleet peak `10 s` mined rate (`tx/s`) | `4,646.00` | `4,646.00` | **`0`** |
| Own-fleet mined in-tail (`45 s`) | `15,123` | `15,123` | **`0`** |
| Own-fleet total mined | `314,150` | `314,150` | **`0`** |
| External ambient TN14 excluded (window / tail) | `310` / `576` (`886` total) | `310` / `576` (`886` total) | **`0`** |
| Address / txid overlaps across all 6 sender groups | `0` | `0` | **`0`** |

---

## 3. Per-Host Attribution (Standing Rule 22)

Congestion senders used standard `0`-sig-op P2SH self-transfers (`575` compute mass, `300,000` sompi fee = `521.74` sompi/gram, `maxChainDepth = 1`). All three hosts launched with tight millisecond barrier synchronization (`startSkewMs`: `2–18 ms` across all 34 shards).

| Sender / Category | Workers / Lanes & Tuning | Submitted | RPC Rejected | Mined In-Window | In-Window `tx/s` | Mined In-Tail | Total Mined | Unmined |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3-year-old desktop gaming PC | `384` P2SH (`20` shards, `pipe 24`, `120 ms`) | `214,251` | `0` | `204,536` | `2,272.62` | `9,715` | `214,251` | `0` |
| Linux host (congestion) | `120` P2SH (`8` shards, `pipe 20`, `150 ms`) | `50,776` | `0` | `47,894` | `532.16` | `2,882` | `50,776` | `0` |
| Mini PC | `96` P2SH (`6` shards, `pipe 18`, `150 ms`) | `48,853` | `0` | `46,419` | `515.77` | `2,434` | `48,853` | `0` |
| Defender Strategy A (static `100` s/g) | `1` P2PK lane | `90` | `0` | `3` | `0.03` | `87` | `90` | `0` |
| Defender Strategy B (adaptive `1.5×`) | `1` P2PK lane | `90` | `0` | `88` | `0.98` | `2` | `90` | `0` |
| Defender Strategy C (`8`-lane fixed RBF) | `8` P2PK lanes (`190` attempts / `90` logicals) | `190` | `0` | `87` | `0.97` | `3` | `90` | `0` |
| **Own-fleet total** | **`610` isolated addresses** | **`314,250`** | **`0`** | **`299,027`** | **`3,322.52`** | **`15,123`** | **`314,150`** | **`0`** |
| External ambient TN14 (excluded) | — | — | — | `310` | — | `576` | `886` | — |

*(Note: Strategy C submitted `190` total attempts for `90` logical transactions — `90` originals + `100` RBF replacements — of which `90` mined: `88` RBF wins and `2` original wins, with `0` missing-input/cursor-desync rejections.)*

---

## 4. Mandatory Core Datapoints (Standing Rule 4)

### 4.1 Fees & Live Feerate Curves

- **Congestion fleet fee spend:** **`941.6400 tKAS`** total (`642.7530 tKAS` desktop gaming PC + `152.3280 tKAS` Linux host + `146.5590 tKAS` Mini PC) at `300,000` sompi/tx (`521.74` sompi/gram).
- **Node fee-estimate curve (`60` telemetry samples across window + tail):**
  - `priorityBucket`: `100.0` → **`p50 1,450.2`** → **`max 1,821.8` sompi/gram** → `100.0` post-drain (surpassing Milestone 2's `1,636.8` sompi/gram peak).
  - `normalBucket`: `100.0` → **`p50 196.7`** → **`max 215.8` sompi/gram** → `100.0` post-drain.
  - `lowBucket`: `100.0` → **`p50 115.4`** → **`max 115.4` sompi/gram** → `100.0` post-drain.
- **Defender fee spend:**
  - Strategy A (static `100` s/g): `0.146160 tKAS` total (`0.001624 tKAS` / confirmed tx).
  - Strategy B (adaptive `1.5×` priority): `3.316630 tKAS` total (`0.036851 tKAS` / confirmed tx).
  - Strategy C (`8`-lane fixed RBF): `3.301212 tKAS` total (`0.036680 tKAS` / confirmed tx — slightly cheaper than Strategy B despite `100` RBF replacements).

### 4.2 Confirmation Latency & Eviction Rates (Per Fee Tier)

| Defender Tier | Attempted / Confirmed | Evicted | Wall `p50` | Wall `p90` | Wall `p95` | Wall `p99` | Wall `max` | DAA `p50 / p90 / p95 / p99 / max` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **Strategy A** (static `100` s/g, `1` lane) | `90 / 90` (`100%`) | `0` (`0%`) | `59.28 s` | `84.40 s` | `87.79 s` | `91.18 s` | `91.18 s` | `358 / 484 / 498 / 515 / 515` |
| **Strategy B** (adaptive `1.5×`, `1` lane) | `90 / 90` (`100%`) | `0` (`0%`) | **`1.61 s`** | **`2.44 s`** | **`2.68 s`** | **`3.41 s`** | **`3.41 s`** | `14 / 25 / 33 / 323 / 323` |
| **Strategy C** (`8`-lane fixed RBF) | `90 / 90` (`100%`) | `0` (`0%`) | `2.79 s` | `3.47 s` | `3.64 s` | `4.40 s` | `4.40 s` | `22 / 33 / 34 / 323 / 323` |

**Key observation:** Under this `3,322.52 tx/s` wave (with higher live block cadence than Milestone 2), Strategy A still stalled deeply (`p50 59.28 s`, `87/90` pushed into the post-wave tail), while both adaptive priority (Strategy B, `max 3.41 s`) and 8-lane fixed RBF (Strategy C, `88/90` RBF triggers, `88` RBF wins, `max 4.40 s`, `0` UTXO-cursor errors) kept `100%` confirmation inside single-digit seconds.

### 4.3 Node Stability & Host Telemetry (All 3 Nodes)

| Host | Avg / Max CPU | Min Free RAM | Peak `kaspad` RAM | Min Free Disk | Peak / Avg Mempool | Post-Drain Mempool (`drainSec`) | Peers | Crashes / Reds / Reorgs |
| --- | --- | ---: | ---: | ---: | --- | --- | ---: | --- |
| 3-year-old desktop gaming PC | `60.2% / 76.8%` | `5,861 MB` | `7,386 MB` | `178.60 GB` | `14,075 / 12,133` | `0` (`32.27 s`) | `17` | `0 / 0 / 0` |
| Mini PC | `79.6% / 94.9%` | `767 MB` | `4,361 MB` | `105.81 GB` | `13,730 / 12,119` | `0` (`28.33 s`) | `5` | `0 / 0 / 0` |
| Linux host (+ live `x4` CPU miner at `nice +10`) | `100% / 100%` | `5,317 MB` | `6,229 MB` | `46.84 GB` | `17,002 / 12,757` | `0` (`28.14 s`) | `6` | `0 / 0 / 0` |

All three nodes remained synced and healthy throughout, with `0` crashes, `0` red blocks, `0` reorgs, `0` mempool residue after drain, and ample disk headroom (`46.84–178.60 GB`, well above the `15 GB` Standing Rule 13 floor).

---

## 5. Comparison Against Milestone 2

| Metric | Milestone 2 (`pb-3h-r2`) | This Run (`pb3k-r2`) | Delta |
| --- | ---: | ---: | ---: |
| Own-fleet sustained mined (`90 s`) | `2,893.18 tx/s` | **`3,322.52 tx/s`** | **`+429.34 tx/s (+14.84%)`** |
| Own-fleet peak `10 s` mined | `3,791.00 tx/s` | **`4,646.00 tx/s`** | **`+855.00 tx/s (+22.55%)`** |
| Total own-fleet mined | `274,887 (100%)` | **`314,150 (100%)`** | `+39,263 (+14.28%)` |
| Desktop gaming PC in-window | `1,904.52 tx/s` | **`2,272.62 tx/s`** | `+368.10 tx/s (+19.33%)` |
| Mini PC in-window | `448.19 tx/s` | **`515.77 tx/s`** | `+67.58 tx/s (+15.08%)` |
| Linux host in-window | `538.52 tx/s` | `532.16 tx/s` (with live `8`-thread `x4` miner) | `-6.36 tx/s (-1.18%)` |
| Peak `priorityBucket` feerate | `1,636.8 sompi/g` | **`1,821.8 sompi/g`** | `+185.0 sompi/g` |
| Dual-node Evidence A diff | `0` | **`0`** | `0` |
| Virtual-chain reorgs / red blocks | `1 / 0` | **`0 / 0`** | `-1 reorg` |
