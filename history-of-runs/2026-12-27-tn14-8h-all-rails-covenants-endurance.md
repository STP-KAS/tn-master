> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa testnets only (`TN10`, `TN13`, `TN14`, closed environments); tKAS has no value.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.

# TN14 8-hour 3-host all-rails and covenant-family endurance run

- **Date:** 2026-12-27 (Europe/Brussels)
- **Scheduled window:** `2026-12-27 12:09:00` – `2026-12-27 20:09:00` Brussels (`28,800 s`, 16 × 30-minute cycles, 16 coordinated 90-second peak bursts)
- **Supervisor completion:** Linux `20:10:00`, desktop gaming PC `20:10:00`, Mini PC `20:10:02`
- **Network:** Kaspa Testnet-14 only, `kaspad v2.3.0-tn14.1`. Mainnet was not touched.
- **Runner:** Grok Bot, coordinating the Linux host, the 3-year-old desktop gaming PC, and the Mini PC.
- **Verification:** Dual-node Evidence A via `getVirtualChainFromBlock` on the Linux TN14 node and the desktop gaming PC TN14 node. Counts below are submitted txids matched to accepted chain transactions. Submitted-txid overlap across hosts was `0`.

## 1. Shakedown Phase 1 baseline

Before the 8-hour run, a shorter Linux shakedown was recorded under the pre-endurance directory, starting about `11:45` and lasting `900 s`. These are sender-side submission counters, not a dual-node Evidence A recount.

| Linux shakedown rail | Submitted | Rejected | Sender submitted rate |
|---|---:|---:|---:|
| step3 mixed rails, 900 s | 121,014 | 0 | — |
| burst 1, 90 s | 38,442 | 0 | 427.13 tx/s |
| burst 2, 90 s | 42,386 | 0 | 470.96 tx/s |
| burst 3, 90 s | 43,967 | 0 | 488.52 tx/s |
| defenders | A 899, B 899, C 899 | — | — |

The 8-hour run then started from a clean recorded mempool of `0` on all three hosts.

## 2. Headline Evidence A result

Window used for the sustained rate: `12:09:00` through `20:09:00` Brussels. Tail means matched after `20:09:00`.

| Host | Unique submitted txids archived | Mined, Linux node | In window | Tail | In-window tx/s over 28,800 s |
|---|---:|---:|---:|---:|---:|
| Linux host | 1,843,709 | 1,834,653 | 1,832,811 | 1,842 | 63.6393 |
| Desktop gaming PC | 12,217,364 | 12,217,303 | 12,216,211 | 1,092 | 424.1740 |
| Mini PC | 2,848,458 | 2,848,458 | 2,848,458 | 0 | 98.9048 |
| **Own fleet** | **16,909,531** | **16,900,414** | **16,897,480** | **2,934** | **586.7181** |

- Highest observed 10-second own-fleet mined rate: **`10,746.6 tx/s`**, starting at `15:19:06` Brussels, the cycle-6 coordinated burst.
- Highest observed 60-second own-fleet mined rate: **`4,896.92 tx/s`**, same start.
- Per-host highest observed 10-second mined rates: desktop `9,483.7`, Linux `5,189.5`, Mini `1,262.9`.
- This 8-hour average is an endurance measurement under pauses, missed cycles, and mixed rails. It is not a statement about a network limit.

### Dual-node comparison

The in-window own-fleet total, the sustained in-window rate, and the peak 10-second and 60-second rates matched exactly on both nodes: `16,897,480` in-window, `586.7181 tx/s`, peak 10-second `10,746.6`, peak 60-second `4,896.92`.

The post-window tail did **not** match exactly. The Linux node counted `2,934` tail matches. The desktop node counted `2,899`. The difference is `35` Linux defender strategy A transactions from cycle 6. The desktop walk also recorded `1` removed chain block; the Linux walk recorded `0`. Unique matched totals were `16,900,414` on Linux and `16,900,379` on desktop. This is reported as a tail divergence, not as a zero-difference dual-node result.

### Archive gaps

Desktop stage9b did not write a complete txid bundle for every cycle:

- Cycle 0 live stage9b wrote only the stage3 result. Covenant txids were passed in memory and were not archived.
- Cycle 2 stage9b failed on leftover WOTS pending files and produced no stage9b txid bundle. Desktop step3 and burst files for cycle 2 do exist.
- Cycle 14 wrote only the stage3 result.
- Cycle 15 wrote stage3, regular-sender, and blake2s child files, but not the covenant bundle.

Desktop submitted and mined counts are therefore a lower bound for those incomplete stage9b archives. Mini and Linux archives used for this match are the cycle output files that were present.

## 3. Submitted txid overlap and address isolation

- Cross-host submitted-txid overlap: **`0`**.
- Same-host duplicate listings: `2,540`, consistent with blake2s lock txids also listed on the blake2s rails. Host totals above use unique txids.
- Address check across the endurance worker files that were available: Linux step3 `56`, Linux burst `120`, Mini step3 `56`, Mini burst `96`, desktop step3 `112`, desktop burst `384`, desktop stage9b baseline workers `64`, defender lanes `10`. Union `898` addresses, pairwise overlap **`0`**.
- Covenant and stage3 lane addresses inside stage9b were not all present as separate worker files, so that part of the address census is not claimed here.

## 4. Confirmation latency

Bulk step3, burst, and stage9b txid lists store txids without per-transaction submit timestamps. Confirmation-latency percentiles for those rails cannot be computed from the archived files.

Defender lanes do store submit time and submit DAA. Linux-node results:

| Defender strategy | Submitted rows | Mined | Wall-clock seconds p50 / p90 / p95 / p99 / max | DAA blocks p50 / p90 / p95 / p99 / max |
|---|---:|---:|---|---|
| A | 7,020 | 6,428 | 1490.332 / 9970.697 / 10031.857 / 18760.777 / 19634.407 | 13158 / 100510 / 101045 / 191010 / 199890 |
| B | 1,131 | 1,131 | 0.556 / 3.157 / 14.127 / 42.801 / 257.014 | 46 / 3360 / 4897 / 7088 / 16754 |
| C | 11,953 | 7,842 | 0.81 / 1.376 / 1.645 / 48.231 / 1162.64 | 17 / 53 / 1249 / 4194 / 16663 |
| All defenders | 20,104 | 15,401 | 1.155 / 4126.561 / 9950.96 / 14691.327 / 19634.407 | 42 / 37366 / 100117 / 147543 / 199890 |

Strategy A confirmation delays are long. That matches the tail difference: some strategy A transactions were accepted after the scheduled end, and the two nodes did not agree on 35 of those tail matches.

Desktop-node defender latency differed only on strategy A, where mined count was `6,393` instead of `6,428`. Strategies B and C matched.

## 5. Fees

Sender-side submitted fees from compact files, not a chain fee recount:

| Host | Submitted-fee field summed from compact files |
|---|---:|
| Linux step3 + bursts | 10,400.081 tKAS |
| Desktop step3 + bursts | 46,016.5451 tKAS |
| Mini step3 compact fees | 15,934.1911 tKAS |

Mini burst compact files reported the burst fee field as `0`, so the Mini figure is the step3 compact total only. Desktop stage9b fees are not included in the desktop compact sum. Defender mined fees on the Linux node were `2,401.640707` tKAS.

Linux step3 rejects in compact files totaled `704`. Desktop and Mini step3/burst compact rejects were `0`.

## 6. Cycles, pauses, and incidents

### Linux host

Linux did not stay on the original supervisor for the whole window.

- `12:51:40`–`13:43:52`: telemetry gap. Supervisor stayed alive but remained in cycle 1 with no rail children. kaspad stayed up and entered IBD at `13:45:53`.
- `13:54:03`: old supervisor stopped and the same supervisor command restarted. It skipped expired cycles 0–2 and entered cycle 3. Original start metadata was preserved. The replacement cycle-3 burst submitted `60,081`, rejected `0`, sender rate `667.57 tx/s`, late relative to the coordinated burst. The scheduled cycle-3 burst submitted `0`.
- `14:04:02`–`14:43:49`: host pause. Cycle 4 produced no Linux rail files. Cycle 5 started after the resume.
- `15:23:33`: diagnostic recorded guest VM freeze/restore, not a kaspad crash.
- `15:25:44`: unused Rust build cache removed to protect the 15 GB disk floor.
- `15:28:03`: Linux CPU miner stopped with operator approval, to remove CPU contention and route-full RPC rejects. It was still stopped after the run.
- `16:36:38`–`16:42:59`: VM pause. Cycle 9 started about 6 minutes late. Cycle 9 burst submitted `8,646`.
- `17:02:26`–`17:28:52`: longer VM pause. Cycle 10 started about 26 minutes late. Cycle 10 burst exited because kaspad was not synced and was not restarted. Cycle 10 step3 submitted `152`.
- Linux cycle files are absent for cycles 2 and 4.
- Linux burst sender submissions of `0`: cycle 0, scheduled cycle 3, and cycle 6.
- Telemetry recorded peers `0` twice: `12:25:39` and `15:12:20`.
- Minimum free disk in Linux telemetry: `32.29 GB`. Minimum free RAM: `2,940 MB`. Maximum mempool sample: `499,755`.

### Desktop gaming PC

- Supervisor started once and completed all 16 cycles.
- Incidents: `39` rail drops, `36` rail restarts, `1` recovery note.
- Drops were on the stage9b rail. Recorded causes included insufficient funds, an already-spent mempool output, and stage3 exiting early, including leftover WOTS pending files.
- `13:49:00`: recovery archived leftover WOTS pending files and started a stage9b recovery that reached the go point.
- Cycle 2 stage9b did not produce a completed txid bundle.
- Minimum free disk in desktop telemetry: `120.73 GB`. Minimum free RAM: `755 MB`. Minimum peers: `12`. Maximum mempool sample: `501,914`.
- After the run, the cycle-0 stage9b parent and six covenant worker processes from `12:11` were still present. They were left in place.

### Mini PC

- Supervisor started once and completed all 16 cycles.
- No incidents file was written.
- All 16 burst compact files and all 16 step3 compact files are present.
- Every archived Mini submitted txid was matched as mined, all in window.
- Minimum free disk in Mini telemetry: `64.70 GB`. Minimum free RAM: `310 MB`. Minimum peers: `4`. Maximum mempool sample: `439,333`.

## 7. Mempool, disk, and post-run node event

At supervisor completion, mempool samples were still large: Linux `457,194`, desktop `439,713`, Mini `381,110`. A later scaled public TN14 load campaign was already running on the same nodes, so the mempool was not expected to drain to zero while that campaign continued.

After the endurance window, during this verification, the Linux Evidence A process exhausted host memory. At `20:52:52` Brussels the kernel OOM killer stopped processes including the Linux TN14 kaspad. Crash logs were preserved. kaspad was restarted with the same TN14 arguments and was synced again before the successful Evidence A pass. The later campaign's Linux sender processes were absent immediately after the OOM event and were running again by about `21:01`. This post-run OOM is separate from the endurance supervisors, which had already written end metadata at `20:10`.

Free disk after the run remained above the 15 GB floor: Linux about `30–33 GB`, desktop about `120 GB`, Mini about `64 GB`.

## 8. What this run shows

The three hosts completed the scheduled 8-hour window and wrote end metadata. The desktop gaming PC and the Mini PC stayed on the cycle schedule. The Linux host lost cycles 2 and 4 and had late cycles after VM pauses, and its stage9b counterpart on the desktop had repeated rail drops with restarts.

Own-fleet in-window mined throughput over the full `28,800 s` was `586.7181 tx/s`, with a highest observed 10-second rate of `10,746.6 tx/s` during the cycle-6 burst. Those are measurements of this setup, including the Linux gaps and the incomplete desktop stage9b archives. They are not a network-limit claim.
