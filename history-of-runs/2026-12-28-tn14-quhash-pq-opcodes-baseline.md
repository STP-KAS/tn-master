# TN14 QuHash + PQ opcodes — clean builder baseline (2026-12-28)

> **Disclaimer:** Experimental. We are just trying this. See [`DISCLAIMER.md`](../DISCLAIMER.md). Testnet-14 (`TN14`) only; `tKAS` has no value; nothing here is a mainnet result or advice. **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

- **Date:** 2026-12-28, about 10:17–11:01 (Europe/Brussels, UTC+1)
- **Scope:** Clean builder testing of what upstream invited builders to try on TN14: the new QuHash UTXO commitment and the new post-quantum opcodes (SPHINCS+, WOTS+C, finite-field operations). Only normal-sized, valid transactions. No advisory exploit vectors were run.
- **Nodes:** our own public TN14 nodes on desk and Mini, both `kaspad 2.3.0-tn14.1`, both synced at cross-check time.
- **Source read:** `kaspanet/rusty-kaspa` `tn14` branch tip `546fd3cd` (includes PR #1233) and release tag `v2.3.0-tn14.1` (`e14645cb`). PQ opcode definitions are identical in both.
- **Certainty labels:** **A** = measured directly (live TN14 or local execution of the tn14.1 script engine); **B** = read from source; **C** = opinion.

## 1. Summary

- **QuHash (A):** every header read on both nodes has block version `3` (the PQ/QuHash version). `utxoCommitment` values were identical on desk and Mini for the same blocks, including pruning points and the three chain blocks that accepted our PQ spends.
- **PQ opcodes (A):** one finite-field (M31) P2SH spend, one WOTS+C P2SH spend and one SPHINCS+ (`Sha2_128s`) P2SH spend were broadcast on public TN14 from desk. All three were accepted by the mempool and confirmed in about `0.5–1.0 s`.
- **Verdict:** baseline only. This is **not** an at-scale result and **not** a final verdict for upstream. At-scale closed-devnet work is still in progress.

## 2. QuHash observations

| Check | Result | Label |
| --- | --- | --- |
| Header version on live TN14 | `3` on every header read | A |
| Same-block `utxoCommitment` desk vs Mini: recent sink, an earlier sink, two pruning points | identical in all 4 cases | A |
| Same-block `utxoCommitment` desk vs Mini: accepting chain blocks of the three PQ spends | identical in all 3 cases | A |
| Node still catching up | agreed on every block it already had; later blocks not yet present (expected during IBD) | A |
| `getBlock` on TN14 genesis | "some data is missing for block" on both nodes; consistent with pruning, not investigated further | A |
| TN14 genesis commitment in source | `EMPTY_QUHASH`; `BLOCK_VERSION_PQ = 3` | B |
| RPC/SDK naming | field is still named `utxoCommitment`, with no indication of the commitment scheme | B |
| Docs | upstream `docs/testnet14.md` does not mention QuHash | B |
| Open source notes | several `TODO(QuHash)` items remain (pruning scan cost, segmented pruning, MuHash migration) | B |

## 3. PQ opcode reference (source, B)

| Opcode | Byte | Pricing (script units) |
| --- | --- | --- |
| `OpSphincs` | `0xdb` | per parameter set: `661,000` (`Sha2_128s`) up to `8,910,000` (`Shake256f`); 12 sets |
| `OpSigHash` | `0xdc` | pushes the input sighash |
| `OpWotsC` | `0xdd` | `139,000`; tag `0` only; `1,728`-byte signature; `32`-byte public key |
| `OpBlake2s` | `0xe0` | per byte |
| `OpFieldAdd` / `OpFieldSub` / `OpFieldMul` | `0xe1` / `0xe2` / `0xe3` | formula in `crypto/txscript/src/field/pricing.rs` |
| `OpMerkleFold` | `0xe4` | per step |
| `OpFieldDefine` | `0xe5` | formula in `crypto/txscript/src/field/pricing.rs` |

Limits: max signature script `250,000` bytes, max script size `1,000,000` bytes, stack `244`. One compute-budget unit covers `10,000` script units, plus `9,999` free units per input.

## 4. Measured spends (A)

Local execution used the `v2.3.0-tn14.1` script engine. The WOTS+C signer was checked against the upstream test vectors (valid vector verifies, off-sum vector fails, wrong message fails).

| Spend | Script units | Compute budget | Signature | Signature script | Est. size | Compute mass | Transient mass | Storage mass | Min relay fee (sompi) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Finite field (M31 add/mul/sub checks) | `14,940` | `1` | none | `86 B` | `286 B` | `746` | `1,144` | `40` | `114,400` |
| WOTS+C + `OpSigHash` | `139,140` | `13` | `1,728 B` | `1,769 B` | `1,969 B` | `3,629` | `7,876` | `40` | `787,600` |
| SPHINCS+ `Sha2_128s` + `OpSigHash` | `661,140` | `66` | `7,856 B` | `7,897 B` | `8,097 B` | `15,057` | `32,388` | `15` | `3,238,800` |

Each spend paid `10,000,000` sompi (`0.1` tKAS), above its minimum relay fee. SPHINCS+ signing took about `7.5 s` in an unoptimised local build; that is not a benchmark.

## 5. Live public TN14 broadcast (A)

Flow: fund a dedicated isolated test address (30 tKAS) → lock into three P2SH outputs → spend each P2SH output back to the isolated address. Transaction ids are omitted here under the sanitization rule.

| Spend | Submitted (Brussels) | Mempool | Seen confirmed after | Accepting chain block DAA | Header version | Same accepting block + `utxoCommitment` on Mini |
| --- | --- | --- | --- | --- | --- | --- |
| Finite field | 10:56:05 | accepted, fee `10,000,000` sompi | `1,015 ms` | `2,532,258` | `3` | yes |
| WOTS+C | 10:56:10 | accepted, fee `10,000,000` sompi | `520 ms` | `2,532,290` | `3` | yes |
| SPHINCS+ `Sha2_128s` | 10:56:15 | accepted, fee `10,000,000` sompi | `511 ms` | `2,532,329` | `3` | yes |

"Seen confirmed" is the time from submission until the spend output appeared in the isolated address UTXO set, polled every `500 ms`, so it is an upper bound. The earlier funding and lock transactions were each seen confirmed in about `1.0 s`.

## 6. Builder ergonomics

- The WASM SDK `2.3.0-tn14.1` exposes the new opcode constants and `ScriptBuilder.addOp`, but has no SPHINCS+ / WOTS+C key generation or signing helpers and no sighash export for external signers. A small Rust helper was needed.
- `crypto/txscript/test-data/script_tests_pq.json` has field, Merkle-fold and Blake2s vectors, but no valid SPHINCS+ or WOTS+C spend vectors.
- The upstream TN14 guide points builders to the script tests rather than an end-to-end lock/sign/spend example.

## 7. Not done yet

- No at-scale PQ bursts, no larger SPHINCS+ parameter sets, no QM31 scripts, no `OpMerkleFold`/`OpBlake2s` combinations on public TN14.
- Closed-devnet at-scale campaigns by local Grok Build were still running at 11:00 Brussels; their results are not included here.
- PR #1233 was not re-verified in this run.

