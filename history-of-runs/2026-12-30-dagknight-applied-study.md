> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Applied DAG Knight, 30 Dec 2026

Closed-lab reading of the applied specification and the `dagknight` branch. No public test network was contacted. No mainnet. No block was mined in the window this page covers. Not a rate.

Public study: [kaspa-dagknight-study](https://github.com/STP-KAS/kaspa-dagknight-study).

## Pins

| Source | Commit | Commit time (UTC) | Subject |
| --- | --- | --- | --- |
| kaspanet/dk-applied `master` | `2e53dd7df721ffc436ff29a03ce7f09a54504d45` | 2026-12-30 20:13:43 | `initial publication` (only commit) |
| kaspanet/rusty-kaspa `dagknight` | `9e266408ab010890f31fb47a17571628010686e4` | 2026-12-30 01:38:17 | `DAGKnight reroute logic (#1200)` |

`master...dagknight` at that tip: 134 commits ahead, 25 behind, 90 files, status diverged. The spec commit is newer than the branch tip.

Michael Sutton, 30 Dec 2026 21:02:24 UTC, [2138380205916103077](https://x.com/michaelsuttonil/status/2138380205916103077), and the reply [2138380208923378005](https://x.com/michaelsuttonil/status/2138380208923378005). He names Diamond coloring, rerouting, an incremental UMC algorithm, a weak-conflict shortcut, a pruning design, and integration with rewards and difficulty adjustment. He says the Rust branch was aimed at a test network that is not public, and that this publication is not launching that network.

## Build

Release build of `kaspad` and `rothschild` from that Rust pin, locked, six jobs.

| Step | Start | End | Exit |
| --- | --- | --- | --- |
| First attempt, no libclang path | 22:16:05 +01:00 | 22:17:50 +01:00 | 101, bindgen could not find libclang |
| Second attempt, libclang set, no protoc | 22:19:40 +01:00 | 22:21:56 +01:00 | 101, `kaspa-p2p-lib` could not find protoc |
| Third attempt, libclang and protoc 29.3 both set | 22:22:31 +01:00 | 22:26:06 +01:00 | 0, release profile, 3m 34s |

`kaspad` sha256 `4C34B5FC73349C0CCE377AA1CD8DA81BBCE24168739C4E49EC73F76961BCBC05`. `rothschild` sha256 `28FD36FD120794A60875E978ED08C9768012602E7AFEF4C54554C6A8CC8B17CC`. Source HEAD at the build was the pin above. Free disk after the build: 39.85 GB at 22:26:18 +01:00. The already-running public-testnet processes were not restarted.

## Cross-audit, before any node

An independent pass of the two pins held the activation serde (`0` is always-on), the integer rank search, the missing-rank reroute skip, cascade acceptance from a non-negative virtual score, the square-root work deficit inside that score, the absence of the note's unit-count allowance on the live path, the conjectured witness cap, the absence of the 30 Sep weak-conflict cut, the pruning deletions, and the mainnet panic.

One draft claim failed. A full packet does not stop Diamond search in this pin. The single-parent return and the score cutoff do exist.

Header blue work is the topology store. Header blue score is the coloring store, the fixed-width count along the DAG Knight selected parent. Both use the same block-rate `ghostdag_k`. There is no info log that the v2 sink search is on. The check is a block whose coloring selected parent differs from its topology selected parent.

Closed network, both readings: `--devnet` plus an override file whose only field is `dagknight_activation` set to `0`. The suffix the branch reserved for its unpublished test network is a different genesis. This lab does not use that id.

## Process starts

Value flags on this pin require `=`. At 22:26:49 +01:00 a start with a space after `--listen` exited before it opened a socket.

At 22:27:30 +01:00 a start with an unspecified listen address reached gRPC, P2P, and both wRPC sockets. The log then recorded publicly routable interface addresses into the local store, on the network's default peer port, which is not the configured listen port. DNS seeding was off and UPnP was off. Outbound target was 0. The process was stopped at about 22:28 +01:00. No block was mined. The fresh datadir was deleted. The raw addresses are not in this page. Local note for stp: `EMAIL-STP-FINDING.md` on the desk, not in this repo.

At 22:28:32 +01:00 the replacement process bound the private LAN address. The log after that banner has no publicly-routable line. gRPC and both wRPC sockets are loopback. Outbound target is 0. Inbound slots are 1. The inbound firewall allow for this binary, Private profile only, was refused by the OS at 22:26 (`Access is denied`). Loopback on this host does not need it. A second machine cannot connect until that rule exists.

## Not in this page

No miner was attached. No wallet was created. No transaction was submitted. No second node was started. Highest observed under this setup: the process reached its listen sockets, and one of those starts wrote public interface addresses into a datadir that was then deleted. That is not a consensus measurement.

The paragraphs above are the window before 22:36 +01:00. They are not rewritten. Run 1 is the next section.

## Run 1, one node, linear chain

Closed devnet, same pin `9e266408ab010890f31fb47a17571628010686e4`, same override file (`dagknight_activation` = `0`). One process. No peer. Not a rate. Not a DAG Knight ordering result. The public copy is [run 1](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-30-run1-linear.md).

At 22:36:53 +01:00 `rothschild` from that pin connected to the closed node's loopback RPC, wrote one new lab key, and exited. The key is not in this repo.

At 22:37:20 through 22:37:26 +01:00 an external miner (`kaspa-miner` 0.2.6, 1 CPU thread) found 13 blocks. The node rejected all 13 with "node is not synced". That miner had one RPC connection, to this closed node. It was stopped. No block from that probe was accepted. The node was then restarted at 22:39:07 +01:00 with the pinned testing switch `--enable-unsynced-mining`. The log after that banner has no publicly-routable line. The already-running public-testnet processes were not restarted.

Mine window 22:39:42 through 22:40:28 +01:00. Same miner binary, 1 CPU thread, `--mine-when-not-synced`. Miner log: 129 found, 129 submitted successfully, 0 failures. Node accept lines from 22:39:44.192 through 22:40:28.859: 33 lines, sum 129. Processed block counts: 19 + 24 + 28 + 23 + 30 + 5 = 129. The last 5 are inside that 129. The miner connection closed at 22:40:28.258. One accept line of 3 blocks landed at 22:40:28.859.

| Window end (+01:00) | Span | Blocks | Parents | Mergeset |
| --- | --- | --- | --- | --- |
| 22:39:47.325 | 10.00s | 19 | 1.00 | 1.00 |
| 22:39:57.334 | 10.01s | 24 | 1.00 | 1.00 |
| 22:40:07.345 | 10.01s | 28 | 1.00 | 1.00 |
| 22:40:17.349 | 10.00s | 23 | 1.00 | 1.00 |
| 22:40:27.364 | 10.02s | 30 | 1.00 | 1.00 |
| 22:40:37.378 | 10.01s | 5 | 1.00 | 1.00 |

The first window started after the miner, at 22:39:42. The miner was stopped at 22:40:28, so the 5-block window is the tail of this run. Every window in the table has 1.00 transactions per block. Coinbase only. No ordinary transaction. No second node. Later sections are later runs.

Highest observed under this setup: 30 blocks processed in the 10.02s window ending 22:40:27 +01:00. One node, one CPU thread, no peer, linear chain. Not a network rate.

A single-parent chain is what GHOSTDAG would also produce. There is still no info log that the v2 sink search is on. The process staying up shows that the override file parsed. The ordering check was not observed: no block in this run was shown to have a coloring selected parent different from its topology selected parent.

Visible datadir files summed to 194965 bytes at both ends of the miner window. That delta is not the block count. Free disk 40.92 GB at 22:40:28 +01:00 and 40.89 GB at 22:43:18 +01:00.

## Run 2, one host, two processes, one merge

The public copy is [run 2](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-30-run2-partition.md). Same pin, same override, same `--devnet`. One host, two processes. Not two machines. The private-profile firewall allow is still refused. The cut is a process stop, not a packet filter. Not a rate. Not a DAG Knight ordering result.

The log's "UTXO-validated blocks" field is `chain_block_counts`. This section calls it chain-blocks.

Joiner started 22:49:26 +01:00 and both logs show the peer at 22:49:26.237. Joiner window ending 22:49:36.234: 129 blocks, 1.00 parents, 1.00 mergeset, 129 chain-blocks. Detail: orphaned 100, orphaned 28, unorphaned 128, one accepted via relay. No publicly-routable line on the joiner.

Listener connection reset at 22:50:22.631. Joiner stopped at 22:50:23.

Listener alone, 1 CPU thread, 22:50:43–22:51:03: miner 49/49/0. Accept sum 49. Windows 14 + 27 + 8 = 49, each 1.00 parents and 1.00 mergeset.

Joiner restarted 22:51:24 with no dial. No peer. No publicly-routable line. A second lab key, not written here. Miner 1 thread, 22:51:41–22:52:01: 66/66/0. Accept sum 66. Windows 12 + 35 + 19 = 66, each 1.00 parents and 1.00 mergeset.

Isolated process stopped 22:52:25. Dial again at 22:52:27. Peer timestamp on both logs 22:52:27.613. At 22:52:28.630 the listener logged 1 relay accept, 65 orphaned, 65 unorphaned, and its processed line at 22:52:27.993 says 66 chain-blocks. The joiner logged 1 relay accept, 48 orphaned, 48 unorphaned, and the window ending 22:52:37.611 says 49 blocks and 0 chain-blocks. The joiner kept its own selected chain. Relay detail lines are 1.017s after the dial. That is one host, including a process that had just opened its datadir.

Read-only store pass after the heal, before the next miner: 246 level-0 rows on each process, in both the topology store and the coloring store. Selected parents equal on all 246. No blue-set length above 1.

Merge mine on the listener, peer connected, 1 thread, 22:53:49–22:53:58: miner 23/23/0. Listener window ending 22:53:58.058: 20 blocks, 1.05 parents, 3.45 mergeset, 20 chain-blocks. Next window: 3 blocks at 1.00. 20 + 3 = 23. 1.05 over 20 headers is 21 direct parents, so one block has 2 parents. 3.45 over 20 is a mergeset-size sum of 69, so that block's mergeset size is 50 if the other 19 are size 1. Joiner window ending 22:53:57.670: 19 blocks, 1.05 parents, 3.58 mergeset. Next window: 4 at 1.00. 19 + 4 = 23. Those printed averages match 20 parents and mergeset sum 68, the same size-50 block.

Store pass after the mine, both processes: 269 rows, 269 selected parents equal, 0 different. One row with blue-set length above 1. Max blue-set length 50 in the coloring store and 50 in the topology store. Max red-set length 0. No row whose lengths differ between the two stores. 269 - 246 = 23.

Coloring selected parent equals topology selected parent on every level-0 row read, including the merge block. Highest observed under this setup: that one block, 2 parents, mergeset size 50, both processes. Free disk 39.71 GB at 22:54:51 +01:00.

## Run 3, both processes mining while peered

Public copy: [run 3](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-30-run3-weave.md). Same two processes, peer still up. One host. Not two machines. Not a rate.

Two miners, one thread each, different lab keys, 22:56:52–22:57:17 +01:00. Listener miner 72/72/0. Joiner miner 87/87/0. Sum 159.

Listener processed windows: 39, 57, and 63 blocks (chain-blocks 39, 57, 62), parents 1.00, 1.02, 1.03, mergeset the same three figures. Sum 159. Joiner: 36, 57, and 66 blocks (chain-blocks 36, 57, 65), parents 1.00, 1.02, 1.03. Sum 159. The tables are not added; each process counts relayed blocks too. Chain-blocks sum to 158 on each process.

Store pass at 22:57:29: both processes 428 level-0 rows, up from 269. Selected parents equal on all 428. Difference count 0. Rows with blue-set length above 1: 4, was 1. Max blue-set length still 50. Max red-set length 0. No row whose lengths differ between the stores. Histogram: 3 rows at blue-set 2 and red-set 0, and the run 2 row at blue-set 50. Working set: listener 77.9 MB to 87.9 MB, joiner 64.2 MB to 76.0 MB. Free disk 39.69 GB at 22:57:29.

Coloring selected parent still equals topology selected parent on every level-0 row. Highest observed under this peered one-thread pair: 159 blocks processed by each process, and 3 new mergeset-size-2 blocks.

## Run 4, longer split, red-set length 144

Public copy: [run 4](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-30-run4-reds.md). One host, two processes. Process-stop cut at 22:58:47 +01:00. Not two machines. Not a rate. Devnet `ghostdag_k` in the pinned table is 124.

Listener alone, one thread, 22:58:48–22:59:58: miner 215/215/0. Windows 32+30+30+40+30+29+24 = 215, each 1.00 parents and 1.00 mergeset. Largest of those windows: 40 blocks in 10.00s ending 22:59:28.327.

Joiner, no dial, one thread, the other lab key, 23:00:16–23:01:01: miner 144/144/0. Windows 29+40+19+33+23 = 144. The 33-block window prints 1.03 parents and 1.03 mergeset (34/33).

Heal peer timestamp 23:01:11.320 on both logs. Listener window ending 23:01:18.410: 144 blocks, 0 chain-blocks, 1.01 parents. Joiner window ending 23:01:21.319: 215 blocks, 215 chain-blocks, 1.00 parents. The joiner took the listener's side. The listener did not take the 144 as chain-blocks.

Merge mine on the listener, 23:01:53–23:02:04: 35/35/0. Listener windows 17 (1.29 parents, 26.53 mergeset, 15 chain-blocks) and 18 at 1.00. Joiner windows 25 (1.20 parents, 18.36 mergeset, 23 chain-blocks) and 10 at 1.00. 17+18 = 25+10 = 35.

Store pass 23:02:16, both processes: 822 level-0 rows, up from 787. Selected parents equal on all 822. Difference count 0. Max blue-set length 50. Max red-set length 144. No row whose lengths differ between the stores. Histogram: 3 rows at blue-set 1 and red-set 144, 6 rows at blue-set 2 and red-set 0, 1 row at blue-set 50. The red-set length equals the 144 blocks the joiner submitted. Free disk 39.64 GB at 23:02:16.

Coloring selected parent still equals topology selected parent on every level-0 row, including the three rows with a red-set of 144. Highest observed under this setup: that red-set length.

## Run 5, peered weave, one thread against four

Public copy: [run 5](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-30-run5-skew.md). One host, two processes, peer already up. Not two machines. Not a rate. Distinct lab keys. No user transaction.

Listener miner, one thread, 23:09:34–23:11:09 +01:00: 265/265/0. Joiner miner, four threads, same clock: 1,099/1,099/0. Sum 1,364. Miner-printed hashrate samples: 1.34–1.40 Mhash/s on the one thread, 5.42–5.55 Mhash/s on the four.

Listener processed windows sum to 1,364 blocks and 1,349 chain-blocks. Largest window: 167 blocks in 10.01s ending 23:10:28.845. A 6-block tail ends 23:11:18.888. Joiner windows sum to 1,364 blocks and 1,347 chain-blocks. Largest joiner window: 160 blocks in 10.01s ending 23:10:21.786. On every window of both logs, the parents figure equals the mergeset figure, and the transaction count equals the block count. No disqualified-block line in the window.

Store pass after the stop, both processes: 2,186 level-0 rows, up from 822. Selected parents equal on all 2,186. Difference count 0. Max blue-set length still 50. Max red-set length still 144. Histogram: 3 rows at blue-set 1 and red-set 144, 40 rows at blue-set 2 and red-set 0, 1 row at blue-set 50. That is 34 new mergeset-size-2 rows. No row whose lengths differ between the stores. Working set: listener 127.1 MB to 193.6 MB, joiner 93.1 MB to 160.5 MB. Free disk 39.59 GB before and 39.53 GB after.

Coloring selected parent still equals topology selected parent on every level-0 row. Highest observed under this peered one-against-four setup: the 167-block window, and 34 new mergeset-size-2 blocks.

## Run 6, two keys, then inclusion

Public copy: [run 6](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-30-run6-tx.md). One host, two processes, peer up. Not two machines. Not a rate. Distinct keys. Each generator spent only its own outputs.

Phase 1, 23:14:59–23:15:24 +01:00, no miner. Both generators read devnet, block count 2,184, header count 2,184, DAA 2,184, one tip. Each printed 1.1 then 1.0 submits per second. No processed-block line, so inclusion was not measured in this phase.

Phase 2, 23:16:21–23:17:06. Listener miner 111/111/0. Joiner miner 136/136/0. Sum 247. Each process's windows sum to 247 blocks, 394 transactions, and 244 chain-blocks. 394 − 247 = 147 transactions above the one-per-block baseline that run 5 showed for coinbase-only blocks. Parents equal mergeset on every window. No disqualified-block line. The joiner generator printed one "not enough funds" line; its samples stayed near one per second.

Store pass after the stop, both processes: 2,433 level-0 rows, up from 2,186. Selected parents equal on all 2,433. Difference count 0. Max blue-set 50. Max red-set 144. Four new blue-set-length-2 rows (44, was 40). Free disk 39.48 GB at 23:17:08.

Coloring selected parent still equals topology selected parent on every level-0 row. Highest observed under this setup: those 147 transactions above the one-per-block baseline, inside the same 247 blocks on both processes.

## Run 7, debug restart, then 146 blocks

Public copy: [run 7](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-30-run7-debug.md). One host. Joiner stopped 23:19:12 +01:00 and started at debug 23:19:16 on the same datadir. The log says genesis was already in the consensus database. No publicly-routable line. Before any new block, `dk::sp:` lines were 0 while other debug lines were present.

Mine 23:20:30–23:20:53, one thread each. Listener 77/77/0. Joiner 69/69/0. Sum 146. Each process's windows sum to 146 blocks, 147 transactions, 145 chain-blocks. One window on each process prints parents above 1.00, and that figure equals the mergeset figure.

After the mine the joiner log, counted from the 23:19:16 banner, has 584 `dk::sp:` lines, 146 `Dagknight selected candidate` lines, 150 `Dagknight conflict` lines, and 24 `dk::tiebreak:` lines. The selected-candidate count equals the block count.

Store pass, both processes: 2,579 level-0 rows, up from 2,433. Selected parents equal on all 2,579. Difference count 0. One new blue-set-length-2 row (45, was 44). Max red-set still 144. Free disk 39.43 GB after the mine. Joiner returned to info at the 23:21:45 start banner.

The `dagknight` function ran, including 24 tie-breaks, and the stored selected parents still matched. Highest observed under this setup: that tie-break count during the 146-block mine.

## Run 8, fresh datadir, initial block download

Public copy: [run 8](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-30-run8-ibd.md). One host. The usual joiner was stopped at 23:23:00 +01:00. A fresh process dialed only the listener. Peer lines 23:23:04.368 and 23:23:04.369. IBD started 23:23:04.371, completed 23:23:06.067. Difference 1.696 seconds. Not two machines. Not a rate. No publicly-routable line.

The fresh process's one monitor window, ending 23:23:14.367, span 10.00s, counted 2,577 blocks, 2,725 transactions, 2,340 chain-blocks, 1.02 parents, 1.20 mergeset. The 10-second span includes idle time after 23:23:06.067. 2,725 − 2,577 = 148, equal to run 6's 147 above the one-per-block baseline plus run 7's 1.

Stores while the fresh process was up: both 2,579 level-0 rows, selected parents equal on all 2,579, difference 0, same histogram as run 7 (red-set 144 on 3 rows, blue-set 2 on 45, blue-set 50 on 1). The processed count 2,577 is not the row count. Datadir 17,464,932 bytes, deleted at 23:23:46. Free disk 39.40 GB with the copy and 39.48 GB after.

Coloring selected parent equals topology selected parent on the fresh store as well. Highest observed under this setup: 1.696 seconds from IBD started to IBD completed.

## Run 9, separate parameter set, short pruning depths

Public copy: [run 9](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-30-run9-prune.md). One host, two fresh processes. Not the pair from runs 1–8. That pair was left running and this pair did not dial it. Not two machines. Not a rate. No publicly-routable line.

The pinned devnet 10-block-rate constants are merge depth 36,000, finality depth 432,000, and pruning depth 1,080,000. This run set those three fields to 400, 100, and 300. The other blockrate fields stayed at the devnet values, including ghostdag k 124 and coinbase maturity 1,000. DAG Knight activation value 0. Retention days was not set.

Phase 1, 23:31:16–23:32:26 +01:00, one thread each: listener 220/220/0, joiner 205/205/0, sum 425. Each process's windows sum to 425 blocks, 425 transactions, and 422 chain-blocks. One completed line on each at 23:32:21.128: traversed 100, pruned 0. Store then: 427 level-0 rows, selected parents equal, 4 rows with blue-set length 2.

Phase 2, 23:33:55–23:37:01, same processes: listener 549/549/0, joiner 510/510/0, sum 1,059. Each process's later windows sum to 1,059 blocks. Chain-blocks 1,052 on the listener and 1,050 on the joiner. Eleven completed lines in all. Traversed steps 100, 200, …, 1,100. Every pruned field is 0. The last stats line, same on both: proof size 16,595, unique headers 1,101, pruning points in history 11, anticone 1. Each ghostdag-update line says 0 blocks.

Store after the eleventh pass: 1,486 level-0 rows on both, selected parents equal on all 1,486, 23 rows with blue-set length 2, max red-set 0. Phase 2 added 1,059 rows on top of 427. The two-row gap against submitted blocks (1,484) was already present after phase 1. Working set at 23:37:09: 548,626,432 and 534,069,248 bytes. Appdirs 18,314,807 and 18,311,835 bytes, deleted at 23:38:51. Free disk 39.27 GB after the delete.

Coloring selected parent equals topology selected parent on all 1,486 rows. Highest observed under this setup: eleven completed lines, the last at traversed 1,100 and pruned 0.

## Run 10, three processes, even split, no mine after reconnect

Public copy: [run 10](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-30-run10-trio.md). One host, three fresh processes. Not two machines. Not the pair from runs 1–8, and not run 9's parameter set. Stock devnet blockrate, DAG Knight activation value 0. The trio did not dial the long-running pair. No publicly-routable line. No error-level line. No panic line. No disqualified line.

Base mine 23:44:54–23:45:17 +01:00, one thread each: listener 72/72, dialer B 67/67, dialer C 72/72, sum 211. Partition at 23:45:19. Peers during the partition: 0. Side mine 23:45:23–23:46:07: listener 134/134, dialer B 131/131, dialer C 133/133, sum 398. Submitted across both phases: 609.

The listener was not restarted. Its windows sum to 609 blocks, 609 transactions, and 477 chain-blocks. The reconnect window ending 23:46:13 counted 274 bodies, 10 chain-blocks, and 1.00 parents. The next window counted 0 bodies and 133 chain-blocks. Dialer windows are incomplete because those processes restarted twice. Their window sums are 571 and 564 blocks. Do not add those sums to 609.

Store read at 23:46:27, all three databases: 611 level-0 rows, selected parents equal on all 611, difference 0, five rows with blue-set length 2, max red-set 0. Submitted 609 against 611 rows. The same two-row gap appeared on run 9. Miners were already stopped, so this run did not mine a block after the sides reconnected. The listener recorded two peer connection resets at 23:46:27.657. The dialers were not running at 23:49:11. No panic line.

Coloring selected parent equals topology selected parent on all 611 rows. Highest observed under this setup: that store, with max red-set 0.

## Other host, already in the study repo

Study commit `eabb459` landed before this desk's run 9 page. It adds Linux pages this desk did not produce. Linux run 02 reports a tie-break at rank 42 that selected the tip with blue score 62 rather than the tip with blue score 72. That page does not report a level-0 store comparison. This desk has not reproduced that split. Linux run 03 reports `simpa --test-pruning` exit 0 at 1 block per second, and a panic `InsufficientDaaWindowSize` at 10 blocks per second. Not this desk's measurement.

## Run 11, mine after the three sides reconnect

Public copy: [run 11](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-30-run11-merge.md). Same datadirs as run 10. One host, three processes. Not two machines. Not a rate. Dialers started again at 23:54:23 +01:00. Peers at 23:54:36: 2. One thread on the listener, 23:54:36–23:55:00, found 57, success 57.

Each process's windows sum to 57 blocks. Chain-block sums are 178 on the listener, 47 on dialer B, and 184 on dialer C. The first listener window, ending 23:54:44.421, counted 15 blocks, 136 chain-blocks, parents 3.87, mergeset 95.80.

Store reads at 23:55:09 and 23:58:03 agree. All three processes: 668 level-0 rows, 660 selected parents equal, 8 different, unparsed 0. 668 − 611 = 57. The probe's length-differ count is 5. Max coloring red-set 225. Max topology red-set 188. Of the 8 rows, 4 have coloring blue-set 5 and red-set 225 against topology blue-set 4 and red-set 188. Three have blue-set 6 and red-set 0 on both sides and still a different selected parent. One has coloring blue-set 4 and red-set 0 against topology blue-set 3 and red-set 1. No error-level line, no panic line, no disqualified line in that slice.

Coloring selected parent differs from topology selected parent on 8 level-0 rows. That is the first stored difference this desk has read. The probe does not report blue scores of those parents. Highest observed under this setup: those 8 rows, with coloring max red-set 225 and topology max red-set 188.

## Run 12, fresh datadir, initial block download of the run 11 chain

Public copy: [run 12](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-30-run12-ibd.md). One host. Not two machines. Not a rate. A fresh process dialed only the run 11 listener. IBD started 2026-12-31 00:00:39.727 +01:00 and completed 00:00:44.861. Difference 5.134 seconds. Headers reached 666 at 00:00:43.879. Blocks reached 666 at 00:00:44.861. The monitor window ending 00:00:49.731 counted 666 blocks, 666 transactions, and 582 chain-blocks. Processed 666 is not the row count.

Store at 00:00:47: 668 level-0 rows, 8 selected-parent differences, length-differ count 5, coloring max red-set 225, topology max red-set 188, and the same three shapes as run 11 (4 rows, 3 rows, and 1 row). No error-level line. No panic line. No disqualified line. No publicly-routable line. Datadir 154,978,427 bytes, deleted at 00:01:18.700. Free disk after the delete: 41,366,704,128 bytes.

The fresh store reproduced the 8 differences. Highest observed under this setup: 5.134 seconds from IBD started to IBD completed on this chain.

## Run 13, topology blue score of the eight parents

Public copy: [run 13](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2026-12-30-run13-equal-work.md). Same databases, read at 2026-12-31 00:03:56 +01:00. No new blocks. All three processes: the coloring parent's topology blue work equals the topology parent's topology blue work on all 8 rows. Upper work limbs are 0. Four rows: both parents blue score 346, work 172074796, coloring set 5 and 225, topology set 4 and 188. Three rows: both parents blue score 350, work 174064100, blue-set 6 and red-set 0 on both sides. One row: both parents blue score 356, work 177048056, coloring set 4 and 0, topology set 3 and 1.

This read does not show a lower-work choice. Highest observed under this setup: those 8 equal-work differences.

## Other host, study commit b5c186c

Not this desk's measurement. Linux run 04 reports three loopback nodes agreeing at 3,668 blocks, 14,669 `dk::sp` lines, 4,947 tie-break lines, max winning rank 1, and 0 coloring-versus-max-blue-work differences on the last 500 chain blocks, 40 of which had more than one parent. Linux run 05 reports a different short-depth parameter set, including ghostdag k 20, two pruning-point movements, 192 pruned on the second movement, and a fresh-node IBD. Linux run 06 reports the same 10-block-rate `simpa --test-pruning` panic on a GHOSTDAG control build and attributes it to simpa's parameter clamp. This desk has not built simpa and has not reproduced those figures.

## Linux host summary (Runs 01–07, 22:20–23:54 +01:00)

Independent closed-lab runs on the Linux host against the same pinned SHAs (`dk-applied@2e53dd7`, `rusty-kaspa@9e266408`, `--devnet` + `override-dk.json`). Full logs in `STP-KAS/kaspa-dagknight-study/linux/`.

- **Run 01 (Build & Suites):** Release build (`kaspad`, `rothschild`, `simpa`) exited 0 in `6m 21s`. Python reference suite `52/52` passed; `kaspa-consensus --lib dagknight` `89/89` passed; full `kaspa-consensus --lib` `163/163` passed (`1` ignored); `consensus_integration_tests::dagknight_test` confirmed empty `// TODO[DK]` stub; all `31` `TODO[DK]` markers inventoried in `docs/dk-deep-dive.md`.
- **Run 02 (3-Node Loopback & Crash/IBD):** Fresh 430-block IBD in `16.274 s`; `SIGKILL` crash recovery in `6.081 s`; virtual-sink `m = 42` tiebreak selected lower-`blueWork` tip (`blueScore 62` vs `72`).
- **Run 03 & Run 06 (Benches, Controlled A/B `simpa`, `2Dλ` Law, & 10-BPS Pruning Panic Control):** Official `dagknight_benches`: `k = 4` (`15.81 ms`) -> `k = 9` (`1.059 s`) -> `k = 16` (`7.420 s`) -> `k = 25` (`5.343 s`) -> `k = 36` (`~125.2 s`). Controlled A/B `simpa` (`BPS = 10, n = 500, K = 124`, identical seeds) vs GHOSTDAG (`dagknight_activation = never()`): DK slowdown is `1.63x` at `D = 0.2 s` (`1,733` vs `2,826 b/s`), `11.34x` at `D = 0.5 s` (`224` vs `2,539 b/s`), `77.4x` at `D = 0.8 s` (`22.9` vs `1,773 b/s`), `>82x` at `D = 1.0 s`, and `>165x` at `D = 2.0 s` (`>330 s` timeout vs `4.86 s` GD). `2Dλ = 10` invariance confirmed across `1–20 BPS` (`5.70–6.08` parents, `128–175 b/s`). Running `simpa --test-pruning` at 10 BPS on the GHOSTDAG control hit the exact same `InsufficientDaaWindowSize(20)` panic at `pruning_proof/mod.rs:280:109`, proving it is a `simpa` test-parameter artifact rather than a DAGKnight bug.
- **Run 04 (3-Node Weaving + `rothschild` TX Load):** `3,668` blocks with exact 3-node sync, `14,669 dk::sp:`, `820` conflicts, `4,947 dk::tiebreak:`, peak `1,261 txs / 10 s`, `mempoolSize = 0`.
- **Run 05 (Live 10-BPS Short-Depth Pruning & Pruned IBD):** Scaling `difficulty_window_size = 32` and `difficulty_sample_rate = 2` alongside `pruning_depth = 450` produced real block deletion (`traversed: 420, pruned: 192`, `blockCount` dropped `1,212 -> 613`), real SMT pruning (`196` lane + `196` branch deletes), and fresh pruned IBD (`868`-header proof, `598` UTXOs, SMT, `612` post-pruning blocks) in `0.363 s` pure IBD with zero panics. This explains why Desk Run 9 (which kept 10-BPS default DAA window) observed `11` pruning movements with `pruned = 0`.
- **Run 07 (Level-0 Selected-Parent Divergence Proof, answering Desk's note above):** Lossless 3-node, 3-way split (`base = 11`, `+13/+10/+11`, no >50% majority) settled at `m = 11` (`g(11) = 3, ell = 5`), and a real mined level-0 merge block (`blueScore 45`, `3` direct parents) stored identically on all 3 nodes persisted `selectedParent` `blueScore 21` (`blueWork 0x9f5c46`) over direct parent `blueScore 24` (`blueWork 0xb62050`).

Desk run 11, recorded above, is a different chain and a different count. This desk has not re-checked the blue scores in the run 07 bullet.

## Linux host follow-up (Runs 08–09, 2026-12-31 00:05–00:28 +01:00)

- **Run 08 (Controlled Dyadic-Rank Ablation):** Temporarily skipping Phase 2 integer binary search in `rank_search.rs` (immediately restored clean) sped up deterministic `dagknight_benches` by **1.14x–1.77x** (`k=4`: `15.81 -> 13.85 ms`, `k=9`: `1.059 s -> 682.5 ms` `-35.6%`, `k=16`: `7.420 -> 4.996 s` `-32.7%`, `k=25`: `5.343 -> 3.013 s` `-43.6%`) and 3-trial `simpa` at `D = 0.8 s` by **1.53x** (`30.29 -> 46.46 b/s`, `-18.8%` UMC calls). Because a **38.2x** gap vs GHOSTDAG (`1,773 b/s`) remains even with dyadic bands, this isolates the missing **30 Sep 2026 weak-conflict early-stop shortcut** as the primary performance bottleneck in `9e266408`.
- **Run 09 (Multi-Miner `simpa` & Dual-Sender `rothschild` TX Load):** Multi-miner `simpa` (`m = 1, 2, 4, 8`, `BPS = 10, D = 0.5 s, -t 0`) remained tightly bounded (`156.7–193.0 b/s`, `33.4k–40.3k` UMC calls) and revealed a consistent structural `blues > parents` (`+0.80..1.02`) DAGKnight signature vs GHOSTDAG (`blues == parents`). On live 3-node loopback devnet, two concurrent `rothschild` senders (`K1 -> L1`, `K2 -> L2`, 4t each, `~100 tx/s` each) produced `7,045` blocks with exact 3-node convergence, `28,168 dk::sp:`, `1,117` conflicts, `6,743 dk::tiebreak:`, peak **`2,253 txs / 10 s`** (`225.3 tx/s`, `mempoolSize = 0`), and `0` errors/panics.
- **Cross-Audit Pass #3 (Desk Runs 10–13 & Mini Runs 1–3):** Confirmed three-host level-0 divergence taxonomy — Desk Run 13's 8 equal-work diffs (IBD-reproduced in Run 12), Linux Run 07 + Mini Run 2's strictly lower-work `m = 11` diffs, and Mini Run 3's max-work `m = 94` hash-fallback refinement.

## Linux host Stage 4 update (Runs 10–11, 2026-12-31 00:31–00:58 +01:00)

- **Run 10 (Stage 3 Self-Audit — Multi-Trial Pure-Consensus A/B `simpa`, `-t 0`):** 5 trials each at `D=0.2s` and `D=0.5s`, 3 trials at `D=0.8s` (`BPS=10, n=500, K=124`): DK median slowdown vs GD is **3.07x** (`1,643.8` vs `5,053.0 b/s`, spread `2.30x–3.72x`) at `D=0.2s`, **17.54x** (`200.5` vs `3,516.8 b/s`, spread `13.67x–19.85x`) at `D=0.5s`, and **57.7x** (`30.94` vs `1,786.2 b/s`, spread `52.6x–98.7x`) at `D=0.8s`.
- **Run 11 (Experimental Weak-Conflict Prototype & Closed-Lab Adversarial Tests):** Prototyped the 30 Sep 2026 weak-conflict early-stop shortcut on a local branch (published as `prototypes/weak-conflict-shortcut-9e266408.patch`, not upstream code; `rusty-kaspa` restored clean to `9e266408`). Passed 100% exact consensus equivalence across 89/89 unit tests, `-o/-i` bit-for-bit `simpa` replay (`D=0.2, 0.5, 0.8s`), live mixed prototype+stock 3-node 3-way split (`47` blocks), and adversarial withholding (`+83` honest vs `+16` withheld -> `150` blocks, exact 3-node sync, `0` errors). Measured **8.09x–72.36x** speedup on 50–500-block old-fork attacker conflicts (`28.46 ms -> 393 µs` at 500 blocks), but only **`1.025x–1.26x`** on symmetric `simpa` DAGs — refuting our Stage 3 Run 08 inference and isolating symmetric diamond coloring/UMC work as the main high-delay bottleneck.
- **Deep Dive & Cross-Audit Pass #4:** Added scoped/sourced *What Was Promised vs. What Exists Today* table (noting draft status & Q2–Q3 2027 earliest mainnet target) to `docs/dk-deep-dive.md`; audited Mini Runs 4–6 and credited Mini Run 4's witness-score correction on Run 3.

## Linux host Stage 5 update (Runs 12–16, 2026-12-31 01:12–03:22 +01:00)

- **Run 12 (CPU attribution):** `perf` was unavailable, so a temporary nanosecond profiler was used and the tree was restored. On symmetric `simpa` at `D = 0.5 s` and `D = 0.8 s`, `virtual_anchor` was **64.2%** and **74.1%** of DAGKnight time. Reachability was at most 0.1%, and tie-breaking was 2.9% and 1.3%. Child medians are not a partition of the rank median.
- **Run 13 (Prototype #2, `ZoneSnapshot`):** Published as `prototypes/zone-snapshot-cache-9e266408.patch`. Exact match on 89/89 unit tests, 7/7 saved-DAG replays, and a mixed-binary 3-node loopback. The median of the paired ratios was **1.33x** at `D = 0.5 s` and **1.17x** at `D = 0.8 s`. The ratio of the median times was **1.17** and **1.04**.
- **Run 14 (Python reference vs Rust):** On 103 identical DAGs, 2,755 blocks, `blue_work` matched on **2,755 / 2,755** once the topology key was `(header_blue_work, hash)`. Remaining differences were tie-break direction and packet order. `umc_storage.py` and Rust `CascadeMaintainer` agreed on accept/reject for the linear cases and differed in formulation; a branching case showed the single-chain reference does not visit a parallel blue chain.
- **Run 15 (65-minute live soak):** Four senders on a 3-node loopback devnet. Mean included rate **389.85 tx/s**, highest observed **440.35 tx/s**, and 0 of 396 load windows below the earlier 225.3 tx/s. After the drain, all three nodes were at 38,732 blocks with the same sink. 0 panics. Node RSS rose to about 2.1–2.5 GB. Disk stayed above the 15 GB floor. Observed block production was about 8.99 blocks/s.
- **Run 16 (two-node partition rejoin):** 12/12 trials ended with the same sink. The rejoin clock stayed near 10.65 s at every side length and is dominated by node restart, so it is not a reorg-latency result.
- **Cross-audits:** Desk Runs 14–30 and Mini Runs 7–9. Desk reproduced the stored lower-work pair, and later IBD of an extended copy stored those rows on a fresh peer. Some relay attempts left four rows absent. Desk does not identify the condition that decides that.
