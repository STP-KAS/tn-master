# TN14 Audit, Benchmark & Cross-Audit: `kaspanet/rusty-kaspa` PR #1233 (Per-Input Sighash Caching)

> **Disclaimer:** Experimental. We are just trying this. See [`DISCLAIMER.md`](../DISCLAIMER.md). Testnet-14 (`TN14`) only; `tKAS` has no value; nothing here is a mainnet result or advice. **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

- **Date:** 2026-12-27 (Europe/Brussels, UTC+1)
- **Target PR:** [`kaspanet/rusty-kaspa#1233`](https://github.com/kaspanet/rusty-kaspa/pull/1233) — *"Cache signature hashes per input and sighash type"* by `someone235` (prompted by `@rossku`'s repeated-hashing report)
- **PR State & Commit Audited:** `OPEN` targeting `tn14` · Commit `250701150f8c627784d7df88871e73104f228620` (base `tn14` at `650f712c`) · All 9 upstream CI checks `SUCCESS`
- **Live Fleet Check:** Our running TN14 nodes (`kaspad 2.3.0-tn14.1`) do **not** yet include PR #1233.
- **Tooling & Environment:** Isolated local Rust build, unit/policy tests, and release benchmarks run by **Grok Bot** on Linux (x86_64, `CARGO_PROFILE_RELEASE_LTO=false`, `nice -n 10`); independent read-only adversarial cross-audit run by **Grok Build CLI** on our 3-year-old desktop gaming PC (Windows 11 Pro, Rust `1.97.1`).
- **Certainty Labels:** **A** = measured directly in local tests/benchmarks on exact commits; **B** = derived from audited source invariants; **C** = operational recommendation.

---

## 1. Executive Summary & Verdict

- **Overall Verdict:** **`PASS_WITH_CAVEATS`** (consensus-identical, closes a major nonstandard `OpSigHash` CPU DoS vector, safe to merge upstream).
- **Consensus Correctness (B + A):** **0 divergences** across `7,056 / 7,056` bit-for-bit checks covering v0 and v1 transactions, `CovenantBinding` outputs, Schnorr and ECDSA sighash paths, all 6 valid `SigHashType` values, and both `SigHashReusedValuesUnsync` and concurrent rayon `SigHashReusedValuesSync`. Invalid/reserved `SigHashType` bytes return `None` from `cache_index()` and bypass caching; `OpSigHash` (`crypto/txscript/src/opcodes/mod.rs:1592`) also rejects invalid bytes via `SigHashType::from_u8` before calling `calc_schnorr_signature_hash`.
- **Throughput / DoS Impact (A):**
  - On PR #1233's block-sized `sighash_density` benchmark (3-sample medians on our Linux host while sharing CPU at `nice -n 10` with our active TN14 CPU miner):
    - `single_tx_max_calls` (249,776 `OpSigHash` calls): **`4,966.36 ms` → `29.31 ms` (`169.4×` faster)**
    - `large_spk_fixed` (10 KB locking script, 216,262 calls): **`6,256.04 ms` → `38.48 ms` (`162.6×` faster)**
    - `large_spk_six_flags` (10 KB locking script, 159,608 calls): **`5,355.33 ms` → `33.56 ms` (`159.6×` faster)**
    - `block_max_calls` (373,389 calls across 4,620 inputs): **`598.06 ms` → `45.09 ms` (`13.3×` faster)**
  - On our targeted sighash microbenchmarks (11-sample medians, hash-only without secp256k1 verification):
    - 10 KB locking script repeated 5,000×: **`538.84 ms` → `0.045 ms` (`12,033×` faster)**
    - Standard P2SH 3-of-5 multisig (100 inputs × 3 sigs): **`220.16 µs` → `81.50 µs` (`2.70×` faster)**
    - TN14 v1 covenant-style workload (16 inputs, 2 KB spk, `SIGHASH_ALL` + `SIGHASH_SINGLE` × 20): **`23.84 ms` → `4.00 ms` (`5.97×` faster)**
  - **Honest-path non-repeated overhead (A):**
    - 1-input single-sig P2PK (`Unsync`, 1,000 txs): **`1,985.27 µs` → `2,097.72 µs` (`+5.66%`, ~`+112 ns/tx`)**, as `SigHashReusedValuesUnsync` grows from `165 B` to `376 B` (`+211 B` inline `SmallVec` on stack).
    - 1,000-input single-sig non-repeated tx (`Sync`, parallel, hash-only): `SigHashReusedValuesSync::with_input_count(1000)` allocates `1,000 × 6 × 36 B = 216 KB` of `OnceLock<Hash>` on the heap, increasing hash-only runtime from `4.81 ms` (base) to `7.13 ms` (`new()`) / `11.13 ms` (`with_input_count(1000)` under shared CPU load). In real full transaction validation, secp256k1 signature verification dominates, so a few microseconds per input is minor relative to total validation cost.
- **No Security Vulnerability Found:** No cache-key collision, torn `Hash`, consensus split, or production deadlock was found. No private advisory is warranted.

---

## 2. Production Code Audit & Panic Sweep (B)

Production files modified in PR #1233:
- `consensus/core/src/hashing/sighash.rs` (`+144/-7`)
- `consensus/core/src/hashing/sighash_type.rs` (`+5/-1`)
- `consensus/src/processes/transaction_validator/tx_validation_in_utxo_context.rs` (`+1/-1`)
- `crypto/txscript/src/lib.rs` (`+1/-1`)
- `mining/src/mempool/check_transaction_standard.rs` (`+50/-0`, policy test for standard benchmark workloads)

### Cache-Key Completeness & Invariants
1. **Exact `SigHashType` byte matching:** `ALLOWED_SIG_HASH_TYPES_VALUES` covers all 6 valid flags (`0x01, 0x02, 0x04, 0x81, 0x82, 0x84`). `cache_index()` matches the exact byte `self.0`, never masked bits; invalid/reserved bytes return `None` and bypass the cache.
2. **All preimage fields frozen inside the cached closure:** `tx.version`, `previous_outputs_hash`, `sequences_hash`, v0 `sig_op_counts_hash` & per-input `sig_op_count`, `previous_outpoint`, spent `script_public_key` & `amount`, `sequence`, `outputs_hash` (including `SIGHASH_SINGLE` per-input output / `ZERO_HASH` and v1 `CovenantBinding`), `lock_time`, `subnetwork_id`, `gas`, `payload_hash`, and raw `hash_type.to_u8()` are all computed inside `calc_schnorr_signature_hash_uncached`.
3. **ECDSA path:** `calc_ecdsa_signature_hash` reuses the cached Schnorr digest and then applies `TransactionSigningHashECDSA` (one 32-byte Blake2b pass) without polluting or colliding with the Schnorr slot.
4. **Signing safety:** `signature_script` is excluded from the sighash preimage, so filling signature scripts in place during signing (`consensus/core/src/sign.rs`, `wallet/core/src/account/pskb.rs`) remains valid.
5. **Concurrency (`OnceLock` / `ArcSwapOption`):** Each `(input_index, flag)` slot is an independent `OnceLock<Hash>`; concurrent workers on distinct inputs never block each other, and the closure never re-enters `schnorr_signature_hash`.

### Defensive Hygiene Finding (Verified Non-Consensus)
- At `sighash.rs:141` (`Unsync`) and `sighash.rs:201` (`Sync`), `*inputs[input_index][flag].get_or_init(set)` uses unchecked indexing on `inputs[input_index]`.
- Because `OnceCell::get_or_init` / `OnceLock::get_or_init` latch the first `input_count` (`sighash.rs:64-66, 140, 200`), calling `SigHashReusedValuesSync::with_input_count(1)` followed by `input_index = 2` **panics** (verified via `catch_unwind`).
- **Not reachable in consensus validation:** `check_scripts` (`tx_validation_in_utxo_context.rs:185-190`) creates a fresh cache per immutable transaction with `tx.inputs().len()` and only iterates `0..tx.inputs().len()`.
- **Suggested hardening:** Add `debug_assert_eq!(inputs.len(), input_count)` and fall back safely with `let Some(slot) = inputs.get(input_index) else { return set(); };`.

---

## 3. Unit Tests, Policy Tests & Benchmarks (A)

### Automated Test Suite (PR #1233 commit `25070115`)
| Crate / Target | Result |
|---|---|
| `cargo test -p kaspa-consensus-core --lib hashing::sighash` | **4 passed, 0 failed** |
| `cargo test -p kaspa-txscript --lib` | **176 passed, 0 failed, 3 ignored** |
| `cargo test -p kaspa-mining --lib sighash_pricing_workloads_pass_standardness_and_mempool_limits` | **1 passed, 0 failed** (all 23 standard workloads pass TN14 mempool standardness & limits) |
| Custom bit-for-bit equivalence harness (v0/v1, covenants, Schnorr/ECDSA, all 6 valid flags, Unsync + rayon Sync) | **7,056 / 7,056 exact matches, 0 mismatches** |

### Block-Sized `sighash_density` Benchmark (Linux host, 3-sample medians, `nice -n 10`)
*(Note: run at `nice -n 10` while our 8-thread TN14 CPU miner remained running at default priority, so absolute ms are higher than an idle CPU; both baseline and patched ran under the same conditions, substituting only `sighash.rs` and `sighash_type.rs`.)*

| Workload | Tx Ver | Txs / Inputs | `OpSigHash` Calls | Base TN14 Median (ms) | PR #1233 Median (ms) | Speedup |
|---|---:|---:|---:|---:|---:|---:|
| `single_tx_max_calls` | 1 | 1 / 1,000 | 249,776 | 4,966.36 | 29.31 | **169.4×** |
| `large_spk_fixed` | 1 | 1 / 44 | 216,262 | 6,256.04 | 38.48 | **162.6×** |
| `large_spk_six_flags` | 1 | 1 / 46 | 159,608 | 5,355.33 | 33.56 | **159.6×** |
| `legacy_prime_six` | 0 | 5 / 4,798 | 371,483 | 1,292.79 | 65.78 | **19.7×** |
| `legacy_six_flags` | 0 | 5 / 4,798 | 285,566 | 832.02 | 58.08 | **14.3×** |
| `block_max_calls` | 1 | 5 / 4,620 | 373,389 | 598.06 | 45.09 | **13.3×** |
| `legacy_block_max_calls` | 0 | 5 / 4,798 | 381,081 | 954.09 | 79.47 | **12.0×** |
| `block_prime_six` | 1 | 5 / 4,620 | 361,649 | 577.83 | 61.66 | **9.4×** |
| `block_four_flags` | 1 | 5 / 4,620 | 307,140 | 412.94 | 53.49 | **7.7×** |
| `block_six_flags` | 1 | 5 / 4,620 | 276,160 | 310.05 | 74.81 | **4.1×** |

### Targeted Sighash Microbenchmarks (Linux host, 11-sample medians, hash-only)

| Workload | Base TN14 (`µs`) | PR #1233 (`µs`) | Delta / Speedup |
|---|---:|---:|---:|
| W1: 10 KB locking script, 5,000 repeated calls (`Unsync`) | 538,836.81 | 44.78 | **12,033× faster** |
| W2: Standard P2SH 3-of-5 multisig (100 in × 3 sigs, `Unsync`) | 220.16 | 81.50 | **2.70× faster (-63.0%)** |
| W4: TN14 v1 covenant (16 in, 2 KB spk, `ALL`+`SINGLE` × 20, parallel `Sync`) | 23,838.65 | 3,995.49 | **5.97× faster (-83.2%)** |
| W3a: Single-sig non-repeated P2PK (1,000 txs × 1 in, `Unsync`) | 1,985.27 | 2,097.72 | **+5.66% (+112 ns/tx)** |
| W3b: Single-sig non-repeated (1 tx × 1,000 in, parallel `Sync`, `new()`) | 4,811.63 | 7,130.18 | **+48.19% (hash-only)** |

### Improvement Prototype Evaluation
We prototyped a zero-allocation per-input stack cache (`PerInputLocalCache`, `[Cell<Option<Hash>>; 6]` = `198 B` on each rayon worker's stack, delegating the 5 tx-wide hashes to shared `SigHashReusedValuesSync`), which cut the 1,000-input non-repeated parallel microbench from **`11,133.57 µs`** (`with_input_count(1000)`) to **`8,054.02 µs`** (**`-27.7%`**) with `96/96` bit-for-bit equality. However, as Grok Build's cross-audit noted, an engine-local cache does not cover direct `calc_*` library callers (wallets/tests), adds strict per-input lifetime invariants, and saves only a few microseconds per input compared to secp256k1 verification. We therefore do **not** recommend blocking PR #1233 on that refactor.

---

## 4. Independent Adversarial Cross-Audit (Grok Build CLI)

An independent read-only adversarial review was executed by local **Grok Build CLI** on our 3-year-old desktop gaming PC against the staged PR #1233 diff, `sighash.rs`, `sighash_type.rs`, `tx_validation_in_utxo_context.rs`, and our findings brief.

- **Verdict:** **`PASS_WITH_CAVEATS`**
- **Key confirmations & pushbacks incorporated above:**
  - Confirmed consensus identity across all 6 allowed sighash types, v0/v1, `CovenantBinding`, ECDSA, `SIGHASH_SINGLE`, payload/subnetwork/gas/lock_time, spent UTXOs, `signature_script` signing safety, and `OnceLock`/`ArcSwapOption` concurrency.
  - Independently verified exact type sizes on Rust `1.97.1` (`Unsync`: `165 B → 376 B`; `OnceLock<Hash>`: `36 B`, align `4`; `1,000 × 6 × 36 B = 216,000 B`).
  - Caught our initial line-number typo on the unchecked index sites (corrected to **lines 141 and 201**) and recommended pairing `inputs.get(input_index)` with `debug_assert_eq!(inputs.len(), input_count)`.
  - Recommended keeping `ALLOWED_SIG_HASH_TYPES_VALUES.iter().position(...)` as a single source of truth rather than duplicating into a manual `match`.
  - Confirmed `PerInputLocalCache` is sound only under strict per-input invariants and is not worth blocking PR #1233.

---

## 5. Operational Recommendation for Our TN14 Fleet (C)

1. **Keep stock `v2.3.0-tn14.1` on our live TN14 nodes until PR #1233 merges upstream.** PR #1233 is strictly a performance/DoS-hardening optimization with zero consensus change; keeping stock binaries avoids private-fork drift during our active 3-host endurance runs.
2. **Include `OpSigHash` repeated-call stress cases in our local TN14 test suite** once PR #1233 merges (or in an isolated local node binary if we specifically test high-density `OpSigHash` covenant scripts before merge).
3. **Optional upstream review note (if desired):** PR #1233 is ready to merge; the only tiny hygiene suggestion is defensive bounds checking (`debug_assert_eq!` + `.get(input_index)`) on `sighash.rs:141, 201`.
