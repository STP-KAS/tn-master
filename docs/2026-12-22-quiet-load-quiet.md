> **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · [tn-master](../README.md)

# Plan: quiet, one-fee load, quiet (22 Dec 2026)

This is a plan. It is not a result, and it does not move any published benchmark. Findings 256–262 stay as published. The 3-hour hold at `1,222.23 tx/s` stays the long benchmark. The 10-minute all-six record at `643.99 tx/s` and `3.525–3.556M g/s` stays the record of that shape. If this window completes, its count goes in a new history page and Finding 263.

Run with **Grok Build** on our Windows 11 Pro desk host. The same local TN10 `kaspad v2.3.0` process that has been up since 21 Dec 2026 09:07. The existing one-thread miners and the existing vote slots stay up. No extra miner. Mini PC not participating. Desk times below are Brussels local time. The window itself is agreed in UTC.

## The window (22 Dec 2026)

| UTC | Brussels | What we submit |
|---|---|---|
| `21:00–21:20` | `22:00–22:20` | No rail. About five ordinary payments from us, at `21:02`, `21:06`, `21:10`, `21:14`, and `21:18` UTC. |
| `21:20–22:20` | `22:20–23:20` | One hour, six rails, one fee. About five ordinary payments from us during the hour, at `21:30`, `21:40`, `21:50`, `22:00`, and `22:10` UTC. |
| `22:20–22:40` | `23:20–23:40` | No new rail submissions. About five ordinary payments from us, at `22:24`, `22:28`, `22:32`, `22:36`, and `22:38` UTC. Transactions already accepted may still mine. We do not sweep until `22:40` UTC. |

A 30-minute load was the fallback. The desk has already held this mix for longer than an hour, so the plan is the full hour. If free RAM drops under `2 GB`, free space on `C:` drops under `40 GB`, or the node loses sync, we stop and say so.

## The load

Same six rails as the published 10-minute run, at one fee, `200 sompi/g`, on every rail. No second fee and no fee-war tiers.

| Rail | Lanes | Fee | Pipe |
|---|---:|---:|---:|
| bulk 32 KB | 32 | 200 | 1 |
| argent | 600 | 200 | 1 |
| ksd_swap | 600 | 200 | 1 |
| tictactoe | 600 | 200 | 1 |
| ksd_mint | 24 | 200 | 1 |
| agenc | 16 | 200 | 1 |

`pipe = 1` is the sustained shape from the later holds. The published 10-minute run used `pipe = 2` on two of the rails. This hour does not repeat that. Lane counts match that 10-minute run. The hour is there so an ordinary payment can be timed against a full rail, not so we can replace the 10-minute number.

## What each side counts

- **Our rail.** Evidence A on our desk node: `getVirtualChainFromBlock` with `includeAcceptedTransactionIds: true`. Mined non-coinbase, our own submitted ids, the fee we actually paid. Not Pulse's count. Not `submitTransaction` acceptance.
- **Ordinary payments.** We send about five plain payments in the quiet open, five during the hour, and five in the quiet close. Fifteen in all. Each one pays the node's normal fee estimate at the second it is sent. The transaction id is the id of that payment. We keep that id and the UTC second with us, off this repo. The other count is when each payment was mined and what fee it carried. That count comes back to us first.
- **Clock.** Load submissions run from `21:20:00` to `22:20:00` UTC. The clock is the start and the stop. There is no separate message when the load begins or ends. The outside count of this window runs `20:30`–`23:30` UTC.
- **Quiet.** Our rail is off. The miners and vote slots already running on this desk stay up. TN10 is a public testnet, so other traffic can still be present. We do not call a quiet part an empty network.

## Order of work

1. A rehearsal of the same six rails for `180 s`, finished before `20:00` UTC, then swept. The rehearsal is a start check. It is not a benchmark and it is not part of the window.
2. At `21:20:00` UTC the hour starts. At `22:20:00` UTC rail submissions stop. The clock is the notice. The sweep waits until `22:40` UTC so the second quiet part is not our consolidation.
4. After the sweep, working and ephemeral roles are checked back to `0.0000 tKAS`. The mining wallet stays untouched.

The bank for the hour is taken from the largest 80 treasury outputs. Those outputs are consolidated before the rehearsal if they are short of the bank.
