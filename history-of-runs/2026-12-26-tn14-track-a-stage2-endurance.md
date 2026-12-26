# TN14 Track A Stage 2 endurance, 26 Dec 2026 (run with Grok Bot)

- Run with Grok Bot.
- Desk PC and Mini PC: Windows 11 Pro. Orchestration and this log: Linux.
- Network: public Kaspa Testnet-14, node version `v2.3.0-tn14.1`. No mainnet node was used.
- Times are Brussels local time, to the second.
- Evidence A means mined accepted non-coinbase transactions counted from our own desk node with `getVirtualChainFromBlock` over the run window. Local submit acceptance is not used as the success measure.
- This is an endurance log, not a new throughput ceiling.

## Why Stage 1 PQ landed at the end

In Stage 1, the 32 `OpBlake2s` locks and 32 spends were mined only at `10:49:02` to `10:49:03`.

The same runner submitted its 64 KB payload rail from the start, and those payload transactions were mined from `10:43:02`. A later mixed check also submitted PQ locks at the start of its window, at `11:04:39`, while most of those locks and spends were mined only at `11:06:13` to `11:06:15`. Startup delay is not the cause.

The Stage 1 lock output was 0.25 tKAS, and the change output was small. The recorded mass was about 40,306, with a fee of about 214,700 sompi. That fee per mass was well below the Stage 1 congestion feerates, about 178 normal and about 354 priority. The locks were accepted and waited in the mempool until the higher-fee traffic eased. The spends depend on the lock outputs, so they were mined immediately after those locks.

## Fix

We seed one 20 tKAS `OpBlake2s` lock per PQ lane before the window, then spend each lock into the next `OpBlake2s` lock. Each chained spend is both a spend and a new lock, and the locked amount stays large enough that a small change output does not dominate storage mass.

A 90-second mixed check, `11:15:21` to `11:17:00`, mined chained PQ spends from `11:15:22` through `11:16:56`.

## First 15-minute endurance

The run process started at `11:17:37`. The Evidence A window is `2026-12-26 11:17:46` to `2026-12-26 11:33:11`, 925.1 s including a 24.11 s drain after the 900 s submission period. The mempool was 0 at the end.

| Measure | Value |
|---|---|
| Chain blocks | 4,835 |
| Blue blocks | 8,634 |
| Red blocks | 0 |
| Mined accepted non-coinbase txs | 354,350 |
| Sustained mined tx/s | 383.04 |
| Peak txs in one block | 211 |
| Payload | 346.5 MB |

| Rail | Mined accepted |
|---|---|
| p2pk | 161,676 |
| priority_5x | 12,174 |
| priority_25x | 2,970 |
| churn | 8,033 |
| bulk_32kb | 5,160 |
| argent | 52,964 |
| ksd_swap | 34,670 |
| tictactoe | 35,998 |
| ksd_mint | 7,320 |
| agenc | 4,656 |
| payload_64k | 1,760 |
| PQ p2sh spends | 13,105 |
| PQ payload32k spends | 2,408 |
| PQ prio25x spends | 8,582 |
| Mined, not in our rail lists | 2,874 |

The 32 seed locks were submitted at `11:17:42`, before the window opened, so they are not counted inside it. Later chained spends create the next lock.

PQ spends mined by minute:

- p2sh: 11:17=49, 11:18=241, 11:19=275, 11:20=289, 11:21=425, 11:22=436, 11:23=734, 11:24=708, 11:25=854, 11:26=952, 11:27=1091, 11:28=1232, 11:29=1339, 11:30=1313, 11:31=1534, 11:32=1633. First `11:17:47`, last `11:32:47`.
- prio25x: 11:17=36, 11:18=204, 11:19=227, 11:20=257, 11:21=346, 11:22=349, 11:23=505, 11:24=524, 11:25=591, 11:26=650, 11:27=716, 11:28=772, 11:29=838, 11:30=823, 11:31=890, 11:32=854. First `11:17:47`, last `11:32:47`.
- payload32k: 11:17=16, 11:18=78, 11:19=85, 11:20=93, 11:21=130, 11:22=154, 11:23=269, 11:24=253, 11:25=296, 11:26=381, 11:27=430, 11:28=223. First `11:17:48`, last `11:28:41`. This lane then stopped, with 13,117 insufficient-funds rejects.

Other early stops in this window: payload_64k ended at `11:21:32`, bulk_32kb last mined in the 11:23 minute, agenc last mined in the 11:25 minute, and ksd_mint last mined in the 11:31 minute.

The plain PQ spends mined across the window. The payload32k PQ lane did not.

## Follow-up endurance after more funding

We raised the payload32k seed to 40 tKAS from two inputs, raised payload_64k funding, and raised the bulk_32kb and agenc lane amounts. The follow-up process started at `11:38:05`.

Evidence A window: `2026-12-26 11:38:14` to `2026-12-26 11:53:42`, 927.77 s including a 26.08 s drain. The mempool was 0 at the end.

| Measure | Value |
|---|---|
| Chain blocks | 4,652 |
| Blue blocks | 9,091 |
| Red blocks | 0 |
| Mined accepted non-coinbase txs | 132,253 |
| Sustained mined tx/s | 142.55 |
| Peak txs in one block | 53 |
| Payload | 973.75 MB |

| Rail | Mined accepted |
|---|---|
| p2pk | 570 |
| priority_5x | 166 |
| priority_25x | 130 |
| churn | 8,176 |
| bulk_32kb | 15,360 |
| argent | 36,826 |
| ksd_swap | 17,616 |
| tictactoe | 18,952 |
| ksd_mint | 3,893 |
| agenc | 8,190 |
| payload_64k | 7,040 |
| PQ p2sh spends | 5,634 |
| PQ payload32k spends | 1,720 |
| PQ prio25x spends | 4,472 |
| Mined, not in our rail lists | 3,508 |

All three PQ spend lanes were mined in every minute from 11:38 through 11:53:

- p2sh: 11:38=166, 11:39=253, 11:40=204, 11:41=229, 11:42=212, 11:43=245, 11:44=238, 11:45=320, 11:46=482, 11:47=549, 11:48=555, 11:49=503, 11:50=497, 11:51=517, 11:52=521, 11:53=143. First `11:38:15`, last `11:53:15`.
- payload32k: 11:38=42, 11:39=70, 11:40=76, 11:41=56, 11:42=73, 11:43=59, 11:44=55, 11:45=75, 11:46=150, 11:47=170, 11:48=188, 11:49=166, 11:50=161, 11:51=161, 11:52=176, 11:53=42. First `11:38:16`, last `11:53:15`. Rejects: 0.
- prio25x: 11:38=162, 11:39=198, 11:40=191, 11:41=183, 11:42=189, 11:43=208, 11:44=219, 11:45=249, 11:46=350, 11:47=396, 11:48=420, 11:49=375, 11:50=408, 11:51=414, 11:52=399, 11:53=111. First `11:38:14`, last `11:53:15`.

The covenant families and bulk_32kb also had mined transactions in every minute from 11:38 through 11:53.

This follow-up did not keep every rail going. payload_64k last submitted at `11:46:45`. p2pk mined only 570 transactions, almost all at 11:53. priority_5x mined 166 and priority_25x mined 130, mostly at 11:53. The regular sender wallets had already been used heavily in the first endurance. We do not call this follow-up a clean full multi-rail endurance.

## Health

The desk PC kept one TN14 node. The Mini PC stayed observer-only. After the follow-up, at `11:54:18`, the endurance runners had exited.

| When | Desk free RAM | Desk CPU load | Desk node memory | Mini free RAM | Mini CPU load | Mini node memory |
|---|---|---|---|---|---|---|
| 11:17:23 / 11:17:28, before | 14,771 MB of 32,452 MB | 35% | 4,203 MB | 2,155 MB of 12,171 MB | 47% | 5,106 MB |
| 11:35:48 / 11:35:45, after first window | 14,611 MB | 48% | 4,597 MB | 2,311 MB | 9% | 5,201 MB |
| 11:55:45 / 11:55:49, after follow-up | 13,786 MB | 56% | 5,252 MB | 2,058 MB | 13% | 5,444 MB |

If this log is noise, please let us know and we will stop.
