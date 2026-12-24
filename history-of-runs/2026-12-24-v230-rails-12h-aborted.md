> [tn-master](../README.md) · [history-of-runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-10 only; tKAS has no value.

# Aborted 12-hour rails, and two node aborts (24 Dec 2026, run with Grok Build)

This page logs one clock that did not finish, and the two node aborts that stopped it. Findings 256–266 stay as published. The 3-hour hold at `1,222.23 tx/s` stays the long benchmark. Finding 265 stays the six-rail hold. Finding 266 stays the scale rails plus a thin sender. Nothing on this page is a new ceiling. The partial count is not a rate we keep.

Run with **Grok Build** (distinct from Grok Bot) on our Windows 11 Pro desk host (24-thread Intel i7, 31.7 GB RAM). Local TN10 `kaspad v2.3.0`. The existing one-thread miners were up. No extra miner. The Mini PC was not a sender on this clock. Its node aborted as well, so that abort is attached here. Findings [267](../FINDINGS.md) and [268](../FINDINGS.md).

**Measurement rule (Evidence A):** mined non-coinbase transactions come from our desk node via `getVirtualChainFromBlock` (`includeAcceptedTransactionIds: true`). One coinbase per accepting block is subtracted. `submitTransaction` acceptance is not a tx/s figure. Not Pulse's count. Network base load is not subtracted. A finished clock is the only place we would keep a rate. This clock stopped.

## What

Rails only, at 80 percent of the Finding 265 lane counts. No ordinary sender. `pipe = 1`. The clock was set for `43,200 s` (`720` minutes).

| Rail | Lanes | Slot (tKAS) | Fee |
|---|---|---|---|
| bulk 32 KB | `38` | `5600` | `200 sompi/g` |
| argent | `640` | `320` | `200 sompi/g` |
| ksd_swap | `640` | `120` | `200 sompi/g` |
| tictactoe | `640` | `140` | `200 sompi/g` |
| ksd_mint | `29` | `4200` | `200 sompi/g` |
| agenc | `19` | `14000` | `200 sompi/g` |

Start `2026-12-23 23:57:55` Brussels. Last completed minute `2026-12-24 06:53:55` Brussels (minute `416` of `720`, `24,960 s`). The desk process aborted at `06:54:52.340` Brussels.

At that last minute the desk node had mined `14,183,020` non-coinbase. The six rails had mined bulk `407,881`, argent `7,786,466`, ksd_swap `2,477,151`, tictactoe `2,726,003`, ksd_mint `107,933`, agenc `236,223`. All six were still mining. `0` P2PK from this clock. Peak mempool on the checkpoint `6,255`. Minute `416` mempool `6,041`, synced, estimated mass `60.84%` of `5.0M`, free RAM `4.59 GB`, `C:` `250.35 GB`, working set `13,401 MB`. The host tripwire did not fire.

For about seven hours the mempool sat near `2,000`. Minute `413` (`06:50`) was still `1,990`. Minute `414` was `2,659`. Minute `415` was `6,097`, and that minute's rails were lower. Minute `416` was back up, with the pool still near `6,000`.

## Why

We wanted one long rails-only clock at that lane count, to see whether the shape would hold for twelve hours. It did not finish.

Both of our `v2.3.0` processes stopped on the same software check. The desk log is `06:54:52.340` Brussels. The Mini reports `06:55:11.586` Brussels, `19.2` seconds later, so the Mini was still up after our process had stopped. The link was checked from our side. It was up. This was not an internet outage.

We do not know why the byte counter was still over the cap after the node had evicted transactions to make room. That is the open part. We are not calling it a hardware fault. The same rails were started again later the same morning so we can see whether the stop returns. That repeat is not in these numbers.

## How

The desk log line, `06:54:52.340` Brussels:

`Transactions in mempool: 5974, max: 1000000, mempool bytes size: 1000056112, max: 1000000000`

The count was about `6,000`. The count limit is `1,000,000`. The byte estimate was `1,000,056,112` against a cap of `1,000,000,000`, over by `56,112` bytes. The check is in `validate_and_insert_transaction.rs`. An assert there ends the process. A full mempool is supposed to refuse one transaction (`RejectMempoolIsFull`) and keep running. This path had already chosen transactions to evict. After those removals the estimate was still over, and the assert fired.

From `06:52:35` the desk log shows lower-fee transactions being evicted for higher-fee ones, every 10 seconds, through `06:54:45`. One of those intervals evicted `915`, the next `700`. The assert was seven seconds after the last of those lines. Peer inflow had risen to about `100 tx/s` on top of our submits while inclusion slowed, then inclusion came back while the evictions continued. The estimate stayed on the `1 GB` line. That `1 GB` is the mempool's own memory estimate (the transaction, its scripts, its payload, and the UTXO entries it holds). It is a separate number from the `13.4 GB` working set.

The Mini's own session reported the second abort. Asked for the exact stop, it reports `06:55:11.586` Brussels. We did not read that machine's log file ourselves. It reported `kaspad v2.3.0` aborting in the same file. The estimate was `400,083,566` bytes against a cap of `400,000,000`, over by `83,566` bytes. A burst of about `530` higher-fee transactions per second was arriving, and that node was evicting cheaper ones. The process stopped. The miner then lost its socket. The report says the database was left intact, and that this was not a Windows shutdown. The reported cap is exactly `0.4` times the default `1 GB`. In this source the mempool byte cap is that default times `ram-scale`, and a scale above `1` does not raise the cap. We did not read the Mini's command line.

The same assert and the same default cap are in the `v2.1.0` source. Four public TN10 nodes were on `v2.1.0` through our sampler, which itself stopped at `02:37` Brussels, about four hours before the abort. We do not have their mempools at `06:54`. Asked again after the abort, all four answered, still on `v2.1.0`, synced, with mempools between `0` and `23`. That does not show whether one of them restarted inside the gap.

What we can say: two `v2.3.0` processes aborted on the byte check, tens of kilobytes over, after each had been evicting. What we cannot say: why the removal left the counter over. The desk overshoot was `56 KB`. The Mini's reported overshoot was `84 KB`. We do not have a tighter account than that.

## After the abort

The aborted clock did not reach its own sweep. Later the same morning, before a repeat was armed, the working and ephemeral role wallets were back at `0.0000 tKAS` (`0 / 16` non-zero). The mining wallet was not swept by that pass. Covenant outputs were not mass-closed. A new desk process was up by `06:58` and was synced. We did not treat that as a repair of the check. Transaction ids stay off this repo.

The repeat is the same rails, watched while it runs. It is not part of this record.
