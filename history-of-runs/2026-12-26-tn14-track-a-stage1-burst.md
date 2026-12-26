# TN14 Track A Stage 1 multi-rail burst, 26 Dec 2026 (run with Grok Bot)

- Run with Grok Bot.
- Desk PC and Mini PC: Windows 11 Pro. Orchestration and this log: Linux.
- Network: public Kaspa Testnet-14, node version `v2.3.0-tn14.1`. No mainnet node was used.
- Times are Brussels local time, to the second.
- This is a modest verification burst, not a new throughput ceiling.
- Evidence A means mined accepted non-coinbase transactions counted from our own desk node with `getVirtualChainFromBlock` over the run window. Local submit acceptance is not used as the success measure.

## What we ran

Track A Stage 1 was a verified multi-rail burst on public TN14 from the desk PC, covering:

- the 10 rails: `p2pk`, `bulk_32kb`, `argent`, `ksd_swap`, `tictactoe`, `ksd_mint`, `agenc`, `payload` (`payload_64k`), `priority` (`priority_5x` and `priority_25x`), and `churn`
- the 5 SilverScript covenant families: `argent` (ArgentTicket), `ksd_swap` (AmmPool), `tictactoe` (CovTTT), `ksd_mint` (vault), `agenc` (AgencKas)
- pure `OpBlake2s` PQ locks and spends

The Mini PC stayed observer-only. We did not send load from the Mini PC. The desk PC kept its single already-running TN14 node. Miner thread counts were not raised.

## Disk cleanup on the Linux computer, before the burst

| When | Linux root | Workspace volume |
|---|---|---|
| 2026-12-26 10:33:17, first look | 8.8G used, 119G avail | 70G used, 49G avail |
| 2026-12-26 10:36:55, immediately before prune | 8.8G used, 119G avail | 77G used, 43G avail |
| 2026-12-26 10:37:01, immediately after prune | 8.8G used, 119G avail | 63G used, 57G avail |
| 2026-12-26 10:52:36, later check | 8.8G used, 119G avail | 80G used, 39G avail |

Between 10:36:55 and 10:37:01, available space on the workspace volume rose by 15,076,569,088 bytes, about 14.04 GiB. We removed two Rust build caches and one stale local clone of this repository. Notes, scripts, and PQ builder sources were kept. The later drop in free space came from other work on the same computer, not from this prune.

## Pre-flight

Desk PC, 2026-12-26 10:34:06 to 10:36:33:

- One TN14 node, started 2026-12-25 18:18:24, with the UTXO index enabled.
- One CPU miner, 8 threads, started 2026-12-25 18:19:14. Thread count was left unchanged.
- 10:34:06: RAM free 14,466 MB of 32,452 MB. Disk free 235.4 GB.
- 10:35:45: synced, network testnet-14, DAA score 794933, 15 peers, mempool 0.
- 10:36:33: none of the 15 connected peers was marked as an IBD peer.

Mini PC, read-only:

- 10:34:01: RAM free 1,899 MB of 12,171 MB, CPU 7%, disk free 149.1 GB.
- 10:37:30: the Mini miner log recorded "Launching: 4 cpu miners" at 10:27:54, and the miner was submitting blocks.
- Later free RAM: 2,106 MB at 10:37:13, 1,913 MB at 10:41:04, 2,197 MB at 10:49:53, and 2,217 MB at 10:52:34 with CPU 12%.

Before the burst, at 10:40:57, the desk PC still had one node, RAM free 16,083 MB, and disk free 236.4 GB. At the same check the node was synced, DAA score 797879, 15 peers, and 0 IBD peers.

The public explorer nodes page did not expose sync state in the downloaded HTML, so the syncing-peer check used our desk node's connected-peer list.

## Two Run 2 gaps we fixed before the burst

`priority_25x` submitted 0 in Run 2 Stage 3B:

- At 10:36 on 26 Dec, all 180 `priority_25x` worker outputs were exactly 24,798,800 sompi.
- The worker only spent outputs above 25,000,000 sompi, so every `priority_25x` output was skipped. That matches submitted 0 and rejected 0.
- We lowered the floor to outputs above 1,000,000 sompi, in a copy of the worker. The original Run 2 script was left unchanged.
- In the 60-second smoke, `priority_25x` submitted 4,436 with 0 rejects.
- In the burst, `priority_25x` submitted 9,834 with 0 rejects, and Evidence A counted 9,834 mined.

PQ rails locked but did not spend in Run 2 Stage 3B (321 locks, 0 spends):

- The mixed PQ runner created another lock while an earlier lock was still unconfirmed, and it dropped a pending lock after 12 seconds.
- In a copy of that runner, each PQ worker now keeps one outstanding lock, waits until that lock output is visible, does not drop it, and after the duration spends any lock still pending, for up to 30 seconds.
- Smoke: `pq_blake2s_p2sh` 16 locks and 16 spends, payload32k 8 and 8, prio25x 8 and 8, rejected 0.
- Burst client counts had the same shape. Those 32 spends were mined.
- Caveat: in the mixed burst, the 32 PQ locks and 32 PQ spends were mined only in blocks timestamped 2026-12-26 10:49:02 to 10:49:03, at the end of the 10:43:01 to 10:49:07 window. They were real mined spends, but they were not spread across the burst.
- A standalone 2-worker diagnostic from 10:51:08 to 10:51:33 did repeat lock then spend about once per second. The spend path works when the PQ runner is alone. The mixed-run delay was not isolated in this Stage 1 log.

## Smoke

Window 2026-12-26 10:39:22 to 10:40:32, 69.78 s including drain.

Evidence A: 19,381 mined non-coinbase transactions, 277.74 tx/s, 548 blue blocks, 0 red blocks, peak 94 transactions in one block. Mempool drained to 0.

## Stage 1 burst

The first launch, at about 10:41:11, exited with "Mass calculation error" and wrote no result files. The retry started at 10:42:53 and completed.

Window: 2026-12-26 10:43:01 to 2026-12-26 10:49:07.
Evidence A duration: 365.66 s, end hash reached.
DAA score 799012 to 801980.
Chain blocks 1,632. Blue blocks 2,971. Red blocks 0.
Mined accepted non-coinbase transactions: 120,213.
Mined rate: 328.75 tx/s.
Blocks with user transactions: 2,864. Peak transactions in one block: 222.
Payload: 271.5 MB. Buckets: zero 113,285; 4 KB to 32 KB 5,168; 32 KB and above 1,760.
Drain 4.02 s, final mempool 0.
Minimum peers 15. Minimum free RAM on the desk PC 14,572 MB. Maximum node working set 3,259 MB. Maximum mempool 1,292. RAM guard did not trigger.

Per-rail mined counts, checked 10:50:43 to 10:50:50, by matching locally recorded submitted transaction ids with accepted non-coinbase transactions in blue blocks of the same virtual-chain window. The ids themselves stay local.

| Rail | Submitted | Mined accepted |
|---|---:|---:|
| p2pk | 46,826 | 46,826 |
| priority_5x | 19,026 | 19,026 |
| priority_25x | 9,834 | 9,834 |
| churn | 6,761 | 6,761 |
| payload_64k | 1,760 | 1,760 |
| bulk_32kb | 5,160 | 5,160 |
| argent (ArgentTicket) | 13,123 | 13,123 |
| ksd_swap (AmmPool) | 5,734 | 5,734 |
| tictactoe (CovTTT) | 6,267 | 6,267 |
| ksd_mint (vault) | 1,356 | 1,356 |
| agenc (AgencKas) | 3,008 | 3,008 |
| pq_blake2s_p2sh lock | 16 | 16 |
| pq_blake2s_p2sh spend | 16 | 16 |
| pq_blake2s_payload32k lock | 8 | 8 |
| pq_blake2s_payload32k spend | 8 | 8 |
| pq_blake2s_prio25x lock | 8 | 8 |
| pq_blake2s_prio25x spend | 8 | 8 |
| mined, not in our rail lists | | 1,294 |

Our listed rails sum to 118,919 mined. Plus 1,294 not in our lists = 120,213.

After the burst, at 10:52:27, the desk PC still had one node and its miner, RAM free 15,615 MB, CPU 54%, disk free 235.4 GB. At 10:52:38 the desk node was synced, DAA score 803999, 15 peers, 0 IBD peers. At 10:52:34 the Mini PC node and 4-thread miner were still running, RAM free 2,217 MB, CPU 12%.

## What this does not show

- It does not show continuous PQ mining across the burst. The mined PQ locks and spends landed at the tail.
- It is not a new ceiling. Run 2 Stage 1 on 25 Dec recorded a higher mined rate.
- SPHINCS+ and WOTS+C were not part of this burst.

If this log is noise, please let us know and we will stop.
