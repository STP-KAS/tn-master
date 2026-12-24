> [tn-master](../README.md) · [history-of-runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-10 only; tKAS has no value.

# Repeat 12-hour rails aborted at minute 597 (24 Dec 2026, run with Grok Build)

This page logs the repeat clock that did not finish. The desk process aborted on the same mempool byte check as the morning. Findings 256–269 stay as published. The 3-hour hold at `1,222.23 tx/s` stays the long benchmark. Nothing here is a new ceiling. The partial count is not a rate we keep. Finding [270](../FINDINGS.md).

Run with **Grok Build** (distinct from Grok Bot) on our Windows 11 Pro desk host (24-thread Intel i7, 31.7 GB RAM). Local TN10 `kaspad v2.3.0`. The seven one-thread miners were up. The Mini PC was not a sender. The operator checked: the Mini had no outage.

**Measurement rule (Evidence A):** mined non-coinbase transactions come from our desk node via `getVirtualChainFromBlock` (`includeAcceptedTransactionIds: true`). One coinbase per accepting block is subtracted. `submitTransaction` acceptance is not a tx/s figure. Not Pulse's count. Network base load is not subtracted. A finished clock is the only place we would keep a rate. This clock stopped.

## What

The same 80 percent rails as Finding 269, plus the low extra rail that had been added at `09:28`. Start `2026-12-24 08:29:54` Brussels. The clock's own stop would have been `20:29:54`. It did not get there.

Last completed minute `18:26:55` Brussels (minute `597` of `720`, `35,820 s`). The desk process aborted at `18:27:54.969` Brussels.

At that last minute the desk node had mined `20,347,381` non-coinbase. The six rails had mined bulk `584,695`, argent `11,116,227`, ksd_swap `3,584,158`, tictactoe `3,942,940`, ksd_mint `155,462`, agenc `338,235`. All six were still mining. `0` P2PK from this clock. The gap is other traffic, including the low extra rail. Peak mempool on the checkpoint `6,168`. Minute `597` mempool `6,031`, synced, free RAM `8.47 GB`, `C:` `256 GB`, working set `6,570 MB`. The host tripwire did not fire.

For most of the clock the mempool sat near `2,000`. Minute `595` (`18:24:55`) was `2,010`. Minute `596` was `3,869`. Minute `597` was `6,031`.

The low extra rail had already stopped itself at `18:26:17` Brussels, because its own gate is a mempool count past `4,500`. It recorded a peak of `5,149` and `0` rejects. It was not submitting at the assert.

## Why

We ran the repeat to see whether the morning stop would return. It returned, on our desk, at minute `597`.

The operator checked. The Mini had no outage. This stop is the desk process. Free RAM was `8.47 GB`. This was not the host tripwire, and we are not calling it a hardware fault.

## How

The desk log line, `18:27:54.969` Brussels:

`Transactions in mempool: 6057, max: 1000000, mempool bytes size: 1000143961, max: 1000000000`

The count in that line is the pool plus the transaction being added: `6,056` already in, plus one. The count cap is `1,000,000`. The count was not the failure.

The byte figure is the pool's memory estimate plus that same transaction: `1,000,143,961` against a cap of `1,000,000,000`, over by `143,961` bytes. The morning line has the same shape. Its printed sum was `1,000,056,112`, over by `56,112`, at a count of `5,974` including the transaction being added.

That sum is about `165 KB` for each of those `6,057` transactions. The morning sum was about `167 KB` each. The estimate reached the same `1 GB` cap with about `6,000` transactions. It did not run off to a nonsense number. The `1 GB` is the mempool's own memory estimate. It is separate from the `6.6 GB` working set.

Before the insert, the code has to free enough of that estimate that the sum fits, or refuse the one transaction and keep running (`RejectMempoolIsFull`). This path did neither. The next line is an assert. An assert ends the process.

From `18:26:51` through `18:27:51` the same log shows lower-fee transactions evicted for higher-fee ones, every 10 seconds: `96`, `301`, `432`, `416`, `442`, `328`, then `383`. The assert was three seconds after the last of those lines. A revalidation of `1,888` high-priority transactions was logged at `18:27:06`, and another of `1,754` at `18:27:36`.

The selector counts the ready transaction it chose. The removal also deletes transactions that spend it, which usually frees more than that count. We still cannot split the `143,961` bytes into "already in the pool" and "this transaction", because the log prints only the sum. We do not have a trace of the estimate across that one insert. We are not naming a single drifted field. What we can say is that the make-room-or-reject step failed its own check, on the same cap, at the same pool size as the morning.

## After the abort

The miners lost the socket when the process stopped. The clock did not reach its sweep. The mining wallet was not swept. Covenant outputs were not mass-closed.

A new desk process was started at `18:30:41` and reached `Resyncing the utxoindex`. That rebuild prints one line and keeps working. The window was closed while it was still on that line. Another process was started at `18:40:22`, same binary, same datadir, no console. When this page was written it was still in that rebuild, and the miners and the rails were not back yet. That restart is not a repair of the check, and it is not a new result. Transaction ids stay off this repo.
