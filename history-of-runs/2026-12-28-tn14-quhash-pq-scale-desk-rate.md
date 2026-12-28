# Desk closed sample-rate IBD and larger mix, 28 December 2026

> **Disclaimer:** Experimental. We are just trying this. See [`DISCLAIMER.md`](../DISCLAIMER.md). This page is a closed local study of the `v2.3.0-tn14.1` binary. It is not a public TN14 rate, not a mainnet result, and not advice. tKAS has no value. **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

- **When:** 28 December 2026, about 15:57–16:10 Europe/Brussels (UTC+1). The closed nodes started at 15:57. The mix was submitted from 16:02:36 through 16:04:07. The first pruning-point move was logged at 16:06:48. The fresh node began a headers-proof IBD at 16:09:36 and had processed its block download at 16:10:01.
- **Where:** the desk, local Grok Build, on Windows. One fresh closed chain, loopback only. The public TN14 node and its miner were left running. They were not restarted, reconfigured, or peered.
- **Binary:** the already-installed `kaspad 2.3.0-tn14.1` (release tag `e14645cb`). SHA-256 prefix of that executable: `6D46A659FE459240`. It was not rebuilt.
- **Helper:** the same local Rust signer as the [earlier desk catalog](2026-12-28-tn14-quhash-pq-scale-desk.md), with one change: each script family is fetched from the UTXO index once, then the outputs are looked up locally. SHA-256 prefixes, archived in full locally: pricing and redeem scripts `1584EE3F30B17BEB`, driver `7279DE8E011707AC`, WOTS+C signer `715FE42BDD71670F`. The helper is not published.
- **Wallet:** the same isolated sender as that earlier closed catalog. It does not overlap the morning public sender, the Mini public sender, or the mining address of the public node.
- **External noise:** 0. The mining node’s peer was the other closed node during the mix. The fresh node’s only peer was the mining node. The node log for the submit window shows every input via RPC and none via the peer.
- **Separate from the earlier page:** the 11:40–12:06 catalog, the 240-spend mix, and the two short-window IBD stops stay on [that page](2026-12-28-tn14-quhash-pq-scale-desk.md). This page does not repeat those transactions.
- **Certainty:** **A** = measured on these closed nodes. **B** = read from the node log or the `tn14` tree. **C** = judgement. A second host has not read this chain. This page is not a final verdict.

## Profile (A)

Same non-mainnet override shape as the earlier desk chains, with two sample-rate fields changed and the window-size fields left unset. Target time 100 ms, GHOSTDAG `k` 124, 16 parents, mergeset cap 248, merge depth 600, finality depth 1,500, pruning depth 4,000, coinbase maturity 200. Past-median sample rate 20. Difficulty sample rate 1. The difficulty window, its minimum, and the past-median window stayed at the stock cardinalities (661, 150, and 27). PQ activation stayed at the testnet-14 default, so new headers are version 3. Proof-of-work stayed on. One mining thread produced the blocks. Mass limits stayed at compute 500,000, storage 500,000, transient 1,000,000.

The pruning depth is a closed-chain accelerator. Stock TN14 pruning depth is 1,080,000. This is the sample-rate repair already logged on the Mini PC, applied here on the desk binary with real proof-of-work and with PQ spends in the chain. It is not the window-cardinality change that the earlier desk page tried.

## One spend of each family (A)

The lock submitted 502 batches and 6,019 outputs. Maximum storage mass was 240,036, under the 450,000 check used before submit. The mempool then drained.

Each family was spent once before the mix. Submitted means the node acknowledged the transaction. Accepted means the spend was seen on the selected chain within the helper’s poll. The poll interval is about 400 ms, so each latency is an upper bound. Rejected was 0. Units, budget, and fee match the earlier desk table. This chain’s latencies:

| Family | Units | Budget | Fee (sompi) | Latency (ms) |
| --- | ---: | ---: | ---: | ---: |
| M31 field | 14,940 | 1 | 151,400 | 407 |
| QM31 field | 23,445 | 2 | 193,000 | 820 |
| Field switch | 33,736 | 3 | 196,000 | 406 |
| Blake2s | 216 | 0 | 124,200 | 812 |
| Merkle fold | 1,176 | 0 | 135,600 | 807 |
| Blake2s then Merkle | 1,359 | 0 | 145,600 | 406 |
| WOTS+C | 139,140 | 13 | 788,000 | 416 |
| SPHINCS+ Sha2_128s | 661,140 | 66 | 3,239,200 | 808 |
| SPHINCS+ Shake128s | 2,602,140 | 260 | 6,893,600 | 413 |
| SPHINCS+ Sha2_128f | 1,694,140 | 169 | 6,932,000 | 818 |
| SPHINCS+ Shake128f | 7,559,140 | 755 | 18,640,000 | 815 |
| SPHINCS+ Sha2_192s | 1,049,172 | 104 | 6,592,800 | 405 |
| SPHINCS+ Shake192s | 3,620,172 | 362 | 10,610,400 | 412 |
| SPHINCS+ Sha2_192f | 2,603,172 | 260 | 14,368,800 | 413 |
| SPHINCS+ Shake192f | 8,723,172 | 872 | 24,698,400 | 403 |
| SPHINCS+ Sha2_256s | 1,508,204 | 150 | 12,026,400 | 807 |
| SPHINCS+ Shake256s | 5,050,204 | 505 | 16,187,200 | 414 |
| SPHINCS+ Sha2_256f | 2,820,204 | 282 | 20,052,000 | 415 |
| SPHINCS+ Shake256f | 8,910,204 | 891 | 27,920,000 | 815 |

Nineteen submitted, nineteen accepted, zero rejected.

## The mix (A)

The prepared mix was 6,000 spends: 4,500 M31, 900 WOTS+C, 300 QM31, and 300 SPHINCS+ `Sha2_128s`, in that repeating order of 20. Signing and UTXO lookup took 74,252 ms. The submit window was 90.003 s, paced at one acknowledgement at a time. The window closed before the last 244 spends were offered. Those 244 are not rejects.

| Count | Value |
| --- | ---: |
| Prepared | 6,000 |
| Submitted | 5,756 |
| Rejected | 0 |
| Mined, mining node | 5,756 |
| Mined, second node | 5,756 |
| Accepting blocks | 811 |
| Accepting blocks at version 3 | 811 |
| Own-fleet tx/s over the 90.003 s submit window | 63.95 |

Mined means the transaction id was in an accepted-id list on the selected chain, counted on each node separately. Both counts are 5,756. The split that landed is 4,320 M31, 862 WOTS+C, 287 QM31, and 287 `Sha2_128s`: 287 complete groups of 20, plus 15 M31 and 1 WOTS+C.

Accepting-block latency is the accepting block’s header timestamp minus the submit timestamp. Both nodes produced the same figures: p50 177 ms, p95 512 ms, p99 652 ms, min 4 ms, max 792 ms.

The mining node’s own unique-transaction counter, which excludes coinbase, agrees. From 16:02:46 through 16:03:57 the 10-second buckets read 65.18, 64.90, 63.83, 62.82, 65.22, 63.94, 62.83, and 65.06 unique tx/s, each at 100% effective. The opening bucket was 22.88 and the tail bucket was 38.35. Adding the accepted-block counts across the opening bucket, those eight buckets, and the tail bucket gives 5,756, and the RPC input counts across the same buckets also add to 5,756. Peer input in every bucket was 0.

The same log’s mass fields are averages per block. The highest compute-mass average in those buckets was 15,346.7. The highest transient-mass average was 30,120.3. The highest storage-mass average was 1,338.2. The block limits are 500,000, 1,000,000, and 500,000. Transactions per block in the busiest bucket averaged 9.08. The offered rate in this run was the sequential acknowledgement path, not a full block.

Before the pruning point moved, and while block count still equalled header count, 7 headers were read on the mining node and checked on the second node. Six were version 3. One was the genesis header, version 0, DAA 0. Version, DAA score, and commitment matched on all 7.

## Pruning and the fresh node (A)

The mining node logged two pruning-point movements. At 16:06:48 the first one verified the QuHash commitment, rebuilt the proof, rebuilt the trusted data, and rebuilt the SMT root. The traversal count was 1,500. The counter of headers deleted outright was 0, because those headers stayed inside the proof. The second node logged the same QuHash verification at the same second.

At the first drop in the retained-body count, virtual DAA was 5,556 and the retained block count was 4,057. That is a pruning-point blue score of 1,500 under the identity retained = virtual DAA − pruning-point blue score + 1.

The fresh node started from an empty datadir after that, with the same override, and did not mine. Its log says IBD started with a headers proof. It received a trusted-data chunk of 663 DAA blocks, downloaded 0 blocks from the pruning-point anticone, and downloaded 824 headers of the pruning-point chain segment. It processed those 663 trusted blocks, then processed 4,151 headers and 4,151 blocks to 100%. The SMT import was 2 lanes. The fresh log has 0 error lines and 0 warning lines. It does not contain a short-DAA-window rejection.

After that catch-up, a sample of 7 headers on the mining node was checked on the second node and on the fresh node. All 7 were version 3. Version, DAA score, and commitment matched on both checks (7 compared, 7 matched). The sample included the pruning-point header at DAA 2,999 and a sink header at DAA 7,739.

A later simultaneous read, after the chain had moved on, showed all three nodes equal:

| Node | Virtual DAA | Retained blocks | Retained headers | Mempool | Synced |
| --- | ---: | ---: | ---: | ---: | --- |
| Mining | 7,944 | 4,945 | 4,945 | 0 | yes |
| Second | 7,944 | 4,945 | 4,945 | 0 | yes |
| Fresh IBD | 7,944 | 4,945 | 4,945 | 0 | yes |

Retained 4,945 at virtual DAA 7,944 is a pruning-point blue score of 3,000 under the same identity. That is the second multiple of the finality depth. Free disk on this host was 51.9 GB at that read, above the 15 GB floor.

## What this run leaves open

- A second host has not read this chain. The match above is three processes on one machine.
- A later pair of pipelined windows on this same chain is logged in [the follow-up](2026-12-28-tn14-quhash-pq-scale-desk-pipeline.md).
- Block mass stayed far under the block limits. The highest observed mined rate in this setup is 63.95 own-fleet tx/s over the 90.003 s window. The unsent 244 spends are the sequential acknowledgement path reaching the end of that window.
- The nine Mini public redeem scripts are a different set. This run does not close that cross-audit.
- No new public TN14 transaction was broadcast. Nothing was sent upstream. No advisory was opened.

Same-day pages: [earlier desk catalog](2026-12-28-tn14-quhash-pq-scale-desk.md), [baseline](2026-12-28-tn14-quhash-pq-opcodes-baseline.md), [Mini public round](2026-12-28-tn14-quhash-pq-scale-mini.md), [Mini closed IBD](2026-12-28-tn14-closed-devnet-ibd-pruning.md), [desk multi-rail](2026-12-28-tn14-desk-closed-multirail.md). The short copy is in [STP-KAS/tn14-quhash-pq-testing](https://github.com/STP-KAS/tn14-quhash-pq-testing).
