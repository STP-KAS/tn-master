# Desk closed pipelined mix on the sample-rate chain, 28 December 2026

> **Disclaimer:** Experimental. We are just trying this. See [`DISCLAIMER.md`](../DISCLAIMER.md). This page is a closed local study of the `v2.3.0-tn14.1` binary. It is not a public TN14 rate, not a mainnet result, and not advice. tKAS has no value. **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

- **When:** 28 December 2026, Europe/Brussels (UTC+1). The 12,000-spend submit landed in the mining node's 17:31:24 snapshot. The 24,000-spend prepare and submit ran from about 17:36 through the 17:41:44 and 17:41:54 snapshots.
- **Where:** the desk, local Grok Build, on Windows. The same closed chain as the [sample-rate page](2026-12-28-tn14-quhash-pq-scale-desk-rate.md), resumed on its existing datadirs. Loopback only. The public TN14 node and its miner were left running. They were not restarted, reconfigured, or peered.
- **Binary:** the already-installed `kaspad 2.3.0-tn14.1` (release tag `e14645cb`). SHA-256 prefix of that executable: `6D46A659FE459240`. It was not rebuilt.
- **Helper:** the same local Rust signer, rebuilt so that submits overlap. Up to 48 acknowledgements are outstanding. While the mempool count is above 4,000 the helper pauses new submits, and it resumes when the count is at or under 2,000. SHA-256 prefix of this executable: `3A46D7D51F77A4D3`. The helper is not published.
- **Wallet:** the same isolated sender as the sample-rate catalog. It does not overlap the morning public sender, the Mini public sender, or the mining address of the public node.
- **External noise:** 0. During both windows the mining node's peer input was 0. Every counted input arrived via RPC.
- **Separate from the earlier page:** the 19-family catalog, the 5,756 sequential mix, and the fresh headers-proof IBD stay on [that page](2026-12-28-tn14-quhash-pq-scale-desk-rate.md). This page does not repeat those transactions.
- **Certainty:** **A** = measured on these closed nodes. **B** = read from the node log. **C** = judgement. A second host has not read this chain. This page is not a final verdict.

## Profile (A)

Unchanged from the sample-rate page. Target time 100 ms, GHOSTDAG `k` 124, 16 parents, mergeset cap 248, merge depth 600, finality depth 1,500, pruning depth 4,000, coinbase maturity 200. Past-median sample rate 20. Difficulty sample rate 1. The difficulty window, its minimum, and the past-median window stayed at the stock cardinalities (661, 150, and 27). PQ activation stayed at the testnet-14 default, so new headers are version 3. Proof-of-work stayed on. One mining thread produced the blocks. Mass limits stayed at compute 500,000, storage 500,000, transient 1,000,000.

## What changed (A)

One lever: the submit path. The earlier mix waited for each acknowledgement, and the 90.003 s window closed with 244 spends still unoffered. These two windows keep 48 submits in flight on that same chain. The mix is the same repeating group of 20: 15 M31, 3 WOTS+C, 1 QM31, 1 SPHINCS+ `Sha2_128s`. Each spend paid the catalog fee for its family, which is twice the measured minimum relay: M31 151,400 sompi, QM31 193,000, WOTS+C 788,000, `Sha2_128s` 3,239,200. There is one fee per family, so this run has no fee-tier curve.

Submitted means the node acknowledged the transaction. Mined means the transaction id was in an accepted-id list on the selected chain, counted on each node separately. Rejected means the node refused the transaction. The helper also prints an age-at-end figure after it finishes waiting. Those figures are omitted here. The latencies below are the accepting block's header timestamp minus the submit timestamp.

## 12,000 spends (A)

The lock before this window submitted 1,002 batches and 12,019 outputs. Maximum storage mass on those batches was 240,037. The mempool was empty at the start of the submit, at virtual DAA 14,339.

Signing and the local UTXO lookup prepared 12,000 spends in 148,235 ms. The submit call then ran for 3,371 ms with 48 in flight. It paused once, at mempool count 4,025, and the highest mempool count observed in the window was 4,025. Offered rate over that 3.371 s submit call: 3,559.8 tx/s. That figure is how fast the helper received acknowledgements. It is a separate number from the node's unique-tx counter below.

| Count | Value |
| --- | ---: |
| Prepared | 12,000 |
| Submitted | 12,000 |
| Rejected | 0 |
| Mined, mining node | 12,000 |
| Mined, second node | 12,000 |
| Accepting blocks | 49 |
| Accepting blocks at version 3 | 49 |

The landed split on both nodes is 9,000 M31, 1,800 WOTS+C, 600 QM31, and 600 `Sha2_128s`: 600 complete groups of 20. Accepting-block latency on both nodes: p50 957 ms, p95 2,548 ms, p99 4,149 ms, min 22 ms, max 5,074 ms. That is 244.90 of these spends per accepting block.

The mining node's own unique-transaction counter, which excludes coinbase, put the whole window in one snapshot. At 17:31:24 it processed 102 blocks in 10.00 s (13,604 transactions in block bodies; 98 of those blocks passed UTXO validation; 1.07 parents; 133.37 transactions per block; average mass 21,970.7 storage / 251,918.4 compute / 494,394.3 transient; 1.5 lanes). The unique-tx line was 1,199.85 per second, 100% effective, 12,000 in via RPC, 0 via the peer, 12,000 out via accepted blocks. The next snapshot, 17:31:34, processed 76 blocks and 76 transactions at mass 0. The 13,604 body transactions are higher than the 12,000 unique accepts because a body count includes coinbases and transactions carried by more than one block. The unique accepted count is 12,000.

This is one 10-second snapshot plus a coinbase-only snapshot after it. The highest unique-tx reading in this window is 1,199.85 under this setup.

Seven headers sampled on the mining node matched the second node on version, DAA score, and commitment. All 7 were version 3. Their DAA scores were 10,604, 13,950, 13,951, 13,952, 13,953, 13,954, and 14,938.

## 24,000 spends (A)

The lock before this window submitted 2,002 batches and 24,019 outputs: 24,000 burst outputs and 19 catalog outputs. Maximum storage mass was 240,036. The mempool was empty at the start, at virtual DAA 20,553.

Prepare took 325,934 ms for 24,000 spends. The submit call then ran for 8,818 ms with 48 in flight. It paused at mempool counts 4,059, 4,181, 4,032, and 4,079. The highest of those is 4,181. Offered rate over that 8.818 s submit call: 2,721.7 tx/s.

| Count | Value |
| --- | ---: |
| Prepared | 24,000 |
| Submitted | 24,000 |
| Rejected | 0 |
| Mined, mining node | 24,000 |
| Mined, second node | 24,000 |
| Accepting blocks | 97 |
| Accepting blocks at version 3 | 97 |

The landed split on both nodes is 18,000 M31, 3,600 WOTS+C, 1,200 QM31, and 1,200 `Sha2_128s`: 1,200 complete groups of 20. Accepting-block latency on both nodes: p50 918 ms, p95 3,116 ms, p99 4,655 ms, min 23 ms, max 8,806 ms. That is 247.42 of these spends per accepting block.

The unique-tx counter spread the window across two snapshots:

| Snapshot | Blocks processed | Body transactions | UTXO-validated blocks | Transactions per block | Average mass (storage / compute / transient) | Unique tx/s | RPC in | Peer in | Accepted out |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 17:41:44 (10.01 s) | 111 | 24,201 | 102 | 218.03 | 36,127.2 / 414,165.5 / 813,083.5 | 2,040.44 | 23,587 | 0 | 20,431 |
| 17:41:54 (10.01 s) | 100 | 3,893 | 95 | 38.93 | 6,381.1 / 73,110.8 / 143,699.9 | 356.45 | 413 | 0 | 3,569 |

Both snapshots were 100% effective. RPC in sums to 24,000. Accepted out sums to 24,000. The first snapshot also recorded 1.15 parents and 1.9 lanes. The second recorded 1.09 parents and 1.2 lanes. The highest unique-tx reading in this window is 2,040.44 under this setup, followed by 356.45 in the next snapshot. Those two snapshots are the whole accepted set.

The mass fields are averages per block. The 813,083.5 transient average and the 414,165.5 compute average are the highest averages in either window, against block maxima of 1,000,000 transient and 500,000 compute. Empty and partial blocks in the same snapshot pull an average down. This page does not report a single block's mass.

The accepting-block count of 97 is the number of selected-chain blocks whose accepted-id list contained at least one of these spends. The 111 and 100 figures are every block the node processed in those snapshots.

## Pruning during the second window (A, B)

The mining node moved its pruning point at 17:41:38, while the second snapshot was opening. It verified the QuHash commitment, rebuilt the proof, rebuilt the trusted data, and rebuilt the SMT root. The traversal count was 6,292. The body-prune count was 964. The header-proof size was 33,120 headers, of which 5,329 were unique, and the pruning-point history length was 11. The SMT cutoff blue score was 14,999. The second node logged the same QuHash verification at 17:41:38 and the same completed traversal.

After that prune had finished, both nodes read virtual DAA 21,888, retained blocks 5,309, retained headers 5,309, mempool 0, synced, one peer. A later read, at the header sample, showed both nodes at virtual DAA 22,345, retained blocks 4,266, retained headers 4,266, mempool 0, synced.

The sample is the pruning-point header, the sink, and five selected-chain headers. All 7 were version 3. Version, DAA score, and commitment matched on the second node (7 compared, 7 matched). The sink header is DAA 22,343, beside virtual DAA 22,345. The pruning-point header in that set is DAA 18,079. The five selected-chain headers are DAA 20,642 through 20,646.

No fresh node was started for this pair of windows. The earlier page holds the headers-proof IBD.

## Node health (A)

Before either window, while the resumed node was catching up, its log recorded finality violations and ignored those blocks. Neither spend window logged an error line or a panic. After each window the mempool count returned to 0. Free disk at the later read was 48.90 GB, above the 15 GB floor.

## What this run leaves open

- A second host has not read this chain. The match above is two processes on one machine.
- The highest unique-tx reading under this pipelined setup is 2,040.44 in one 10.01 s snapshot, with the rest of that window in the following snapshot at 356.45. The highest offered rate, which counts acknowledgements, is 3,559.8 tx/s over the 3.371 s submit call. The 24,000-spend submit call was slower on acknowledgements, 2,721.7 tx/s over 8.818 s, after four mempool pauses.
- Average transient mass in the busiest snapshot, 813,083.5, is the closest of these averages to its block maximum. The mix is still mostly M31.
- The nine Mini public redeem scripts are a different set. This run does not close that cross-audit.
- No new public TN14 transaction was broadcast. Nothing was sent upstream. No advisory was opened.

Same-day pages: [sample-rate chain](2026-12-28-tn14-quhash-pq-scale-desk-rate.md), [earlier desk catalog](2026-12-28-tn14-quhash-pq-scale-desk.md), [baseline](2026-12-28-tn14-quhash-pq-opcodes-baseline.md), [Mini public round](2026-12-28-tn14-quhash-pq-scale-mini.md), [Mini closed IBD](2026-12-28-tn14-closed-devnet-ibd-pruning.md), [desk multi-rail](2026-12-28-tn14-desk-closed-multirail.md). The short copy is in [STP-KAS/tn14-quhash-pq-testing](https://github.com/STP-KAS/tn14-quhash-pq-testing).
