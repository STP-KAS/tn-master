# TN14 scaled public midnight ramp — 2026-12-27

> [tn-master](../README.md) · [history-of-runs](README.md) · [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-14 only; tKAS has no value.

This file is the stepped-ramp log named for tonight's midnight load layer. Earlier interim campaign notes are in [2026-12-27-scaled-tn14-public-testing.md](2026-12-27-scaled-tn14-public-testing.md).

Logged by TN10 ops. Network: **Kaspa Testnet-14 (TN14) only**. Never mainnet.

## Ramp check at 2026-12-27 19:37 Brussels — hold, do not step +40%

Checked by TN10 ops. Network: Kaspa Testnet-14 only. The four midnight lanes were left at the 18:41 Brussels targets: linux-midnight 24 tx/s, desk-midnight 78, grok-build-midnight 39, mini-midnight 11. Combined sustained target 152 tx/s, burst target 304 tx/s. `endAtMs` remains 1798412400000 (2026-12-28 00:00 Brussels). No sender was stopped or relaunched. The 8-hour endurance supervisors, `kaspad` nodes, peer-health loggers, and replenisher were left untouched.

### Decision

**Do not scale up.** The Mini PC free-RAM floor of 600 MB was breached during the stability window after the 18:41 step.

Mini peer-health samples, converted to Brussels time:

| Brussels | Mini free RAM | Synced | DAA | Mini mempool |
| --- | ---: | --- | ---: | ---: |
| 19:17:26 | 461 MB | yes | 1,968,645 | 52,972 |
| 19:17:56 | 605 MB | yes | 1,968,928 | 46,746 |
| 19:18:26 | 383 MB | yes | 1,969,197 | 40,677 |
| 19:18:56 | 741 MB | yes | 1,969,462 | 35,674 |
| 19:19:26 | 602 MB | yes | 1,969,713 | 49,950 |
| 19:19:56 | 568 MB | yes | 1,969,975 | 56,592 |
| 19:20:26 | 602 MB | yes | 1,970,230 | 64,353 |

Three samples were under 600 MB. The lowest was 383 MB at 19:18:26 Brussels. The Mini midnight sender later reported `pausedRam: 55`, `pausedSync: 0`, `pausedDisk: 0`. Mini submit rate in the same minutes fell to about 5.10 tx/s at 19:17, 6.97 at 19:18, and 4.87 at 19:19, against the 11 tx/s target. It was back near 11 tx/s from 19:20.

This is a host-resource hold on the Mini PC. It is not a `kaspad` crash. Mini `kaspad` stayed up from its 25 Dec start, stayed synced, and virtual DAA kept advancing. One Mini peer-health pair, 19:23:26 and 19:23:56 Brussels, repeated DAA 1,971,924; the next sample advanced. No email alert was sent, because no `kaspad` node and no host crashed.

### Host health

| Host | kaspad | Synced | Disk free | RAM free | Notes |
| --- | --- | --- | ---: | ---: | --- |
| Linux | alive, same process since start | yes | about 35–36 GB | about 4.2–5.6 GB available | above 15 GB disk floor |
| Desktop gaming PC | alive, started 25 Dec | yes | about 123 GB | about 1.4–3.7 GB | above 15 GB disk floor |
| Mini PC | alive, started 25 Dec | yes | about 67 GB | later about 1.5–1.9 GB; dipped to 383 MB | **below 600 MB RAM floor** at the samples above |

Linux peer-health since the 18:41 step: 115 successful samples through 19:38 Brussels, all synced. DAA advanced from 1,948,591 to 1,980,914 with no non-increasing step. Public peers `public-peer-1`, `public-peer-2`, and `public-peer-3` stayed present. No public-peer drop or recovery was recorded. Peer count was 4 instead of 5 for two samples at 19:31:23 and 19:31:53 Brussels, because one of the two `own-desk` connections was absent; it was back at 19:32:23. That was our own desk peer, not a public peer.

Desk peer-health since the 18:41 step: 118 successful samples, all synced, DAA advanced from 1,948,594 to 1,981,752 with no non-increasing step. Peer count ranged from 15 to 18. In the last 30 minutes there were 15 samples with anonymized public-peer drops and 16 with recoveries. The desk node itself did not drop. High-ping flags were common on some inbound public peers and did not coincide with a desk `kaspad` stall.

Mini peer-health since the 18:41 step: 117 successful samples, all synced, peer count stayed 4 (`own-desk` plus `public-peer-1`, `public-peer-2`, `public-peer-3`). No drop and no recovery recorded. Disk stayed above 67 GB.

### Submit rate, 19:09–19:39 Brussels

From timestamped txid logs. The window includes the scheduled fee bursts.

| Lane | Target sustained tx/s | Submitted in 30 min | Achieved submit tx/s including bursts | Rejects at 19:38 Brussels |
| --- | ---: | ---: | ---: | ---: |
| linux-midnight | 24 | 44,396 | 24.66 | 0 |
| desk-midnight | 78 | 145,486 | 80.83 | 0 |
| grok-build-midnight | 39 | 72,923 | 40.51 | 0 |
| mini-midnight | 11 | 19,337 | 10.74 | 0 |
| **Combined** | **152** | **282,142** | **156.75** | **0** |

At 19:38 Brussels all four lanes still showed 0 rejects. Later reject counters rose only with local `EBUSY` log-lock errors, described below.

### Evidence A, dual node

Linux `kaspad` and the desktop gaming PC `kaspad` were both synced and returned the same midnight counts, divergence 0.

Accepted midnight transactions were identified as accepted one-input, one-output self-spends whose output script belongs to an isolated midnight worker. On Linux, that linux-lane count matched the exact submitted-txid match in every window below.

Sustained 60 seconds, 19:32:00–19:33:00 Brussels:

| Lane | Accepted midnight txs | Mined tx/s |
| --- | ---: | ---: |
| Linux | 1,443 | 24.05 |
| Desk | 4,652 | 77.53 |
| Grok Build lane | 2,330 | 38.83 |
| Mini | 657 | 10.95 |
| **Combined** | **9,082** | **151.37** |

That window had 265 accepting blocks and 71,214 accepted transaction ids, 1,186.90 accepted tx/s including coinbases and traffic from everyone. The midnight share is the combined row only.

Mini RAM-dip window, 19:17:00–19:20:00 Brussels, 180 seconds:

| Lane | Accepted midnight txs | Mined tx/s |
| --- | ---: | ---: |
| Linux | 4,320 | 24.00 |
| Desk | 13,918 | 77.32 |
| Grok Build lane | 6,977 | 38.76 |
| Mini | 1,021 | 5.67 |
| **Combined** | **26,236** | **145.76** |

30 minutes, 19:09:00–19:39:00 Brussels, including bursts:

| Lane | Accepted midnight txs | Mined tx/s |
| --- | ---: | ---: |
| Linux | 44,412 | 24.67 |
| Desk | 145,507 | 80.84 |
| Grok Build lane | 72,934 | 40.52 |
| Mini | 19,336 | 10.74 |
| **Combined** | **282,189** | **156.77** |

Linux exact submitted-txid match in that 30-minute acceptance window: 44,412 linux midnight txids accepted, 24.67/s. Linux submitted 44,396 in the same clock window. The small difference is timing between submission and acceptance, not a shortfall.

Outside the Mini RAM dip, mined midnight throughput was still landing near the current offered rate. The hold is the Mini RAM floor, not a finding that mined throughput stopped following submits.

### Local log-lock side effect

While this check was reading the live txid jsonl files, later sender stats recorded rejects whose samples are all `EBUSY: resource busy or locked` on the lane txid log. At 19:47 Brussels: desk-midnight rejects 558, grok-build-midnight rejects 104, mini-midnight rejects 12, linux-midnight rejects 0. The sender increments `submitted` after `submitTransaction` returns, then appends the txid. If that append throws, the same catch increments `rejects`. These are local log-file lock failures from the audit read, not `kaspad` submission rejects. They are a tooling fault on our side. They are not the reason for the hold; the Mini RAM floor is.

### Grok Build cross-audit

Independent read-only cross-audit on the desktop gaming PC, local Grok Build CLI, around 19:50 Brussels. Verdict: **do not scale**. It confirmed desk `kaspad` alive and synced, the 18:41 desk and grok-build midnight senders still running, and the EBUSY samples as local txid-log lock failures after a successful submit. It re-read the desk Evidence A file and confirmed Mini mined 1,021 / 180 s = 5.67 tx/s during 19:17–19:20 Brussels while the other three lanes stayed near target. It noted that the Mini RAM samples themselves are on the Mini PC and were not in the desktop folder, so those RAM figures were reported to it rather than re-measured there. The Mini peer-health log was read directly on the Mini PC for this entry. The audit did not attribute the breakpoint to Kaspa.

### What this entry does not claim

- No network limit is claimed.
- Submitted counts are not, by themselves, mined throughput. The Evidence A rows above are the mined counts.
- The lanes were not stepped up.

---
[Disclaimer](../DISCLAIMER.md)


## Ramp step at 2026-12-27 19:55 Brussels — +40% on Linux and the desktop gaming PC only

Logged by TN10 ops. Network: Kaspa Testnet-14 only. stp asked at 19:40 Brussels to scale, and earlier to keep pushing. The 19:45 check had held the midnight layer because Mini PC free RAM had gone under the 600 MB guard around 19:17–19:20 Brussels. This step raises only the Linux midnight lane and the two midnight lanes on the 3-year-old desktop gaming PC. Mini midnight stays at 11 tx/s. The paused ramp routine was not resumed or edited.

### Gate before restart

At 19:55:19 Brussels, Mini PC free RAM was **1,584 MB**, above the 800 MB pre-scale gate and above the 600 MB Mini sender guard. Disk free was Linux about 34 GB, desktop gaming PC about 122 GB, Mini PC about 66 GB, all above the 15 GB floor.

### What changed

Only the three midnight senders being scaled were stopped and started again. Workers, fees (base 0.02 tKAS, burst 0.08 tKAS), pipeline depths, `endAtMs` 1798412400000 (2026-12-28 00:00 Brussels), and the 15 GB disk floor were kept. Pipeline was not raised. Txid logs were appended, not deleted; each lane's txid log was larger after the restart than immediately before it.

| Lane | Old PID | New PID | Rate before | Rate after | Pipeline | Workers | Restart (Brussels) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| linux-midnight | 3942188 | 4007536 | 24 | 34 | 3 | 6 | 19:55:35 |
| desk-midnight | 15672 | 37100 | 78 | 109 | 5 | 12 | 19:55:46 |
| grok-build-midnight | 37340 | 42776 | 39 | 55 | 4 | 6 | 19:55:46 |
| mini-midnight | 12448 | 12448, unchanged | 11 | 11 | 2 | 2 | not restarted |

Combined sustained target: 34 + 109 + 55 + 11 = **209 tx/s**. The sender still doubles its rate for 45 seconds at minutes 0, 15, 30 and 45, so the configured burst target is about 418 tx/s. This post-launch window was outside those burst seconds, so the burst rate was not measured here.

The normal-500 senders were not restarted: Linux 3956722, desk-1 42720, desk-2 4704, Mini 9232. The `kaspad` nodes, desktop miner, 8-hour endurance supervisors, peer-health loggers, and the midnight replenisher stayed up.

### Submitted rate, not mined

The first 30 seconds after restart included a ramp-up while each restarted lane rebuilt its local UTXO view, so that early window is not the settled submit rate. Settled submit window, 19:56:30–19:57:00 Brussels, 30 seconds, no burst:

| Lane | Target tx/s | Submitted | Submit tx/s |
| --- | ---: | ---: | ---: |
| linux-midnight | 34 | 1,020 | 34.00 |
| desk-midnight | 109 | 3,257 | 108.57 |
| grok-build-midnight | 55 | 1,645 | 54.83 |
| mini-midnight | 11 | 330 | 11.00 |
| **Combined** | **209** | **6,252** | **208.40** |

Same lanes over 60 seconds, 19:56:30–19:57:30 Brussels, submitted:

| Lane | Submitted | Submit tx/s |
| --- | ---: | ---: |
| linux-midnight | 2,040 | 34.00 |
| desk-midnight | 6,519 | 108.65 |
| grok-build-midnight | 3,290 | 54.83 |
| mini-midnight | 660 | 11.00 |
| **Combined** | **12,509** | **208.48** |

These are local submitted txid-log counts. They are not mined throughput.

### Mined Evidence A, dual node

Accepted midnight transactions were counted from `getVirtualChainFromBlock` as accepted one-input, one-output self-spends whose output script belongs to an isolated midnight worker. Linux `kaspad` and the desktop gaming PC `kaspad` were both synced and returned the same lane counts, divergence 0. On the Linux node, the linux-lane self-spend count matched the exact submitted-txid match in both windows below.

Mined, 30 seconds, 19:56:30–19:57:00 Brussels:

| Lane | Accepted midnight txs | Mined tx/s |
| --- | ---: | ---: |
| Linux | 1,012 | 33.73 |
| Desk | 3,250 | 108.33 |
| Grok Build lane | 1,642 | 54.73 |
| Mini | 325 | 10.83 |
| **Combined** | **6,229** | **207.63** |

That window had 137 accepting blocks and 23,685 accepted transaction ids, 789.50 accepted tx/s including coinbases and traffic from everyone. The midnight share is the combined row only.

Mined, 60 seconds, 19:56:30–19:57:30 Brussels:

| Lane | Accepted midnight txs | Mined tx/s |
| --- | ---: | ---: |
| Linux | 2,040 | 34.00 |
| Desk | 6,505 | 108.42 |
| Grok Build lane | 3,278 | 54.63 |
| Mini | 654 | 10.90 |
| **Combined** | **12,477** | **207.95** |

That window had 275 accepting blocks and 46,947 accepted transaction ids, 782.45 accepted tx/s including coinbases and everyone else's traffic.

Linux exact submitted-txid match: 1,012 accepted in the 30-second window and 2,040 accepted in the 60-second window, equal to the linux self-spend counts. Linux submitted 1,020 and 2,040 in those same clock windows. Desk, Grok Build lane, and Mini mined counts are a little under their submitted counts in the same clock window (60-second submitted 6,519 / 3,290 / 660 versus mined 6,505 / 3,278 / 654). That gap is consistent with submission time versus accepting-block time at the window edges. It is not treated as a shortfall of the step.

### Rejects

After the restart, the new midnight sender processes reported 0 rejects on linux-midnight, desk-midnight, and grok-build-midnight. Mini midnight stayed at its earlier reject count of 12, all local `EBUSY` txid-log lock failures from the earlier audit read, not new submission rejects.

The normal-500 reject counters kept rising on three lanes and stayed at 0 on desk-2. Those senders were not restarted.

| Lane | Rejects before restart, about 19:55 Brussels | Rejects about 19:58 Brussels |
| --- | ---: | ---: |
| normal500-linux | 25,688 | 26,179 |
| normal500-desk-1 | 27,154 | 32,581 |
| normal500-desk-2 | 0 | 0 |
| normal500-mini | 3,687 | 3,773 |

The stored reject samples are truncated before the reason text, so this entry does not name the reject reason. The normal-500 senders were left running.

### Host health after the step

| Host | Free RAM | Disk free | Notes |
| --- | ---: | ---: | --- |
| Linux | about 4.0 GB available | about 34 GB | `kaspad` same process, synced, testnet-14 |
| Desktop gaming PC | about 2.7 GB | about 122 GB | `kaspad` and miner still the earlier processes |
| Mini PC | 1,584 MB before restart at 19:55:19; 1,472 MB at 19:59:01; 1,453 MB at 19:59:19 | about 66 GB | midnight sender PID 12448 unchanged, still rate 11 |

Linux peer-health from 19:54:24 to 19:58:55 Brussels stayed synced. DAA advanced from 1,990,476 to 1,993,324. Peer count stayed 5, with no drop recorded. Labels present were own-desk and public-peer-1, public-peer-2, public-peer-3. Linux mempool rose from 374,455 at 19:54:24 to 431,104 at 19:58:55 Brussels. The rise was already underway before this step. It is logged as a datapoint, not as a finding about the network.

### What this entry does not claim

- No network limit is claimed.
- Submitted counts are not mined throughput. The Evidence A rows are the mined counts.
- No Grok Build cross-audit of this step was run before this log.
- Mini midnight was not scaled.

---
[Disclaimer](../DISCLAIMER.md)
