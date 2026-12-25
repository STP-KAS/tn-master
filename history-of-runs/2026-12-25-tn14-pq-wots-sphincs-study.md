# TN14 `pq` study of `OpWotsC` and `OpSphincs`, 25 December 2026 (cross-log, not a TN10 run)

> [tn-master](../README.md) · [history of runs](README.md) · **Experimental.** This page records a study that ran on an isolated local Testnet-14 (`pq`) node on loopback. It did not run on TN10, and no TN10 node, miner or wallet took part. tKAS has no value.

The full record is in [STP-KAS/kaspa-ots-note](https://github.com/STP-KAS/kaspa-ots-note): Findings 29–40 in its `FINDINGS.md`, passes under `attempts/2026-12-25/`. This page keeps the reasoning and the notes a future TN10 or TN14 PQ test needs.

## What was studied

`kaspanet/rusty-kaspa` branch `pq`, commit `e5fdb3e5a7ae90f9714c782063118f5945769014`: PR #1201 adds `OpWotsC` (`0xdd`, WOTS+C, 1,728-byte signature, 139,000 script units), and PR #1199 adds `OpSphincs` (`0xdb`, SLH-DSA / SPHINCS+, 12 FIPS 205 parameter sets, flat 200,000 units) and `OpSigHash` (`0xdc`). Both are gated by `pq_activation`. A read-only `git fetch origin pq` on 25 December 2026 at 09:09 Brussels time showed `origin/pq` still at `e5fdb3e5`.

Commits in `kaspa-ots-note`:

| Wave | Passes | Findings | Commit |
| --- | --- | --- | --- |
| 1 | 1–4 | 29–32 | [`c96a633`](https://github.com/STP-KAS/kaspa-ots-note/commit/c96a63338e0e14ea247389395802f8dc506f4f1b) |
| 2 | 5–8 | 33–36 | [`cf5c618`](https://github.com/STP-KAS/kaspa-ots-note/commit/cf5c61813bd507653a17a16062dbe25f78a6dec9) |
| 3 | 9–10 | 37–38 | [`f579f30`](https://github.com/STP-KAS/kaspa-ots-note/commit/f579f3020809edc3c58f6091d622f29b0361f3b4) |
| 4 | 11–12 | 39–40 | [`e1e7832`](https://github.com/STP-KAS/kaspa-ots-note/commit/e1e783292a4eeb22dd9bf782ac532dade44060f0) |
| 5 | 13–14 | 41–42 | [`a1c5d9b`](https://github.com/STP-KAS/kaspa-ots-note/commit/a1c5d9b86a36b1da97f8ecba9519c865420d3374) (repricing patch proof-of-fix + 94 B hybrid vault) |
| 6 | 15–16 | 43–44 | [`5f3ae23`](https://github.com/STP-KAS/kaspa-ots-note/commit/5f3ae23498c1febbcfac97e716ad3dd2fb6cfcff) (live PR #1214 12-set verification + 56k `slh-dsa 0.2.0` audit) |
| 7 | 17–18 | 45–46 | [`775dc75`](https://github.com/STP-KAS/kaspa-ots-note/commit/775dc750c4141c77222bf86ed235c8e89be6ff9e) (`OpSigHash` 348.85 ms consensus DoS + `OpWotsC` 54k fuzz + mempool audit) |
| archive | harness + raw logs | — | [`bd1f71c`](https://github.com/STP-KAS/kaspa-ots-note/commit/bd1f71cf0627518fe0c9fd6980159d1705932229) ([harness](https://github.com/STP-KAS/kaspa-ots-note/tree/main/sim/wots-c-study), [logs](https://github.com/STP-KAS/kaspa-ots-note/tree/main/attempts/2026-12-25/logs)) |

## Reasoning, in the order it was built

1. **Correctness and pricing of `OpWotsC`.** The opcode verifies, charges 139,001 script units for one check, and is rejected as an invalid opcode while PQ opcodes are off. The 139,000-unit price matches measured verification cost.
2. **One-time keys stay one-time.** Reuse across seeds and forgery attempts behaved as WOTS+C intends; a vault that reused one key across hops was forgeable. Key rotation is still the whole security of a vault.
3. **Covenant vaults and KIP-0009.** A 54-byte `OpWotsC` covenant vault ran 20 hops. The hop that left a 0.01 tKAS continuation failed on storage mass (`3,973,947 > 500,000`). On the live TN14 node the same 0.01 KAS continuation was rejected by the mempool with `transaction storage mass of 3996991 is larger than max allowed size of 500000`. A vault needs a close or sweep path before that cliff.
4. **Honest blocks are transient-bound.** At 10 BPS a block has a 100 ms validation budget. Honest PQ blocks are capped by transient mass (`1,000,000`), so they carry few large signatures and validate well inside 100 ms.
5. **Adversarial blocks are compute-bound, and one input is serial.** A miner can put many checks in one P2SH input by repeating one signature with `OpDup`/`Op3Dup`. The mempool limit `MAX_STANDARD_P2SH_SIG_OPS = 15` does not apply to a miner-crafted block: on live TN14 a 16-`OpWotsC` spend was rejected by the mempool and accepted by consensus (`report=Success`).
6. **`OpWotsC` holds; flat-priced `OpSphincs` does not.** Worst-case 1-input `OpWotsC` (352 checks) took 25.01 ms in the VM and 27.64 ms on live `kaspad`. Across the 12 `OpSphincs` sets, 10 of 12 exceeded 100 ms in the VM adversarial blocks. On live `kaspad`, 1-input blocks took 582.22 ms (`Shake128f`), 705.23 ms (`Shake256f`) and 750.00 ms (`Shake192f`, 7.50× the budget); `Sha2_128s` took 55.87 ms.
7. **Splitting across inputs uses more cores.** Live `Shake128f` fell from 582.22 ms in one input to 74.56 ms across 8 transactions (5.65× per check). `Shake192f` fell from 3.83 to 1.26 ms per check across 6 transactions (3.05×). Consensus parallelizes across inputs and runs one input on one core.
8. **Sustained bursts.** Over 25 consecutive blocks, 1-input `Shake192f` sustained 1.33 BPS, fell 16.36 s behind a 10-BPS clock, and held one core (peak CPU 109.9%, peak RSS 190.4 MB). Adversarial and honest `OpWotsC` sustained 36.58 and 46.50 BPS with no lag (peak RSS 190.9 and 214.3 MB).
9. **Mempool to template.** Live TN14 admitted 400 honest `OpWotsC` transactions at 2,740.9 tx/s and packed 126 per block; `Sha2_128s` packed 30 per block and `Shake128f` 14 per block.

These are measurements on one 8-core Linux host and one isolated node. They are not a TN10 result and not an upstream report. No issue, pull request or comment was opened on `kaspanet/rusty-kaspa`.

10. **Local per-set `OpSphincs` repricing proof-of-fix (Pass 13, Finding 41).** Replacing flat `200,000` units with per-set `script_units()` (`420k` `Sha2_128s` to `6.24M` `Shake256f`; 161/161 `kaspa-txscript` tests) in an isolated worktree caused live patched TN14 `kaspad` to reject the old 196-check `Shake192f` block (`Reject(BlockInvalid)`), dropped worst-case 1-input latency from **750.00 ms to 31.91 ms (23.5×)**, restored the 25-block `Shake192f` burst from **1.33 BPS to 31.37 BPS (+0.00 s lag, 153.6 MB RSS)**, and kept **8 of 12** sets at zero honest-capacity loss. Saved as a local research prototype only.
11. **94-byte Hybrid PQ Covenant Vault on stock TN14 (Pass 14, Finding 42).** On unmodified `e5fdb3e5`, an `OP_IF` (`OpWotsC` fast-path, 118 txs/block) / `OP_ELSE` (stateless `OpSphincs` `Sha2_128s` recovery, 30 txs/block) P2SH vault fits in **94 bytes** (+40 B over Pass 4's pure-`OpWotsC` vault, 75.2× smaller than KOC2). Confirmed live across 3 fast hops (`20 -> 14.98 -> 9.96 -> 4.94 tKAS`), 4 live mempool rejections, and a Branch-2 recovery sweep (`4.89 tKAS`), removing the WOTS+C key-reuse cliff after crashes or 10-BPS DAG races.

12. **Merged upstream PR #1214 (`045eb46a`) closes the 10-BPS `OpSphincs` break across all 12 sets (Pass 15, Finding 43).** Wild timing — Ori merged PR #1214 (https://github.com/kaspanet/rusty-kaspa/pull/1214) into pq at 10:51 CET right after our morning check, replacing the exact flat 200,000 OpSphincs charge we just proved breaks 10-BPS. Chronological record: our independent commits landed at `00:25:29 CET` (`cf5c618`), `00:53:21 CET` (`f579f30`), and `09:36:00 CET` (`e1e7832`); PR #1214 was posted at `10:06 CET` and merged at `10:50:41 CET` (`045eb46a`). Ori's per-tag charges (`661k` `Sha2_128s` to `8.91M` `Shake256f`) are `1.43×–1.86×` tighter than our Pass 13 prototype; on live rebuilt TN14 `kaspad` (`162/162` tests), the old 196-check `Shake192f` block is rejected (`Reject(BlockInvalid)`), all 12 sets validate in **18.45–26.40 ms p50** (3.8×–5.4× below 100 ms), and a 25-block burst on the slowest set (`Shake256f`, 5 checks/blk) sustains **34.31 BPS** (+0.00 s lag, 162.0 MB RSS, 0 disqualified blocks).
13. **RustCrypto `slh-dsa 0.2.0` maturity & safety audit (Pass 16, Finding 44).** Static & dynamic audit of `slh-dsa 0.2.0` + `sphincs_plus.rs`: **0** `unsafe` blocks, **0** panics and **0** unexpected acceptances across **56,204** adversarial `TxScriptEngine` cases (including 12×12 cross-set isolation `12/12` + `132/132`, 8-thread determinism `800/800`, and 11,000 49 KB `Shake256f` payloads with RSS `10.0 -> 10.1 MB`, VmHWM `15.91 MB`). Under PR #1214, malformed pubkeys/sigs pay the full script-unit charge *before* `verify()`. Verdict: zero-FFI pure-Rust `slh-dsa` beats OpenSSL for consensus determinism and memory safety on TN14; pre-1.0 `0.2.0` status, lack of formal third-party audit, and pure-Rust SHAKE speed remain the items to track before mainnet.

14. **Live consensus 10-BPS break in `OpSigHash` (`0xdc`) on `pq` HEAD `045eb46a` (Pass 17, Finding 45).** `OpSigHash` (`crypto/txscript/src/opcodes/mod.rs:1532`) charges 0 extra script units while `outputs_hash()` for `SIG_HASH_SINGLE` and `input.1.script_public_key` are uncached (`sighash.rs:197, 265`). On live isolated TN14 `kaspad` (`045eb46a`, 0 disqualified blocks), 70,000 `OpSigHash(SIG_HASH_SINGLE)` calls in a 1-input P2SH block validated in **176.75 ms p50** (1.5 KB output SPK, single `44 tKAS` coinbase) and **348.85 ms p50** (4.0 KB output SPK, ~`350 tKAS`, `2.87 BPS`; extrapolates to `~760 ms` at `10 KB`). `OpWotsC` passed **54,368** adversarial fuzz cases with **0 panics**; `OpBlake3`/`OpSHA256`/`OpBlake3WithKey` stayed `6.39–15.96 ms p50`; mixed PQ stayed `26.61 ms p50`. Fix: cache the 6 per-input `SigHashType` digests and/or price `OpSigHash` via `HashOpcodePricing::Blake2b`.
15. **`ComputeBudget` griefing, invalid-sig mempool CPU burn & asymmetries (Pass 18, Finding 46).** Off-by-1 `ComputeBudget` boundaries enforce cleanly; a 246 B Schnorr tx declaring `ComputeBudget(4950)` (`99.1%` of block compute mass) is admitted and packed by `get_block_template` at `0.50 tKAS` (`100 sompi/mass`); invalid-at-end 5-check `Shake192f`/`Shake256f` txs burn **22.51–22.76 ms** unbilled CPU per `submit_transaction` with **no rejection cache** (`99.7%–139.6% CPU` under flood); `p2sh_sig_scanner` does not count `OpSigHash` (`P2SH_OpSigHash_1000x` accepted by both mempool and consensus).

## Checklist and gotchas for future TN10/TN14 PQ tests

- **Isolation.** Run PQ tests on a separate node with its own data directory and loopback ports (the study used `28110` gRPC, `28210` Borsh, `28310` JSON, `28111` P2P) and flags `--testnet --netsuffix=14 --enable-unsynced-mining --nodnsseed --disable-upnp --utxoindex`. Record the PID and stop only that PID. Do not touch TN10 nodes, miners or wallets.
- **`pq_activation` boundary.** PQ opcodes are invalid before activation. Confirm the network and activation state before reading a rejection as a script failure.
- **Committed storage mass.** Miner-crafted transactions submitted inside a block must set the exact KIP-0009 storage mass, or the block is disqualified from the virtual chain while the RPC still reports success. Check the node log for `disqualified from virtual chain`.
- **Funding.** TN14 coinbase is 44 tKAS, `coinbase_maturity = 1000`, minimum relay fee 100 sompi/mass. Confirm every fan-out transaction before spending its outputs. Watch block storage mass for 1-in/2-out spends of small outputs.
- **Timeouts.** The gRPC client default timeout is 5 s. Sequential bursts fit; a burst of sibling blocks on one tip hit `RPC request timeout`. Use at least 60 s for sibling or longer bursts.
- **Watch item: `OpSphincs` repricing.** Flat 200,000 units across a 15× spread in verification time is the open question. The study's 25 ms-equivalent estimate runs from about 415,000 units (`Sha2_128s`) to about 6.24 million units (`Shake256f`). Recheck `origin/pq` before any new run.
- **Watch item: single-input serialization.** The worst case is one input with many checks, which no mempool sigop limit stops for a miner. Any future load test of PQ opcodes should include that shape, not only honest traffic.

---

## Wave 8 — `OpSigHash` 25-Block Burst, Proof-of-Fix Patch, Final Covenant/Stack Sweep & 8-Wave Wrap-Up (Passes 19–20, Findings 47–48)

- **Pass 19 (Finding 47 — `OpSigHash` `0xdc` 25-block sustained burst & proof-of-fix):**
  - **Before (unpatched `pq` HEAD `045eb46a`):** A 25-block live TN14 burst of `OpSigHash_P2SH_SINGLE_4000B_70k` (`C = 281,495`, 0 disqualified blocks, 0 panics) took **`8.721 s`** (**`2.87 BPS`**, `p50 = 347.39 ms`, `max = 361.38 ms`, **`+6.22 s`** lag over 25 blocks / **`+24.88 s`** per 100 blocks, `119.8%` CPU, `174.5 MB` RSS).
  - **Proof-of-fix patch (`opsighash-cache-and-pricing-045eb46a.patch`, `2 files, +86/-6 lines`):** Added a 6-slot per-input `sighash_cache: [Option<Hash>; 6]` to `TxScriptEngine` and Blake2b cache-miss pricing (`163/163` `kaspa-txscript` and `61/61` `kaspa-consensus-core` unit tests passing).
  - **After (live patched TN14 `kaspad`):** The exact same 25-block burst completed in **`0.248 s`** (**`100.62 BPS`**, `p50 = 9.69 ms`, `max = 11.95 ms`, **`+0.00 s`** lag, `39.9%` CPU — **35.1× faster**). Single-block p50s dropped to `9.67–11.19 ms`, and 6-flag cycling (`60,000` calls across all 6 valid `SigHashType`s) held at **`10.75 ms`** p50.
- **Pass 20 (Finding 48 — Final covenant & stack-memory sweep on `045eb46a`):**
  - Six worst-case single-input P2SH blocks (`C <= 500,000`, 0 disqualified blocks, 0 panics) all stayed well inside budget: `OpCat` 998 KB × 20 (**`3.57 ms`** p50, `+3.1 MB` RSS), `OpDup` 235 × 200 KB = 47 MB live stack (**`7.85 ms`** p50, `+51.8 MB` RSS with no leak), `OpTxOutputSpkSubstr` 4 KB × 9k (**`4.81 ms`** p50), `OpTxInputSpkSubstr` 35 B × 35k (**`10.36 ms`** p50), `OpTxOutputSpkSubstr` 0 B × 35k (**`9.00 ms`** p50), and `OpTxPayloadSubstr` 4 KB × 9k (**`4.21 ms`** p50).
- **8-Wave Final Summary (Passes 1–20, Findings 29–48 in `kaspa-ots-note`, commit [`49872c4`](https://github.com/STP-KAS/kaspa-ots-note/commit/49872c40bed441b4cbdd1a2ca1ae8d397b782cfa)):**
  - `OpWotsC` (`0xdd`): Safe (`27.64 ms` worst-case live block, `54,368` fuzz cases / `0` panics).
  - `OpSphincs` (`0xdb`): Flat-priced `750 ms` / `1.33 BPS` DoS on `e5fdb3e5` was fixed upstream in PR #1214 (`045eb46a`: `18.45–26.40 ms` across all 12 sets, `34.31 BPS` 25-block `Shake256f` burst; `slh-dsa 0.2.0` `0` `unsafe` / `0` panics across `56,204` fuzz cases).
  - `OpSigHash` (`0xdc`): Sole remaining live 10-BPS consensus CPU DoS on `045eb46a` (`347.39 ms` / `2.87 BPS` burst); local 86-line cache+pricing patch closes it completely (`9.69 ms` / `100.62 BPS`, `0.00 s` lag).
  - Remaining covenant, hash, and stack-memory opcodes (`OpBlake3`, `OpSHA256`, `OpCat`, `OpDup`, `OpTx*Substr`): All safe (`3.57–15.96 ms` live p50, bounded RSS).
  - Mempool hardening recommendation: Add a short-TTL invalid-txid rejection cache / per-peer invalid-PQ CPU limiter for `22.8 ms` unbilled invalid-`OpSphincs` submissions, and align `p2sh_sig_scanner` for `OpSigHash`.

---

## Waves 9–11 — QuHash audit on `pq` `2833a3d` (Passes 21–26, Findings 49–54)

Isolated loopback TN14 only. No TN10 node, miner or wallet took part.

Commits after `045eb46a`: `ecc77c8b` #1208, `b8461100` #1209, `09e0976b` #1210, `08c68625` #1211, `2833a3dd` #1207. HEAD `2833a3ddf6eae9031b932ecfd3f51c5a0765f375`.

- **Pass 21:** 111,500 in-process QuHash cases, 0 panics. Upstream QuHash tests passed.
- **Pass 22:** Unseeded identity hashing of `Hash384` is 4.83 ms on 100,000 honest keys, matching a seeded mix at 4.82 ms, but 2.74 ms vs 0.07 ms on 4,096 offline-ground colliding UTXO digests (41.1×). Current QuHash maps use SipHash or FoldHash and stayed at 0.27 ms and 0.09 ms on that set.
- **Pass 23:** 10,000-UTXO build p50 2.80 ms; 60-block churn p50 6.51 ms, 152.04 BPS, +0.00 s lag; sibling conflicts p50 1.79 ms; 25-block combined PQ burst p50 5.52 ms, 178.04 BPS. Second node matched the commitment. 0 disqualified blocks.
- **Pass 24:** 3 clean restarts and 3 mid-ingestion `SIGKILL` cycles reopened cleanly. Fresh replay matched commitment `18da0096…80f5` at DAA 1148.
- **Pass 25:** With test `pruning_depth = 200`, Node A passed two pruning-point moves. Normal sync and one IBD interrupted after headers-proof start both matched pruning-point QuHash `9aead7b7…02bb` and tip QuHash `009fd1b4…8138`.
- **Pass 26:** `OpSigHash` remains uncached on `2833a3d`. Local negative cache cut an exact invalid `Shake192f` repeat from 22.33 ms to 3.18 ms. A flood that changes `lock_time` stayed about 22.6–22.9 ms/tx.

No new QuHash consensus DoS or 10-BPS break was measured. Source: `kaspa-ots-note` [`439be3d`](https://github.com/STP-KAS/kaspa-ots-note/commit/439be3d0845af1053cb6a262b336608fcc2126da).
