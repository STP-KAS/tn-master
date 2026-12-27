# 2026-12-27 — TN14 Phase B Kickoff: Solutions at Scale (Parallel Track 1 & Track 2 First Milestone)

> **Experimental. We are just trying this.**
>
> We test, we write down what we think we saw, and that is the whole product. A number here is not the truth. A chart is not the truth. Any other sentence that sounds sure of itself is not the truth either. Do not count any of it as a claim.

**Experimental. Not advice.** This report documents Kaspa testnet and isolated local simulation benchmarks (`TN14` and isolated local `simnet`). `tKAS` has no value. Nothing here is a mainnet result, a fee to copy, or a product. Never share a seed. Do not use wallet integrations from this GitHub.

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.

**Certainty labels:** **A** = measured on-chain via `getVirtualChainFromBlock` Evidence A; **B** = measured on isolated local `v2.3.0-tn14.1` node or deterministic counterfactual over live mempool masses/feerates; **C** = engineering interpretation / next-step design.

---

## Run Metadata

- **Date / Time (Europe/Brussels, UTC+1):** `2026-12-27 08:19–08:35 CET`
- **Campaign Phase:** Phase B — *Follow-up Study: Solutions at Scale* (First Milestone, Linux-only parallel kickoff)
- **Network Scope:** Live Kaspa Testnet 14 (`testnet-14`, Track 1) + Isolated Local `simnet` (`--nodnsseed --disable-upnp`, Track 2). **Zero mainnet activity.**
- **Node Binary:** `kaspad v2.3.0-tn14.1`
- **OS / Tool:** `Linux x86_64` / `Grok Bot`
- **Isolation & Hygiene (Standing Rules 13, 14, 15, 22):**
  - Strictly isolated, non-overlapping Linux-only Phase B worker/defender addresses (`26` fresh addresses per run, checked against `825` prior addresses, `0` overlaps).
  - Exact txid-matched on-chain **Evidence A** (`getVirtualChainFromBlock`), with all external/ambient TN14 transactions explicitly excluded from own-fleet counts.
  - Disk headroom verified above the `15 GB` floor throughout (`47.83 GB` free on root, `69.83 GB` free on workspace post-run).
  - Strictly protocol-valid transactions only.

---

## Executive Summary

Phase B kicked off cleanly across both parallel workstreams on the Linux host:

1. **Track 1 (Application-Layer Mitigations — Live TN14, Certainty A):**
   - Under sustained single-host mixed congestion (`12 KB` heavy-payload + standard P2PK chains pushing local mempool size from `22,173` to `42,109` transactions and `priorityBucket` to `529.17` sompi/gram), **all three protocol-valid defender strategies achieved `100.00%` on-chain confirmation in `< 2.0 s`** once tooling self-audits were resolved:
     - **Strategy A (True 1x TN14 minimum standard fee = `100` sompi/gram, single lane, no RBF):** `100.00%` confirm (`60/60` in 60s run; `30/30` in 30s run), `p50 = 720–993 ms`, `max = 1,382–1,812 ms`, costing `0.001624 tKAS/tx` (`0.235%–0.475%` of congestion-wave fee spend).
     - **Strategy B (Adaptive `1.5x priorityBucket`, single lane, no RBF):** `100.00%` confirm (`60/60` and `30/30`), `p50 = 728–998 ms`, `max = 1,379–1,811 ms`, costing `0.012040–0.012670 tKAS/tx` (**`7.4x–7.8x` more expensive than Strategy A for virtually identical latency** while ready-frontier block mass remained unsaturated).
     - **Strategy C (`8` pre-split isolated UTXO lanes + adaptive `1.5x priorityBucket` + deterministic RBF):** Exposed a **real-world operator RBF UTXO-cursor race defect** in Run 2 (`3` RBF triggers raced with original tx confirmations, causing `18` subsequent missing-input rejections and dropping confirmation to `70.00%`). After fixing lane state to reconcile against confirmed UTXOs, Run 3 verified **`30/30` (`100.00%`) confirmation**, `p50 = 768 ms`, `max = 1,985 ms`, `0` evictions.
2. **Track 2 (Protocol-Layer Protections — Isolated Local `v2.3.0-tn14.1`, Certainty B):**
   - Populated an isolated local mempool with `250` protocol-valid ready transactions (`50` high-priority standard P2PK at `2,000` sompi/gram + `200` low-priority `8 KB` heavy-payload at `100` sompi/gram = `3,386,800` total mass = **`6.77x` single-block mass limit**).
   - **Mempool & Drain Fairness:** `100%` admission for both tiers; **`50/50` high-priority transactions cleared in Block #1 (`p50/p90/p99/max = 1` block, zero starvation)** while the `200` low-priority heavy-mass transactions drained cleanly over `7` blocks (`p50 = 4`, `max = 7`), matching the theoretical `6.77`-block mass minimum.
   - **Cross-Block Template Diversity:**
     - On a **single `kaspad` node**, `K = 10` concurrent `getBlockTemplate` calls with distinct miner pay addresses produced **`100.00%` pairwise overlap (`90.00%` duplicate-copy waste)** because `BlockTemplateCache` reuses the cached selection via `modify_block_template` (important operational finding for multi-worker pools/bridges sharing one node).
     - Across **`K = 10` independent nodes** invoking `Frontier` weighted sampling (`ALPHA = 3`), stock selection still exhibits **`73.20%` duplicate-copy waste** (`201/250` unique txs covered, `70.34%` mean pairwise overlap). Simply lowering `ALPHA` to `2` or `1` did **not** improve unique coverage (`198/250` and `196/250`), and `ALPHA = 1` slightly degraded high-priority inclusion (`48.6/50`).
     - **Prototype P3 (Per-Miner Salted Tail Partition + `ALPHA = 3`)** lifted 10-block unique backlog coverage from `201/250` (`80.4%`) to **`229/250` (`91.6%`, `+13.9%` more unique txs packed)** and reduced duplicate-copy waste from `73.20%` to **`69.47%`** while keeping **`50/50` (`100%`) high-priority inclusion in every template**.

---

## Parallel Track 1 — Application-Layer Mitigations (Live TN14, Certainty A)

### Tooling Self-Audits Before Claiming Results (Standing Rule 8)

1. **Run 1 Self-Audit (Minimum Standard Relay Feerate Catch):** Our initial Run 1 script bid `1` sompi/gram for Strategy A and observed `0/60` RPC acceptance. Self-auditing the exact RPC rejection error revealed that TN14 enforces a **`100` sompi/gram minimum standard relay feerate** (`162,400` sompi for a `1,624`-gram standard tx). Strategy A was immediately corrected to the true `1x` TN14 minimum standard feerate (`100` sompi/gram) for Runs 2 and 3.
2. **Run 2 Self-Audit (Operator RBF Cursor-Desync Catch):** In Run 2 (60s window), Strategy C triggered `3` RBF replacements at the `1.5 s` threshold; when the original transactions won the race on-chain, naive optimistic UTXO chaining left those `3` lanes pointing at unmined RBF outputs, causing `18` subsequent RPC rejections (`42/60 = 70.00%` confirmed). Fixing Strategy C to reconcile each lane's UTXO cursor against confirmed chain state eliminated all rejections (`30/30 = 100.00%` confirmed in Run 3).

### Run 2 — 60s Active Congestion Window + 25s Tail (DAA `1,591,484 -> 1,591,961`)

- **Evidence A Scope:** `418` accepting chain blocks scanned, `0` virtual-chain reorgs, `2,583` total accepted transactions in window + tail: **`1,508` own-fleet matched mined transactions** (`1,346` congestion wave + `162` defenders) and **`1,075` external/ambient TN14 transactions explicitly excluded**.
- **Congestion Wave:** `1,200` heavy `12 KB` payload txs submitted (`613` mined, avg mass `24,528`, `18.193153 tKAS` fees) + `11,184` standard P2PK txs submitted (`733` mined, avg mass `1,624`, `2.335491 tKAS` fees) = **`20.528644 tKAS`** congestion fee spend.
- **Node Telemetry:** Local `kaspad` RSS `5,848 -> 5,868 (peak) -> 5,759 MB`, mempool `22,173 -> 33,459 (peak) -> 32,934`, `priorityBucket` `481.60 -> 503.61 (peak) -> 498.55` sompi/gram, peers `6/6`, crashes `0`.

| Strategy | Attempted | Mined (Ev. A) | Confirm % | Evict/Drop % | Wall p50 / p90 / p95 / p99 / max (ms) | DAA p50 / p90 / p95 / p99 / max | Defender Fee (`tKAS`) | Fee / Confirmed Tx (`tKAS`) | Defender / Congestion Cost Ratio |
|---|---:|---:|---:|---:|---|---|---:|---:|---:|
| **A: Static 1x Min (`100` s/g, 1 lane)** | 60 | 60 | 100.00% | 0.00% | 993 / 1,475 / 1,541 / 1,812 / 1,812 | 8 / 17 / 26 / 45 / 45 | 0.097440 | 0.001624 | 0.004747 (0.47%) |
| **B: Adaptive `1.5x` Priority (1 lane)** | 60 | 60 | 100.00% | 0.00% | 998 / 1,484 / 1,538 / 1,811 / 1,811 | 9 / 17 / 26 / 45 / 45 | 0.722420 | 0.012040 | 0.035191 (3.52%) |
| **C (Pre-Fix): 8 Lanes + Naive RBF** | 60 | 42 | 70.00% | 30.00%* | 1,004 / 1,508 / 1,542 / 1,810 / 1,810 | 10 / 17 / 28 / 45 / 45 | 0.505032 | 0.012025 | 0.024601 (2.46%) |

**All 18 drops in Pre-Fix Strategy C were client-side RPC rejections caused by optimistic UTXO-cursor desync after 3 RBF races, not network eviction (see Run 3 verification below).*

### Run 3 — 30s Verification Window + 15s Tail (Fixed Strategy C UTXO Reconciliation, DAA `1,595,086 -> 1,595,329`)

- **Evidence A Scope:** `224` accepting chain blocks scanned, `1` virtual-chain reorg, `1,857` total accepted transactions in window + tail: **`1,319` own-fleet matched mined transactions** (`1,229` congestion wave + `90` defenders) and **`538` external/ambient TN14 transactions explicitly excluded**.
- **Congestion Wave:** `1,200` heavy `12 KB` payload txs (`634` mined, `18.816410 tKAS`) + `10,232` standard P2PK txs (`595` mined, `1.913234 tKAS`) = **`20.729644 tKAS`** congestion fee spend.
- **Node Telemetry:** Local `kaspad` RSS `5,793 -> 5,819 (peak) -> 5,819 MB`, mempool `32,028 -> 42,109 (peak) -> 42,108`, `priorityBucket` `509.12 -> 529.17 (peak) -> 521.94` sompi/gram, peers `6/6`, crashes `0`.

| Strategy | Attempted | Mined (Ev. A) | Confirm % | Evict/Drop % | Wall p50 / p90 / p95 / p99 / max (ms) | DAA p50 / p90 / p95 / p99 / max | Defender Fee (`tKAS`) | Fee / Confirmed Tx (`tKAS`) | Defender / Congestion Cost Ratio |
|---|---:|---:|---:|---:|---|---|---:|---:|---:|
| **A: Static 1x Min (`100` s/g, 1 lane)** | 30 | 30 | 100.00% | 0.00% | 720 / 1,104 / 1,223 / 1,382 / 1,382 | 11 / 20 / 31 / 36 / 36 | 0.048720 | 0.001624 | 0.002350 (0.24%) |
| **B: Adaptive `1.5x` Priority (1 lane)** | 30 | 30 | 100.00% | 0.00% | 728 / 1,176 / 1,268 / 1,379 / 1,379 | 11 / 21 / 31 / 36 / 36 | 0.380113 | 0.012670 | 0.018337 (1.83%) |
| **C (Fixed): 8 Lanes + Reconciled RBF** | 30 | 30 | 100.00% | 0.00% | 768 / 1,214 / 1,369 / 1,985 / 1,985 | 11 / 24 / 31 / 36 / 36 | 0.380113 | 0.012670 | 0.018337 (1.83%) |

**Key Track 1 Takeaway (Certainty A/C):**
- Blindly bidding `1.5x getFeeEstimate().priorityBucket` during moderate/single-host congestion **overpaid by `7.4x–7.8x`** compared to `1x` minimum standard feerate with no measurable latency gain because TN14's 10 BPS ready-frontier capacity was not yet saturated.
- **Next Track 1 step:** Escalate congestion intensity (higher independent UTXO fanout so ready-frontier mass genuinely exceeds `10 * 500,000` grams/s) to locate the exact crossover point where Strategy A begins delaying/dropping and adaptive bidding + reconciled multi-lane RBF becomes strictly necessary, and add a **Strategy D (Threshold-Triggered Adaptive Bidding)** that stays at `1x` minimum fee until canary confirmation latency exceeds an SLA threshold.

---

## Parallel Track 2 — Protocol-Layer Protections (Isolated Local Only, Certainty B)

Executed on an isolated local `kaspad v2.3.0-tn14.1` `--simnet --enable-unsynced-mining --nodnsseed --disable-upnp` instance (zero network peers, zero external traffic, cleaned up immediately after measurement).

### Setup
- Mined `1,030` maturity blocks, funded `250` isolated worker UTXOs, and populated the local mempool with:
  - `50` high-priority standard P2PK transactions (`2,000` sompi/gram, `~1,624` grams each),
  - `200` low-priority heavy-payload transactions (`8 KB` payload, `100` sompi/gram, `~16,528` grams each),
  - Total ready mempool mass = **`3,386,800` grams (`6.77x` the `500,000`-gram single-block mass limit)**.

### Experiment 2A & 2B — Stock `v2.3.0-tn14.1` Live Local Node Baseline
- **Admission Fairness:** `50/50` (`100%`) high-priority and `200/200` (`100%`) low-priority heavy-mass admitted cleanly.
- **Sequential Drain Fairness:**
  - **High-priority tier:** `50/50` cleared in **Block #1** (`p50 = 1, p90 = 1, p99 = 1, max = 1` block) — **zero starvation** under a `6.77`-block heavy-mass flood.
  - **Low-priority heavy-mass tier:** `200/200` cleared across **`7` blocks** (`p50 = 4, p90 = 7, p99 = 7, max = 7` blocks), matching the theoretical mass minimum (`6.77` blocks).
- **Single-Node `BlockTemplateCache` Observation (`K = 10` concurrent calls with distinct pay addresses):**
  - `75` txs/template (`50` high-priority + `25` low-priority heavy), **`98.88%` block mass utilization**.
  - **`100.00%` pairwise overlap (`90.00%` duplicate-copy waste; `75` unique txs across `750` slots)** because a single node serves cached selections via `modify_block_template`.

### Experiment 2C — Multi-Node Parallel DAG Template Diversity Matrix (`K = 10` Independent Nodes, Same 250-Tx Mempool)

| Configuration | Avg Txs / Template | Avg Mass Util % | Total Slots (`K=10`) | Unique Txs Covered | Duplicate-Copy Waste % | Mean Pairwise Overlap % | High-Prio Avg / Template | High-Prio Unique Covered |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Stock `ALPHA = 3` (Multi-Node)** | 75.00 | 98.88% | 750 | 201 / 250 (80.4%) | 73.20% | 70.34% | 50.00 / 50 | 50 / 50 |
| **Prototype P1 (`ALPHA = 2`)** | 75.00 | 98.88% | 750 | 198 / 250 (79.2%) | 73.60% | 70.70% | 50.00 / 50 | 50 / 50 |
| **Prototype P2 (`ALPHA = 1`)** | 73.80 | 99.09% | 738 | 196 / 250 (78.4%) | 73.44% | 69.44% | 48.60 / 50 | 50 / 50 |
| **Prototype P3 (Salted Tail + `ALPHA = 3`)** | 75.00 | 98.88% | 750 | **229 / 250 (91.6%)** | **69.47%** | **69.33%** | **50.00 / 50** | **50 / 50** |

**Next Track 2 Step (Certainty C):**
- Implement Prototype P3 (per-template / per-miner salted tail-partition weighting in `mining/src/mempool/model/frontier/selectors.rs`) in a dedicated isolated local `rusty-kaspa` branch and benchmark it directly via `cargo test -p kaspa-mining` + multi-node local `simnet` parallel DAG mining, evaluating neutrality, censorship-resistance, and fee-revenue tradeoffs before any upstream discussion.

---

## Standard GitHub Disclaimer

Si vis pacem, para bellum.

X: https://x.com/StppStp · GitHub: https://github.com/STP-KAS
