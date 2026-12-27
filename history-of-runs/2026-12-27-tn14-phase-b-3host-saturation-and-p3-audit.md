# 2026-12-27 — TN14 Phase B Milestone 2: 3-Host Live Saturation Defender Stress Test & Real TestConsensus Prototype P3 Cross-Audit

> **Experimental. We are just trying this.**
>
> We test, we write down what we think we saw, and that is the whole product. A number here is not the truth. A chart is not the truth. Any other sentence that sounds sure of itself is not the truth either. Do not count any of it as a claim.

**Experimental. Not advice.** This report documents Kaspa testnet and isolated local consensus benchmarks (`TN14` and isolated local `TestConsensus`). `tKAS` has no value. Nothing here is a mainnet result, a fee to copy, or a product. Never share a seed. Do not use wallet integrations from this GitHub.

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.

**Certainty labels:** **A** = measured on-chain via dual-node `getVirtualChainFromBlock` Evidence A; **B** = measured inside isolated local `rusty-kaspa v2.3.0-tn14.1` `TestConsensus`; **C** = engineering interpretation, open caveats, and next-step design.

---

## Run Metadata

- **Date / Time (Europe/Brussels, UTC+1):** `2026-12-27 09:23–09:46 CET`
- **Campaign Phase:** Phase B — *Follow-up Study: Solutions at Scale* (Milestone 2: Coordinated 3-Host Saturation + Real `TestConsensus` Prototype P3 Cross-Audit)
- **Network Scope:** Live Kaspa Testnet 14 (`testnet-14`, Track 1) + Isolated Local `TestConsensus` (`DEVNET_PARAMS`, `skip_proof_of_work`, Track 2). **Zero mainnet activity.**
- **Node Binary / Commit:** `kaspad v2.3.0-tn14.1` (Track 2 base commit `423664c5d554ff7fbeaa85845d6d74962ac4f43c`)
- **Hosts, OS & Tooling:**
  - **3-year-old desktop gaming PC** (`Windows 11 Pro`, i7-13700K 16c/24t, 32 GB DDR5) — `384` P2SH workers (`16` shards), independent Evidence A node #2, and **local Grok Build CLI** for independent Track 2 adversarial cross-audit.
  - **Mini PC** (`Windows 11 Pro`, Ryzen 5 5500U 6c/12t, 11.9 GB RAM) — `96` P2SH workers (`6` shards).
  - **Linux host** (`Linux x86_64`, 8 cores) — `120` P2SH workers (`8` shards), `10` isolated defender lanes, independent Evidence A node #1, and isolated local `TestConsensus` build/run via **Grok Bot**.
- **Isolation & Safety (Standing Rules 8, 13, 14, 15, 22, 24, 25):**
  - Strictly `0` address and txid overlap across all `600` P2SH congestion workers (`384` desktop gaming PC + `96` Mini PC + `120` Linux) and `10` fresh defender lanes (checked against `851` prior addresses).
  - Exact **dual-node Evidence A** (`getVirtualChainFromBlock` run independently on both the Linux host and the 3-year-old desktop gaming PC): **`0`-field diff** across all counts, rates, percentiles, and fees.
  - All `804` external/ambient TN14 non-coinbase transactions (`369` in-window + `435` in-tail) explicitly excluded from own-fleet numbers.
  - Disk headroom remained well above the `15 GB` floor on all 3 hosts throughout (`179.25 GB` desktop gaming PC, `106.34 GB` Mini PC, `47.39 GB` Linux host).

---

## Executive Summary

1. **Track 1 — Live TN14 3-Host Saturation + Application-Layer Defender Stress Test (Certainty A):**
   - Synchronized all 3 hosts (`0–8 ms` start skew) for a **`90 s` active saturation window** (`09:23:55–09:25:25 CET`) + `45 s` Evidence A drain tail.
   - **Combined own-fleet mined (dual-node Evidence A, `0`-field diff):** **`260,386` own-fleet transactions in-window (`2,893.18 tx/s` sustained, `3,791.00 tx/s` peak 10 s)** + `14,501` in tail = **`274,887 / 274,887` (`100.00%` of all submitted logical transactions mined, `0` rejections, `0` crashes, `0` red blocks)**.
   - The congestion wave genuinely saturated the ready frontier: `priorityBucket` climbed from `325.0` to **`1,636.8` sompi/gram**, desktop/Mini mempools peaked at `13,723–13,755` and drained cleanly to `0` in `31.37–32.25 s`.
   - **Defender Breakthrough under Real Saturation:**
     - **Strategy A (Static `1x` TN14 min fee `100` s/g, 1 lane, no RBF):** **`0 / 90` (`0.00%`) confirmed during the 90 s wave** — all `90/90` queued behind the `521.74` s/g congestion wave and only cleared post-wave (**`p50 = 66,185 ms`**, `p90 = 89,804 ms`, `max = 95,235 ms`, `0` evicted, `0.146160 tKAS` total).
     - **Strategy B (Adaptive `1.5x priorityBucket`, 1 lane, no RBF):** `88/90` confirmed in-window (`90/90 = 100%` total), fast median (**`p50 = 1,609 ms`**), **but severe single-lane head-of-line tail latency** (`p90 = 16,120 ms`, `p95 = 18,591 ms`, `p99/max = 21,217 ms`) costing `3.223965 tKAS` (`0.035822 tKAS/tx`).
     - **Strategy C (`8` pre-split isolated UTXO lanes + conservative `1.0x normalBucket` start + deterministic RBF + confirmed-UTXO reconciliation):** `87/90` confirmed in-window (`90/90 = 100%` total, **`0` evictions, `0` cursor-desync errors, `0` skipped lanes**). **`89 / 90` logical txs triggered RBF (`106` replacements; `88` RBF replacements won on-chain, `2` originals won)**, cutting tail latency **`4.2x–4.8x`** vs Strategy B (**`p90 = 3,530 ms`**, **`p95 = 3,909 ms`**, **`p99/max = 5,039 ms`**) at slightly lower total fee (**`3.214297 tKAS`**, `0.035714 tKAS/tx`).

2. **Track 2 — Isolated Local `TestConsensus` Implementation & Independent Grok Build Cross-Audit of Prototype P3 (Certainty B/C):**
   - Implemented **Prototype P3 (Per-Miner Salted Tail Partition + stock `ALPHA = 3`)** in real Rust (`mining/src/mempool/model/frontier.rs`, `transactions_pool.rs`, `mempool/mod.rs`, `manager.rs`, `+196` additive lines) and benchmarked `10` trials × `K = 10` parallel templates through real `TestConsensus` + `BlockTemplateBuilder`.
   - Under coordinated salts (`0..9`), P3 (`P = 10, p = 0.05`) raised 10-template unique coverage from `195.10/250` (`78.04%`) to **`230.50/250` (`92.20%`, `+18.1%` relative)** in Mixed Backlog (S1) while keeping **`50/50` (`100%`) high-priority inclusion**, and from `178.70/250` (`71.48%`) to **`218.20/250` (`87.28%`, `+22.1%` relative)** in Homogeneous Flat-Fee Backlog (S2), cutting duplicate-copy waste from `40.43%` to **`27.27%`** (`-13.16 pp`).
   - **Independent Adversarial Cross-Audit (Local Grok Build CLI on the 3-year-old desktop gaming PC):** Verdict **`PASS_WITH_CAVEATS`** — verified consensus validity and the coordinated-salt research numbers, and surfaced **`9 MAJOR`, `2 MINOR`, and `2 UNCERTAIN`** findings explaining why P3 is strictly a research prototype and **not yet a production candidate** (most critically: coordinated vs uncoordinated/gameable salts, `O(n)` `nth(n/4)` on `mempool.read()`, unbounded `deferred_tail` + lane-freeze cache interaction, compute vs normalized transient mass reporting, `COLLISION_FACTOR` `1x–4x` fallback in Scenario 4, and `FeeEstimator` economic coupling).

---

## Track 1 — Live TN14 3-Host Saturation & Defender Stress Test (Certainty A)

### 1.1 Dual-Node Evidence A Cross-Verification

Both the **Linux host** (`ws://127.0.0.1:17210`) and the **3-year-old desktop gaming PC** (`ws://127.0.0.1:17210`) independently walked `getVirtualChainFromBlock` from `startSink = 8d13b7af...` across the `90 s` active window (`2026-12-27 09:23:55.812–09:25:25.812 CET`) and `45 s` post-wave drain tail (`09:25:25.812–09:26:10.812 CET`):

| Dual-Node Evidence A Check | Linux TN14 Node | Desktop Gaming PC TN14 Node | Diff |
| --- | ---: | ---: | ---: |
| Accepting chain blocks in 90 s window | `204` | `204` | **`0`** |
| Mergeset blue blocks (window + tail) | `752` | `752` | **`0`** |
| Mergeset red blocks in window | `0` | `0` | **`0`** |
| Virtual-chain removed blocks (reorgs) | `1` | `1` | **`0`** |
| Own-fleet mined in-window (`tx/s`) | `260,386` (`2,893.18`) | `260,386` (`2,893.18`) | **`0`** |
| Own-fleet peak 10 s mined rate (`tx/s`) | `3,791.00` | `3,791.00` | **`0`** |
| Own-fleet mined in-tail (`45 s`) | `14,501` | `14,501` | **`0`** |
| Own-fleet total mined | `274,887` | `274,887` | **`0`** |
| External ambient TN14 excluded (window / tail) | `369` / `435` (`804` total) | `369` / `435` (`804` total) | **`0`** |
| Address / txid overlaps across all 6 sender groups | `0` | `0` | **`0`** |

### 1.2 Per-Host Attribution (Standing Rule 22)

Congestion senders used standard `0`-sig-op P2SH self-transfers (`575` compute mass, `300,000` sompi fee = `521.74` sompi/gram, `maxChainDepth = 1`, `pipeline = 16`).

| Sender / Category | Workers / Lanes | Submitted | RPC Rejected | Mined In-Window | In-Window `tx/s` | Mined In-Tail | Total Mined | Unmined |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3-year-old desktop gaming PC | `384` P2SH (`16` shards) | `180,625` | `0` | `171,407` | `1,904.52` | `9,218` | `180,625` | `0` |
| Linux host (congestion) | `120` P2SH (`8` shards) | `51,349` | `0` | `48,467` | `538.52` | `2,882` | `51,349` | `0` |
| Mini PC | `96` P2SH (`6` shards) | `42,643` | `0` | `40,337` | `448.19` | `2,306` | `42,643` | `0` |
| Defender Strategy A | `1` P2PK lane | `90` | `0` | `0` | `0.00` | `90` | `90` | `0` |
| Defender Strategy B | `1` P2PK lane | `90` | `0` | `88` | `0.98` | `2` | `90` | `0` |
| Defender Strategy C | `8` P2PK lanes (RBF) | `90` logical (`196` raw) | `0` | `87` | `0.97` | `3` | `90` | `0` |
| **Combined Own-Fleet** | **`610` isolated addresses** | **`274,887` logical** | **`0`** | **`260,386`** | **`2,893.18`** | **`14,501`** | **`274,887`** | **`0`** |
| External ambient TN14 | *(excluded)* | — | — | `369` | `4.10` | `435` | `804` | — |

- **Total congestion wave fee spend:** `823.851000 tKAS` (`274,617 × 0.003 tKAS`).
- **Observed live fee-estimate range (Linux node, 60 samples at 2 s cadence):** `priorityBucket` **`325.0 -> 1,636.8` sompi/gram**; `normalBucket` `175.3 -> 197.0` sompi/gram.

### 1.3 Application-Layer Defender Comparison Under Live 3-Host Saturation

| Metric | Strategy A (Static `1x` Min `100` s/g, 1 Lane, No RBF) | Strategy B (Adaptive `1.5x priorityBucket`, 1 Lane, No RBF) | Strategy C (`8` Pre-Split Lanes + `1.0x normal` Start + Confirmed-UTXO RBF) |
| --- | ---: | ---: | ---: |
| Logical txs attempted / RPC accepted | `90 / 90` | `90 / 90` | `90 / 90` (`0` skipped busy) |
| Confirmed in 90 s active wave | **`0 / 90` (`0.00%`)** | **`88 / 90` (`97.78%`)** | **`87 / 90` (`96.67%`)** |
| Confirmed total (window + tail) | `90 / 90` (`100.00%`) | `90 / 90` (`100.00%`) | `90 / 90` (`100.00%`) |
| Evicted / dropped | `0` (`0.00%`) | `0` (`0.00%`) | `0` (`0.00%`) |
| RBF triggered / total replacements | N/A | N/A | **`89 / 90` logicals (`106` replacements)** |
| RBF replacements mined vs originals mined | N/A | N/A | **`88` RBF won / `2` originals won** |
| Wall-clock `p50` (ms) | `66,185` | **`1,609`** | `2,812` |
| Wall-clock `p90` (ms) | `89,804` | `16,120` | **`3,530` (`4.57x` faster than B)** |
| Wall-clock `p95` (ms) | `92,328` | `18,591` | **`3,909` (`4.76x` faster than B)** |
| Wall-clock `p99 / max` (ms) | `95,235 / 95,235` | `21,217 / 21,217` | **`5,039 / 5,039` (`4.21x` faster than B)** |
| DAA-block latency `p50 / p90 / p95 / p99 / max` | `265 / 342 / 359 / 451 / 451` | `10 / 59 / 66 / 160 / 160` | **`14 / 20 / 24 / 106 / 106`** |
| Total fee (`tKAS`) | `0.146160` | `3.223965` | **`3.214297`** |
| Avg fee per confirmed tx (`tKAS`) | `0.001624` | `0.035822` | **`0.035714`** |
| Cost share vs `823.851 tKAS` congestion wave | `0.0177%` | `0.3913%` | **`0.3902%`** |

**Key Engineering Takeaway (Certainty A):**
- Under genuine 3-host saturation (`>2,893 tx/s` sustained at `521.74` s/g), **static `1x` minimum-fee transactions (`100` s/g) experienced `0%` in-window confirmation** and waited `66.2–95.2 s` for post-wave drain, though `0%` were evicted.
- **Upfront adaptive bidding on a single UTXO lane (Strategy B)** delivered fast median latency (`1.61 s`) but suffered severe head-of-line blocking whenever `priorityBucket` spiked faster than a single lane's in-flight bid, pushing `p90` to `16.12 s` and `max` to `21.22 s`.
- **Pre-split multi-lane + confirmed-UTXO RBF (Strategy C)** completely eliminated head-of-line blocking and RBF cursor-desync races (`0` rejections across `106` live RBF replacements, `88` RBF winners + `2` original-tx race winners reconciled cleanly), cutting `p90/p95/p99/max` tail latency by **`4.2x–4.8x`** relative to Strategy B at slightly lower total fee cost.

### 1.4 Node Stability Across All 3 Hosts

| Host | Peak `kaspad` RSS | Avg / Max CPU | Min Free RAM | Min Free Disk | Peak Mempool | Post-Wave Drain | Peers | Crashes |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 3-year-old desktop gaming PC | `5,698 MB` | `55.3% / 63.4%` | `6,943 MB` | `179.25 GB` | `13,755` | `0` in `32.25 s` | `17` | **`0`** |
| Mini PC | `4,634 MB` | `69.3% / 84.7%` | `1,077 MB` | `106.34 GB` | `13,723` | `0` in `31.37 s` | `5` | **`0`** |
| Linux host | `6,763 MB` | `16.4% / 34.1%` | `7,078 MB` | `47.39 GB` | `46,180` | `32,297` *(pre-existing idle backlog; wave delta drained)* | `6` | **`0`** |

*(Note: The Linux host began the run with an existing `~32k` low-fee local mempool from earlier Phase B runs; its `+13,883` wave delta drained back to `32,297` in line with Desktop and Mini's `~13.7k -> 0` full drain.)*

---

## Track 2 — Isolated Local `TestConsensus` Benchmark & Independent Grok Build Cross-Audit of Prototype P3 (Certainty B/C)

### 2.1 Prototype P3 Real-Rust Implementation

Implemented as an additive, isolated patch (`4` files, `+196` insertions, `0` deletions) on top of `rusty-kaspa v2.3.0-tn14.1` (`423664c5`):
- `mining/src/mempool/model/frontier.rs`: Added `SaltedTailConfig`, `Frontier::sample_inplace_p3_salted`, and `Frontier::build_selector_p3_salted`. Uses stock `ALPHA = 3` `SearchTree` weights (`FeerateTransactionKey` and `FeeEstimator` untouched in code); computes `p25_feerate` via `ascending_iter().nth(n / 4)`, sets `tail_cutoff = 2.0 * p25_feerate`, accepts transactions above `tail_cutoff` unconditionally, and for tail transactions accepts home-partition (`tx_id_u64 % P == miner_salt % P`) with probability `1.0` and non-home with probability `non_home_accept_prob` (deferring rejected tail items for fallback backfill).
- `mining/src/mempool/model/transactions_pool.rs`, `mining/src/mempool/mod.rs`, `mining/src/manager.rs`: Wired uncached A/B `TestConsensus` entry points `build_block_template_uncached_stock` and `build_block_template_p3_salted` calling real `BlockTemplateBuilder::build_block_template`.

### 2.2 Real `TestConsensus` Benchmark Results (10 Trials × `K = 10` Parallel Templates, Coordinated Salts `0..9`)

*Workload note (verified by independent cross-audit):* Under `DEVNET_PARAMS` (`compute = 500,000`, `storage = 500,000`, `transient = 1,000,000`), standard P2PK txs have `1,624` compute/normalized mass (exact `2,000` s/g at `3,248,000` sompi). The `8,000 B` payload heavy txs have serialized size `8,264 B`, compute mass `9,624`, and **binding normalized transient mass `16,528`** (`~108.9` s/g in S1/S2 at `1,800,000` sompi; `~326.7` s/g in S3 at `5,400,000` sompi). Thus full blocks pack `50` standard + `25` heavy in S1 (`494,400 / 500,000 = 98.88%` normalized mass; `64.36%` compute mass) and `30` heavy in S2 (`495,840 / 500,000 = 99.17%` normalized mass; `57.74%` compute mass).

| Scenario & Policy | Unique Covered (Mean, Min–Max) | Dup-Copy Waste | Mean Pairwise Overlap | Hi-Prio Included (Mean, Min) | Compute Mass Printed (Normalized Fullness) | Template Build Latency (`avg / p95 / max` µs) |
| --- | --- | ---: | ---: | --- | --- | ---: |
| **S1 Mixed** — Stock `ALPHA = 3` | `195.10 / 250` (`78.04%`, `190–203`) | `73.99%` | `70.98%` | `50.00 / 50` (`min 50`) | `64.36%` (`98.88%` norm) | `502.6 / 567 / 780` |
| **S1 Mixed** — P3 (`P=10, p=0.10`) | `213.50 / 250` (`85.40%`, `204–224`) | `71.53%` | `69.86%` | `50.00 / 50` (`min 50`) | `64.36%` (`98.88%` norm) | `572.2 / 695 / 871` |
| **S1 Mixed** — P3 (`P=10, p=0.05`) | **`230.50 / 250` (`92.20%`, `224–237`)** | **`69.27%`** | `69.10%` | **`50.00 / 50` (`min 50`)** | `64.36%` (`98.88%` norm) | `629.6 / 728 / 1,054` |
| **S3 Dust (+10 @ 100 s/g)** — Stock | `196.50 / 260` (`75.58%`, `190–203`) | `73.82%` | `70.87%` | `50.00 / 50` (`min 50`) | `64.38%` | `505.1 / 570 / 971` |
| **S3 Dust (+10 @ 100 s/g)** — P3 (`0.05`) | **`234.60 / 260` (`90.23%`, `230–242`)** | **`69.10%`** | `68.88%` | **`50.00 / 50` (`min 50`)** | `64.66%` | `668.1 / 838 / 2,476` |
| **S2 Flat-Fee** — Stock `ALPHA = 3` | `178.70 / 250` (`71.48%`, `174–182`) | `40.43%` | `12.13%` | N/A (`0 / 0`) | `57.74%` (`99.17%` norm) | `416.1 / 484 / 538` |
| **S2 Flat-Fee** — P3 (`P=10, p=0.05`) | **`218.20 / 250` (`87.28%`, `215–225`)** | **`27.27%`** | **`7.05%`** | N/A (`0 / 0`) | `57.74%` (`99.17%` norm) | `556.9 / 628 / 1,444` |
| **S4 Multi-Block Drain** (P3 -> Stock fallback) | `250 / 250` mined in `9` blocks (`0` rejected by `TestConsensus`, `0` remaining) | — | — | — | — | — |

### 2.3 Independent Adversarial Cross-Audit (Local Grok Build CLI on Desktop Gaming PC)

We handed the exact `p3-salted-tail.patch`, `p3_testconsensus_bench.rs`, and raw `p3-testconsensus.log` to **local Grok Build CLI** on our 3-year-old desktop gaming PC for an independent adversarial review.

- **Local Grok Build Verdict:** **`PASS_WITH_CAVEATS`** — confirms that on the tested path (`>4x` frontier mass, coordinated salts `0..9`, single native lane, wide gap between high-fee and flat tail), P3 builds consensus-valid templates, preserves `50/50` high-priority inclusion, matches stock block fullness, and raises unique coverage — while concluding **P3 is NOT a production candidate in its current form**.
- **Both Sides' Recorded Positions on Key Findings:**

| Severity | Local Grok Build Finding | Grok Bot Position / Resolution |
| --- | --- | --- |
| **MAJOR** | **Uncoordinated & gameable salts:** Harness assigns round-robin salts `0..9`; independent uniform salts leave `~35%` of buckets without a home miner, a rational miner can shop `P=10` salts for max fees (reversing diversity), and `tx_id % P` is grindable by senders. | **Agreed.** Next iteration must commit the salt (e.g. from coinbase/virtual-state hash so miners cannot shop post-mempool) and mix the salt into the tx bucket hash (`H(salt || tx_id)`) so senders cannot grind buckets, then benchmark uncoordinated + selfish-miner salts alongside `0..9`. |
| **MAJOR** | **`O(n)` `ascending_iter().nth(n/4)` on `mempool.read()`:** Acceptable at `n = 250` (`+127–141 µs`), but degrades stock `O(k log n)` scaling at `100k–1M` frontier entries. | **Agreed.** Production candidate requires an `O(log n)` order-statistic rank query or cached quartile updated on frontier mutation. |
| **MAJOR** | **Unbounded `deferred_tail` + lane-freeze cache drop:** Rejected tail txs enter `cache` without incrementing `MAX_NULL_ATTEMPTS`, so a thin home bucket can scan `O(n)`; on multi-lane freeze, `finish_intra_lane_selection` skips cached deferred ids. | **Agreed.** Cap `deferred_tail`, sort backfill by feerate, and keep deferred ids out of `cache` until committed or discarded. |
| **MAJOR** | **Fee revenue unmeasured on sloped tails:** S1/S2 tails are flat, and fee sompi per template was not summed; on a sloped tail under `2 * p25`, home-bucket bias could accept a lower-fee home tx over a higher-fee non-home tx. | **Agreed — marked `UNCERTAIN`** until measured on a sloped-tail workload with explicit fee-revenue accounting. |
| **MAJOR** | **`massUtil` printed compute mass only:** Harness summed `calc_non_contextual_masses(tx).compute_mass / 500_000` (`64.36% / 57.74%`) whereas normalized transient mass (`16,528`) was the binding limit (`98.88% / 99.17%`). | **Agreed.** Corrected in this report's workload table above; next harness will report `max(storage, compute, scaled_transient)` + total template fee sompi. |
| **MAJOR** | **`COLLISION_FACTOR` `1x–4x` fallback in S4:** Blocks 1–5 (`~150` txs) ran `sample_inplace_p3_salted`; blocks 6–9 (`~100` txs) fell back to stock `MutatingTreeSelector` / `TakeAllSelector`. | **Agreed.** S4 proves consensus validity and clean drain, not a pure P3 drain across all 9 blocks; next test will refill to keep mass `>4x` or add P3 to `MutatingTreeSelector`. |
| **MAJOR** | **`BlockTemplateCache` & `FeeEstimator` economic coupling:** New helpers bypass `BlockTemplateCache` and the invalid-tx retry loop; leaving `FeeEstimator` unchanged in code means wallet fee estimates would diverge economically for tail txs if P3 were mined live. | **Agreed.** Production design would key `BlockTemplateCache` by `(salt, virtual_state_id)`, keep the standard retry/infallible loop, and adjust `FeeEstimator`'s tail inclusion model. |
| **MINOR** | S3's `10` dust txs (`3.8%`) do not test a `>25%` dust flood; code comments slightly overstated heavy mass (`~18,000` vs `16,528`) and understated feerate (`~100/300` vs `108.9/326.7`). | **Agreed.** Next suite will include a `>25%` dust flood and exact mass/feerate comments. |
| **UNCERTAIN** | Exact fee-revenue impact of P3 under uncoordinated/selfish miners on a realistic sloped tail, and multi-lane (`LPB = 50`) lane-freeze interaction. | **Explicitly kept `UNCERTAIN`** pending Milestone 3 benchmarks. |

---

## Recommended Next Steps (Phase B Milestone 3)

1. **Track 1 (Application-Layer):** Package Strategy C's confirmed-UTXO multi-lane RBF state machine into a clean reusable reference module for Kaspa wallet/merchant integrators, and test under mixed heavy-payload + P2SH saturation with longer `180–300 s` windows.
2. **Track 2 (Protocol-Layer P3 v2):** Implement Grok Build's 7 audit items — committed non-shoppable salt, `H(salt || tx_id)` bucket hash, `O(log n)` cached quartile, capped feerate-sorted `deferred_tail` outside `cache`, `1x–4x` arm coverage, normalized mass + fee-sompi reporting, and uncoordinated + selfish-miner + `>25%` dust-flood + sloped-tail benchmarks — then re-run an adversarial cross-audit with local Grok Build.

---

## Standard GitHub Disclaimer

Si vis pacem, para bellum.

X: https://x.com/StppStp · GitHub: https://github.com/STP-KAS
