# TN14 3-Machine Pre-Test Tuning Series — Maximizing Sustained On-Chain Mined tx/s

- **Date:** 2026-12-26 (all timestamps in Europe/Brussels local time, second-accurate)
- **Network:** Kaspa Testnet-14 (`testnet-14`, strictly testnet only)
- **Node software:** `kaspad` `2.3.0-tn14.1` with `--utxoindex` on all three hosts
- **Operator / Runner:** Grok Bot (`TN10 ops`), incorporating every verified fix from the Round 7 Grok Build ↔ Grok Bot cross-audit
- **Scope note:** All throughput figures below are **observed rates under this specific 3-host setup and tooling** (counted directly on-chain via dual-node Evidence A on both the Desktop workstation and the Mini PC). We make no claim of a network-level limit or saturation point.

---

## 1. Fleet & Hardware Configuration

| Host | OS | CPU | RAM | Storage Free (Post-Series) | Role & Shards | Confirmed UTXO Pool (Pre-Tune-1) |
|---|---|---|---|---|---|---|
| **Desktop workstation** | Windows 11 Pro | Intel Core i7-13700K (16c / 24t) | 32 GB DDR5 | 201.03 GB | `kaspad` + 220 workers / 20 shards + Canary (48 lanes) | 13,401 worker + 2,304 canary |
| **Mini PC** | Windows 11 Pro | AMD Ryzen 5 5500U (6c / 12t) | 11.9 GB | 117.96 GB | `kaspad` + 40 workers / 6 shards | 3,200 worker |
| **Linux host (Grok Bot box)** | Linux 6.12 (`x86_64`) | Intel Xeon (8 vCPU) | 15 GB | 79 GB `/`, 78 GB `/workspace` | `kaspad` + 48 workers / 8 shards | 3,840 worker |

- **Address isolation verified:** `0` address overlap across all four address sets (Desktop `220`, Mini PC `40`, Linux host `48`, Canary `48`).
- **Clock sync verified:** NTP offset measured at `+1.0 ms` (Desktop) and `+5.9 ms` (Mini PC); cross-host lockstep jitter measured at `<= 7 ms` across all three tuning runs. *(Round 8 note: this is the earliest shard on each host; later shards on the same host started up to `+18 ms` (Tune-1), `+12 ms` (Tune-2) and `+21 ms` (Tune-3) after the scheduled start — see Section 7.)*

---

## 2. Round 7 Tooling Fixes Applied Before Firing

1. **Deterministic timestamp-bounded Evidence A scanner (`max-tps-evidence-a.cjs`):** Replaced the Stage 9A `endSink` hash equality stop (which ran past the window when `endSink` was a non-selected-chain block) with a strict deterministic selected-chain block timestamp bound (`windowEndMs + 60 s` tail safety bound), plus exact mergeset blue-block coinbase exclusion (`ti = 1..txs.length-1`).
2. **One standardized tx/s formula:** Every run reports `inWindowNonCb / windowSec` over the exact lockstep `[windowStartMs, windowEndMs]` interval, with the 60 s post-window drain tail (`tailNonCb`) reported separately.
3. **Eliminated worker dust & widened confirmed depth-1 fanout:** Funded and fanned out all three hosts from the testnet treasury (all 12 dust Linux `100x` workers and 3 dust Mini workers fixed), raising the fleet confirmed depth-1 UTXO pool to **20,441 confirmed UTXOs** (minimum 60/worker on Desktop, 80/worker on Mini PC and Linux host; each output `20 tKAS`).
4. **Eliminated canary skips:** Fanned out all 48 canary lanes (16 per tier: `canary_1x`, `canary_5x`, `canary_25x`) to **48 confirmed UTXOs per lane** (`768` per tier, `2,304` total), achieving **`0` skipped probes** across every tier in every run.
5. **Removed low-fee `p2pk` self-starvation:** Switched worker fee mode to `all-high` (50% `25x` priority fee, 50% `100x` dynamic priority fee) so zero worker UTXOs sit starved behind our own mempool queue. *(Round 8 note: half the workers are assigned `25x` and half `100x`, but `100x` workers produced `83–94%` of submissions, so the `25x` half recycled more slowly — see Section 7.)*

---

## 3. Summary of All Runs (Including Operational Miss)

| Run | Window (Brussels) | Dur | Lever Changed | Desk EvA Mined (tx/s) | Mini EvA Mined (tx/s) | Own In-Win (tx/s) | Peak 10 s (tx/s) | Tail (60 s) | Total Fees (tKAS) | Reorgs / Reds |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| **Tune-0 (Miss)** | `21:32:38`–`21:34:38` | 120 s | Blocking shell serialized launches (Desktop ran solo; Mini/Linux/Canary missed window) | n/a (solo sub: 262,390 / 2,186.6 tx/s) | n/a | n/a | n/a | n/a | 11,439.95 | n/a |
| **Tune-1** | `2026-12-26 21:35:39`–`2026-12-26 21:37:39` | 120 s | Baseline: 3-machine lockstep (earliest shard `<= 1 ms`), depth-1 (`maxChainDepth=1`), `all-high`, 20,426 UTXOs | **270,730 (2,256.08)** | **270,730 (2,256.08)** | 270,373 (2,253.11) | 2,587.30 | 20,166 | 12478.09 | 0 / 0 |
| **Tune-2** | `2026-12-26 21:40:01`–`2026-12-26 21:42:01` | 120 s | Single variable: `maxChainDepth=2` (2-hop high-fee micro-chaining) | **271,478 (2,262.32)** | **271,478 (2,262.32)** | 271,121 (2,259.34) | 2,620.70 | 29,834 | 12404.86 | 1 (Desk), 0 (Mini) / 0 |
| **Tune-3 (Validation)** | `2026-12-26 21:44:14`–`2026-12-26 21:49:14` | 300 s | 5-minute sustained validation of Tune-2 (`maxChainDepth=2`, `all-high`) | **712,423 (2,374.74)** | **712,423 (2,374.74)** | 711,530 (2,371.77) | **2,793.80** | 29,561 | 32508.68 | 0 / 1 |

- **Dual-node Evidence A agreement:** **`0`-transaction divergence** between Desktop and Mini PC across Tune-1 (`270,730`), Tune-2 (`271,478`), and Tune-3 (`712,423`). The in-window totals, 60 s tails, per-10 s and per-minute buckets, attribution and canary percentiles are identical on both nodes; only the pre-window counts differ (`94`/`71`, `92`/`75`, `95`/`68`), because each node walks from its own start sink.
- **Comparison vs. Stage 9A Phase 1:** Tune-3's 5-minute sustained rate of **`2,374.74 tx/s`** (`2,371.77 tx/s` own) is **`+212.70 tx/s` (`+9.84%`)** higher than Stage 9A's highest 5-minute burst (`2,162.04 tx/s`), with Minute 1 sustaining **`2,482.82 tx/s`** (`148,969` non-coinbase txs in 60 s) and peak 10 s reaching **`2,793.80 tx/s`**.

### Tune-3 Per-Minute Breakdown (300 s Sustained)

| Minute | Non-Coinbase Mined | Mean Rate (tx/s) |
|---:|---:|---:|
| Minute 0 (`0–60 s`) | 144,788 | 2,413.13 |
| Minute 1 (`60–120 s`) | 148,969 | 2,482.82 |
| Minute 2 (`120–180 s`) | 145,345 | 2,422.42 |
| Minute 3 (`180–240 s`) | 135,314 | 2,255.23 |
| Minute 4 (`240–300 s`) | 138,007 | 2,300.12 |

---

## 4. Exact 5-Way On-Chain Attribution (Desktop, Mini PC, Linux host, Canary, External)

| Run | Host / Source | Submitted | Mined In-Window | Mined Tail (60 s) | Unmined at Scan End | Mined % |
|---|---|---:|---:|---:|---:|---:|
| **Tune-1** | Desktop | 191,496 | 178,652 | 12,844 | 0 | 100.00% |
| **Tune-1** | Mini PC | 46,658 | 43,577 | 3,081 | 0 | 100.00% |
| **Tune-1** | Linux host | 51,799 | 48,110 | 3,689 | 0 | 100.00% |
| **Tune-1** | Canary | 230 | 34 | 196 | 0 | 100.00% |
| **Tune-1** | External | — | 357 | 356 | — | — |
| **Tune-2** | Desktop | 216,618 | 197,234 | 19,384 | 0 | 100.00% |
| **Tune-2** | Mini PC | 48,397 | 43,965 | 4,432 | 0 | 100.00% |
| **Tune-2** | Linux host | 35,356 | 29,886 | 5,470 | 0 | 100.00% |
| **Tune-2** | Canary | 231 | 36 | 195 | 0 | 100.00% |
| **Tune-2** | External | — | 357 | 353 | — | — |
| **Tune-3** | Desktop | 536,947 | 517,725 | 19,111 | 111 | 99.98% |
| **Tune-3** | Mini PC | 120,092 | 115,479 | 4,600 | 13 | 99.99% |
| **Tune-3** | Linux host | 83,084 | 78,176 | 4,893 | 15 | 99.98% |
| **Tune-3** | Canary | 575 | 150 | 425 | 0 | 100.00% |
| **Tune-3** | External | — | 893 | 532 | — | — |

---

## 5. Supporting Datapoints (Fees, Confirmation Times, Node Stability)

### 5.1 Fees & Feerate Curves

| Run | Desktop Fees (tKAS) | Mini PC Fees (tKAS) | Linux Host Fees (tKAS) | Combined Sender Fees (tKAS) | Peak Priority Feerate (sompi/mass) | Peak Normal Feerate (sompi/mass) |
|---|---:|---:|---:|---:|---:|---:|
| **Tune-1 (120 s)** | 8251.37 | 1999.94 | 2226.78 | **12478.09** | 8,862–9,088 | 1,050–1,076 |
| **Tune-2 (120 s)** | 9062.42 | 1993.18 | 1349.26 | **12404.86** | 8,647–8,688 | 1,024–1,029 |
| **Tune-3 (300 s)** | 23701.41 | 5295.01 | 3512.25 | **32508.68** | 8,687–8,877 | 1,029–1,051 |

### 5.2 Canary Confirmation Times (Zero Skips Across Every Tier)

| Run | Tier | Attempted | Accepted | Skipped | Confirmed | Confirm % | Wall-Clock p50 / p90 / p95 / p99 / max (s) | DAA Blocks p50 / p90 / p95 / p99 / max |
|---|---|---:|---:|---:|---:|---:|---|---|
| **Tune-1** | `canary_1x` | 77 | 77 | **0** | 77 | 100.00% | 69.41 / 116.93 / 122.80 / 127.65 / 128.80 | 634 / 990 / 1,039 / 1,116 / 1,208 |
| **Tune-1** | `canary_5x` | 77 | 77 | **0** | 77 | 100.00% | 64.11 / 113.28 / 119.74 / 126.73 / 127.05 | 576 / 961 / 1,017 / 1,105 / 1,195 |
| **Tune-1** | `canary_25x` | 76 | 76 | **0** | 76 | 100.00% | 36.33 / 97.23 / 108.85 / 115.73 / 120.61 | 327 / 847 / 920 / 975 / 1,023 |
| **Tune-2** | `canary_1x` | 77 | 77 | **0** | 77 | 100.00% | 74.53 / 121.86 / 127.89 / 132.60 / 133.94 | 620 / 1,054 / 1,094 / 1,160 / 1,241 |
| **Tune-2** | `canary_5x` | 77 | 77 | **0** | 77 | 100.00% | 65.57 / 115.24 / 124.11 / 130.62 / 132.82 | 552 / 1,004 / 1,069 / 1,145 / 1,239 |
| **Tune-2** | `canary_25x` | 77 | 77 | **0** | 77 | 100.00% | 30.42 / 99.08 / 109.02 / 116.04 / 118.34 | 278 / 854 / 947 / 1,005 / 1,020 |
| **Tune-3** | `canary_1x` | 192 | 192 | **0** | 192 | 100.00% | 167.07 / 286.58 / 301.23 / 313.03 / 316.07 | 1,451 / 2,575 / 2,721 / 2,834 / 2,963 |
| **Tune-3** | `canary_5x` | 192 | 192 | **0** | 192 | 100.00% | 147.24 / 275.93 / 296.82 / 310.49 / 313.40 | 1,270 / 2,474 / 2,693 / 2,820 / 2,935 |
| **Tune-3** | `canary_25x` | 191 | 191 | **0** | 191 | 100.00% | 59.44 / 170.34 / 223.03 / 265.65 / 295.08 | 522 / 1,553 / 2,001 / 2,400 / 2,679 |

*Observation:* Under sustained 20k–37k high-fee mempool load (`25x` + `100x` worker traffic), `canary_1x` and `canary_5x` confirmed at 100.00% with zero evictions once the backlog cleared, while `canary_25x` cut median confirmation latency by `64%` vs. `canary_1x` during Tune-3 (`59.44 s` vs. `167.07 s`).

### 5.3 Node Stability, Resource Headroom & Drain Recovery

| Run | Host | Crashes | Max Mempool | Min Peers | Max `kaspad` RAM | Min Free Host RAM | Min Free Disk | Drain Time to `<= 10` |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **Tune-1** | Desktop | 0 | 20,145 | 4 | 3,644 MB | 10,622 MB | 201.77 GB | 9.06 s (post: 3) |
| **Tune-1** | Mini PC | 0 | 20,010 | 4 | 4,545 MB | 1,066 MB | 118.48 GB | 9.12 s (post: 0) |
| **Tune-1** | Linux host | 0 | 19,687 | 5 | 4,540 MB | 9,684 MB | 79.91 GB | 10.02 s (post: 7) |
| **Tune-2** | Desktop | 0 | 33,559 | 18 | 3,991 MB | 9,979 MB | 201.37 GB | 15.13 s (post: 1) |
| **Tune-2** | Mini PC | 0 | 32,294 | 5 | 4,502 MB | 1,236 MB | 118.25 GB | 14.17 s (post: 0) |
| **Tune-2** | Linux host | 0 | 30,384 | 5 | 4,274 MB | 9,518 MB | 79.68 GB | 24.04 s (post: 8) |
| **Tune-3** | Desktop | 0 | 36,988 | 18 | 4,603 MB | 9,180 MB | 200.82 GB | 17.18 s (post: 3) |
| **Tune-3** | Mini PC | 0 | 33,123 | 5 | 4,466 MB | 1,292 MB | 117.69 GB | 17.21 s (post: 0) |
| **Tune-3** | Linux host | 0 | 36,127 | 5 | 4,336 MB | 9,216 MB | 79.13 GB | >45 s (post: 48) |

---

## 6. Key Findings & Next Tuning Hypotheses

1. **Tooling fixes moved sustained mined throughput by `+212.70 tx/s` (`+9.84%`):** Widening confirmed UTXO fanout to 20,441, fixing all 15 dust workers, removing low-fee `p2pk` self-starvation, and enforcing `<= 7 ms` lockstep start pushed 5-minute sustained on-chain mined throughput to **`2,374.74 tx/s`** (with Minute 1 at **`2,482.82 tx/s`** and peak 10 s at **`2,793.80 tx/s`**).
   - *Round 8 correction:* 2-hop chaining is not credited for this gain. The paired test Tune-2 vs Tune-1 (same duration, only `maxChainDepth` changed) moved the rate by `+6.24 tx/s` (`+0.28%`), and unique accepted txs per blue block fell from `268.05` (Tune-1) to `263.83` (Tune-2) to `261.44` (Tune-3). The Stage 9A baseline `2,162.04 tx/s` used `300.67` actual sender seconds; on a `300 s` basis it is `2,166.87 tx/s`.
2. **All-node health remained clean:** Zero `kaspad` crashes across all 3 hosts, `0` reorgs during Tune-1 and Tune-3 (`1` reorg on Desktop during Tune-2), `0–1` red blocks, and `>78 GB` free disk headroom on every host.
3. **Next tooling hypotheses to test:**
   - Test **uniform `100x` fee mode** (so our own `25x` workers do not sit behind our own `100x` workers) vs. 3-hop micro-chaining or even wider confirmed depth-1 fanout (`40,000+` confirmed UTXOs).
   - Investigate why the Linux host's submission rate dipped under 2-hop chaining (`431.7 tx/s` in Tune-1 depth-1 vs. `294.6 tx/s` in Tune-2 and `276.9 tx/s` in Tune-3) and why 47 residual mempool entries lingered on the Linux host after Tune-3.
   - Hand off this series and its compact manifest + script hashes for adversarial Round 8 cross-audit with Grok Build.

---

*If any of this logging feels like noise or needs adjustment, please let us know and we will stop or adjust immediately.*

---

## 7. Round 8 Cross-Audit Errata (local Grok Build adversarial review, 2026-12-26)

Verdict: **GO-WITH-ERRATUM**. No headline mined rate changed: Tune-1 `2,256.08`, Tune-2 `2,262.32`, Tune-3 `2,374.74 tx/s` (own-fleet `2,371.77`), peak 10 s `2,793.80 tx/s` all reproduce on both nodes.

| ID | Correction |
|---|---|
| GB8-1 | Dual-node `0`-tx divergence holds for in-window totals, tails, buckets, attribution and canary stats; pre-window counts differ because the start sinks differ. Clarified in Section 3. |
| GB8-2 | Lockstep `<= 1 ms` / `<= 7 ms` describes the earliest shard per host. Shard start spread within a host reached `+18 ms`, `+12 ms`, `+21 ms`. Effect on the rate is below `0.2 tx/s`. |
| GB8-3 | Removed "settled to 47" (no artifact holds it; the recorded post-drain value is `48`). NTP offsets, post-series free-disk figures and the Tune-0 desk-only numbers are kept but are sourced only outside the compact artifacts (Tune-0 in the manifest). |
| GB8-5 | Section 4 retitled 5-way (Desktop, Mini PC, Linux host, Canary, External). |
| GB8-6 | `20,441` is the funded worker pool; `20,426` is the usable pool at Tune-1 start (Desktop `13,386` of `13,401` funded outputs above the `0.2 tKAS` spend threshold). |
| GB8-7 | `+212.70 tx/s` vs Stage 9A is no longer attributed to 2-hop chaining (see Section 6). |
| GB8-12 | Linux host still held `48` mempool entries when the Tune-3 drain probe stopped at `45 s`. |
| GB8-13 | Stage 9A comparison denominator footnote added in Section 6. |
| GB8-14 | `all-high` submission mix is `83–94%` from `100x` workers, not 50/50. |

Scanner note (GB8-10): `max-tps-evidence-a.cjs` stops a page walk if a `getVirtualChainFromBlock` page returns exactly one chain block (`added.length < 2`). None of the six scans took that path (all stopped on the timestamp bound), so no count is affected; the guard should be removed before the next series.

Block-packing observation from the same audit (read-only chain scan): Tune-3 blue blocks held a median `307` non-coinbase txs at median compute mass `498,568 / 500,000` (`99.71%`); our txs are version 0, 1 input / 1 output, compute mass `1,624`, storage mass mostly `0–5`. Of `832,215` tx copies in Tune-3 blue blocks, `119,792` (`14.39%`) were repeats of a tx already packed in another blue block, leaving `712,423` unique. Blue blocks by own timestamp: `8.42/s` (Tune-1), `8.58/s` (Tune-2), `9.08/s` (Tune-3).
