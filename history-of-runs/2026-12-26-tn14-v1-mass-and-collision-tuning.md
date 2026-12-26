> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa testnets only (`TN10`, `TN13`, `TN14`, closed environments); tKAS has no value.

# TN14 Pre-Test Tuning Wave 2 — Version-1 Compute Budget Probe & Mempool Collision Reduction (Tune-4A through Tune-6)

- **Date:** 2026-12-26 (Europe/Brussels, CET / UTC+1)
- **Network:** Kaspa Testnet-14 (TN14) only (`kaspad v2.3.0-tn14.1` on all three synced nodes)
- **Fleet:** 3-host synchronized sender fleet — 3-year-old desktop gaming PC (`220` isolated workers, `20` shards), Mini PC (`40` isolated workers, `6` shards), Linux host (`48` isolated workers, `8` shards), plus `48` isolated canary lanes (`16` per fee tier: `1x`, `5x`, `25x`). Total `356` isolated addresses, `0` address overlaps, `22,459` confirmed depth-1 UTXOs pre-verified at wave start.
- **Verification:** Deterministic dual-node Evidence A v3 (`deterministic_tail_timestamp_bound`, GB8-10 single-block pagination bug fixed, per-blue-block packing & duplicate-copy instrumentation built in), exact 5-way `txid` attribution excluding external ambient TN14 traffic per Standing Rule 22.

---

## 1. Executive Summary

Following the Round 8 block-packing audit of `Tune-1..3`, we tested the two highest-ranked sender-side levers plus a dedicated quiet-window blue-block baseline:

1. **Quiet-Window Blue-Block Baseline (`180 s`, `22:21:24–22:24:24` CET, post-window point sample `mempool = 0` at `22:24:40`):** Observed `1,712` resolved blue blocks (`unresolvedBlues = 3`, upper bound `1,715` = `9.5278 BPS`) = **`9.5111 BPS`** (per-minute: `9.4833`, `9.9500`, `9.1000` BPS), compared with `9.0833 BPS` during `Tune-3` and `9.0833–9.7417 BPS` across `Tune-4A..6`.
2. **Lever 1 — Version-1 (`compute_budget = 0`) Probe (Definitively Tested & Closed):**
   - Live TN14 `kaspad v2.3.0-tn14.1` **rejected** `version = 1, compute_budget = 0` (`sdkCalcMass = 626`) with: `script units exceeded the amount committed in the input: used=100000, limit=9999`.
   - Live TN14 **rejected** `version = 1, compute_budget = 9` (`sdkCalcMass = 1,526`) with: `used=100000, limit=99999`.
   - Live TN14 **accepted and mined** `version = 1, compute_budget = 10` with exact mined **`computeMass = 1,626`** (`+2` compute mass heavier than `v0`'s `1,624`: `OP_CHECKSIG` consumes `100,000` script units, so `100,000 / 100 = 1,000` compute mass — equal to `10` budget steps × `100` mass and identical to `v0`'s `1 × 1,000` sigop mass — plus `626` base mass vs `624` in `v0`).
   - **Conclusion:** Minimal `v0` `1-in/1-out` P2PK transactions (`1,624` compute mass) are already strictly lighter than valid `v1` P2PK transactions (`1,626`).
3. **Lever 2 — Uniform-Feerate Mempool Collision Reduction (`all-25x`, `ALPHA = 3` Root Cause Fix):**
   - Inspecting `mining/src/mempool/model/feerate_key.rs` revealed that frontier weighted random sampling assigns each transaction `weight = (fee / mass)^3` (`ALPHA = 3`). In `Tune-1..3` (`all-high`, splitting `25x` and `100x` workers), `100x` transactions carried up to `~38×` higher selection weight than `25x`, concentrating parallel miners onto a small high-fee subset and causing `13.32%–14.39%` duplicate copies across parallel blue blocks.
   - Switching all `308` workers across all three hosts to a **uniform fixed `25x` fee** (`all-25x`, equal sampling weight across the entire `~25,000–34,000`-tx ready frontier) **slashed duplicate copy share by `-4.20` percentage points (`-29.2%` relative, from `14.39%` in Tune-3 down to `10.19%` in Tune-6)**, **cut fleet fee spend by `66.40%`** (`68.98%` per tx), **cut `canary_25x` p50 confirmation latency by `18.5×` (from `59.4 s` down to `3.21 s`)**, and lifted our highest observed sustained 5-minute mined throughput on TN14 to **`2,589.07 tx/s`** (**`+214.33 tx/s` / `+9.03%`** over `Tune-3` — decomposing into **`+123.70 tx/s`** from higher unique-tx density per blue block [`261.44 -> 274.56`] and **`+90.63 tx/s`** from higher blue-block rate [`9.0833 -> 9.4300 BPS`], **`+427.03 tx/s` / `+19.75%`** over Stage 9A), with **`2,637.30 tx/s`** observed over 120 s in `Tune-4A` (**`3,261.70 tx/s`** peak 10 s bucket).

---

## 2. Quiet-Window Blue-Block Baseline

| Metric | Value |
| --- | --- |
| Window (CET / UTC+1) | `2026-12-26 22:21:24` – `2026-12-26 22:24:24` (`180 s`) |
| Mempool (post-window point sample at `22:24:40`) | `0` |
| Blue blocks (own timestamp in window) | `1,712` resolved (`unresolvedBlues = 3`; upper bound `1,715` = `9.5278 BPS`) |
| **Quiet Blue-Block Rate** | **`9.5111 BPS`** |
| Per-minute breakdown | Min 1: `569` (`9.4833 BPS`), Min 2: `597` (`9.9500 BPS`), Min 3: `546` (`9.1000 BPS`) |
| Tune-3 loaded (`9.0833 BPS`) relative to this quiet sample | `-0.4278 BPS` (`-4.50%`; quiet sample is `+0.4278 BPS` above Tune-3); Tune-4A..6 loaded ranged `9.0833–9.7417 BPS` |

---

## 3. Lever 1 — Version-1 (`compute_budget`) Consensus Probe

All probes were built as minimal `1-in/1-out` P2PK Schnorr transactions from an isolated Desktop worker address and submitted directly to local TN14 `kaspad v2.3.0-tn14.1`:

| Probe | Timestamp (CET) | Version | `compute_budget` | Fee (sompi) | SDK Calc Mass | Result from `kaspad` | Exact Mined `computeMass` |
| --- | --- | ---: | ---: | ---: | ---: | --- | ---: |
| `v1-b0` | `22:24:40` | `1` | `0` | `100,000` | `626` | **Rejected:** `script units exceeded the amount committed in the input: used=100000, limit=9999` | — |
| `v1-b9` | `22:26` | `1` | `9` | `100,000` | `1,526` | **Rejected:** `script units exceeded the amount committed in the input: used=100000, limit=99999` | — |
| `v1-b10-lowfee` | `22:26` | `1` | `10` | `100,000` | `1,626` | **Rejected (standardness):** `100000 fees which is under the required amount of 162600 for compute mass 1626` | — |
| `v1-b10-mined` | `22:27` | `1` | `10` | `200,000` | `1,626` | **Accepted & Mined** | **`1,626`** |

---

## 4. Lever 2 — Uniform-Feerate (`all-25x`) Burst Series (`Tune-4A` through `Tune-6`)

### 4.1 Headline Dual-Node Evidence A & Block-Packing Results

All runs used `feeMode = all-25x` (uniform `1,200,000` sompi priority fee across active workers), `maxChainDepth = 2`, minimal `v0` `1-in/1-out` (`1,624` compute mass). Every dual-node comparison (`Tune-4A` Desk vs Linux, `Tune-5` Desk vs Mini, `Tune-6` Desk vs Mini) achieved **`0`-tx divergence** on in-window totals, own-fleet totals, tail totals, peak 10 s buckets, and duplicate share.

| Run | Window (CET) | Dur | Active Hosts | Dual-Node Diff | Blue/s | Med Tx/Blk (Compute %) | Dup Copy Share | Mined Non-CB (In-Win) | Standardized `tx/s` | **Own-Fleet `tx/s`** | Peak 10 s `tx/s` | Reorgs / Reds |
| --- | --- | ---: | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |
| *Tune-2 (ref)* | *21:39:11–21:41:11* | *120 s* | *Desk+Mini+Linux* | *0* | *8.575* | *307 (99.71%)* | *13.32%* | *271,478* | *2,262.32* | *2,259.35* | *2,620.70* | *1 / 0* |
| *Tune-3 (ref)* | *21:44:14–21:49:14* | *300 s* | *Desk+Mini+Linux* | *0* | *9.083* | *307 (99.71%)* | *14.39%* | *712,423* | *2,374.74* | *2,371.77* | *2,793.80* | *0 / 1* |
| **Tune-4A** | `22:27:50–22:29:50` | 120 s | Desk+Linux* | **0** | 9.742 | 305 (99.21%) | **10.84%** | 316,476 | **2,637.30** | **2,634.27** | **3,261.70** | Desk 1, Linux 2 / 0 |
| **Tune-4B** | `22:33:21–22:35:21` | 120 s | Desk+Linux* | — (Box) | **9.083** | 307 (99.71%) | **10.57%** | 295,813 | **2,465.11** | **2,462.07** | 2,797.80 | 0 / 0 |
| **Tune-5** | `22:43:31–22:45:31` | 120 s | **Desk+Mini+Linux** | **0** | 9.225 | 307 (99.71%) | **10.61%** | 299,428 | **2,495.23** | **2,492.22** | 2,777.60 | 0 / 0 |
| **Tune-6 (5m)** | `22:48:21–22:53:21` | **300 s** | **Desk+Mini+Linux** | **0** | **9.430** | **307 (99.71%)** | **10.19%** | **776,722** | **2,589.07** | **2,586.02** | **2,928.80** | **0 / 0** |

**Operational notes (transparently logged): in `Tune-4A`, the Mini PC skipped because its Node binary was not in the default shell PATH; in `Tune-4B`, the Mini PC used the wrong local RPC port. Both were fixed before `Tune-5` and `Tune-6`, where all three hosts fired in `<= 13 ms` / `<= 8 ms` lockstep with `0` rejects and `0` unmined transactions. Note that `Tune-4B` happened to match `Tune-3`'s exact `9.0833 BPS` (`1,090/120 = 2,725/300`), showing `+90.37 tx/s` (`271.39` vs `261.44` unique txs/blue) and `-3.82` percentage points duplicate share on published rounding (`10.57%` vs `14.39%`, `-3.83` pp unrounded); however, `Tune-4B` is **not** a fully controlled match against `Tune-3` because duration (`120 s` vs `300 s`), active hosts (`Desk+Linux` vs `Desk+Mini+Linux`), and Evidence A coverage (single-node Linux vs dual-node Desk/Mini) differed. **`Tune-6` vs `Tune-3`** is the matched 3-host, `300 s`, dual-node comparison.*

### 4.2 Tune-6 (5-Minute Sustained Validation) Per-Minute Trajectory

| Minute | In-Window Mined Non-CB | Mined `tx/s` |
| --- | ---: | ---: |
| Minute 0 (`0–60 s`) | `152,113` | `2,535.22` |
| Minute 1 (`60–120 s`) | `161,421` | `2,690.35` |
| Minute 2 (`120–180 s`) | `154,955` | `2,582.58` |
| Minute 3 (`180–240 s`) | `164,697` | **`2,744.95`** |
| Minute 4 (`240–300 s`) | `143,536` | `2,392.27` |
| **5-Minute Total / Avg** | **`776,722`** | **`2,589.07`** |

- Block fullness in `Tune-6`: `2,819 / 2,829` blue blocks (`99.65%`) were `>= 99%` compute-mass full (`2,820 / 2,829` `>= 95%`); median compute mass `498,568 / 500,000` (`99.71%`).
- Total copies across in-window blues: `864,923` (`2,883.08 copies/s`); unique txids across in-window blues: `776,752`; duplicate copies: `88,171` (`293.90/s`, `10.19%` share vs Tune-3's `399.31/s` and `14.39%` share; `776,752 + 88,171 = 864,923`). The `30`-tx difference between `776,752` (`uniqueTxidsInWindowBlues`) and `776,722` (`inWindowNonCb` accepted in-window) reflects boundary txids included in an in-window blue block whose first acceptance occurred outside the window (gaps on other runs: Tune-4A `15`, Tune-4B `34`, Tune-5 `11`; does not change published `10.19%`).

---

## 5. Exact 5-Way `txid` Attribution (Standing Rule 22 — External Noise Excluded)

### Tune-4A (`120 s`, 2-Host Desk+Linux Uniform `all-25x`, Dual-Node Desk vs Linux = `0`-tx diff)

| Sender / Category | Submitted | Mined In-Window | Mined In-Tail (`60 s`) | Unmined | In-Window `tx/s` | Share of Own-Fleet |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 3-year-old desktop gaming PC (`220` workers) | `274,335` | `256,384` | `17,951` | `0` | `2,136.53` | `81.11%` |
| Linux host (`48` workers) | `64,926` | `59,609` | `5,317` | `0` | `496.74` | `18.86%` |
| Mini PC (offline in Tune-4A) | `0` | `0` | `0` | `0` | `0.00` | `0.00%` |
| Canary lanes (`48` lanes) | `231` | `119` | `112` | `0` | `0.99` | `0.04%` |
| **Combined Own-Fleet Total** | **`339,492`** | **`316,112`** | **`23,380`** | **`0`** | **`2,634.27`** | **`100.00%`** |
| External ambient TN14 (excluded) | — | `364` | `352` | — | `3.03` | *excluded* |

### Tune-4B (`120 s`, 2-Host Desk+Linux Uniform `all-25x`, Single-Node Linux Evidence A)

| Sender / Category | Submitted | Mined In-Window | Mined In-Tail (`60 s`) | Unmined | In-Window `tx/s` | Share of Own-Fleet |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 3-year-old desktop gaming PC (`220` workers) | `255,686` | `238,789` | `16,897` | `0` | `1,989.91` | `80.82%` |
| Linux host (`48` workers) | `61,680` | `56,536` | `5,144` | `0` | `471.13` | `19.14%` |
| Mini PC (offline in Tune-4B) | `0` | `0` | `0` | `0` | `0.00` | `0.00%` |
| Canary lanes (`48` lanes) | `230` | `124` | `106` | `0` | `1.03` | `0.04%` |
| **Combined Own-Fleet Total** | **`317,596`** | **`295,449`** | **`22,147`** | **`0`** | **`2,462.07`** | **`100.00%`** |
| External ambient TN14 (excluded) | — | `364` | `349` | — | `3.03` | *excluded* |

### Tune-5 (`120 s`, 3-Host Uniform `all-25x`)

| Sender / Category | Submitted | Mined In-Window | Mined In-Tail (`60 s`) | Unmined | In-Window `tx/s` | Share of Own-Fleet |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 3-year-old desktop gaming PC (`220` workers) | `227,346` | `210,111` | `17,235` | `0` | `1,750.93` | `70.26%` |
| Linux host (`48` workers) | `50,312` | `45,516` | `4,796` | `0` | `379.30` | `15.22%` |
| Mini PC (`40` workers) | `47,658` | `43,335` | `4,323` | `0` | `361.13` | `14.49%` |
| Canary lanes (`48` lanes) | `229` | `104` | `125` | `0` | `0.87` | `0.03%` |
| **Combined Own-Fleet Total** | **`325,545`** | **`299,066`** | **`26,479`** | **`0`** | **`2,492.22`** | **`100.00%`** |
| External ambient TN14 (excluded) | — | `362` | `353` | — | `3.02` | *excluded* |

### Tune-6 (`300 s`, 5-Minute 3-Host Sustained Validation, Uniform `all-25x`)

| Sender / Category | Submitted | Mined In-Window | Mined In-Tail (`60 s`) | Unmined | In-Window `tx/s` | Share of Own-Fleet |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 3-year-old desktop gaming PC (`220` workers) | `568,661` | `551,600` | `17,061` | `0` | `1,838.67` | `71.10%` |
| Linux host (`48` workers) | `121,560` | `116,244` | `5,316` | `0` | `387.48` | `14.98%` |
| Mini PC (`40` workers) | `111,556` | `107,634` | `3,922` | `0` | `358.78` | `13.87%` |
| Canary lanes (`48` lanes) | `570` | `329` | `241` | `0` | `1.10` | `0.04%` |
| **Combined Own-Fleet Total** | **`802,347`** | **`775,807`** | **`26,540`** | **`0`** | **`2,586.02`** | **`100.00%`** |
| External ambient TN14 (excluded) | — | `915` | `510` | — | `3.05` | *excluded* |

---

## 6. Core Study Datapoints: Fees, Confirmation Latency & Node Stability

### 6.1 Fees (tKAS Submitted)

| Run | Desktop tKAS | Mini PC tKAS | Linux Host tKAS | Total Fleet tKAS | Avg Fee / Tx (tKAS) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Tune-4A (`120 s`) | `3,737.54` | `0.00` | `884.55` | `4,622.09` | `0.013624` |
| Tune-4B (`120 s`) | `3,483.47` | `0.00` | `840.33` | `4,323.79`* | `0.013624` |
| Tune-5 (`120 s`) | `3,097.36` | `649.29` | `685.45` | `4,432.11`* | `0.013624` |
| **Tune-6 (`300 s`)** | **`7,747.44`** | **`1,519.84`** | **`1,656.13`** | **`10,923.41`** | **`0.013624`** |

*Totals are rounded from exact sompi sums (worker fleet only; excludes `3.97 tKAS` of Tune-6 canary fees), so rounded host parts can differ by `±0.01 tKAS` (`Tune-4B` exact `4,323.794384`, `Tune-5` exact `4,432.105184`).*

### 6.2 Canary Confirmation Rates & Latency Percentiles (`0` Skips, `100%` Confirmed Across All Runs & Tiers)

| Run | Tier | Probes (Conf %) | Wall `p50` | Wall `p90` | Wall `p95` | Wall `p99` | Wall `max` | DAA `p50` / `p99` |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| **Tune-4A** | `canary_1x` | `77/77` (100%) | `67.70 s` | `115.07 s` | `120.87 s` | `125.53 s` | `126.65 s` | `661 / 1,235` |
| | `canary_5x` | `77/77` (100%) | `27.25 s` | `76.63 s` | `87.20 s` | `111.03 s` | `120.00 s` | `279 / 1,089` |
| | `canary_25x` | `77/77` (100%) | **`3.17 s`** | `8.54 s` | `12.80 s` | `17.30 s` | `19.89 s` | `33 / 166` |
| **Tune-4B** | `canary_1x` | `77/77` (100%) | `61.23 s` | `113.45 s` | `119.25 s` | `124.29 s` | `126.61 s` | `569 / 1,147` |
| | `canary_5x` | `77/77` (100%) | `35.46 s` | `81.63 s` | `95.85 s` | `103.44 s` | `116.41 s` | `320 / 959` |
| | `canary_25x` | `76/76` (100%) | **`3.87 s`** | `9.87 s` | `12.75 s` | `19.09 s` | `22.91 s` | `35 / 172` |
| **Tune-5** | `canary_1x` | `77/77` (100%) | `66.61 s` | `115.99 s` | `123.38 s` | `128.21 s` | `129.37 s` | `639 / 1,250` |
| | `canary_5x` | `76/76` (100%) | `44.16 s` | `94.25 s` | `103.86 s` | `121.19 s` | `126.95 s` | `417 / 1,121` |
| | `canary_25x` | `76/76` (100%) | **`5.24 s`** | `17.02 s` | `18.03 s` | `31.16 s` | `33.21 s` | `53 / 292` |
| **Tune-6 (5m)** | `canary_1x` | `190/190` (100%) | `155.23 s` | `273.97 s` | `292.18 s` | `305.35 s` | `308.59 s` | `1,459 / 2,884` |
| | `canary_5x` | `190/190` (100%) | `46.56 s` | `150.44 s` | `211.38 s` | `251.92 s` | `309.45 s` | `441 / 2,399` |
| | `canary_25x` | `190/190` (100%) | **`3.21 s`** | **`12.74 s`** | **`17.86 s`** | **`23.32 s`** | **`41.64 s`** | **`34 / 239`** |

### 6.3 Node Stability & Mempool Drain (Tune-6 5-Minute Validation)

| Node | `kaspad` Crashes | Peak Mempool | Post-Drain Mempool (`45 s`) | Peak `kaspad` RAM | Min Free Disk | Lockstep Start Skew |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 3-year-old desktop gaming PC | `0` | `33,790` | `0` | `5,331 MB` | `198.91 GB` | `+8 ms` |
| Mini PC | `0` | `28,060` | `37` | `4,307 MB` | `116.00 GB` | `+2 ms` |
| Linux host | `0` | `30,070` | `49` | `4,611 MB` | `77.34 GB` | `0 ms` |

- All three `kaspad v2.3.0-tn14.1` nodes remained continuously synced with `0` crashes, `0` RPC disconnects, `0` reorgs, and `0` red blocks across the entire 5-minute `Tune-6` validation window.

---

## 7. Key Takeaways for Stage 9B

- **New winning burst profile:** `feeMode = all-25x`, `maxChainDepth = 2`, minimal `v0` `1-in/1-out` (`1,624` compute mass) across all three hosts (`308` workers) + `48` canary lanes.
- **Why it wins:** Equalizing feerate weights across the ready frontier neutralizes `ALPHA = 3` cubic-weight concentration, cutting parallel-block duplicate copies from `14.39%` to `10.19%`, lifting 5-minute sustained mined throughput from `2,374.74` to **`2,589.07 tx/s`** (and `2,637.30 tx/s` over 120 s with `3,261.70 tx/s` peak 10 s), slashing `canary_25x` p50 latency from `59.4 s` to **`3.21 s`**, and cutting tKAS fee burn by `~65%`.
- **No upper bound claimed:** These numbers represent the highest verified on-chain rates observed under this specific setup and tooling.

---

## Round 9 Adversarial Cross-Audit Note (Grok Build ↔ Grok Bot)

- **Audited:** 2026-12-26 (local Grok Build CLI on 3-year-old desktop gaming PC, read-only over full Wave 2 bundle + `Tune-3` reference artifacts + `max-tps-evidence-a-v3.cjs`).
- **Verdict:** **GO-WITH-ERRATUM** (`0` Critical, `2` Major, `7` Minor, `6` Nuance). All headline mined rates, dual-node `0`-tx diffs, duplicate shares, canary percentiles, and Tune-6 stability telemetry reproduced.
- **Errata applied in this revision:** `GB9-1` (removed "clean controlled" wording on `Tune-4B` vs `Tune-3`; designated `Tune-6` vs `Tune-3` as the matched 3-host, 300 s, dual-node comparison), `GB9-2` (added full 5-way Standing Rule 22 tables for `Tune-4A` and `Tune-4B`), `GB9-3` (published both `uniqueTxidsInWindowBlues` = `776,752` and `inWindowNonCb` = `776,722` with `30`-tx boundary gap explained), `GB9-4` (decomposed `+214.33 tx/s` into `+123.70 tx/s` density + `+90.63 tx/s` blue-rate slice), `GB9-5` (published `unresolvedBlues = 3`, post-window mempool sample timing, and sign direction), `GB9-6` (corrected v1 script-unit math and removed unverified 2-byte explanation), `GB9-7` (archived `v1-boundary-result.json` and `v1-budget10-mined.json` alongside the Wave 2 artifacts), `GB9-8` (rounded Tune-4B total from exact sompi sum to `4,323.79` and printed `0.013624` exact worker avg fee), `GB9-9` (printed Tune-4A reorgs as `Desk 1, Linux 2`), `GB9-10` (updated fee cut to exact `66.40%` fleet / `68.98%` per tx).
