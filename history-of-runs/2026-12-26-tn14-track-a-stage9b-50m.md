> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa testnets only (`TN10`, `TN13`, `TN14`, closed environments); tKAS has no value.

# TN14 Track A Stage 9B — 50-Minute Mixed-Rail + PQ Baseline with Five Synchronized 3-Machine Uniform `all-25x` Bursts

- **Date:** 2026-12-26 23:25:00 through 2026-12-27 00:15:37 (Europe/Brussels, CET / UTC+1)
- **Network:** Kaspa Testnet-14 (TN14) only (`kaspad v2.3.0-tn14.1` on all three synced nodes)
- **Run tool & OS:** run with Grok Bot; senders on Windows 11 Pro (3-year-old desktop gaming PC and Mini PC) and the Linux host
- **Fleet:** continuous mixed-rail + PQ baseline on the 3-year-old desktop gaming PC and the Mini PC, plus `48` isolated canary lanes (`16` per fee tier: `1x`, `5x`, `25x`), overlaid with five synchronized `180 s` uniform `all-25x` bursts from the 3-year-old desktop gaming PC (`220` workers, `20` shards), Mini PC (`40` workers, `6` shards), and Linux host (`48` workers, `8` shards). Pre-flight isolated address census: `436` addresses, `0` overlaps. Submitted-txid overlap across Desk, Mini, Linux, and canary sets: `0`.
- **Verification:** Deterministic dual-node Evidence A v3 (3-year-old desktop gaming PC vs Linux host), exact 5-way `txid` attribution excluding external ambient TN14 traffic per Standing Rule 22. Dual-node field diff excluding node label: **`0`**.

---

## 1. Executive Summary

Stage 9B ran for `3,000 s` on public TN14. The continuous baseline carried the 26-rail mix plus PQ opcodes, and five `180 s` 3-machine uniform `all-25x` bursts (`feeMode = all-25x`, `maxChainDepth = 2`) were overlaid on top.

| Metric | Value |
| --- | ---: |
| Evidence A window | `2026-12-26 23:25:00` – `2026-12-27 00:15:00` (`3,000 s`) |
| Mined accepted non-coinbase txs in window | **`2,778,696`** |
| Standardized in-window `tx/s` | **`926.23`** |
| Own-fleet mined in window (external excluded) | **`2,764,900`** |
| Own-fleet in-window `tx/s` | **`921.63`** |
| External ambient TN14 in window (excluded) | `13,796` (`4.60 tx/s`) |
| Tail (`60 s` after window) non-coinbase | `5,542` (own-fleet `5,217`) |
| Peak 10 s bucket | **`2,930.00 tx/s`** |
| Peak minute (minute 44, `00:09:00`–`00:10:00`) | **`2,557.98 tx/s`** (`153,479` txs) |
| Highest 180 s burst-window mined rate (Burst 5) | **`2,405.58 tx/s`** (`433,005` txs; own-fleet `2,402.48 tx/s`) |
| Dual-node diff (Desk vs Linux) | **`0`** |
| Own-fleet submitted txids unmined after window + tail | **`0`** |

The 50-minute standardized rate is the mix of baseline-only minutes and burst minutes, not a burst-only rate. Across the `30` minutes that do not overlap a burst, mined non-coinbase throughput was `476,750` txs = **`264.86 tx/s`**. Across the `20` minutes that overlap a burst, it was `2,301,946` txs = **`1,918.29 tx/s`**.

**Operational note:** the first burst scheduler, launched for a planned `23:30:22` start, exited with code `1` on all three hosts at `23:30:07` because the shard script path was not passed. No burst transactions were submitted by that failed launch. The scheduler was corrected and relaunched. The five successful bursts started at `23:37:47`, `23:45:17`, `23:52:47`, `00:00:17`, and `00:07:47`. The continuous baseline was not restarted.

---

## 2. Timeline (CET / UTC+1)

- `23:25:00` — Desk baseline orchestrator start (`durationSec = 3000`, WOTS+C counter `next = 16207`). Canary process started.
- `23:25:12` — Mini baseline sender start (`16` workers, `2980 s`).
- `23:25:17` — Desk `STAGE9B_GO`: covenant banks and chained `OpBlake2s` workers ready.
- `23:25:22` — Canary window anchor.
- `23:30:07` — First burst scheduler exited code `1` on all three hosts (missing shard-script argument). No burst submission.
- `23:37:47` – `23:40:47` — Burst 1, all three hosts, code `0`.
- `23:45:17` – `23:48:17` — Burst 2, code `0`.
- `23:52:47` – `23:55:47` — Burst 3, code `0`.
- `00:00:17` – `00:03:17` — Burst 4, code `0`.
- `00:07:47` – `00:10:47` — Burst 5, code `0`.
- `00:11:33` — Burst schedulers finished on all three hosts.
- `00:14:53` — Mini baseline done: `34,232` submitted, `8` rejected.
- `00:15:21` — Canary done: `0` skips.
- `00:15:37` — Desk baseline done. Final mempool `0`, drain `2.01 s`. WOTS+C counter `next = 17984`.

---

## 3. Burst-by-Burst Results

Burst sender counts are submitted transactions from the burst workers only. External in a burst window is mined non-coinbase minus own-fleet in that window. Burst-window mined counts are all accepted non-coinbase transactions whose blue-block timestamp falls inside that `180 s` window, including the continuous baseline and canaries.

| Burst | Window (CET) | Desk submitted | Mini submitted | Linux submitted | Burst submitted | Rejects | Burst-window mined non-CB | Burst-window `tx/s` | Own-fleet in burst window | Own-fleet `tx/s` | External in burst window |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `23:37:47`–`23:40:47` | `288,897` | `51,740` | `61,394` | `402,031` | `0` | `388,921` | `2,160.67` | `388,363` | `2,157.57` | `558` |
| 2 | `23:45:17`–`23:48:17` | `315,092` | `55,843` | `64,218` | `435,153` | `0` | `418,319` | `2,323.99` | `417,768` | `2,320.93` | `551` |
| 3 | `23:52:47`–`23:55:47` | `323,254` | `56,224` | `62,700` | `442,178` | `0` | `425,026` | `2,361.26` | `424,473` | `2,358.18` | `553` |
| 4 | `00:00:17`–`00:03:17` | `327,153` | `57,190` | `64,686` | `449,029` | `0` | `431,851` | `2,399.17` | `431,297` | `2,396.09` | `554` |
| 5 | `00:07:47`–`00:10:47` | `328,445` | `57,295` | `64,510` | `450,250` | `0` | `433,005` | **`2,405.58`** | `432,447` | **`2,402.48`** | `558` |
| **Total** | | **`1,582,841`** | **`278,292`** | **`317,508`** | **`2,178,641`** | **`0`** | | | | | |

Every burst-worker txid was mined inside the `3,000 s` Evidence A window (tail `0` for every burst rail). The host completion-line start skew (first observed shard start minus the scheduled window start) stayed within `14 ms` (Mini Burst 3 `14 ms`; Desk at most `9 ms`; Linux `0 ms`). The worst individual shard start was later: Desk `81 ms` (Burst 4), Mini `15 ms`, Linux `5 ms`.

Burst fees submitted: Desk `21,564.63 tKAS`, Mini `3,791.45 tKAS`, Linux `4,325.73 tKAS`, total **`29,681.80 tKAS`**.

---

## 4. Exact 5-Way `txid` Attribution (Standing Rule 22)

| Sender / Category | Submitted unique txids | Mined in window | Mined in tail (`60 s`) | Unmined | In-window `tx/s` | Share of own-fleet |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 3-year-old desktop gaming PC (baseline rails + bursts) | `2,135,932` | `2,130,804` | `5,128` | `0` | `710.27` | `77.07%` |
| Mini PC (baseline + bursts) | `312,524` | `312,489` | `35` | `0` | `104.16` | `11.30%` |
| Linux host (bursts only) | `317,508` | `317,508` | `0` | `0` | `105.84` | `11.48%` |
| Canary lanes (`48` lanes) | `4,153` | `4,099` | `54` | `0` | `1.37` | `0.15%` |
| **Combined own-fleet total** | **`2,770,117`** | **`2,764,900`** | **`5,217`** | **`0`** | **`921.63`** | **`100.00%`** |
| External ambient TN14 (excluded) | — | `13,796` | `325` | — | `4.60` | *excluded* |

`2,764,900 + 13,796 = 2,778,696`. Each host row satisfies submitted = in-window + tail + unmined.

The Desk submitted count is unique txids. The raw Desk lists contained `2,135,970` entries; `38` were duplicate listings of blake2s lock txids already present in the blake2s rail lists, and those `38` were mined under the blake2s rails.

---

## 5. Per-Rail and PQ Confirmation Counts

Counts below are Evidence A matches of submitted txids. "Mined incl. tail" = in-window + `60 s` tail. Every listed own rail reached `100%` of its submitted txids within window + tail.

| Rail | Submitted | Mined in window | Mined in tail | Mined incl. tail | Confirmed incl. tail |
| --- | ---: | ---: | ---: | ---: | ---: |
| `sphincs_lock_spend` (spends listed) | `4,060` | `4,028` | `32` | `4,060` | `100%` |
| `wotsc_lock_spend` (spends listed) | `1,765` | `1,750` | `15` | `1,765` | `100%` |
| `finite_field` | `6,104` | `6,056` | `48` | `6,104` | `100%` |
| `quhash_utxo_churn` | `40` | `40` | `0` | `40` | `100%` |
| `pq_blake2s_p2sh` (includes lock txids in the rail list) | `110,548` | `109,780` | `768` | `110,548` | `100%` |
| `pq_blake2s_payload32k` | `2,584` | `2,538` | `46` | `2,584` | `100%` |
| `pq_blake2s_prio25x` | `70,752` | `70,312` | `440` | `70,752` | `100%` |
| `pq_payload_64k` | `18,375` | `17,927` | `448` | `18,375` | `100%` |
| `argent` | `107,438` | `106,192` | `1,246` | `107,438` | `100%` |
| `ksd_swap` | `41,688` | `41,083` | `605` | `41,688` | `100%` |
| `tictactoe` | `45,218` | `44,577` | `641` | `45,218` | `100%` |
| `ksd_mint` | `8,865` | `8,730` | `135` | `8,865` | `100%` |
| `agenc` | `6,987` | `6,896` | `91` | `6,987` | `100%` |
| `bulk_32kb` | `37,984` | `37,984` | `0` | `37,984` | `100%` |
| Desk `p2pk` | `2,055` | `1,928` | `127` | `2,055` | `100%` |
| Desk `priority_100x` | `68,931` | `68,931` | `0` | `68,931` | `100%` |
| Desk `priority_25x` | `11,519` | `11,313` | `206` | `11,519` | `100%` |
| Desk `priority_5x` | `1,733` | `1,658` | `75` | `1,733` | `100%` |
| Desk `payload_64k` | `3,800` | `3,710` | `90` | `3,800` | `100%` |
| Desk `churn` | `1,297` | `1,239` | `58` | `1,297` | `100%` |
| Desk `p2sh` | `1,348` | `1,291` | `57` | `1,348` | `100%` |
| Mini `mini_p2pk` | `571` | `552` | `19` | `571` | `100%` |
| Mini `mini_priority_5x` | `760` | `748` | `12` | `760` | `100%` |
| Mini `mini_priority_25x` | `4,267` | `4,266` | `1` | `4,267` | `100%` |
| Mini `mini_priority_100x` | `25,950` | `25,950` | `0` | `25,950` | `100%` |
| Mini `mini_payload_32k` | `2,684` | `2,681` | `3` | `2,684` | `100%` |
| All 15 burst rails (Desk/Mini/Linux × 5) | `2,178,641` | `2,178,641` | `0` | `2,178,641` | `100%` |
| Canary lanes | `4,153` | `4,099` | `54` | `4,153` | `100%` |

Sender-side counters, separate from Evidence A: Stage 3 kit logged `sphincs` locks `4,068` / spends `4,060`, `wotsc` locks `1,777` / spends `1,765`, finite-field locks `6,116` / spends `6,104`. WOTS+C persisted counter advanced from `16207` to `17984` (`+1,777`), matching the logged WOTS+C lock count. Desk regular `priority_100x` rejected `12`; Mini baseline rejected `8`. Those rejects are not submitted txids.

---

## 6. Fees, Confirmation Latency, and Node Stability

### 6.1 Fees

| Component | tKAS submitted |
| --- | ---: |
| Burst workers, Desk | `21,564.625784` |
| Burst workers, Mini | `3,791.450208` |
| Burst workers, Linux | `4,325.728992` |
| **Burst total** | **`29,681.804984`** |
| Canary `1x` (`1,385` probes, `162,400` sompi each) | `2.249240` |
| Canary `5x` (`1,384` probes, `562,400` sompi each) | `7.783616` |
| Canary `25x` (`1,384` probes, `1,362,400` sompi each) | `18.855616` |
| **Canary total** | **`28.888472`** |

Baseline rail fee totals were not written by the baseline sender summaries, so they are not estimated here.

Fee-rate peaks across the Desk baseline telemetry and the burst compact telemetry: Desk priority `6,743.88` and normal `793.40` (burst 1 compact; Desk baseline telemetry alone peaked at priority `6,586.49` and normal `774.98`). Mini burst compact priority peak `6,952.23`, normal `817.22` (Mini baseline telemetry priority peak `6,413.88`). Linux burst compact priority peak `6,873.89`, normal `808.66`.

### 6.2 Canary Confirmation Rates and Latency Percentiles

`0` skips. `100%` confirmed in window + tail on every tier.

| Tier | Probes (confirmed) | Wall `p50` | Wall `p90` | Wall `p95` | Wall `p99` | Wall `max` | DAA `p50` | DAA `p99` | DAA `max` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `canary_1x` | `1,385 / 1,385` (100%) | `120.505 s` | `387.758 s` | `519.912 s` | `769.931 s` | `1,240.147 s` | `1,172` | `7,438.1` | `11,630` |
| `canary_5x` | `1,384 / 1,384` (100%) | `3.736 s` | `72.278 s` | `112.430 s` | `169.851 s` | `196.640 s` | `41` | `1,586.2` | `1,848` |
| `canary_25x` | `1,384 / 1,384` (100%) | `0.621 s` | `8.701 s` | `13.694 s` | `23.800 s` | `65.726 s` | `12` | `215.2` | `554` |

### 6.3 Node Stability

| Check | 3-year-old desktop gaming PC | Mini PC | Linux host |
| --- | --- | --- | --- |
| `kaspad` process continuity | same process from `2026-12-25 18:18:24` through the run | same process from `2026-12-25 15:30:24` | same process started `2026-12-25 19:15` |
| Crashes / restarts | `0` | `0` | `0` |
| Free disk during/after | `187.75 GB` at `00:15:37` (burst minimum `187.89 GB`) | `111.07 GB` at `00:14:53` (burst minimum `111.33 GB`) | burst minimum `72.69 GB` |
| Peak `kaspad` working set | `6,039 MB` | `4,876 MB` | `5,056 MB` (burst compact) |
| Minimum free RAM observed | `5,030 MB` (burst compact; baseline telemetry `5,079 MB`) | `637 MB` (burst 3 compact; baseline summary `655 MB`) | `6,882 MB` (burst compact) |
| Minimum peers | `17` | `5` | — |
| Disk guard | not tripped | not tripped | not tripped |

- Evidence A `reorgCount` (removed chain-block hashes while walking the virtual chain): **`4`** on both nodes.
- Unique red blocks in window: **`0`**.
- Desk mempool peak: **`38,232`**. After the run, mempool drained to **`0`** in **`2.01 s`** (`00:15:37`).
- Block packing over the full window: `28,632` blue blocks by own timestamp = `9.544` blue blocks/s; median non-coinbase per blue block `39`; max `307`; median compute use `57.12%`; `6,313 / 28,632` blue blocks `>= 99%` compute-mass full. Duplicate copies `389,143` of `3,167,839` copies = `12.28%`.

---

## 7. Per-Minute Mined Non-Coinbase Trajectory

| Minute | CET start | Mined non-CB | `tx/s` | Minute | CET start | Mined non-CB | `tx/s` |
| ---: | --- | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | `23:25:00` | `14,515` | `241.92` | 25 | `23:50:00` | `14,371` | `239.52` |
| 1 | `23:26:00` | `19,565` | `326.08` | 26 | `23:51:00` | `14,425` | `240.42` |
| 2 | `23:27:00` | `19,050` | `317.50` | 27 | `23:52:00` | `37,263` | `621.05` |
| 3 | `23:28:00` | `20,143` | `335.72` | 28 | `23:53:00` | `146,086` | `2,434.77` |
| 4 | `23:29:00` | `18,052` | `300.87` | 29 | `23:54:00` | `143,117` | `2,385.28` |
| 5 | `23:30:00` | `19,499` | `324.98` | 30 | `23:55:00` | `140,870` | `2,347.83` |
| 6 | `23:31:00` | `17,676` | `294.60` | 31 | `23:56:00` | `14,053` | `234.22` |
| 7 | `23:32:00` | `18,679` | `311.32` | 32 | `23:57:00` | `14,365` | `239.42` |
| 8 | `23:33:00` | `17,193` | `286.55` | 33 | `23:58:00` | `14,244` | `237.40` |
| 9 | `23:34:00` | `18,617` | `310.28` | 34 | `23:59:00` | `14,323` | `238.72` |
| 10 | `23:35:00` | `18,515` | `308.58` | 35 | `00:00:00` | `106,464` | `1,774.40` |
| 11 | `23:36:00` | `19,419` | `323.65` | 36 | `00:01:00` | `144,184` | `2,403.07` |
| 12 | `23:37:00` | `36,806` | `613.43` | 37 | `00:02:00` | `144,433` | `2,407.22` |
| 13 | `23:38:00` | `126,935` | `2,115.58` | 38 | `00:03:00` | `79,317` | `1,321.95` |
| 14 | `23:39:00` | `133,204` | `2,220.07` | 39 | `00:04:00` | `14,589` | `243.15` |
| 15 | `23:40:00` | `133,415` | `2,223.58` | 40 | `00:05:00` | `13,855` | `230.92` |
| 16 | `23:41:00` | `15,038` | `250.63` | 41 | `00:06:00` | `14,727` | `245.45` |
| 17 | `23:42:00` | `13,594` | `226.57` | 42 | `00:07:00` | `35,892` | `598.20` |
| 18 | `23:43:00` | `13,252` | `220.87` | 43 | `00:08:00` | `150,723` | `2,512.05` |
| 19 | `23:44:00` | `13,400` | `223.33` | 44 | `00:09:00` | **`153,479`** | **`2,557.98`** |
| 20 | `23:45:00` | `97,438` | `1,623.97` | 45 | `00:10:00` | `131,398` | `2,189.97` |
| 21 | `23:46:00` | `136,255` | `2,270.92` | 46 | `00:11:00` | `15,435` | `257.25` |
| 22 | `23:47:00` | `143,468` | `2,391.13` | 47 | `00:12:00` | `13,718` | `228.63` |
| 23 | `23:48:00` | `81,199` | `1,353.32` | 48 | `00:13:00` | `14,509` | `241.82` |
| 24 | `23:49:00` | `14,180` | `236.33` | 49 | `00:14:00` | `13,749` | `229.15` |

Minute buckets are aligned to the Evidence A window start `23:25:00`, not to wall-clock minute boundaries exactly if the window start is fractional; the window start millisecond is `23:25:00.223`.

---

## 8. Scope Note

These are the highest rates observed in this Stage 9B setup: `926.23 tx/s` standardized over the full `50` minutes, `2,405.58 tx/s` over the best `180 s` burst window, `2,557.98 tx/s` in the best minute, and `2,930.00 tx/s` in the best `10 s` bucket. They describe this mixed baseline plus burst configuration. They are not a statement about what the network can do under other sender tooling.

If this report is noise, maintainers can say so and we will stop.

---

## 9. Round 10 Adversarial Cross-Audit (local Grok Build)

- **Audited:** 2026-12-27 00:27:36–00:44:33 CET, local Grok Build CLI on the 3-year-old desktop gaming PC, read-only.
- **Verdict:** **GO-WITH-ERRATUM** (1 High, 3 Medium, 3 Low). Full-window throughput, own-fleet attribution, minute series, rail partition, burst submitted counts, recorded fees, canary table, and dual-node `0`-diff all matched.
- **Applied:** `GB10-1` burst-window external counts corrected to the partition complement (`558`, `551`, `553`, `554`, `558`); the rail scanner had counted each external burst-window tx twice. `GB10-2` start-skew sentence now separates completion-line skew from worst-shard skew (`81 / 15 / 5 ms`). `GB10-5` and `GB10-6` fee-rate peaks and RAM/disk minima now include the burst compact telemetry.
- **Not changed:** `GB10-3` treated the word "covenant" as the retired term. The retired term is absent (`0` occurrences), so "covenant" stays. `GB10-4` said the failed `23:30:07` scheduler launch was absent from the audit bundle; the local scheduler logs do record exit code `1` and a missing shard-script argument, and no burst result files exist for that attempt. `GB10-7` items (address census `436` / `0` overlaps, process continuity, Linux disk guard) were observed in the live pre-flight and process checks and are retained.
