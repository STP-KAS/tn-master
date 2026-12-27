> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa testnets only (`TN10`, `TN13`, `TN14`, closed environments); tKAS has no value.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.

# TN14 Step 3 — Additional Opcode & Covenant Rails Implementation and 3-Host Heavy-Congestion Soak

- **Date:** 2026-12-27 (Europe/Brussels, CET / UTC+1)
- **Network:** Kaspa Testnet-14 (TN14) only (`kaspad v2.3.0-tn14.1` on all three synced nodes; strictly testnet only, never mainnet)
- **Fleet:** 3-host synchronized sender fleet — 3-year-old desktop gaming PC (Windows 11 Pro, 16 cores / 24 threads), Mini PC (Windows 11 Pro, 6 cores / 12 threads), and Linux host (8 vCPUs), coordinated by Grok Bot under Standing Rule 22 (`0` address overlap across all `1,260` checked addresses: `224` brand-new Step 3 P2SH workers, `600` Wave 3 `p2sh_0sigop` workers, Stage 9B PQ/covenant/regular baseline workers, and `48` isolated P2PK canary lanes).
- **Verification:** Deterministic dual-node Evidence A v3 (`getVirtualChainFromBlock`, `deterministic_tail_timestamp_bound`) run independently on the 3-year-old desktop gaming PC and Linux host with **`0`-field diff** on both the full 33-rail Evidence A bundle and the canary latency verification bundle, plus exact per-host and per-rail `txid` attribution excluding external ambient TN14 traffic.

---

## 1. Executive Summary

Step 3 of [docs/TN14-CAMPAIGN-PLAN.md](../docs/TN14-CAMPAIGN-PLAN.md) built, unit-probed, and soak-tested **7 brand-new TN14 script/opcode/covenant rails** on top of our Wave 3 `0`-sig-op P2SH high-rate baseline and Stage 9B's PQ + SilverScript covenant + payload profile:

1. **7 Brand-New TN14 Rails Implemented & Unit-Probed (`7/7` mined, `0` rejects):**
   - `merkle_fold_sha256` — exercises TN14's `OP_MERKLEFOLD` (`0xe4`) opcode in tree mode (8-step SHA-256 Merkle inclusion proof, 256-byte sibling witness, `17,727` script units, `sigOpCount = 2`, `2,911` compute mass).
   - `blake3_keyed_p2sh` — chains TN14's native `OP_BLAKE3` (`0xd9`) and `OP_BLAKE3WITHKEY` (`0xda`) preimage verification (`0` sig-ops, `681` compute mass).
   - `csfs_oracle_p2sh` — exercises `OP_CHECKSIGFROMSTACK` (`0xd7`) Schnorr oracle attestation over arbitrary 32-byte stack hashes (`sigOpCount = 1`, `1,710` compute mass).
   - `introspect_cov_p2sh` — native self-perpetuating recursive introspection covenant using `OP_TXOUTPUTCOUNT`, `OP_TXINPUTSPK`, `OP_TXOUTPUTSPK`, `OP_TXINPUTAMOUNT`, `OP_TXOUTPUTAMOUNT`, and `OP_TXPAYLOADLEN` with a live payload on every hop (soak payload `42–44` bytes; the script requires `>= 32` bytes) (`0` sig-ops, `646` compute mass).
   - `cltv_csv_vault_p2sh` — exercises both `OP_CHECKLOCKTIMEVERIFY` (`0xb0`) and `OP_CHECKSEQUENCEVERIFY` (`0xb1`) DAA timelock/sequence-lock validation (`0` sig-ops, `591` compute mass).
   - `multisig_2of3_p2sh` — live 2-of-3 Schnorr threshold multisig via `OP_CHECKMULTISIG` (`0xae`) with 3 pubkeys and 2 per-transaction Schnorr signatures (`sigOpCount = 3`, `3,805` compute mass).
   - `cat_substr_dualhash_p2sh` — exercises byte-splicing (`OP_CAT` `0x7e`, `OP_SUBSTR` `0x7f`) combined with dual native hashing (`OP_SHA256` `0xa8` + `OP_BLAKE2B` `0xaa`) (`0` sig-ops, `688` compute mass).
2. **Combined 5-Minute 3-Host Heavy-Congestion Soak (`02:22:03`–`02:27:03` CET, `33` Active Rails Simultaneously):**
   - **Mined in window:** **`979,752`** accepted non-coinbase transactions (**`3,265.84 tx/s`** sustained over `300 s`), of which **`978,652`** (**`3,262.17 tx/s`**) were our own fleet and `1,100` (`3.67 tx/s`) external ambient TN14 transactions were explicitly excluded.
   - **Peaks:** peak 10 s bucket **`3,921.60 tx/s`**; peak minute (minute 4) **`3,385.00 tx/s`** (`203,100` txs).
   - **All 7 brand-new rails:** **`104,572 / 104,572`** (**`100.00%`**) mined across all three hosts with **`0` rejects** and `0` unmined.
   - **Complete fleet accounting:** **`1,001,555 / 1,001,555`** (**`100.00%`**) own-fleet submitted transactions mined across pre-window warmup, 300 s window, and 60 s tail (**`0` unmined**, `0` cross-host txid overlap, `0`-field dual-node diff).
3. **Fees, Confirmation Latency & Node Stability (Standing Rule 9):**
   - **Fees:** `p2sh_0sigop` + 7 new rails burned `3,413.4031 tKAS` (`~515–542 sompi/g`) while all 574 canary probes cost `3.9882 tKAS` (`3,417.3913 tKAS` tracked total); node priority feerate peaked at `2,315.0 sompi/g` and normal feerate peaked at `273.9 sompi/g`.
   - **Canaries (`100%` confirmed, `0` skips, `0` evictions):** `canary_25x` confirmed at **`1.492 s` p50 / `5.361 s` p99** (`6.850 s` max), `canary_5x` at `10.181 s` p50 / `53.062 s` p99, and `canary_1x` at `122.523 s` p50 / `299.827 s` p99 (`306.727 s` max) — an **`82×` p50 separation** between `25x` and `1x` under full 33-rail heavy congestion.
   - **Node stability:** **`0` crashes, `0` reorgs, `0` red blocks** across `2,533` blue blocks (`14.25%` parallel-block duplicate-copy share), the desktop gaming PC and Mini PC mempools drained to `0` in `10.11 s` and `9.11 s`, and free disk remained `>= 67.90 GB` on every host.

To date we have seen no signs that Kaspa itself is breakable under our load.

---

## 2. New Additional Rails — Specification & Live TN14 Unit Probe

Before the 3-host soak, each of the 7 new rails was unit-probed live on TN14 (funded, spent, and confirmed mined on-chain with `0` rejects) to lock in exact script-unit budgets, `sigOpCount`, and compute/storage mass:

| New Rail | TN14 Opcodes Exercised | `sigOpCount` | Redeem (B) | SigScript (B) | Compute Mass | Storage Mass | Soak Fee (sompi / tx) | Effective Rate (sompi/g) | Unit Probe |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `merkle_fold_sha256` | `OP_MERKLEFOLD` (`0xe4`, 8-step SHA-256 tree, `17,727` script units) | `2` | `48` | `342` | `2,911` | `0` | `1,500,000` | `515.3` | Mined |
| `blake3_keyed_p2sh` | `OP_BLAKE3` (`0xd9`) + `OP_BLAKE3WITHKEY` (`0xda`) | `0` | `77` | `112` | `681` | `0` | `360,000` | `528.6` | Mined |
| `csfs_oracle_p2sh` | `OP_CHECKSIGFROMSTACK` (`0xd7`, 64B Schnorr oracle sig) | `1` | `42` | `141` | `1,710` | `0` | `900,000` | `526.3` | Mined |
| `introspect_cov_p2sh` | `OP_TXOUTPUTCOUNT`, `OP_TXINPUTSPK`, `OP_TXOUTPUTSPK`, `OP_TXINPUTAMOUNT`, `OP_TXOUTPUTAMOUNT`, `OP_TXPAYLOADLEN` (+ payload `>= 32` B; soak payload `42–44` B) | `0` | `31` | `32` | `646` | `0` | `350,000` | `541.8` | Mined |
| `cltv_csv_vault_p2sh` | `OP_CHECKLOCKTIMEVERIFY` (`0xb0`) + `OP_CHECKSEQUENCEVERIFY` (`0xb1`) | `0` | `21` | `22` | `591` | `0` | `320,000` | `541.5` | Mined |
| `multisig_2of3_p2sh` | `OP_CHECKMULTISIG` (`0xae`, 2-of-3 Schnorr threshold) | `3` | `102` | `236` | `3,805` | `0` | `2,000,000` | `525.6` | Mined |
| `cat_substr_dualhash_p2sh` | `OP_CAT` (`0x7e`) + `OP_SUBSTR` (`0x7f`) + `OP_SHA256` (`0xa8`) + `OP_BLAKE2B` (`0xaa`) | `0` | `83` | `119` | `688` | `0` | `360,000` | `523.3` | Mined |

**Protocol findings confirmed during live unit probing:**
- `OP_MERKLEFOLD` (`0xe4`) with 8 SHA-256 tree steps consumed `17,727` script units; `sigOpCount = 0` enforces a `9,999`-unit limit, while committing `sigOpCount = 2` cleanly satisfies TN14's script-unit budget.
- Kaspa's `OP_CHECKLOCKTIMEVERIFY` (`0xb0`) and `OP_CHECKSEQUENCEVERIFY` (`0xb1`) pop their operand directly from the stack (unlike Bitcoin BIP65/BIP112, no trailing `OP_DROP` is used).
- `cltv_csv_vault_p2sh`: `OP_CHECKLOCKTIMEVERIFY` was committed to DAA `1,347,611`, which was already `13,340` DAA below the baseline start, and `OP_CHECKSEQUENCEVERIFY` was fed `0` with input `sequence 0`. Both opcodes executed on every spend, but this soak did not test a lock that was still in the future or a non-zero relative lock.
- `OP_CHECKSIGFROMSTACK` (`0xd7`) validates a raw 64-byte x-only Schnorr signature (no sighash byte).

- Compute-mass values and the `17,727` script-unit figure come from the live TN14 unit-probe console output recorded during implementation. That console output was not saved as a separate artifact, and these values were not recomputed offline for this report.

**Zero-overlap worker provisioning (Standing Rules 19 & 22):**
- Generated `224` isolated P2SH worker addresses (`32` per new rail: `16` desktop gaming PC, `8` Mini PC, `8` Linux host), checked against `1,036` existing addresses across Wave 3 P2SH, P2PK, Stage 9B baseline, and canary lanes (**`0` overlap**).
- Funded all `224` workers with `8 × 15 tKAS` confirmed depth-0 UTXOs (`1,792` UTXOs verified before launch, `minPerWorker = 8`).

---

## 3. Dual-Node Evidence A v3 — Headline Results

| Metric | Verified Value |
| --- | ---: |
| Scored window (Europe/Brussels, CET) | `2026-12-27 02:22:03` – `02:27:03` (`300 s`) |
| Tail window | `02:27:03` – `02:28:03` (`60 s`) |
| Active rails simultaneously | **`33`** (`7` new rails + `3`-host `p2sh_0sigop` + `20` Stage 9B PQ/covenant/payload/regular rails + `3` canary tiers) |
| Mined accepted non-coinbase txs in window | **`979,752`** |
| Sustained in-window mined `tx/s` | **`3,265.84 tx/s`** |
| Own-fleet mined in window (external excluded) | **`978,652`** (**`3,262.17 tx/s`**) |
| External ambient TN14 in window (excluded) | `1,100` (`3.67 tx/s`) |
| Tail (`60 s`) non-coinbase mined | `13,809` (own-fleet `13,351`, external `458`) |
| Peak 10 s bucket | **`3,921.60 tx/s`** |
| Peak minute (minute 4, `02:25:03`–`02:26:03`) | **`3,385.00 tx/s`** (`203,100` txs) |
| Per-minute mined non-coinbase counts (m1–m5) | `189,617` / `200,411` / `196,004` / `203,100` / `190,620` |
| Own-fleet total submitted / mined (pre + win + tail) | **`1,001,555 / 1,001,555`** (**`100.00%`**, **`0` unmined**) |
| Cross-host txid overlap | **`0`** |
| Dual-node Evidence A v3 diff (desktop gaming PC vs. Linux host) | **`0` fields** (both full 33-rail and canary bundles) |
| Blue blocks / Red blocks / Reorgs in window | `2,533` / **`0`** / **`0`** |
| Parallel-block duplicate-copy share | `14.25%` (`(1,142,574 − 979,791) / 1,142,574`; `1,142,574` non-coinbase copies across `979,791` unique txs in window blue blocks) |

**Operational notes (Standing Rule 16):**
1. An initial launch attempt prior to the scored run pointed the Mini PC runner at the wrong local RPC endpoint, causing the Mini PC wait step to stall and delaying the Linux launch; those processes were terminated cleanly, the Mini PC endpoint was corrected, and the clean synchronized 3-host soak reported above was executed from scratch.
2. During the scored run, the Linux `p2sh_0sigop` host logged `25` local `RPC request timeout` rejections under `16,619` mempool load (`0` script/consensus rejects; all `83,264` submitted transactions mined at `100%`).
3. On the Stage 9B regular baseline, `desk_reg_priority_100x` submitted `0` transactions because its worker UTXOs had been depleted during the aborted pre-launch; all `33` active rails ran and confirmed at `100%`.
4. Start skew versus the planned `02:22:03` start: desktop gaming PC `10–45 ms`; Mini PC new-rail shards `14 ms`, Mini PC `p2sh_0sigop` shards `1,651–1,763 ms`; Linux host new-rail shards `7,137 ms` and Linux `p2sh_0sigop` shards `7,270–7,293 ms`. The Linux host therefore sent for about `7 s` less inside the scored window, and its new-rail sender (which ends `300 s` after its actual start) kept submitting for about `7 s` after the window closed; those late submissions are counted in the `60 s` tail, and every one of them mined.

---

## 4. Per-Host & Per-Rail Verified Attribution

### 4.1 Per-Host Summary

| Host / Lane | Submitted | Mined Pre-Window | Mined In-Window | Mined In-Tail | Total Mined | Confirmed % | Window `tx/s` | Share of Own-Fleet Window |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3-year-old desktop gaming PC | `728,482` | `9,552` | `708,420` | `10,510` | `728,482` | `100.00%` | `2,361.40` | `72.39%` |
| Mini PC | `176,029` | `0` | `173,338` | `2,691` | `176,029` | `100.00%` | `577.79` | `17.71%` |
| Linux host | `96,470` | `0` | `96,470` | `0` | `96,470` | `100.00%` | `321.57` | `9.86%` |
| Canary lanes (`48` isolated lanes) | `574` | `0` | `424` | `150` | `574` | `100.00%` | `1.41` | `0.04%` |
| **Own-fleet total** | **`1,001,555`** | **`9,552`** | **`978,652`** | **`13,351`** | **`1,001,555`** | **`100.00%`** | **`3,262.17`** | **`100.00%`** |

*(Pre-window mined txs on the desktop gaming PC are from the Stage 9B PQ/covenant baseline that warmed up `45 s` before the synchronized `02:22:03` window start so the PQ and covenant rails were already running when the synchronized window opened. `quhash_utxo_churn` completed all `40` of its transactions during that warmup, so it contributed `0` in-window transactions.)*

### 4.2 Brand-New Step 3 Additional Rails (3-Host Breakdown)

| New Rail | Desk Subm. | Mini Subm. | Linux Subm. | Total Subm. | Rejects | Mined In-Win | Mined In-Tail | Total Mined | Confirmed % | Fee Burn (`tKAS`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `cltv_csv_vault_p2sh` | `9,517` | `4,400` | `1,990` | `15,907` | `0` | `15,718` | `189` | `15,907` | `100%` | `50.9024` |
| `introspect_cov_p2sh` | `9,297` | `4,399` | `1,981` | `15,677` | `0` | `15,488` | `189` | `15,677` | `100%` | `54.8695` |
| `blake3_keyed_p2sh` | `8,848` | `4,164` | `1,897` | `14,909` | `0` | `14,722` | `187` | `14,909` | `100%` | `53.6724` |
| `multisig_2of3_p2sh` | `8,788` | `4,207` | `1,830` | `14,825` | `0` | `14,633` | `192` | `14,825` | `100%` | `296.5000` |
| `cat_substr_dualhash_p2sh` | `8,692` | `4,098` | `1,883` | `14,673` | `0` | `14,487` | `186` | `14,673` | `100%` | `52.8228` |
| `csfs_oracle_p2sh` | `8,692` | `4,122` | `1,818` | `14,632` | `0` | `14,443` | `189` | `14,632` | `100%` | `131.6880` |
| `merkle_fold_sha256` | `8,236` | `3,906` | `1,807` | `13,949` | `0` | `13,759` | `190` | `13,949` | `100%` | `209.2350` |
| **All 7 new rails total** | **`62,070`** | **`29,296`** | **`13,206`** | **`104,572`** | **`0`** | **`103,250`** | **`1,322`** | **`104,572`** | **`100%`** | **`849.6901`** |

### 4.3 Coexisting Wave 3 `p2sh_0sigop`, PQ, SilverScript Covenant, Payload & Regular Rails

| Rail Group / Rail | Submitted | Mined Pre | Mined In-Win | Mined In-Tail | Total Mined | Confirmed % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `desk_p2sh_0sigop` (Wave 3 rail) | `624,574` | `0` | `615,429` | `9,145` | `624,574` | `100%` |
| `mini_p2sh_0sigop` (Wave 3 rail) | `146,733` | `0` | `144,468` | `2,265` | `146,733` | `100%` |
| `box_p2sh_0sigop` (Wave 3 rail) | `83,264` | `0` | `83,264` | `0` | `83,264` | `100%` |
| `pq_blake2s_p2sh` | `12,445` | `1,618` | `10,827` | `0` | `12,445` | `100%` |
| `pq_blake2s_prio25x` | `7,153` | `1,104` | `6,049` | `0` | `7,153` | `100%` |
| `pq_payload_64k` | `1,271` | `400` | `715` | `156` | `1,271` | `100%` |
| `pq_blake2s_payload32k` | `195` | `59` | `130` | `6` | `195` | `100%` |
| `sphincs_lock_spend` (SLH-DSA PQ) | `506` | `87` | `419` | `0` | `506` | `100%` |
| `wotsc_lock_spend` (WOTS+C PQ; counter `18200 → 18416`) | `204` | `36` | `168` | `0` | `204` | `100%` |
| `finite_field` | `756` | `132` | `624` | `0` | `756` | `100%` |
| `quhash_utxo_churn` | `40` | `40` | `0` | `0` | `40` | `100%` |
| `argent` (SilverScript covenant family) | `8,117` | `2,404` | `5,713` | `0` | `8,117` | `100%` |
| `tictactoe` (SilverScript covenant family) | `2,765` | `1,000` | `1,758` | `7` | `2,765` | `100%` |
| `ksd_swap` (SilverScript covenant family) | `2,471` | `877` | `1,582` | `12` | `2,471` | `100%` |
| `ksd_mint` (SilverScript covenant family) | `568` | `189` | `373` | `6` | `568` | `100%` |
| `agenc` (SilverScript covenant family) | `444` | `161` | `282` | `1` | `444` | `100%` |
| `bulk_32kb` | `3,405` | `959` | `2,446` | `0` | `3,405` | `100%` |
| Desk regular (`p2pk`, `priority_25x`, `priority_5x`, `payload_64k`, `churn`, `p2sh`) | `1,498` | `486` | `731` | `281` | `1,498` | `100%` |
| Canary lanes (`canary_1x`, `canary_5x`, `canary_25x`) | `574` | `0` | `424` | `150` | `574` | `100%` |

---

## 5. Fees, Confirmation Latency & Node Stability (Standing Rule 9)

### 5.1 Fee Burn & Feerate Curves

| Fleet / Component | Fee Burn (`tKAS`) | Notes |
| --- | ---: | --- |
| Wave 3 `p2sh_0sigop` — 3-year-old desktop gaming PC | `1,873.7220` | `624,574` txs × `300,000` sompi (`521.7 sompi/g`) |
| Wave 3 `p2sh_0sigop` — Mini PC | `440.1990` | `146,733` txs × `300,000` sompi (`521.7 sompi/g`) |
| Wave 3 `p2sh_0sigop` — Linux host | `249.7920` | `83,264` txs × `300,000` sompi (`521.7 sompi/g`) |
| 7 brand-new Step 3 rails — Desktop / Mini / Linux | `849.6901` | `503.6659` desktop gaming PC + `239.0477` Mini PC + `106.9765` Linux host (`515–542 sompi/g`) |
| Canary lanes (`1x` / `5x` / `25x`) | `3.9882` | `0.3118` (`1x`) + `1.0742` (`5x`) + `2.6022` (`25x`) |
| **Tracked high-rate + new-rail + canary total** | **`3,417.3913`** | *(Plus Stage 9B PQ/covenant/payload baseline fees)* |

- **Node fee estimator telemetry (desktop gaming PC, 30 s samples):** priority feerate jumped from `644.0 sompi/g` pre-soak to a peak of **`2,315.0 sompi/g`** (stabilizing at `1,600–1,899 sompi/g`); normal feerate peaked at **`273.9 sompi/g`** (stabilizing at `196.9–224.9 sompi/g`).

### 5.2 Canary Confirmation Latency (Dual-Node Verified, `0`-Field Diff)

| Canary Tier | Sent / Confirmed | Skips / Evicted | `p50` (s) | `p90` (s) | `p95` (s) | `p99` (s) | `max` (s) | `p50` DAA | `p90` DAA | `p95` DAA | `p99` DAA | `max` DAA |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `canary_1x` (`162,400` sompi, `100 sompi/g`) | `192 / 192` (`100%`) | `0 / 0` | `122.523` | `258.456` | `285.752` | `299.827` | `306.727` | `1,060` | `2,223` | `2,443` | `2,546` | `2,621` |
| `canary_5x` (`562,400` sompi, `346 sompi/g`) | `191 / 191` (`100%`) | `0 / 0` | `10.181` | `27.961` | `40.512` | `53.062` | `61.362` | `88` | `253` | `344` | `465` | `512` |
| `canary_25x` (`1,362,400` sompi, `839 sompi/g`) | `191 / 191` (`100%`) | `0 / 0` | **`1.492`** | `2.832` | `3.441` | **`5.361`** | `6.850` | `17` | `29` | `33` | `52` | `54` |

### 5.3 Multi-Host Compute & Node Stability Telemetry

| Telemetry Metric | 3-Year-Old Desktop Gaming PC (24t) | Mini PC (12t) | Linux Host (8 vCPU) |
| --- | ---: | ---: | ---: |
| CPU utilization (avg / max) | `66.3% / 80.8%` | `78.9% / 94.3%` | `26.2% / 77.7%` |
| Peak `kaspad` RAM | `9,000 MB` | `5,226 MB` | `5,547 MB` |
| Minimum free RAM observed | `4,012 MB` | `670 MB` | `5,949 MB` |
| Minimum free disk (Rule 13 floor `15 GB`) | `182.13 GB` | `106.46 GB` | `67.90 GB` |
| Peak / Avg mempool during soak | `16,682` peak (baseline sampler) / `14,278` avg (p2sh sampler; p2sh peak `16,561`) | `16,976 / 14,009` | `16,619 / 14,526` |
| Post-run mempool drain | `0` in `10.11 s` (`6.02 s` baseline) | `0` in `9.11 s` | `1,821` when the host writer exited (later drain not separately recorded) |
| `kaspad` crashes / reorgs / red blocks | `0 / 0 / 0` | `0 / 0 / 0` | `0 / 0 / 0` |

Sources: desktop gaming PC figures combine the `p2sh_0sigop` host sampler and the Stage 9B baseline sampler (the lower disk value and the higher mempool peak are used). Mini PC figures come from the Mini PC `p2sh_0sigop` host compact summary. Linux host figures come from the Linux `p2sh_0sigop` host compact summary.

---

## 6. Adversarial Cross-Audit (Round 12)

- **Auditor:** Local Grok Build CLI on the 3-year-old desktop gaming PC, inspecting the 7 new rail builders, both Evidence A v3 verifiers, the dual-node Evidence A and canary JSON pairs, host compact summaries, and this draft.
- **Verdict:** **`GO-WITH-ERRATUM`**. The auditor confirmed that all 7 new rails execute the opcodes they name, that the dual-node outputs differ in `0` content fields, and that the headline throughput, per-host, per-rail, fee, and canary figures match the raw JSON.
- **Errata fixed before commit:** (1) the introspection rail payload was described as `64` bytes; the soak payload was `42–44` bytes against a `>= 32` byte check; (2) removed the claim that every PQ and covenant rail was active for the whole window, since `quhash_utxo_churn` finished during warmup; (3) desktop minimum free disk corrected from `182.32 GB` to `182.13 GB`; (4) desktop mempool peak and average labelled by sampler; (5) removed an unsupported claim that the Linux mempool drained cleanly afterward; (6) Mini PC telemetry confirmed against its archived host compact summary; (7) qualified `cltv_csv_vault_p2sh` as executing an already-open lock and a zero relative lock; (8) "all other `33` active rails" corrected to "all `33` active rails"; (9) duplicate-copy share written as an explicit formula; (10) the premature "reconciled" sentence removed, and the compute-mass and script-unit figures labelled as coming from the unsaved unit-probe console output.
- **Also disclosed after the audit:** per-host start skew, including the Linux host starting about `7.1–7.3 s` late.
