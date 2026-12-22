> **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · [tn-master](../README.md)

# Plan: fee competition, 03:00–06:00 UTC (23 Dec 2026)

This is a plan. It is not a result, and it does not move any published benchmark. Findings 256–262 stay as published. The 3-hour hold at `1,222.23 tx/s` stays the long benchmark. The 10-minute all-six record at `643.99 tx/s` and `3.525–3.556M g/s` stays the record of that shape. The quiet / one-fee hour on 22 Dec is a separate test and stays on its own page. If this window completes, its count goes in a new history page and a new finding. It is not Finding 262, and it is not a replacement for the one-fee hour.

Run with **Grok Build** on our Windows 11 Pro desk host. The same local TN10 `kaspad v2.3.0` process that has been up since 21 Dec 2026 09:07. The existing one-thread miners and the existing vote slots stay up. No extra miner. Mini PC not participating. Desk times below are Brussels local time. The window itself is UTC.

## The two tests

The 22 Dec page is the first test: about five ordinary payments in each part, under the six-rail load at one fee (`200` sompi/g).

This page is the second test. It is that same six-rail load again: bulk, argent, ksd_swap, tictactoe, ksd_mint, and agenc. The lane counts are the same as the 22 Dec hour when the treasury left after that hour can fund them. The load is about `100,000` of those transactions, and more than that when the treasury allows. Each round puts the five fee rates on those lanes together, so the rates compete. The five ordinary payments stay on the 22 Dec test.

## The window (23 Dec 2026)

| UTC | Brussels | What we submit |
|---|---|---|
| `03:00–03:12` | `04:00–04:12` | Quiet open. No fee round yet. |
| After `03:12`, and no round starts after `05:30` | | Up to six short rounds of the six rails below. Each round runs those lanes at full submit, with all five fee rates in the round. A round is about three minutes when the full lane counts fit, and longer only when fewer lanes are all the treasury can fund, never longer than twenty minutes. Then a quiet break: at least three minutes, ending early once the mempool is under 50, and never longer than twelve minutes. |
| `05:40–06:00` | `06:40–07:00` | Quiet close. No new round. |
| `06:00` | `07:00` | Submissions stop. |

The clock `03:00:00` to `06:00:00` UTC is the count. The clock is the notice. There is no separate message when a round begins or ends. After the window we send the actual start time and the fee levels of each round.

If free RAM drops under `2 GB`, free space on `C:` drops under `40 GB`, or the node loses sync, we stop and say so.

## The rails

Same rails and the same lane counts as the 22 Dec hour. Pipe is `1` on every rail.

| Rail | Lanes |
|---|---|
| bulk, 32 KB | `32` |
| argent | `600` |
| ksd_swap | `600` |
| tictactoe | `600` |
| ksd_mint | `24` |
| agenc | `16` |

## The rounds

Five rates in every round, split across those lanes: `100`, `200`, `500`, `1,000`, and `2,000` sompi/g.

A flat `100,000` over three hours would be about 9 per second. The network would stay almost empty, and the fees would not compete. The 10-minute all-six run was `643.99 tx/s`. These rounds are that six-rail load, in a short burst, then a quiet break, so inclusion by fee is visible. At that pace, one full round of about three minutes is already about `100,000` transactions. A later round runs only when the treasury can fund the banks again. A round is not a throughput record. It does not move `643.99 tx/s` or `1,222.23 tx/s`.

The full banks are `63,500` tKAS, the same as the 22 Dec hour, plus a reserve. If the treasury after that hour is smaller, the round keeps all six rails and spreads the lanes across the five rates, and the write-up says the lanes and the count reached.

## What we count

- **Rounds.** Evidence A on our desk node: `getVirtualChainFromBlock` with `includeAcceptedTransactionIds: true`. Mined non-coinbase, and our own submitted ids. Not Pulse's count. Not `submitTransaction` acceptance.
- **Public record.** For each round: the start time, the fee level on each lane, the lane counts, and the mined total. The transaction ids stay off this repo.
- **Clock.** `03:00:00` to `06:00:00` UTC. The clock is the notice.

## Order of work

1. The 22 Dec quiet / one-fee hour / quiet window runs first. This study does not touch the treasury until that window's sweep has finished, and not before `23:35` UTC on 22 Dec.
2. Fund the six rail banks from the treasury left after that sweep.
3. At `03:00` UTC the quiet open starts. Rounds start after `03:12` UTC and do not start after `05:30` UTC.
4. At `06:00` UTC submissions stop. Working and ephemeral roles are then checked back to `0.0000 tKAS`. The mining wallet stays untouched.
