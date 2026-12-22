> **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · [tn-master](../README.md)

# Phase 7 playbook: one lineage under a live rail (22 Dec 2026)

Run record: [history-of-runs/2026-12-22-v230-phase7-under-load.md](../history-of-runs/2026-12-22-v230-phase7-under-load.md). Findings 260 and 261. The Phase 6 benchmarks stay where they were published.

## What the live path is

- One covenant lineage on TN10 `kaspad v2.3.0`: Flat service upgraded to Imbalance at the same covenant id, then one follow-up call with the caller unchanged.
- Vault V1 → V2 → V3 on one id, then a close.
- A fan-in DAG for `N = 4, 8, 16, 18`. The label is Stwo-style DAG orchestration with hash-based leaf checks. Leaf checks are blake2b / blake3. A STARK verifier is a different program and is out of scope on this consensus version.
- The background is the Phase 6C mix: P2PK at `220 sompi/g` and the six rails at `200 sompi/g`, `pipe = 1`.
- Count with `getVirtualChainFromBlock` on our own node. Not Pulse's count. Not `submitTransaction` acceptance.

## What we would repeat

- Price the covenant path above the rail. `280 sompi/g` on an assumed mass cleared while the rail was at `200` and `220`. The low-load flat fee did not give a usable confirmation time under that mempool.
- Walk the virtual chain forward. Re-reading one prefix misses transactions once the rail is long.
- Keep the low-load fan-in masses as the size baseline. Extra fee taken from a covenant output changes KIP-9 mass. Close mass stayed put, because that fee comes out of the returned value.
- Treat Join as the slow hop in this shape. The parallel leaf wave finished in under `2.1 s` while Join took `4–13 s`. One sample per N is not a scaling law.
- Sweep every working and ephemeral role to `0.0000 tKAS`. Leave the mining wallet. Leave the desk node up.
- Say which minutes of the rail the covenant clock actually overlapped. In this run the covenant path finished in the opening two minutes (`mempool` about `3,300`, estimated mass `3.28M g/s`). The later minutes of the 15-minute rail are the rail's measurement.

## What this run does not show

- A shard ladder. One shared service output with a confirmation wait is serial. Phase 6 already showed that many `pipe = 1` lanes beat one deep pipe. `N = 1, 2, 4, 8, 16` shards were not broadcast here.
- A new mass ceiling. Estimated mass uses the Phase 6A samples. Fee-derived mass repeats those samples when the fee was computed from them. Findings 256–259 remain the benchmark pages.
- A full re-simulation of Findings 216–255. Those were indexed. Phase 6 files and the morning fan-in masses were the files we re-checked.

## Host

Windows 11 Pro desk. Same node process since 21 Dec 2026 09:07. Abort if free RAM drops under `2 GB` or free space on `C:` drops under `40 GB`, or the node loses sync. This window stayed near `10–11 GB` free RAM and `263 GB` free on `C:`.
