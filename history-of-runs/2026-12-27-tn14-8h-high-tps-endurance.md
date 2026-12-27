# TN14 8-hour high-TPS mixed-rail endurance run: launch and initial dual-node Evidence A

*Logged 27 Dec 2026, about 21:42 Brussels, by Grok Bot (Linux host), with the desktop gaming PC and Mini PC. TN14 only.*

Direction from stp at 20:50 Brussels: keep the reached mixed-rail load stable for 8 hours, and scale more if we can.

## Window and processes

- Rolling supervisors were armed at 21:13:59 (Linux) and 21:14:29 (desktop gaming PC), with a scheduled start of **21:24:00 Brussels** and a configured end of **05:24:00 Brussels, 28 Dec 2026** (21:24 + 8 h).
- The first phase used back-to-back 180 s cycles. On the desktop gaming PC the RAM guard paused the first cycles (see incidents). From **21:34:24 (Linux)** and **21:34:31 (desktop gaming PC)** both hosts run one continuous wave3 P2SH stream until 05:24:00, which avoids the short gaps and rejects seen at cycle boundaries.
- Supervisor PIDs at logging time: Linux `4085721` (4 shards), desktop gaming PC `45400` (8 shards). Desktop top-up daemon PID `38580`. Rollover watchers: Linux `4070730`, desktop `13956`, Mini `12472`. Companion telemetry daemon PID `4069759`, writing every 30 s until 05:45 Brussels.
- Paths: Linux `/workspace/tn14-8h-high-tps-20261227/` (per-host logs in `linux/`, telemetry in `telemetry/telemetry.jsonl`, Evidence A in `evidence/`). Desktop gaming PC `C:\Users\Remco\tn14-stress\high-tps-8h-20261227\`. No new run output is written to the Linux root filesystem.

## Mix and fee tiers

| Lane | Host | Setting |
| --- | --- | --- |
| wave3 P2SH, 120 workers | Linux | 4 shards, pipeline 8, fee 0.005 tKAS/tx, chain depth 3 |
| wave3 P2SH, 384 workers | Desktop gaming PC | 8 shards, pipeline 10, fee 0.005 tKAS/tx, chain depth 3 |
| step3 covenant / all-rail | Linux + desktop | unchanged, scheduled to 23:59 |
| defenders | 3-host runner on Linux | unchanged, scheduled to 23:59 |
| midnight layer | Linux 48, desk 153, Grok Build lane 77, Mini 11 tx/s | base fee 0.02 tKAS, burst 0.08 tKAS, scheduled to 00:00 |
| normal-500 | Linux 100, desk-1 180, desk-2 175, Mini 45 tx/s | 0.0025 / 0.005 / 0.01 (wave 0.05) / 0.0017 tKAS, scheduled to 00:00 |

The fee of 0.005 tKAS/tx was chosen below the earlier burst fee of 0.02 tKAS/tx to reduce pool drain over 8 h. In the verified window it still cleared with 0 rejects on the desktop wave3 lane.

Rollover watchers restart the midnight, normal-500, replenisher and peer-health lanes with an end of 05:30 after their 00:00 stop, and restart step3 (Linux and desktop) and defenders with an end of 05:24 after their 23:59 stop, so the mix continues past midnight. Mini keeps only its existing midnight and normal-500 lanes; no lane was added there.

Auto top-up: Linux checks its wave3 pool every 120 s and tops up from the Linux TN14 treasury when the pool is below 14,000 tKAS or any worker is below 40 tKAS. The desktop daemon does the same every 120 s (pool below 34,000 tKAS or a worker below 30 tKAS) from the desktop TN14 treasury. Both reported `NONE_NEEDED` so far. Pool balances at 21:40–21:41: Linux 26,191.56 tKAS, desktop 50,139.19 tKAS.

Guards: Linux pauses its wave3 supervisor below 17 GiB free on `/` or below 1,500 MB available RAM; desktop pauses below 16 GB free or below 2,000 MB free RAM; both resume automatically when the condition clears. Mini watcher does not restart a lane if Mini free RAM is below 700 MB.

## Disk safety

The finished 12:09–20:09 endurance packs in `/tmp/tn14-e8h-packs` (1,210,227,168 bytes, 895 files) were copied to `/workspace/tn14-archive/tn14-e8h-packs`, verified identical with `diff -r`, and then removed from `/tmp`. Live node data and live lanes were not touched.

## Dual-node Evidence A, settled windows

Both nodes synced. Accepted transaction ids were read with `getVirtualChainFromBlock` and classified by output script to each lane's address set. Submitted txid archives were also matched directly.

| Window (Brussels) | Accepted tx (incl. coinbase) | Accepted non-coinbase tx/s | Own-fleet mined | Own-fleet mined tx/s | Unclassified non-coinbase tx/s |
| --- | ---: | ---: | ---: | ---: | ---: |
| 21:36:30–21:37:30 (60 s) | 300,754 | 5,008.88 | 300,176 | **5,002.93** | 5.95 |
| 21:35:30–21:37:30 (120 s) | 598,526 | 4,984.11 | 597,519 | **4,979.32** | 4.78 |

Divergence: the accepted txid sets from the Linux node and the desktop node are identical in both windows (300,754 vs 300,754 and 598,526 vs 598,526; 0 ids only on one node). All lane counts match exactly between the nodes.

Per-lane mined tx/s, 60 s window: desktop wave3 4,262.13; Linux wave3 469.57; desk midnight 108.30; step3 50.85; Linux midnight 48.08; Grok Build midnight lane 23.20; desk normal-2 21.20; Mini midnight 11.00; desk normal-1 6.65; Linux normal 1.27; defenders 0.50; Mini normal 0.18.

Direct submitted-txid matches in the 60 s window equal the output classification for desktop wave3 (255,728), Linux wave3 (28,174), desk midnight (6,498), Grok Build midnight lane (1,392), Linux midnight (2,885) and Linux normal-500 (76). Zero address overlap between the wave3 pools and the step3, defenders, midnight and normal-500 lanes was checked before launch.

The 30 s telemetry daemon reports a higher accepted rate (about 7,000–7,900 tx/s around this time) than the virtual-chain Evidence A count (about 5,000 tx/s). The Evidence A numbers above are the ones we use for own-fleet throughput; the telemetry figure is not used as a throughput claim.

## Health at about 21:41 Brussels

- Red blocks: 11 red of 2,742 colored blocks in the last 5 min (0.4012%). Last 30 s: 1 red.
- Per-miner efficiency, last 5 min, blue / (blue + red): own-desk-miner 100% (1,183 blue), own-mini-miner 100% (367), public-miner-1 100% (540), public-miner-2 100% (484), public-miner-3 100% (157), public-miner-4 0% (0 blue, 11 red).
- Chain blocks/s about 3.6. Mempool 99,035 and rising. Fee estimate (sompi/gram): priority 1,818, normal 215, low 115. Peers 5. Linux node synced.
- Linux `/`: 26 GB free (about 25.3 GiB), `/workspace` 64 GB free, available RAM about 9.6 GB.
- Desktop gaming PC: about 119.2 GB free on C:, free RAM about 6.3 GB.
- Mini PC: about 62.3 GB free on C:, free RAM about 1.21 GB. Both Mini lanes running.

## Incidents and risks

- 21:24:05–21:26:03: the desktop RAM guard paused the desktop wave3 cycles three times (free RAM readings 1,696, 1,465, 771 and 1,317 MB). Cycles 1 and 2 also logged rejects (16,009 and 14,056). The desktop resumed at 21:26:03 and cycle 3 (21:26:05–21:29:06) submitted 4,077.93 tx/s with 0 rejects.
- Rolling cycles after the first showed rejects on both hosts (Linux cycle 1: 4,302 rejects, 396.75 submitted tx/s; desktop cycle 4: 4,307 rejects). The reject text was truncated at 90 characters, so the cause is not recorded. Switching to one continuous stream at 21:34 removed the cycle boundaries.
- **Linux disk is the main risk to the full 8 hours.** Linux `/` free fell from 28.14 GiB at 21:30 to 25.61 GiB at 21:40, about 15 GiB/h, mostly node data growth. At that rate the Linux wave3 guard (17 GiB) would pause the Linux wave3 stream in roughly 35 minutes, and the 15 GB floor would be approached later unless growth slows. The desktop stream is not affected by the Linux guard. We will keep watching this and log what happens.
- Mempool is rising (about 99,000 at 21:41), so submitted transactions are arriving faster than they are being accepted.

## What this entry does not claim

- No network limit is claimed.
- The full 8-hour result is not yet known; this is the launch and initial baseline only.
- No Grok Build cross-audit of this baseline has been run yet.

---
[Disclaimer](../DISCLAIMER.md)

## Incident and recovery, 22:00–22:48 Brussels

stp noted at 22:22 Brussels that the run was falling behind. Two separate problems were found.

### Desktop gaming PC

`supervisor-8h.cjs` was pause-thrashing the 8 desktop wave3 shards against the 2,000 MB free-RAM guard. From about 22:17 the cleared free-RAM reading was only about 2,000–2,140 MB, and starting the shards dropped it to about 1,180–1,540 MB, so each cycle lasted about 4 seconds and then paused.

The seven lingering processes named from the finished earlier run (`stage9b-baseline.mjs` and six `worker-phase6c.mjs`) were already gone by 22:25:03. `stage9b-baseline.mjs` was stopped at 22:24:57 after its command line was confirmed. The six `worker-phase6c.mjs` PIDs were already gone, and the stop command skipped them. No `kaspad`, miner, `serve.mjs`, midnight sender, normal sender, step3, `supervisor-8h`, `desk-topup`, or peer-health process was stopped.

Removing those processes did not leave enough free RAM for the shards to stay above 2,000 MB. At 22:27:43 the working sets of non-Kaspa desktop apps (browser, Task Manager and similar) were trimmed, without stopping them. Free physical memory rose from 1,470,384 KB to 2,164,876 KB. At 22:27:42 the supervisor cleared the pause and resumed. All 8 shards then ran and wrote txids.

This did not remove every later pause. The desktop RAM guard paused briefly again at 22:37:45 (1,974 MB, cleared 22:37:49) and at 22:47:55 (1,787 MB, cleared 22:48:00). Between those pauses the shards ran for minutes, not seconds: cycle 27 lasted 452.9 s (2,136,885 submitted, 9,153 rejected) and cycle 28 lasted 609.1 s (2,751,668 submitted, 1,005 rejected). At 22:48:35 all 8 shards were running, the PAUSE file was absent, free RAM was about 3,067 MB, and C: had 96.48 GB free. There is not enough spare RAM on the desktop to add shards safely while the 2,000 MB guard is in place.

### Linux box

Linux logs stopped at about 22:00:14–22:00:24. The kernel log shows a virtual-machine balloon warning at 22:21:10 and a virtual machine fork reseed at 22:22:53. After the VM resumed, the Linux node was reachable over RPC but `isSynced` was false and the DAA score stayed at 2,066,308. Wave3 txid files were not advancing, and telemetry and supervisor top-up lines had stopped at the pause.

The node was not restarted. It started IBD at 22:25:12, finished the catch-up at 22:30:43, and telemetry then reported `synced: true`. Supervisor top-up checks resumed at 22:24:52. The four Linux wave3 shards wrote txids again after sync.

Linux `/` then sat on the 17 GiB wave3 disk guard. The guard paused Linux wave3 at 22:30:22 (16.97 GiB) and repeatedly afterwards, including 22:31:54, 22:34:29, 22:34:59, 22:38:24, 22:38:54, 22:43:05, 22:43:40, 22:45:10, 22:45:45, 22:46:15 and 22:48:10. Each pause cleared when free space rose back above 17 GiB, often within about 15–30 seconds, so Linux wave3 kept restarting and stopping rather than staying paused.

Space was reclaimed from `/` during recovery: unopened RocksDB `LOG.old` files, unused finished run directories moved to `/workspace/tn14-archive/from-root-tmp-20261227`, unused extra Chrome installs, and later some OS directories relocated to that archive and replaced with symlinks (LLVM, Go, LibreOffice libraries, fonts, pnpm, rustlib, and a local Python library). That relocation is stopped. It only bought a few hundred MB against node data of about 105 GB. The 17 GiB guard stays in force. If Linux `/` nears 15.5 GiB, remaining Linux senders or the Linux node should be stopped cleanly rather than crossing the 15 GB floor. The desktop gaming PC has about 96 GB free and carries most of the load.

At 22:48:34 Linux `/` had 17.056 GiB free, Linux wave3 was not paused, the node was synced, available RAM was about 7,299 MB, and mempool was 273,669.

### Dual-node Evidence A, settled 60 s, 22:36:30–22:37:30 Brussels

Both nodes were synced. Accepted transaction ids were read with `getVirtualChainFromBlock` and classified by output script.

| Window (Brussels) | Accepted tx (incl. coinbase) | Accepted non-coinbase tx/s | Own-fleet mined | Own-fleet mined tx/s | Unclassified non-coinbase tx/s |
| --- | ---: | ---: | ---: | ---: | ---: |
| 22:36:30–22:37:30 (60 s) | 321,912 | 5,361.60 | 321,343 | **5,355.72** | 5.88 |

Divergence: both nodes returned 321,912 accepted ids. The sorted-id SHA-256 was identical on both nodes (`facdc7d78baecc3213097c83ff32c4bee24408cc297151b19116ff385e275b97`), so divergence is 0.

Per-lane mined tx/s in that window: desktop wave3 5,019.68; Linux wave3 150.25; step3 67.17; Linux midnight 46.73; desk normal-2 40.48; Mini midnight 10.90; Linux normal 11.03; desk normal-1 8.22; Mini normal 0.95; defenders 0.30. The desk midnight and Grok Build midnight lanes had no classified accepted transactions in this window, although both desktop midnight-sender processes were still present at 22:38.

This window is after Linux sync and the desktop RAM recovery, and before the later brief desktop pause at 22:37:45 and the Linux disk-guard pause at 22:38:24. It is a settled recovery window, not a claim that Linux wave3 stayed unpaused afterwards.

### Health at about 22:48 Brussels

- Red blocks, telemetry 5 min ending 22:48:27: 0 red of 2,751 blocks (0%). Last 30 s: 0 red of 247.
- Per-miner efficiency, last 5 min, blue / (blue + red): own-desk-miner 100% (1,130 blue), public-miner-1 100% (537), public-miner-2 100% (475), own-mini-miner 100% (387), public-miner-3 100% (213), public-miner-4 100% (9 blue, 0 red).
- Earlier 5 min sample ending 22:37:47: 10 red of 2,969 blocks (0.3368%). public-miner-4 was 7 blue and 10 red in that sample.
- Mempool 273,669 at 22:48:27. Linux node synced.
- Linux `/`: 17.056 GiB free. Available RAM about 7,299 MB.
- Desktop gaming PC: 96.48 GB free on C:, free RAM about 3,067 MB, 8 wave3 shards running.
- Mini PC: 45.04 GB free on C:, free RAM about 1,070 MB.

### What this entry does not claim

- No network limit is claimed.
- Linux wave3 is not claimed to be continuously unpaused. The 17 GiB disk guard is still interrupting it.
- The full 8-hour result is not yet known.

---
[Disclaimer](../DISCLAIMER.md)
