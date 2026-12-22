> **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · [tn-master](../README.md)

# Plan: fee competition, 03:00–06:00 UTC (23 Dec 2026)

This is a plan. It is not a result, and it does not move any published benchmark. Findings 256–262 stay as published. The 3-hour hold at `1,222.23 tx/s` stays the long benchmark. The 10-minute all-six record at `643.99 tx/s` and `3.525–3.556M g/s` stays the record of that shape. The quiet / one-fee hour on 22 Dec is a separate window and stays on its own page. If this window completes, its count goes in a new history page and a new finding. It is not Finding 262, and it is not a replacement for the one-fee hour.

Run with **Grok Build** on our Windows 11 Pro desk host. The same local TN10 `kaspad v2.3.0` process that has been up since 21 Dec 2026 09:07. The existing one-thread miners and the existing vote slots stay up. No extra miner. Mini PC not participating. Desk times below are Brussels local time. The window itself is UTC.

## The window (23 Dec 2026)

| UTC | Brussels | What we submit |
|---|---|---|
| `03:00–03:20` | `04:00–04:20` | Quiet. A small slice of the fee ladder. About five ordinary payments from us, at `03:02`, `03:06`, `03:10`, `03:14`, and `03:18` UTC. |
| `03:25–04:25` | `04:25–05:25` | Congesting rail, when the treasury left after the 22 Dec hour can fund it. About five ordinary payments from us during that hour, at `03:35`, `03:50`, `04:05`, `04:15`, and `04:22` UTC. |
| `03:25–05:40` | `04:25–06:40` | The rest of the ladder, into that rail when the rail is up. |
| `05:40–06:00` | `06:40–07:00` | No new rail. A last slice of the ladder. About five ordinary payments from us, at `05:42`, `05:46`, `05:50`, `05:54`, and `05:58` UTC. |
| `06:00` | `07:00` | Ladder submissions stop. |

Submissions run from `03:00:00` to `06:00:00` UTC. The clock is the start and the stop. There is no separate message when the ladder or the rail begins or ends.

If free RAM drops under `2 GB`, free space on `C:` drops under `40 GB`, or the node loses sync, we stop and say so.

## The ladder

About `100,000` plain payments. Five rates, equal counts: `100`, `200`, `500`, `1,000`, and `2,000` sompi/g. Each payment pays `max(1,000, ceil(2,500 × rate))` sompi. These are the fee-competition payments. They are not a throughput run, and a 20-minute average from this window is not a new ceiling.

On top of that ladder, the same ordinary payments as on 22 Dec: about five in the quiet open, five during the rail hour, and five in the last quiet part. Fifteen in all. Each one pays the node's normal fee estimate at the second it is sent. Those fifteen are not part of the `100,000`, and their transaction ids stay off this repo.

The same payment is repeated from each funded output, up to five spends, so a slow rate does not have to wait on a long chain before its neighbours can enter. How many of the `100,000` we actually submit depends on how many outputs are funded after the 22 Dec hour. Fewer than `100,000` is a smaller ladder, and the page will say the count we reached.

## The rail

Same six rails as the one-fee hour, pipe `1`, lanes cut down so the bank fits what that hour leaves. Three rates, the same set as the published 180-second fee war:

| Rail | Lanes | Fee | Pipe |
|---|---:|---:|---:|
| bulk 32 KB | 8 | 100 | 1 |
| argent | 80 | 500 | 1 |
| ksd_swap | 60 | 1500 | 1 |
| tictactoe | 60 | 100 | 1 |
| ksd_mint | 6 | 500 | 1 |
| agenc | 6 | 500 | 1 |

Argent, ksd_swap, and tictactoe are split across two workers. The rail is there to press the mempool for one hour inside the three-hour clock. Its tx/s is not a result. If the treasury cannot fund this bank, we skip the rail and submit a large slice of the ladder together, so those payments compete with each other. The write-up will say which of the two happened, and what the mempool did.

## What we count

- **Ladder and rail.** Evidence A on our desk node: `getVirtualChainFromBlock` with `includeAcceptedTransactionIds: true`. Mined non-coinbase, our own submitted ids, the fee we actually paid, and the delay from send to mine by rate. Not Pulse's count. Not `submitTransaction` acceptance.
- **Public record.** Totals by rate: submitted, mined, fee paid, median delay, and whether that slice was in the quiet part, the rail hour, or the last twenty minutes. The transaction ids stay off this repo.
- **Clock.** `03:00:00` to `06:00:00` UTC. The clock is the notice.

## Order of work

1. The 22 Dec quiet / one-fee hour / quiet window runs first. This study does not touch the treasury until that window's sweep has finished, and not before `23:35` UTC on 22 Dec.
2. Fund the ladder outputs. At `03:00` UTC the quiet slice starts.
3. At `03:25` UTC the rail starts when the bank is there. At `04:25` UTC rail submissions stop.
4. At `06:00` UTC ladder submissions stop. Working and ephemeral roles are then checked back to `0.0000 tKAS`. The mining wallet stays untouched.
