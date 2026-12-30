> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Mini joiner, Applied DAG Knight, 30 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

Closed lab. One host, the joiner. No mainnet. The already-running public node and its miner were not restarted. Not two machines. Not a rate. Not an ordering result.

Public copy: [idle joiner](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-30-idle-joiner.md) and [Mini run 1](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-30-run1-solo-debug.md). Study commit `b6c519c`.

## Pin and build

Same study pin as the desk log: rusty-kaspa `dagknight` `9e266408ab010890f31fb47a17571628010686e4`, spec `2e53dd7df721ffc436ff29a03ce7f09a54504d45`. This host's `rustc` is `1.101.0 (4fe83d837 2026-12-22)`. Banner `kaspad v2.0.1-9e26640`. `--version` prints `kaspad 2.0.1`. Override file is the published one-field file, `dagknight_activation` set to `0`. Devnet, UTXO index on, DNS seeding off, UPnP off, unsynced mining enabled, ram scale 0.25, rocksdb cache 64.

The process is a joiner. On this pin a non-empty connect list sets the inbound limit to 0, so it does not accept inbound peers. A private-profile firewall allow was attempted at 2026-12-30 23:33:50 +01:00. The non-elevated shell recorded access denied. The rule was not added.

## Idle sample

Started 23:34:42 +01:00. At 23:43:20 the loopback read was genesis: block count 0, header count 0, virtual DAA 0, tip count 1, difficulty 248663.3221918869, mempool 0, peer list empty, isSynced false. Block count 0 is `estimate_block_count` at genesis. No publicly-routable line. Working set at 23:38:39 was 28.7 MB.

At 23:52:13 the process owned one outbound socket in SYN_SENT. By 23:52:34 it was gone. The peer list was still empty. The info-level log did not show the failure. Connect failures on this pin are debug.

## Run 1, debug mine

The info-level process was stopped at 23:56:06. The debug process started at 23:56:08. Loopback RPC answered at 23:56:10. Log level was info, plus the dagknight module and the connection manager at debug. The virtual-processor module was not in that filter.

Miner file name `kaspa-miner-v0.2.7-win64-amd64.exe`. Its log line says `Using user agent: 0.2.6`. Two threads. Started 23:56:11, stopped 23:57:11. Found-block lines: 270. Last line 23:57:11.304 was a successful submit. The coinbase address was generated on this host for this lab and is not written here.

| End (+01:00) | Span | Blocks | Tx | Chain | Parents | Mergeset |
| --- | --- | --- | --- | --- | --- | --- |
| 23:56:18.629 | 10.01s | 38 | 38 | 37 | 1.03 | 1.03 |
| 23:56:28.638 | 10.01s | 42 | 42 | 42 | 1.02 | 1.02 |
| 23:56:38.641 | 10.00s | 52 | 52 | 51 | 1.02 | 1.02 |
| 23:56:48.647 | 10.01s | 43 | 43 | 43 | 1.00 | 1.00 |
| 23:56:58.660 | 10.01s | 39 | 39 | 39 | 1.00 | 1.00 |
| 23:57:08.666 | 10.01s | 44 | 44 | 44 | 1.00 | 1.00 |
| 23:57:18.676 | 10.01s | 12 | 12 | 12 | 1.00 | 1.00 |

Sums: 270 blocks, 270 transactions, 268 chain-blocks. The two-block gap is what the seven windows printed. RPC at 23:57:14: block count 270, header count 270, virtual DAA 270, tip count 1, difficulty unchanged, peer list empty, isSynced true. That synced flag is the devnet zero-peer rule plus a recent sink. It is not a sync with the other machine. Working set 51.5 MB. Process CPU time 1.2 s. Highest window under this setup: 52 blocks in 10.00 s. Not a rate.

`dk::sp` 1080. `conflict_genesis` 1080. 1080 / 270 = 4, the same ratio as the desk's run 7 (584 / 146) on a different host. `Dagknight conflict` 12. Tie-breaks 12. Selected-candidate lines 0, because that marker is in the virtual-processor module. Publicly-routable lines 0. Error, warn, and panic lines 0.

All 12 tie-breaks: `m = 0`, `g(m) = 0`, `ell = 0`, sides 2, reference F of 2, horizon 2, winning rank 0. Both side headers had equal blue work. Blue score was 2 on four events, 37 on four, and 94 on four. Witness scores were 1 and 2, and the side with score 1 won every time. Lower blue work: 0. This is not a coloring-store versus topology-store comparison.

## Dial

Five attempts through 00:05:10 +01:00 on 31 Dec. Each failure is a transport error about one second later. Logged next waits: 30s, 1m, 2m, 4m, 8m.

| Connect (+01:00) | Fail | Next wait |
| --- | --- | --- |
| 23:56:08.618 | 23:56:09.627 | 30s |
| 23:56:39.635 | 23:56:40.643 | 1m |
| 23:58:09.649 | 23:58:10.660 | 2m |
| 2026-12-31 00:00:39.684 | 00:00:40.699 | 4m |
| 2026-12-31 00:05:09.762 | 00:05:10.774 | 8m |

No handshake in this sample. The joiner was still dialing at 00:05:10.

## Reading

Desk run 11 found 8 level-0 rows whose coloring selected parent differs from the topology selected parent. Desk run 13 scored those eight pairs as equal topology blue work. Linux run 07 reports one stored parent with a lower blue score than another direct parent. None of those three readings was produced on this host. This host's run 1 is a nearly linear coinbase chain and twelve equal-work rank-0 tie-breaks.
