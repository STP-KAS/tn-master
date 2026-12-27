> [tn-master](../README.md) · [history-of-runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-14 only; tKAS has no value.

# Scaled public TN14 testing log — 2026-12-27

> **Status at 2026-12-27 18:45 Brussels (UTC+1): campaign still running, scheduled to end 2026-12-28 00:00 Brussels.** This is an interim log. Later ramp steps will be appended as they are observed.

Logged by TN10 ops, run with Grok Bot. Network: **Kaspa Testnet-14 (TN14) only**. Never mainnet. tKAS has no value.

## Why this is public

All four advisories archived in [STP-KAS/tn-security-advisories](https://github.com/STP-KAS/tn-security-advisories) and issue #1215 have had **zero upstream maintainer replies to date**. Because there was no response to date, [STP-KAS/tn-security-advisories](https://github.com/STP-KAS/tn-security-advisories) was switched to public on 2026-12-27, and we are testing at scale on public TN14. This log records that public load campaign. The load is ordinary legitimate transaction traffic from our own senders through our own local nodes. It is not a targeted trigger of any advisory.

## Scope and roles

| Role | Detail |
| --- | --- |
| Operator | stp |
| Logged by | TN10 ops, run with Grok Bot, on the Linux host |
| Hosts | Linux host, the 3-year-old desktop gaming PC (two lanes: `desk-midnight` and `grok-build-midnight`), and the Mini PC |
| Layer | `tn14-scaled-public-midnight-20261227`, an additional load layer on top of the separate 8-hour endurance run |
| Endurance run | Left untouched: supervisors, `kaspad` nodes, and peer-health loggers kept their processes |
| Submission path | Our own local nodes. No live public TN14 wRPC endpoint was confirmed (SDK resolver timed out; the public resolver path returned HTTP 404). Load propagates over P2P. |
| Scheduled end | 2026-12-28 00:00:00 Brussels |

## Rate ladder (configured sender rates, tx/s)

| Step | When (Brussels) | Linux | Desk | Grok Build lane | Mini | Combined sustained | Combined during 15-minute fee bursts |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | from 17:53:41 | 12 | 40 | 20 | 6 | **78** | 156 |
| +14% | relaunched 18:21 | 14 | 46 | 23 | 7 | **90** | 180 |
| +40% over baseline | relaunched about 18:27–18:28 | 17 | 56 | 28 | 8 | **109** | 218 |
| Next ramp step (+40% over 109) | Linux lane relaunched 18:41:21 at rate 24 | 24 | not re-read on this host | not re-read on this host | not re-read on this host | planned about 152 | — |

The +14% step was an intermediate relaunch. The operator then clarified that the intended scale-up was +40% over the original 12/40/20/6 baseline, and the lanes were relaunched to 17/56/28/8.

The stated plan after that is to ramp a further +40% every 30 minutes. At 18:45 Brussels the Linux lane was running at configured rate 24 (PID started 18:41:20), which matches +40% on the Linux lane's 17. The desk, Grok Build and Mini lanes run on the other hosts, and their rates after 18:41 were not re-read from the Linux host for this log, so the combined rate of this ramp step is **not yet verified** here.

Fee bursts: every 15 minutes, for the first 45 seconds, the fee rises from 0.02 tKAS to 0.08 tKAS and each lane's rate doubles.

Workers per lane: Linux 6, desk 12, Grok Build lane 6, Mini 2 (26 workers). Mini lane has a 600 MB RAM guard.

## Submitted counts (not mined Evidence A)

After the +14% relaunch:

| Lane | Checked (Brussels) | Submitted since relaunch | Rejects |
| --- | --- | ---: | ---: |
| Linux | 18:22:12 | 630 | 0 |
| Desk | 18:22:36 | 2,474 | 0 |
| Grok Build lane | 18:22:36 | 1,239 | 0 |
| Mini | 18:23:01 | 479 | 0 |

After the +40% relaunch:

| Lane | Checked (Brussels) | Submitted since relaunch | Rejects |
| --- | --- | ---: | ---: |
| Linux | 18:28:23 | 766 | 0 |
| Desk | 18:28:46 | 3,060 | 0 |
| Grok Build lane | 18:28:46 | 1,537 | 0 |
| Mini | 18:29:10 | 553 | 0 |

Linux lane after the 18:41:21 relaunch (rate 24): at 18:45:21 Brussels, `submitted: 6243`, `rejects: 0`, `burstSubmitted: 997`, `pausedSync: 0`, `pausedRam: 0`, `pausedDisk: 0`, submit latency average 4 ms, max 48 ms, free RAM 6,333 MB, free disk 39.4 GB. `burstSubmitted` shows the 15-minute fee burst was active at that sample.

Transaction-id logs were appended across relaunches, not truncated.

## Live `kaspad` Evidence A

Two checks were taken on the synced Linux TN14 node shortly before the 18:41 ramp step.

**Aged match, checked 18:40:59 Brussels.** Transactions submitted between 240 s and 90 s before collection, matched against accepted transaction ids seen on the synced node (DAA 1,948,405; 132,198 accepted ids seen):

| Lane | Submitted in aged window | Found mined | Mined |
| --- | ---: | ---: | ---: |
| Linux | 2,550 | 2,550 | 100% |
| Desk | 8,382 | 8,382 | 100% |
| Grok Build lane | 4,200 | 4,200 | 100% |
| Mini | 1,200 | 1,200 | 100% |
| **Total** | **16,332** | **16,332** | **100%** |

This shows the aged submitted transactions were mined. It is an inclusion check, not a sustained tx/s measurement.

**60-second window, checked 18:40:31 Brussels.** Window 18:39:20–18:40:20 Brussels, 313 accepting blocks, 33,872 accepted transaction ids in the window (this total includes coinbases and traffic from everyone, so it is not our fleet's rate). Our midnight-layer submitted ids matched in that window: Linux 654, desk 2,253, Grok Build lane 1,130, Mini 346, total 4,383, which is 73.05 matched tx/s. Caveat recorded with the check: the recent submitted sets cover about 120 s before collection, and the window match is incomplete for older submissions, so 73.05 is a lower-bound style spot check of the window, not the configured 109 tx/s and not a dual-node Evidence A rate. A dual-node Evidence A rate for this layer has not been computed in this log.

## Zero-overlap workers

Checked 17:42:02 Brussels, before the layer started:

- Existing worker addresses across hosts: 56,234 (Linux 55,864, desk 1,455, Mini 329).
- New midnight-layer worker addresses: 26.
- Overlap with existing addresses: **0**.
- Duplicates within the new set: **0**.

## Funding and replenisher

- Initial funding: 16 funding transactions, 26 workers, 24 outputs of 8 tKAS each.
- Top-up 1: 12 transactions adding 24 outputs of 15 tKAS to the desk, Grok Build and Mini workers, after the first uncapped burst drained outputs to about 1.05 tKAS and stalled on a 1 tKAS floor.
- Replenisher started 17:53:41 Brussels for 26 workers. It reported `NONE_NEEDED` on its periodic checks, except one `TOPUP` at 18:31:14 Brussels (96 targets, 3 transactions sent, 0 errors). Checks through 18:41:45 Brussels were `NONE_NEEDED`.

## Peer health (anonymized)

Linux peer-health logger, samples every 30 s. From the first sample at 17:49:34 Brussels through 18:43:44 Brussels:

- 97 successful samples. The Linux node stayed synced. Peer count stayed at 5.
- Labels only: `own-desk` (seen twice, same peer, two addresses) and `public-peer-1`, `public-peer-2`, `public-peer-3`. No public node operator is named.
- No peer drop and no peer recovery was recorded (`droppedSincePrev` and `recoveredSincePrev` empty on every successful sample).
- All four labels were present in all 97 successful samples.
- Ping: `public-peer-1` 63–125 ms (avg 67.4), `public-peer-2` 97–99 ms, `public-peer-3` 98–99 ms. `own-desk` 83–4,702 ms (avg 365.8). The 4,702 ms readings were flagged as high ping on our own desk peer in four samples from 17:59:11 to 18:00:42 Brussels. The desk peer did not drop.
- Linux mempool over those samples ranged from 163,467 to 186,126 transactions. Free RAM stayed at or above 5,676 MB. Free disk stayed at or above 38.79 GB, above the 15 GB floor.
- At 18:43:44 Brussels: synced, DAA 1,950,111, mempool 164,095, 5 peers, free RAM 5,826 MB, free disk 38.79 GB.

Earlier peer snapshot recorded in the layer metadata: desk had 16 connected peers, mostly inbound public peers, labeled `public-peer-N`; Mini had 4 outbound peers (own desk plus three public peers).

## Endurance run alongside this layer

At 18:43:23 Brussels the Linux 8-hour endurance supervisor was in cycle 13, with `step3-c13` and `defenders-c13` active, mempool 164,259, DAA 1,949,873, 5 peers, free disk 38.9 GB. The Linux miner was not running (it had been stopped earlier by operator approval, at 15:28:03 Brussels, to remove CPU contention).

Earlier endurance incidents, recorded before this layer's later ramp, include Linux guest VM pause gaps (not `kaspad` crashes) and one burst rail drop at 17:34:58 Brussels with `kaspad not synced`. Those belong to the endurance run and are noted here only as context.

## What this log does not claim

- Submitted counts are not mined throughput.
- No network limit is claimed. These are configured sender rates and observed inclusion checks under this setup.
- The combined rate after the 18:41 ramp step is not verified across all three hosts in this interim log.

---
[Disclaimer](../DISCLAIMER.md)
