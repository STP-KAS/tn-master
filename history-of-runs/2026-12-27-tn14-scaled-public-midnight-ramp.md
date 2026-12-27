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

