# Live Local TN10 v2.3.0 Burst, 5-Minute Sustained, and Combined Saturation + Upper Mass Cliff & Multi-Input KCC-20 (20 Dec 2026)

This is not a neuron clock and it does not arm a storm. Hosts are not named. Not Kaspa Dollar.
**Environment:** Local Testnet-10 `rusty-kaspa` **v2.3.0** wRPC node on Windows 11 Pro (synced, UTXO-indexed; no public TN10 v2.3.0 wRPC nodes were available). Runner scripts were prepared on Linux and executed locally against the Windows node.
**Counter:** Our local TN10 v2.3.0 wRPC node. Not Pulse's count.
**Evidence:** **A** for all live on-chain v2.3.0 measurements, rejections, fee-tier latencies, covenant confirmations, and zero-balance sweeps below. **C** for mainnet, multi-node public v2.3.0 P2P propagation, or sustained loads exceeding 5 minutes.

## 1. Exact Single-Byte v2.3.0 Upper Transient-Mass Cliff (Phase 1A)

Binary search on 1-input/1-output P2PK payload transactions (fee-probed at `1 sompi`, then confirmed live at `1.15×` required fee):

| Payload Bytes | `v2.3.0` Fee Mass (`nodeMass`) | Transient Mass (`4×B + 1,056`) | Status | Confirmation |
| ---: | ---: | ---: | --- | --- |
| `220,000` | `440,528` | `881,056` | **ACCEPTED** | `474 ms` |
| `240,000` | `480,528` | `961,056` | **ACCEPTED** | `168 ms` |
| `248,000` | `496,528` | `993,056` | **ACCEPTED** | `793 ms` |
| `249,000` | `498,528` | `997,056` | **ACCEPTED** | `166 ms` |
| `249,734` | `499,996` | `999,992` | **ACCEPTED** | `480 ms` |
| **`249,736`** | **`500,000`** | **`1,000,000`** | **ACCEPTED (exact max)** | **`328–951 ms`** |
| **`249,737`** | — | **`1,000,004`** | **REJECTED (exact min)** | `transaction transient (storage) mass of 1000004 is larger than max allowed size of 1000000` |

We observed that `v2.3.0` raises the single-transaction mass cap to **`500,000` fee mass** (`1,000,000` transient storage mass) — **`5×`** v2.1.0's `100,000` cap — with a sharp 1-byte boundary at `249,736 B` vs `249,737 B`.

## 2. Multi-Input Argent KCC-20 Batching on v2.3.0 (Phase 1B)

Using `sixpack.wtf`'s compiled `AuthorityMint` + `KCC20` (`4,031 B` bytecode) with `0x00` owner-spend witness on input 0 (`transfer`) and `transfer_delegator` on inputs `1..N-1` plus 1 P2PK fee sponsor input:

| Covenant Inputs (`N`) | Total Inputs | v2.1.0 WASM Mass Est. | `v2.3.0` `nodeMass` | Status | Latency / Reason |
| ---: | ---: | ---: | ---: | --- | --- |
| **`3`** | `4` | `454,778` (> v2.1.0 cap) | **`26,664`** | **ACCEPTED** | **`322 ms`** (fee `10,000,000 sompi`) |
| `4` | `5` | `571,625` | passed mass check | REJECTED | `failed to verify the signature script: script ran, but verification failed` |
| `5` | `6` | `675,796` | passed mass check | REJECTED | `failed to verify the signature script: script ran, but verification failed` |
| `6` | `7` | `769,257` | passed mass check | REJECTED | `failed to verify the signature script: script ran, but verification failed` |

`v2.3.0`'s expanded mass headroom unlocked live **3-covenant-input** `KCC-20` batching (`nodeMass 26,664`, `322 ms`), and allowed `4–6` covenant inputs past mass validation into script execution (where the contract's own fan-in/output logic rejected `N >= 4`).

## 3. Sharp Burst, 5-Minute Sustained, and Combined Saturation (Phases 2–4)

Pre-split `440` UTXOs (`~5.6 tKAS` each, `<= 20` outputs/tx fanout trees well under KIP-9 `500,000` storage mass) drove three back-to-back saturation phases plus a combined covenant addendum (**`13,739` saturation txs, `899.77 MB` total payload**):

- **Phase 2 — Sharp Burst (`20.1 s`, `64 KB` payloads):** `1,236` txs (`77.25 MB`, `61.55 tx/s`, `3.85 MB/s`, `0` errors). Fee estimates lifted from `100 / 100` to **`157.78` normal** and **`225.35` priority**.
- **Phase 3 — Long Sustained (`300.1 s` / 5 min, `64 KB` payloads, `vDAA +3,068`):** `8,866` txs (`554.13 MB`, `29.55 tx/s`, `1.85 MB/s`). Held `normalFeerate` at p50 `166.31` / max **`170.99`** and `priorityFeerate` at p50 `264.45` / max **`292.60`**. `sixpack.wtf` `congestion-fee.mjs` `squarePlan` scaled live from `13,753` (bump 0) / `30,945` (bump 2) / `69,625` (bump 4) in Round 1 to **`14,766` / `33,224` / `74,753`** in Round 10.
- **Phase 4 — Combined (`80 KB` bursts + `64 KB` sustained):** `1,330 × 80 KB` + `1,008 × 64 KB` (`166.91 MB`), pushing `normalFeerate` to **`173.72` (`+73.7%`)** and `priorityFeerate` to **`312.36` (`+212.4%`)**. Addendum `80 KB` burst added `1,299 × 80 KB` (`101.48 MB`, `0` errors).
- **Telemetry observation:** `getServerInfo()` on `v2.3.0` wRPC returned keys `["rpcApiVersion","rpcApiRevision","serverVersion","networkId","hasUtxoIndex","isSynced","virtualDaaScore"]` without a `mempoolSize` field, so client code relying on `getServerInfo().mempoolSize` reads `0` even while `getFeeEstimate()` climbs to `3.1×` baseline and `1×` transactions queue for `1.6–37.4 s`.

### Competing Fee-Tier & KOC2 Latency Separation (10 Rounds Across 5 Minutes)

| Probe Set | Tier | Count | Min | p50 | p95 | Max | Avg | Speedup vs `1×` (Avg) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `8 KB` competing tiers | `1×` | 10 | `311 ms` | `1,588 ms` | `5,006 ms` | `5,006 ms` | `1,928 ms` | `1.0×` |
| `8 KB` competing tiers | `2×` | 10 | `155 ms` | `625 ms` | `1,251 ms` | `1,251 ms` | `572 ms` | **`3.4×`** |
| `8 KB` competing tiers | `5×` | 10 | `154 ms` | `311 ms` | `1,250 ms` | `1,250 ms` | `510 ms` | **`3.8×`** |
| `8 KB` competing tiers | `20×` | 10 | `153 ms` | `311 ms` | `1,250 ms` | `1,250 ms` | `510 ms` | **`3.8×`** |
| `KOC2` (`~9.5 KB`) | `1×` | 10 | `314 ms` | `794 ms` | `3,207 ms` | `3,207 ms` | `1,262 ms` | `1.0×` |
| `KOC2` (`~9.5 KB`) | `5×` | 10 | `155 ms` | `318 ms` | `802 ms` | `802 ms` | `411 ms` | **`3.1×`** |

## 4. Live Covenants Under Combined Burst + Sustained Saturation (`1×` vs `squarePlan` Bump 2)

| Contract | Script Size | `1×` Baseline Latency | `squarePlan` (Bump 2) Latency | Observed Speedup |
| --- | ---: | --- | --- | --- |
| `vault.sil` | `12,493 B` | `genesis 7,178 ms`, `seal 2,423 ms`, `deposit 544 ms` (total `10,145 ms`) | `genesis 595 ms`, `seal 370 ms`, `deposit 154 ms` (total `1,119 ms`) | **`9.1×`** end-to-end |
| `peg.sil` | `9,369 B` | `genesis 616 ms`, `seal 1,516 ms`, **`withdraw 37,381 ms`** (total `39,513 ms`) | `genesis 631 ms`, `seal 1,092 ms`, **`withdraw 643 ms`** (total `2,366 ms`) | **`58.1×`** withdraw / **`16.7×`** total |
| `promise-pass.sil` | `669 B` | `genesis 626 ms`, `pass 314 ms`, `claim 155 ms` | `genesis 315 ms`, `pass 156 ms`, `claim 784 ms` | Lightweight; sub-second at both tiers |
| Argent `KCC-20` `borrowedReceive` | `4,031 B` | **`34,891 ms`** (`5M sompi`) | **`1,095 ms`** (`60M sompi`) | **`31.9×`** |

## 5. Sweep & Cleanup

All ephemeral UTXOs across all 6 roles were swept back to our TN10 wallet (7 sweep txs in the main run + 5 sweep txs in the addendum) and verified at **`0` UTXOs and `0.0000 tKAS` remaining** on `v2.3.0`. Temporary key files and working folders were deleted from both machines.
