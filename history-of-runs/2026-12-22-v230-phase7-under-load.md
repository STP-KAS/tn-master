> [tn-master](../README.md) · [history-of-runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-10 only; tKAS has no value.

# `kaspad v2.3.0` Phase 7: open lineage under a live rail (22 Dec 2026, run with Grok Build)

This page is a new run record. It does not replace the Phase 6 benchmarks. Those stay on [the Phase 6 page](2026-12-21-v230-phase6-covenants-at-scale.md) and in Findings 256–259: `32 KB` at `1.501 MB/s`, `ArgentTicket` at `1,161.89 tx/s`, the 3-hour hold at `13,200,761` mined (`1,222.23 tx/s`, `4.11–4.22M g/s`). September–November ceilings stay in their own rows, including the about `3,040 tx/s` mass ceiling and the `3,583.1 tx/s` peak minute. Counters differ between periods ([METRICS.md](../METRICS.md)).

Run with **Grok Build** (distinct from Grok Bot) on our Windows 11 Pro desk host (24-thread Intel i7). The same local TN10 `kaspad v2.3.0` process that has been up since 21 Dec 2026 09:07. The existing one-thread miners stayed up. No extra miner was started. Mini PC not participating. Times are Brussels local time.

**Measurement rule (Evidence A):** mined non-coinbase transactions come from our desk node via `getVirtualChainFromBlock` (`includeAcceptedTransactionIds: true`). One coinbase per accepting block is subtracted for the rail totals. Our-rail tx/s is the intersection with transactions we submitted. `submitTransaction` acceptance is not a tx/s figure. Not Pulse's count. Network base load is not subtracted.

**Label:** the fan-in is Stwo-style DAG orchestration with hash-based leaf checks (blake2b / blake3). It is hash orchestration on `v2.3.0`. A STARK verifier is out of scope on this consensus version.

Contracts are the argent `exp` tree at `918d72fe`, the artifacts already compiled on this desk. This session did not recompile them. Playbook: [docs/2026-12-22-phase7-covenants-under-load.md](../docs/2026-12-22-phase7-covenants-under-load.md). Findings [260](../FINDINGS.md) and [261](../FINDINGS.md).

---

## Benchmarks that stay

Findings 256–259 and the Phase 6 tables were re-read against the result files and left as published.

- **Mass columns.** Estimated mass is mined count times the Phase 6A sample constant for that rail, and it counts our rails. Fee-derived mass divides fees that were already `ceil(sampleMass × feerate)` by that same feerate. Where no minimum-fee floor binds, the fee-derived column repeats the sample. The samples stay. Where a floor binds, the two columns separate. We did not replace either column.
- **3-hour hold.** `13,200,761` non-coinbase, `1,222.23 tx/s`, `805.65` P2PK plus `399.78` on the six rails, `4.109M / 4.216M g/s`, `0` recorded rejects, `0` crashes. The same file shows a flat mempool (peak `3,563`, end `14`), so mined tracked what the clients kept in blocks. That hold remains the long measurement.
- **R2 dip in Finding 258.** The 20-minute averages stay. The per-minute rows are `minedTotalTxs` and `minedOurTxs`. In the dip minutes the external mined rate rose by a few tens of tx/s, our estimated mass fell, and the mempool rose to about `9,100`. The figure of about `5,356` extra transactions is that mempool level minus the lane count. It is not a mined external count. Whether the mass dip was a few heavy payloads or local template selection is still open.
- **Reject text.** The harness keeps 70 characters of the error. Headline mined counts match the result files. We do not add a new distinct-reject tally on top of those headlines.
- **Working set.** Finding 259 ends at `9,326.5 MB`. Before this window the same process was back near `2.8 GB`. The 3-hour growth belongs to that window.
- **Scope of the reread.** Findings 216–255 were indexed from the history pages and the commit log. Phase 6 result files and the Phase 7A low-load fan-in masses were re-checked. This is not a line-by-line re-simulation of every 20 Dec protocol-limit run.

---

## What we ran

Two passes on the Phase 6C rail shape: four paced P2PK workers at `220 sompi/g` (`205 tx/s` cap each) and the six covenant/bulk rails at `200 sompi/g`, `pipe = 1`. The desk node was not restarted.

### Pass A — waiter check, rail counted (`15:39:46`–`15:45:46`, `360.48 s`)

The covenant path used the low-load fee and a waiter that re-read one virtual-chain prefix. It stopped at 45 s on the first genesis. After the rail the smoke wallet held `122.985 tKAS` of the `125 tKAS` it had been given, so that genesis had mined (`2 tKAS` covenant output and `0.015 tKAS` fee). The script did not close that output. Its confirmation latency was not observed.

The rail itself, Evidence A:

| | |
|---|---|
| Mined non-coinbase | `416,360` (`1,155.03 tx/s`) |
| Ours | `411,252` (`1,140.86 tx/s`) |
| P2PK | `283,068` (`785.26 tx/s`) |
| Six rails | `128,184` (`355.60 tx/s`) |
| Estimated mass | `3.791M g/s` (`75.82%` of `5.0M g/s`) |
| Fee-derived mass | `3.891M g/s` (`77.82%`) |
| Fees | `2,942.67 tKAS` (`489.80 tKAS/min`) |
| Mempool | peak `3,437`, end `0` |
| Blue blocks / DAA span | `1,754` / `3,230` |
| Rejects recorded | `0` on every rail |
| Host | `C:` `263.31 → 263.13 GB`, free RAM `11.02 → 10.90 GB`, working set `2,874 → 3,929 MB` |

### Pass B — covenant path at `280 sompi/g` (`15:48:03`–`16:03:03`, `900.47 s`)

The covenant fee was `max(low-load floor, assumedGrams × 280 sompi/g)`, above the rail. The waiter walked the virtual chain forward. The covenant script's own clock is `15:48:05`–`15:49:54`. That is minute 1 and the start of minute 2 (minute 1: `1,034.56 tx/s`, `3.28M g/s` estimated, mempool `3,337`). Later rail minutes sat around `3.65–4.05M g/s`. The covenant hops were not repeated on that later stretch.

Rail, full 15 minutes, Evidence A:

| | |
|---|---|
| Mined non-coinbase | `1,056,157` (`1,172.89 tx/s`) |
| Ours | `1,042,284` (`1,157.48 tx/s`) |
| P2PK | `716,019` (`795.16 tx/s`) |
| Six rails | `326,265` (`362.33 tx/s`) |
| Estimated mass | `3.842M g/s` (`76.84%` of `5.0M g/s`) |
| Fee-derived mass | `3.928M g/s` (`78.56%`) |
| Fees | `7,389.41 tKAS` (`492.37 tKAS/min`) |
| Mempool | peak `3,484`, end `0` |
| Blue blocks / DAA span | `4,469` / `8,145` |
| Rejects recorded | `0` on every rail |
| Host | `C:` `263.11 → 263.34 GB`, free RAM `10.27 → 10.64 GB`, working set `4,018 → 4,781 MB` |

Per rail, mined (our count):

| Rail | Fee | Mined | tx/s | Est. g/s | p50 / p95 ms | Rejects |
|---|---:|---:|---:|---:|---|---:|
| P2PK | 220 | `716,019` | `795.16` | `1,618,941` | `1,448 / 3,410` | 0 |
| argent | 200 | `195,819` | `217.46` | `653,909` | `2,220 / 6,539` | 0 |
| tictactoe | 200 | `59,937` | `66.56` | `199,951` | `6,305 / 25,824` | 0 |
| ksd_swap | 200 | `55,432` | `61.56` | `182,891` | `6,942 / 27,334` | 0 |
| bulk 32 KB | 200 | `9,254` | `10.28` | `690,869` | `2,430 / 7,789` | 0 |
| ksd_mint | 200 | `2,179` | `2.42` | `288,374` | `5,438 / 32,910` | 0 |
| agenc | 200 | `3,644` | `4.05` | `207,073` | `1,242 / 5,532` | 0 |

The 15-minute average sits a little under the published 3-hour hold because minutes 1–2 were still climbing. Minutes 6–15 are in the same band as that hold. The 3-hour row remains the long benchmark.

---

## Single-lane dispatch and vault

One lineage. A follow-up call after the upgrade, same covenant id, no change to the caller. This is not an N-shard throughput run. Phase 6 already showed that many `pipe = 1` lanes outrun one deep pipe. A live shard ladder (`N = 1, 2, 4, 8, 16`) was not broadcast.

Low-load masses are the morning Phase 7A smoke. Congestion masses are higher where the extra fee came out of a covenant output (KIP-9). Close mass matches, because that fee comes out of the returned value.

| Step | Low-load mass | This window mass | Wait |
|---|---:|---:|---:|
| Pair + Flat | `30,302 g` | `32,372 g` | `821 ms` |
| Flat → Imbalance, same covenant id | `15,267 g` | `17,226 g` | `1,224 ms` |
| Pair + Imbalance, caller unchanged | `30,652 g` | `35,644 g` | `416 ms` |
| Close | `1,611 g` | `1,611 g` | `823 ms` |
| Vault V1 → V2 | `15,151 g` | `16,186 g` | `1,634 ms` |
| Vault V2 advance | `15,267 g` | `17,226 g` | `820 ms` |
| Vault V2 → V3 | `15,384 g` | `18,408 g` | `820 ms` |
| Vault V3 advance | `15,503 g` | `19,764 g` | `825 ms` |
| Vault close | `928 g` | `928 g` | `825 ms` |

Every one of those transactions mined. The follow-up after the upgrade mined. No state-continuity failure in this single lane. No stalled transaction was counted, because the caller waited for each confirmation (`pipe = 1`).

---

## Fan-in, hash leaf checks

Stwo-style DAG: Slot → Setup → Fork → N parallel leaves → Join → Receipt → dynamic-dispatch consumer. Leaf checks are blake2b / blake3. `N = 4, 8, 16, 18`, one sample each, during the opening two minutes above.

| N | Core txs | Total mass (low-load → here) | Fork mass | Join max sigscript | Leaf wave | Join wait | End-to-end (low-load → here) |
|---:|---:|---|---:|---:|---:|---:|---|
| 4 | 8 | `93,572 → 93,571 g` | `39,604 g` | `2,508 B` | `1,231 ms` | `10,145 ms` | `3,958 → 14,278 ms` |
| 8 | 12 | `135,161 → 135,159 g` | `71,780 g` | `4,425 B` | `2,067 ms` | `4,082 ms` | `3,676 → 10,733 ms` |
| 16 | 20 | `218,975 → 218,974 g` | `135,883 g` | `8,380 B` | `457 ms` | `8,951 ms` | `3,158 → 12,795 ms` |
| 18 | 22 | `240,034 → 240,034 g` | `151,896 g` | `9,447 B` | `882 ms` | `12,604 ms` | `3,681 → 16,490 ms` |

Fork mass and the Join sigscript match the low-load smoke. `N = 18` fork mass is `151,896 g`, about 30% of a `500,000 g` block. The `9,447 B` figure is the longest single input sigscript, the same number as the morning smoke. End-to-end was about `2.9×` to `4.5×` those low-load samples. The leaf wave stayed under `2.1 s`. Join was the slow hop, and it did not grow smoothly with N (one sample each). A model that treats the leaves as the straggler was not what this window showed.

Evidence A on this pass: `92 / 92` submitted transactions were in the virtual chain.

---

## Sweep and host

Smoke wallet after the second pass: `0` UTXOs, `0.0000 tKAS`. Working and ephemeral roles: `16/16` at `0` UTXOs / `0.0000 tKAS`. Mempool `0`, still synced. The desk mining wallet was not touched. The node process was still the one from 21 Dec 09:07.

The first pass did not close its Flat genesis. That `2 tKAS` covenant output was left outstanding. Role wallets were still swept to zero.

Free RAM stayed near `10–11 GB`. Free space on `C:` stayed near `263 GB`. No tripwire. No crash.
