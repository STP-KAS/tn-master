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

## Checklist and gotchas for future TN10/TN14 PQ tests

- **Isolation.** Run PQ tests on a separate node with its own data directory and loopback ports (the study used `28110` gRPC, `28210` Borsh, `28310` JSON, `28111` P2P) and flags `--testnet --netsuffix=14 --enable-unsynced-mining --nodnsseed --disable-upnp --utxoindex`. Record the PID and stop only that PID. Do not touch TN10 nodes, miners or wallets.
- **`pq_activation` boundary.** PQ opcodes are invalid before activation. Confirm the network and activation state before reading a rejection as a script failure.
- **Committed storage mass.** Miner-crafted transactions submitted inside a block must set the exact KIP-0009 storage mass, or the block is disqualified from the virtual chain while the RPC still reports success. Check the node log for `disqualified from virtual chain`.
- **Funding.** TN14 coinbase is 44 tKAS, `coinbase_maturity = 1000`, minimum relay fee 100 sompi/mass. Confirm every fan-out transaction before spending its outputs. Watch block storage mass for 1-in/2-out spends of small outputs.
- **Timeouts.** The gRPC client default timeout is 5 s. Sequential bursts fit; a burst of sibling blocks on one tip hit `RPC request timeout`. Use at least 60 s for sibling or longer bursts.
- **Watch item: `OpSphincs` repricing.** Flat 200,000 units across a 15× spread in verification time is the open question. The study's 25 ms-equivalent estimate runs from about 415,000 units (`Sha2_128s`) to about 6.24 million units (`Shake256f`). Recheck `origin/pq` before any new run.
- **Watch item: single-input serialization.** The worst case is one input with many checks, which no mempool sigop limit stops for a miner. Any future load test of PQ opcodes should include that shape, not only honest traffic.
