# Desk closed devnet, multi-rail and full-block fee order, 28 December 2026

> **Disclaimer:** Experimental. We are just trying this. See [`DISCLAIMER.md`](../DISCLAIMER.md). This page is a closed local devnet study of the `v2.3.0-tn14.1` binary. It is not a public TN14 result, not a mainnet result, and not advice. tKAS has no value. **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

- **When:** 28 December 2026, 10:53–11:13 Europe/Brussels (UTC+1).
- **Where:** the desk, two fresh local devnet processes, loopback only, `ram-scale` 0.25, sanity checks on. The public TN14 node, its miner, and the other local service that was already up were left running. They were not restarted, reconfigured, or peered.
- **Binary:** `kaspad 2.3.0-tn14.1`. `cargo test -p kaspa-txscript --lib` was run on `kaspanet/rusty-kaspa` branch `tn14` at `546fd3cd`, which contains PR #1233. The running binary is the release tag and was not rebuilt, so the test result is about that source tree, not about the bytes in the running process.
- **External noise:** 0 during the burst (the mining node had no peers). During the later pair check each closed node had exactly one peer, the other closed node. No public peer was added.
- **Separate from the Mini PC run:** that closed devnet is logged in [2026-12-28-tn14-closed-devnet-ibd-pruning.md](2026-12-28-tn14-closed-devnet-ibd-pruning.md). Different machine, different override, different DAA. Keep the two tables apart. The same morning's public broadcast of one field spend, one WOTS+C spend, and one SPHINCS+ spend is [2026-12-28-tn14-quhash-pq-opcodes-baseline.md](2026-12-28-tn14-quhash-pq-opcodes-baseline.md). This page does not repeat those public transactions.
- **Certainty:** **A** = measured on these desk nodes or by the test command below. **B** = read from the `tn14` tree. **C** = judgement.

## Profile

Stock devnet does not activate QuHash. Both desk nodes loaded the same override: PQ activation from genesis (header version 3), skip proof-of-work, GHOSTDAG `k` 124, 16 parents, mergeset cap 248, target time 100 ms, past-median and difficulty sample rates 1, merge depth 64, finality depth 128, pruning depth 400, coinbase maturity 40. Mass limits stayed at compute 500,000, storage 500,000, transient 1,000,000.

This is a closed-devnet accelerator so a pruning transition fits in the run. It is not stock TN14 pruning distance (1,080,000). Skip-proof-of-work changes how fast templates are produced. It does not change mass accounting or the UTXO commitment. Confirmation times below are local template cycles, not public TN14 times.

## Families in the 20-second burst (A)

Eight isolated P2PK lanes, one higher-fee canary lane, one ArgentTicket create plus transfer hops, and one finite-field create/spend were submitted together while the mining node built templates. Peers stayed 0. Submitted means the client handed the transaction to RPC. RPC-accepted means the node took it into the mempool. Chain-accepted below is what the UTXO index, or the virtual-chain wait for the covenant, showed before the poll stopped.

| Family | Submitted | RPC-accepted | Seen confirmed in the poll | Poll latency p50 / p90 / p95 / p99 / max |
| --- | ---: | ---: | ---: | --- |
| P2PK | 620 | 620 | 611 | 204 / 216 / 216 / 218 / 232 ms |
| Canary (higher fee) | 23 | 23 | 23 | 203 / 206 / 212 / 215 / 215 ms |
| Covenant create + transfers | 1 + 12 | 1 + 12 | 13 | 264 / 266 / 267 / 267 / 267 ms |
| Field create | 1 | 1 | (the lock was spent later) | — |
| Field spend, compute budget 1000 | 1 | 0 | 0 | — |

The field spend was rejected as non-standard: fee 2,000,000 sompi against a required 10,064,600 sompi for compute mass 100,646. That mass is the budget that was declared (1,000 budget units × 100 grams) plus the small base of the script, not the minimum the script needs. A later spend of the same redeem script at compute budget 1 and fee 1,000,000 sompi was RPC-accepted and the spend output appeared in the UTXO index. The accepting block carried that spend at compute mass **746**. That matches the engine row in the same-day public baseline. The budget-1000 rejection was a fee floor, not a script failure.

Nine of the 620 P2PK submissions were not in the UTXO index when the poll stopped. They are not counted as confirmed. A post-run virtual-chain walk that started from the original pruning point failed because that header no longer had a retention root. That walk is void. It is not a count of zero chain accepts.

The first fee sample in the burst put 4 low-fee and 4 high-fee payments in one template of 9 transactions. The block was not full, so both tiers fit. That sample does not show fee order.

## Full block, fee order (A)

After the burst, 340 low-fee and 50 high-fee 1-input 1-output P2PK spends were funded from mature coinbase outputs and then submitted with the low fee first. Low fee 500,000 sompi, high fee 5,000,000 sompi, same computed mass 1,624, so the high fee is 10× the low fee. Both sit above the 100 sompi/gram relay floor (a plain 1,624-mass payment needs 162,400 sompi). All 390 spends were RPC-accepted.

The next template held 308 transactions, 307 of them non-coinbase. Their compute masses summed to 498,568, which is 307 × 1,624. The compute limit is 500,000, so 1,432 grams remained, short of another 1,624-mass payment. The block was full.

| | Low fee, submitted first | High fee, submitted second |
| --- | ---: | ---: |
| RPC-accepted | 340 | 50 |
| In that block | 257 | 50 |
| Left in the mempool | 83 | 0 |

50 + 257 = 307. Arrival order would have filled the block with the first 307 low-fee spends and left every high-fee spend out. The template did the opposite: every high-fee spend, and only 257 low-fee spends. Two older mempool transactions at compute mass 9,864 were also still present (392 entries before the template, 85 after: 83 low-fee leftovers + those 2). They could not fit in the 1,432-gram residual. They are not part of the fee comparison.

`getInfo.mempoolSize` read 2 while the entry list held 392, then read 85 once the pool was idle and the entry list also held 85. On `tn14` at `546fd3cd` that field is a sample updated for stats, not a live count (B). The same lag is already logged on the Mini PC page. An earlier call that set both mempool filters the wrong way asked for orphans only and returned 0 while the transaction pool was full. That was a client mistake. The corrected call (transaction pool, orphans excluded) matched the inclusion arithmetic.

## QuHash, pruning, and the second node (A)

Header version stayed 3. Every commitment checked was 32 bytes and not all zeros. Two samples in the mixed-family window were at virtual DAA 767 and 1,023. During that window the mining node logged 7 pruning-point QuHash sanity verifications and no failures. Stored block count fell while virtual DAA rose, which is pruning removing history. One observed step in that window went from 527 retained blocks to 401 while virtual DAA kept rising. At the burst result the retained count was 494 and virtual DAA was 1,517. A recount script that compared the pruning-point hash only between batches reported 2 moves. The log is the count to keep: 7 in that window. The seven proof-size steps are in the revision section below.

A second loopback node then synced from the first. Its log recorded a headers-proof rebuild, an SMT import of 2 lanes, a UTXO-set import, and a completed IBD, with no error line. Immediately after that IBD, `getInfo.isSynced` was false on both nodes while virtual DAA, sink, pruning point, and both commitments already matched. After 180 further coinbase blocks, both nodes reported synced, virtual DAA 1,711, retained block count 432, the same sink, the same pruning point, and the same tip and pruning-point commitments. The mining node’s QuHash sanity count was then 9. The second node logged 2 of its own, plus a pruning-proof rebuild and an SMT-root rebuild, and no error or panic.

On-disk size at the end was 20.0 MB for the mining node and 10.2 MB for the second node. An early reading of a few dozen kilobytes was taken before the database had flushed. Free space on the volume stayed above 55 GB, above the 18 GB stop. Each closed node’s working set stayed near 270 MB. Free RAM was about 16 GB when the second node and the script-engine tests started.

## Script engine tests (A)

`cargo test -p kaspa-txscript --lib` on `546fd3cd`, one compile job, finished in 1.99 s of test time: **177 passed, 0 failed, 3 ignored**. The ignored tests are timing benchmarks. Tests that cover this campaign’s open questions, all passed:

- `test_sighash_opcode_caches_each_flag_per_script`
- `test_sighash_opcode_matches_checksig_for_each_flag`
- `test_valid_schnorr_signature_cache_stays_valid` and the ECDSA twin, plus both invalid-cache twins
- `test_sphincs_plus_spends_p2sh_using_sighash_opcode`
- `test_sphincs_plus_charges_by_parameter_set_before_verification`
- `test_sphincs_plus_requires_parameter_set_on_top_of_stack`
- `test_wots_c_verification`
- the finite-field tower tests (`matches_arkworks_bn254_towers`, `matches_stwo_field_arithmetic`, `random_towers_obey_ring_laws`, and the modulus-size pricing test)

The WASM SDK used to build the devnet transactions exposes the opcode constants and can Schnorr-sign. It does not sign SPHINCS+ or WOTS+C. Those two families were not submitted on this closed chain. The tests above execute them in-process. The public baseline the same morning is the live broadcast. This agrees with the earlier [PR #1233 audit](2026-12-27-tn14-pr1233-sighash-cache-audit.md): the cache lives in the script engine on `546fd3cd`, and the release binary was not rebuilt from that commit.

## Privacy notes (B, no new advisory)

A mempool entry is the fee, the full transaction, and an orphan flag. It does not carry a peer address or a wallet label. Asking the UTXO index for an address returns that address’s entries. A P2SH redeem script, including a covenant body and its dispatch tag, is revealed when the output is spent. A covenant id links the hops of that covenant. That is the continuity the covenant is for. Script class is visible from the script bytes. None of this is a hidden channel beyond the published transaction. No advisory was opened. Nothing was sent to `kaspanet/rusty-kaspa` or to GHSA triage.

## Revision, same run, figures the first write-up dropped

This section was added later on 28 December 2026 from the same desk notes. It is not a second run and not a public TN14 result. The harness, its keys, and both datadirs were deleted with the temporary directory, and no script hash was archived. This page is the remaining record.

Clock, Europe/Brussels:

- 10:53:49. The probe returned 3 blocks, header version 3, a 32-byte commitment that was not all zeros, and 0 peers.
- 10:54:50. The first full attempt stopped while mining to maturity. The reject text had been cut before the fee line was visible, so the reason looked blank. The same unspent coinbase, retried on its own, was rejected for a fee of 100,000 sompi against a required 162,400 sompi at compute mass 1,624. The output was not spent. Fees for the successful attempt were raised above that floor. That first attempt is a miss, not a confirmation sample.
- 10:55:31. The successful harness started. 10:55:54. It printed the 20-second result. Peers were 0 at the start and at the end.
- Before that burst the chain had been extended through coinbase maturity. Block count and virtual DAA were both 169, with 42 mature coinbases of 4,400,000,000 sompi each.

Harness settings for the successful 20 seconds, so the latency cluster can be read against the loop that produced it:

- Eight P2PK lanes, one spend about every 250 ms, fee 500,000 sompi.
- One canary lane, about every 700 ms, fee 3,000,000 sompi.
- Fanout fee 3,000,000 sompi. Covenant hop fee 2,000,000 sompi.
- The miner submitted two templates, then slept 40 ms. The poll latencies sit near 200 ms because that is the local template cycle, not a network delay.
- The field spend in this burst used fee 2,000,000 sompi at compute budget 1,000 and was the fee-floor reject already in the table.

QuHash proof steps from the mining log in that window. Each triple is proof size, unique headers in the proof and windows, and pruning points in history. There is no hash in this list.

| Step | Proof size | Unique headers | History index |
| ---: | ---: | ---: | ---: |
| 1 | 381 | 129 | 1 |
| 2 | 515 | 257 | 2 |
| 3 | 645 | 385 | 3 |
| 4 | 773 | 513 | 4 |
| 5 | 902 | 641 | 5 |
| 6 | 1,033 | 769 | 6 |
| 7 | 1,296 | 1,025 | 8 |

Unique headers stepped by about 128, which is this overlay's finality depth. One step was about 256. The history index on the last line is 8, so the log shows one extra movement the batch counter did not print as its own row. The same log had 7 sanity successes, 0 verify failures, and no error or panic line in the window.

Before the database had flushed, the mining datadir was 22 files and 29,124 bytes, and that process's working set was about 215 MB. The end figures already above (20.0 MB, 10.2 MB, working set near 270 MB, free space above 55 GB) are the ones to keep for the pair. After the temporary directory was removed, free space on the volume read 57.6 GB.

## What this run does not claim

- It does not claim a public TN14 rate. The chain was skip-proof-of-work and the burst was 20 seconds.
- It does not claim the release binary contains the PR #1233 cache. The tests ran on later source.
- It does not claim SPHINCS+ or WOTS+C were mined on this closed chain.
- The 100,646-gram field mass was a declared budget of 1,000. The budget-1 spend measured 746.
