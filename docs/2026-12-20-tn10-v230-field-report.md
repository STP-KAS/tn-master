# Consolidated TN10 `kaspad v2.3.0` Live Field Report (2026-12-20)

> **Experimental. We are just trying this.** Kaspa Testnet-10 only; tKAS has no value. This report brings together our live `2026-12-20` `v2.3.0` observations (Findings 216–242) in one place. Counter is our local TN10 `v2.3.0` node. Not Pulse's count. All `2026-12-20` test runs logged here were executed with **Grok Bot** (distinct from Grok Build, which operates differently).

> **Update (see Section 9 / Finding 242 — run with Grok Bot):** Later forensic minidump and Windows Event Log analysis (**Finding 242**, Section 9 below) traced `0x139d9c8` to `rayon-core-1.12.1` (`WorkerThread::steal`) and `0x1585f00` to `tokio-1.42.1`/`mio-1.0.2` (`Events::clear`) on our `i7-13700K` running a `2023-09-08` BIOS (`1402`) with unpatched microcode `0x011D`, where older `kaspad v2.1.0` (`20x`) and unrelated Windows/dev processes (`MsMpEng.exe`, `TiWorker.exe`, `rustc.exe`) also hit `0xc0000005`. Therefore, these crashes are **not** confirmed as a `rusty-kaspa v2.3.0` bug and should not be cited as one until re-tested on patched microcode (`0x12B`/`0x12F`+) or a second machine.

## 1. Setup & Scope

- **Node & OS:** Synced local Windows 11 Pro `kaspad v2.3.0` TN10 node (`C:\Users\Fermi\...`, UTXO index enabled, `vDAA ~654,180,000–654,242,600`).
- **Build & verification tooling:** Linux box with SilverScript `silverc` (`v0.1.0`), Node.js `v24`, and `kaspa-wasm`.
- **Runner:** **Grok Bot** (distinct from Grok Build, which operates differently; noted for future comparison).
- **Network:** Kaspa Testnet-10 (`testnet-10`) only. Mainnet was never touched.
- **Evidence grading:** **A** = directly observed live on our synced TN10 `v2.3.0` node; **B** = derived/interpolated from live measurements; **C** = unverified / out of scope (e.g. mainnet behavior or production audits).

## 2. Verified `v2.3.0` Protocol Limits & Consensus Matrix (Evidence A)

| Property | Verified live `v2.3.0` observation | Finding |
| --- | --- | --- |
| Exact tx payload / transient-mass cliff | **`249,736 B` accepted** (`nodeMass 500,000`) vs **`249,737 B` rejected** (`transient mass 1,000,004 > 1,000,000`) | [219](FINDINGS.md), [232](FINDINGS.md) |
| Exact P2SH redeem-script byte cliff | **`249,675 B` accepted** (`nodeMass 500,000`) vs **`249,676 B` rejected** (`transient mass 1,000,004 > 1,000,000`) | [231](FINDINGS.md) |
| Legacy script push / op limits | **No `520 B` `MAX_SCRIPT_ELEMENT_SIZE`** (`249,668 B` single inner push confirmed) and **no `201`-op `MAX_OPS_PER_SCRIPT`** (`2,000 x OP_NOP` confirmed at `cb = 100`) | [231](FINDINGS.md) |
| `tx.version = 1` `computeBudget` formula & ceiling | Script-unit limit `9,999 + 10,000 * cb`; mass slope `+100` per `cb` (`nodeMass = 626 + 100 * cb` for 1-in/1-out P2PK); ceiling **`4,993` confirmed** (`nodeMass 499,926`, `203 ms`) vs **`4,994` rejected** (`500,026 > 500,000`) | [231](FINDINGS.md) |
| KIP-9 storage mass | Capped at `500,000` (e.g. 1-in -> `100 x 1.0 tKAS` outputs rejected at `1,000,019 > 500,000`; chunking to `40 x 1.0 tKAS` confirms) | [216](FINDINGS.md), [234](FINDINGS.md) |
| Unconfirmed mempool chain depth | **`1,000 / 1,000`** consecutive unconfirmed child txs accepted in `450 ms` (`2,222.2 tx/s`, `0` rejects) and confirmed end-to-end in `284.4 s` (`3.52` serial tx/s) | [222](FINDINGS.md), [227](FINDINGS.md) |
| Mempool conflict & orphan policy | Strict first-seen (no RBF); wRPC orphan submission rejected (`0/120`) | [222](FINDINGS.md) |
| Mempool RPC visibility on `v2.3.0` | `getServerInfo()` omits `mempoolSize` and `getMempoolEntries()` returned `0` at every checkpoint and mid-burst even while RPC confirmed mempool residency; **single-txid `getMempoolEntry` still returns `found: true` mid-burst** | [222](FINDINGS.md), [227](FINDINGS.md), [229](FINDINGS.md) |
| Covenant `tx.version` & genesis enforcement | Stateless P2SH introspection without `covenantId` confirms under `tx.version = 0` (`842 ms`); forged `CovenantBinding` (`0x11*32`) rejected (`do not correspond to the expected genesis hashing`); active `covenantId` spend under `tx.version = 0` rejected (`script ran, but verification failed`) | [235](FINDINGS.md) |

## 3. Congestion, Fee-Market Separation & Endurance Telemetry (Evidence A)

| Test | Verified live `v2.3.0` outcome | Finding |
| --- | --- | --- |
| `450 x 16 KB` congestion wave | `172.6 tx/s`, fees lifted `+41.6%` normal / `+74.9%` priority; `1x/2x/5x/20x` & `9.5 KB` `KOC2` probes confirmed | [217](FINDINGS.md) |
| Sharp `64 KB` burst + 5-min sustained + combined `80 KB` bursts | `13,739` txs / `899.77 MB` total (`554.13 MB` sustained); real fee-tier priority separation achieved; `squarePlan` bump 2 delivered **`9.1x–58.1x` faster** covenant confirmation under combined saturation | [220](FINDINGS.md), [221](FINDINGS.md) |
| Multi-cycle `64 KB` + `180 KB` endurance soak | `6,211` txs / `430.10 MB`, priority fee `+487.3%` to `587.30 sompi/g`; flat `kaspad` RAM (`< 1%` delta), zero handle leaks, flat disk | [224](FINDINGS.md) |
| Hardened `sixpack.wtf/1984/congestion-fee.mjs` | Patched fallback to `getFeeEstimate()` when `mempoolSize` is omitted (`19/19` unit tests pass); proved live during `180 x 64 KB` burst (`11.25 MB`, `0` errs): `squarePlan` flagged `congested = true` (`fee_estimate`) on `6/9` samples and escalated `8,700 -> 10,780` sompi/g | [229](FINDINGS.md) |
| 43-min congested competing-fee-tier endurance (Phase 1: 3 x 30 s bursts; Phase 2: 30-min soak + 6 spikes) | `4,200` accepted / `4,195` confirmed (`100%` inclusion, `0` timeouts), `327.38 MB`, `2,857.70 tKAS` fees; Burst 1 peaked `909.1 sompi/g` normal / `7,874.4 sompi/g` priority and decayed to `100 sompi/g` in `5 s`; monotonic p95 separation from `12,564 ms` (`1x`) down to `1,408 ms` (`squarePlan`, `2.74x` faster p50); `kaspad` WS `7.38 -> 10.04 GB`, `0` handle leaks | [236](FINDINGS.md) |
| Multi-worker `9,563.5 tx/s` spike -> native `kaspad v2.3.0` crash | `573,813` accepted txs (`259.13 MB`, `4,678.39 tKAS` fees) in `108 s`, `getFeeEstimate()` peaked `289.87` normal / `2,489.67` priority sompi/g; native `0xc0000005` access violation at `13:59:35` (`WS 10.60 GB`, `74.02%` sys RAM, well below OOM); auto-restarted `47 s` later into RocksDB replay | [239](FINDINGS.md) |

### 3.1 Workload-by-Feerate Priority & Inclusion Matrix (Finding 236, Evidence A)

*Runner: **Grok Bot** (distinct from Grok Build, which operates differently).*

- **Window & setup:** `2026-12-20 11:53:40`–`12:36:55` Brussels time (`43.25 min`), local synced Windows 11 Pro `kaspad v2.3.0` TN10 (`C:\Users\Fermi\...`, `vDAA 654,281,730` -> `654,309,413`).
- **Totals:** `4,225` submitted, `4,200` accepted, `4,195` confirmed (`1,720` Phase 1 + `2,475` Phase 2; `100%` inclusion, `0` timeouts), `514` pre-submit/runner rejections, `327.38 MB` pushed, `2,857.70 tKAS` fees burned.
- **Phase 1 bursts (3 x 30 s):** Burst 1 `926` txs / `53.22 MB` (peak `909.1` normal / `7,874.4` priority, `5 s` decay); Burst 2 `537` txs / `54.62 MB` (peak `176.2` / `333.5`, `5 s` decay); Burst 3 `257` txs / `27.00 MB` (peak `146.8` / `188.7`, `5 s` decay).
- **Phase 2 endurance (30 min, 6 spikes):** `2,475` confirmed txs / `192.53 MB`; telemetry-sampled peak `186.1` normal / `469.8` priority, p50/p95 `100 / 100 sompi/g`.

#### Overall Fee-Tier Summary (All Workloads Combined)

| Fee Tier | Confirmed | Inclusion | p50 (ms) | p95 (ms) | Max (ms) | Speedup vs `1x` (p50) | Fees (tKAS) | Payload (MB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `1x` | 2,099 | 100% | 1,300 | 12,564 | 40,258 | 1.00x | 472.60 | 214.04 |
| `2x` | 976 | 100% | 1,314 | 17,503 | 30,807 | 0.99x | 495.09 | 68.11 |
| `5x` | 590 | 100% | 1,309 | 10,472 | 16,947 | 0.99x | 648.93 | 32.23 |
| `10x` | 163 | 100% | 1,329 | 8,039 | 9,713 | 0.98x | 275.72 | 5.76 |
| `25x` | 155 | 100% | 1,340 | 4,447 | 6,276 | 0.97x | 352.39 | 3.72 |
| `50x` | 175 | 100% | 732 | 2,704 | 4,142 | 1.78x | 451.46 | 3.33 |
| `squarePlan` | 37 | 100% | 474 | 1,408 | 1,570 | 2.74x | 161.11 | 0.18 |

#### Workload x Fee-Tier Breakdown

| Workload | Tier | Confirmed | Inclusion | p50 (ms) | p95 (ms) | Max (ms) | Fees (tKAS) | Payload (MB) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Filler` | `1x` | 2,003 | 100% | 1,344 | 13,096 | 40,258 | 458.80 | 213.86 |
| `Filler` | `2x` | 895 | 100% | 1,419 | 18,186 | 30,807 | 471.25 | 68.11 |
| `Filler` | `5x` | 525 | 100% | 1,366 | 10,798 | 16,947 | 602.24 | 32.04 |
| `Filler` | `10x` | 120 | 100% | 2,404 | 8,141 | 9,713 | 209.39 | 5.58 |
| `Filler` | `25x` | 122 | 100% | 2,005 | 5,172 | 6,276 | 250.21 | 3.72 |
| `Filler` | `50x` | 145 | 100% | 829 | 2,717 | 4,142 | 346.46 | 3.33 |
| `KOC2_64KB` | `1x` | 3 | 100% | 2,060 | 31,953 | 31,953 | 0.41 | 0.18 |
| `KOC2_64KB` | `5x` | 3 | 100% | 1,125 | 2,108 | 2,108 | 1.93 | 0.18 |
| `KOC2_64KB` | `10x` | 3 | 100% | 1,123 | 2,107 | 2,107 | 3.86 | 0.18 |
| `KOC2_64KB` | `squarePlan` | 3 | 100% | 672 | 1,123 | 1,123 | 33.58 | 0.18 |
| `AmmPool_Swap` | `1x` | 2 | 100% | 313 | 2,073 | 2,073 | 0.04 | 0.00 |
| `AmmPool_Swap` | `5x` | 1 | 100% | 324 | 324 | 324 | 0.02 | 0.00 |
| `AmmPool_Swap` | `squarePlan` | 1 | 100% | 1,126 | 1,126 | 1,126 | 0.30 | 0.00 |
| `vault.sil` | `1x` | 66 | 100% | 471 | 1,432 | 2,809 | 9.63 | 0.00 |
| `vault.sil` | `2x` | 57 | 100% | 465 | 939 | 14,621 | 16.18 | 0.00 |
| `vault.sil` | `5x` | 33 | 100% | 471 | 946 | 1,095 | 23.78 | 0.00 |
| `vault.sil` | `10x` | 21 | 100% | 463 | 777 | 780 | 33.00 | 0.00 |
| `vault.sil` | `25x` | 18 | 100% | 323 | 1,106 | 1,106 | 54.29 | 0.00 |
| `vault.sil` | `50x` | 15 | 100% | 168 | 780 | 780 | 49.80 | 0.00 |
| `vault.sil` | `squarePlan` | 18 | 100% | 478 | 1,570 | 1,570 | 67.22 | 0.00 |
| `peg.sil` | `1x` | 24 | 100% | 470 | 1,417 | 1,565 | 3.58 | 0.00 |
| `peg.sil` | `2x` | 24 | 100% | 465 | 1,095 | 1,245 | 7.66 | 0.00 |
| `peg.sil` | `5x` | 27 | 100% | 622 | 1,095 | 1,892 | 20.36 | 0.00 |
| `peg.sil` | `10x` | 18 | 100% | 464 | 636 | 636 | 27.88 | 0.00 |
| `peg.sil` | `25x` | 15 | 100% | 321 | 1,100 | 1,100 | 47.90 | 0.00 |
| `peg.sil` | `50x` | 15 | 100% | 468 | 1,105 | 1,105 | 55.20 | 0.00 |
| `peg.sil` | `squarePlan` | 15 | 100% | 323 | 935 | 935 | 60.00 | 0.00 |
| `KCC20_FanIn` | `1x` | 1 | 100% | 10,494 | 10,494 | 10,494 | 0.15 | 0.00 |
| `KCC20_FanIn` | `5x` | 1 | 100% | 309 | 309 | 309 | 0.61 | 0.00 |
| `KCC20_FanIn` | `10x` | 1 | 100% | 952 | 952 | 952 | 1.60 | 0.00 |
| `seal_escrow_hardened` | `all` | 0* | — | — | — | — | — | — |

*Note on `seal_escrow_hardened` and Phase 2 `KOC2` races:* `390 x 1.0 tKAS` escrow UTXOs were funded on-chain, but shared bank UTXO pool depletion mid-Phase-2 caused `1,024` logged `No available UTXO` errors—starving Phase 2 `seal_escrow_hardened` batch settles (`N = 10/25`) and all `512/512` Phase 2 `KOC2` race loops. All `15` ephemeral P2PK roles were swept cleanly to `0.0000 tKAS` (`1,268.47 tKAS` returned).


### 3.2 Graduated TPS/Mass Ramp & 60 s Multi-dApp Collision (Findings 237–238, Evidence A)

*Runner: **Grok Bot** (distinct from Grok Build, which operates differently).*

Setup: one Node.js `v24.19.0` + kaspa WASM SDK process, local Windows 11 Pro `kaspad v2.3.0` TN10 node, isolated per-workload UTXO pools (`3,929.88 tKAS` funded). Part A `12:59–13:14`, Part B `13:27–13:29` Brussels time. ~45 s per step.

#### Profile 1 — 1-in/1-out P2PK (`1,690 g/tx`)

| Target | Submitted tx/s | Accepted tx/s | Rejected | mass/s | Normal peak / avg | Priority peak | Decay to 100 | Probe p50 / p95 / max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 250 | 250.38 | 250.38 | 0 | 423,142 | 176.1 / 118.0 | 332.1 | 1 s | 466 / 785 / 1,095 ms |
| 500 | 500.31 | 500.31 | 0 | 845,524 | 173.8 / 128.1 | 313.3 | 5 s | 469 / 1,249 / 1,256 ms |
| 1,000 | 1,000.24 | 1,000.24 | 0 | 1,690,406 | 176.1 / 167.2 | 332.0 | >30 s | 803 / 4,209 / 4,390 ms |
| 1,500 | 986.98 | 129.51 | 38,586 | 218,872 | 169.3 / 136.7 | 281.5 | >30 s | 476 / 1,104 / 1,454 ms |
| 2,000 | 1,022.84 | 1,022.84 | 0 | 1,728,600 | 170.4 / 167.0 | 288.4 | 22.2 s | 947 / 3,437 / 3,449 ms |
| max | 993.84 | 0.42 | 44,704 | 710 | 110.5 / 100.5 | 115.0 | 0 s | 475 / 1,117 / 1,163 ms |

Single-process client ceiling: ~1,000 tx/s submitted. Rejection reasons were not recorded by our runner.

#### Profile 2 — `65,536 B` payload (`132,762 g/tx`)

| Target | Submitted tx/s | Accepted tx/s | Rejected | MB/s | mass/s | Normal peak / avg | Priority peak | Decay to 100 | Probe p50 / p95 / max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 5.00 | 5.00 | 0 | 0.31 | 663,810 | 100 / 100 | 100 | 0 s | 626 / 1,253 / 1,254 ms |
| 10 | 10.00 | 10.00 | 0 | 0.63 | 1,327,620 | 125.0 / 106.4 | 139.0 | 0 s | 932 / 2,193 / 2,194 ms |
| 20 | 20.02 | 20.02 | 0 | 1.25 | 2,657,895 | 155.0 / 137.6 | 215.1 | 7.1 s | 2,028 / 5,778 / 5,778 ms |
| 40 | 40.07 | 40.07 | 0 | 2.50 | 5,319,773 | 160.6 / 152.0 | 237.1 | >30 s | 1,873 / 12,659 / 12,659 ms |
| max | 637.93 | 18.22 | 27,887 | 1.14 | 2,418,924 | 149.1 / 145.0 | 195.5 | 4 s | 2,332 / 17,500 / 17,500 ms |

Fee onset at 10 tx/s; highest clean step 40 tx/s (2.50 MB/s).

#### Part B — 60 s collision (spike 1 of 3 completed)

| Metric | Value |
| --- | --- |
| dApp txs | 150 submitted / 148 accepted / 148 confirmed / 2 rejected / 0 timeouts |
| Latency p50 / p95 / max | 322 / 791 / 1,408 ms |
| Fees / payload | 402.23 tKAS / 1.63 MB |
| Background load | 3,993 accepted in 60 s; feerates flat at 100 sompi/g |
| Stopped | spike 2 after ~8 s: `KCC-20` pool empty; `vault` squarePlan mints short on change; `seal_escrow_hardened` settles `failed to verify the sig` (4 times, cause unconfirmed) |

#### Part C — `kaspad` telemetry

| Point | WS | PM | Handles | C: free | System RAM |
| --- | --- | --- | --- | --- | --- |
| Pre-run idle | 10,451.7 MB | 12,601.6 MB | 4,127 | 278.86 GB | 78.27% |
| Peak during run | 10,630.7 MB | 12,685.2 MB | 4,143 | 278.64 GB (min) | 80.61% |
| ~6.6 min idle after | 10,637.8 MB | 12,670.2 MB | 4,024 | 278.62 GB | 79.45% |

The scripted 5-minute cooldown did not run (crash before it); the last row is one manual sample.

### 3.3 Live `kaspad v2.3.0` Native Crash (`0xc0000005`) Under Multi-Worker `9,563.5 tx/s` Spike (Finding 239, Evidence A)

*Runner: **Grok Bot** (distinct from Grok Build, which operates differently).*

- **Window & setup:** `2026-12-20` crash at `13:59:35` Brussels time on our local synced Windows 11 Pro `kaspad v2.3.0` TN10 node (`C:\Users\Fermi\...`) under 4 P2PK worker processes, 2 `64 KB` payload worker processes, and live dApp workloads.
- **Load & fee-market behavior before crash (`108 s`):**
  - Combined throughput: **`9,563.5 tx/s`** (`9,524.2 tx/s` P2PK + `39.2 tx/s` `64 KB` payload = `4.319 MB/s`), **`573,813` accepted transactions**, `259.13 MB` pushed, `4,678.39 tKAS` fees burned.
  - `getFeeEstimate()` peaked at **`289.87 sompi/g` normal (`+190%`)** and **`2,489.67 sompi/g` priority (`+2,390%`)**.
  - Live priority separation on `KCC20_FanIn_N4`: `215 ms` at `25x` and `829 ms` at `squarePlan` vs `30,599 ms` at `1x`.
- **Crash signature (Windows Event Log):**
  - Application Error `Event ID 1000`: `kaspad.exe`, `Exception code: 0xc0000005` (`STATUS_ACCESS_VIOLATION`), `Fault offset: 0x000000000139d9c8`, module timestamp `0x6b22a683`.
  - WER `Event ID 1001` (`APPCRASH`): `Fault bucket 1690187984660307644`, type `4`; minidump generated.
- **Pre-crash telemetry (`13:56:26`) & recovery:**
  - `kaspad` WS `10,603 MB`, PM `14,089.8 MB`, `4,171` handles, system RAM `74.02%`, `C:\` free `278.12 GB` — well below OOM or disk limits, pointing to a native memory-safety/concurrency fault under extreme multi-connection RPC/mempool load rather than hardware exhaustion.
  - Local keeper restarted `kaspad.exe` automatically at `14:00:22` (`47 s` after crash) into RocksDB replay.
- **Counter:** Local TN10 `v2.3.0` node. Not Pulse's count.

> **Update (see Section 9 / Finding 242 — run with Grok Bot):** Later forensic minidump and Windows Event Log analysis (**Finding 242**, Section 9 below) traced `0x139d9c8` to `rayon-core-1.12.1` (`WorkerThread::steal`) and `0x1585f00` to `tokio-1.42.1`/`mio-1.0.2` (`Events::clear`) on our `i7-13700K` running a `2023-09-08` BIOS (`1402`) with unpatched microcode `0x011D`, where older `kaspad v2.1.0` (`20x`) and unrelated Windows/dev processes (`MsMpEng.exe`, `TiWorker.exe`, `rustc.exe`) also hit `0xc0000005`. Therefore, these crashes are **not** confirmed as a `rusty-kaspa v2.3.0` bug and should not be cited as one until re-tested on patched microcode (`0x12B`/`0x12F`+) or a second machine.

### 3.4 3-Hour Soak Stopped at Cycle 12 of 18 — Third `0xc0000005` Crash & Pool-Exhaustion Fall-Off (Finding 240, Evidence A)

*Runner: **Grok Bot** (distinct from Grok Build, which operates differently).*

Our detached 3-hour soak on our local synced Windows 11 Pro `kaspad v2.3.0` TN10 node (`C:\Users\Fermi\...`; 4 P2PK worker processes, 2 `64 KB` payload worker processes, one dApp engine) started at `14:29:33` Brussels time and ended early at `16:33:40` in cycle 12 of 18 (`7,447 s` elapsed, 11 cycles completed). `kaspad.exe` crashed three times today with the identical signature (Application Error `Event ID 1000`, `0xc0000005`, fault offset `0x000000000139d9c8`, module timestamp `0x6b22a683`): `13:59:35` (launch-verification spike, ~`9,563.5 tx/s`, Finding 239), `14:30:54` (~32 s into the cycle 1 spike, on a freshly restarted node at `1.38 GB` WS) and `16:32:08` (cycle 12 sustained phase, at the ~`100 tx/s` level the soak had settled into, system RAM ~`58%`). The third crash shows the fault is not limited to extreme spikes. The Event Log also holds an earlier `0xc0000005` at `03:34:09` with a different offset (`0x0000000001585f00`), outside this soak. The keeper restarted `kaspad` at `16:32:37`; wRPC listened again ~`16:59` and the node was synced by `17:00`.

- **Why the orchestrator stopped:** an unhandled `WebSocket is not connected` error at the start of cycle 12 recovery (`16:33:40`). Our orchestrator had no RPC reconnect path, so it exited instead of waiting for the restarted node. Our fault, not the node's.
- **Why throughput fell from `667.7` to ~`100 tx/s`:** checked in the orchestrator log, not guessed. At every pool refill from cycle 2 onward the P2PK and payload pools had `0` healthy UTXOs left (`p2pk3` had 25 once, `payload0/1` had 5/3 once), and each refill added only 25 (P2PK) or 16 (payload) UTXOs per pool per cycle. Cycle 1 burned through the pre-split pools; afterwards workers mostly re-submitted from exhausted chains, which shows up as `double_spend` and `already_in_mempool` churn. Per-cycle combined tx/s: `667.7, 14.3, 127.7, 114.7, 108.9, 103.7, 102.1, 105.7, 108.1, 104.7, 94.3`. Cycle 2 was lowest because its first refill only ran in its recovery phase.
- **Totals (checkpoint `16:33:40`):** `1,261,880` submitted, `844,197` accepted, `417,683` rejected; P2PK accepted `818,075`, `64 KB` payload accepted `22,160`; dApp `3,954` confirmed / `3,314` rejected / `8` timeouts; `1,618.58 MB` sent; `44,110.13 tKAS` fees. Fee peaks `734.96 sompi/g` normal and `6,220.55 sompi/g` priority (cycle 1); later cycles peaked at `196–431` normal and `1,201–3,660` priority.
- **Rejection histogram:** `double_spend` `247,932`, `already_in_mempool` `140,007`, `mempool_orphan` `28,278`, `rpc_disconnected` `889`, `script_or_covenant_verify` `566`, other (truncated messages) `11`.
- **dApp results (confirmed / rejected / timeout):** `AmmPool_Swap` `1,602/0/1` (p50 `409–417 ms` all tiers); `KOC2_64KB` `1,065/0/4` (1x p95 `4,108 ms`, squarePlan p95 `1,240 ms`); `KCC20_Std_N2` `642/0/0`; `KCC20_FanIn_N4` `630/0/0` (1x max `82,073 ms` vs squarePlan max `2,502 ms`); `vault.sil` `9/1,374/1`; `peg.sil` `6/1,374/1`; `seal_escrow_N6` `0/566/1` (all signature-script verify failures). The `vault`/`peg` rejection messages were truncated by our logger, so their exact reason is not recorded.
- **Memory-sampling bug (ours):** the checkpoint's `maxKaspadWsMb` read `2,360.7`, but a live read at `15:11` showed `kaspad` WS `4,114 MB`; the sampler most likely kept tracking the pre-restart PID. The watchdog's own `ok` flag also stayed `false` through healthy samples. Treat the soak's in-run `kaspad` RAM numbers as unreliable.
- **Sweep & cleanup:** `5,233.46 tKAS` swept back to our desk wallet in 60 txs (≤40 inputs each); all 21 ephemeral keys re-checked live at `0` UTXOs / `0.0000 tKAS`. Coins still locked in contracts (the AmmPool covenant, whose state was not persisted when the orchestrator died, and `vault`/`peg`/escrow/KCC-20 contract UTXOs) were left on TN10 and not quantified. Run folder and key files deleted.
- **`kaspad` after (`17:01`):** WS `1,234.5 MB`, PM `1,884.7 MB`, `4,606` handles, system RAM `37.61%`, `294.01 GB` free on `C:\`, synced.
- **Counter:** Local TN10 `v2.3.0` node. Not Pulse's count.

> **Update (see Section 9 / Finding 242 — run with Grok Bot):** Later forensic minidump and Windows Event Log analysis (**Finding 242**, Section 9 below) traced `0x139d9c8` to `rayon-core-1.12.1` (`WorkerThread::steal`) and `0x1585f00` to `tokio-1.42.1`/`mio-1.0.2` (`Events::clear`) on our `i7-13700K` running a `2023-09-08` BIOS (`1402`) with unpatched microcode `0x011D`, where older `kaspad v2.1.0` (`20x`) and unrelated Windows/dev processes (`MsMpEng.exe`, `TiWorker.exe`, `rustc.exe`) also hit `0xc0000005`. Therefore, these crashes are **not** confirmed as a `rusty-kaspa v2.3.0` bug and should not be cited as one until re-tested on patched microcode (`0x12B`/`0x12F`+) or a second machine.


### 3.5 Crash-Isolation Campaign — Pure P2PK Reproduces `0xc0000005` While Pure `64 KB` Payloads & Pure Covenants Stay Crash-Free (Finding 241, Evidence A)

*Runner: **Grok Bot** (distinct from Grok Build, which operates differently).*

- **Fixes verified before running:** Added WebSocket reconnect/sync recovery, live `Get-Process kaspad` PID sampling (fixing the stale-PID bug from Finding 240), right-sized per-worker UTXO pools with auto-refill, and on-disk `AmmPool` state persistence.
- **Phase-by-phase results (`17:38:03`–`18:20:43` Brussels time):**

| Phase | Workload | Duration | Submitted / Accepted | Avg TPS | Data / Fees | Max `kaspad` WS / Sys RAM | Outcome |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| Phase A | Pure P2PK (4 workers) | `390.6 s` | `741,263` / `722,648` | `1,850.1` | `141.28 MB` / `5,975.86 tKAS` | `4,975.5 MB` / `58.83%` | **CRASH at `17:44:13`** (`0xc0000005`, `0x000000000139d9c8`, `0x6b22a683`; 4th today) |
| Phase A Confirm | Pure P2PK (4 workers, fresh `kaspad`) | `391.2 s` | `904,959` / `728,937` | `1,863.3` | `142.51 MB` / `6,987.43 tKAS` | `3,186.8 MB` / `51.52%` | **Crash-free** (peaked `3,446.4 tx/s`) |
| Phase B | Pure `64 KB` payloads (`20->40->60->80 tx/s`) | `631.7 s` | `31,174` / `24,397` | `38.6` | `1,529.58 MB` / `7,526.02 tKAS` | `5,134.9 MB` / `58.40%` | **Crash-free** (peak fee `192.85` / `732.39 sompi/g`) |
| Phase C | Pure SilverScript covenants (no P2PK/64 KB) | `654.9 s` | `4,846` / `1,053` confirmed | `1.6` | `0.73 MB` / `239.02 tKAS` | `5,816.4 MB` / `60.17%` | **Crash-free** (`AmmPool` `997/0`, `peg` `54/0`, `vault` `2/3,739`, `escrow` `0/54`) |

- **Background process & miner impact (read-only check):** Local `sixpack.wtf` / Till HTTP server had zero connections to `kaspad`. Our desk `watch-kvot-pool` supervisor manages `7` stock `kaspa-miner` processes (gRPC) and `2` wRPC `node` processes (`a1`/`a2`); the `17:44:13` crash interrupted them for ~`4 min` until `watch-kvot-pool` automatically restarted all `7` miners and `a1`/`a2` at `17:48:15`–`17:48:16`. Checking `watch-kaspad-down.log` also confirmed **3 crashes at the exact same offset `0x000000000139d9c8` on `2026-12-19`** (`20:43:24`, `20:46:32`, `23:19:59`) prior to today's Grok Bot runs, plus `1` crash at `0x0000000001585f00` at `2026-12-20 03:34:09`.
- **Sweep & post-run state:** Swept `7,940.96 tKAS` across `38` txs back to our desk wallet; all `23` ephemeral keys verified at `0` UTXOs / `0.0000 tKAS`. One brief failed Phase C init attempt (missing `KCC20FanIn8.compiled.json` before copying it) left a small initial `AmmPool`/`vault`/`peg` genesis (~20 tKAS) on TN10. Post-run `kaspad` synced at WS `5,809.2 MB`, PM `6,447.0 MB`, `3,889` handles, `7` stock miners active, system RAM `58.06%`, `291.78 GB` free on `C:\`.
- **Counter:** Local TN10 `v2.3.0` node and Windows Application Event Log. Not Pulse's count.

> **Update (see Section 9 / Finding 242 — run with Grok Bot):** Later forensic minidump and Windows Event Log analysis (**Finding 242**, Section 9 below) traced `0x139d9c8` to `rayon-core-1.12.1` (`WorkerThread::steal`) and `0x1585f00` to `tokio-1.42.1`/`mio-1.0.2` (`Events::clear`) on our `i7-13700K` running a `2023-09-08` BIOS (`1402`) with unpatched microcode `0x011D`, where older `kaspad v2.1.0` (`20x`) and unrelated Windows/dev processes (`MsMpEng.exe`, `TiWorker.exe`, `rustc.exe`) also hit `0xc0000005`. Therefore, these crashes are **not** confirmed as a `rusty-kaspa v2.3.0` bug and should not be cited as one until re-tested on patched microcode (`0x12B`/`0x12F`+) or a second machine.

## 4. Live Covenant Suites, Hardening Fixes & Composability (Evidence A)

| Contract / Suite | Verified live `v2.3.0` outcome | Finding |
| --- | --- | --- |
| `pow-rail` `seal_escrow.sil` & `seal_escrow_hardened.sil` (`264 B`) | Re-verified 2-in/1-out satisfaction exploit on original `seal_escrow.sil` (`266 ms`); hardened `seal_escrow_hardened.sil` (`tx.outputs[this.activeInputIndex]`) rejected the exploit on-chain while confirming honest batch releases. Scaled batch settlements across `N = 5, 10, 20, 40` up to exact live ceiling **`N_max = 255` confirmed** (`nodeMass 495,642`, `329 ms`, `nodeMass(N) = 1,707 + 1,937 * N`), with `N = 256` rejected by script verification and `N = 262` hitting `compute mass 509,201 > 500,000` | [223](FINDINGS.md), [225](FINDINGS.md), [234](FINDINGS.md) |
| `pow-rail` `seal_escrow_koc2.sil` (`256 B`) & `kaspa-ots-note` `KOC2` | Anchored `KOC2` payloads up to `249,000 B` (`4/4` `getBlocks` byte-for-byte + SHA-256 + Schnorr PASS). Proved atomic covenant + large `KOC2` settlement for **`65,536 B`** (`323 ms`, `nodeMass 132,542`) and **`200,000 B`** (`1,102 ms`, `nodeMass 401,470`) with 100% `getBlocks` round-trip verification, plus stateful `covenantId` `promise-pass.sil` `claim()` + `65,536 B` `KOC2` (`310 ms`) | [232](FINDINGS.md), [235](FINDINGS.md) |
| `kas-vault-lab` oracle `datasig` & bearer suite | Full live lifecycles for `clock-probe.sil`, `clock.sil` (early-spend rejected, mature spend confirmed after `25` DAA), `vault.sil` (`12,493 B`, `3/3` negative oracle rejections, `mint`, `move`, `repay/burn`, `withdraw`, underwater `liquidate`), `peg.sil` (`9,369 B`, full genesis-to-withdraw lifecycle), and `promise-pass.sil` (`669 B`, `7/7` adversarial `pass` rejections + honest `pass` + `5/5` adversarial `claim` rejections + honest `claim`) | [218](FINDINGS.md), [226](FINDINGS.md), [233](FINDINGS.md) |
| `sixpack.wtf` `KCC-20` fan-in & `AmmPool.sil` (`281 B`) | Diagnosed earlier `N >= 4` rejection to hardcoded `MAX_DELEGATES = 2` in `kcc20.ag`; proved higher-fan-in SilverScript variants live for `N = 4, 5, 6, 8`, `8 -> 1`, `10 -> 2`, and `9 -> 9` on a `10,397 B` script (`nodeMass 193,482`). `AmmPool.sil` passed `5/5` adversarial rejections, `3/3` honest swaps (including mid-`64 KB`-burst swap using hardened `squarePlan` in `374 ms`), and clean LP `close()` reclaiming `100%` of reserves | [218](FINDINGS.md), [228](FINDINGS.md), [230](FINDINGS.md) |

## 5. Practical `v2.3.0` / SDK Catches Documented Today

1. **`tx.version = 1` P2PK fee sponsors** must set `sigOpCount: 0` and `computeBudget >= 10` (because script-unit limit is `9,999 + 10,000 * cb`).
2. **`kaspa-wasm` `CovenantBinding` handle consumption:** passing a `CovenantBinding` instance to `TransactionOutput` consumes the handle; reusing it silently drops `output.covenant`. Always construct a fresh `CovenantBinding` per tx attempt.
3. **Mempool-gated fee helpers:** any tool that gates congestion mode solely on `getServerInfo().mempoolSize` or `getMempoolEntries()` stays blind on `v2.3.0`; fall back to `getFeeEstimate()` and use single-txid `getMempoolEntry` when checking residency of a known txid.

## 6. Complete List of `2026-12-20` Commits Across Our Repos

### `STP-KAS/tn-master`
- [`a589a40`](https://github.com/STP-KAS/tn-master/commit/a589a407c0d794a4499a3d91abef290a03dc5f57) — Findings 205–207: live `pow-rail` `seal_escrow`, 2-in/1-out exploit, races, and pruning cutoff (v2.1.0)
- [`8bd1a79`](https://github.com/STP-KAS/tn-master/commit/8bd1a79b81c6a99a97c54d492be533e4b1ce8d53) — Findings 208–209: independent OTS review & live `KOC2`-scale benchmark (v2.1.0)
- [`581c6c0`](https://github.com/STP-KAS/tn-master/commit/581c6c02620fa0a8090858c3cd0c62884d134e20) — Findings 210–211: `sixpack.wtf` `congestion-fee.mjs` audit & 3-endpoint fee-oracle waves (v2.1.0)
- [`c85d9ea`](https://github.com/STP-KAS/tn-master/commit/c85d9ea7419b6ab8753be0a7658d43772e1a3552) — Findings 212–213: live `kas-vault-lab` covenant lifecycles & adversarial audit (v2.1.0)
- [`8a8ef4e`](https://github.com/STP-KAS/tn-master/commit/8a8ef4ecd8943546b6e59894526b2581790165f6) — Findings 214–215: live `KCC-20` `borrowedReceive` & `AuthorityMint` lifecycle (v2.1.0)
- [`a79b037`](https://github.com/STP-KAS/tn-master/commit/a79b037e6d1702c24668433bba69740fd3c20be8) — Findings 216–218: local `v2.3.0` transient mass, congestion wave, fee tiers, and live covenants
- [`2247131`](https://github.com/STP-KAS/tn-master/commit/22471314aee4028084b919483f224c9e7aa07a0f) — Findings 219–221: `v2.3.0` exact upper mass cliff, 5-min sustained saturation, and combined covenant latencies
- [`2d0e2ec`](https://github.com/STP-KAS/tn-master/commit/2d0e2ec8db013069cc0366712415293878605ed4) — Findings 222–224: `v2.3.0` mempool limits, `pow-rail` re-check, and endurance resource telemetry
- [`3c53c69`](https://github.com/STP-KAS/tn-master/commit/3c53c697d511b8b7537bacff27699a827c1ceb1d) — Findings 225–227: hardened `seal_escrow`, `v2.3.0` oracle covenants, 1,000-tx chain & mempool proof
- [`b70a92f`](https://github.com/STP-KAS/tn-master/commit/b70a92f6099ff25467967bdba66a49f58d494607) — Findings 228–230: `v2.3.0` `KCC-20` fan-in, hardened fee-helper burst, and `AmmPool` covenant proof
- [`82ece6b`](https://github.com/STP-KAS/tn-master/commit/82ece6b8538ccc34eee9ad9af9c84a406a18f73f) — Findings 231–233: `v2.3.0` script/budget cliffs, `KOC2` large-payload, and `promise-pass.sil`
- [`b15253d`](https://github.com/STP-KAS/tn-master/commit/b15253d86e8ac188adf8d60e10723ef4b9566002) — Findings 234–235 & this consolidated `2026-12-20` `v2.3.0` live field report
- [`1328034`](https://github.com/STP-KAS/tn-master/commit/1328034924dc963980ea37d5a6bb494a077c9042) — Finding 236: 43-min congested competing-fee-tier endurance & priority matrix
- [`33b6e53`](https://github.com/STP-KAS/tn-master/commit/33b6e53d99af5462a20148766248f4e0603442b8) — Findings 237–238: `v2.3.0` graduated TPS/mass ramp, 60 s multi-dApp collision, and `kaspad` idle RAM sample
- [`2f3a8ab`](https://github.com/STP-KAS/tn-master/commit/2f3a8abe11f82a1d41df482f845a370424e2f615) — Finding 239: native `kaspad v2.3.0` crash (`0xc0000005`) under `9,563.5 tx/s` spike
- *(This commit)* — Finding 240: 3-hour soak stopped at cycle 12 of 18, third `0xc0000005` crash at the same offset

- `207fff8` — Note Grok Bot runner attribution on 2026-12-20 TN10 v2.3.0 logs (Findings 236–240)

### `STP-KAS/pow-rail`
- [`48e727b`](https://github.com/STP-KAS/pow-rail/commit/48e727be995121824275d510720031296afa9e7c) — Live TN10 `seal_escrow.sil`, 2-in/1-out exploit, and pruning probe
- [`1cd3469`](https://github.com/STP-KAS/pow-rail/commit/1cd3469e633dd793606d366bc78d52c2695b1534) — TN10 `v2.3.0` live re-verification report for `seal_escrow.sil`
- [`5e1c073`](https://github.com/STP-KAS/pow-rail/commit/5e1c0735b7614b3fe7711d4d1bfb73c0611953ac) — Add `seal_escrow_hardened.sil` and live `v2.3.0` proof
- [`70b218f`](https://github.com/STP-KAS/pow-rail/commit/70b218f94275ba44969b2188831f80d71f2cba69) — Add `seal_escrow_hardened.sil` batch scaling (`N_max = 255`), `seal_escrow_koc2.sil`, and `KOC2` composability proof

### `STP-KAS/kas-vault-lab`
- [`f19a60a`](https://github.com/STP-KAS/kas-vault-lab/commit/f19a60a1d96e3c4cb9920e0859a59de14b9099c2) — Live public TN10 `v2.1.0` covenant execution and adversarial audit
- [`074dd7a`](https://github.com/STP-KAS/kas-vault-lab/commit/074dd7a055a1c82aeece2248b1fc54ccc080b169) — Live TN10 `v2.3.0` covenant execution under active congestion
- [`119141e`](https://github.com/STP-KAS/kas-vault-lab/commit/119141e1c6f939b18dcfd3c11e3a7cb2b145214d) — TN10 `v2.3.0` covenant latency report under combined saturation
- [`9fb5156`](https://github.com/STP-KAS/kas-vault-lab/commit/9fb5156ad60cf2af46e5007d4e1877608db819bf) — Live TN10 `v2.3.0` oracle `datasig` `vault`/`peg`/`clock` lifecycle report
- [`4289171`](https://github.com/STP-KAS/kas-vault-lab/commit/4289171bb545b8840e91cc38221afba95387ff53) — TN10 `v2.3.0` honest & adversarial `promise-pass.sil` verification

### `STP-KAS/sixpack.wtf`
- [`c23c6ca`](https://github.com/STP-KAS/sixpack.wtf/commit/c23c6ca61b2fc7b40a1dda6c881e4d2681ea1b0e) — Audit report for `1984/congestion-fee.mjs` and multi-endpoint fee oracle
- [`53cda0a`](https://github.com/STP-KAS/sixpack.wtf/commit/53cda0a1cc98cd06852dd14d818eb8f8887f346a) — Live `v2.1.0` `KCC-20` `borrowedReceive` and `AuthorityMint` report
- [`cd94097`](https://github.com/STP-KAS/sixpack.wtf/commit/cd940970b4b229cf40effe442a88b5335f9e5169) — Live `v2.3.0` `congestion-fee`, `dex-pool`, and `KCC-20` stress report
- [`aad81ac`](https://github.com/STP-KAS/sixpack.wtf/commit/aad81acf81489a5f515c80322331e65f6e083eb3) — `v2.3.0` 5-min sustained saturation, `congestion-fee`, and multi-input `KCC-20` report
- [`9bf554f`](https://github.com/STP-KAS/sixpack.wtf/commit/9bf554f8118d7dedf6e542aa91c25cca7cbc9781) — Harden `congestion-fee` for `v2.3.0` omitted `mempoolSize`, add `AmmPool.sil` and live `v2.3.0` report

### `STP-KAS/kaspa-ots-note`
- [`9aff30e`](https://github.com/STP-KAS/kaspa-ots-note/commit/9aff30e598d731c9081796d2f07e08e13e73f76a) — Findings 27–28: independent OTS review & live `KOC2`-scale tests
- [`be44cc9`](https://github.com/STP-KAS/kaspa-ots-note/commit/be44cc9848c1486c107fd478323def521aa7bd92) — TN10 `v2.3.0` `KOC2` large-payload anchoring report & payload helper

### `STP-KAS/kaspa-master-file`
- Receipts: [`0c45dfc`](https://github.com/STP-KAS/kaspa-master-file/commit/0c45dfcfa5bfc3a3bb743517b7976074234e84cd), [`c97bdd6`](https://github.com/STP-KAS/kaspa-master-file/commit/c97bdd6062413941cbda294d53babcaac4fdfcf9), [`f47dad7`](https://github.com/STP-KAS/kaspa-master-file/commit/f47dad7c5bd76aee9a686397ef12ab140df2e5d5), [`4ded34e`](https://github.com/STP-KAS/kaspa-master-file/commit/4ded34e0abca4a6d6a5c879f4085775df8aacd91), [`5306017`](https://github.com/STP-KAS/kaspa-master-file/commit/5306017ff29a28a9b2f287910765bf47965b69c7), [`418e5f7`](https://github.com/STP-KAS/kaspa-master-file/commit/418e5f7bcad6579db914f7c821d6b6ebe20d2abd), [`4e2167f`](https://github.com/STP-KAS/kaspa-master-file/commit/4e2167f7e023746fc4dd7e01ee216e8c0e7a3da7), [`cd57a15`](https://github.com/STP-KAS/kaspa-master-file/commit/cd57a156c68b5ffa4b2ae49e6b887b4e31126e5c), [`2192418`](https://github.com/STP-KAS/kaspa-master-file/commit/2192418eb11a198c6a96cb81de2f7bbd46c0ede5) (plus the Finding 240 receipt appended after this commit)
- `91e2e05` — Note Grok Bot runner attribution on 2026-12-20 TN10 v2.3.0 receipts (Findings 236–240)

## 7. Honest Caveats & Open Items

- **Single-node local TN10 observation (Evidence A for this node, C for mainnet/multi-node):** All `v2.3.0` runs targeted one synced local Windows 11 Pro `kaspad v2.3.0` TN10 node; multi-node propagation under `200–249 KB` payloads was not measured here.
- **`N = 256` script-verification boundary:** In `seal_escrow_hardened.sil` batch scaling, `N = 255` confirmed (`nodeMass 495,642`) while `N = 256` failed script verification (`false stack entry at end of script execution`) two escrows below the `500,000` compute-mass ceiling; tracing whether that `256` boundary lives in SilverScript's compiled bytecode or the VM's index encoding remains open.
- **Contract-enforced / probe dust:** Sealed `vault`/`peg` (`0.2 tKAS` each), `clock` (`0.5 tKAS` each), and 6 rejected over-limit P2SH script-cliff probes (`0.30 tKAS`) left small unspendable dust UTXOs on TN10 by design; all ephemeral P2PK keys and all Sprint 12 contract addresses were swept to `0.0000 tKAS`.
- **Untouched reference files:** `pow-rail/code/covenant/seal_escrow.sil`, `sixpack.wtf/1984/covenant/kcc20.ag`, and `kaspa-ots-note/sim/pack.mjs` were deliberately kept untouched to preserve reproducibility of earlier runs.
- **Shared bank UTXO depletion & `kaspad` WS RAM retention in Finding 236:** In the 43-minute competing-fee-tier endurance run, shared bank UTXO fragmentation starved Phase 2 filler top-ups, `seal_escrow_hardened` batch settles, and `512/512` Phase 2 `KOC2` race loops—for our next graduated TPS ramp, each workload should hold an isolated pre-split UTXO pool with automated background consolidation. `kaspad` WS RAM also rose from `7.38 GB` to `10.04 GB` (`PM 12.30 GB`) and did not release during the `90 s` cooldown (zero handle leaks; `264.47 GB` free on `C:\`), which we should watch across a longer post-run idle window.
- **Graduated ramp & collision (Findings 237–238):** Our single Node/WASM client process topped out at ~1,000 tx/s, so the P2PK ramp did not find a node limit; rejection reasons in the 1,500 tx/s and "max" steps were not logged. Only 1 of 3 collision spikes ran, with background load too light to move feerates; per-workload pools of 20 x 15 tKAS were too small for squarePlan fees, and `seal_escrow_hardened` settles on resumed escrow UTXOs failed signature checks. The scripted 5-minute cooldown did not run; `kaspad` WS held at ~10.64 GB after ~6.6 min idle. For the 3-hour soak: several client processes, logged rejection reasons, pools sized from measured squarePlan fees with automatic refill, fresh escrows each run, and a scheduled idle window that is not tied to the load script finishing.
- **Native `kaspad v2.3.0` crash at `9,563.5 tx/s` (Finding 239):** Pushing 4 P2PK workers + 2 `64 KB` payload workers + live dApps simultaneously triggered a native `0xc0000005` (`STATUS_ACCESS_VIOLATION`, fault offset `0x000000000139d9c8`) at `13:59:35` while RAM (`74.02%`) and disk (`278.12 GB` free) were well within headroom. For the 3-hour soak we cap our multi-process spike rate below that cliff and keep the hardware/health watchdog active.
- **3-hour soak (Finding 240):** `kaspad v2.3.0` hit the same `0xc0000005` at offset `0x000000000139d9c8` three times today, the last at only ~100 tx/s, so the fault is not just a spike cliff; we have minidumps but no symbolized stack yet. Our soak completed only 11 of 18 cycles: it had no RPC reconnect, refilled its pools far too slowly after cycle 1, sampled `kaspad` memory from a stale PID, and truncated `vault`/`peg` rejection messages. AmmPool and other contract-locked test coins remain on TN10, unquantified. We fix those before any re-run.
- **Crash-isolation campaign (Finding 241):** Pure P2PK reproduced `0xc0000005` at `0x000000000139d9c8` (4th time today, and `watch-kaspad-down.log` shows 3 identical crashes on `2026-12-19` before our `2026-12-20` Grok Bot runs), while pure `64 KB` payloads (`1.53 GB`) and pure SilverScript covenants stayed crash-free. The pure-P2PK confirmation repeat did not crash (1/2 repro), and two background wRPC `node` processes (`a1`/`a2`) plus `7` stock miners were active during the crash window; a symbolized PDB stack trace and an A/B run with `a1`/`a2` paused remain open items. `vault.sil` (`3,739` mempool-orphan rejections) and `seal_escrow_N6` (`54` script-verify failures) also still need runner-side fixes.

---

## 9. Zero-Downtime Forensic Symbolization of `kaspad.exe v2.3.0` Crashes (Finding 242 — Run with Grok Bot)

To determine what code sits behind `0x000000000139d9c8` (and `0x0000000001585f00`) without knocking our desk miners offline, we performed a read-only forensic inspection of `C:\Users\Fermi\Documents\kaspa\groks-wallet\bin\v2.3.0\kaspad.exe` (timestamp `0x6b22a683`, `rustc` commit `20ddd01716a87c0fcf06ae4752d85a4abc15bcdf`, CodeView PDB `kaspad.pdb`, no local `.pdb` present), 4 local Windows minidumps from `C:\Users\Fermi\AppData\Local\CrashDumps\`, Windows Application/System Event Logs, and our local `kaspad-appcrash-journal.jsonl` / `watch-kvot-pool.log` (all temporary copies deleted afterward).

### Symbolized `v2.3.0` Crash Offsets (`2026-12-16 15:07`–`2026-12-20 17:44`, `30` Event ID 1000 crashes, all `0xc0000005`) [Evidence A]

| Offset (RVA) | Count | `.pdata` Function Bounds | Identified Crate / Source / Location | Faulting Instruction & Observed State |
| --- | ---: | --- | --- | --- |
| `0x139d9c8` | 24 (80%) | `0x139d8a0..0x139da4b` (`427 B`) | `rayon-core-1.12.1\src\registry.rs:885` (`WorkerThread::steal`, calling `crossbeam-deque-0.8.5\src\deque.rs:64` at `0x13a08f0`) | `mov rax, QWORD PTR [r12]` (READ `0xffffffffffffffff`). In all 3 analyzed dumps (`19 Dec 20:43`, `20 Dec 16:32`, `20 Dec 17:44`), `RDI` started at `caller_RBP - 0x60` (first loop `start..24` completed cleanly) yet shifted by `+0x60` to `caller_RBP` before the second loop `0..start` loaded `R12 = [caller_RBP] = -1`. |
| `0x1585f00` | 2 | `0x1585e30..0x15861a7` (`887 B`) | `tokio-1.42.1\src\runtime\io\driver.rs` / `mio-1.0.2\src\event\events.rs:212:9` (`Events::clear`) | `movups XMMWORD PTR [rcx+0xc], xmm0` (WRITE `0x40c`). `RDX` (`[rsi+0x18]`) was `0x400` (capacity) while `R8` (`[rsi+0x20]`) was heap ptr `0x4f9320c0000`, yielding corrupted length `R9 = 0x9f26417fffe0`. |
| `0x1a24725` | 3 | `0x1a24700..0x1a24a19` (`793 B`) | `RocksDB db/compaction/compaction_iterator.cc` | `mov rax, QWORD PTR [rcx+0x2b8]` |
| `0x1a1905a` | 1 | `0x1a19000..0x1a192b1` (`689 B`) | `RocksDB` blob region | `call QWORD PTR [rax+0xc0]` |

### Log Correlation & Host-Wide Hardware Context [Evidence A observations; Evidence B root-cause hypothesis]
- **19–20 Dec logs:** All 3 `2026-12-19` crashes (`20:43:24`, `20:46:32`, `23:19:59`) and `2026-12-20 03:34:09` happened during quiet TN10 block sync (`13.9–14.9 u-tps`, `0` RPC txs/s, `7` stock miners + `2` KVOT vote slots active, zero pre-crash error/warning/OOM lines).
- **Host-wide `0xc0000005` pattern:** Prior `v2.1.0\kaspad.exe` already had `20` `0xc0000005` crashes (`2026-12-01`–`2026-12-16 12:34`), and unrelated processes on the same machine also crashed with `0xc0000005` in the last 14 days: `MsMpEng.exe` (`3x`), `TiWorker.exe` (`1x`), and `rustc.exe` (`2x`). Zero third-party DLLs were loaded in `kaspad.exe` (34 standard System32 DLLs only).
- **Unpatched Raptor Lake microcode:** The host runs a **13th Gen Intel Core i7-13700K** (16C/24T) on BIOS `1402` dated **`2023-09-08`** with microcode **`0x011D`** (predating Intel's `0x129`/`0x12B`/`0x12F` Vmin-Shift fixes; `0` `WHEA-Logger` errors in 30 days).
- **Conclusion & caveat:** Do **not** file `0x139d9c8` upstream as a confirmed `rusty-kaspa v2.3.0` defect until tested on a different machine (e.g., AMD Ryzen / Linux) or after updating BIOS/microcode to `0x12B`/`0x12F`. The repeatable `+0x60` `RDI == caller_RBP` shift across 3 independent `0x139d9c8` dumps remains an open question pending cross-host verification.

## 10. Post-BIOS `1846` / Microcode `0x0133` 30-Minute Pure P2PK Stability Check (Finding 243)

- **Runner:** **Grok Bot** (distinct from Grok Build, which operates differently).
- **Platform update:** Updated our Windows 11 Pro `i7-13700K` desk host (`ASUS TUF GAMING Z790-PLUS WIFI`, `C:\Users\Fermi\...`) from BIOS `1402` (`2023-09-08`, microcode `0x011D`) to **BIOS `1846`** (`2026-10-16`, Intel microcode **`0x0133`**), booted at `19:24:01` Brussels time. Pre-flight at `20:08:09` verified `kaspad v2.3.0` synced (working set `2,560.9 MB`), all `7` stock CPU miners and both KVOT vote slots (`a1`/`a2`) active, `298.49 GB` free on `C:\`, `57.04%` system RAM, and `0` `kaspad.exe` Event ID 1000 crashes since boot (`1` unrelated `AUDIODG.EXE` / `dtstech64.dll` `0xc0000409` at `19:24:11` during Windows boot).
- **Workload & outcome (`20:15:45`–`20:48:00`, `2,029.2 s` total / `1,935.0 s` across 15 sequential `120 s` pure-P2PK stages):**
  - **Result:** **Crash-free (`0` crashes, `0` new Event ID 1000 entries, `0` new minidumps).** `kaspad.exe` stayed on the same process ID from start to finish and remained synced throughout.
  - **Throughput & volume:** `1,623,179` submitted / **`1,119,591` accepted** / `503,588` rejected (`double_spend` `184,549`, `already_in_mempool` `240,139`, `mempool_orphan` `78,900`), `218.88 MB` sent, `9,641.82 tKAS` fees, peak fee `134.90` normal / `159.05` priority `sompi/g`, overall average `551.7 tx/s`, **peak 30 s rolling `3,305.5 tx/s`**.
  - **Wave breakdown:** Wave 1 ran at full Phase A load (`1,379.9 -> 2,494.3 -> 539.3 -> 589.8 -> 1,247.1 avg tx/s`, `801,202` accepted in ~`10.7 min`, surpassing the `6.5 min` window where pre-BIOS Phase A crashed at `0x139d9c8`). Waves 2–3 ran at reduced rate (`699.8 -> 104.2 -> 136.9 -> 106.1 -> 456.3 -> 717.7 -> 188.5 -> 14.4 avg tx/s`) and dropped to `0 tx/s` for the final two `120 s` stages after the ephemeral desk seed pool depleted.
  - **Hardware guard:** Peak `kaspad` WS `6,690.0 MB` (post-run `5,858.7 MB`), peak system RAM `73.89%`, min `C:\` free `297.96 GB`; zero guard breaches and zero interruption to background miners/KVOT.
  - **Sweep & cleanup:** All `5` ephemeral roles swept back to our desk wallet (`269.60 tKAS` in `9` initial txs + `~70.28 tKAS` batch pass + `207.02 tKAS` in `31` RBF txs) and verified at **`0` UTXOs / `0.0000 tKAS`**; all temporary scripts and key files deleted on both hosts.
- **Honest caveats:** A single 30-minute pure-P2PK verification (with Waves 2–3 throttled by UTXO pool depletion) is strong first evidence supporting the Finding 242 BIOS/microcode attribution, but it is **not** yet equivalent to a multi-hour full-rate soak or multi-day uptime check. Counter is local TN10 `v2.3.0` node. Not Pulse's count.

## 11. Post-BIOS `1846` / Microcode `0x0133` 60-Minute Sustained Pure P2PK Soak (Finding 244)

- **Runner:** **Grok Bot** (distinct from Grok Build, which operates differently).
- **Pre-flight (`21:04:44`):** Windows 11 Pro `i7-13700K` (`ASUS TUF GAMING Z790-PLUS WIFI`, `C:\Users\Fermi\...`) on **BIOS `1846`** (`2026-10-16`, Intel microcode **`0x0133`**), booted `19:24:01`. `kaspad v2.3.0` synced on the same process ID (WS `6,895.7 MB`), `7` stock CPU miners + `2` KVOT vote slots (`a1`/`a2`) active, `296.14 GB` free on `C:\`, `67.93%` RAM, `0` `kaspad` Event ID 1000 crashes / `0` new minidumps since boot.
- **Workload & outcome (`21:14:01`–`22:20:05`, `3,963.4 s` wall / `3,660.9 s` active across `6` × `10 min` waves) [Evidence A]:**
  - **Result:** **Crash-free (`0` crashes, `0` new Event ID 1000 entries, `0` new minidumps).** `kaspad.exe` remained on the same process ID and synced throughout.
  - **Totals:** `5,821,800` submitted / **`3,933,177` accepted** / `1,888,623` rejected, **`1,074.4 avg tx/s`** across `61.0 min` active waves, **peak 30 s rolling `1,983.4 tx/s`**, `768.94 MB` sent, `10,163.41 tKAS` fees, peak fee `169.40` normal / `282.32` priority `sompi/g`.

| Wave | Window (local) | Duration | Accepted txs | Avg tx/s | Peak 30s tx/s | Max WS (MB) | Max RAM (%) | Min `C:\` (GB) | Crashed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `21:14:16`–`21:24:26` | `609.8 s` | `1,196,402` | `1,961.9` | `1,983.4` | `7,756.1` | `74.98%` | `294.31` | No |
| 2 | `21:24:40`–`21:34:47` | `606.9 s` | `353,567` | `582.6` | `1,680.9` | `8,813.6` | `78.87%` | `295.45` | No |
| 3 | `21:35:03`–`21:45:18` | `615.2 s` | `790,922` | `1,285.7` | `1,536.3` | `9,137.5` | `80.35%` | `295.23` | No |
| 4 | `21:45:37`–`21:55:48` | `610.5 s` | `385,994` | `632.2` | `1,367.1` | `10,052.2` | `83.74%` | `295.03` | No |
| 5 | `21:56:07`–`22:06:17` | `610.4 s` | `708,093` | `1,160.1` | `1,223.2` | `10,498.8` | `85.48%` | `294.82` | No |
| 6 | `22:06:33`–`22:16:41` | `608.1 s` | `498,199` | `819.2` | `1,191.8` | `9,570.9` | `83.02%` | `294.80` | No |
| **Total / Peak** | **`21:14:01`–`22:20:05`** | **`3,660.9 s`** | **`3,933,177`** | **`1,074.4`** | **`1,983.4`** | **`10,498.8`** | **`85.48%`** | **`294.31`** | **`0`** |

- **Hardware guard & honest throughput note:** Peak `kaspad` WS `10,498.8 MB` (settled to `8,931.0 MB` post-run), peak RAM `85.48%` (settled to `70.32%`), min `C:\` free `294.31 GB`; zero guard breaches and zero interruption to the `7` stock miners or KVOT slots. Using a dedicated ephemeral reserve key (`4,537.02 tKAS` initial, topped up between waves, split fanout `<= 37` outputs/tx) and adaptive `1.05x`/`1.5x` fees prevented Finding 243's zero-tx depletion across all `6` waves; Waves 2–6 averaged `582.6–1,285.7 tx/s` (below Wave 1's `1,961.9 tx/s`) because mid-wave client slot-healing re-merged confirmed outpoints during mempool backpressure, causing self-inflicted `double_spend`/`mempool_orphan` rejections.
- **Sweep & cleanup [Evidence A]:** Swept all `7` ephemeral roles (`reserve` + `6` workers) back to our desk wallet: `3,843.54 tKAS` (`1` reserve tx) + `9,551.72 tKAS` (`736` normal + `442` RBF worker txs) = **`13,395.25 tKAS`** across **`1,179`** sweep txs. All `7` roles verified at **`0` UTXOs / `0.0000 tKAS`**; all temporary scripts, run directories, and key files deleted on both hosts.
- **External / Public Context [Evidence A public records]:**
  - **`kaspanet/rusty-kaspa` GitHub issues:** `0` public issues matching Windows `0xc0000005` / `WorkerThread::steal` crashes. The only open Windows 11 crash issue, [`#556`](https://github.com/kaspanet/rusty-kaspa/issues/556) (`2024-09-11`), was an unrelated `MSVCP140.dll` Visual C++ Redistributable crash on `v0.15.1`.
  - **`rayon-rs/rayon` GitHub issues:** `0` issues matching `0xc0000005`, `STATUS_ACCESS_VIOLATION`, or `ACCESS_VIOLATION`.
  - **Official Intel Raptor Lake Vmin-Shift advisories:** Intel's [Sep 25, 2024 Root Cause & `0x12B` microcode update](https://community.intel.com/t/intel-core-13th-and-14th-gen-desktop-instability-root-cause-update/127016) and [May 1, 2025 `0x12F` microcode update](https://community.intel.com/t/intel-core-13th-and-14th-gen-vmin-shift-instabilty-update-new-microcode-update-0x12f/132113) document 13th/14th-gen desktop instability on unpatched microcode (our host previously ran `2023-09-08` microcode `0x011D`).
- **Counter:** Local TN10 `v2.3.0` node and Windows Application Event Log. Not Pulse's count.

## 12. Mixed-Workload Phase 1: 7-Family Equal-Feerate Baseline & Fee-Priority Flip Matrix (Finding 245 — Run with Grok Bot)

- **Runner:** **Grok Bot** (explicitly logged per our `2026-12-20` rule, as Grok Build operates differently).
- **Host & software:** Windows 11 Pro (`C:\Users\Fermi\...`), `i7-13700K`, BIOS `1846`, Intel microcode `0x0133`, local synced TN10 `kaspad v2.3.0` (same PID throughout, `7` stock CPU miners + `2` KVOT vote slots running).
- **Counter:** Local TN10 `v2.3.0` node and Windows Application Event Log. Not Pulse's count.
- **Window:** `2026-12-20 23:04:50`–`23:13:00` (Brussels local time).
- **Live families tested simultaneously (`7/7` compiled and confirmed on `v2.3.0`):** `p2pk` (`100,020 g`), `payload_64k` (`65,536 B` `KOC2`, `132,762 g`), `seal_escrow` (`seal_escrow_hardened.sil`, `264 B`, `1,753 g`), `amm_swap` (`AmmPool.sil`, `281 B`, `3,078 g`), `tictactoe` (`CovTTT` `covttt.sil`, `1,806 B`, `3,112 g`; `vprog-tictactoe` RISC0 guest requires a separate `ttd` DA/CUDA prover node not running), `agenc_escrow` (`AgencKas` `escrow.sil`, `6,001 B`, `6,883 g`), and `vault_oracle` (`vault.sil`, `12,493 B`, `212,663 g`).

### Phase 1A (Equal `300 sompi/g`, No Backlog) & Phase 1B (Controlled `37.9`-Block `350 sompi/g` Backlog Wall)

| Family | Script / Mass | Phase 1A Equal `300` (5 bursts) | Phase 1B R1 Equal `300` vs Wall | Phase 1B R2 Cov `1500` vs P2PK/Pay `300` | Phase 1B R3 P2PK/Pay `1500` vs Cov `300` | Phase 1B R4 AMM+TTT `1500` vs Others `300` |
| --- | --- | --- | --- | --- | --- | --- |
| `p2pk` | P2PK / `100,020 g` | `510 ms` (`3.2` DAA) | `2,885 ms` (rk `2.67`) | `387 ms` med / `1,941 ms` p95 (rk `4.67`) | **`247 ms`** (rk **`1.00`**) | `631 ms` (rk `3.50`) |
| `payload_64k` | `64 KB` / `132,762 g` | `510 ms` (`3.2` DAA) | `2,893 ms` (rk `3.00`) | `3,714 ms` (rk `6.67`) | **`247 ms`** (rk **`2.00`**) | `2,073 ms` (rk `4.50`) |
| `seal_escrow` | `264 B` / `1,753 g` | `510 ms` (`3.2` DAA) | `6,138 ms` (rk `6.33`) | **`315 ms`** (rk **`1.33`**) | `3,250 ms` (rk `5.67`) | `510–5,507 ms` (rk `4.00`) |
| `amm_swap` | `281 B` / `3,078 g` | `511 ms` (`3.2` DAA) | `5,949 ms` (rk `4.67`) | **`315 ms`** (rk **`3.00`**) | `1,122 ms` (rk `3.33`) | **`194 ms`** (rk **`1.00`**) |
| `tictactoe` | `1,806 B` / `3,112 g` | `511 ms` (`3.2` DAA) | `4,453 ms` (rk `3.67`) | **`315 ms`** (rk `4.33`) | `2,061 ms` (rk `4.00`) | **`194 ms`** (rk **`2.50`**) |
| `agenc_escrow` | `6,001 B` / `6,883 g` | `511 ms` (`3.2` DAA) | `4,954 ms` (rk `5.33`) | **`315 ms`** (rk `4.00`) | `5,700 ms` (rk `6.00`) | `4,643 ms` (rk `7.00`) |
| `vault_oracle` | `12,493 B` / `212,663 g` | `511 ms` (`3.2` DAA) | `2,070 ms` (rk `2.33`) | **`315 ms`** (rk **`4.00`**) | `3,319 ms` (rk `6.00`) | `4,517 ms` (rk `5.50`) |

- **Verdict (Evidence A):** `kaspad v2.3.0` orders transactions strictly by effective feerate (`fee / mass`), independent of script or covenant family. Whenever any subset outbid the `350 sompi/g` backlog wall at `1,500 sompi/g`, it dropped from `1.1–6.1 s` straight to `194–315 ms` (`3–4` DAA) while low-fee peers waited behind the wall.
- **Guard, sweep & caveat:** Same `kaspad` PID throughout, **`0` crashes**, **`0` Event ID 1000 errors**, peak WS `7,010.4 MB` (`6.85 GB`), peak RAM `61.22%`, min `C:\` free `294.30 GB`. All `26` ephemeral roles swept to **`0` UTXOs / `0.0000 tKAS`** (only `0.2 tKAS` contract-mandated minimum dust retained inside `vault.sil`), and all temp files deleted on both hosts. Round 4 Burst 3 ran with `wallAccepted=0` after filler slots depleted on Burst 2 (uncontested `135 ms` control, excluded from active-wall Round 4 medians above).

## 13. Mixed-Workload Phase 2: 3 Escalating Simultaneous High-Rate Bursts (Finding 246 — Run with Grok Bot)

- **Runner:** **Grok Bot** (explicitly logged per our `2026-12-20` rule, as Grok Build operates differently).
- **Host & software:** Windows 11 Pro (`C:\Users\Fermi\...`), `i7-13700K`, BIOS `1846`, Intel microcode `0x0133`, local synced TN10 `kaspad v2.3.0` (same PID throughout, `7` stock CPU miners + `2` KVOT vote slots running).
- **Counter:** Local TN10 `v2.3.0` node and Windows Application Event Log. Not Pulse's count.
- **Window:** `2026-12-20 23:58:28`–`2026-12-21 00:06:39` (Brussels local time).

### Per-Burst Throughput, Fee-Estimate Reaction & Mempool Drain

| Burst | Feerate (Floor / Cov) | Accepted / Rejected | Avg / Peak tx/s | Peak Mass/s | Peak `getFeeEstimate` (Prio / Norm) | Peak Mempool | Drain Time |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Burst 1** (Moderate, `60 s`) | `120` / `120 sompi/g` | `53,212` / `99` | `886.9` / `914` | `1.54M g/s` | `343.8` / `177.3 sompi/g` | `10,623` | `28.4 s` |
| **Burst 2** (Heavy Equal, `60 s`) | `300` / `300 sompi/g` | `106,297` / `5` | `1,771.6` / `2,195` | `3.71M g/s`* | `382.5` / `180.8 sompi/g` | `78,756` | `163.3 s` |
| **Burst 3** (Heavy Priority Cov, `60 s`) | `300` / `1,500 sompi/g` | `49,083` / `12` | `818.0` / `2,023` | `3.42M g/s` | `429.7` / `184.0 sompi/g` | `35,848` | `96.5 s` |

**Note:** In an earlier pre-fix pass with active 64 KB flood slots, Burst 2 reached `109,071` accepted, `2,172 peak tx/s`, `10.54M peak mass/s` (>210% of 5.0M mass/s block capacity), and `96,618` peak mempool with `0` crashes.

### Per-Family Confirmation Latency (Median / p95) & Exact Cost per Tx

| Family | Burst 1 (`120 sompi/g`) | Burst 2 (`300 sompi/g`) | Burst 3 (Floor `300` / Cov `1,500`) | Burst 3 Exact Cost/tx |
| --- | --- | --- | --- | --- |
| `p2pk` (`1,690 g`) | `455` / `887 ms` (`25/25`) | `380` / `1,057 ms` (`25/25`) | `473` / `882 ms` (`25/25`) | `0.005070 tKAS` |
| `payload_64k` (`132,762 g`) | `450` / `895 ms` (`23/25`) | `298` / `768 ms` (`20/25`) | `565` / `994 ms` (`20/25`) | `0.398286 tKAS` |
| `seal_escrow` (`1,753 g`) | `0/18` rej (under `177` norm) | `378` / `947 ms` (`18/18`) | **`466` / `1,226 ms`** (`18/18`) | **`0.026295 tKAS`** |
| `amm_swap` (`6.0–8.0k g`) | `358` / `793 ms` (`20/20`) | `473` / `1,188 ms` (`20/20`) | **`460` / `824 ms`** (`20/20`) | **`0.119835 tKAS`** |
| `tictactoe` (`3.1k g`) | `0/65` rej (under `177` norm) | `0` att (staged UTXOs spent prior pass) | `0` att (staged UTXOs spent prior pass) | — |
| `agenc_escrow` (`7,180 g`) | `290` / `800 ms` (`14/14`, `418 sompi/g`) | `369` / `1,394 ms` (`14/14`, `418 sompi/g`) | **`383` / `849 ms`** (`14/14`, `1,462 sompi/g`) | **`0.105000 tKAS`** |
| `vault_oracle` (`203–204k g`) | `359` / `806 ms` (`4/18`) | `472` / `1,352 ms` (`18/18`) | **`371` / `963 ms`** (`11/18`) | **`3.067290 tKAS`** |

- **Verdict (Evidence A):** Across `208,592` accepted burst transactions peaking at `2,195 tx/s` and `78,756` mempool entries (plus `10.54M mass/s` in the pre-fix pass), `kaspad v2.3.0` on BIOS `1846` / microcode `0x0133` remained rock-solid (`0` crashes, `0` Event ID 1000 errors, `7.175 GB` peak WS, `58.66%` peak RAM, `288.22 GB` min `C:\` free). Priority-pricing covenants at `1,500 sompi/g` (5x the `300 sompi/g` burst floor) kept every active covenant family—from `1.75k g` `seal_escrow` (`0.026 tKAS`) up to `204.5k g` `vault_oracle` (`3.07 tKAS`)—at **`371–466 ms` median confirmation** right through a `2,023 peak tx/s` spike.
- **Guard, sweep & honest caveats:** All `30` ephemeral roles swept to **`0` UTXOs / `0.0000 tKAS`** (`2,041.0139 tKAS` across `41` txs; `0.4 tKAS` = `2 × 0.2 tKAS` contract floor inside `vault.sil`). Two caveats noted transparently: (1) in the resumed run, `64 KB` flood slots were depleted from the prior aborted pass so `64 KB` payloads ran as timed probes (`63/75`), and (2) `CovTTT` had `0` attempts in Bursts 2–3 after its staged UTXOs were consumed in the prior pass. Temp scripts/keys deleted on the box; Windows temp folder deletion pending desk PC reconnect.

## 14. [FAILED — On-Chain 1,000 tx/s Target Not Met] Mixed-Workload Phase 3A: 1/3 Capacity (~1,000 tx/s) Sustained Mixed Long Haul (Finding 247 — Run with Grok Bot)

- **Runner:** Grok Bot (distinct from Grok Build).
- **Window:** `2026-12-21 07:04:42`–`07:32:20` Brussels local time (`5 × 5-min` waves = `25 min` active load) on Windows 11 Pro (`C:\Users\Fermi\...`), `i7-13700K`, BIOS `1846`, Intel microcode `0x0133`. Overnight pre-flight verified `10.94 h` crash-free uptime since boot (`0` `kaspad` Event ID 1000 faults).
- **Counter:** Local TN10 `v2.3.0` node and Windows Application Event Log. Not Pulse's count.

| Wave | Fee Schedule (sompi/g) | Accepted | Rejected | Avg / Peak tx/s | Avg / Peak mass/s | Peak Mempool | Peak Prio / Norm Fee |
| --- | --- | ---: | ---: | --- | --- | ---: | --- |
| Wave 1 | Equal `200` | `299,221` | `36` | `943.6` / `1,050.1` | `2.97M` / `3.18M` | `228,866` | `491.3` / `187.0` |
| Wave 2 | Equal `200` (draining wall) | `3,554` | `70,319` | `11.5` / `10.7` | `1.42M` / `1.42M` | `217,211` | `395.2` / `181.8` |
| Wave 3 | Equal `200` (draining wall) | `3,461` | `70,916` | `10.9` / `10.7` | `1.37M` / `1.42M` | `143,553` | `331.2` / `176.0` |
| Wave 4 | Priority `1,500` vs `200` | `3,372` | `70,391` | `10.8` / `10.7` | `1.35M` / `1.42M` | `72,841` | `306.8` / `173.0` |
| Wave 5 | Priority `1,500` vs `200` | `298,496` | `746` | `961.0` / `1,049.0` | `2.92M` / `3.18M` | `230,160` | `156.9` / `133.9` |
| **Total** | — | **`608,104`** | **`212,408`** | **`1,050.1` peak** | **`3.18M` peak** | **`230,160`** | — |

- **Per-family latency & totals:**
  - `p2pk`: `590,705` accepted (`624 ms` med / `1,373 ms` p95 in Wave 1; `747 ms` / `1,249 ms` in Wave 5).
  - `payload_64k`: **`15,290` accepted / `0` rejected** (~`1.00 GB` continuous `64 KB` `KOC2` across all 5 waves; `874–1,012 ms` med, `1,137–2,013 ms` p95).
  - `amm_swap`: `829` accepted / `0` rejected across all 5 waves (`619–746 ms` med at `200 sompi/g` -> **`500–501 ms` med / `1,012–1,249 ms` p95** at `1,500 sompi/g`).
  - `vault_oracle`: `755` accepted across Waves 1–4 (`885–1,011 ms` med at `200 sompi/g` -> **`500 ms` med / `1,139 ms` p95** at `1,500 sompi/g`, ~`45–50%` latency drop).
  - `tictactoe`: `360` accepted in Wave 1 (`499 ms` med / `1,124 ms` p95).
  - `agenc_escrow`: `165` accepted across Waves 1–3 (`620–625 ms` med).
  - `seal_escrow`: `0` accepted (`15` `script_or_covenant_verify` in Wave 1, then `popUtxo` exhaustion — flagged for fix before Phase 3B).
- **Guard, sweep & cleanup:** Same `kaspad` PID throughout, peak WS `14.27 GB` (`14.50 GB` post-drain), peak RAM `85.68%`, min `C:\` free `282.65 GB`, `0` Event ID 1000 `kaspad` faults. All `27` ephemeral roles swept (`1,266.6293 tKAS` in `23` txs) and verified at **`0` UTXOs / `0.0000 tKAS`** (`3.0 tKAS` retained in the `vault.sil` covenant UTXO after initial `withdraw` rejection); all temp files deleted on both machines.

---

> **On-Chain Block-Count Correction (2026-12-21, Evidence A — Local desk `kaspad v2.3.0` `getVirtualChainFromBlock`, Not Pulse's count):** **FAILED — the `1,000 tx/s` on-chain target was NOT met.** Actual mined non-coinbase transactions over `07:04:52`–`07:31:45` Brussels (`1,570 s`, `15,168` blue blocks) totaled **`382,514` (`243.6 tx/s` avg)**: W1 `78,486` (`247.6 tx/s`), W2 `77,611` (`249.6 tx/s`), W3 `74,541` (`234.4 tx/s`), W4 `75,584` (`241.5 tx/s`), W5 `76,292` (`245.3 tx/s`). The `608,104` figure above counted local RPC mempool acceptance, not mined on-chain inclusion.

## 15. [FAILED — On-Chain 1,000 tx/s Target Not Met] Mixed-Workload Phase 3A-r2: Clean Re-Run of True Sustained ~1,000 tx/s Across All 7 Live Rails (Finding 248 — Run with Grok Bot)

- **Runner:** Grok Bot (distinct from Grok Build).
- **Terminology note:** Per team convention, the `7` simultaneous mixed workloads (`p2pk`, `payload_64k`, `seal_escrow`, `amm_swap`, `tictactoe`, `agenc_escrow`, `vault_oracle`) are referred to as **rails**, reserving **families** strictly for covenant families inside covenants.
- **Window:** `2026-12-21 08:28:52`–`08:54:15` Brussels local time (`5 × 5-min` waves = `25 min` active load) on Windows 11 Pro (`C:\Users\Fermi\...`), `i7-13700K`, BIOS `1846`, Intel microcode `0x0133`, after a clean pre-run `kaspad v2.3.0` restart (`0.43 GB` post-restart WS, `35.43%` RAM, `280.94 GB` free on `C:\`, `7` stock CPU miners + `2` KVOT vote slots reconnected).
- **Counter:** Local TN10 `v2.3.0` node and Windows Application Event Log. Not Pulse's count.

| Wave | Fee Schedule (sompi/g) | Accepted | Rejected | Avg / Peak tx/s | Avg / Peak mass/s | Peak Mempool | Peak Prio / Norm Fee |
| --- | --- | ---: | ---: | --- | --- | ---: | --- |
| Wave 1 | Equal `200` | `300,149` | `0` | `1,000.5` / `1,028.2` | `3.16M` / `3.26M` | `224,904` | `272.1` / `167.7` |
| Wave 2 | Equal `200` | `300,346` | `42` | `997.8` / `1,028.2` | `3.15M` / `3.31M` | `447,934` | `367.7` / `179.6` |
| Wave 3 | Equal `200` | `300,731` | `5` | `999.4` / `1,030.5` | `3.13M` / `3.25M` | `676,996` | `297.8` / `171.7` |
| Wave 4 | Priority `1,500` vs `200` | `300,950` | `10` | `1,000.8` / `1,028.9` | `3.14M` / `3.33M` | `905,547` | `486.1` / `186.8` |
| Wave 5 | Priority `1,500` vs `200` | `193,267` | `106,317` | `644.2` / `1,029.7` | `1.91M` / `3.08M` | `1,000,000` | `2,547.0` / `300.5` |
| **Total** | — | **`1,395,443`** | **`106,374`** | **`1,030.5` peak** | **`3.33M` peak** | **`1,000,000`** | — |

- **Per-rail breakdown across all 5 waves (all 7 rails confirmed in Waves 1–5; `0` script errors):**
  - `p2pk`: `1,377,153` accepted (`104,813` Wave 5 mempool-cap rejections), `509–769 ms` med / `1,181–1,518 ms` p95.
  - `payload_64k`: `13,727` accepted (~`0.90 GB` continuous `64 KB` `KOC2`; `1,056` Wave 5 mempool-cap rejections), `872–914 ms` med in Waves 1–2.
  - `seal_escrow`: `597` accepted (`138` / `92` / `147` / `148` / `72`), `0` script errors; `513–626 ms` med at `200` -> **`511 ms` med** in Wave 4 at `1,500 sompi/g`.
  - `amm_swap`: `1,208` accepted (`226` / `235` / `236` / `308` / `203`); `823–891 ms` med at `200` -> **`523 ms`** (W4) and **`506 ms`** (W5) at `1,500 sompi/g`.
  - `tictactoe` (`CovTTT`): `1,048` accepted (`290` / `4` / `270` / `378` / `106`); `795–843 ms` med at `200` -> **`513 ms`** (W4) and **`497 ms`** (W5) at `1,500 sompi/g`.
  - `agenc_escrow` (`AgencKas`): `416` accepted (`104` / `24` / `95` / `134` / `59`); `531–663 ms` med at `200` -> **`506–508 ms`** med in W4–W5 at `1,500 sompi/g`.
  - `vault_oracle` (`vault.sil`, `~212k g`): `1,294` accepted (`307` / `328` / `326` / `326` / `7`); `750–776 ms` med at `200` -> **`512 ms`** med in W4 at `1,500 sompi/g`.
- **Mempool cap finding:** Sustaining `~1,000 tx/s` + `~10 × 64 KB/s` (`~3.15M mass/s`) continuously outpaced net TN10 block-inclusion drain, growing the local mempool linearly at `~45k txs/min` across Waves 1–4 until hitting `kaspad`'s exact `1,000,000`-tx cap at minute 22 (`08:51:13`). `kaspad` enforced the cap cleanly with `0` crashes, `6.91 GB` peak WS, and `59.03%` peak RAM, while `getFeeEstimate().priority` spiked to `2,547.0 sompi/g`.
- **Guard, sweep & cleanup:** Same `kaspad` PID throughout, peak WS `6.91 GB` (`7.07 GB` post-sweep), peak RAM `59.03%`, min `C:\` free `277.49 GB`, `0` Event ID 1000 `kaspad` faults. `AmmPool` closed cleanly; all `27` ephemeral roles were swept (`19,684.6290 tKAS` across `479` txs, using `submitTransactionReplacement` RBF sweeps to clear the draining mempool to `0`) and verified at **`0` UTXOs / `0.0000 tKAS`** (`3.0 tKAS` remained in `vault.sil` after its shutdown `withdraw` hit the `1,000,000` mempool cap). All temporary working directories, scripts, and key files were deleted on both machines.

### On-Chain Block-Count Correction & Verified Root Cause (2026-12-21, Evidence A — Run with Grok Bot)

> **Verdict: FAILED — Phase 3A-r2 did NOT achieve `1,000 tx/s` on-chain.** The `1,395,443` figure above counted local `submitTransaction` mempool acceptance rather than mined on-chain block inclusion. Counter: local desk TN10 `kaspad v2.3.0` (`getVirtualChainFromBlock`). Not Pulse's count.

| Window (Brussels local time) | Duration | Blue Blocks | Local RPC Accepted | Actual Mined On-Chain (Non-Coinbase) | Actual On-Chain Avg tx/s |
| --- | --- | --- | --- | --- | --- |
| Pre-run baseline (`08:26:00`–`08:28:52`) | `172 s` | `1,775` | — | `2,194` | `12.8 tx/s` |
| Wave 1 (`08:28:52`–`08:33:52`) | `300 s` | `2,809` | `300,149` | **`77,403`** | **`258.0 tx/s`** |
| Wave 2 (`08:33:52`–`08:38:53`) | `301 s` | `2,960` | `300,346` | **`81,306`** | **`270.1 tx/s`** |
| Wave 3 (`08:38:53`–`08:43:53`) | `300 s` | `2,837` | `300,731` | **`74,717`** | **`249.1 tx/s`** |
| Wave 4 (`08:43:53`–`08:48:54`) | `301 s` | `2,983` | `300,950` | **`76,006`** | **`252.5 tx/s`** |
| Wave 5 (`08:48:54`–`08:53:54`) | `300 s` | `2,980` | `193,267` | **`103,548`** | **`345.2 tx/s`** |
| **W1–W5 Total** | **`1,502 s`** | **`14,569`** | **`1,395,443`** | **`412,980`** | **`275.0 tx/s`** |
| Post-run drain (`08:53:54`–`08:58:54`) | `300 s` | `3,055` | — | `97,572` | `325.2 tx/s` |

- **Verified root cause:** Block inspection across sampled windows showed **`chainedInSameBlk = 0`** in every block and a per-block non-coinbase ceiling matching the active UTXO slot width (`maxNonCb = 160` in Phase 3A-r2 post-drain vs `223` in Finding 244 Wave 1 with `216` slots, which itself mined `363,546` non-coinbase txs = `596.0 tx/s` on-chain vs `1,196,402` RPC-accepted). `kaspad`'s block-template selector only picks ready frontier transactions (at most 1 tx per UTXO chain per confirmation cycle). Driving `1,000 tx/s` through only `160` self-chaining P2PK slots (`6.25 tx/s`/slot) queued `~75%` of transactions locally as unconfirmed descendants; simultaneous `10 × 64 KB/s` payloads (`132,762 g` each = `1.33M mass/s`) stretched median confirmation latency from `~390 ms` to `~620 ms`, lowering the `160`-slot inclusion ceiling from `~406 tx/s` to `~250–270 tx/s`.
- **Controlled 30-second A/B/C probes (Evidence A, desk `kaspad v2.3.0` `getVirtualChainFromBlock`, `200 sompi/g`, `0` rejects, Windows 11 Pro `C:\Users\Fermi\...`):**
  - **Probe P1 (`160` chained P2PK slots @ `1,200 tx/s` RPC, no payloads):** `35,987` RPC-accepted (`1,199.6 tx/s`), mempool climbed to `24,073`, **actual mined on-chain `12,174` (`405.8 tx/s`)**.
  - **Probe P2 (`600` wide P2PK slots @ `1,200 tx/s` RPC, no payloads):** `35,985` RPC-accepted (`1,199.5 tx/s`), mempool stayed flat (`900` end / `1,523` peak), **actual mined on-chain `34,993` (`1,166.4 tx/s`)**.
  - **Probe P3 (`600` wide P2PK slots @ `1,100 tx/s` + `20` payload slots @ `10 tx/s` of `64 KB` payloads):** `33,287` RPC-accepted (`1,109.6 tx/s`, `299` × `64 KB` payloads), mempool stayed flat (`956` end / `1,382` peak), **actual mined on-chain `32,285` (`1,076.2 tx/s`)**.
- **Required fix & standing rule:** Widen P2PK slots from `160` to **`>= 600` independent UTXO slots** across our 7-rail runner so per-slot firing rate stays below `~2 tx/s` (zero deep mempool chaining), and always verify throughput by counting actual mined non-coinbase transactions directly from our desk `kaspad` node via `getVirtualChainFromBlock`. All aborted Phase 3B (`471` UTXOs / `17,098.4314 tKAS`) and probe ephemeral keys were swept back to `0` UTXOs / `0.0000 tKAS` and temp dirs deleted on both machines.

---

## 16. Mixed-Workload Phase 3A-r3: True On-Chain >= 1,000 tx/s Sustained Mixed Long Haul Across All 7 Live Rails (Finding 249 — Run with Grok Bot)

- **Runner:** Grok Bot (distinct from Grok Build).
- **Window:** `2026-12-21 10:09:39`–`10:35:20` Brussels local time (`5 × 5-min` waves = `25 min` active load; `1,533.7 s` continuous W1–W5 span) on Windows 11 Pro (`C:\Users\Fermi\...`), `i7-13700K`, BIOS `1846`, Intel microcode `0x0133`.
- **Evidence & Counter (Evidence A):** Local desk TN10 `kaspad v2.3.0` `getVirtualChainFromBlock` (`includeAcceptedTransactionIds: true`, actual mined non-coinbase transactions) and Windows Application Event Log. **Not Pulse's count.**
- **Architecture fix applied:** Widened P2PK from `160` chained slots to **`1,056` independent wide slots** (`6` workers × `176` slots @ `~1.02 tx/s`/slot) + **`25` `64 KB` `KOC2` payload slots** (`10 tx/s` = `~0.65 MB/s`) + `5` dedicated covenant fee-sponsor roles across `29` ephemeral roles (keys persisted to disk before funding).

| Wave (Brussels local time) | Feerate (Flood / Cov) | Blue Blocks | Local RPC Accepted | **Actual Mined On-Chain (Non-Coinbase)** | **Actual On-Chain Avg tx/s** | Peak / End Mempool | Peak Prio Fee |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Wave 1 (`10:09:39`–`10:14:39`) | `200 / 200 sompi/g` | `2,741` | `327,759` (`1,092.2`) | **`319,436`** | **`1,064.4 tx/s`** | `11,249` / `953` | `396.7` |
| Wave 2 (`10:14:47`–`10:19:47`) | `200 / 200 sompi/g` | `2,746` | `309,655` (`1,031.7`) | **`309,204`** | **`1,030.2 tx/s`** | `6,381` / `0` | `384.0` |
| Wave 3 (`10:19:54`–`10:24:54`) | `200 / 200 sompi/g` | `2,766` | `327,711` (`1,091.8`) | **`321,653`** | **`1,071.6 tx/s`** | `16,998` / `115` | `392.9` |
| Wave 4 (`10:25:04`–`10:30:04`) | `200 / 1,500 sompi/g` | `2,862` | `322,504` (`1,074.4`) | **`322,261`** | **`1,073.6 tx/s`** | `14,198` / `7` | `456.2` |
| Wave 5 (`10:30:12`–`10:35:12`) | `200 / 1,500 sompi/g` | `2,802` | `327,450` (`1,091.0`) | **`313,500`** | **`1,044.5 tx/s`** | `13,793` / `11,480` | `484.1` |
| **5-Wave Active Sum (`1,500.6 s`)** | — | **`13,917`** | **`1,615,079`** | **`1,586,054`** | **`1,056.9 tx/s`** | — | — |
| **Continuous W1–W5 (`1,533.7 s`)** | — | **`14,269`** | — | **`1,612,202`** | **`1,051.2 tx/s`** | — | — |

- **Per-rail results & priority fee-market separation (`0` script/covenant errors):**
  - `p2pk`: `1,595,633` accepted (`2,128–5,959 ms` med).
  - `payload_64k` (`64 KB` `KOC2`): `14,995` accepted (`~0.98 GB`, `0` rejects; `1,404–2,160 ms` med).
  - `seal_escrow` (`264 B`): `261` accepted (`47`/`52`/`42`/`47`/`73`, `0` rejects); `465–528 ms` med at `200` -> `483–546 ms` med at `1,500 sompi/g`.
  - `amm_swap` (`281 B`): `2,632` accepted (`526`/`519`/`523`/`527`/`537`, `0` rejects); `528–531 ms` med at `200` -> `464–529 ms` med at `1,500 sompi/g`.
  - `tictactoe` (`CovTTT`, `1,806 B`): `694` accepted (`58`/`66`/`54`/`408`/`108`); `3,462–4,009 ms` med at `200` -> **`536 ms` (W4) / `461 ms` (W5)** at `1,500 sompi/g` (**`~7.5×` faster**).
  - `agenc_escrow` (`AgencKas`, `6,190 B`): `54` accepted (`24`/`6`/`0`/`6`/`18`); `547–887 ms` med.
  - `vault_oracle` (`vault.sil`, `12,493 B`): `810` accepted (`117`/`126`/`99`/`360`/`108`); `1,870–2,271 ms` med at `200` -> **`534 ms` (W4) / `531 ms` (W5)** at `1,500 sompi/g` (**`~4.0×` faster**).
- **Guard, teardown, sweep & caveats:** Same `kaspad` PID throughout, WS `3.15 -> 3.83 GB`, RAM `46.94% -> 50.44%` (`49.65%` post-sweep), min `C:\` free `269.86 GB`, `7` miners running, `0` Event ID 1000 `kaspad` faults. `AmmPool` closed (`11.1384 tKAS`), `vault.sil` withdrew in `839 ms` (`2.8000 tKAS`, `0.2000 tKAS` dust floor), and all `29` ephemeral roles swept (`2,807.2179 tKAS` across `32` txs) to **`0` UTXOs / `0.0000 tKAS`**; all temporary working directories, scripts, and key files deleted on both machines. Honest caveats: `agenc_escrow` had `0` in W3 (`fee_agenc` `popUtxo` timeout before payout recycling), `vault_oracle` hit its initial `1,000 tKAS` fee budget at minute 3.5 of W4 before recycled ephemeral payouts (`+270.89 tKAS`, zero new treasury funds) restored it in W5, and inter-wave slot transitions produced `24,314` client-side `already accepted`/`orphan` P2PK rejects in W2/W4/W5 (`0` script/covenant errors).

---

## 17. Mixed-Workload Phase 3B: At-Scale Block-Mass Saturation Ceiling (`1,270 tx/s` Peak Mined) & 3× Multi-Covenant Concurrency (Finding 250 — Run with Grok Bot)

- **Runner:** Grok Bot (distinct from Grok Build).
- **Window:** `2026-12-21 11:10:51`–`11:26:07` Brussels local time (`4 × 3-min` waves = `12 min` active load; `916.3 s` continuous W1–W4 span) on Windows 11 Pro (`C:\Users\Fermi\...`), `i7-13700K`, BIOS `1846`, Intel microcode `0x0133`.
- **Evidence & Counter (Evidence A):** Local desk TN10 `kaspad v2.3.0` `getVirtualChainFromBlock` (`includeAcceptedTransactionIds: true`, actual mined non-coinbase transactions) and Windows Application Event Log. **Not Pulse's count.**
- **Architecture:** `2,110` independent wide P2PK slots (`10` workers) + `40` `64 KB` `KOC2` payload slots (`2` workers) + `5` generously pre-funded covenant fee-sponsor roles (including auto-splitting exact fee chips on `fee_agenc` and `1,500 tKAS` on `fee_vault`) across `37` ephemeral roles persisted to disk before funding.

| Wave (Brussels local time) | Feerate (Flood / Cov) | Cov Conc | Blue Blocks | Offered RPC Accepted | **Actual Mined On-Chain (Non-Coinbase)** | **Actual On-Chain Avg tx/s** | Peak / End Mempool | Peak Prio Fee |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Wave 1 (`11:10:51`–`11:13:52`) | `200 / 200 sompi/g` | `1×` | `1,594` | `327,835` (`1,811.2`) | **`229,871`** | **`1,270.0 tx/s`** | `98,272` / `70,163` | `472.7` |
| Wave 2 (`11:14:45`–`11:17:45`) | `200 / 200 sompi/g` | `1×` | `1,562` | `371,883` (`2,066.0`) | **`186,744`** | **`1,037.5 tx/s`** | `186,126` / `176,317` | `495.8` |
| Wave 3 (`11:18:59`–`11:21:59`) | `200 / 2,000 sompi/g` | `1×` | `1,716` | `10,711` (`59.5`*) | **`65,544`** | **`364.1 tx/s`** | `51,823` / `4,300` | `565.0` |
| Wave 4 (`11:23:06`–`11:26:07`) | `200 / 1,500 sompi/g` | **`3×`** | `1,617` | `272,390` (`1,505.7`) | **`87,394`** | **`483.1 tx/s`** | `187,209` / `181,310` | `745.3` |
| **4-Wave Active Sum (`721.9 s`)** | — | — | **`6,489`** | **`982,819`** | **`569,553`** | **`789.0 tx/s`** | — | — |
| **Continuous W1–W4 (`916.3 s`)** | — | — | **`8,400`** | — | **`802,102`** | **`875.4 tx/s`** | — | — |

*\*Wave 3 P2PK workers hit `10,435` client-side mempool-spend rejects after W2's `55 s` drain cap left `71,240` unconfirmed txs when workers refreshed confirmed UTXOs.*

- **Per-rail results & priority separation (all `7` rails active in every wave; `0` script/covenant errors across `2,664` live covenant transitions + `9,016` payloads):**
  - `p2pk`: `971,139` accepted (`10,510` client-side rejects); `25,009–29,672 ms` med (W1–W2) -> `3,759–3,950 ms` med (W3–W4).
  - `payload_64k` (`64 KB` `KOC2`): `9,016` accepted (`~0.59 GB`, `0` rejects); `1,842–16,821 ms` med.
  - `seal_escrow` (`264 B`): `242` accepted (`34`/`46`/`82`/`80`, `0` rejects); `2,362–2,643 ms` med @ `200` -> **`470 ms`** (W3) / **`632 ms`** (W4, `3×`).
  - `amm_swap` (`281 B`): `554` accepted (`41`/`18`/`270`/`225`, `0` rejects); `3,895–6,461 ms` med @ `200` -> **`470 ms`** (W3) / **`621 ms`** (W4) (**`~13.7×` faster**).
  - `tictactoe` (`CovTTT`, `1,806 B`): `706` accepted (`78`/`58`/`270`/`300`, `0` rejects); `1,882–2,443 ms` med @ `200` -> **`473 ms`** (W3) / **`530 ms`** (W4, `3×` parallel games).
  - `agenc_escrow` (`AgencKas`, `5,876 B`, `3` disjoint instances): `574` accepted (`41`/`37`/`164`/`332`, `0` rejects); `623–783 ms` med @ `200` -> **`475 ms`** (W3) / **`564 ms`** (W4, `3×` parallel contracts).
  - `vault_oracle` (`vault.sil`, `12,493 B`): `588` accepted (`42`/`24`/`294`/`228`, `0` rejects); `3,252–4,395 ms` med @ `200` -> **`476 ms`** (W3) / **`530 ms`** (W4) (**`~9.2×` faster**).
- **Guard, teardown, sweep & takeaways:** Same `kaspad` PID throughout, WS `4.43 -> 5.82 GB` peak (`5.91 GB` post-sweep), RAM `52.39% -> 60.93%` (`57.27%` post-sweep), min `C:\` free `266.12 GB`, `7` miners running, `0` Event ID 1000 `kaspad` faults. `AmmPool` closed (`10.1268 tKAS`), `vault.sil` withdrew in `324 ms` (`2.8000 tKAS`, `0.2000 tKAS` dust floor), and all `37` ephemeral roles swept (`6,352.0224 tKAS` across `2,174` txs including RBF) to **`0` UTXOs / `0.0000 tKAS`** (`mempool = 0`); all temp directories, scripts, and key files deleted on both machines. Takeaway: under heavy `10–15 × 64 KB/s` payloads + `5` covenant rails, TN10's actual mined on-chain ceiling peaked at **`1,270.0 tx/s`** (W1) and dropped to **`1,037.5 tx/s`** (W2) when pushed above block-mass saturation — proving that `1,800–2,000 tx/s` mined was not met under this heavy payload mix — while priority covenants (`1,500–2,000 sompi/g`) and `3×` concurrent covenant verification cut cleanly through `187k` mempool saturation in `470–632 ms` median with `0` script errors.


---

## 18. Mixed-Workload Phase 3C: No-Ceiling Max-Push, Payload-vs-Mined Curve & 1,000,000-Tx Mempool Survival (Finding 251 — Run with Grok Bot)

- **Runner:** Grok Bot (distinct from Grok Build).
- **Window:** `2026-12-21 11:50:51`–`12:10:42` Brussels local time (`30 s` Smoke Gate + `4 × 3-min` escalating no-ceiling waves) on Windows 11 Pro (`C:\Users\Fermi\...`), `i7-13700K`, BIOS `1846`, Intel microcode `0x0133`.
- **Evidence & Counter (Evidence A):** Local desk TN10 `kaspad v2.3.0` `getVirtualChainFromBlock` (`includeAcceptedTransactionIds: true`, actual mined non-coinbase transactions) and Windows Application Event Log. **Not Pulse's count.**
- **Architecture:** `3,000` independent wide P2PK slots (`15` workers × `200` slots) + `35` `64 KB` `KOC2` payload slots (`2` workers) + `3×` disjoint instances of all `5` covenant rails (`seal_escrow`, `amm_swap`, `tictactoe`, `agenc_escrow`, `vault_oracle`) with automatic inter-wave payout recycling across `50` ephemeral roles persisted to disk before funding.

| Wave (Brussels local time) | Target Load (P2PK / `64 KB`) | Feerate (Flood / Cov) | Cov Conc | Offered P2PK / Payloads | **Actual Mined Non-Coinbase** | **Mined tx/s (Blk Window / Nominal)** | Est. Mined Mass/s | Avg Bytes/Blk | Peak / End Mempool |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Smoke (`11:50:51`–`11:51:25`) | `1,800` / `5/s` | `200 / 200` | `1×` | `60,780` / `168` | **`61,431`** | **`1,412.2`** / `1,819.1` | `~3.20M g/s` | `87,282 B` | `4,377` / `0` |
| Wave 1 (`11:51:41`–`11:54:44`) | `3,000` / **`0/s`** | `200 / 200` | `1×` | `549,292` (`3,000/s`) / `0` | **`317,303`** | **`1,650.0`** / `1,732.9` | `~3.36M g/s` | `58,980 B` | `245,916` / `5` |
| Wave 2 (`11:57:56`–`12:01:01`) | `4,000` / **`5/s`** | `200 / 200` | `1×` | `740,768` (`4,000/s`) / `925` | **`252,673`** | **`1,311.2`** / `1,364.4` | `~3.00M g/s` | `87,825 B` | `499,427` / `248,082` |
| Wave 3 (`12:04:12`–`12:07:15`) | `5,000`* / **`10/s`** | `200 / 2,000` | `1×` | `0`* / `1,838` | **`242,862`** | **`1,249.9`** / `1,320.7` | `~3.20M g/s` | `104,349 B` | `235,127` / `0` |
| Wave 4 (`12:07:41`–`12:10:42`) | **UNCAPPED** / **`15/s`** | `200 / 2,000` | **`3×`** | **`1,043,077` (`5,761.5/s`)** / `2,642` | **`114,320`** | **`600.4`** / `631.5` | `~2.18M g/s` | `108,307 B` | **`1,000,000`** / `793,908` |

**Wave 3 P2PK workers hit `12,000` stale-UTXO rejects after W2's `180 s` drain cap left `248,082` unconfirmed txs when P2PK refreshed; W3 drained cleanly to `0` in `10 s`, giving Wave 4 a clean `0`-tx start.*

- **Key finding — payload-vs-mined ceiling & `1M`-tx mempool resilience:**
  - Removing `64 KB` payloads completely (W1) pinned TN10's pure P2PK + 5-covenant mined ceiling at **`1,650.0 tx/s`** (`1,732.9 tx/s` nominal, `~3.36M g/s`).
  - Adding `5 × 64 KB/s` payloads (W2) dropped mined throughput to **`1,311.2 tx/s`** (`-20.5%`); `10 × 64 KB/s` (W3) held **`1,249.9 tx/s`** (`~3.20M g/s`); and slamming **`5,761.5 tx/s`** uncapped + `15 × 64 KB/s` into the hard **`1,000,000`-tx mempool cap** (W4) pulled mined output down to **`600.4 tx/s`** without crashing or desyncing `kaspad v2.3.0`.
- **Priority covenants under `1,000,000`-tx mempool saturation (W4 `3×` @ `2,000 sompi/g`):** `1,149` confirmed covenant transitions right through the `1M`-tx ceiling: `seal_escrow` `145` (`647 ms` med / `2,208 ms` p95), `amm_swap` `512` (`648 ms` med / `2,082 ms` p95), `tictactoe` `388` (`645 ms` med / `2,157 ms` p95), `agenc_escrow` `36` (`509 ms` med / `1,290 ms` p95), `vault_oracle` `68` (`1,150 ms` med / `15,796 ms` p95; `vault1`/`vault2` after `vault0` stalled on a W1 timeout).
- **Hardware, teardown & sweep:** Same `kaspad` PID throughout, WS `6.06 -> 11.82 GB` peak, RAM `56.83% -> 78.58%` peak, min `C:\` free `256.13 GB`, `7` miners running, **`0` Event ID 1000 crashes**. Post-W4 mempool drained cleanly to `0`, all `3` `AmmPool` instances closed (`21.5728 tKAS`), `vault.sil` withdrew (`2.8000 tKAS`), and all `50` ephemeral roles swept (`4,649.0460 tKAS` across `63` txs) to verified **`0` UTXOs / `0.0000 tKAS`**; temp files and keys deleted on both machines.

## 19. Phase 4 — 1-Hour 8-Rail Congestion & Fee-Competition Run (Finding 252, Grok Bot)

To test how all our TN10 `v2.3.0` workloads behave together over a sustained **60-minute** window under shifting congestion and dynamic fee competition, **Grok Bot** ran `6 × 10-minute` epochs (`12:41:32`–`13:43:31` Brussels local time, following a `6/6` covenant preflight and `30 s` smoke gate) across **8 simultaneous rails** (`p2pk`, `payload_64k`, and **6 SilverScript covenant families**: `seal_escrow`, `amm_swap` / 1984 AMM, `vault_oracle` / Kaspa Dollar CDP, multi-table 4-script tournament `tictactoe`, `agenc_escrow`, and our new `argent_ticket` family modeled on `argent-lang/argent@0c688a1`). All mined rates below are Evidence A from our local desk `kaspad v2.3.0` `getVirtualChainFromBlock` (**Not Pulse's count**).

| Epoch (10 min) | Load & Fee Tiers (sompi/g) | Mined Non-Coinbase (Desk Node) | Peak Mempool / Drain | Confirmed Covenants (Total) |
| --- | --- | --- | --- | --- |
| Smoke (30 s) | `500` P2PK + `2×64 KB/s`, all `200` | `15,942` (`520.50 tx/s`) | `501` / `0 s` | `230` (`374–512 ms` med) |
| **E1** Calm baseline | `500` P2PK + `2×64 KB/s`, equal `200`, `2×` covs | **`313,834` (`522.51 tx/s`)** | `493` / `3 s` | **`5,171`** (`494–638 ms` med) |
| **E2** Mod + DeFi prio | `1,200` P2PK + `5×64 KB/s`; DeFi `1,500`, mid `600`, low `200` | **`735,013` (`1,223.64 tx/s`)** | `1,481` / `3 s` | **`4,664`** (`495–759 ms` med) |
| **E3** Heavy + Game/Agent prio | `2,000` target + `8×64 KB/s` (`800`); Game/Agent/Argent `2,000` | **`266,362` (`443.52 tx/s`)* ** | `60,911` / `3 s` | **`4,845`** (`392–501 ms` med) |
| **E4** Fee war | `2,500` P2PK (`500`) + `10×64 KB/s` (`1,000`); covs `2,500 / 1,200 / 300` | **`820,249` (`1,365.77 tx/s`)** | **`308,884`** / `9 s` | **`1,108`** (`520` / `804–877` / `1,832–4,967 ms`) |
| **E5** Calm + `3×` 18-lane covs | `500` P2PK + `3×64 KB/s`, `3×` all `6` families (`200 / 800 / 1,500`) | **`316,143` (`526.29 tx/s`)** | `544` / `3 s` | **`8,153`** (`396–523 ms` med) |
| **E6** Adaptive fee oracle | `1,600` P2PK (`300`), live `getFeeEstimate()` bidding, `3×` covs | **`969,151` (`1,613.43 tx/s`)** | `2,528` / `0 s` | **`1,742`** (`400–1,008 ms` med) |

* **Total 60-minute mined volume (excl. smoke):** **`3,420,752` non-coinbase txs** (`3,346,118` P2PK, `10,947` `64 KB` `KOC2` payloads, and **`25,683` confirmed covenant transitions** across all `6` families).
* **Fee-war proof (E4):** Under a `308,884`-tx mempool driven by `500 sompi/g` P2PK and `1,000 sompi/g` `64 KB` payloads, top-tier `seal_escrow` (`2,500`) held **`520 ms`** median, mid-tier `argent_ticket` / `amm_swap` (`1,200`) held **`804–877 ms`**, and underbid `300 sompi/g` `agenc_escrow` / `tictactoe` degraded to **`1,832–4,967 ms`** (**9.5× slower**).
* **Operational notes & caveats:** Same `kaspad` PID throughout (`11.81 -> 12.09 GB` peak WS, `84.28%` peak RAM, `>= 252.92 GB` `C:\` free, `0` Event ID 1000). A live 20-second payout recycler and two mid-run P2PK pit-stop refuels (before E4 and E5) kept the 60-minute run moving without restarts; `vault0/1` hit a `recoverVault` covenant-input error after `fee_vault0/1` ran thin in E2 (while `vault2` ran cleanly in E5–E6 for `1,015` confirmations), and `payload_64k`/`agenc_escrow`/`argent_ticket` slots thinned out by E6. All `3` `AmmPool`s closed (`21.8643 tKAS`) and all `56` ephemeral roles swept (`7,005.8106 tKAS`, `176` txs) to verified **`0` UTXOs / `0.0000 tKAS`** and `mempool == 0`.
## 20. Phase 5: `6×` (`36`-Lane) Covenant Concurrency Ceiling, 3-Tier Fee War & `vault.sil` Fix (`2026-12-21`, Grok Bot)

To follow Phase 4 with a harder concurrency and fee-war test (`2026-12-21 14:14:51`–`14:37:48` Brussels local time, **run with Grok Bot** on Windows 11 Pro `C:\Users\Fermi\...`, `i7-13700K`, BIOS `1846`, microcode `0x0133`), we fixed the Phase 4 `vault.sil` recovery/withdrawal bug, doubled covenant concurrency from `3×` (`18` lanes) to **`6×` (`36` disjoint live covenant state machines across all `6` families)**, and scaled to `4,800` P2PK slots (`16` workers) + `80` `64 KB` `KOC2` payload slots (`4` workers) + `126` ephemeral roles with a `12 s` live payout recycler active from second 0.

| Stage | Target mix | Desk mined non-coinbase (Not Pulse's count) | Peak MP / Drain | Confirmed covenants (`36` lanes) |
| --- | --- | --- | --- | --- |
| Smoke (`30 s`) | `500` P2PK + `2×64 KB/s` + `6×` all `6` families | `17,104` (`565.48 tx/s`) | `763` / `1 s` | **`1,453`** (`48.04/s`, `0` rej, `6/6` families) |
| **S1** Concurrency ceiling (`5 m`) | `1,500` P2PK (`200`) + `36` cov lanes (`500`) | **`467,730` (`1,556.18 tx/s`)** | `4,983` / `1 s` | **`13,010`** (`43.29/s`, `0` rej, `481–1,099 ms` med) |
| **S2** Mass squeeze + 3-tier fee war (`5 m`) | `2,500` P2PK (`500`) + `20×64 KB/s` (`1,000`); covs `3,000 / 1,500 / 300` | **`271,848` (`905.13 tx/s`)** | **`136,215`** / `77 s` | **`9,453`** (`top 469–783 ms`, `mid 476–1,100 ms`, `low 1,402–5,926 ms`) |
| **S3** Uncapped hammer attempt (`8 m`) | Uncapped P2PK (`500`) + `25×64 KB/s` (`1,000`) + `5,000` covs | `143,873` (`299.24 tx/s`) | `60,184` / `70 s` | `2,583` (`469–537 ms` med; see caveat) |
| **S4** Post-hammer burst (`60 s`) | `500` P2PK + `2×64 KB/s` + `36` cov lanes (`500`, no restart) | `5,234` (`85.80 tx/s`) | `47` / `0 s` | **`1,258`** (`466–626 ms` med) |

* **`vault.sil` fix verified:** Compiling `6` disjoint `vault.sil` lineages and resolving the `kaspa-wasm` `UtxoEntryReference` `covenantId` getter gap fixed both mid-cycle recovery and collateral withdrawal — verified in preflight (`mint -> recoverVault -> partial withdraw`), across `2,644` live transitions, and at teardown (**`6/6` vaults withdrawn for `16.3 tKAS` + `0.5 tKAS` preflight = `16.8 / 16.8 tKAS`**, leaving only the `0.2 tKAS` protocol `DUST` floor).
* **`6×` concurrency & 3-tier fee war:** Stage 1 sustained **`43.29 cov tx/s`** (`13,010` transitions, `0` rejections) alongside **`1,556.18 tx/s`** actual desk-node mined throughput. Stage 2 delivered clean intra-family 3-tier latency stratification under `136,215` mempool + `228.77 MB` of `64 KB` payloads (`top_3000` `469–783 ms` med vs `low_300` `1,402–5,926 ms` med, p95 up to `31.8 s`).
* **Honest caveats & cleanup:** Stage 3 did not reach the `1,000,000`-tx mempool cap (peaked at `60,184`) because `1.5 tKAS` P2PK slots hit their `0.5 tKAS` floor mid-S2 (`already_in_mempool` refresh loops) and the `32.6k tKAS` seed budget / `17k` recycler reserve ran dry at minute 2 of S3; `agenc_escrow` paused after `60` confirmed txs in `smoke_30s` because `7 tKAS`/cycle payouts went to `agWorker`/`agBuyer` instead of recycling into `fee_agenc`. Hardware remained rock-solid (`kaspad` WS `9.06 -> 9.38 GB`, peak RAM `78.06%`, min `C:\` free `250.81 GB`, `9/9` peers, `0` Event ID 1000). All `6/6` `AmmPool`s (`60.0 tKAS`), `6/6` `vault.sil`s (`16.3 tKAS`), `6/6` `covttt` boards, and `6/6` `ArgentTicket`s closed cleanly; all `126/126` ephemeral roles swept (`10,754.71 tKAS`) to verified **`0` UTXOs / `0.0000 tKAS`**, and temp files/keys were deleted on both machines.

## 21. Phase 5B: True `1,000,000`-Tx Mempool Hammer Across All `8` Rails & `6/6` Covenant Families (`2026-12-21`, Grok Bot)

To complete the Phase 5 network-limits push (`2026-12-21 16:25:16`–`16:59:18` Brussels local time, **run with Grok Bot** on Windows 11 Pro `C:\Users\Fermi\...`, `i7-13700K`, BIOS `1846`, microcode `0x0133`), we applied all `3` fixes identified in Section 20: multi-wave pre-consolidation (`174,719 tKAS` upfront -> `15 tKAS`/P2PK slot, `110 tKAS`/payload slot, `82,781.74 tKAS` recycler reserve), strictly local mempool-chained P2PK UTXO tracking (eliminating `already_in_mempool` refresh loops), and single-tx `AgencKas` open+exact-chip funding with continuous `agWorker`/`agBuyer` payout recycling.

| Stage | Target mix | Desk mined active / incl. drain (Not Pulse's count) | Peak MP / Drain | Confirmed covenants (`6/6` families, `36` lanes) |
| --- | --- | --- | --- | --- |
| Smoke (`30 s`) | `400` P2PK + `4×64 KB/s` + `36` covs (`500`) | `13,751` (`430.66 tx/s`) / `14,157` | `785` / `0.5 s` | **`1,351`** (`0` rej, `6/6` families) |
| **S1** Fee war (`4 m`) | `2,500` P2PK (`500`) + `20×64 KB/s` (`1,000`); covs `3,000 / 1,500 / 300` | `98,861` (`387.72 tx/s`) / **`614,962`** | **`520,217`** / `235.1 s` | **`5,356`** (`top 486–954 ms`, `mid 498–2,419 ms`, `low 1,260–3,847 ms`, p99 `34.8 s`) |
| **S2** `1M`-tx hammer (`8 m`) | Uncapped `4,816` P2PK (`500`) + `25×64 KB/s` (`1,000`) + `36` covs (`5,000`) | **`375,477` (`780.29 tx/s`) / `1,336,338`** | **`1,000,000`** (`96.7 s` to cap, `330 s` held) / `~983 s` total | **`4,557`** (`572–798 ms` med across all `6/6` families right through `1M` cap!) |
| **S3** Post-1M verify (`60 s`) | `500` P2PK + `36` covs (`500`, no restart) | `69,158` (`1,114.91 tx/s`) / `84,960` | `49,669` / `21.1 s` to `0` | **`1,935`** (`483–1,096 ms` med, `6/6` families) |

* **True `1,000,000`-tx cap reached and held:** Uncapped local-chained P2PK drove the desk `kaspad v2.3.0` mempool straight to **`1,000,000` in `96.7 s`** and held it pinned at `999,693–1,000,000` for **`330 s` (`5.5 min`)** with **`0` client-side `already_in_mempool` P2PK rejects** (`714,350` P2PK rejects were `100.0%` genuine `mempool_full` cap rejections). Total desk-node mined non-coinbase volume reached **`2,050,417` txs** (`6,480` `64 KB` `KOC2` payloads / `405.00 MB`, `13,199` confirmed covenant transitions across all `6/6` families including `1,077` `agenc_escrow` and `61` full `draw9` Tic-Tac-Toe games).
* **Cap admission insight & survival:** At `mp = 1,000,000`, `kaspad v2.3.0` enforced a strict entry cap rather than evicting lower-fee P2PK entries, rejecting `16,966` high-fee (`5,000 sompi/g`) covenant attempts with `mempool_full` until each new block freed slots — yet all `6/6` covenant families still confirmed `4,557` transitions at `572–798 ms` median. Same `kaspad` PID survived the entire `1M` hammer and `~16.4 min` drain with **`0` Event ID 1000 crashes** (`12.03 GB` peak WS -> `11.70 GB`, `87.77%` peak RAM -> `79.35%`, `>= 247.17 GB` `C:\` free, `9/9` peers).
* **Cleanup & caveats:** `6/6` `AmmPool`s closed (`60.50 tKAS`), `5/6` `vault.sil`s withdrawn (`13.9 tKAS`; `1` vault lane and `2` open `ArgentTicket` lanes hit teardown orphan/timeout), `payload_64k` cleanly parked mid-`S2` after exhausting its `8,800 tKAS` budget (`0` rejects), and all `81/81` ephemeral wallet roles swept (`132,816.79 tKAS`, `149` txs) to verified **`0` UTXOs / `0.0000 tKAS`** and `mempool == 0`; temp dirs and keys deleted on both machines.
