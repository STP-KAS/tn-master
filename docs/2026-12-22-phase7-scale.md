> **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · [tn-master](../README.md)

# Phase 7 scale playbook: shard waves on a saturated rail (22 Dec 2026)

Run record: [history-of-runs/2026-12-22-v230-phase7-scale.md](../history-of-runs/2026-12-22-v230-phase7-scale.md). Finding 262. The Phase 6 benchmarks and Findings 260–261 stay where they were published. The single-lane pass remains [the earlier Phase 7 page](../history-of-runs/2026-12-22-v230-phase7-under-load.md).

## What the live path is

- Independent Pair + Flat lanes, widths `S = 1, 2, 4, 8, 16`. Genesis of each lane is serial. The measurement is one parallel settle wave, then a single confirmation wait for that wave. Upgrade and close stay serial, after the wave.
- Four repeats of Flat → Imbalance at the same covenant id, with one follow-up call, then close.
- Four repeats of Vault V1 → V2 → V3 on one id, then a close.
- Two repeats of the fan-in DAG for `N = 4, 8, 16, 18`. The label is Stwo-style DAG orchestration with hash-based leaf checks. Leaf checks are blake2b / blake3. A STARK verifier is a different program and is out of scope on this consensus version. The artifact set on this desk is those four widths.
- The background is the Phase 6C mix for 20 minutes: P2PK at `220 sompi/g` and the six rails at `200 sompi/g`, `pipe = 1`. Covenant fees at `280 sompi/g` on assumed mass.
- The covenant script waits `360 s` after the load gate, so the samples land after the opening ramp.
- Count with `getVirtualChainFromBlock` on our own node. Not Pulse's count. Not `submitTransaction` acceptance.

## What we would repeat

- Draw the rail bank from treasury outputs that are already large enough. This harness spends the largest 80. When those 80 are short of the bank, consolidate before the rail. The start we made before that consolidation broadcast no worker transactions.
- Keep the covenant price above the rail, and keep the virtual-chain waiter walking forward.
- Report setup time and wave time as separate columns. Setup grew with the serial genesis count (`2.3 s` at `S = 1` to `43.0 s` at `S = 16`). The wave stayed inside `690–1,477 ms` across that ladder, one shot each, mempool `2,539–3,332`.
- Treat that wave as a latency observation. A sustained shard tx/s is a different harness, run for minutes at one width. Phase 6 remains the throughput record for wide `pipe = 1` lanes.
- Repeat the open-lineage path on the plateau, and say which minutes it overlapped. Here that clock is `17:56:57`–`18:05:25` (minute 7 through the first half of minute 15, estimated mass `3.57–3.94M g/s`). Masses matched the earlier congestion pass on every round.
- Keep Join as its own column. Across two samples the query wave stayed in `1.3–1.8 s`, and Join ran from `2.5 s` to `33.7 s` with no smooth step in N. The `N = 18` fork mass stays `151,896 g`, and the longest Join sigscript stays `9,447 B`.
- Sweep every working and ephemeral role to `0.0000 tKAS`. Leave the mining wallet. Leave the desk node up.

## What a later run would still have to measure

- A shard rate held for minutes at one width. This record is one wave per width.
- A new mass ceiling. Estimated mass uses the Phase 6A samples. The 20-minute rail averaged `1,185.94 tx/s` and `3.815M g/s`. The 3-hour hold at `1,222.23 tx/s` and `4.11–4.22M g/s` stays the long benchmark.
- Stalled mempool children. The caller waited for each confirmation.
- The unclosed `2 tKAS` Flat output from the earlier pass. It was still outstanding after this sweep.

## Host

Windows 11 Pro desk. Same node process since 21 Dec 2026 09:07. Abort if free RAM drops under `2 GB` or free space on `C:` drops under `40 GB`, or the node loses sync. This window's free-RAM low was `4.29 GB`. `C:` stayed near `263 GB`.
