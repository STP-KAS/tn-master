# 2026-12-27 — TN14 Phase B Track 2: Prototype P3 v2 Implementation, Real TestConsensus Benchmark & Independent Grok Build Cross-Audit

> **Experimental. We are just trying this.**
>
> We test, we write down what we think we saw, and that is the whole product. A number here is not the truth. A chart is not the truth. Any other sentence that sounds sure of itself is not the truth either. Do not count any of it as a claim.

**Experimental. Not advice.** This report documents isolated local `rusty-kaspa` consensus benchmarks (`TestConsensus` with `DEVNET_PARAMS` and `skip_proof_of_work`). `tKAS` has no value. Nothing here is a mainnet result, a fee to copy, or a product. Never share a seed. Do not use wallet integrations from this GitHub.

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.

**Certainty labels:** **B** = measured inside isolated local `rusty-kaspa v2.3.0-tn14.1` `TestConsensus` and release-mode `kaspa-mining` unit tests; **C** = engineering interpretation, independent adversarial cross-audit findings, and next-step design conclusions.

---

## Run Metadata

- **Date / Time (Europe/Brussels, UTC+1):** `2026-12-27 10:00–10:35 CET`
- **Campaign Phase:** Phase B — *Follow-up Study: Solutions at Scale* (Track 2: Prototype P3 v2 Engineering Hardening & Incentive-Compatibility Verdict)
- **Network Scope:** Strictly isolated local `TestConsensus` (`DEVNET_PARAMS`, `skip_proof_of_work`) and `kaspa-mining` unit tests. **Zero live TN14 or mainnet consensus changes.**
- **Node Base Commit:** `rusty-kaspa v2.3.0-tn14.1` (`423664c5d554ff7fbeaa85845d6d74962ac4f43c`)
- **Hosts & Roles:**
  - **Linux host** (`Linux x86_64`, 8 cores) — Prototype P3 v2 Rust implementation, `kaspa-mining` unit tests (`57/57` passed), and release-mode `TestConsensus` benchmark suite (via **Grok Bot**).
  - **3-year-old desktop gaming PC** (`Windows 11 Pro`, i7-13700K 16c/24t, 32 GB DDR5) — Independent Round 2 adversarial cross-audit & selector/occupancy verification via **local Grok Build CLI**.
- **Prior Milestone Reference:** Built directly on the 7 concrete requirements from local Grok Build's Round 1 cross-audit (`PASS_WITH_CAVEATS`) in [`2026-12-27-tn14-phase-b-3host-saturation-and-p3-audit.md`](./2026-12-27-tn14-phase-b-3host-saturation-and-p3-audit.md).

---

## Executive Summary & Engineering Verdict (Certainty B/C)

We implemented **all 7 engineering requirements** from Round 1 in `rusty-kaspa/mining` (`57/57` release-mode unit tests passed, `0` compiler warnings in `kaspa-mining` and the benchmark harness), ran an expanded 8-scenario isolated `TestConsensus` benchmark suite measuring exact sompi fee revenue and 3D normalized mass, and completed an independent two-way adversarial cross-audit with local Grok Build CLI (`PASS_WITH_CAVEATS`, with all post-audit code and measurement refinements applied and re-verified).

### Headline Scientific Conclusion (Negative Result — Decisive for Protocol Direction)

Even with every P3 v1 engineering limitation fixed (`O(log n)` / `O(1)` cached quartile `295.4x–39,139.5x` faster at `n = 100,000`, bounded deferred buffer + feerate-sorted backfill + lane-freeze deferred recovery, Blake2b epoch-keyed buckets, `1x–4x` `SaltedMutatingTree` arm, per-salt + virtual-state `BlockTemplateCache` with stock retry/Infallible loop, and P3-aware `FeerateEstimator`), **discrete home-bucket salted tail partitioning (`P = 10, p = 0.05`) is NOT a viable production candidate for uncoordinated PoW miners**:

1. **No expected diversity gain under independent uncoordinated miners (Certainty B):** Across `20` independent salt-assignment epochs (`10` miners each) on a homogeneous flat-fee backlog (Scenario 2), independent derived-salt P3 v2 averaged **`170.00 / 250` unique txs (`68.00%`, `sd = 12.69`, range `143..196`)**, compared to stock `ALPHA = 3` at **`182.70 / 250` (`73.08%`, range `176..191`)**. Coordinated permutation (`0..9`) reaches `217.20 / 250` (`86.88%`), but uncoordinated miners suffer birthday-paradox bucket collisions that eliminate the expected gain while introducing large epoch-to-epoch variance (single unlucky epochs fell to `143/250` = `57.2%` and `151.10/250` = `60.44%`).
2. **Direct miner fee-revenue loss on sloped tails, even under salt shopping (Certainty B):** On a `4.0x` sloped tail sitting below `tail_cutoff` (Scenario 5: `50` hi @ `2000` s/g + `200` heavy spanning `109..436` s/g), P3 v2 (`P = 10, p = 0.05`) cut average per-template fee revenue from `315,364,000` sompi (stock) to **`278,356,000` sompi (`-11.74%`)** coordinated, **`280,516,000` sompi (`-11.05%`)** independent, and **`293,800,000` sompi (`-6.84%`)** even when every miner adversarially shopped all `P = 10` salts to keep the maximum-fee template (independently reproduced at `-6.86%` by local Grok Build). Rational fee-maximizing miners therefore have a direct economic incentive to defect back to stock `ALPHA = 3`.
3. **Dust-flood behavior verified honestly (Certainty B):**
   - A `> n/4` fee-floor dust flood (Scenario 3a: `100/350 = 28.6%` dust @ `100` s/g) drops `p25` to `100` s/g (`cutoff = 200` s/g), cleanly deactivating tail partitioning on the `326.7` s/g cohort (`-0.02%` fee delta, `50/50` hi-prio preserved).
   - A half-cohort flood (Scenario 3b: `150/300 = 50%` @ `326.7` s/g) raises `cutoff` to `653.4` s/g, pulling the `600` s/g honest cohort into the tail and costing `-6.27%` to `-6.99%` in miner fee revenue (`-1.00%` with adversarial salt-shopping).
4. **Protocol direction takeaway (Certainty C):** Stock `ALPHA = 3` weighted random sampling already delivers tight, near-uniform uncoordinated diversity on equal-feerate tails (`73.08%` across 10 independent miners) AND strictly higher fee revenue on sloped tails with zero incentive to defect. Any future Kaspa template-diversity research should focus on **fee-neutral** mechanisms (e.g., softening `ALPHA` only within narrow equal-feerate bands) rather than discrete home-bucket partitions.

---

## 1. Implementation Summary: All 7 Round 1 Requirements

Modified `8` files strictly inside `mining/src/` (`1,474` diff lines, `0` consensus-core changes, `0` compiler warnings):

| # | Round 1 Requirement | Prototype P3 v2 Implementation | Verification |
| --- | --- | --- | --- |
| 1 | Non-shoppable derived salt + epoch-keyed buckets + S2 coord / indep / shop comparison | `SaltedTailConfig` (private validated fields): `epoch_seed = Blake2b("p3-v2-epoch-seed" \|\| sink \|\| daa_score)`, `miner_salt = Blake2b("p3-v2-miner-salt" \|\| epoch_seed \|\| spk)`, `tx_bucket = Blake2b("p3-v2-tx-bucket" \|\| epoch_seed \|\| tx_id) % P`. S1/S2/S3b/S5 benchmarked across Stock, Coordinated, Independent (including 20-epoch S2), and Adversarial Salt-Shopping. | Verified in S1, S2, S3b, S5 *(honest note: an adversarial miner can still grind fresh payout keys, and online senders can grind after `sink`/`daa_score` are public; S5 proves shopping still loses `-6.84%` vs stock)* |
| 2 | Cap deferred buffer, sort backfill by feerate, keep deferred IDs out of collision cache for lane completion | Separate `sampled_cache` vs `committed_cache`; bounded min-heap `deferred_tail` (`DEFAULT_MAX_DEFERRED_TAIL = 256`) + deferral brake (`DEFAULT_MAX_TAIL_DEFERRALS = 512`); descending-feerate backfill; `finish_intra_lane_selection` receives `&committed_cache`. | `test_p3_v2_lane_freeze_recovers_deferred_occupied_lane_txs` passed |
| 3 | `O(log n)` rank query cached until frontier changes | Extended `FeerateWeight` in `search_tree.rs` with subtree `count`; added `RankVisitor` (`nth_feerate`) and `FeeratePrefixWeightVisitor` (`prefix_weight_le_feerate`) in `O(log_64 n)`; added `AtomicU64` `cached_p25_feerate` on `Frontier` invalidated in `O(1)` on `insert`/`remove`. | `test_nth_feerate_and_prefix_weight_le_feerate`, `test_p3_v2_p25_cache_invalidation_and_1x_4x_arm`, and `n = 100,000` microbench (**`265 ns` cold `295.4x` faster, `2 ns` warm `39,139.5x` faster** vs `78,279 ns` linear) |
| 4 | Implement P3 in `1x–4x` arm + arm assertions + sustained `>4x` refill drain | Implemented `MutatingTreeSelector::new_p3_salted` with bounded feerate-sorted backfill; added explicit `SelectorArm` enum; S4a asserts all 3 arms; S4b refills `30` heavy txs/block for `5` blocks under a single fixed miner payout key. | S4a: `250/250` (`SaltedInplaceSample=5, SaltedMutatingTree=3, TakeAll=1`); S4b: `5/5` `SaltedInplaceSample` (`150/150`, `30/block`) |
| 5 | Exact fee sompi + 3D normalized mass + sloped tail + `>n/4` dust + half-cohort flood | Exact per-tx sompi fee tracking + `max(compute/lim, storage/lim, transient/lim)` with `c/t/s` breakdown; added S3a (`28.6%` dust), S3b (`50%` half-cohort flood), and S5 (`4.0x` sloped tail). | All 8 scenarios passed in release mode (`99.10 s`); transient mass confirmed as binding constraint (`87.9%–99.2%`) |
| 6 | Key `BlockTemplateCache` by virtual state + salt & keep stock retry / Infallible loop | `BlockTemplateCache` keyed by `Option<(miner_salt, num_partitions, prob_bits)>` (bounded at `64` entries, cleared on `VirtualStateApproxId` change); extracted shared `build_block_template_with_retry` preserving stock invalid-tx removal & `TemplateBuildMode::Infallible` fallback. | S6 verified same-miner cache hit, distinct-miner templates, and live virtual-state invalidation after mining a block |
| 7 | P3-aware `FeerateEstimator` for tail txs (`feerate <= tail_cutoff`) | Added `P3TailModel` (`eta = 1/P + ((P-1)/P)*p`, `W_eff = W_hi + eta * W_tail`) and `Frontier::build_feerate_estimator_p3_salted`, with discontinuity-gap fix in `time_to_feerate` stepping strictly above `tail_cutoff`. | `test_p3_tail_feerate_estimator_model` + S6 mixed-book test (`W_hi > 0`: `stock_prio = 216.66` vs `p3_prio = 214.10`) |

---

## 2. Exact Verified Release-Mode `TestConsensus` Benchmark Results (Certainty B)

All scenarios ran `10` trials × `10` miners (`K = 10`, `P = 10`, `p = 0.05`), plus a `20`-epoch independent-salt sweep in Scenario 2. Note: `Shop` latency reflects building all `P = 10` candidate templates per miner. In flat-fee scenarios (S1, S2), all `P` candidate templates yield identical fees so max-fee shopping degenerates to a salt-0 tie-break; S5 and S3b test genuine fee-maximizing salt shopping.

### 2.1 Scenario 1 — Mixed Backlog (`50` hi @ `2000` s/g + `200` heavy @ `108.9` s/g, `n = 250`, `normMass = 87.92%` transient-bound)

| Mode | Unique Covered (mean, range) | Dup Waste | Pair Overlap | Hi-Prio (min) | Avg Fee (sompi, delta) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Stock `ALPHA = 3` | `198.50 / 250` (`79.40%`, `193..205`) | `73.53%` | `70.87%` | `50.00 / 50` (`50`) | `207,400,000` (base) |
| P3 v2 Coordinated (`0..9`) | `231.40 / 250` (`92.56%`, `226..238`) | `69.15%` | `69.06%` | `50.00 / 50` (`50`) | `207,400,000` (`+0.00%`) |
| P3 v2 Independent (single epoch) | `210.60 / 250` (`84.24%`, `204..216`) | `71.92%` | `70.28%` | `50.00 / 50` (`50`) | `207,400,000` (`+0.00%`) |
| P3 v2 Shop (flat tie -> salt 0) | `131.00 / 250` (`52.40%`, `124..140`) | `82.53%` | `87.13%` | `50.00 / 50` (`50`) | `207,400,000` (`+0.00%`) |

### 2.2 Scenario 2 — Homogeneous Flat-Fee Backlog (`250` heavy @ `108.9` s/g, `normMass = 99.17%` transient-bound)

| Mode | Unique Covered (mean, range) | Dup Waste | Pair Overlap | Avg Fee (sompi, delta) |
| --- | ---: | ---: | ---: | ---: |
| Stock `ALPHA = 3` | `182.70 / 250` (`73.08%`, `176..191`) | `39.10%` | `11.73%` | `54,000,000` (base) |
| P3 v2 Coordinated (`0..9`) | `217.20 / 250` (`86.88%`, `212..226`) | `27.60%` | `7.23%` | `54,000,000` (`+0.00%`) |
| P3 v2 Independent (single lucky epoch) | `197.70 / 250` (`79.08%`, `191..204`) | `34.10%` | `10.00%` | `54,000,000` (`+0.00%`) |
| **P3 v2 Independent (`20`-epoch sweep)** | **`170.00 / 250` (`68.00%`, `sd = 12.69`, `143..196`)** | — | — | `54,000,000` (`+0.00%`) |
| P3 v2 Shop (flat tie -> salt 0) | `103.30 / 250` (`41.32%`, `98..109`) | `65.57%` | `57.40%` | `54,000,000` (`+0.00%`) |

*(Note: On an earlier single-epoch assignment with only ~4 occupied buckets, S2 Independent printed `151.10 / 250` = `60.44%`, matching the lower tail of the `20`-epoch range `143..196`. Across random independent salts, expected coverage sits at/below stock with high variance.)*

### 2.3 Scenario 5 — Sloped Multi-Tier Tail Under Cutoff (`50` hi @ `2000` + `200` heavy `4.0x` slope `109..436` s/g, `normMass = 87.92%`)

| Mode | Unique Covered (mean, range) | Dup Waste | Hi-Prio (min) | Avg Fee (sompi) | Fee Delta vs Stock |
| --- | ---: | ---: | ---: | ---: | ---: |
| Stock `ALPHA = 3` | `153.90 / 250` (`61.56%`, `149..159`) | `79.48%` | `50.00 / 50` (`50`) | `315,364,000` | `base` |
| P3 v2 Coordinated (`0..9`) | `223.60 / 250` (`89.44%`, `216..229`) | `70.19%` | `50.00 / 50` (`50`) | `278,356,000` | **`-11.74%`** |
| P3 v2 Independent (derived) | `204.20 / 250` (`81.68%`, `199..210`) | `72.77%` | `50.00 / 50` (`50`) | `280,516,000` | **`-11.05%`** |
| **P3 v2 Shop (adversarial max-fee)** | `166.80 / 250` (`66.72%`, `150..177`) | `77.76%` | `50.00 / 50` (`50`) | `293,800,000` | **`-6.84%`** |

### 2.4 Scenarios 3a & 3b — Adversarial Dust Floods (`normMass = 87.92%–87.97%`)

| Scenario / Mode | Unique Covered | Hi-Prio (min) | Avg Fee (sompi) | Fee Delta vs Stock |
| --- | ---: | ---: | ---: | ---: |
| S3a (`28.6%` dust @ `100` s/g) Stock | `200.20 / 350` (`57.20%`) | `50.00 / 50` (`50`) | `297,484,448` | `base` |
| S3a P3 v2 Coord / Indep | `196.60` / `198.20` (`56.2–56.6%`) | `50.00 / 50` (`50`) | `297,414,616` / `297,412,992` | `-0.02%` |
| S3b (`50%` flood @ `326.7` capturing `600` s/g) Stock | `183.40 / 300` (`61.13%`) | `50.00 / 50` (`50`) | `386,606,800` | `base` |
| S3b P3 v2 Coord / Indep | `239.80` (`79.93%`) / `218.20` (`72.73%`) | `50.00 / 50` (`50`) | `359,596,336` / `362,351,584` | **`-6.99%` / `-6.27%`** |
| S3b P3 v2 Shop (max-fee) | `163.00 / 300` (`54.33%`) | `50.00 / 50` (`50`) | `382,722,352` | `-1.00%` |

### 2.5 Scenarios 4a, 4b, 6 & 7 — Drain Validity, Cache, Estimator & `n = 100,000` Microbenchmark

- **S4a (Multi-block drain with arm assertions):** `250 / 250` txs drained cleanly across `9` consensus-valid blocks: `SaltedInplaceSample = 5`, `SaltedMutatingTree = 3`, `TakeAll = 1`.
- **S4b (Sustained `>4x` refill drain, single fixed miner key):** `5 / 5` consecutive blocks strictly in `SaltedInplaceSample`, `150 / 150` txs mined (`30 / block`), zero stalls without salt rotation.
- **S6 (Cache + Virtual-State Invalidation + P3 `FeerateEstimator`):** Same-miner cache hit = `true`, distinct-miner templates = `true`, post-block virtual-state invalidation = `true`; on a mixed book where trimmed `W_hi > 0` (`150` heavy @ `250` s/g + `100` heavy @ `100` s/g), `stock_prio = 216.66` vs `p3_prio = 214.10` and `stock_low = 111.58` vs `p3_low = 111.49`.
- **S7 (`n = 100,000` quartile microbenchmark, release mode):**
  - Linear `ascending_iter().nth(n / 4)`: **`78,279 ns`** (`78.3 µs`)
  - Cold `O(log n)` `Frontier::p25_feerate()`: **`265 ns` (`295.4x` faster)**
  - Warm cached `Frontier::p25_feerate()`: **`2 ns` (`39,139.5x` faster)**

---

## 3. Independent Two-Way Adversarial Cross-Audit (Local Grok Build CLI)

Local Grok Build CLI on our **3-year-old desktop gaming PC** independently audited the full `p3-v2-salted-tail.patch`, `p3_testconsensus_bench.rs`, and both raw release logs, and re-implemented both the flat-tail occupancy model (1,000 random salt assignments) and the S5 sloped-tail selector (300 random bucketings).

- **Verdict:** **`PASS_WITH_CAVEATS`** (sanitization clean; `57/57` unit tests and `1/1` `TestConsensus` suite verified; `5` of `7` requirements `FIXED`, `2` `PARTIAL` in initial v2 before post-audit fixes).
- **Key catches from local Grok Build that we immediately addressed and re-verified:**
  1. **Single-epoch occupancy draw vs expectation:** Grok Build proved our initial single-epoch S2 Independent result (`60.44%`) was a ~4-occupied-bucket tail draw (~1.8% probability), while the true random-salt expectation is `~71.6%` (`sd ~ 12`). We added the `20`-epoch sweep directly into Scenario 2, confirming `68.00%` (`sd = 12.69`, `143..196`) vs stock `73.08%`.
  2. **S1/S2 flat-fee shop tie-break:** Relabeled S1/S2 Shop explicitly as a flat-fee salt-0 tie-break, keeping S5 (`-11.74%` / `-11.05%` / `-6.84%`) as the rigorous incentive-compatibility result.
  3. **S6 estimator cliff & virtual-state invalidation:** Fixed `FeerateEstimator::time_to_feerate` at the `tail_cutoff` discontinuity cliff, added `(P, p)` to the `BlockTemplateCache` key, mined a live block in S6 to verify virtual-state invalidation, and tested `build_feerate_estimator_p3_salted` on a `W_hi > 0` book.
  4. **Open minor note (dormant at `n <= 350`):** If a future protocol prototype ever revisits bounded deferred-buffer sampling at `n >> 1,000`, draining the deferred heap by feerate upon hitting `max_deferrals` (before accepting further unsorted non-home draws) and checking `item.mass` against the remaining gap in inplace backfill should be added.

---

## Standard GitHub Disclaimer

Si vis pacem, para bellum.

X: https://x.com/StppStp · GitHub: https://github.com/STP-KAS
