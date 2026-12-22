> [tn-master](../README.md) · [history-of-runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-10 only; tKAS has no value.

# Quiet / one-fee six-rail hour / quiet (22 Dec 2026, run with Grok Build)

This page is the result of the 22 Dec window. The plan stays on [its own page](../docs/2026-12-22-quiet-load-quiet.md). Findings 256–262 stay as published. The 3-hour hold at `1,222.23 tx/s` stays the long benchmark. The 10-minute all-six record at `643.99 tx/s` and `3.525–3.556M g/s` stays the record of that shape. This hour does not replace either one.

Run with **Grok Build** (distinct from Grok Bot) on our Windows 11 Pro desk host (24-thread Intel i7). The same local TN10 `kaspad v2.3.0` process that has been up since 21 Dec 2026 09:07. The existing one-thread miners stayed up. No extra miner. Mini PC not participating. Times below are Brussels local time. The window itself was UTC. Finding [263](../FINDINGS.md).

**Measurement rule (Evidence A):** mined non-coinbase transactions come from our desk node via `getVirtualChainFromBlock` (`includeAcceptedTransactionIds: true`). One coinbase per accepting block is subtracted. Our tx/s is the intersection with transactions we submitted. `submitTransaction` acceptance is not a tx/s figure. Not Pulse's count. Network base load is not subtracted.

## What we ran

| UTC | Brussels | What happened |
|---|---|---|
| `21:02`, `21:06`, `21:10`, `21:14`, `21:18` | `22:02`–`22:18` | Five ordinary payments. Feerate `100`. |
| `21:20:24`–`22:20:25` | `22:20:24`–`23:20:25` | Six rails, one fee `200 sompi/g`, `pipe = 1`, `3,600.63 s`. |
| `21:30`, `21:40`, `21:50`, `22:00`, `22:10` | `22:30`–`23:10` | Five ordinary payments during the hour. The node's normal bucket was about `164–187 sompi/g`. |
| `22:24`, `22:28`, `22:32`, `22:36`, `22:38` | `23:24`–`23:38` | Five ordinary payments. Feerate `100`. |
| `22:40` | `23:40` | Role wallets swept back to `0.0000 tKAS`. |
| `22:45` | `23:45` | The payer returned its remainder. |

The clock was the notice. There was no separate start or stop message. The fifteen transaction ids stay off this repo.

Lane counts: bulk `32`, argent `600`, ksd_swap `600`, tictactoe `600`, ksd_mint `24`, agenc `16`. No paced P2PK worker.

## The hour

| | |
|---|---|
| Mined non-coinbase | `2,816,840` (`782.32 tx/s`) |
| Ours | `2,759,143` (`766.29 tx/s`), all six-rail, `0` P2PK |
| Estimated mass | `2.980M g/s` (`59.60%` of `5.0M g/s`) |
| Fee-derived mass | `2.948M g/s` (`58.96%`) |
| Fees | `21,235.04 tKAS` (`353.86 tKAS/min`) |
| Mempool | peak `1,969`, end `50` |
| Blue blocks / DAA span | `18,503` / `34,813` |
| Rejects / tripwire / crashes | `0` / none / `0` |

The sixty minutes ran from `506.73` to `1,071.47 tx/s`. The hour average is the figure for this window. It sits under the 3-hour hold and it is a different shape from the 10-minute all-six record. The gap between the node total and ours is about `16 tx/s`.

| Rail | Mined | tx/s | Submitted |
|---|---|---|---|
| bulk, 32 KB | `28,320` | `7.87` | `28,320` |
| argent | `1,097,395` | `304.78` | `1,097,400` |
| ksd_swap | `807,119` | `224.16` | `807,623` |
| tictactoe | `820,741` | `227.94` | `821,249` |
| ksd_mint | `5,568` | `1.55` | `5,568` |
| agenc | `0` | `0` | `0` |

Argent, swap, and tictactoe each finished a few hundred short of submitted. That tail matches the end mempool of `50`.

Agenc was ready and recorded no reject. Each of the 16 buyer outputs was `10 tKAS`. The lane stops before the first covenant transaction when the next buyer output would be under `15 tKAS`. The 23 Dec run keeps these 16 lanes and uses a `20 tKAS` buyer output so the lane can open.

## Host

Free RAM `7.42 → 6.82 GB`. `C:` `262.61 → 262.84 GB`. Working set `7,188 → 8,814 MB` on the same process. The desk node was not restarted. Working and ephemeral role wallets ended at `0 / 16` non-zero. The mining wallet was not touched.
