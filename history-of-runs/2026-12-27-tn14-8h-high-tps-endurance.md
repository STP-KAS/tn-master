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

## 22:53–23:50 Brussels: Linux disk-floor stop, desktop RAM-guard recovery, Mini disk trend

### 22:53–22:55 Brussels: controlled Linux sender and node stop

Linux `/` was down to about 15.40 GiB free, just above the 15 GB disk-headroom floor. The Linux senders and the Linux node were stopped in a controlled way so the floor would not be crossed.

The Linux node log shows normal block acceptance through 22:55:08, then a SIGTERM shutdown. The node finished stopping at 22:55:10. The last Linux telemetry sample is 22:54:57 Brussels, synced, mempool 284,856. At 22:55:21 the Linux wave3 supervisor logged an RPC error because the node websocket was no longer connected. The Linux wave3 PAUSE file from the 22:49:06 disk-guard pause was still present afterwards.

At 23:40–23:42, before the later data cleanup, `/` still had 15.404 GiB free. Linux `kaspad` was not running, and the Linux midnight, normal, and wave3 sender processes were not running. The Linux wave3 supervisor process was still alive but had no shards, and it stayed that way after the cleanup.

### 23:43 Brussels: Linux node data deleted after approval

At 23:43 Brussels, stp approved deleting the stopped Linux node data directory. That directory was deleted while Linux `kaspad` was stopped. Afterwards `/` had 122 GB free (5.6 GB used, 5%), and `/workspace` had 59 GB free (51%). The directory was confirmed absent at 23:43:00, and `/` free space was 121.809 GiB. Linux `kaspad` remains stopped. It was not restarted.

### 23:29 Brussels: desktop still cycling, before the later thrash

Desktop supervisor cycles around 23:29 were still minute-scale, not yet the later few-second thrash:

- Cycle 37 ended 23:28:17 after 170.3 s, 889,145 submitted, guard pause at 1,983 MB.
- Cycle 38 ran from 23:28:17 to 23:29:59, 99.6 s, 518,812 submitted, guard pause at 1,987 MB.
- Cycle 39 ended 23:31:20 after 79.4 s, 412,372 submitted, guard pause at 1,975 MB.

From 23:34:00 the desktop cycles collapsed to about 3.7 s each, with guard pauses in the 1,400–1,800 MB range. That is the pause-thrash that continued until 23:37:21.

### 23:39 Brussels: desktop paused on the 2,000 MB RAM guard

At 23:39 the desktop gaming PC had the PAUSE file present, 0 wave3 shards, about 1,776 MB free RAM, 83.99 GB free on C:, and both the node and the miner still running.

The supervisor log shows the pause that was still in force. At 23:37:20 cycle 74 hit the RAM guard at 1,321 MB and ended after 3.7 s. At 23:37:21 PAUSE_ENTER was logged for cycle 75 at 1,970 MB free RAM. The pause file recorded 23:37:20, reason ram_1321MB, root free 84.08 GB. The supervisor stayed paused because free RAM while idle was below the 2,000 MB resume threshold, so the shards were not restarted.

Root cause: the desktop RAM pause guard was 2,000 MB. With the node and the other senders running, free RAM while the 8 wave3 shards were active repeatedly fell to about 1.3–1.8 GB, and after the shards stopped it often recovered only to about 2.0 GB. Starting the shards then dropped free RAM back under 2,000 MB within a few seconds. The disk guard was not the cause: C: had more than 80 GB free, and the configured desktop disk pause is 16 GB, with a 15 GB run-directory floor in the supervisor.

Memory holders at 23:40: the desktop node about 15,351 MB working set; `desk-topup.cjs` about 1,088 MB (up from about 880 MB earlier in the evening, still running and not stopped); `serve.mjs` about 1,048 MB; `supervisor-8h.cjs` about 598 MB. `desk-topup.cjs` was not stuck. It was left running.

### Guard change and restart

At 23:40:41 the desktop config was changed from `ramPauseMB` 2000 to `ramPauseMB` 1000, and `ramResumeMB` 1300 was added. `diskPauseGB` stayed 16. The supervisor clears an automatic pause only when the guard reasons are empty and free RAM is at least the resume threshold. The pause trigger itself remains `ramPauseMB`.

The previous supervisor process was stopped and a new supervisor was started at 23:40:49. It logged SUPERVISOR_START and AUTO_PAUSE_CLEARED at 2,297 MB, and started 8 shards. The node, miner, `serve.mjs`, midnight senders, normal senders, step3, and `desk-topup` were not restarted.

The 1,000 MB guard was not enough by itself. After the restart the shards still drove free RAM under 1,000 MB:

- 23:41:44 GUARD_PAUSE_MID_CYCLE cycle 0 at 820 MB; cycle wall 54.2 s; 272,345 submitted; 0 rejected; cleared 23:41:45 at 1,716 MB.
- 23:41:56 GUARD_PAUSE_MID_CYCLE cycle 1 at 857 MB; cycle wall 8.8 s; 45,798 submitted; 11,947 rejected; cleared at 1,540 MB.
- 23:42:01 GUARD_PAUSE_MID_CYCLE cycle 2 at 738 MB; cycle wall 3.7 s; 24,776 submitted; 10,563 rejected; cleared at 1,354 MB.
- 23:43:07 GUARD_PAUSE_MID_CYCLE cycle 3 at 929 MB; cycle wall 64.3 s; cleared 23:43:08 at 2,019 MB.

After 23:43:08 there was no further desktop RAM-guard pause through 23:50:06. Cycle 4 stayed up. All 8 shard txid files were growing, including at 23:45:53, 23:46:31, 23:47:19, 23:48:06 and 23:50:06. At 23:50:05 free RAM was 3,171 MB, PAUSE was absent, 8 shards were running, and C: had 81.58 GB free. The restarted supervisor working set was about 96 MB. `desk-topup.cjs` was about 1,015 MB. The desktop node working set was about 13,203 MB.

The run is holding without the earlier every-few-seconds pause since 23:43:08, but free RAM did fall to 1,011 MB at 23:46:57, only 11 MB above the new 1,000 MB pause line. A later dip under 1,000 MB would still pause the shards.

### Mini PC disk

Mini C: free space was reported as 43.0 GB at 22:58 and 34.4 GB at 23:39, a drop of 8.6 GB in 41 minutes, about 12.6 GB/h.

Later readings:

- 23:40:05: 34.21 GB free
- 23:42:44: 33.64 GB free
- 23:43:02: 33.57 GB free
- 23:46:35: 32.73 GB free
- 23:48:36: 32.37 GB free
- 23:50:10: 32.13 GB free, free RAM about 1,094 MB

From 34.4 GB at 23:39 to 32.13 GB at 23:50 is about 2.27 GB in 11 minutes, about 12.4 GB/h. The Mini node data directory was about 116 GB at 23:40.

Both Mini senders, midnight and normal, are running with `--diskFloorGB 15`. The rollover script restarts those senders with the same 15 GB floor. At about 12.4 GB/h, 32.13 GB free reaches 15 GB in about 1.4 hours, around 01:15 Brussels on 28 Dec, if the growth rate stays the same. The Mini node itself does not have a separate disk-floor stop in this check. It should be checked before that time if growth continues.

### Desktop Evidence A, settled 60 s, 23:46:30–23:47:30 Brussels

Measured on the desktop node only. The Linux node was stopped, so this is not a dual-node comparison.

| Window (Brussels) | Accepted tx (incl. coinbase) | Accepted non-coinbase tx/s | Own-fleet mined | Own-fleet mined tx/s | Unclassified non-coinbase tx/s |
| --- | ---: | ---: | ---: | ---: | ---: |
| 23:46:30–23:47:30 (60 s) | 268,913 | 4,479.00 | 268,421 | **4,473.68** | 5.32 |

Coinbase count 173. Body missing 0. Desktop node synced.

Per-lane mined tx/s: desktop wave3 4,421.52; desk normal-2 20.48; step3 16.12; Mini normal 9.52; desk normal-1 6.05. Linux wave3, Linux midnight, desk midnight, Grok Build midnight and Mini midnight had no classified accepted transactions in this window.

### Red blocks and miner efficiency, desktop node, sampled 23:49:59 Brussels

Last 5 minutes, 23:44:59–23:49:54 Brussels: 2,807 blocks, 2,807 blue, 0 red, red rate 0%.

Per-miner efficiency, blue / (blue + red): own-desk-miner 100% (999 blue), public-miner-1 100% (585), public-miner-2 100% (511), own-mini-miner 100% (438), public-miner-3 100% (259), public-miner-4 100% (15 blue).

Last 30 seconds: 300 blocks, 300 blue, 0 red, red rate 0%.

### What this entry does not claim

- No network limit is claimed.
- The 23:46:30–23:47:30 own-fleet rate is the desktop-node measurement for that window. It is below the earlier dual-node 5,000+ tx/s windows, which included Linux lanes that are now stopped.
- The full 8-hour result is not yet known.


## 01:04–01:06 Brussels: Mini PC disk-guard stop

The Mini PC C: free space kept falling through the 00:52 check. Readings included 18.59 GB at 00:52:41, 17.80 GB at 00:57:03, 17.11 GB at 00:59:11, and 16.93 GB at 01:00:37 Brussels.

At 00:58:50 Brussels a local Mini disk guard was started so the node would be stopped near 16 GB, before the 15 GB floor, rather than waiting for the next 15-minute check. The guard sampled about every 10 seconds.

Guard samples stayed above 16 GB through 01:04:12 (16.27 GB). At 01:04:23 the sample was 15.75 GB, already under 16 GB and 0.75 GB above the 15 GB floor. The guard logged NEAR_16 and began stopping the Mini TN14 node.

At 01:04:27 the guard sent Ctrl+C to the Mini node. The node log shows P2P stopped at 01:04:27, gRPC stopped at 01:04:28 and 01:04:31, and both wRPC servers stopped at 01:04:40. The process was still present after that. At 01:05:12 the guard logged a graceful timeout at 16.30 GB free and forced the stop. At 01:05:14 the guard logged KASPAD_STOPPED at 16.33 GB free and exited.

After the stop, Mini C: free space was 16.33 GB at 01:05:48 and 20.75 GB at 01:06:19 and 01:06:32. The Mini node stayed down. The Mini miner process was no longer running at 01:05:36. The 15 GB floor was not crossed.

The desktop gaming PC was not stopped. At 01:06:39 it had 8 wave3 shards still on cycle 9, started 00:54:34, no PAUSE file, 3,716 MB free RAM, and 62.87 GB free on C:. Desktop top-up at 01:06:33 was NONE_NEEDED, pool 43,249.15 tKAS, 10,227 usable UTXOs, 0 low workers.

Desktop-node block sample at 01:06:10, after the Mini node stop: synced, mempool 847,553. Last 60 seconds accepted non-coinbase 6,404.05 tx/s, red 0/506. Last 30 seconds 5,831.93 tx/s, red 0/231. This sample is accepted network transactions on the desktop node, not an Evidence A own-fleet count. It stayed above 3,000 tx/s. The earlier 00:57:48 sample, before the Mini stop, was 8,145.67 accepted non-coinbase tx/s over 60 seconds, red 0/619.

Linux kaspad remained stopped.



## 03:33–03:49 Brussels: desktop gaming PC disk-guard stop

Desktop C: free space fell from 22.90 GB at 03:15:00 to 19.82 GB at 03:22:27 and 17.01 GB at 03:30:54 Brussels. The wave3 supervisor disk guard then paused the high-TPS shards.

At 03:33:56 Brussels the supervisor logged GUARD_PAUSE_MID_CYCLE for cycle 32 at 15.95 GB free, reason root_disk_15.95GB. Cycle 32 ended at 03:34:01 with 3,360,457 submitted and 0 shard failures. The pause cleared at 03:34:22 when free space showed 16.31 GB, and cycle 34 resumed at 03:34:23. At 03:34:48 the disk guard paused cycle 34 again at 15.77 GB. PAUSE_ENTER for cycle 35 was logged at 03:34:49 at 15.78 GB. The PAUSE file stayed present after that. The eight wave3 shards were no longer running.

Other desktop senders were still running after the wave3 pause: the step3 host and its four shards, desk-midnight, grok-build-midnight, normal500-desk-1 and normal500-desk-2. Those lanes pause themselves only below 15 GB, so they were stopped before the 15 GB floor.

At 03:37:34 Brussels, with C: at 15.797 GB free, the step3 host was stopped. The four step3 shards were already gone at that moment. At 03:37:35 desk-midnight, grok-build-midnight, normal500-desk-1 and normal500-desk-2 were stopped.

At 03:37:41 the desktop rollover watcher restarted those lanes: desk-midnight, grok-build-midnight, normal500-desk-1, normal500-desk-2, and the step3 continuation host, which then started four step3 shards. At 03:39:19 the rollover watcher was stopped, and the restarted midnight, normal and step3 processes were stopped again. C: was 15.662 GB free just before that stop and 15.501 GB at 03:39:44. The watcher stayed down, and those senders did not come back.

Free space kept easing down with the senders stopped, while desktop kaspad was still running. Peer-health samples included 15.40 GB at 03:42:48, 15.27 GB at 03:44:48 and 15.26 GB at 03:45:18.

A desktop disk guard was started at 03:45:59. Its first log path was wrong, so that guard process was stopped and restarted at 03:46:18 with the log at desk-disk-guard.log. The guard threshold was 15.20 GB, above the 15 GB floor.

At 03:47:49 the guard sampled 15.19 GB and logged NEAR_15, then sent Ctrl+C to desktop kaspad pid 8028. The node log shows SIGTERM shutting down at 03:47:49.606, gRPC stopped at 03:47:49.723, both wRPC servers stopped at 03:47:51.001, and "Kaspad has stopped" at 03:48:07.485 Brussels. At 03:48:10 the guard logged KASPAD_STOPPED at 15.23 GB free and exited. The desktop miner was no longer running at 03:48:54. The 15 GB floor was not crossed.

After the node stop, desktop C: free space was 39.448 GB at 03:48:54 and 36.777 GB at 03:49:08. Desktop kaspad stayed down. The supervisor process was still present, and the PAUSE file was still present. No wave3, step3, midnight or normal sender was running.

Desktop-node block sample at 03:43:30, after the sender stops and before the node stop: synced, mempool 135,623. Last 60 seconds accepted non-coinbase 372.85 tx/s, red 0/660. Last 30 seconds 387.73 tx/s, red 0/354. This sample is accepted network transactions on the desktop node, not an Evidence A own-fleet count. The earlier 03:23:07 sample, while the desktop senders were still running, was 8,446.60 accepted non-coinbase tx/s over 60 seconds, red 0/655. Throughput was not restored, because desktop disk headroom was already near the floor.

The Mini PC stayed as left by the 01:05:14 disk-guard stop. At 03:49:05 Mini C: was 20.554 GB free and Mini kaspad was not running. Linux kaspad remained stopped.


## Final wrap-up, 21:24:00 27 Dec to 03:48:07 28 Dec Brussels

*Logged 28 Dec 2026, morning Brussels, after the operator confirmed the wrap-up at 08:59 Brussels. TN14 only. This section closes the run. It does not replace the earlier incident entries.*

The active endurance span is **6 h 24 min 7 s**, from the scheduled launch at **21:24:00 Brussels on 27 Dec 2026** to the desktop node stop recorded as "Kaspad has stopped" at **03:48:07 Brussels on 28 Dec 2026**. The run was extended at 00:08:00 Brussels from a configured end of 05:24:00 to **12:00:00 Brussels**. It did not reach 12:00. The desktop disk guard stopped the desktop node at 03:48, after the Linux node had already been stopped at 22:55 and the Mini PC node at 01:05.

### Timeline

| Brussels time | Event |
| --- | --- |
| 27 Dec 21:24:00 | Launch. Rolling 180 s wave3 cycles start on Linux and the 3-year-old desktop gaming PC. |
| 21:34:24 / 21:34:31 | Linux, then the desktop gaming PC, switch to one continuous wave3 stream. |
| 21:36:30–21:37:30 | Dual-node Evidence A own-fleet mined **5,002.93 tx/s**. |
| 22:00–22:48 | Linux VM pause, desktop stage9b cleanup, and recovery. Linux wave3 then sits on the 17 GiB disk guard. |
| 22:36:30–22:37:30 | Dual-node Evidence A own-fleet mined **5,355.72 tx/s**. |
| 22:53–22:55 | Linux Rule 13 controlled stop at **15.40 GiB** free on `/`. Linux kaspad stopped at 22:55:10. |
| 23:39–23:43 | Desktop RAM guard lowered from 2,000 MB to a 1,000 MB pause with a 1,300 MB resume. |
| 23:43 | Approved deletion of the stopped Linux node data directory. Linux `/` then had 122 GB free. |
| 23:46:30–23:47:30 | Desktop-node Evidence A own-fleet mined **4,473.68 tx/s**. Linux node already stopped, so this is not dual-node. |
| 28 Dec 00:08:00 | Desktop supervisor restarted with end **12:00:00**. |
| 01:04–01:05 | Mini PC disk guard stopped the Mini node. Sample at 01:04:23 was **15.75 GB**; stop logged at 01:05:14 at **16.33 GB**. |
| 03:33–03:48 | Desktop disk guard paused wave3 from 03:33:56. Other desktop senders stopped by 03:39:19. Desktop kaspad stop began at 03:47:49 at **15.19 GB** and finished at 03:48:07. Guard logged KASPAD_STOPPED at 03:48:10 at **15.23 GB**. |

### Recorded wave3 cycle totals

Counts below are completed cycle records in `cycles.jsonl` plus the earlier rolling-cycle file. `submitted` is the supervisor counter. These are submitted transactions, not mined Evidence A counts.

| Host and file | Cycle records | Submitted | Rejected | Shard failures |
| --- | ---: | ---: | ---: | ---: |
| Linux rolling cycles, 21:24:01–21:33:50 | 4 | 306,043 | 11,228 | 0 |
| Linux continuous cycles, last record 22:49:06 | 15 | 711,939 | 36,965 | 0 |
| Linux wave3 recorded total | 19 | 1,017,982 | 48,193 | 0 |
| Desktop rolling cycles, 21:24:01–21:34:01 | 6 | 1,956,108 | 39,584 | 0 |
| Desktop continuous cycles, last record 03:34:48 | 114 | 91,799,193 | 924,322 | 0 |
| Desktop wave3 recorded total | 120 | 93,755,301 | 963,906 | 0 |
| Both hosts, recorded wave3 | 139 | 94,773,283 | 1,012,099 | 0 |

One desktop interval is missing from those recorded totals. After cycle 3 ended at 23:43:08, cycle 4 started and the supervisor log has no CYCLE_DONE for it before the 00:08:00 restart that extended the end to 12:00. The per-shard txid files for that open cycle were not left behind, and later cycle numbers reused the same archive names. The submissions from 23:43:08 to 00:08:00 are therefore not included in the 93,755,301 desktop figure.

Midnight, normal-500 and step3 lifetime counters are not cleanly separable for this run. The desktop midnight and normal lanes wrote LANE_END counters at 00:00 Brussels, but those processes had started in the afternoon of 27 Dec, before 21:24. Later restarts reset the live stats files, and the 03:37 restart did not write a LANE_END. Linux midnight and normal stats stop at 22:53 and likewise started before 21:24. No step3 submitted total for this span was found as a clean run-only counter. Those lanes are therefore not added into the wave3 submitted total.

### Evidence A own-fleet mined windows

These are accepted transaction ids from the virtual chain, classified to our own lane address sets. They are not the network block-sample series.

| Window (Brussels) | Nodes | Accepted non-coinbase tx/s | Own-fleet mined | Own-fleet mined tx/s | Unclassified non-coinbase tx/s |
| --- | --- | ---: | ---: | ---: | ---: |
| 21:36:30–21:37:30 (60 s) | Linux and desktop, 0 divergence | 5,008.88 | 300,176 | **5,002.93** | 5.95 |
| 21:35:30–21:37:30 (120 s) | Linux and desktop | 4,984.11 | 597,519 | 4,979.32 | 4.78 |
| 22:36:30–22:37:30 (60 s) | Linux and desktop, 0 divergence | 5,361.60 | 321,343 | **5,355.72** | 5.88 |
| 23:46:30–23:47:30 (60 s) | Desktop only | 4,479.00 | 268,421 | **4,473.68** | 5.32 |

The highest verified own-fleet mined window in this run is **5,355.72 tx/s** at 22:36:30–22:37:30.

### Desktop-node accepted network block samples

These samples count accepted non-coinbase transactions seen by the desktop node, including traffic that is not our own fleet. They are not Evidence A own-fleet rates.

| Sample (Brussels) | Window | Accepted non-coinbase tx/s | Red blocks |
| --- | --- | ---: | --- |
| 00:57:48, before the Mini stop | 60 s | 8,145.67 | 0 / 619 |
| 01:06:10, after the Mini stop | 60 s | 6,404.05 | 0 / 506 |
| 01:06:10, after the Mini stop | 30 s | 5,831.93 | 0 / 231 |
| 03:23:07, desktop senders still running | 60 s | 8,446.60 | 0 / 655 |
| 03:43:30, after desktop sender stops | 60 s | 372.85 | 0 / 660 |
| 03:43:30, after desktop sender stops | 30 s | 387.73 | 0 / 354 |

Among the desktop-node 60 s samples logged while senders were still running, the recorded accepted rates run from **6,404.05** to **8,446.60 tx/s**, with 0 red blocks in those samples. The 30 s sample at 01:06:10, also while senders were up, was **5,831.93 tx/s**. A figure of 9,022 tx/s was not found in the saved evidence files, cycle logs, supervisor events, or disk-guard log, so it is not reported as verified.

Linux chain telemetry, which ended at 22:54:57, is a separate network sample series. Its highest 30 s accepted non-coinbase rate after 21:24 was **8,607.79 tx/s** at 22:31:27, with 0 red blocks in that 30 s window. That Linux series is **not** all zero-red: several 30 s windows between 21:30 and 22:37 recorded red blocks, including 3 red at 21:30:28, 2 red at 21:32:29, and 3 red at 22:36:27. The 23:49:59 desktop red-block sample remains 0 red of 2,807 blocks over 5 minutes, and 0 red of 300 blocks over 30 seconds.

### Disk, RAM, and Rule 13

Rule 13 floor is 15 GB free. No host was observed below 15 GB.

- The earlier launch entry recorded Linux `/` free space falling from 28.14 GiB at 21:30 to 25.61 GiB at 21:40, about 15 GiB/h, mostly node data. The Linux supervisor `rootFreeGB` series is separate: 28.74 at 21:27:01, 27.79 at 21:30:03, 27.32 at 21:33:05, and 27.17 at 21:33:50. From 28.74 to 27.17 is about 13.8 GiB/h. The controlled stop was at 15.40 GiB, above the floor. After the approved 23:43 deletion, `/` had 122 GB free. At wrap-up on 28 Dec morning, Linux `/` still had 122 GB free.
- Desktop C: peer-health samples: 115.26 GB at 21:20:18, 83.82 GB at 23:40:21, 76.34 GB at 00:10:13, 52.14 GB at 01:50:15, 36.27 GB at 02:00:16, 17.15 GB at 03:30:18, and 15.19 GB at 03:47:48. From 21:20 to 01:50 the drop is about 14 GB/h. The 01:50 to 02:00 drop is about 16 GB in 10 minutes. The lowest peer-health disk sample is 15.19 GB, and no sample is below 15 GB. The earlier 03:33–03:49 entry records desktop C: at 39.448 GB at 03:48:54 and 36.777 GB at 03:49:08, just after the node stop. At the morning wrap-up, desktop C: had 31.63 GB free, lower than those two readings. The cause of the later drop from about 39.4 GB to 31.63 GB was not investigated.
- Mini PC C: fell from 34.4 GB at 23:39 to 32.13 GB at 23:50, about 12.4 GB/h. The disk guard stopped the node at 15.75–16.33 GB, above the floor. At wrap-up, Mini C: had 20.33 GB free.

Desktop RAM: the 2,000 MB guard pause-thrashed the shards. After the change to pause at 1,000 MB and resume at 1,300 MB, RAM-guard pauses still occurred, including 00:24:30 at 706 MB. The lowest `availRamMB` recorded on a desktop supervisor event is 279 MB at 00:24:29, on CYCLE_DONE for cycle 4. A PAUSE_ENTER one second later, at 00:24:30, recorded 706 MB. A later low reading is 608 MB at 02:02:45. RAM pressure paused shards; it did not cross the disk floor.

### Processes at wrap-up

Idle run processes stopped on 28 Dec morning, with no data deleted:

- Desktop gaming PC: supervisor-8h, desk-topup, and peer-health from this run were stopped. `serve.mjs` was left running. kaspad and kaspa-miner were already stopped and stayed stopped.
- Linux: leftover supervisor-8h was stopped. The rollover-linux watcher was already gone. Linux kaspad stayed stopped. A Linux peer-health process from the midnight layer, whose configured end was 00:00, was still present and was left running because it was not in the stop list.
- Mini PC: no run sender, rollover watcher, kaspad, or kaspa-miner was running. Three `_check_node.cjs` processes started on the morning of 27 Dec, before this 21:24 launch, and were left running.

### What this wrap-up does not claim

- No network limit is claimed.
- Submitted cycle totals are not mined totals, and they omit the unclosed desktop cycle from 23:43:08 to 00:08:00.
- Network accepted block samples are not Evidence A own-fleet rates.
- The run did not continue to the extended 12:00 end.
- Midnight, normal-500 and step3 submitted totals for this span are not claimed.


## Final Conclusion: Scoped Result on `v2.3.0-tn14.1` and Next-Run Assessment

*Revised 28 Dec 2026, after the operator pushed back at about 09:43 Brussels that the AI-readiness claim was too broad and asked for that claim to be explored, rethought, and audited. TN14 only. This replaces the earlier conclusion heading that spoke of "load readiness".*

### Direct verdict

This run supports a narrow statement only. On public TN14, node version `2.3.0-tn14.1`, one AI-assisted operator ran a mixed load from three hosts — a Linux host, a 3-year-old desktop gaming PC, and a Mini PC — for **6 h 24 min 7 s**, from 21:24:00 Brussels on 27 Dec 2026 to 03:48:07 Brussels on 28 Dec 2026.

In that scope, the verified own-fleet mined Evidence A 60 s windows are **5,002.93 tx/s** (dual-node, 21:36:30–21:37:30), **5,355.72 tx/s** (dual-node, 22:36:30–22:37:30), and **4,473.68 tx/s** (desktop node only, 23:46:30–23:47:30). Those windows sit in the **4,473.68–5,355.72 tx/s** range.

**This is not a finding that Kaspa is AI-ready, and it is not a finding that TN14 is AI-ready.** Those labels are broader than the branch, the span, the operator count, and the workload that were tested. The rest of this section separates what the run showed from what an AI-readiness claim would still have to show.

The operational stops during the run were local. Linux was stopped at 22:55 because `/` was at about 15.40 GiB, as recorded in the earlier stop entry. The Mini PC node was stopped at 01:05 because C: was at 15.75–16.33 GB. The desktop node was stopped at 03:48 because C: was at 15.19–15.23 GB. Desktop wave3 shards had also been interrupted by the RAM guard, whose lowest supervisor `availRamMB` is 279 MB at 00:24:29. None of those run-time stops is a logged kaspad crash, and none crossed the 15 GB floor during the run.

### 1. What this `v2.3.0-tn14.1` run actually showed

**Scope.** One operator, with AI assistance, used three hosts. The mix was wave3 P2SH on Linux (120 workers) and the 3-year-old desktop gaming PC (384 workers), plus normal multi-tier fee lanes, midnight lanes, step3, and defenders. The configured end was first 05:24:00, then extended at 00:08:00 to 12:00:00. The run ended before 12:00 because the desktop disk guard stopped the last running node.

**Recorded wave3 counters.** Completed wave3 cycle records: Linux 19 records, 1,017,982 submitted, 48,193 rejected; desktop 120 records, 93,755,301 submitted, 963,906 rejected; both hosts 139 records, 94,773,283 submitted, 1,012,099 rejected; shard failures 0. These are submitted counts, not mined counts. They omit the desktop cycle that started at 23:43:08 and was still open when the supervisor was restarted at 00:08:00. Midnight, normal-500, and step3 counters are not cleanly separable for this span, so they are not added here.

**Evidence A.** Accepted ids were read from the virtual chain and classified to our lane address sets.

| Window (Brussels) | Nodes | Own-fleet mined tx/s |
| --- | --- | ---: |
| 21:36:30–21:37:30 | Linux and desktop, 0 divergence | 5,002.93 |
| 22:36:30–22:37:30 | Linux and desktop, 0 divergence | 5,355.72 |
| 23:46:30–23:47:30 | Desktop only | 4,473.68 |

The two dual-node windows agreed, with 0 divergence. The 23:46 window is not a dual-node check, because the Linux node was already stopped.

**Network samples, kept separate.** Desktop-node accepted network 60 s samples while desktop senders were still running are **6,404.05 tx/s** at 01:06:10, **8,145.67 tx/s** at 00:57:48, and **8,446.60 tx/s** at 03:23:07, each with 0 red blocks in that sample. The 30 s sample at 01:06:10 was 5,831.93 tx/s. A figure of 9,022 tx/s was not found in the saved artifacts. These samples include transactions that are not our own fleet. They are not Evidence A own-fleet rates.

**Red blocks.** The desktop red-block sample at 23:49:59 was 0 red of 2,807 blocks over 5 minutes, and 0 red of 300 blocks over 30 seconds. Per-miner efficiency in that 5 minute sample was 100% for own-desk-miner (999 blue), public-miner-1 (585), public-miner-2 (511), own-mini-miner (438), public-miner-3 (259), and public-miner-4 (15). Linux chain telemetry recorded red blocks in several 30 s windows between 21:30 and 22:37, including 3 at 21:30:28, 2 at 21:32:29, and 3 at 22:36:27.

**What did not fail in the logs, stated narrowly.** No kaspad crash is logged in this run record. That is not the same as an uninterrupted run. Around 22:00 the Linux virtual machine paused. After it resumed, the Linux node was reachable but not synced. The earlier recovery entry records IBD finishing at 22:30:43. Linux telemetry already reports synced true at 22:29:05, and the first later 30 s window with blocks is 22:30:08. The load was also not continuous on every host: Linux wave3 was interrupted by that pause and later by the 17 GiB guard, desktop shards paused on RAM, and the three nodes were stopped at different times.

**What hit limits first.** Local disks and desktop RAM, not a logged consensus crash. Early Linux supervisor `rootFreeGB` fell from 28.74 at 21:27:01 to 27.17 at 21:33:50, about 13.8 GiB/h. The launch entry recorded about 15 GiB/h from 21:30 to 21:40. Mini C: fell about 12.4–12.6 GB/h in the evening checks. Desktop C: fell from 115.26 GB at 21:20:18 to 52.14 GB at 01:50:15, about 14 GB/h. The desktop RAM low is 279 MB at 00:24:29.

### 2. How we ran and verified it

Worker addresses were kept isolated per host and lane (Rule 22). Evidence A used `getVirtualChainFromBlock` accepted transaction ids, classified by output script to each lane's address set. While the Linux node was up, the 21:36 and 22:36 windows were checked on both the Linux node and the desktop node. Automatic top-up checked the wave3 pools (Rule 19). Disk and RAM guards paused shards before the 15 GB floor (Rule 13). Public peers and public miners are recorded only as anonymized labels.

That method is part of the limit of the result. Sustaining the verified windows used custom sharding, pre-split worker pools, and local RAM and disk supervisors. It was an operated test rig, not an unattended agent using a simple wallet interface.

### 3. Why each host stopped

**Linux host.** Linux wave3 kept hitting the 17 GiB guard after the VM pause. At 22:53–22:55, `/` was about 15.40 GiB, and the Linux senders and Linux node were stopped so the 15 GB floor would not be crossed. Linux kaspad stopped at 22:55:10. At 23:43 the stopped Linux node data directory was deleted after approval, and `/` then had 122 GB free.

**Mini PC.** A local disk guard stopped the Mini node before the floor. The 01:04:23 sample was 15.75 GB. The guard logged KASPAD_STOPPED at 01:05:14 at 16.33 GB. The floor was not crossed during that stop.

**3-year-old desktop gaming PC.** The 2,000 MB RAM guard pause-thrashed the 8 wave3 shards. At 23:40 the pause was lowered to 1,000 MB, with resume at 1,300 MB. Later RAM pauses still happened. RAM pressure paused shards. It did not stop the node by itself. Desktop C: reached 15.19 GB at 03:47:48. The disk guard began stopping desktop kaspad at 03:47:49 at 15.19 GB. The node log records the stop at 03:48:07, and the guard logged KASPAD_STOPPED at 03:48:10 at 15.23 GB.

At 09:14 Brussels on 28 Dec, the desktop TN14 node data directory measured 175.86 GB. That is a size after the run, and after the desktop node had been started again at 09:09, so it is not a measurement taken at 03:48.

### 4. What "AI-ready" would require, and why this run does not establish it

An AI-readiness claim would be a claim about unattended, adversarial, long-running agent traffic across the software people would actually deploy. This run tested one coordinated operator, on one public testnet build, for 6 h 24 min 7 s, with bespoke sender tooling. The gaps below are why the broad label is rejected.

1. **Branch and environment boundary.** The node version recorded by telemetry is `2.3.0-tn14.1`, on public TN14. The result says nothing about mainnet, other branches, or later upgrades. A testnet result also does not carry mainnet fee pressure, mainnet peer mix, or mainnet operational constraints.

2. **24/7 storage and pruning.** Agentic workloads, if they became continuous, would not stop at 6 hours. At the free-space burn measured on these hosts, about 12–15 GB/h in the logged stretches, a consumer SSD can reach a 15 GB protection line within hours if it starts with limited free space. Time-to-floor depends on starting free space. One desktop interval, 01:50:15 to 02:00:16, fell faster, by 15.87 GB in about 10 minutes. This run measured time-to-floor on our hosts. It did not measure whether pruning stabilizes consensus database size over multiple days under sustained load.

3. **Multi-operator and adversarial contention.** One coordinated operator with zero-overlap worker lanes is a different problem from many independent agents competing for block space. This run did not test conflicting spends, replacement races, orphan floods, malformed transactions, or mempool eviction under hostile competition. Those are the conditions an open agent ecosystem would create, and they were outside this run. Unpatched private-triage triggers were deliberately kept off public TN14.

4. **Latency, tail latency, and fee predictability.** High raw tx/s is not the same as predictable settlement. Uses such as micropayments, API metering, or tool-call receipts would need confirmation-time percentiles, including p95 and p99, and fee estimates that stay usable under bursty competition. This run did not produce a verified p95/p99 confirmation or fee-predictability result, so it cannot support a readiness claim on that axis.

5. **Security hardening.** Four upstream security advisories remain in triage in the advisory record checked on 27 Dec, with no upstream reply and no patched version recorded there. Their identifiers are omitted here. An autonomous agent ecosystem is adversarial by default. A throughput run that avoided those triggers does not show that the node is hardened for that setting.

6. **Client, RPC, and wallet ergonomics.** The verified rates depended on custom sharding, pre-split UTXO pools, top-up daemons, and local RAM and disk supervisors. A readiness claim for agents would need simple, self-healing RPC and wallet behavior that an agent can use without an operator watching disk, RAM, and UTXO depth. That was not tested.

7. **Workload and programmability fit.** The measured mix was UTXO transfers and wave3 P2SH lanes, alongside other lanes whose submitted totals are not cleanly separable here. It was not a scale test of complex covenant or contract-state contention, and it was not a scale test of layer-2 settlement verification.

Taken together, the run is evidence that this build, on this public testnet, carried one operator's orchestrated mixed load across a 6 h 24 min 7 s span, with verified own-fleet mined rates in three 60 s Evidence A windows, until our own disks and desktop RAM forced stops. The span was not continuous on every host. It is not evidence for a general AI-readiness label.

### 5. What we do not conclude

- We do not conclude that Kaspa is AI-ready, or that TN14 is AI-ready.
- We do not extend the result beyond `v2.3.0-tn14.1` on public TN14, beyond one operator, or beyond this 6 h 24 min 7 s span.
- No network limit is claimed.
- Accepted network samples are not own-fleet mined rates.
- The recorded submitted totals are incomplete for the unclosed desktop cycle from 23:43:08 to 00:08:00.
- "Zero red blocks" is not true for every sample.
- "No interruption" would be too strong, because the Linux node was unsynced after the VM pause and then caught up.
- During the run, no host was observed below 15 GB. That statement is about the run. After the wrap-up, the Mini PC node was started again at 09:13. A later check at 09:35:08 Brussels, outside the run logs, found Mini C: at 13.405 GB free, below 15 GB, with that node still running. That later state is outside the run result and was not changed by this revision.

### 6. What to test next

Do not blindly repeat the same disk-bounded endurance run on the same tight disks. During the run, the local disk guards stopped each host above the 15 GB floor: Linux at about 15.40 GiB, the Mini PC at 15.75–16.33 GB, and the 3-year-old desktop gaming PC at 15.19–15.23 GB. Repeating that without more disk headroom would mostly measure the same local storage limit again.

**Did this run test the security advisories at scale?** No. The 21:24–03:48 span tested clean high-TPS mixed load on public TN14. It did not exercise the four open security-advisory bug classes at scale on public TN14. Those four open advisories cover mempool dual-membership and eviction, ancestor-conflict replacement, and orphan and replacement churn. They were checked in isolated local devnet reproductions, not as at-scale public TN14 tests. The public scaled-load campaign is a separate question from those trigger tests. Unpatched triggers stay off public TN14 unless there is an explicit operator go-ahead.

The next tests should go beyond AI-readiness. Priority order:

1. **Multi-day steady-state pruning and disk stabilization.** With enough SSD headroom, hold sustained load for 24–72 hours and measure whether the consensus database and its storage flatten or keep growing linearly. This run only measured time until the 15 GB protection line on disks that were already tight.

2. **Fee market, mempool eviction, and confirmation latency under real multi-sender contention.** Use independent senders that can conflict and compete on fees, not only zero-overlap lanes. Log confirmation latency at p50, p95, and p99, plus eviction, by fee tier. This run did not establish those percentiles.

3. **At-scale testing of the open security-advisory bug classes.** This was not run at scale on public TN14. Before any such test, the operator should decide explicitly whether it belongs on a multi-node local TN14 devnet or on public TN14. Until that decision, keep those triggers off public TN14.

4. **Live-load sync catch-up, node restart recovery, and public-peer resilience.** Measure how quickly a syncing node catches up while multi-thousand tx/s is live, and how anonymized public peers behave through that catch-up and through a node restart. The 22:00 Linux VM pause showed a temporary loss of sync, but it was not a designed catch-up or restart test.

5. **Targeted upstream regression verification.** When PRs #1150 or #1221, or a new tn14 release, lands, rerun the relevant checks rather than repeating the same endurance shape.

Otherwise, hold at modest public-node and CPU-miner participation while watching upstream for replies or fixes.

The recommendation is to reject the broad AI-ready label, keep the result scoped to `v2.3.0-tn14.1` and this run, and choose the next test from the list above rather than repeating the disk-bounded endurance run.


## Independent Grok Build Cross-Audit

*Run 28 Dec 2026 morning, Brussels, with the local Grok Build CLI on the 3-year-old desktop gaming PC, non-interactively (`--prompt-file`, headless plain output). The audit was read-only. It compared both final sections with the Linux cycle, supervisor, telemetry and Evidence A files, and with the desktop cycle, supervisor, disk-guard, Evidence A and peer-health files.*

Exact verdict: **PASS WITH CORRECTIONS.**

The auditor reported that the two audited sections were byte-identical, and that cycle totals, Evidence A rates, desktop disk samples, and the cited Linux red-block examples matched the logs. It confirmed that Evidence A own-fleet windows were not conflated with accepted network samples, that 9,022 tx/s was not found as a verified rate, and that no raw disk sample in the supplied logs was below 15 GB.

Corrections it raised, and what was done:

- Desktop RAM minimum. The reports said the lowest supervisor `availRamMB` was 608 MB at 02:02:45. The supervisor log minimum is **279 MB at 00:24:29**. Both reports now say that, and keep 706 MB and 608 MB as later readings.
- Linux early disk readings. The supervisor `rootFreeGB` series is 28.74 at 21:27:01, 27.79 at 21:30:03, 27.32 at 21:33:05 and 27.17 at 21:33:50. The earlier launch-entry readings 28.14 GiB at 21:30 and 25.61 GiB at 21:40 are now labeled as that earlier entry, not as supervisor samples.
- Accepted-sample range. The 6,404.05–8,446.60 sentence is now limited to the 60 s samples. The 30 s sample of 5,831.93 tx/s at 01:06:10 is stated separately.
- Operator name. The auditor flagged the operator name in the two new sections. Those two mentions now say "the operator".
- "All three hosts while TN14 was still accepting the load." That sentence is now qualified. The desktop node stop came after the desktop senders had stopped, and the 03:43:30 network sample was 372.85 tx/s.

Not changed, with the reason:

- 15.40 GiB, the 22:55:10 Linux stop, the 22:30:43 IBD finish, the 03:48:07 node-log stop, 122 GB, and the desktop block-sample rates are carried from earlier entries in the same run log. The auditor did not find them in the cycle and guard files it was given. They are not contradicted by those files. The guard log records KASPAD_STOPPED at 03:48:10, which the wrap-up already distinguishes from the 03:48:07 node-log stop.
- 175.86 GB is the desktop TN14 node data directory size measured at 09:14 Brussels on 28 Dec. It is not stored in the run logs. The conclusion already says it is a post-run measurement, after the desktop node had been started again at 09:09.
- Wrap-up free-space readings of 31.63 GB on the desktop and 20.33 GB on the Mini PC were measured during the morning wrap-up, after the overnight stops. They are later than the overnight samples.
- The Mini PC raw disk log was not in the audit bundle. The Mini floor conclusion rests on the earlier Mini stop entry, whose lowest quoted reading is 15.75 GB.
- The disclaimer link is present in both reports. The auditor noted that the disclaimer file was not copied into the audit bundle.



### Second Grok Build pass

Exact second-pass verdict: **PASS WITH CORRECTIONS.**

The second pass confirmed that the five earlier corrections were present in both reports, and that the two reports matched each other. It raised two further points, both applied:

- Desktop free space after the stop. The wrap-up had treated the morning 31.63 GB reading as the recovery from about 15.2 GB. The earlier stop entry already records 39.448 GB at 03:48:54 and 36.777 GB at 03:49:08. The wrap-up now says that, and says the later drop to 31.63 GB was not investigated.
- Linux IBD time. The conclusion now keeps 22:30:43 as the earlier recovery-entry time, and adds that telemetry reports synced true at 22:29:05 and the first later 30 s window with blocks at 22:30:08.



### Revised-conclusion audit, 28 Dec 2026

A fresh read-only Grok Build pass audited the revised conclusion before the "What to test next" expansion. Exact verdict: **PASS WITH CORRECTIONS.** It confirmed that the revision rejects a broad AI-ready label, that the scoped figures match the logs, and that Rule 15 checks in the conclusion were clean. Applied corrections: call the three Evidence A windows 60 s windows; replace "about six and a half hours" with 6 h 24 min 7 s; narrow "absorbed ... for several hours"; qualify the 12–15 GB/h time-to-floor sentence by starting free space; drop the unsupported "supporting datapoints" clause; restore "about" on the Linux 15.40 GiB stop; and source the later Mini C: 13.405 GB reading as a 09:35:08 check outside the run logs.

A second read-only pass audited the expanded "What to test next" section. Exact verdict: **PASS WITH CORRECTIONS.** It confirmed the AI-ready rejection, the statement that the 21:24–03:48 run did not test the four open security-advisory bug classes at scale on public TN14, the log-backed figures, and Rule 15 in both conclusions. Applied corrections: the bug-class sentence now says four open advisories cover those classes, instead of listing three phrases as if they were four; section 6 now says "about 15.40 GiB". The advisories report alone says the isolated local devnet reproductions are recorded in this repository, which matches the devnet-evidence directory there. "Remain in triage" is kept because the advisory summary records all four as still in triage, with no patched version. PRs #1150 and #1221 are public pull requests, not private advisory identifiers.


---
[Disclaimer](../DISCLAIMER.md)
