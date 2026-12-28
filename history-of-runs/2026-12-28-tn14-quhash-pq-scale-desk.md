# Desk closed QuHash and PQ catalog, 28 December 2026

> **Disclaimer:** Experimental. We are just trying this. See [`DISCLAIMER.md`](../DISCLAIMER.md). This page is a closed local study of the `v2.3.0-tn14.1` binary. It is not a public TN14 rate, not a mainnet result, and not advice. tKAS has no value. **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

- **When:** 28 December 2026, about 11:40–12:06 Europe/Brussels (UTC+1). The offline pricing finished at 11:40. The closed nodes ran from 11:42 through about 12:03. The two `cargo test` commands finished at 12:05 and 12:06, after those nodes were stopped.
- **Where:** the desk, local Grok Build, on Windows. Three fresh closed chains, one after another, loopback only. The public TN14 node, its miner, and the other local service that was already up were left running. They were not restarted, reconfigured, or peered.
- **Binary:** the already-installed `kaspad 2.3.0-tn14.1` (release tag `e14645cb`). SHA-256 prefix of that executable: `6D46A659FE459240`. It was not rebuilt. The signer was compiled against `kaspanet/rusty-kaspa` branch `tn14` at `546fd3cd`, which contains PR #1233. Byte-identity between that commit and the running process is not claimed.
- **Helper:** a local Rust signer. SHA-256 prefixes, archived in full locally: pricing and redeem scripts `1584EE3F30B17BEB`, driver `B4E0AB5B7C5FDD1D`, WOTS+C signer `715FE42BDD71670F`. The helper is not published. It reads a local key file.
- **Wallet:** one new isolated sender for this closed chain. It does not overlap the morning public sender, the Mini public sender, or the mining address of the public node.
- **External noise:** 0. During the burst the mining node had no peers. On the third chain each closed node had exactly one peer, the other closed node.
- **Separate from the other same-day pages:** the morning public one-of-each broadcast is [the baseline](2026-12-28-tn14-quhash-pq-opcodes-baseline.md). The Mini public field, Merkle, and Blake2s round is [the Mini public page](2026-12-28-tn14-quhash-pq-scale-mini.md). The Mini closed IBD, including the sample-rate repair that then matched after pruning, is [the Mini closed page](2026-12-28-tn14-closed-devnet-ibd-pruning.md). The earlier desk closed multi-rail (10:53–11:13, a different override) is [the desk multi-rail page](2026-12-28-tn14-desk-closed-multirail.md). This page does not repeat those transactions.
- **Certainty:** **A** = measured on these closed nodes, or by the test commands below. **B** = read from the `tn14` tree. **C** = judgement. A second host has not yet read this chain. This page is not a final verdict.

## Profile

Stock devnet does not activate QuHash. Each closed node loaded the same non-mainnet override: target time 100 ms, GHOSTDAG `k` 124, 16 parents, mergeset cap 248, merge depth 600, finality depth 1,500, pruning depth 4,000, coinbase maturity 200, past-median sample rate 100, difficulty sample rate 40. PQ activation was left at its testnet-14 default, so headers are version 3. Proof-of-work stayed on. One mining thread produced the blocks. Mass limits stayed at compute 500,000, storage 500,000, transient 1,000,000.

The pruning depth is a closed-chain accelerator. Stock TN14 pruning depth is 1,080,000. The first chain used the stock difficulty-window cardinality (661 samples, minimum 150, median window 27). The second and third chains added `difficulty_window_size` 16, `min_difficulty_window_size` 8, and `past_median_time_window_size` 8. The sample rates stayed at 40 and 100. That cardinality change is discussed with the IBD results below. It is not the sample-rate repair already logged on the Mini PC.

## Offline success path (A)

The script engine at `546fd3cd` priced 19 families on the success path. SPHINCS+ and WOTS+C were signed for the sighash of the template, and the engine had to return success. A failed verify would have pushed an empty false and come out one script unit low. The WOTS+C signer matched the upstream vectors before any of these rows were priced (valid vector verifies, off-sum vector fails, wrong message fails).

The template is one input of 50,000,000 sompi and one output of 49,000,000 sompi back to the same P2SH. Estimated size is transient mass divided by 4. Storage mass on this template is 408 for every row, because the amounts are the same. The fee mass is the larger of compute mass and the transient mass after the mempool cofactor of 0.5. The minimum relay in this table is that fee mass times 100 sompi. The morning baseline column for the three overlapping families is the larger of compute and the raw transient, times 100, on a different output script. Keep the two tables apart. A difference of about 11 grams on `Sha2_128s` against the morning row is this template, not a second measurement of that public spend.

Script units for M31, WOTS+C, and SPHINCS+ `Sha2_128s` match the morning baseline exactly: 14,940, 139,140, and 661,140. The engine total for each signature opcode is the source charge plus 140 (32-byte public key), 172 (48-byte), or 204 (64-byte).

| Family | Script units | Budget | Signature | Sigscript | Est. size | Compute | Transient | Fee mass | Min relay (sompi) | Binds on |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| M31 field | 14,940 | 1 | none | 86 B | 287 B | 757 | 1,148 | 757 | 75,700 | compute |
| QM31 field | 23,445 | 2 | none | 194 B | 395 B | 965 | 1,580 | 965 | 96,500 | compute |
| Field switch | 33,736 | 3 | none | 109 B | 310 B | 980 | 1,240 | 980 | 98,000 | compute |
| Blake2s | 216 | 0 | none | 50 B | 251 B | 621 | 1,004 | 621 | 62,100 | compute |
| Merkle fold | 1,176 | 0 | none | 107 B | 308 B | 678 | 1,232 | 678 | 67,800 | compute |
| Blake2s then Merkle | 1,359 | 0 | none | 157 B | 358 B | 728 | 1,432 | 728 | 72,800 | compute |
| WOTS+C | 139,140 | 13 | 1,728 B | 1,769 B | 1,970 B | 3,640 | 7,880 | 3,940 | 394,000 | normalized transient |
| SPHINCS+ Sha2_128s | 661,140 | 66 | 7,856 B | 7,897 B | 8,098 B | 15,068 | 32,392 | 16,196 | 1,619,600 | normalized transient |
| SPHINCS+ Shake128s | 2,602,140 | 260 | 7,856 B | 7,897 B | 8,098 B | 34,468 | 32,392 | 34,468 | 3,446,800 | compute |
| SPHINCS+ Sha2_128f | 1,694,140 | 169 | 17,088 B | 17,129 B | 17,330 B | 34,600 | 69,320 | 34,660 | 3,466,000 | normalized transient |
| SPHINCS+ Shake128f | 7,559,140 | 755 | 17,088 B | 17,129 B | 17,330 B | 93,200 | 69,320 | 93,200 | 9,320,000 | compute |
| SPHINCS+ Sha2_192s | 1,049,172 | 104 | 16,224 B | 16,281 B | 16,482 B | 27,252 | 65,928 | 32,964 | 3,296,400 | normalized transient |
| SPHINCS+ Shake192s | 3,620,172 | 362 | 16,224 B | 16,281 B | 16,482 B | 53,052 | 65,928 | 53,052 | 5,305,200 | compute |
| SPHINCS+ Sha2_192f | 2,603,172 | 260 | 35,664 B | 35,721 B | 35,922 B | 62,292 | 143,688 | 71,844 | 7,184,400 | normalized transient |
| SPHINCS+ Shake192f | 8,723,172 | 872 | 35,664 B | 35,721 B | 35,922 B | 123,492 | 143,688 | 123,492 | 12,349,200 | compute |
| SPHINCS+ Sha2_256s | 1,508,204 | 150 | 29,792 B | 29,865 B | 30,066 B | 45,436 | 120,264 | 60,132 | 6,013,200 | normalized transient |
| SPHINCS+ Shake256s | 5,050,204 | 505 | 29,792 B | 29,865 B | 30,066 B | 80,936 | 120,264 | 80,936 | 8,093,600 | compute |
| SPHINCS+ Sha2_256f | 2,820,204 | 282 | 49,856 B | 49,929 B | 50,130 B | 78,700 | 200,520 | 100,260 | 10,026,000 | normalized transient |
| SPHINCS+ Shake256f | 8,910,204 | 891 | 49,856 B | 49,929 B | 50,130 B | 139,600 | 200,520 | 139,600 | 13,960,000 | compute |

The measure command took 6,508 ms, including the WOTS+C vector check, key generation, and the twelve SPHINCS+ signatures.

The Mini public page prices the twelve SPHINCS+ sets from source, on a byte model that reproduces the morning `Sha2_128s` row, and compares compute with the raw transient. Under that model `Shake128s` and `Shake128f` are compute-bound and the other ten are transient-bound. Signature lengths and opcode units agree with this table. After the mempool cofactor of 0.5, all six Shake sets in this template are compute-bound, and all six SHA2 sets are bound by the normalized transient (`Sha2_128f` by 60 grams). `Shake192s` and `Shake256s` are the sets where the two accountings pick different sides. Both numbers are in the tables. Neither replaces the other.

The field switch is the engine vector that defines M31, multiplies in that field, defines GF(7^2), multiplies there, then defines M31 again. Blake2s hashes one fixed leaf. The Merkle row is one fold of two siblings. The combined row checks the Blake2s digest and then one Merkle step.

## Lock, then one spend of each family (A)

A first lock that tried to pay every output from one coinbase was rejected. Its storage mass was 196,178,450, above the 500,000 limit. That transaction was not accepted. The repair uses a 50,000,000 sompi minimum on each locked output and packs outputs so the estimated storage mass stays under 250,000, then checks the mass calculator and refuses the batch above 450,000. Each of the three chains then submitted 22 batches, 259 outputs, maximum storage mass 240,036. The mempool drained.

Each family was then spent once, back to the isolated sender, at a fee of twice the template minimum relay above. Submitted means the node acknowledged the transaction. Accepted means the spend output appeared in the UTXO index. The poll interval is about 400 ms, so each latency below is an upper bound and lands on one or two poll steps. Units, budget, and fee were the same on all three chains. Rejected was 0 every time.

| Family | Units | Budget | Fee (sompi) | Chain 1 (ms) | Chain 2 (ms) | Chain 3 (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| M31 field | 14,940 | 1 | 151,400 | 411 | 408 | 415 |
| QM31 field | 23,445 | 2 | 193,000 | 811 | 409 | 405 |
| Field switch | 33,736 | 3 | 196,000 | 405 | 406 | 406 |
| Blake2s | 216 | 0 | 124,200 | 406 | 405 | 409 |
| Merkle fold | 1,176 | 0 | 135,600 | 405 | 416 | 417 |
| Blake2s then Merkle | 1,359 | 0 | 145,600 | 402 | 405 | 407 |
| WOTS+C | 139,140 | 13 | 788,000 | 406 | 402 | 403 |
| SPHINCS+ Sha2_128s | 661,140 | 66 | 3,239,200 | 821 | 403 | 824 |
| SPHINCS+ Shake128s | 2,602,140 | 260 | 6,893,600 | 416 | 404 | 412 |
| SPHINCS+ Sha2_128f | 1,694,140 | 169 | 6,932,000 | 406 | 819 | 410 |
| SPHINCS+ Shake128f | 7,559,140 | 755 | 18,640,000 | 811 | 412 | 404 |
| SPHINCS+ Sha2_192s | 1,049,172 | 104 | 6,592,800 | 402 | 406 | 808 |
| SPHINCS+ Shake192s | 3,620,172 | 362 | 10,610,400 | 405 | 414 | 415 |
| SPHINCS+ Sha2_192f | 2,603,172 | 260 | 14,368,800 | 411 | 416 | 824 |
| SPHINCS+ Shake192f | 8,723,172 | 872 | 24,698,400 | 402 | 816 | 402 |
| SPHINCS+ Sha2_256s | 1,508,204 | 150 | 12,026,400 | 410 | 411 | 415 |
| SPHINCS+ Shake256s | 5,050,204 | 505 | 16,187,200 | 403 | 411 | 812 |
| SPHINCS+ Sha2_256f | 2,820,204 | 282 | 20,052,000 | 403 | 409 | 417 |
| SPHINCS+ Shake256f | 8,910,204 | 891 | 27,920,000 | 416 | 403 | 407 |

Chain 1 used the stock window. Chains 2 and 3 used the shortened window. Each chain: 19 submitted, 19 accepted, 0 rejected. The node does not return script units. The unit column is the local engine count on the transaction the node then accepted, and it matches the offline success path on every row. The catalog did not re-print compute, transient, or storage mass of the live P2PK-change spend. The accepted fee is the live fee.

## Burst on chain 1 (A)

After the first catalog, 240 spends were signed ahead of submission and then submitted in one loop. The mix in each group of 20 was 15 M31, 3 WOTS+C, 1 QM31, and 1 SPHINCS+ `Sha2_128s`. Preparation took 3,138 ms and is outside the window below. At the start the mempool was empty and the virtual DAA score was 4,617. The mining node had no peers.

| Count | Value |
| --- | ---: |
| Prepared | 240 |
| Submitted | 240 |
| Rejected | 0 |
| Mined | 240 |
| Window | 41.222 s |
| Own-fleet submitted tx/s | 5.82 |
| Own-fleet mined tx/s | 5.82 |

The rate counts only this sender's spends, on this closed node, over the 41.222 s the burst command recorded. Submitted and mined are equal because nothing was rejected and every spend had been mined when the command finished. It is one closed chain with an empty mempool at the start and no second participant. It is not a public TN14 rate.

Inclusion latency is the accepting-block header time minus the submit time. All 240 spends matched an accepting block. Those spends sat in 218 accepting blocks. All 218 headers were version 3.

| | ms |
| --- | ---: |
| min | 9 |
| p50 | 135 |
| p95 | 362 |
| p99 | 528 |
| max | 531 |

Mined by family: M31 180, QM31 12, WOTS+C 36, SPHINCS+ `Sha2_128s` 12.

Just after the burst the same node reported virtual DAA 5,183, 5,183 blocks, and 5,183 headers. A later snapshot, after the pruning point had moved, reported virtual DAA 6,056, 4,557 blocks, and 4,557 headers, still with an empty mempool. Seven headers sampled from the pruning point, the sink, and the chain tail were all version 3. Their DAA scores were 1,499, 4,045, 4,046, 4,047, 4,049, 4,050, and 5,934. The sample is sorted by header hash, so those scores are not in chain order and are not labelled by role here.

The burst attribution is the mining node matching its own submissions to accepting blocks. The second node had already disconnected on the headers-proof error below, so this burst does not have a second-node intersection.

## QuHash pair, before pruning (A)

The third chain started both nodes from empty directories, with the second node connected before the pruning point moved. About 20 seconds in, both nodes were synced, UTXO index on, one peer each, mempool empty, virtual DAA 367, 367 blocks, 367 headers.

The lock and the 19 catalog spends then ran on that chain. The sample after those spends held 6 headers: genesis (version 0, DAA 0) and five version-3 headers at DAA 667, 669, 670, 671, and 672. The second node returned the same version, the same DAA score, and the same commitment for all 6. The commitment values are omitted here. Both nodes then reported synced, one peer, mempool empty, virtual DAA 674, 674 blocks, and 674 headers.

That match is a chain that still retained every block. It is the pair check for a chain that already contained the 19 catalog spends. It is not an IBD from a pruning-point proof.

## Two headers-proof IBD attempts (A)

Both attempts are the same class of stop already logged on the Mini PC, where the first IBD reported 86 entries against a 661-sample window. Source (B): once the walk starts from a pruning-point proof, the difficulty window has to be full when the walk reaches the proof origin. A short chain that is still on genesis may keep a short window. Stock TN14 does not prune until the chain is far past a full window, so this stop belongs to the shortened profile.

1. Chain 1, stock window, difficulty sample rate 40. At 11:49:51 the syncing node finished the headers proof and stopped with `DAA window data has only 37 entries`, then disconnected. The mining node had just moved its pruning point. Seven sampled headers on that chain were version 3, as listed above.
2. Chain 2, window cardinality 16 / minimum 8 / median 8, same sample rate 40. The mining node was at virtual DAA 5,572 with 4,073 blocks and an empty mempool when the syncing node was started from an empty directory. At 12:00:42 the syncing node stopped with `DAA window data has only 7 entries` and disconnected. It stayed at DAA 0 and 0 blocks.

Shrinking the cardinality left the trusted set short of the new minimum. The sample-rate repair from the Mini closed page (difficulty sample rate 1, past-median sample rate 20, stock cardinalities) was not applied on this desk. Post-prune IBD parity was not achieved on this run.

No advisory was opened. Nothing was sent upstream. The stop is explained by the profile.

## PR #1233, defensive checks only (A for the test commands, B for the patch)

Read on `tn14` at `546fd3cd`. The cache stores the final signature hash for an input and a sighash type inside one script. Consensus hashing is unchanged. The same count was already reported by the desk multi-rail page. This run executed it again, after the closed nodes were stopped:

- `cargo test -p kaspa-txscript --lib`: 177 passed, 0 failed, 3 ignored, 1.72 s.
- `cargo test -p kaspa-mining --lib sighash_pricing_workloads_pass_standardness_and_mempool_limits`: 1 passed, 0 failed, 52 other tests filtered out by that name, 0.72 s.

The density benchmark was not run. No dense `OpSigHash` transaction was built or submitted. The release binary that mined these chains predates the cache. The spends still verify on it because the hash the opcode returns is the same hash.

## What this run leaves open

- A second host has not read these closed chains. Mini cross-audit of this page is open.
- The nine Mini public redeem scripts are a different set. This run does not close the desk cross-audit of that page.
- Post-prune IBD with the sample-rate profile was not part of this page. The later closed chain that used it is [the sample-rate follow-up](2026-12-28-tn14-quhash-pq-scale-desk-rate.md).
- No new public TN14 transaction was broadcast. The morning baseline remains the public one-of-each record. The submit path used here refuses a node that has a non-loopback peer, so the public node was not a target.
- Free disk on this host stayed above 50 GB, above the 15 GB floor. The public node and its miner were still the same processes at the end.

Same-day pages: [baseline](2026-12-28-tn14-quhash-pq-opcodes-baseline.md), [Mini public round](2026-12-28-tn14-quhash-pq-scale-mini.md), [Mini closed IBD](2026-12-28-tn14-closed-devnet-ibd-pruning.md), [desk multi-rail](2026-12-28-tn14-desk-closed-multirail.md). The short copy is in [STP-KAS/tn14-quhash-pq-testing](https://github.com/STP-KAS/tn14-quhash-pq-testing).
