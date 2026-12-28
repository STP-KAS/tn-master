# Closed devnet QuHash IBD and pruning, 28 December 2026

> **Disclaimer:** Experimental. We are just trying this. See [`DISCLAIMER.md`](../DISCLAIMER.md). This page is a closed local devnet study of the `v2.3.0-tn14.1` binary. It is not a public TN14 result, not a mainnet result, and not advice. tKAS has no value. **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

- **When:** 28 December 2026, 10:53–11:11 Europe/Brussels (UTC+1).
- **Where:** the Mini PC, two fresh local devnet processes, loopback only, `ram-scale` 0.6, sanity checks on. The public TN14 node and its miner were left running and were not restarted, reconfigured, or peered.
- **Binary:** `kaspad 2.3.0-tn14.1`. Source read was `kaspanet/rusty-kaspa` branch `tn14` at `546fd3cd` (PR #1233 is in that commit). The running binary was not rebuilt from that commit, so byte-identity is not claimed.
- **External noise:** 0. Both closed nodes had an empty DNS seed list, no outbound public peers, and a private appdir. Evidence A is the pair of nodes agreeing on chain fields.
- **Certainty:** **A** = measured on these two nodes. **B** = read from the `tn14` tree. **C** = judgement.

## What was asked, and what actually landed in blocks

The campaign asked for coinbase flow plus P2PK, covenants, SPHINCS+, WOTS+C, and finite-field operations across pruning epochs, then a from-scratch IBD at `ram-scale` 0.6 with exact QuHash `utxoCommitment` parity.

What the closed chain actually contained:

| Family | In closed blocks | Label |
| --- | --- | --- |
| Coinbase outputs (QuHash adds) | yes, the whole chain | A |
| P2PK spends | 21 ready mempool transactions, 1 input and 2 outputs each, included in the next template (22 transactions including the coinbase). Mempool then empty | A |
| Covenant binding on a P2PK-style output | 6 mempool transactions, included in the next template (7 including the coinbase). Two outputs carried a covenant binding | A |
| SPHINCS+, WOTS+C, finite-field opcodes, SilverScript families | not built here | — |

The local generator can sign P2PK and can set a covenant id. It cannot build SPHINCS+, WOTS+C, or field scripts. No Rust toolchain was installed: free RAM beside the public node stayed near 1.6–2.0 GB, and a compile was not worth the risk to that node. Those families are covered as source notes below. The same morning's public TN14 builder baseline already broadcast one field spend, one WOTS+C spend, and one SPHINCS+ `Sha2_128s` spend; see [that log](2026-12-28-tn14-quhash-pq-opcodes-baseline.md). This page does not repeat those public transactions.

## Profile

Stock devnet is not QuHash. Both nodes loaded the same non-mainnet override: PQ activation from genesis, skip proof-of-work (so this chain did not compete for hashrate), proof parameter `M = 64`, and a shortened block-distance triple of finality 432, pruning depth 1080, merge depth 36, coinbase maturity 100. Mass limits, `k`, parent cap, and mergeset cap stayed on the stock 10-blocks-per-second table.

That depth is a closed-devnet accelerator. It is not stock TN14, whose pruning depth is 1,080,000. `1080 mod 432 = 216`, and `124 < 216 < 308`, which is the relation the pruning-depth unit test asks for.

After the first IBD failed, the difficulty sample rate was set to 1 and the past-median sample rate to 20. The sampled window sizes stayed at the stock cardinalities (661 difficulty samples, 27 median samples). The reason is in the next section. Both nodes were wiped and the chain was rebuilt under that second profile. The parity numbers below are from the second profile only.

## Attempt 1, and why the IBD was rejected

From 10:53 the mining node accepted 4,600 blocks on top of one earlier block and moved the pruning point 8 times. Each move logged that the QuHash commitment was verified. The syncing node downloaded a headers proof (level 0 held 3,457 headers), processed 3,418 trusted blocks, and then stopped with `DAA window data has only 86 entries`.

Source (B): while a node still has genesis, a short difficulty window is legal and the bits stay at the genesis value until 150 samples exist. After a pruning-point proof, the walk stops at the origin hash instead of genesis, and the window heap must already be full. The full sampled window is `ceil(2641/4) = 661` entries. At sample rate 40 that span is 26,440 blocks. This chain's pruning point was only a few thousand blocks deep, so the trusted set held 86 samples. Stock TN14 does not prune until the chain is far past 26,440 blocks, so this rejection is a property of the shortened profile. It was not filed as an advisory and it was not sent upstream.

The second profile fills those 661 samples inside the first 661 blocks, which is before the first pruning point (the first sample that can become a pruning point sits near blue score 1,512).

## Parity (A)

Both nodes returned block version 3 at the pruning point and at the sink. The two `utxoCommitment` values are 32 bytes. They matched exactly at every checkpoint below. `blockCount` equalled `headerCount`. On this linear chain the retained body count was `virtual DAA score − pruning-point blue score + 1` every time it was checked. The sink's DAA score was the sink blue score minus 1, on both nodes.

| Checkpoint | Virtual DAA | Pruning-point blue | Retained blocks | How the second node got there |
| --- | --- | --- | --- | --- |
| After 4,600 accepts | 4,600 | 3,456 | 1,145 | fresh IBD, success |
| After 800 more accepts | 5,400 | 4,320 | 1,081 | relay while connected |
| Sampled during the funding mine | 5,800 | 4,320 | 1,481 | relay |
| | 6,200 | 4,752 | 1,449 | relay |
| | 6,600 | 5,184 | 1,417 | relay |
| | 7,000 | 5,616 | 1,385 | relay |
| | 7,400 | 6,048 | 1,353 | relay |
| After the funding mine, from the generator's view | 7,600 | 6,480 | 1,121 | relay |
| After the 21 P2PK spends were mined | 7,640 | 6,480 | 1,161 | relay |
| After the 6 covenant-binding spends, fresh IBD | 7,655 | 6,480 | 1,176 | from-scratch IBD, success |

The pruning point at each of those rows is the latest multiple of 432 whose blue score plus 1,080 is still at or under the tip. That is the rule this profile was built to follow, and the retained-count identity matched it at all ten rows.

The mining node logged 15 successful QuHash sanity verifications and no panic. Two of those verifications also appeared on the connected node when the pruning point moved under it.

A separate self-check: the attempt-1 pruning point at blue score 3,456 and the attempt-2 pruning point at the same blue score had different header hashes and the same commitment prefix. The coinbase sequence (same payee, same subsidy schedule, empty extra data) was the same, so the UTXO set was the same. The commitment followed the UTXO set.

## Interrupted IBD (A)

Two restarts of the syncing node, each from the datadir of a killed sync:

1. Killed while it was validating proof level 0. The restarted process finished IBD and matched DAA 5,400, pruning-point blue 4,320.
2. Killed once the log said the pruning-point SMT download had started. The log also recorded one warning: deleting consensus entry 1 failed because the directory was still open (a Windows sharing violation). The restarted process finished IBD, synced an SMT of 1 lane, and matched DAA 5,400, pruning-point blue 4,320.

The final from-scratch IBD, after the P2PK and covenant-binding spends, matched DAA 7,655 and pruning-point blue 6,480. Five loopback disconnect lines on the mining node line up with these intentional stops.

## Resources (A)

Free disk stayed near 200 GB, well above the 20 GB abort line. Free RAM stayed about 1.6–2.0 GB. The public node's working set stayed in a 3.6–4.1 GB band and its process was still the same one at the end.

| Moment | Closed mining node RSS | Closed syncing node RSS |
| --- | --- | --- |
| First block of the rebuilt chain | 33 MB | not started |
| DAA 4,600, just before the first successful IBD | 249 MB | — |
| After that IBD | 245 MB | 192 MB |
| End of the run, DAA 7,655 | 336 MB | 261 MB |

On-disk consensus data at the end was about 21 MB on the mining node (plus a sub-1 MB UTXO index) and about 25 MB on the syncing node. `getMetrics` at a quiet point (DAA 5,400) reported RSS of about 260 MB, one peer, and a process CPU sample of 0. The CPU sample is an idle instant, not a mine-time average. `storage_size_bytes` in that RPC is hardcoded to 0 in the source (B); the sizes above are from the filesystem.

## Rough edges

- `getInfo.mempoolSize` stayed 0 while `getMempoolEntries` returned 21 non-orphan transactions. The source updates that counter when a block is processed, and the comment calls it a recent sample for stats (B). Anyone watching only `getInfo` between blocks will under-count the pool. The live mismatch is A.
- `getInfo.isSynced` was false once mining paused. On devnet the peer requirement is waived. The remaining check is that the sink timestamp sits inside one quarter of the difficulty-window duration. At sample rate 1 that quarter is about 16.5 seconds, so a quiet node drops the flag quickly (B, consistent with the observation). Parity was decided from DAA, pruning point, sink, tip set, and both commitments.
- The Windows sharing violation while deleting a staging consensus directory did not change the commitment result. It is a cleanup rough edge on this OS.
- Startup on the first attempt logged a sync-rate warning at 0.44 against a 0.5 threshold, then a recovery at 0.63. No later sync-rate warning was recorded on the rebuilt chain.

## Source notes (B)

Read on `tn14` at `546fd3cd`. No exploit tests were added. `cargo test` was not run.

- **QuHash IBD.** A pruning-point header at block version 3 takes `sync_pruning_point_quhash`. The import opens a cursor against the pruning-point commitment, rejects a cursor that does not open that commitment, rejects out-of-order or conflicting UTXOs, and `finish` requires a complete queue, no open range, and an empty histogram before it installs the pruning point. That is the path the fresh IBDs exercised.
- **Sanity does not skip pruning.** `assert_quhash_commitment` returns false only when the process is shutting down. A true return still prunes. A mismatch panics before the prune. The full-queue scan is limited to devnet, simnet, and testnet suffix 14.
- **PR #1233 sighash cache.** `execute_script` clears the cache at the start of each script. `execute_inner` builds one engine per input and runs the signature script, the script public key, and any P2SH redeem script as separate `execute_script` calls. Inside one script the input index is fixed, so keying the cache by sighash type only is consistent. The existing unit test `test_sighash_opcode_caches_each_flag_per_script` is the regression for that. This agrees with the earlier [PR #1233 audit](2026-12-27-tn14-pr1233-sighash-cache-audit.md). It is not a new finding. The cache was not re-benchmarked here.
- **PQ and field mass.** `OpSphincs` charges `script_units()` before verify (`661,000` for `Sha2_128s` through `8,910,000` for `Shake256f`). `OpWotsC` tag 0 charges 139,000 before verify. Field add, sub, and mul charge `field.units()` before `apply`. A search of the tree found no invalid-transaction rejection cache. That gap was already known; it was not re-measured and no invalid PQ workload was submitted.
- **Mempool RPC.** `getMempoolEntry`, `getMempoolEntries`, and `getMempoolEntriesByAddresses` are unauthenticated and return the fee, the full transaction, and an orphan flag. The by-address call groups sending and receiving entries. `getInfo` also returns the node id. This is the usual RPC shape. The public Mini node already binds its RPC to loopback; that binding was not changed.

## What was not sent upstream

No new advisory was opened. Nothing was sent to `kaspanet/rusty-kaspa` or to GHSA triage. The IBD rejection is explained by the shortened difficulty window. The sighash cache, the missing rejection cache, and the mempool RPC shape were already on record. The Windows staging-delete warning and the stale `getInfo` mempool sample are logged here as rough edges.
