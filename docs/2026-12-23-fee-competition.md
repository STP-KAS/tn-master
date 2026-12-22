> **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · [tn-master](../README.md)

# Plan: fee competition, 03:00–06:00 UTC (23 Dec 2026)

This is a plan. It is not a result, and it does not move any published benchmark. Findings 256–262 stay as published. The 3-hour hold at `1,222.23 tx/s` stays the long benchmark. The 10-minute all-six record at `643.99 tx/s` and `3.525–3.556M g/s` stays the record of that shape. The quiet / one-fee hour on 22 Dec is a separate test and stays on its own page. If this window completes, its count goes in a new history page and a new finding. It is not Finding 262, and it is not a replacement for the one-fee hour.

Run with **Grok Build** on our Windows 11 Pro desk host. The same local TN10 `kaspad v2.3.0` process that has been up since 21 Dec 2026 09:07. The existing one-thread miners and the existing vote slots stay up. No extra miner. Mini PC not participating. Desk times below are Brussels local time. The window itself is UTC.

## The two tests

The 22 Dec page is the first test: about five ordinary payments in each part, under the six-rail load at one fee. This page is the second test: about `100,000` plain payments at five fee rates, so the rates compete. There is no covenant rail in this window.

## The window (23 Dec 2026)

| UTC | Brussels | What we submit |
|---|---|---|
| `03:00–03:12` | `04:00–04:12` | Quiet open. No fee round yet. |
| After `03:12`, and no round starts after `05:30` | | Up to six short rounds. Each round submits all five fee rates together, as fast as the node accepts them, for at most three minutes, or until every funded coin has made one payment in that round. Then a quiet break: at least three minutes, ending early once the mempool is under 50, and never longer than twelve minutes. |
| `05:40–06:00` | `06:40–07:00` | Quiet close. No new round. |
| `06:00` | `07:00` | Submissions stop. |

The clock `03:00:00` to `06:00:00` UTC is the count. The clock is the notice. There is no separate message when a round begins or ends. After the window we send the actual start time and the fee levels of each round.

If free RAM drops under `2 GB`, free space on `C:` drops under `40 GB`, or the node loses sync, we stop and say so.

## The rounds

Five rates in every round, in equal counts: `100`, `200`, `500`, `1,000`, and `2,000` sompi/g. Each payment pays `max(1,000, ceil(2,500 × rate))` sompi.

A flat `100,000` over three hours would be about 9 per second. The network would stay almost empty, and the fees would not compete. The 10-minute all-six run was `643.99 tx/s`. These rounds are the opposite shape: a short full submit, then a quiet break, so inclusion by fee is visible. A round is not a throughput record. It does not move `643.99 tx/s` or `1,222.23 tx/s`.

We fund as many outputs as the treasury left after the 22 Dec hour allows, up to `40,000` coins, each able to pay six times. That is up to `240,000` attempts, which is more than `100,000` when the treasury allows it. If fewer coins fund, the write-up says the count we reached.

## What we count

- **Rounds.** Evidence A on our desk node: `getVirtualChainFromBlock` with `includeAcceptedTransactionIds: true`. Mined non-coinbase, our own submitted ids, the fee we actually paid, and the delay from send to mine by rate. Not Pulse's count. Not `submitTransaction` acceptance.
- **Public record.** Totals by rate: submitted, mined, fee paid, and median delay. The start time and the five fee levels of each round. The transaction ids stay off this repo.
- **Clock.** `03:00:00` to `06:00:00` UTC. The clock is the notice.

## Order of work

1. The 22 Dec quiet / one-fee hour / quiet window runs first. This study does not touch the treasury until that window's sweep has finished, and not before `23:35` UTC on 22 Dec.
2. Fund the outputs.
3. At `03:00` UTC the quiet open starts. Rounds start after `03:12` UTC and do not start after `05:30` UTC.
4. At `06:00` UTC submissions stop. Working and ephemeral roles are then checked back to `0.0000 tKAS`. The mining wallet stays untouched.
