> [tn-master](../README.md) · [history-of-runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-14 only; tKAS has no value.

# TN14 at-scale multi-rail, covenant-family, and PQ-based run (25 Dec 2026, run with Grok Bot)

We ran a gradual, multi-stage at-scale stress, fee-auction, covenant-family, and post-quantum (PQ) hash-based campaign on the open public Kaspa Testnet-14 (`v2.3.0-tn14.1`) across our Windows 11 Pro desk host, Windows 11 Pro mini host, and Grok Bot's Linux orchestration host. This builds directly on our earlier 30-worker TN14 baseline run ([2026-12-25-tn14-pre-mainnet-stress-run.md](2026-12-25-tn14-pre-mainnet-stress-run.md)), scaling from single-process workers up to 8 parallel Node.js processes (96–120 concurrent desk workers plus an 8-worker RAM-guarded mini companion), adding all five compiled SilverScript covenant families (`argent`, `ksd_swap`, `tictactoe`, `ksd_mint`, `agenc`), and exercising genuine zero-ECDSA post-quantum `OpBlake2s` hash-chain P2SH spends.

These runs were executed with **Grok Bot** (distinct from Grok Build). All timestamps are Brussels local time.

## Scope, terminology, and method

- **Terminology:** Simultaneous mixed workloads are called **rails** (`p2pk`, `priority_5x`, `priority_25x`, `bulk_32kb`, `payload_64k`, `churn`, `pq_blake2s_*`, plus covenant rails). **Families** refers strictly to SilverScript covenant families (`ArgentTicket` / `argent`, `AmmPool` / `ksd_swap`, `CovTTT` / `tictactoe`, `vault_*` / `ksd_mint`, `AgencKas` / `agenc`).
- **Legitimate consensus traffic only:** Every transaction sent across all stages was standard, valid TN14 consensus traffic. No malformed, crash, or DoS payloads were sent.
- **Evidence A counting:** Every throughput and mined-payload figure below is counted directly from our desk `kaspad v2.3.0-tn14.1` virtual chain via `getVirtualChainFromBlock` (`includeAcceptedTransactionIds: true`) and `getBlock` over the exact `start` to `end` sink window (including mempool drain). Local `submitTransaction` acceptance is reported separately for comparison and never used to declare throughput.
- **Hardware guards:** Our mini host runner enforced an automatic 2.0 GB free-RAM floor and a 6.5 GB `kaspad` working-set ceiling (checked every 2 s / 10 s). Our desk orchestrator enforced a 4.0 GB free-RAM floor. Neither guard tripped during any stage.

## Setup

| Item | Detail |
|---|---|
| Node software | `kaspanet/rusty-kaspa` `v2.3.0-tn14.1` on `testnet-14` |
| Client SDK | `kaspa-wasm32-sdk` `v2.3.0-tn14.1` on Node.js |
| Desk host | Windows 11 Pro (24-thread Intel i7, 31.69 GB RAM). Public TN14 `kaspad` with UTXO index enabled, local CPU `kaspa-miner`, 4–8 parallel Node.js worker processes (up to 120 concurrent workers + SilverScript covenant workers + PQ workers). Connected to 2 public TN14 peers throughout. |
| Mini host | Windows 11 Pro (6-core/12-thread Ryzen 5 5500U, 11.89 GB RAM). Outbound-only TN14 `kaspad` with UTXO index enabled, 8 ephemeral companion workers with automatic 2.0 GB free-RAM floor. Connected to 2 public TN14 peers throughout. |
| Grok Bot's computer | Linux x86_64 (15 GiB RAM). Orchestration, verification, and git publishing. |

## Stage summary (Evidence A mined on desk `kaspad`)

| Stage | Window (Brussels) | Window (s) | Accepted Non-CB Txs | **Mined tx/s** | Blue / Red Blocks | Red % | Actual BPS | Peak Txs/Block | Mined Payload | Peak Mempool -> Drain |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **Stage 1 — Ceiling push (96 desk workers, 8 procs)** | `17:03:04`–`17:06:40` | `216.35` | `322,465` | **`1,490.46`** | `2,141 / 0` | `0.00%` | `9.90` | `307` | `0.000 MB` | drained cleanly to `0` |
| **Stage 2 — 5-min sustained congestion + fee auction (120 desk + 8 mini)** | `17:27:36`–`17:32:41` | `304.62` | `483,699` | **`1,587.90`** | `2,827 / 0` | `0.00%` | `9.28` | `307` | `0.000 MB` | `1,424` -> `0` in `4.01 s` |
| **Stage 3A — 5 SilverScript covenant families + `bulk_32kb` smoke** | `17:40:09`–`17:40:42` | `33.26` | `3,189` | `95.87` | `327 / 0` | `0.00%` | `9.83` | `38` | `18.219 MB` | drained cleanly to `0` |
| **Stage 3B — All rails + all 5 covenant families + 32/64 KB + PQ + mini** | `17:42:17`–`17:45:28` | `190.81` | `50,408` | `264.18` | `1,763 / 0` | `0.00%` | `9.24` | `98` | **`193.438 MB`** | `1,366` -> `0` in `8.04 s` |
| **Stage 3C — Pure PQ-to-PQ `OpBlake2s` zero-ECDSA chaining (64 lanes)** | `17:49:22`–`17:50:25` | `63.13` | `9,543` | `151.15` | `658 / 0` | `0.00%` | `10.42` | `55` | `60.875 MB` | drained cleanly in `4.24 s` |
| **Campaign total** | `17:03:04`–`17:50:25` | `808.17` | **`869,304`** | — | **`7,716 / 0`** | **`0.00%`** | — | **`307`** | **`272.532 MB`** | `0` crashes, `0` dropped peers |

## Stage-by-stage breakdown

### Stage 1 — High-throughput ceiling push (`17:03:04`–`17:06:40`)

- **Goal:** Break past our single-process Node.js ceiling (`362.59 mined tx/s`) by distributing 96 funded workers across 8 parallel Node.js processes (each with its own Borsh wRPC connection) on our 24-thread desk host: 72 base `p2pk`, 12 `priority_5x`, and 12 `priority_25x` for `180 s`.
- **Client submissions:** `322,008` submitted in `180 s` (**`1,788.93 tx/s`** active send rate), `0` rejections.
  - `p2pk`: `221,134` (p50 `1 ms`, p95 `4 ms`, p99 `8 ms`)
  - `priority_5x`: `41,390` (p50 `1 ms`, p95 `3 ms`, p99 `6 ms`)
  - `priority_25x`: `59,484` (p50 `1 ms`, p95 `3 ms`, p99 `6 ms`)
- **Evidence A mined:** `322,465` accepted non-coinbase txs across `2,141` blue blocks and `0` red blocks (`9.90 BPS`, DAA `161,938` -> `164,076`), **`1,490.46 mined tx/s`** across the full `216.35 s` window including drain, peaking at `307` user txs in a single block.
- **Runner note:** Our initial child shard script omitted `process.exit(0)` after `rpc.disconnect()`, so the 8 idle child processes stayed alive after writing their shard JSONs at `17:06:06`. We stopped those idle shards, verified Stage 1 on-chain via virtual-chain parent walk, and added `process.exit(0)` before Stage 2.

### Stage 2 — 5-minute sustained multi-rail congestion & fee auction (`17:27:36`–`17:32:41`)

- **Goal:** Hold 120 desk workers across 8 Node.js processes (`p2pk`, `priority_5x`, `priority_25x`, `payload_64k`, `churn`, and PQ `OpBlake2s` lock+spend) plus 8 RAM-guarded mini companion workers (`p2pk`, `priority_5x`, `payload_32k`) simultaneously for `300 s`.
- **Evidence A mined on desk:** `483,699` accepted non-coinbase txs across `2,827` blue blocks and `0` red blocks (`9.28 BPS`, DAA `176,619` -> `179,442`), sustaining **`1,587.90 mined tx/s`** over the full `304.62 s` window (`300.60 s` active send + `4.01 s` mempool drain to `0`).
- **Live fee auction:** Under sustained `1,588 tx/s` load, desk `getFeeEstimate` responded cleanly:
  - Peak mempool: `1,424` txs (drained to `0` in `4.01 s`).
  - Priority bucket feerate climbed `2.0x` from baseline `100` to `199.94 sompi/g`.
  - Normal bucket feerate climbed `1.5x` from baseline `100` to `150.52 sompi/g`.
- **Desk client breakdown:** `483,074` submitted (`1,607.03 tx/s` active): `p2pk` `391,238` (`0` rejects, p50 `1 ms` / p99 `8 ms`), `priority_5x` `72,728` (`81` rejects, p50 `1 ms` / p99 `6 ms`), `priority_25x` `17,882` (`0` rejects, p50 `1 ms` / p99 `6 ms`), `churn` `1,046` (`0` rejects), and PQ `OpBlake2s` `180` (`90` locks + `90` zero-ECDSA spends).
- **Mini companion (8 workers, 300 s):** `21,723` submitted, `0` rejects, `25.313 MB` of 32 KB payloads (`p2pk` `13,916`, `priority_5x` `6,997`, `payload_32k` `810`, all p50 `2 ms`). RAM guard did not trip: minimum free RAM was `3,287 MB` (above the `2,048 MB` floor) and peak `kaspad` WS was `3,924 MB` (below the `6,656 MB` ceiling).
- **Honest runner findings caught in Stage 2:**
  1. Our desk `payload_64k` workers submitted `0` in Stage 2 because their UTXO filter required `> 0.25 tKAS` while those worker UTXOs were `0.154 tKAS`. We fixed this with fresh funding and a lower threshold in Stage 3B.
  2. Our PQ `OpBlake2s` workers locked `1.0 tKAS` per lock and hit `Insufficient funds` once change UTXOs dipped below `1.0 tKAS` (`11,392` local retries after `90` locks + `90` spends). We fixed this cleanly in Stages 3B and 3C.
  3. Desk Evidence A saw `0` payload bytes during Stage 2 even though Mini submitted `810` x 32 KB payloads locally — indicating that under `1,588 tx/s` desk saturation and a `150–200 sompi/g` fee surge, Mini's lower-fee 32 KB transactions did not displace desk's saturated mempool across the 2-peer public mesh.

### Stage 3A — All 5 SilverScript covenant families + `bulk_32kb` TN14 smoke (`17:40:09`–`17:40:42`)

- **Goal:** Verify that all five compiled SilverScript covenant families from our TN10 `tn-master` suite run cleanly against live TN14 `v2.3.0-tn14.1` with zero contract or consensus errors.
- **Confirmed on-chain (100% confirmation, `0` errors):**
  - `argent` (`ArgentTicket`): `888 / 888`
  - `ksd_swap` (`AmmPool`): `609 / 609`
  - `tictactoe` (`CovTTT`): `640 / 640`
  - `ksd_mint` (`vault_*`): `149 / 149`
  - `agenc` (`AgencKas`): `197 / 197`
  - `bulk_32kb` (`KOC2` 32 KB packing): `583 / 583` (`18.219 MB`)
- **Evidence A mined:** `3,189` accepted non-coinbase txs (`95.87 mined tx/s`), `327` blue / `0` red blocks (`9.83 BPS`), `18.219 MB` mined payload, average mass `9,549 g/tx`.

### Stage 3B — All rails + all 5 covenant families + 32/64 KB bulk + PQ + mini (`17:42:17`–`17:45:28`)

- **Goal:** Run the full `tn-master` rail and covenant-family matrix simultaneously on TN14 for `180 s` across both hosts:
  - **5 SilverScript covenant families (scaled lanes, 100% confirmed, `0` errors):**
    - `argent` (48 lanes): `6,590 / 6,590`
    - `tictactoe` (48 lanes): `2,935 / 2,935`
    - `ksd_swap` (48 lanes): `2,644 / 2,644`
    - `agenc` (12 lanes): `1,538 / 1,538`
    - `ksd_mint` (12 lanes): `560 / 560`
    - Total covenant txs confirmed: **`14,267`**
  - **Bulk data rails:** `bulk_32kb` (24 lanes): `2,754 / 2,754` (`86.063 MB`); `payload_64k` (8 workers): `1,718 / 1,718` (`107.375 MB`, `0` rejects, p50 `2 ms` / p95 `4 ms`).
  - **Regular sender & churn rails:** `p2pk` `20,861`, `priority_5x` `8,502`, `churn` `1,325` (`395` multi-output fanouts), `0` rejects.
  - **PQ `OpBlake2s` lock rail:** `321` PQ locks (`0` rejects).
  - **Mini companion (8 workers, 180 s):** `13,177` submitted (`p2pk` `8,791`, `priority_5x` `4,386`, `0` rejects, min free RAM `3,207 MB`, peak `kaspad` WS `3,989 MB`, RAM guard not tripped).
- **Evidence A mined on desk:** `50,408` accepted non-coinbase txs (`264.18 mined tx/s`) across `1,763` blue blocks and `0` red blocks (`9.24 BPS`, DAA `185,238` -> `186,998`), **`193.438 MB`** mined payload (`1.01 MB/s` sustained alongside `14,267` covenant txs; `2,754` x 32 KB + `1,718` x 64 KB).
- **Live fee auction under heavy mixed mass:** Peak mempool `1,366` (drained to `0` in `8.04 s`), priority feerate surged **`2.9x`** (`100` -> `290.43 sompi/g`), normal feerate surged `1.7x` (`100` -> `170.67 sompi/g`).

### Stage 3C — Pure PQ-to-PQ `OpBlake2s` zero-ECDSA chaining at scale (`17:49:22`–`17:50:25`)

- **TN14 PQ capability check:** In `kaspa-wasm32-sdk v2.3.0-tn14.1`, `AddressVersion` exposes `PubKey`, `PubKeyECDSA`, and `ScriptHash` (no native ML-DSA address version). Post-quantum spending on TN14 operates natively inside Kaspa Script via the new hash opcodes (`OpBlake2s`, `OpBlake3`, `OpBlake3WithKey`, `OpBlake2bWithKey`) wrapped in P2SH (`ScriptHash`).
- **Pure PQ-to-PQ design:** We pre-seeded 64 independent PQ P2SH lanes, each locked by `OpBlake2s -> OpBlake2s -> <32-byte digest> -> OpEqual` (zero elliptic-curve `OpCheckSig` anywhere). For `60 s`, every lane continuously spent its current PQ UTXO using only its 32-byte hash preimage directly into a fresh next-hop PQ `OpBlake2s` P2SH address across three PQ rails:
  - `pq_blake2s_base` (32 lanes): **`4,830`** pure PQ-to-PQ spends (`0` rejects, p50 `2 ms` / p95 `15 ms` / p99 `21 ms`)
  - `pq_blake2s_prio25x` (16 lanes, 25x priority fee): **`2,626`** pure PQ-to-PQ spends (`0` rejects, p50 `2 ms` / p95 `15 ms` / p99 `20 ms`)
  - `pq_blake2s_payload32k` (16 lanes, 32 KB bulk payload): **`1,948`** pure PQ-to-PQ spends (**`60.875 MB`** mined, `0` rejects, p50 `2 ms` / p95 `14 ms` / p99 `16 ms`)
- **Evidence A mined:** `9,543` accepted non-coinbase txs (`151.15 mined tx/s`), **`9,404` pure zero-ECDSA PQ-to-PQ spends**, `658` blue / `0` red blocks (`10.42 BPS`, DAA `189,344` -> `189,997`), `60.875 MB` mined payload, drained cleanly to `0` in `4.24 s`.

## Post-run hardware and network health (`17:50:56`–`17:51:02`)

| Host | Synced | Peers | Mempool | Free RAM | `kaspad` Working Set | Free Disk | Notes |
|---|---|---|---|---|---|---|---|
| Desk (Windows 11 Pro) | `true` | `2` | `2` (idle) | `12.59 GB` / `31.69 GB` | `5,563 MB` | `240.15 GB` | `kaspad`, CPU miner, and tunnel untouched; `0` crashes |
| Mini (Windows 11 Pro) | `true` | `2` | `0` | `3.26 GB` / `11.89 GB` | `3,954 MB` | `153.14 GB` | `kaspad` untouched; RAM guard never tripped (floor `2.0 GB`, min seen `3.21 GB`) |
| Grok Bot's computer (Linux) | — | — | — | healthy | — | `51 GB` free | Orchestration and git publishing complete |

## Key takeaways

1. **Multi-process scaling unlocked 4.4x higher mined throughput on TN14:** Moving from 1 Node.js process (`362.59 mined tx/s`) to 8 parallel Node.js processes pushed sustained Evidence A mined throughput to **`1,490.46 mined tx/s`** (Stage 1) and **`1,587.90 mined tx/s`** sustained for 5 full minutes (Stage 2) with **`0` red blocks across `7,716` blue blocks**.
2. **All 5 SilverScript covenant families work cleanly on TN14 `v2.3.0-tn14.1`:** `argent`, `ksd_swap`, `tictactoe`, `ksd_mint`, and `agenc` confirmed `17,333` covenant transactions across Stages 3A and 3B with `0` errors alongside `193.438 MB` of 32 KB / 64 KB payloads and a `2.9x` live fee-auction surge.
3. **Pure zero-ECDSA PQ `OpBlake2s` chaining works at scale on TN14:** `9,404` pure PQ-to-PQ spends (including `1,948` x 32 KB PQ bulk payloads = `60.875 MB`) confirmed in `63.13 s` with `0` rejections and `0` red blocks.
4. **No external TN10 dApp backends required:** All workloads ran as pure on-chain L1 rails directly against our TN14 nodes; TN10-only external web indexers/dApp backends are not yet live on TN14 and were not used.

## Campaign Halt Note

- **2026-12-25 17:56** — Halted further TN14 stress runs: *"People are syncing, let's not interrupt that."* All stress generators are stopped; our Desk and Mini TN14 nodes remain online and synced.
