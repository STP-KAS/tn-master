# Mini public TN14 field, Merkle, and Blake2s round, 28 December 2026

> **Disclaimer:** Experimental. We are just trying this. See [`DISCLAIMER.md`](../DISCLAIMER.md). Public Testnet-14 only. tKAS has no value. This is not a mainnet result and not advice. **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

- **When:** 28 December 2026, about 11:00–11:21 Europe/Brussels (UTC+1).
- **Where:** the Mini PC, local Grok Build. The public TN14 node and its miner were already running and were left running. They were not restarted or reconfigured.
- **Binary:** the already-running `kaspad 2.3.0-tn14.1`. Source read was `kaspanet/rusty-kaspa` branch `tn14` at `546fd3cd` (PR #1233 is in that commit). The running binary was not rebuilt, so byte-identity with that commit is not claimed.
- **Wallet:** one new isolated sender, funded once from an idle testnet output that no other live sender was spending. The mining address was not spent.
- **What this page is not:** it does not repeat the morning's one-of-each public broadcast ([baseline](2026-12-28-tn14-quhash-pq-opcodes-baseline.md)), the Mini closed IBD ([closed devnet](2026-12-28-tn14-closed-devnet-ibd-pruning.md)), or the desk closed multi-rail ([desk](2026-12-28-tn14-desk-closed-multirail.md)). No advisory was opened. Nothing was sent upstream.
- **Certainty:** **A** = measured on the public node from this host. **B** = read from the `tn14` tree or from the byte model checked against the published baseline. **C** = judgement. Desk cross-audit of these new spends is still open. This page is not a final verdict.

## What was broadcast (A)

Nine P2SH families, each built from an upstream `script_tests_pq.json` success vector or from a Blake2s-then-Merkle combination of two of those vectors. The lock is an ordinary version-1 pay-to-pubkey spend into the script hash. The spend is version 1, with the compute budget below, and pays `mass * 100` sompi, which is the relay floor of 100 sompi per gram when `mass` is the value returned by the WASM SDK `2.3.0-tn14.1` mass helper.

Each family was accepted and the spend output came back to the sender twice: once in a logged round of one spend per family, and once when a second output of the same script (see the harness miss below) was spent on its own. An earlier unlogged round had already returned one coin per family before the log writer was fixed. Those three passes agree on accept/confirm. The mass and fee below are from the logged spends.

| Family | Budget committed | Signature script | SDK mass | Fee (sompi) | Logged round | Second output |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| M31 add | 2 | 51 B | 811 | 81,100 | confirmed | confirmed |
| M31 sub | 2 | 51 B | 811 | 81,100 | confirmed | confirmed |
| M31 inverse (`2 * 2^30 = 1`) | 2 | 51 B | 811 | 81,100 | confirmed | confirmed |
| QM31 inverse | 2 | 87 B | 847 | 84,700 | confirmed | confirmed |
| Field switch (M31, then GF(7^2), then M31) | 8 | 109 B | 1,469 | 146,900 | confirmed | confirmed |
| Blake2s of `abc` (RFC 7693 vector) | 1 | 40 B | 700 | 70,000 | confirmed | confirmed |
| Merkle fold, repeated hash, no siblings | 1 | 74 B | 734 | 73,400 | confirmed | confirmed |
| Merkle fold, one branch | 1 | 138 B | 798 | 79,800 | confirmed | confirmed |
| Blake2s, then one Merkle-fold step | 1 | 46 B | 706 | 70,600 | confirmed | confirmed |

The node did not return the script units actually consumed. The budgets above were enough for these vectors: every spend was accepted. They are not a claim that a smaller budget would fail. The desk log already recorded a different M31 spend, at compute budget 1, at compute mass 746. Our M31 rows use budget 2 and a different script, so 811 is expected and is not a disagreement with 746.

Poll latency, from submit until the spend output was visible. The poll was 200 ms in the logged round and 100 ms in the second-output round. The mempool was empty, so each batch landed in one chain block and the percentiles sit on one poll bucket. That is an empty-mempool observation, not a loaded one.

| Round | Accepted | Confirmed | p50 | p95 | p99 | max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Logged, one per family | 9 | 9 | 419 ms | 425 ms | 425 ms | 425 ms |
| Second output, one per family | 9 | 9 | 673 ms | 681 ms | 681 ms | 681 ms |

Lock confirmations in the logged round were 416–441 ms for eight families and 1,047 ms for the Blake2s-then-Merkle lock. Virtual DAA moved from 2,542,528 to 2,542,546 across that round. The second-output spends all showed accepting DAA 2,543,264. After that round `getInfo` reported mempool size 0. The public node stayed up. Its working set stayed near 3.5 GB. Free disk stayed near 200 GB, above the 15 GB floor.

## Harness miss (A)

The second copy of each family was locked to the same script hash as the first, because the redeem script did not carry a unique tag. The follow-up spend selected one UTXO per address and then built the same transaction again for the other job. The node rejected the duplicate with "already in the mempool". That is the duplicate check, not a script failure. The other output was still unspent and confirmed when submitted once, which is the second row in the table above.

A first repair put the tag only in the signature script and a shared `OpDrop` in the redeem. The script hash did not change, so the two copies still shared an address. Nine spends confirmed (p50 229 ms) and the other nine outputs confirmed on a later submit (p50 227 ms, accepting DAA 2,546,984, mempool 0). The tag is now a dropped push at the front of each redeem script, so each copy has its own script hash.

## Unique-address pair (A)

Two copies of each family, each with its own dropped tag, from the same isolated sender. No new funding. 18 locks accepted on 18 addresses, 18 spends accepted, 18 spends confirmed, mempool 0 before and after. All 18 spends show accepting DAA 2,547,083. Virtual DAA moved from 2,547,071 to 2,547,083. The poll was 100 ms, and the 333–348 ms band is one poll bucket on an empty mempool. This is still one chain block, not a loaded rate.

The extra 5 bytes are the tag push plus `OpDrop`. Fee stays `mass * 100` sompi. The mass is 5 above the untagged row in the first table.

| Family | Copies | Signature script | SDK mass | Fee (sompi) |
| --- | ---: | ---: | ---: | ---: |
| M31 add | 2 | 56 B | 816 | 81,600 |
| M31 sub | 2 | 56 B | 816 | 81,600 |
| M31 inverse | 2 | 56 B | 816 | 81,600 |
| QM31 inverse | 2 | 92 B | 852 | 85,200 |
| Field switch | 2 | 114 B | 1,474 | 147,400 |
| Blake2s of `abc` | 2 | 45 B | 705 | 70,500 |
| Merkle fold, repeated hash | 2 | 79 B | 739 | 73,900 |
| Merkle fold, one branch | 2 | 143 B | 803 | 80,300 |
| Blake2s, then one Merkle-fold step | 2 | 51 B | 711 | 71,100 |

Latency for these 18 spends: p50 338 ms, p95 348 ms, p99 348 ms, max 348 ms.

## QuHash read (A)

At the start of the round the public node was synced, header version 3, and `getInfo` mempool size was 0. The sink header and the pruning-point header were both version 3. `getFeeEstimate` was 100 sompi/gram on every bucket.

While the separate Mini closed pair was still up, one read-only query to each node returned the same virtual DAA (7,655), the same retained block count (1,176), the same sink header version (3), and the same sink and pruning-point commitments. That matches the checkpoint already logged by that closed run. The listeners were gone by 11:15. This campaign did not stop them and did not start a replacement devnet.

## Twelve SPHINCS+ sets, from source (B)

The WASM SDK still has opcode constants and `ScriptBuilder.addOp`, and still has no SPHINCS+ or WOTS+C signer and no sighash export. This host has no Rust toolchain. A live signature for `Sha2_128f` and the other sets was not produced here. The table is the source charge in `sphincs_plus.rs` plus the byte model that reproduces the published `Sha2_128s` row exactly: signature script 7,897 B, estimated size 8,097 B, compute mass 15,057, transient mass 32,388, minimum relay 3,238,800 sompi, budget 66.

Budget is `checked_covering_script_units`: subtract the 9,999 free units, then divide by 10,000 rounding up. Compute mass is estimated size, plus 360 for one standard 34-byte script public key at 10 grams per byte, plus 100 grams per budget unit. Transient mass is 4 per byte. The relay fee is the larger of compute and transient, times 100 sompi. Storage mass depends on the amounts and is omitted. Live spends also charge bytes pushed by `OpSigHash` and `OpSphincs`. On `Sha2_128s` the published engine total is 661,140, which is still inside budget 66, so the extra does not move the row.

| Set | Opcode units | Budget | Signature | Est. size | Compute | Transient | Min relay (sompi) | Binds on |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Sha2_128s | 661,000 | 66 | 7,856 B | 8,097 B | 15,057 | 32,388 | 3,238,800 | transient |
| Shake128s | 2,602,000 | 260 | 7,856 B | 8,097 B | 34,457 | 32,388 | 3,445,700 | compute |
| Sha2_128f | 1,694,000 | 169 | 17,088 B | 17,329 B | 34,589 | 69,316 | 6,931,600 | transient |
| Shake128f | 7,559,000 | 755 | 17,088 B | 17,329 B | 93,189 | 69,316 | 9,318,900 | compute |
| Sha2_192s | 1,049,000 | 104 | 16,224 B | 16,481 B | 27,241 | 65,924 | 6,592,400 | transient |
| Shake192s | 3,620,000 | 362 | 16,224 B | 16,481 B | 53,041 | 65,924 | 6,592,400 | transient |
| Sha2_192f | 2,603,000 | 260 | 35,664 B | 35,921 B | 62,281 | 143,684 | 14,368,400 | transient |
| Shake192f | 8,723,000 | 872 | 35,664 B | 35,921 B | 123,481 | 143,684 | 14,368,400 | transient |
| Sha2_256s | 1,508,000 | 150 | 29,792 B | 30,065 B | 45,425 | 120,260 | 12,026,000 | transient |
| Shake256s | 5,050,000 | 505 | 29,792 B | 30,065 B | 80,925 | 120,260 | 12,026,000 | transient |
| Sha2_256f | 2,820,000 | 282 | 49,856 B | 50,129 B | 78,689 | 200,516 | 20,051,600 | transient |
| Shake256f | 8,910,000 | 891 | 49,856 B | 50,129 B | 139,589 | 200,516 | 20,051,600 | transient |

Signature lengths are the FIPS 205 sizes. Two sets, `Shake128s` and `Shake128f`, come out compute-bound because the signature stays small while the opcode charge does not. The other ten, including the published `Sha2_128s` spend, come out transient-bound. That split is a model result until those two sets are signed and broadcast.

## PR #1233, read only (B)

The cache added in `546fd3cd` stores one schnorr sighash per allowed type inside one script engine. `SigHashType::from_u8` allows six values, so the cache cannot grow past six entries. It is cleared at the start of every script, including the step from the signature script into the redeem script. `OpSigHash` and `OpCheckSig` share it. `OpSphincs` does not: it verifies the 32-byte hash that `OpSigHash` already pushed.

This host did not run `cargo test`. The desk log of the same morning reports `cargo test -p kaspa-txscript --lib` on this commit: 177 passed, 0 failed, 3 ignored, including the sighash-cache tests. No denial-of-service input was built or sent.

## What is still open

- A live signature for the eleven SPHINCS+ sets other than the morning's `Sha2_128s`, and a second WOTS+C spend from this sender. Both need a signer this SDK does not ship.
- A public burst large enough that confirmation is not a single empty-mempool block. The pair above is 18 spends in one chain block. That does not support a rate claim.
- Desk cross-audit of the nine redeem scripts and the mass table above.
- A new closed devnet was not started. Free RAM was about 1.6–2.5 GB while the other closed pair and the public node were up.

Same-day pages: [baseline](2026-12-28-tn14-quhash-pq-opcodes-baseline.md), [Mini closed IBD](2026-12-28-tn14-closed-devnet-ibd-pruning.md), [desk closed multi-rail](2026-12-28-tn14-desk-closed-multirail.md). The short copy for the testing repo is [STP-KAS/tn14-quhash-pq-testing](https://github.com/STP-KAS/tn14-quhash-pq-testing).
