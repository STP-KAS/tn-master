> [tn-master](../README.md) · [history-of-runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-10 only; tKAS has no value.

# 12-hour rails restarted, with a low extra rail (24 Dec 2026, start, not a result)

This page logs the start of the repeat. The clock is still open. Findings 256–268 stay as published. The 3-hour hold at `1,222.23 tx/s` stays the long benchmark. Finding 265 stays the six-rail hold. Finding 266 stays the scale rails plus a thin sender. Findings 267 and 268 stay the aborted clock and the two node aborts. Nothing on this page is a new ceiling. An open clock is not a rate we keep.

Run with **Grok Build** (distinct from Grok Bot) on our Windows 11 Pro desk host (24-thread Intel i7, 31.7 GB RAM). Local TN10 `kaspad v2.3.0`. The existing one-thread miners were already up. No extra miner. The Mini PC is not a sender on this clock. Finding [269](../FINDINGS.md).

**Measurement rule (Evidence A):** when this clock finishes, mined non-coinbase transactions will come from our desk node via `getVirtualChainFromBlock` (`includeAcceptedTransactionIds: true`). One coinbase per accepting block is subtracted. `submitTransaction` acceptance is not a tx/s figure. Not Pulse's count. Network base load is not subtracted. This page does not close that count.

## What

The same rails as the aborted clock, at 80 percent of the Finding 265 lane counts. No ordinary sender on those rails. `pipe = 1`. The clock is set for `43,200 s` (`720` minutes).

| Rail | Lanes | Slot (tKAS) | Fee |
|---|---|---|---|
| bulk 32 KB | `38` | `5600` | `200 sompi/g` |
| argent | `640` | `320` | `200 sompi/g` |
| ksd_swap | `640` | `120` | `200 sompi/g` |
| tictactoe | `640` | `140` | `200 sompi/g` |
| ksd_mint | `29` | `4200` | `200 sompi/g` |
| agenc | `19` | `14000` | `200 sompi/g` |

Start `2026-12-24 08:29:54` Brussels. End `2026-12-24 20:29:54` Brussels. That is this clock's own `43,200 s`. The clock is the stop. There is no separate message when it ends. The low extra rail uses the same stop. This end time is a timer, not a result. The desk node was already up. We did not start it for this clock.

At `09:28` Brussels a low extra rail was added beside those six. It is the small shape from the kaspa-ots-note load we already held for 30 minutes on this node: a 1-in-1-out flood, a 2-in-2-out swap, and a 1-in-2-out mint analog. The classroom till stays off. This rail is not one of the six, and its submits are not in the six-rail count.

| Shape | Lanes | Fee | Pipe |
|---|---|---|---|
| flood, 1-in-1-out | `2` | `200 sompi/g` | `1` |
| swap, 2-in-2-out | `1` | `200 sompi/g` | `1` |
| mint analog, 1-in-2-out | `1` | `200 sompi/g` | `1` |

The working bank for that rail is `540 tKAS`, on an idle role the end sweep already returns. Mint change is folded every `16` confirms so the lane does not leave a dust pile.

## Why

The morning clock stopped at minute `416` of `720` when the desk node aborted on the mempool byte check. We started the same rails again to see whether that stop returns. Findings 267 and 268 keep that abort. They are not this clock.

We also wanted a little of the kaspa-ots-note load on the same clock, without replacing the rails. That load was already tested: two senders, `28` flood clients, `6` swap, and `4` mint, with no pipe. On the pass that held 30 minutes the flood sender reached about `1,750 tx/s` and the mempool went into the hundred thousands. This clock is already the 80 percent rails. Replaying that full load on top of them is how a mempool fills. The morning abort was a full mempool. So the extra rail is low: about a tenth of those client counts, then the same 80 percent, and at least one of each shape. That is `2` flood, `1` swap, and `1` mint, each with `pipe = 1`.

The fee is `200 sompi/g`, the same as the rails, so these few lanes are mined with them. A fee of `100` would sit behind the rails. Sitting is what grows the mempool.

## How

The six rails are the existing `rail12h` clock. One process, the lanes and slots in the table above, `200 sompi/g`, `pipe = 1`, `43,200 s`. The node was already running. The seven miners were already running. Nothing else was started to launch them.

The extra rail is a separate sender. It does not join the six-rail pending map, so a later mined total for the six rails will not include it. Each lane waits for its own previous transaction to be mined before it spends again. The mint lane's small second output is folded back every `16` confirms. The sender stops itself if the clock ends, the node drops sync, or the mempool count climbs past `4,500`. That stop is a sender stop. It is not a repair of the byte check that aborted the morning process.

The `1 GB` mempool estimate on the desk, and the smaller cap on the Mini, are unchanged. This page does not say the morning assert is fixed.

## Still open

Logged at `14:06` Brussels, minute `336` of `720`. The clock was still running. Tripwire had not fired. The node was synced. Mempool `2,023`, peak on this clock `2,160`. Free RAM `9.75 GB`. `C:` `260.71 GB`. Working set `7,793 MB`. All six rails were still mining in that minute.

The extra rail was still submitting: flood `15,680` accepts, swap `7,780`, mint `1,134`, `70` folds, `0` rejects on that sender. Those are submits, not a mined rate, and they are not part of the six-rail count.

No sweep yet. The mining wallet stays untouched. Covenant outputs are not mass-closed. Transaction ids stay off this repo. When the clock finishes, the finish is a later page. This one is the start.

## Estimate

Read at minute `346` of `720` (`20,760 s` in). The clock is still open. This section is a stretch of that open count. It is not the finish, not Evidence A, and not a rate we keep.

If the desk stays up, the clock stops at `20:29:54` Brussels. The low extra rail uses that same stop.

The mined count at minute `346`, stretched across the full `43,200 s`, rounds to about `24,510,000` non-coinbase on our desk node. About `23,760,000` of that is the six rails. The stretch assumes this pace holds and nothing else changes. The real count is written after the clock, from `getVirtualChainFromBlock`. The 3-hour hold at `1,222.23 tx/s` stays.

The stretch holds only if the clock reaches the timer. The morning clock stopped at minute `416` on the mempool byte assert. The same check can stop this process before `20:29:54`. The Mini's smaller cap can trip sooner. At minute `346` the pool was still near `2,000`, the peak on this clock was still `2,160`, the tripwire had not fired, and all six rails were still mining. That is the shape carried forward. It is not a promise the assert stays quiet.

The extra rail's mint analog had already stopped for lack of an output. Flood and swap were still submitting. Those submits are not in the six-rail figure, and this estimate does not project them.

## Stopped

The desk process aborted at `18:27:54.969` Brussels, minute `597`. The record of that stop is Finding 270. This page stays the start. The estimate above is not the finish.
