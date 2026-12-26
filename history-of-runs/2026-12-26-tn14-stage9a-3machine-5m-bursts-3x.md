# Kaspa Testnet-14 (TN14) — Track A Stage 9A (Phase 1): 3-Machine Solo Host Ladder, 3x Consecutive 5-Minute Combined Bursts & Mempool-Chained Backlog Probe

- **Date:** 2026-12-26 (all timestamps in local Brussels time, second-accurate)
- **Network:** Kaspa Testnet-14 (`testnet-14` only; mainnet untouched)
- **Node software:** `kaspad v2.3.0-tn14.1` across three independent synced nodes
- **Execution environment:** Run with **Grok Bot** across three isolated hosts: a Windows 11 Pro desktop workstation (16 cores / 24 threads, 32 GB RAM), a Windows 11 Pro mini PC (6 cores / 12 threads, 11.9 GB RAM), and a Linux cloud host (8 vCPU, 16 GB RAM)
- **Workload type:** Protocol-valid regular P2PK and fee-tier competition rails plus dedicated 3-tier sequencer canary probes (`canary_1x`, `canary_5x`, `canary_25x`)
- **Wallet & UTXO isolation verified:** `356` unique worker/canary addresses (`220` Desktop + `40` Mini PC + `48` Linux host + `48` Canary), **`0` shared addresses or UTXOs**

---

## 1. Executive Summary — Three Core Datapoints

This Phase 1 study had two goals before launching longer mixed-rail runs: (1) measure each host's isolated solo throughput baseline and push our combined 3-machine setup on live TN14 with exact 4-way on-chain attribution, and (2) prove **3 consecutive clean 5-minute synchronized 3-machine bursts** with full network recovery (`mempool = 0`) between runs, measuring **fees**, **confirmation times**, and **node stability** directly from mined blocks (Evidence A).

1. **Observed Throughput (Round 7 adversarial cross-audit completed 2026-12-26 — see Section 8; no network limit claimed):**
   - **Isolated 60-second solo host baselines (100% mined on-chain):** Mini PC `630.13 tx/s` (peak 10 s `700.8 tx/s`), Linux host `756.48 tx/s` (peak 10 s `818.5 tx/s`), Desktop workstation `2,192.55 tx/s` (peak 10 s `2,532.8 tx/s`). Sum of isolated solo rates: **`3,579.16 tx/s`**.
   - **3 consecutive clean 5-minute combined bursts (all 3 hosts firing in 1-second lockstep):**
     - **Burst #1:** `590,180` unique mined non-coinbase txs (exact `0`-tx delta between Desktop and Mini PC nodes), **`1,940.33 tx/s`** 5m mean, **`1,989.22 tx/s`** peak 1m, **`2,339.0 tx/s`** peak 10 s, `4.03 s` drain to `mempool = 0`.
     - **Burst #2:** `655,147` unique mined non-coinbase txs inside the recorded window (bounded re-scan on the Linux-host node; the originally published `656,199` Desktop / `656,317` Mini PC scan totals ran past the recorded end sink — see Section 8), **`2,162.04 tx/s`** 5m mean, **`2,176.47 tx/s`** peak 1m, **`2,563.2 tx/s`** peak 10 s, `2.03 s` drain to `mempool = 0`.
     - **Burst #3:** `650,656` unique mined non-coinbase txs (exact `0`-tx delta between Desktop and Mini PC nodes), **`2,144.24 tx/s`** 5m mean, **`2,217.38 tx/s`** peak 1m, **`2,515.7 tx/s`** peak 10 s, `5.04 s` drain to `mempool = 0`.
     - Combined across the 3 consecutive 5-minute bursts: **`1,895,983` unique mined non-coinbase transactions** (`590,180` + `655,147` + `650,656`; originally published as `1,897,035` using the over-long Burst #2 scan) in 15 minutes of active burst load.
   - **Mempool-Chained Backlog Probe (60 s, 40 shards, 16-hop unconfirmed change chaining):** pushed 3-machine submission to **`2,898.1 tx/s`** (`173,887` txs submitted, `0` RPC rejects) and drove Desktop mempool to **`67,988` transactions** (one-sample peak `67,988`, then `41k–56k`, `42,563` at sender stop; **`34.27 s`** drain to `0`), while actual on-chain mined throughput came in at **`1,922.57 tx/s`** (peak 10 s `2,375.4 tx/s`) — *lower* than Burst #2 (`2,162.04 tx/s` at `6,857` mempool). Per our standing tool-first self-audit rule, we do **not** claim this as a TN14 consensus or block-packing limit: 16-hop unconfirmed parent-to-child chains add template-ordering dependencies and P2P propagation drag (with `8,540` Linux-host chained txs still unmined plus `864` mined only in the tail at Evidence A scan end; all `13,824` Linux-host probe txs were accepted later, the last at `2026-12-26 21:00:24`), so this setup is queued for adversarial cross-audit with local Grok Build and wider confirmed-UTXO fanout testing.

2. **Fees & Attacker vs. Defender Economics:**
   - Priority feerate climbed from baseline `100 sompi/gram` to **`4,940.1`** (Burst #1), **`4,135.2`** (Burst #2), and **`4,169.1`** (Burst #3); normal feerate peaked at `585.0`, `489.7`, and `493.8` sompi/gram.
   - Across the 3 consecutive 5-minute bursts, our 3-machine spammer burned **`55,803.56 tKAS`** total (`20,474.09` + `17,840.53` + `17,488.93 tKAS`, averaging `~62 tKAS/s` during active burst).
   - By contrast, a `canary_25x` sequencer transaction paid **`0.040624 tKAS/tx`** (`4,062,400 sompi`) and maintained **sub-second median confirmation (`0.236–0.523 s` p50, `0.994–1.663 s` p95, `100%` confirmed, `0` evicted)** throughout every 5-minute burst — over a **1,400:1 to 1,680:1 economic advantage** for a 1 tx/s critical-infrastructure defender over the attacker.

3. **Confirmation Times & Node Stability:**
   - **Zero `kaspad` crashes** across all 10 runs on all three hosts (Desktop, Mini PC, Linux host).
   - **Baseline-fee (`canary_1x`, `0.001624 tKAS/tx`) sequencer impact:** pre-burst median `0.114–0.160 s` degraded to **`104.54–216.65 s` p50** (max `298.74–302.24 s`, DAA p50 `1,016–1,976`, DAA max `2,731–2,926`) during the 5-minute bursts, with `100%` of mempool-accepted probes eventually confirmed (`0` evicted; however only `82/196`, `109/197` and `123/197` burst `canary_1x` attempts were accepted into the mempool, the rest were skipped by our own canary tool with `no_confirmed_utxo_in_lane`) and instant recovery to `0.119–0.158 s` post-burst.
   - **Moderate-fee (`canary_5x`, `0.008124 tKAS/tx`) sequencer impact:** burst p50 `2.48–7.96 s`, p95 `9.15–37.42 s`, `100%` confirmed, `0` evicted.
   - **High-priority (`canary_25x`, `0.040624 tKAS/tx`) sequencer impact:** burst p50 `0.236–0.523 s`, p95 `0.994–1.663 s`, max `1.36–2.53 s` (DAA p50 `8–10`, DAA max `20–24`), `100%` confirmed, `0` evicted.
   - Reorgs/red blocks across the 3 consecutive 5-minute bursts: Burst #1 `0` reorgs / `0` reds, Burst #2 `0` reorgs / `3` reds, Burst #3 `1` reorg / `0` reds. Full `mempool = 0` drain in `2.03–5.04 s` after every burst.

---

## 2. Complete Chronological Log of All 10 Runs & Tests (2026-12-26)

| # | Run ID | Role / Type | Start → End (Brussels) | Dur | Mined Non-CB (Desk Ev-A) | Burst / Own Rate | Peak 10 s | Max Mempool | Max Prio FR | Drain | Reorgs / Reds |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `cal1-desk-30s` | Calibration (Desktop only, 16 shards, pipe 6) | `2026-12-26 19:26:04` → `2026-12-26 19:26:34` | 30 s | 54,775 | 1,586.06 tx/s | 1,741.9 tx/s | 7,487 | 7,668.8 | 8.1 s | 0 / 0 |
| 2 | `seq-mini-5m-partial` | Partial sequential (Desktop syntax truncation; Mini ran clean 5m solo) | `2026-12-26 20:01:12` → `2026-12-26 20:07:12` | 300 s | n/a (sub: 216,487) | 721.62 tx/s (sub) | n/a | 1,008 | 2,080.0 | n/a | n/a |
| 3 | `seq-box-5m-partial` | Partial sequential (Linux host solo, pre-2x UTXO split, 576 UTXOs) | `2026-12-26 20:07:14` → `2026-12-26 20:12:14` | 300 s | n/a (sub: 116,111) | 387.04 tx/s (sub) | n/a | 587 | 875.6 | n/a | n/a |
| 4 | `combined-burst-1` | **3-Machine Synchronized Burst #1** (308 workers, 32 shards, pipe 8) | `2026-12-26 20:15:42` → `2026-12-26 20:20:43` | 300 s | 590,180 | **1,940.33 tx/s** | 2,339.0 tx/s | 8,649 | 4,940.1 | 4.03 s | 0 / 0 |
| 5 | `solo-mini-60s` | **Solo Baseline: Mini PC** (40 workers, 6 shards, 1,135 UTXOs) | `2026-12-26 20:25:47` → `2026-12-26 20:26:50` | 60 s | 38,088 | **630.13 tx/s** | 700.8 tx/s | 649 | 493.0 | <2 s | 0 / 0 |
| 6 | `solo-box-60s` | **Solo Baseline: Linux Host** (48 workers, 6 shards, 1,152 UTXOs) | `2026-12-26 20:27:06` → `2026-12-26 20:28:06` | 60 s | 45,649 | **756.48 tx/s** | 818.5 tx/s | 1,160 | 2,349.2 | <2 s | 1 / 0 |
| 7 | `solo-desk-60s` | **Solo Baseline: Desktop PC** (220 workers, 20 shards, 7,682 UTXOs) | `2026-12-26 20:28:52` → `2026-12-26 20:29:53` | 60 s | 132,080 | **2,192.55 tx/s** | 2,532.8 tx/s | 5,153 | 3,519.5 | 3.02 s | 1 / 0 |
| 8 | `combined-burst-2` | **3-Machine Synchronized Burst #2** (308 workers, 32 shards, pipe 8) | `2026-12-26 20:32:13` → `2026-12-26 20:37:14` | 300 s | 656,199 | **2,162.04 tx/s** | 2,563.2 tx/s | 6,857 | 4,135.2 | 2.03 s | 0 / 3 |
| 9 | `combined-burst-3` | **3-Machine Synchronized Burst #3** (308 workers, 32 shards, pipe 8) | `2026-12-26 20:45:06` → `2026-12-26 20:50:07` | 300 s | 650,656 | **2,144.24 tx/s** | 2,515.7 tx/s | 6,555 | 4,169.1 | 5.04 s | 1 / 0 |
| 10 | `chain-probe-1-60s` | **Mempool-Chained Probe** (40 shards, pipe 16, 16-hop chain) | `2026-12-26 20:53:23` → `2026-12-26 20:54:23` | 60 s | 165,172 | **1,922.57 tx/s** | 2,375.4 tx/s | **67,988** | 3,446.1 | **34.27 s** | 0 / 0 |

---

## 3. Solo Host Baselines vs. Combined 3-Machine Bursts

| Configuration | Workers | UTXOs | Own Mined Txs | Sustained Mined Rate | Peak 10 s Mined | Max Mempool |
|---|---:|---:|---:|---:|---:|---:|
| Solo Mini PC (60 s) | 40 | 1,135 | 37,808 | 630.13 tx/s | 700.8 tx/s | 649 |
| Solo Linux Host (60 s) | 48 | 1,152 | 45,389 | 756.48 tx/s | 818.5 tx/s | 1,160 |
| Solo Desktop PC (60 s) | 220 | 7,682 | 131,553 | 2,192.55 tx/s | 2,532.8 tx/s | 5,153 |
| **Sum of Isolated Solo Rates** | **308** | **9,969** | — | **3,579.16 tx/s** | — | — |
| Combined Burst #1 (300 s) | 308 | 9,969 | 587,762 | 1,940.33 tx/s | 2,339.0 tx/s | 8,649 |
| Combined Burst #2 (300 s) | 308 | 9,969 | 652,697 | 2,162.04 tx/s | 2,563.2 tx/s | 6,857 |
| Combined Burst #3 (300 s) | 308 | 9,969 | 648,193 | 2,144.24 tx/s | 2,515.7 tx/s | 6,555 |
| Mempool-Chained Probe (60 s) | 308 | chained 16x | 164,483 | 1,922.57 tx/s | 2,375.4 tx/s | **67,988** |

---

## 4. Exact 4-Way On-Chain Attribution (3 Consecutive 5-Minute Bursts)

Every host recorded its own submitted txid set independently, and our deduplicated Evidence A scanner (`seenAcceptedTxids` deduplicating parallel GhostDAG blue blocks) intersected actual mined accepted non-coinbase transactions against all four sources plus external network traffic:

| Burst | Desktop PC Mined (% sub / tx/s) | Mini PC Mined (% sub / tx/s) | Linux Host Mined (% sub / tx/s) | Canaries Mined | External TN14 | Desk Ev-A Total | Mini Ev-A Total |
|---|---|---|---|---:|---:|---:|---:|
| **Burst #1** | 461,266 (100.00% / 1,537.55) | 43,620 (100.00% / 145.40) | 82,876 (100.00% / 276.25) | 717 / 717 | 1,701 | 590,180 | 590,180 |
| **Burst #2** | 483,412 (99.9998% = 483,412/483,413 / 1,611.37) | 61,058 (100.00% / 203.53) | 108,227 (99.9991% = 108,227/108,228 / 360.76) | 746 / 746 | 1,704 in window (scan totals: 2,756 Desktop / 2,874 Mini PC) | 655,147 bounded (scan: 656,199) | 655,147 bounded (scan: 656,317) |
| **Burst #3** | 512,362 (100.00% / 1,707.87) | 57,316 (100.00% / 191.05) | 78,515 (100.00% / 261.72) | 760 / 760 | 1,703 | 650,656 | 650,656 |

*(Erratum: in Burst #2 the recorded end sink is **not** a selected-chain block, so the Evidence A scanner never saw it, never entered its post-end/tail stop logic (`postEndChainBlock = null`, `tailChainBlocks = 0` on both nodes) and kept counting until each node's then-current chain tip. Desktop scanned `3,774` chain blocks, Mini PC `3,942` (+168); the `118`-tx difference sits entirely in `perMinute` buckets 11 (`+106`) and 12 (`+12`), i.e. ambient traffic after the recorded end. A bounded re-scan on the Linux-host node that stops at the first chain block after the end-sink timestamp gives `655,147` on the recorded window (external `1,704`). Burst #1 and Burst #3 end sinks are chain blocks and matched with `0` delta. The burst-window rates are unaffected because they only count blue blocks timestamped inside the sender interval.)*

---

## 5. Sequencer Liveness — 3-Tier Canary Confirmation Latency & Fee Asymmetry

| Burst | Tier | Avg Fee (tKAS) | Pre-Burst p50 | Burst Conf % (Evicted) | Burst p50 | Burst p90 | Burst p95 | Burst Max | Burst DAA p50 / Max | Post-Burst p50 |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Burst #1 | `canary_1x` | 0.001624 | 0.143 s | 100% of 82 accepted (0); 82/196 attempted | **216.651 s** | 283.102 s | 290.659 s | 298.740 s | 1976 / 2731 | 0.119 s |
| Burst #1 | `canary_5x` | 0.008124 | 0.128 s | 100% (0) | **7.962 s** | 27.712 s | 37.415 s | 93.805 s | 78 / 891 | 0.200 s |
| Burst #1 | `canary_25x` | 0.040624 | 0.195 s | 100% (0) | **0.523 s** | 1.288 s | 1.663 s | 2.532 s | 10 / 24 | 0.138 s |
| Burst #2 | `canary_1x` | 0.001624 | 0.160 s | 100% of 109 accepted (0); 109/197 attempted | **128.306 s** | 267.936 s | 283.217 s | 300.664 s | 1233 / 2900 | 0.158 s |
| Burst #2 | `canary_5x` | 0.008124 | 0.141 s | 100% (0) | **2.913 s** | 7.664 s | 10.144 s | 23.179 s | 33 / 217 | 0.085 s |
| Burst #2 | `canary_25x` | 0.040624 | 0.113 s | 100% (0) | **0.236 s** | 0.889 s | 1.026 s | 1.496 s | 8 / 20 | 0.110 s |
| Burst #3 | `canary_1x` | 0.001624 | 0.114 s | 100% of 123 accepted (0); 123/197 attempted | **104.537 s** | 241.157 s | 264.381 s | 302.236 s | 1016 / 2926 | 0.151 s |
| Burst #3 | `canary_5x` | 0.008124 | 0.166 s | 100% (0) | **2.481 s** | 6.899 s | 9.154 s | 16.980 s | 29 / 168 | 0.149 s |
| Burst #3 | `canary_25x` | 0.040624 | 0.142 s | 100% (0) | **0.280 s** | 0.819 s | 0.994 s | 1.360 s | 8 / 24 | 0.127 s |

### Attacker vs. Defender Fee Burn

| Burst | Desktop Attacker (tKAS) | Mini PC Attacker (tKAS) | Linux Host Attacker (tKAS) | Total Attacker 5m Burn (tKAS) | Attacker Burn Rate | `canary_25x` Defender Cost (1 tx/s for 5m) | Defender Advantage |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Burst #1** | 16,249.26 | 1,340.67 | 2,884.16 | **20,474.09** | 68.25 tKAS/s | 12.19 tKAS | **1,680:1** |
| **Burst #2** | 13,327.40 | 1,380.29 | 3,132.84 | **17,840.53** | 59.47 tKAS/s | 12.19 tKAS | **1,464:1** |
| **Burst #3** | 14,584.01 | 1,116.59 | 1,788.33 | **17,488.93** | 58.30 tKAS/s | 12.19 tKAS | **1,435:1** |

---

## 6. Node Stability Telemetry (All 3 Independent `kaspad v2.3.0-tn14.1` Nodes)

| Burst | Desktop Min Free RAM / Max kaspad WS / Min Peers | Mini PC Startup → Telemetry Min Free RAM / Max kaspad WS / Min Peers | Linux Host Startup → Telemetry Min Free RAM / Max kaspad RSS / Min Peers | Crashes |
|---|---|---|---|---:|
| **Burst #1** | 10961 MB / 3993 MB / 4 | 1630 → 1358 MB / 4386 MB / 4 | 11098 → 10447 MB / 3743 MB / 5 | 0 |
| **Burst #2** | 11252 MB / 4441 MB / 4 | 1901 → 1467 MB / 4289 MB / 4 | 11407 → 10294 MB / 3730 MB / 5 | 0 |
| **Burst #3** | 10765 MB / 4732 MB / 4 | 1955 → 1511 MB / 4500 MB / 4 | 11403 → 10208 MB / 3801 MB / 5 | 0 |

---

## 7. Honest Caveats & Methodology Notes

- **Calibration #1 bug catch:** Our initial 30 s calibration exposed a GhostDAG mergeset double-counting bug in our Evidence A script (counting the same accepted tx across parallel blue blocks in one mergeset). We fixed it with a `seenAcceptedTxids` deduplication set before all solo baselines and combined bursts, yielding exact `<= 100.00%` reconciliation.
- **Partial sequential runs (#2 & #3):** Our first synchronized burst attempt had a file-truncation syntax error on the Desktop orchestrator, so Mini PC and the Linux host ran clean 5-minute solo runs sequentially before we fixed and syntax-checked the orchestrator for Bursts #1–#3. Both partial runs are logged in Section 2 for full transparency.
- **Mempool-chained probe behavior:** In `chain-probe-1-60s`, 16-hop unconfirmed change chaining drove Desktop mempool to a one-sample peak of `67,988` txs (then `41k–56k`, `42,563` at sender stop; `34.27 s` drain) and recorded an in-window mined mean of `1,922.57 tx/s` (peak 10 s `2,375.4 tx/s`). This is a result of this specific chained setup, not a network property. Because flat confirmed-UTXO root transactions (`canary_1x`) do not wait on unconfirmed parent chains, `canary_1x` burst p50 was much lower (`1.244 s`) during the chained probe than during flat confirmed-UTXO bursts (`104.5–216.7 s`). On the Linux host, a subset of deep unconfirmed chains drained slowly over P2P after the 60 s probe ended.
- **Testnet scope:** All tests ran strictly on Kaspa Testnet-14 (`testnet-14`) with protocol-valid transactions. Mainnet was never touched.

---

## 8. Round 7 Erratum & Rate Methodology (adversarial cross-audit, 2026-12-26)

Round 7 two-way cross-audit: local Grok Build on the desktop workstation audited the report at commit `a408eae` read-only (`21:03:48` → `21:18:30` Brussels), and Grok Bot independently re-checked every finding, including read-only re-scans of the chain from the Linux-host node (`21:05:08`–`21:11:26` Brussels).

**Corrections applied in this commit:**

1. **Burst #2 window total.** The recorded Burst #2 end sink is not a selected-chain block (`isChainBlock = false`, checked by read-only RPC). The scanner stops only when it meets the end sink on the selected chain, so both Burst #2 scans ran on to the chain tip at scan time. Published scan totals `656,199` (Desktop) and `656,317` (Mini PC) therefore include post-window ambient transactions. A bounded re-scan that stops at the first chain block after the end-sink timestamp gives **`655,147`** (external `1,704`). The `118`-tx Desktop/Mini difference is extra ambient traffic in the later Mini PC scan, not a post-end mergeset effect. Burst-window rate `2,162.04 tx/s` is unchanged. Three-burst combined total corrected from `1,897,035` to **`1,895,983`**.
2. **Baseline-fee canary confirmation.** `100% confirmed / 0 evicted` holds for mempool-accepted `canary_1x` probes only. Of burst attempts, `82/196` (Burst #1), `109/197` (Burst #2) and `123/197` (Burst #3) were accepted; the rest were skipped by our canary tool because the lane had no confirmed UTXO (`no_confirmed_utxo_in_lane`). `canary_5x` and `canary_25x` were accepted and confirmed on `100%` of attempts.
3. **Linux-host chain-probe remainder.** The previously published `5,955` could not be found in any artifact. Evidence A shows Linux host `13,824` submitted, `4,420` mined in window, `864` mined in tail, `8,540` unmined at scan end. A later read-only chain walk found all `13,824` accepted, the last at `2026-12-26 21:00:24`. The Linux-host `box_priority_100x` rail submitted `0` in the probe (its 12 workers now hold only UTXOs ≤ `0.2 tKAS`, which the sender skips).
4. **Section 7 sentence claiming mined throughput settled at `~1,923–2,162 tx/s` removed** as an unproven network-level statement; “Uncapped” removed from the probe labels.
5. **Burst #2 “100.00%”.** Desktop had `1` unmined submitted tx (`483,412/483,413`) and the Linux host `1` (`108,227/108,228`); rounding produced `100.00%`.
6. **DAA labels** in the executive summary now distinguish DAA p50 from DAA max.
7. **Mempool band** of the chain probe restated: one sample at `67,988`, then `41k–56k`.

**Rate methodology (please read before comparing tx/s):**

- Burst “5m mean” = accepted non-coinbase txs whose blue-block timestamp lies inside the sender interval ÷ actual sender duration (`300.76 s`, `300.67 s`, `300.65 s`; chain probe `60.89 s`). Numerators: `583,575`, `650,060`, `644,665`, `117,065`.
- Solo rates = own submitted/mined txs ÷ nominal `60 s` (`37,808`, `45,389`, `131,553`). Desktop solo in-window Evidence A rate is `2,118.55 tx/s` (`128,808 / 60.80 s`).
- Section 4 per-host tx/s = host mined ÷ nominal `300 s`.
- These are three different formulas; compare like with like.

**Scanner notes for future runs:** normalize hashes before comparing; record `endSinkSeen`; stop on the end-sink timestamp when the end sink is not on the selected chain; pass `burstStartMs`/`sendersEndMs` to every node's Evidence A run (Mini PC files show `burstWindowAcceptedNonCb = 0` because those fields were not passed); log `chainedReuses` and per-shard results.
